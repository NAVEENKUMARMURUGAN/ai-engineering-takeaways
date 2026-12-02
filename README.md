# AI Engineering Takeaways

Practical AI engineering principles with reproducible code examples.

| # | Topic | Example |
|---|---|---|
| 001 | Deterministic-first AI engineering | [Code and explanation](001-deterministic-first/) |
| 002 | Cache-aware context assembly | [Live API benchmark](002-cache-aware-context-assembly/) |

## Run locally

```sh
python 001-deterministic-first/example.py
# Set OPENAI_API_KEY before running the paid benchmark:
uv run --with openai 002-cache-aware-context-assembly/example.py --pairs 6
```

Examples use synthetic data. The live cache benchmark records provider-reported token usage, end-to-end latency, classification accuracy and estimated cost. No live benchmark results have been published yet.
