# 003 — Deterministic tests + DeepEval

Do not ask an LLM judge to verify facts you can assert directly. Use code to validate tool calls, account identity and structured monetary values; use semantic evaluation for claims in generated prose.

## Run

From the repository root:

```sh
uv run --with pytest pytest 003-deepeval/test_contract.py -q
# Set OPENAI_API_KEY and optionally EVAL_MODEL before the paid judge run.
uv run --with deepeval deepeval test run 003-deepeval/test_semantics.py
```

The second command intentionally includes a faulty candidate and is expected to fail if the judge detects the unsupported claim. Judge scores are not guaranteed. Use only the baseline/paraphrase cases for a clean demonstration by selecting them with pytest-compatible filtering if supported by your installed CLI.

| Fixture | Contract | Semantic expectation |
|---|---|---|
| baseline | pass | pass |
| paraphrase | pass | pass |
| unsupported fee waiver | pass | faithfulness failure expected |
| wrong account | rejected | not evaluated |

The example uses replayed synthetic traces, not a live agent. The tool and account checks are fixture-level contracts, not proof of authorization in production. The structured amount check does not verify the amount in free text; production systems should render critical monetary amounts deterministically.

## Production application

Capture real agent traces with synthetic or approved redacted data; freeze the dataset and judge configuration; calibrate thresholds against human labels; repeat runs to estimate variance; review borderline failures. Enforce deterministic invariants on every PR. Use calibrated semantic gates for critical regressions, with broader evaluations before releases. Never treat a passing judge score as a safety guarantee. Pin dependency and judge versions for reproducibility; this educational example leaves dependencies unpinned.

No measured judge scores are claimed. See [DeepEval faithfulness](https://deepeval.com/docs/metrics-faithfulness) and [CI/CD](https://deepeval.com/docs/evaluation-unit-testing-in-ci-cd).
