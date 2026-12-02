# 001 — Deterministic-first AI engineering

Use AI to discover a failure pattern, then encode the verified pattern in tested software. In this synthetic example, a known error code maps to a diagnostic recommendation without a runtime model call. Unknown errors are escalated; no credentials are changed automatically.

Run from the repository root:

```sh
python 001-deterministic-first/example.py
```

The rule assumes a trusted, normalized error code. In production, verify the source, environment and actual credential expiry before taking action.

**Takeaway:** Use AI to discover; use deterministic software to execute validated rules.
