# 005 — Beyond question-and-answer evaluation

A synthetic Wi-Fi troubleshooting example. No production data, API key or external dependencies.

The same user input, **"That didn't work either."**, requires different actions depending on the state.

| Captured state | Expected next action |
|---|---|
| Router restart failed; reconnecting Wi-Fi also failed; another device remains untested | Suggest checking another device |
| All three solutions have failed | Escalate to a human |

A question-and-answer dataset cannot distinguish these cases without context.

## Run

```sh
python 005-conversation-trace-replay/example.py
```

Expected output (the mock intentionally introduces regressions):

```text
baseline [True, True]
regressed [False, False]
```

Both unittest tests should pass: the baseline passes both cases and the deliberately broken candidate fails both.

## Adapt to a real agent

1. Capture the messages and state immediately before a model decision, including retrieved context and current input. Sanitize sensitive content before exporting any traces; use synthetic data for public examples.
2. Curate useful snapshots and independently label expected actions and state transitions.
3. Replace the mock `invoke` function with your real model adapter, passing the candidate system prompt and frozen inputs. Keep model configuration and tool outputs fixed for prompt-only comparisons.
4. Assert structured actions and state deterministically. Evaluate natural-language quality separately using a calibrated judge or human review.
5. Run both the baseline and candidate; inspect individual regressions, not just aggregate scores.

This minimal demo uses a deterministic mock, not an actual LLM or a response-quality judge. It demonstrates the replay harness and assertions, not measured model performance. The snapshots are illustrative, not real captured traces. Fixed-state replay cannot detect whether a changed prompt reaches the correct state; complement it with full multi-turn tests and sandboxed tools.
