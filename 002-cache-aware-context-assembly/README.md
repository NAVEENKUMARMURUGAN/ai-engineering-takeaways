# 002 — Cache-aware context assembly

Optimize reusable prefixes, not simply cache configuration. Place stable instructions and tool definitions ahead of request-specific context, preserving message semantics and provider requirements.

Run:

```sh
python 002-cache-aware-context-assembly/example.py
```

This dependency-free example measures shared **characters**, not model tokens or actual KV-cache hits. It demonstrates ordering only. Real cache reuse depends on exact token prefixes, provider minimum lengths, retention, routing and eviction.

For a live benchmark, run equivalent requests with the same model, workload and output limits; compare provider-reported cached input tokens, cache writes (if applicable), latency and billed cost. Repeat after cache expiry. Do not infer dollar savings from this offline demonstration.

References:
- [OpenAI prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching)
- [Anthropic prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)

**Takeaway:** Cache-aware context assembly is an engineering strategy.
