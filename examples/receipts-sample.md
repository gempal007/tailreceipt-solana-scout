# TailReceipt scan — Solana long-tail pools

- Generated: 2026-12-12T10:16:10.882499+00:00
- Pools scanned: 80 · flagged: 29
- Verdict: **29 of 80 pools crossed an anomaly threshold.**
- Data provided by CoinGecko (https://www.coingecko.com/en/api)

Rules are transparent heuristics, not financial advice. Every receipt states its threshold so the arithmetic can be checked.

## PREDICT / SOL (pumpswap)

- Reserve: $193,991
- Pool: `4P1nKjnW8enijMRD7r9ueJT4ZuKrfRddC7K5boqTdyUy` · [GeckoTerminal](https://www.geckoterminal.com/solana/pools/4P1nKjnW8enijMRD7r9ueJT4ZuKrfRddC7K5boqTdyUy) · [Solscan](https://solscan.io/token/7x7gRqz2khJiixmJHwo5VhrKZ3CRHRfLhY9DXrWg17RS)
- **[HIGH] R1-volume-churn** — 24h volume is 185.2x the pool's liquidity
  - evidence: `{"volume_h24_usd": 35928167, "reserve_usd": 193991, "ratio": 185.2, "threshold": "ratio >= 10 and reserve < $1,000,000"}`
- **[MEDIUM] R3-one-sided-flow** — Buys outnumber the other side 5.0:1 in the last hour
  - evidence: `{"buys_h1": 4451, "sells_h1": 882, "ratio": 5.05, "threshold": "ratio >= 4 and >= 50 tx in 1h"}`

## CALYPSO / ANT (pumpswap)

- Reserve: $130,478
- Pool: `5enUU5Q6FZhMa643KRhX2UrXyfs4dtCrvj9S4uSEEGCh` · [GeckoTerminal](https://www.geckoterminal.com/solana/pools/5enUU5Q6FZhMa643KRhX2UrXyfs4dtCrvj9S4uSEEGCh) · [Solscan](https://solscan.io/token/HSvdX4Z7UfMDcPtVZQtMNSDqchJqs6FAygCXuHCkpump)
- **[HIGH] R1-volume-churn** — 24h volume is 54.4x the pool's liquidity
  - evidence: `{"volume_h24_usd": 7092787, "reserve_usd": 130478, "ratio": 54.36, "threshold": "ratio >= 10 and reserve < $1,000,000"}`

## Punch / SOL (meteora)

- Reserve: $79,252
- Pool: `AaCGocTxrRjqqRPsncCAYBGZJPS2faqsJzdpDizFufss` · [GeckoTerminal](https://www.geckoterminal.com/solana/pools/AaCGocTxrRjqqRPsncCAYBGZJPS2faqsJzdpDizFufss) · [Solscan](https://solscan.io/token/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump)
- **[HIGH] R1-volume-churn** — 24h volume is 32.2x the pool's liquidity
  - evidence: `{"volume_h24_usd": 2549748, "reserve_usd": 79252, "ratio": 32.17, "threshold": "ratio >= 10 and reserve < $1,000,000"}`

## BEAT / SOL (pumpswap)

- Reserve: $66,737
- Pool: `12y22NrWKkEM7evms59xr8VFcBoLu1aqspmtv77DQXv2` · [GeckoTerminal](https://www.geckoterminal.com/solana/pools/12y22NrWKkEM7evms59xr8VFcBoLu1aqspmtv77DQXv2) · [Solscan](https://solscan.io/token/3yEaiiDXzAsvSkEpoksMH6UPMhoMym1bwDTfqyd4pump)
- **[HIGH] R1-volume-churn** — 24h volume is 88.6x the pool's liquidity
  - evidence: `{"volume_h24_usd": 5914053, "reserve_usd": 66737, "ratio": 88.62, "threshold": "ratio >= 10 and reserve < $1,000,000"}`

## TA / SOL (pumpswap)

- Reserve: $40,478
- Pool: `45YzTFoNHrkgvg2UDmCGGALhYcarVXutu3C3Y4bwBkWX` · [GeckoTerminal](https://www.geckoterminal.com/solana/pools/45YzTFoNHrkgvg2UDmCGGALhYcarVXutu3C3Y4bwBkWX) · [Solscan](https://solscan.io/token/Hmonn6V5txqdG5sgjQs4nWLRFhqT3oySh1iC4j78urPU)
- **[HIGH] R1-volume-churn** — 24h volume is 107.6x the pool's liquidity
  - evidence: `{"volume_h24_usd": 4355631, "reserve_usd": 40478, "ratio": 107.6, "threshold": "ratio >= 10 and reserve < $1,000,000"}`

## Oyakata / SOL (meteora-damm-v2)

- Reserve: $30,733
- Pool: `BB2mC7h62LnaFF6wiozWzRW5E8quziTr1qGpEjn6uVVg` · [GeckoTerminal](https://www.geckoterminal.com/solana/pools/BB2mC7h62LnaFF6wiozWzRW5E8quziTr1qGpEjn6uVVg) · [Solscan](https://solscan.io/token/AR53qSPTRMQJfGGFS9CeihnsxU4ayZZpiaRhdQq2ueF6)
- **[HIGH] R5-new-pool-churn** — Pool is 0.0h old and already traded 2.1x its liquidity in 1h
  - evidence: `{"age_hours": 0.03, "volume_h1_usd": 63310, "reserve_usd": 30733, "threshold": "age <= 1h and volume_h1 > 2x reserve"}`

## パンチ / SOL (pumpswap)

- Reserve: $13,274
- Pool: `8M5d7mEbAaGd6TZaQU96M15XHqevJAe8iUdHvdqazdjJ` · [GeckoTerminal](https://www.geckoterminal.com/solana/pools/8M5d7mEbAaGd6TZaQU96M15XHqevJAe8iUdHvdqazdjJ) · [Solscan](https://solscan.io/token/7gMi7ypUFGjyEcydydprhKpMoP89xHxbQGMcoZfapump)
- **[HIGH] R1-volume-churn** — 24h volume is 85.9x the pool's liquidity
  - evidence: `{"volume_h24_usd": 1140185, "reserve_usd": 13274, "ratio": 85.89, "threshold": "ratio >= 10 and reserve < $1,000,000"}`

## Koji / SOL (pumpswap)

- Reserve: $9,786
- Pool: `7MhS2vr9PiB1JhAwHUzuesNTrVxmkwVrwyED9YvPPD1K` · [GeckoTerminal](https://www.geckoterminal.com/solana/pools/7MhS2vr9PiB1JhAwHUzuesNTrVxmkwVrwyED9YvPPD1K) · [Solscan](https://solscan.io/token/24DAbYi94FaFHLHk4JQpD6oGpTRh1Gs6X3WBuRWQpump)
- **[HIGH] R1-volume-churn** — 24h volume is 50.3x the pool's liquidity
  - evidence: `{"volume_h24_usd": 492222, "reserve_usd": 9786, "ratio": 50.3, "threshold": "ratio >= 10 and reserve < $1,000,000"}`

## FOOL / WBTC (pumpswap)

- Reserve: $9,344
- Pool: `2PjSpnqGmGenm3MaXrLFTmJXjf4w5kesiZQouvyz6q7V` · [GeckoTerminal](https://www.geckoterminal.com/solana/pools/2PjSpnqGmGenm3MaXrLFTmJXjf4w5kesiZQouvyz6q7V) · [Solscan](https://solscan.io/token/G4UACkXKz47Czs2NF9yBL72a5KUo8XSd1bjDDi6mETCH)
- **[HIGH] R1-volume-churn** — 24h volume is 133.8x the pool's liquidity
  - evidence: `{"volume_h24_usd": 1249872, "reserve_usd": 9344, "ratio": 133.77, "threshold": "ratio >= 10 and reserve < $1,000,000"}`

## $GOAT / SOL (pump-fun)

- Reserve: $4,668
- Pool: `6oWt358xFJNfugJiyzGFHgxse6RMnghUgWv4S8ydadyn` · [GeckoTerminal](https://www.geckoterminal.com/solana/pools/6oWt358xFJNfugJiyzGFHgxse6RMnghUgWv4S8ydadyn) · [Solscan](https://solscan.io/token/CbNiRCkebetYUZsAKyvGUwXE2YoKoq88dBC9obfKpump)
- **[HIGH] R2-thin-spike** — Price moved +308.5% in 1h on only $4,668 liquidity
  - evidence: `{"price_change_h1_pct": 308.521, "price_change_h24_pct": 308.521, "reserve_usd": 4668, "threshold": "|h1 change| >= 75% and reserve < $50,000"}`

## Rudolph / SOL (pump-fun)

- Reserve: $2,886
- Pool: `3bTS3y7qWEFsVj96V6iyVfG63L6vur283ZGAeGcWCk5E` · [GeckoTerminal](https://www.geckoterminal.com/solana/pools/3bTS3y7qWEFsVj96V6iyVfG63L6vur283ZGAeGcWCk5E) · [Solscan](https://solscan.io/token/AE1MY1jXPtFJYnunDteJCNdb3exBxPVoB5thSB6wpump)
- **[HIGH] R2-thin-spike** — Price moved +137.6% in 1h on only $2,886 liquidity
  - evidence: `{"price_change_h1_pct": 137.554, "price_change_h24_pct": 137.554, "reserve_usd": 2886, "threshold": "|h1 change| >= 75% and reserve < $50,000"}`

## DOOM / SOL (pump-fun)

- Reserve: $1,974
- Pool: `2bSsCHKHb7dx27QHg14vFEX8LoAonkUXrCJemSeujZmz` · [GeckoTerminal](https://www.geckoterminal.com/solana/pools/2bSsCHKHb7dx27QHg14vFEX8LoAonkUXrCJemSeujZmz) · [Solscan](https://solscan.io/token/Dr2bmgAEjySUPA2XzpjpXKHpey6f28LrKChQ6AoTVdqL)
- **[HIGH] R5-new-pool-churn** — Pool is 0.0h old and already traded 5.2x its liquidity in 1h
  - evidence: `{"age_hours": 0.02, "volume_h1_usd": 10326, "reserve_usd": 1974, "threshold": "age <= 1h and volume_h1 > 2x reserve"}`

## CASPER / SOL (pump-fun)

- Reserve: $975
- Pool: `4B7zZDUjd7uiXy6CqCoGxSTz4XjnQScHfkRC7WcbFPYa` · [GeckoTerminal](https://www.geckoterminal.com/solana/pools/4B7zZDUjd7uiXy6CqCoGxSTz4XjnQScHfkRC7WcbFPYa) · [Solscan](https://solscan.io/token/E3cuLEfqGu8HWsJor85WcY4FdSCxjk4VFp3szdmrpump)
- **[HIGH] R2-thin-spike** — Price moved -81.9% in 1h on only $975 liquidity
  - evidence: `{"price_change_h1_pct": -81.924, "price_change_h24_pct": -81.924, "reserve_usd": 975, "threshold": "|h1 change| >= 75% and reserve < $50,000"}`

## Christmax / SOL (raydium-launchlab)

- Reserve: $740
- Pool: `BhRQFPNWYc8zKasqG6tmySfMUxoqxkLsMr5tKD6SR3qn` · [GeckoTerminal](https://www.geckoterminal.com/solana/pools/BhRQFPNWYc8zKasqG6tmySfMUxoqxkLsMr5tKD6SR3qn) · [Solscan](https://solscan.io/token/6wfRkVpj6dhHQzToKa7Ye3hUSVd3bkA2M1ueN3Kh5rLF)
- **[HIGH] R2-thin-spike** — Price moved +119.4% in 1h on only $740 liquidity
  - evidence: `{"price_change_h1_pct": 119.371, "price_change_h24_pct": 119.371, "reserve_usd": 740, "threshold": "|h1 change| >= 75% and reserve < $50,000"}`

## CASPER / SOL (pump-fun)

- Reserve: $215
- Pool: `HohLC856nWtj4dxQHyAuiTapWz55c2aiFb5Tmk3zYCka` · [GeckoTerminal](https://www.geckoterminal.com/solana/pools/HohLC856nWtj4dxQHyAuiTapWz55c2aiFb5Tmk3zYCka) · [Solscan](https://solscan.io/token/FXMcroHGRrSX5rDu3nGBG8QzckP1izwk1J2vBVgXpump)
- **[HIGH] R2-thin-spike** — Price moved -83.4% in 1h on only $215 liquidity
  - evidence: `{"price_change_h1_pct": -83.375, "price_change_h24_pct": -83.375, "reserve_usd": 215, "threshold": "|h1 change| >= 75% and reserve < $50,000"}`

## RICK / SOL (pump-fun)

- Reserve: $18
- Pool: `GdWJJPwcWedaYMp3Xpcf9RoaN9kEUsNVm35XdbozojBX` · [GeckoTerminal](https://www.geckoterminal.com/solana/pools/GdWJJPwcWedaYMp3Xpcf9RoaN9kEUsNVm35XdbozojBX) · [Solscan](https://solscan.io/token/DvXPj4q5uktYuC1Mdr57zWvWBdcbAi16cLtPgsFzpump)
- **[MEDIUM] R1-volume-churn** — 24h volume is 27.0x the pool's liquidity
  - evidence: `{"volume_h24_usd": 497, "reserve_usd": 18, "ratio": 27.0, "threshold": "ratio >= 10 and reserve < $1,000,000"}`
- **[HIGH] R2-thin-spike** — Price moved -99.2% in 1h on only $18 liquidity
  - evidence: `{"price_change_h1_pct": -99.195, "price_change_h24_pct": -99.195, "reserve_usd": 18, "threshold": "|h1 change| >= 75% and reserve < $50,000"}`
- **[HIGH] R5-new-pool-churn** — Pool is 0.0h old and already traded 27.0x its liquidity in 1h
  - evidence: `{"age_hours": 0.03, "volume_h1_usd": 497, "reserve_usd": 18, "threshold": "age <= 1h and volume_h1 > 2x reserve"}`

## uinhim / SOL (pump-fun)

- Reserve: $14
- Pool: `41Mcd8ELGzrqXDcHCUbZWQDzfVVmMB1HWHWVb49rtcuD` · [GeckoTerminal](https://www.geckoterminal.com/solana/pools/41Mcd8ELGzrqXDcHCUbZWQDzfVVmMB1HWHWVb49rtcuD) · [Solscan](https://solscan.io/token/7ba2vuoBtBQRKWua84U4xYZVH4GH46fdh6VzNaK5pump)
- **[MEDIUM] R1-volume-churn** — 24h volume is 26.5x the pool's liquidity
  - evidence: `{"volume_h24_usd": 364, "reserve_usd": 14, "ratio": 26.5, "threshold": "ratio >= 10 and reserve < $1,000,000"}`
- **[HIGH] R2-thin-spike** — Price moved -98.6% in 1h on only $14 liquidity
  - evidence: `{"price_change_h1_pct": -98.61, "price_change_h24_pct": -98.61, "reserve_usd": 14, "threshold": "|h1 change| >= 75% and reserve < $50,000"}`
- **[HIGH] R5-new-pool-churn** — Pool is 0.0h old and already traded 26.5x its liquidity in 1h
  - evidence: `{"age_hours": 0.02, "volume_h1_usd": 364, "reserve_usd": 14, "threshold": "age <= 1h and volume_h1 > 2x reserve"}`

## OTC / SOL (pumpswap)

- Reserve: $6
- Pool: `FhknWmRWyC5peeMfH7rDEbKbHmCqTdJLWhNGcvDq5PHm` · [GeckoTerminal](https://www.geckoterminal.com/solana/pools/FhknWmRWyC5peeMfH7rDEbKbHmCqTdJLWhNGcvDq5PHm) · [Solscan](https://solscan.io/token/F6bt9dri1VGJv9rKVhsDsN8yi9pcsjxzmi6acEP2pump)
- **[MEDIUM] R1-volume-churn** — 24h volume is 23.0x the pool's liquidity
  - evidence: `{"volume_h24_usd": 141, "reserve_usd": 6, "ratio": 22.99, "threshold": "ratio >= 10 and reserve < $1,000,000"}`
- **[HIGH] R2-thin-spike** — Price moved -96.3% in 1h on only $6 liquidity
  - evidence: `{"price_change_h1_pct": -96.303, "price_change_h24_pct": -96.303, "reserve_usd": 6, "threshold": "|h1 change| >= 75% and reserve < $50,000"}`
- **[HIGH] R5-new-pool-churn** — Pool is 0.0h old and already traded 23.0x its liquidity in 1h
  - evidence: `{"age_hours": 0.01, "volume_h1_usd": 141, "reserve_usd": 6, "threshold": "age <= 1h and volume_h1 > 2x reserve"}`

## HANS / SOL (pump-fun)

- Reserve: $5
- Pool: `82PA2r4iDQXBgywBgeQmocJoSPpaPyVgYbjJZqprswAn` · [GeckoTerminal](https://www.geckoterminal.com/solana/pools/82PA2r4iDQXBgywBgeQmocJoSPpaPyVgYbjJZqprswAn) · [Solscan](https://solscan.io/token/9W8sr4tk3FPMUaNnajc71FNvYNyMQ65BdHAvppRppump)
- **[HIGH] R1-volume-churn** — 24h volume is 83.8x the pool's liquidity
  - evidence: `{"volume_h24_usd": 425, "reserve_usd": 5, "ratio": 83.82, "threshold": "ratio >= 10 and reserve < $1,000,000"}`
- **[HIGH] R2-thin-spike** — Price moved -99.7% in 1h on only $5 liquidity
  - evidence: `{"price_change_h1_pct": -99.656, "price_change_h24_pct": -99.656, "reserve_usd": 5, "threshold": "|h1 change| >= 75% and reserve < $50,000"}`
- **[HIGH] R5-new-pool-churn** — Pool is 0.0h old and already traded 83.8x its liquidity in 1h
  - evidence: `{"age_hours": 0.03, "volume_h1_usd": 425, "reserve_usd": 5, "threshold": "age <= 1h and volume_h1 > 2x reserve"}`

## WOW / SOL (meteora-damm-v2)

- Reserve: $0
- Pool: `F4sntuTppHmtPHehyD6k2t4hv9qSVQqPFrchcdGz7oaT` · [GeckoTerminal](https://www.geckoterminal.com/solana/pools/F4sntuTppHmtPHehyD6k2t4hv9qSVQqPFrchcdGz7oaT) · [Solscan](https://solscan.io/token/6SkEi5FmK6PmRp6k6h7fMYHBcaAxwvWXz5SLeahzQove)
- **[MEDIUM] R4-fdv-vs-liquidity** — FDV is 700238x the pool's liquidity
  - evidence: `{"fdv_usd": 12184, "reserve_usd": 0, "ratio": 700237.6, "threshold": "FDV/reserve >= 50"}`
- **[HIGH] R5-new-pool-churn** — Pool is 0.0h old and already traded 8.1x its liquidity in 1h
  - evidence: `{"age_hours": 0.03, "volume_h1_usd": 0, "reserve_usd": 0, "threshold": "age <= 1h and volume_h1 > 2x reserve"}`

## WOW / SOL (pumpswap)

- Reserve: $0
- Pool: `8nctebjGwmePJUFQby6oDAtQLG7bRZAjNupmPesTAYsf` · [GeckoTerminal](https://www.geckoterminal.com/solana/pools/8nctebjGwmePJUFQby6oDAtQLG7bRZAjNupmPesTAYsf) · [Solscan](https://solscan.io/token/6SkEi5FmK6PmRp6k6h7fMYHBcaAxwvWXz5SLeahzQove)
- **[HIGH] R1-volume-churn** — 24h volume is 21527420.1x the pool's liquidity
  - evidence: `{"volume_h24_usd": 30817, "reserve_usd": 0, "ratio": 21527420.14, "threshold": "ratio >= 10 and reserve < $1,000,000"}`
- **[MEDIUM] R4-fdv-vs-liquidity** — FDV is 35584061x the pool's liquidity
  - evidence: `{"fdv_usd": 50939, "reserve_usd": 0, "ratio": 35584061.3, "threshold": "FDV/reserve >= 50"}`
- **[HIGH] R5-new-pool-churn** — Pool is 0.0h old and already traded 21527420.1x its liquidity in 1h
  - evidence: `{"age_hours": 0.03, "volume_h1_usd": 30817, "reserve_usd": 0, "threshold": "age <= 1h and volume_h1 > 2x reserve"}`

## Punch / SOL (pumpswap)

- Reserve: $336,800
- Pool: `A6KHMiFzn9AM7VKBtVP4fZNY9bCo2jP63R9dphaW1vrq` · [GeckoTerminal](https://www.geckoterminal.com/solana/pools/A6KHMiFzn9AM7VKBtVP4fZNY9bCo2jP63R9dphaW1vrq) · [Solscan](https://solscan.io/token/NV2RYH954cTJ3ckFUpvfqaQXU4ARqqDH3562nFSpump)
- **[MEDIUM] R1-volume-churn** — 24h volume is 23.3x the pool's liquidity
  - evidence: `{"volume_h24_usd": 7831235, "reserve_usd": 336800, "ratio": 23.25, "threshold": "ratio >= 10 and reserve < $1,000,000"}`

## TWO / SOL (pumpswap)

- Reserve: $102,133
- Pool: `HdngvFTYVLFETcmv5ND3G3upH4yNR5r6NLyFUJtYD5mo` · [GeckoTerminal](https://www.geckoterminal.com/solana/pools/HdngvFTYVLFETcmv5ND3G3upH4yNR5r6NLyFUJtYD5mo) · [Solscan](https://solscan.io/token/7jHGjfwer6d7eMjvPuHJdxpRxsQk7TDZ7BxVyHEFpump)
- **[MEDIUM] R1-volume-churn** — 24h volume is 17.1x the pool's liquidity
  - evidence: `{"volume_h24_usd": 1746438, "reserve_usd": 102133, "ratio": 17.1, "threshold": "ratio >= 10 and reserve < $1,000,000"}`

## QEPE / WBTC (pumpswap)

- Reserve: $50,071
- Pool: `ctAdHpqLb6XFdKMjhKHRnv28uP6pe3f66ABUDv7CKhG` · [GeckoTerminal](https://www.geckoterminal.com/solana/pools/ctAdHpqLb6XFdKMjhKHRnv28uP6pe3f66ABUDv7CKhG) · [Solscan](https://solscan.io/token/A5uLjxNRJEJeR7gUGYGJJePXkFC6Wijq7neJnh3s5AaL)
- **[MEDIUM] R1-volume-churn** — 24h volume is 10.3x the pool's liquidity
  - evidence: `{"volume_h24_usd": 513509, "reserve_usd": 50071, "ratio": 10.26, "threshold": "ratio >= 10 and reserve < $1,000,000"}`

## PUNCH / STONK (raydium)

- Reserve: $23,614
- Pool: `DigUmC14GLt7egv9Tg37qrb4AggPoytumMQd1zNK3PEM` · [GeckoTerminal](https://www.geckoterminal.com/solana/pools/DigUmC14GLt7egv9Tg37qrb4AggPoytumMQd1zNK3PEM) · [Solscan](https://solscan.io/token/9PjVeywZNMR8prDYZy29eDxeQdEcsP52dwXyKi6LEZMc)
- **[MEDIUM] R1-volume-churn** — 24h volume is 26.1x the pool's liquidity
  - evidence: `{"volume_h24_usd": 615437, "reserve_usd": 23614, "ratio": 26.06, "threshold": "ratio >= 10 and reserve < $1,000,000"}`

## MERKLE / SOL (raydium)

- Reserve: $17,749
- Pool: `HBrSbaiVC3aMwbMLgz3HgjfmA2oftSoPShweqY1Bfq6M` · [GeckoTerminal](https://www.geckoterminal.com/solana/pools/HBrSbaiVC3aMwbMLgz3HgjfmA2oftSoPShweqY1Bfq6M) · [Solscan](https://solscan.io/token/HHUW3cWCeKFRZu754hpiL5K954pFLp3HXrmqhrypiTEB)
- **[MEDIUM] R1-volume-churn** — 24h volume is 20.4x the pool's liquidity
  - evidence: `{"volume_h24_usd": 362144, "reserve_usd": 17749, "ratio": 20.4, "threshold": "ratio >= 10 and reserve < $1,000,000"}`

## xSOL / USDC (meteora)

- Reserve: $16,933
- Pool: `6t5fJwGxmTy2gWiq6CiLw2roZc93UanvANypMYQYHKGh` · [GeckoTerminal](https://www.geckoterminal.com/solana/pools/6t5fJwGxmTy2gWiq6CiLw2roZc93UanvANypMYQYHKGh) · [Solscan](https://solscan.io/token/4sWNB8zGWHkh6UnmwiEtzNxL4XrN7uK9tosbESbJFfVs)
- **[MEDIUM] R4-fdv-vs-liquidity** — FDV is 85x the pool's liquidity
  - evidence: `{"fdv_usd": 1436346, "reserve_usd": 16933, "ratio": 84.8, "threshold": "FDV/reserve >= 50"}`

## bob / SOL (pumpswap)

- Reserve: $14,620
- Pool: `AhmnZve8AngAptHaQUxbxzKh47LnBGrUfY8WZS5MoT1G` · [GeckoTerminal](https://www.geckoterminal.com/solana/pools/AhmnZve8AngAptHaQUxbxzKh47LnBGrUfY8WZS5MoT1G) · [Solscan](https://solscan.io/token/A3H3i6NApqJhuW17dXV6jdfKcJPmrRdz9dyAufWBXqnD)
- **[MEDIUM] R1-volume-churn** — 24h volume is 21.4x the pool's liquidity
  - evidence: `{"volume_h24_usd": 313480, "reserve_usd": 14620, "ratio": 21.44, "threshold": "ratio >= 10 and reserve < $1,000,000"}`

## POINTLESS / SOL (meteora-damm-v2)

- Reserve: $1
- Pool: `Hmc8bAtU8ZwDk9Er5vCCA4zAB2V42FAaHX4DJ3QJL74U` · [GeckoTerminal](https://www.geckoterminal.com/solana/pools/Hmc8bAtU8ZwDk9Er5vCCA4zAB2V42FAaHX4DJ3QJL74U) · [Solscan](https://solscan.io/token/9dUhbG4z7kiui1FHNyjtAFerPe2X9UFEb9gKFvUZpump)
- **[MEDIUM] R4-fdv-vs-liquidity** — FDV is 34722x the pool's liquidity
  - evidence: `{"fdv_usd": 39619, "reserve_usd": 1, "ratio": 34722.0, "threshold": "FDV/reserve >= 50"}`
