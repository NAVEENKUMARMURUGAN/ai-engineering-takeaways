# 002 — Cache-aware context assembly

A live A/B experiment, not a string-prefix simulation. The same synthetic operational runbook and classification workload are sent to the same pinned OpenAI model. The only intended content difference is the ordering of stable and volatile context; unique cache routing keys isolate the arms as far as the provider permits.

## Run
```bash
cd 002-cache-aware-context-assembly
uv run --with openai example.py --pairs 6
```
Set OPENAI_API_KEY in your environment first. This sends 12 paid API requests. Use only synthetic data. The model is GPT-4.1 mini (2025-04-14), selected to demonstrate legacy automatic prefix caching without the newer cache-write pricing model. Model availability may vary.

## Compare
- Dynamic-first: unique request metadata precedes the long runbook.
- Stable-first: unchanged runbook precedes unique metadata.
- Both: same fixed system instruction, same cases, same model and output cap. Alternating arm order, fresh experiment ID and cache routing keys reduce confounding; they do not guarantee physical cache isolation.
- Record actual API-reported cached tokens, request hit rate, cached-token share, classification accuracy, median end-to-end latency and estimated input/output cost. Raw per-request observations are saved to results.json.

The first request is included in totals; inspect later requests separately for steady-state behaviour. Cache hits are not guaranteed. Retention, routing, minimum prefix length and eviction matter. Repeat the experiment for more confidence; this is not a controlled latency laboratory. Rates default to illustrative GPT-4.1 mini USD prices; verify current pricing and override with CLI flags. Cost is estimated from usage, not a billing export. The first user-executed run is documented below. The synthetic runbook intentionally exceeds the minimum cacheable length.

References: [OpenAI prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching), [pricing](https://openai.com/api/pricing/).

**Takeaway:** Design context for reuse and measure actual cache behaviour, cost and task quality.

## Measured results — run 001

User-executed benchmark: 6 requests per arm, 12 total, GPT-4.1 mini pinned snapshot. [Raw observations](benchmarks/run-001.json).

| Metric | Dynamic-first | Stable-first |
|---|---:|---:|
| Cached token share | 0% | 79.73% |
| Requests with cached tokens | 0/6 | 5/6 |
| Median latency | 1.014 s | 0.645 s |
| Estimated cost (USD) | 0.0099656 | 0.0040112 |
| Accuracy | 6/6 | 6/6 |

Estimated cost fell 59.75%; median latency fell 36.32%. The first stable-first request was cold; subsequent requests each reused 3,968 tokens. This is one small synthetic run, not a production SLA or independently audited billing result. Separate routing keys and normal service variability may affect results. Costs use the script's configured rates; no retention-duration experiment was performed.
