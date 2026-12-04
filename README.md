# AI Engineering Takeaways

Practical AI engineering principles with reproducible code examples.

| # | Topic | Example |
|---|---|---|
| 001 | Deterministic-first AI engineering | [Code and explanation](001-deterministic-first/) |
| 002 | Cache-aware context assembly | [Live API benchmark](002-cache-aware-context-assembly/) |
| 003 | Deterministic tests + DeepEval | [Regression example](003-deepeval/) |

## Run locally

```sh
python 001-deterministic-first/example.py
# Set OPENAI_API_KEY before running the paid benchmark:
uv run --with openai 002-cache-aware-context-assembly/example.py --pairs 6
```

Examples use synthetic data. The live cache benchmark records provider-reported token usage, end-to-end latency, classification accuracy and estimated cost. [First measured run](002-cache-aware-context-assembly/README.md#measured-results--run-001): 59.75% lower estimated cost and 36.32% lower median latency across six requests per arm.
