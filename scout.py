#!/usr/bin/env python3
"""TailReceipt — Solana long-tail anomaly scout.

An agent that scans Solana DEX pools via the CoinGecko Onchain API
(Analyst/Pro plan), applies transparent anomaly rules, and emits an
evidence "receipt" for every finding: the raw numbers, the threshold
crossed, and a link to the pool. It also keeps snapshot memory, so a
later scan can flag liquidity that drained since the previous one.

No trading, no wallet, no profit promises. Data provided by CoinGecko.

Usage:
  COINGECKO_API_KEY=... python3 scout.py scan [--pages 2] [--out DIR]
  COINGECKO_API_KEY=... python3 scout.py watch [--interval 900]
  COINGECKO_API_KEY=... python3 scout.py serve [--port 8787]
"""
from __future__ import annotations

import argparse
import html
import json
import os
import sys
import time
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

API_BASE = "https://pro-api.coingecko.com/api/v3"
NETWORK = "solana"
ATTRIBUTION = "Data provided by CoinGecko (https://www.coingecko.com/en/api)"


# ---------------------------------------------------------------- client
class CoinGeckoError(RuntimeError):
    pass


def load_api_key() -> str:
    key = os.environ.get("COINGECKO_API_KEY", "").strip()
    if key:
        return key
    key_file = os.environ.get("COINGECKO_API_KEY_FILE", "").strip()
    if key_file and Path(key_file).expanduser().is_file():
        return Path(key_file).expanduser().read_text().strip()
    raise CoinGeckoError(
        "No CoinGecko API key. Set COINGECKO_API_KEY (Analyst/Pro plan) "
        "or COINGECKO_API_KEY_FILE pointing at a file containing it."
    )


class CoinGecko:
    """Minimal CoinGecko Onchain client. The key only ever travels in the
    x-cg-pro-api-key header to pro-api.coingecko.com; it is never logged."""

    def __init__(self, api_key: str, timeout: float = 30.0):
        self._key = api_key
        self.timeout = timeout
        self.calls = 0

    def get(self, path: str) -> dict:
        url = API_BASE + path
        req = urllib.request.Request(
            url,
            headers={"x-cg-pro-api-key": self._key, "accept": "application/json"},
        )
        last_err: Exception | None = None
        for attempt in range(3):
            try:
                self.calls += 1
                with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                    return json.load(resp)
            except urllib.error.HTTPError as e:
                if e.code in (401, 403):
                    raise CoinGeckoError(
                        f"CoinGecko rejected the API key (HTTP {e.code}). "
                        "An Analyst/Pro key is required for onchain data."
                    ) from None
                if e.code == 429 and attempt < 2:
                    time.sleep(5 * (attempt + 1))
                    last_err = e
                    continue
                raise CoinGeckoError(f"CoinGecko HTTP {e.code} for {path}") from None
            except (urllib.error.URLError, TimeoutError) as e:
                last_err = e
                if attempt < 2:
                    time.sleep(3 * (attempt + 1))
        raise CoinGeckoError(f"CoinGecko unreachable for {path}: {type(last_err).__name__}")

    def pools(self, kind: str, page: int) -> dict:
        # kind: "trending_pools" | "new_pools"
        extra = "&duration=24h" if kind == "trending_pools" else ""
        return self.get(
            f"/onchain/networks/{NETWORK}/{kind}"
            f"?include=base_token,dex&page={page}{extra}"
        )


# ---------------------------------------------------------------- model
def _f(v) -> float | None:
    try:
        return float(v) if v is not None else None
    except (TypeError, ValueError):
        return None


@dataclass
class Pool:
    address: str
    name: str
    dex: str
    base_mint: str
    base_symbol: str
    reserve_usd: float | None
    fdv_usd: float | None
    price_usd: float | None
    created_at: str | None
    volume: dict = field(default_factory=dict)          # window -> USD
    price_change: dict = field(default_factory=dict)    # window -> %
    tx: dict = field(default_factory=dict)              # window -> {buys,sells,...}
    source: str = ""                                    # trending | new

    @property
    def geckoterminal_url(self) -> str:
        return f"https://www.geckoterminal.com/solana/pools/{self.address}"

    @property
    def solscan_url(self) -> str:
        return f"https://solscan.io/token/{self.base_mint}" if self.base_mint else ""


def parse_pools(payload: dict, source: str) -> list[Pool]:
    included = {}
    for item in payload.get("included", []):
        included[(item.get("type"), item.get("id"))] = item.get("attributes", {})
    pools: list[Pool] = []
    for item in payload.get("data", []):
        a = item.get("attributes", {})
        rel = item.get("relationships", {})
        base_id = (rel.get("base_token", {}).get("data") or {}).get("id", "")
        base = included.get(("token", base_id), {})
        mint = base.get("address") or (base_id.split("_", 1)[1] if "_" in base_id else "")
        pools.append(
            Pool(
                address=a.get("address", ""),
                name=a.get("name", "?"),
                dex=(rel.get("dex", {}).get("data") or {}).get("id", "?"),
                base_mint=mint,
                base_symbol=base.get("symbol") or a.get("name", "?").split(" / ")[0],
                reserve_usd=_f(a.get("reserve_in_usd")),
                fdv_usd=_f(a.get("fdv_usd")),
                price_usd=_f(a.get("base_token_price_usd")),
                created_at=a.get("pool_created_at"),
                volume={k: _f(v) for k, v in (a.get("volume_usd") or {}).items()},
                price_change={
                    k: _f(v) for k, v in (a.get("price_change_percentage") or {}).items()
                },
                tx=a.get("transactions") or {},
                source=source,
            )
        )
    return pools


# ---------------------------------------------------------------- rules
@dataclass
class Finding:
    rule: str
    severity: str  # high | medium | low
    headline: str
    evidence: dict


def _age_hours(pool: Pool, now: datetime) -> float | None:
    if not pool.created_at:
        return None
    try:
        created = datetime.fromisoformat(pool.created_at.replace("Z", "+00:00"))
    except ValueError:
        return None
    return (now - created).total_seconds() / 3600


def evaluate(pool: Pool, now: datetime, prev: dict | None = None) -> list[Finding]:
    """Transparent rules. Every threshold is stated in the receipt so a
    reader can disagree with the rule, not with the arithmetic."""
    out: list[Finding] = []
    r = pool.reserve_usd
    v24 = pool.volume.get("h24")
    v1 = pool.volume.get("h1")
    pc1 = pool.price_change.get("h1")
    pc24 = pool.price_change.get("h24")

    # R1 volume churn: a day of volume many times the pool's liquidity.
    if r and v24 and r < 1_000_000 and v24 / r >= 10:
        out.append(Finding(
            "R1-volume-churn", "high" if v24 / r >= 30 else "medium",
            f"24h volume is {v24 / r:.1f}x the pool's liquidity",
            {"volume_h24_usd": round(v24), "reserve_usd": round(r),
             "ratio": round(v24 / r, 2), "threshold": "ratio >= 10 and reserve < $1,000,000"},
        ))

    # R2 thin-liquidity price spike.
    if r and pc1 is not None and r < 50_000 and abs(pc1) >= 75:
        out.append(Finding(
            "R2-thin-spike", "high",
            f"Price moved {pc1:+.1f}% in 1h on only ${r:,.0f} liquidity",
            {"price_change_h1_pct": pc1, "price_change_h24_pct": pc24,
             "reserve_usd": round(r), "threshold": "|h1 change| >= 75% and reserve < $50,000"},
        ))

    # R3 one-sided flow: buys or sells dominate the last hour.
    tx1 = pool.tx.get("h1") or {}
    buys, sells = tx1.get("buys") or 0, tx1.get("sells") or 0
    if buys + sells >= 50 and min(buys, sells) >= 0:
        hi, lo = max(buys, sells), max(min(buys, sells), 1)
        if hi / lo >= 4:
            side = "buys" if buys > sells else "sells"
            out.append(Finding(
                "R3-one-sided-flow", "medium",
                f"{side.capitalize()} outnumber the other side {hi / lo:.1f}:1 in the last hour",
                {"buys_h1": buys, "sells_h1": sells, "ratio": round(hi / lo, 2),
                 "threshold": "ratio >= 4 and >= 50 tx in 1h"},
            ))

    # R4 valuation far above the liquidity that backs it.
    if r and pool.fdv_usd and r > 0 and pool.fdv_usd / r >= 50:
        out.append(Finding(
            "R4-fdv-vs-liquidity", "medium",
            f"FDV is {pool.fdv_usd / r:.0f}x the pool's liquidity",
            {"fdv_usd": round(pool.fdv_usd), "reserve_usd": round(r),
             "ratio": round(pool.fdv_usd / r, 1), "threshold": "FDV/reserve >= 50"},
        ))

    # R5 brand-new pool already trading more than its liquidity.
    age = _age_hours(pool, now)
    if age is not None and age <= 1 and r and v1 and v1 > 2 * r:
        out.append(Finding(
            "R5-new-pool-churn", "high",
            f"Pool is {age:.1f}h old and already traded {v1 / r:.1f}x its liquidity in 1h",
            {"age_hours": round(age, 2), "volume_h1_usd": round(v1),
             "reserve_usd": round(r), "threshold": "age <= 1h and volume_h1 > 2x reserve"},
        ))

    # R6 liquidity drained since our previous snapshot of this pool.
    if prev and r and prev.get("reserve_usd"):
        before = prev["reserve_usd"]
        if before >= 10_000 and r <= 0.7 * before:
            out.append(Finding(
                "R6-liquidity-drain", "high",
                f"Liquidity fell {(1 - r / before) * 100:.0f}% since our last snapshot",
                {"reserve_before_usd": round(before), "reserve_now_usd": round(r),
                 "previous_snapshot_utc": prev.get("seen_at"),
                 "threshold": "reserve drop >= 30% vs previous snapshot (was >= $10,000)"},
            ))
    return out


# ---------------------------------------------------------------- scan
def scan(client: CoinGecko, pages: int, state_path: Path) -> dict:
    now = datetime.now(timezone.utc)
    prev_state = {}
    if state_path.is_file():
        try:
            prev_state = json.loads(state_path.read_text())
        except json.JSONDecodeError:
            prev_state = {}

    pools: dict[str, Pool] = {}
    for kind, source in (("trending_pools", "trending"), ("new_pools", "new")):
        for page in range(1, pages + 1):
            for pool in parse_pools(client.pools(kind, page), source):
                pools.setdefault(pool.address, pool)

    receipts = []
    for pool in pools.values():
        findings = evaluate(pool, now, prev_state.get(pool.address))
        if findings:
            receipts.append({
                "pool": pool.name,
                "symbol": pool.base_symbol,
                "dex": pool.dex,
                "pool_address": pool.address,
                "base_mint": pool.base_mint,
                "source_list": pool.source,
                "reserve_usd": pool.reserve_usd,
                "fdv_usd": pool.fdv_usd,
                "price_usd": pool.price_usd,
                "pool_created_at": pool.created_at,
                "links": {"geckoterminal": pool.geckoterminal_url,
                          "solscan_token": pool.solscan_url},
                "findings": [
                    {"rule": f.rule, "severity": f.severity,
                     "headline": f.headline, "evidence": f.evidence}
                    for f in findings
                ],
            })
    sev_rank = {"high": 0, "medium": 1, "low": 2}
    receipts.sort(key=lambda x: (
        min(sev_rank[f["severity"]] for f in x["findings"]),
        -(x["reserve_usd"] or 0),
    ))

    new_state = dict(prev_state)
    for pool in pools.values():
        new_state[pool.address] = {
            "reserve_usd": pool.reserve_usd,
            "seen_at": now.isoformat(),
            "name": pool.name,
        }
    state_path.parent.mkdir(parents=True, exist_ok=True)
    state_path.write_text(json.dumps(new_state, indent=1))

    return {
        "generated_at_utc": now.isoformat(),
        "network": "solana",
        "attribution": ATTRIBUTION,
        "api_calls": client.calls,
        "pools_scanned": len(pools),
        "pools_flagged": len(receipts),
        "verdict": (
            f"{len(receipts)} of {len(pools)} pools crossed an anomaly threshold."
            if receipts else
            f"No anomaly: 0 of {len(pools)} pools crossed any threshold."
        ),
        "receipts": receipts,
    }


def render_markdown(report: dict) -> str:
    lines = [
        "# TailReceipt scan — Solana long-tail pools",
        "",
        f"- Generated: {report['generated_at_utc']}",
        f"- Pools scanned: {report['pools_scanned']} · flagged: {report['pools_flagged']}",
        f"- Verdict: **{report['verdict']}**",
        f"- {report['attribution']}",
        "",
        "Rules are transparent heuristics, not financial advice. Every receipt "
        "states its threshold so the arithmetic can be checked.",
        "",
    ]
    for rec in report["receipts"]:
        lines += [
            f"## {rec['pool']} ({rec['dex']})",
            "",
            f"- Reserve: ${rec['reserve_usd']:,.0f}" if rec["reserve_usd"] else "- Reserve: n/a",
            f"- Pool: `{rec['pool_address']}` · [GeckoTerminal]({rec['links']['geckoterminal']})"
            + (f" · [Solscan]({rec['links']['solscan_token']})" if rec["links"]["solscan_token"] else ""),
        ]
        for f in rec["findings"]:
            lines.append(f"- **[{f['severity'].upper()}] {f['rule']}** — {f['headline']}")
            lines.append(f"  - evidence: `{json.dumps(f['evidence'])}`")
        lines.append("")
    if not report["receipts"]:
        lines.append("No receipts this scan. That is a result, not a failure.")
    return "\n".join(lines)


def render_html(report: dict) -> str:
    rows = []
    for rec in report["receipts"]:
        finds = "".join(
            f"<li><b class='{f['severity']}'>{f['severity'].upper()}</b> "
            f"{html.escape(f['rule'])} — {html.escape(f['headline'])}"
            f"<br><code>{html.escape(json.dumps(f['evidence']))}</code></li>"
            for f in rec["findings"]
        )
        reserve = f"${rec['reserve_usd']:,.0f}" if rec["reserve_usd"] else "n/a"
        rows.append(
            f"<section><h2>{html.escape(rec['pool'])} <small>{html.escape(rec['dex'])}</small></h2>"
            f"<p>Reserve {reserve} · <a href='{rec['links']['geckoterminal']}'>GeckoTerminal</a>"
            + (f" · <a href='{rec['links']['solscan_token']}'>Solscan</a>" if rec["links"]["solscan_token"] else "")
            + f"</p><ul>{finds}</ul></section>"
        )
    body = "".join(rows) or "<p>No receipts this scan. That is a result, not a failure.</p>"
    return f"""<!doctype html><html><head><meta charset="utf-8">
<title>TailReceipt — Solana long-tail anomaly scout</title>
<style>body{{font-family:system-ui,sans-serif;max-width:860px;margin:2rem auto;padding:0 1rem;background:#0b0f14;color:#e6edf3}}
a{{color:#7ee787}}section{{border:1px solid #26313d;border-radius:12px;padding:1rem 1.2rem;margin:1rem 0}}
code{{color:#9fb3c8;font-size:.85em}}.high{{color:#ff7b72}}.medium{{color:#f2cc60}}small{{color:#9fb3c8}}</style></head>
<body><h1>🧾 TailReceipt</h1>
<p>Solana long-tail anomaly scout · {html.escape(report['generated_at_utc'])}</p>
<p><b>{html.escape(report['verdict'])}</b></p>{body}
<footer><p>{html.escape(report['attribution'])} · Rules are heuristics, not financial advice.</p></footer>
</body></html>"""


# ---------------------------------------------------------------- cli
def cmd_scan(args) -> int:
    client = CoinGecko(load_api_key())
    report = scan(client, args.pages, Path(args.state))
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    stamp = report["generated_at_utc"].replace(":", "").replace("-", "")[:15]
    (out / f"receipts-{stamp}.json").write_text(json.dumps(report, indent=1))
    (out / f"receipts-{stamp}.md").write_text(render_markdown(report))
    (out / "index.html").write_text(render_html(report))
    print(report["verdict"])
    print(f"API calls: {report['api_calls']} · wrote {out}/receipts-{stamp}.json/.md and index.html")
    for rec in report["receipts"][:10]:
        top = rec["findings"][0]
        print(f"  [{top['severity'].upper()}] {rec['pool']} — {top['headline']}")
    print(ATTRIBUTION)
    return 0


def cmd_watch(args) -> int:
    while True:
        try:
            cmd_scan(args)
        except CoinGeckoError as e:
            print(f"scan failed: {e}", file=sys.stderr)
        print(f"sleeping {args.interval}s (Ctrl-C to stop)")
        time.sleep(args.interval)


def cmd_serve(args) -> int:
    client = CoinGecko(load_api_key())
    cache: dict = {"report": None, "at": 0.0}

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):  # noqa: N802
            if time.time() - cache["at"] > args.refresh:
                cache["report"] = scan(client, args.pages, Path(args.state))
                cache["at"] = time.time()
            body = render_html(cache["report"]).encode()
            self.send_response(200)
            self.send_header("content-type", "text/html; charset=utf-8")
            self.send_header("content-length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *a):  # keep stdout clean
            pass

    print(f"TailReceipt demo on http://127.0.0.1:{args.port} (refresh {args.refresh}s)")
    HTTPServer(("127.0.0.1", args.port), Handler).serve_forever()
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    for name in ("scan", "watch", "serve"):
        sp = sub.add_parser(name)
        sp.add_argument("--pages", type=int, default=2,
                        help="pages per list (20 pools each), default 2")
        sp.add_argument("--out", default="out")
        sp.add_argument("--state", default="out/state.json",
                        help="snapshot memory for liquidity-drain detection")
        if name == "watch":
            sp.add_argument("--interval", type=int, default=900)
        if name == "serve":
            sp.add_argument("--port", type=int, default=8787)
            sp.add_argument("--refresh", type=int, default=300)
    args = p.parse_args(argv)
    try:
        return {"scan": cmd_scan, "watch": cmd_watch, "serve": cmd_serve}[args.cmd](args)
    except CoinGeckoError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
