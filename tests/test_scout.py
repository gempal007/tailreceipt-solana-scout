"""Unit tests with a synthetic fixture (labelled test data, never market data)."""
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from scout import Pool, evaluate, parse_pools  # noqa: E402

NOW = datetime(2026, 12, 12, 12, 0, tzinfo=timezone.utc)


def pool(**kw):
    base = dict(address="PoolAddr111", name="TEST / SOL", dex="raydium",
                base_mint="Mint111", base_symbol="TEST",
                reserve_usd=500_000, fdv_usd=2_000_000, price_usd=0.01,
                created_at="2026-01-01T00:00:00Z",
                volume={"h1": 1_000, "h24": 20_000},
                price_change={"h1": 1.0, "h24": 2.0},
                tx={"h1": {"buys": 30, "sells": 28}}, source="trending")
    base.update(kw)
    return Pool(**base)


def rules(findings):
    return {f.rule for f in findings}


def test_calm_pool_no_findings():
    assert evaluate(pool(), NOW) == []


def test_volume_churn():
    f = evaluate(pool(volume={"h1": 0, "h24": 6_000_000}), NOW)
    assert "R1-volume-churn" in rules(f)


def test_thin_spike():
    f = evaluate(pool(reserve_usd=20_000, price_change={"h1": -80.0, "h24": -90.0}), NOW)
    assert "R2-thin-spike" in rules(f)


def test_one_sided_flow():
    f = evaluate(pool(tx={"h1": {"buys": 200, "sells": 10}}), NOW)
    assert "R3-one-sided-flow" in rules(f)


def test_fdv_vs_liquidity():
    f = evaluate(pool(reserve_usd=10_000, fdv_usd=5_000_000), NOW)
    assert "R4-fdv-vs-liquidity" in rules(f)


def test_new_pool_churn():
    f = evaluate(pool(created_at="2026-12-12T11:00:00Z", reserve_usd=5_000,
                      volume={"h1": 12_000, "h24": 12_000}), NOW)
    assert "R5-new-pool-churn" in rules(f)


def test_liquidity_drain_vs_snapshot():
    prev = {"reserve_usd": 100_000, "seen_at": "2026-12-12T10:00:00+00:00"}
    f = evaluate(pool(reserve_usd=50_000), NOW, prev)
    assert "R6-liquidity-drain" in rules(f)
    assert evaluate(pool(reserve_usd=95_000), NOW, prev) == [] or \
        "R6-liquidity-drain" not in rules(evaluate(pool(reserve_usd=95_000), NOW, prev))


def test_parse_pools_shape():
    payload = {
        "data": [{
            "attributes": {"address": "P1", "name": "ABC / SOL",
                           "reserve_in_usd": "12345.6", "fdv_usd": "999",
                           "base_token_price_usd": "0.5",
                           "pool_created_at": "2026-12-01T00:00:00Z",
                           "volume_usd": {"h24": "100"}, "price_change_percentage": {"h1": "3"},
                           "transactions": {"h1": {"buys": 1, "sells": 2}}},
            "relationships": {
                "base_token": {"data": {"id": "solana_MintABC", "type": "token"}},
                "dex": {"data": {"id": "orca", "type": "dex"}}},
        }],
        "included": [{"type": "token", "id": "solana_MintABC",
                      "attributes": {"address": "MintABC", "symbol": "ABC"}}],
    }
    pools = parse_pools(payload, "trending")
    assert len(pools) == 1
    assert pools[0].base_symbol == "ABC" and pools[0].dex == "orca"
    assert pools[0].reserve_usd == 12345.6
