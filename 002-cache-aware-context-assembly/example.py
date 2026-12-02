"""Live A/B benchmark: OpenAI GPT-4.1-mini prompt caching."""
import argparse
import json
import statistics
import time
import uuid
from pathlib import Path

MODEL = "gpt-4.1-mini-2025-04-14"
# USD per million tokens; override with current rates for your account.
INPUT, CACHED, OUTPUT = 0.40, 0.10, 1.60
RUNBOOK = Path(__file__).with_name("runbook.txt").read_text()


def messages(run_id, request_id, stable_first, incident):
    common = f"Experiment: {run_id}\n{RUNBOOK}"
    request = f"Request ID: {request_id}\nIncident: {incident}"
    blocks = [common, request] if stable_first else [request, common]
    return [
        {"role": "system", "content": "Classify the incident using the supplied runbook. Return only AUTH, NETWORK, or UNKNOWN. Request IDs are metadata."},
        {"role": "user", "content": "\n\n".join(blocks)},
    ]


def cost(prompt, cached, completion, rates):
    normal, discounted, output = rates
    return ((prompt - cached)*normal + cached*discounted + completion*output)/1_000_000


def main():
    from openai import OpenAI
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pairs", type=int, default=6, choices=range(2, 21))
    parser.add_argument("--input-rate", type=float, default=INPUT)
    parser.add_argument("--cached-rate", type=float, default=CACHED)
    parser.add_argument("--output-rate", type=float, default=OUTPUT)
    parser.add_argument("--output", default="results.json")
    args = parser.parse_args()
    rates = (args.input_rate, args.cached_rate, args.output_rate)
    if any(rate < 0 for rate in rates):
        parser.error("Rates must be non-negative")
    client = OpenAI(timeout=60, max_retries=0)
    run_id = uuid.uuid4().hex
    cases = [
        ("Database returned TOKEN_EXPIRED during connection.", "AUTH"),
        ("TCP connection timed out before authentication.", "NETWORK"),
        ("Unexpected error with no diagnostic evidence.", "UNKNOWN"),
    ]
    rows = []
    for i in range(args.pairs):
        incident, expected = cases[i % len(cases)]
        # Alternate order to reduce systematic timing bias.
        for stable in ((False, True) if i % 2 == 0 else (True, False)):
            arm = "stable-first" if stable else "dynamic-first"
            start = time.perf_counter()
            result = client.chat.completions.create(
                model=MODEL,
                messages=messages(run_id, uuid.uuid4().hex, stable, incident),
                prompt_cache_key=f"{run_id}-{arm}",
                temperature=0,
                max_completion_tokens=12,
            )
            elapsed = time.perf_counter() - start
            usage = result.usage
            if usage is None or usage.prompt_tokens_details is None or usage.prompt_tokens_details.cached_tokens is None:
                raise RuntimeError("API did not report cache usage")
            p, c, o = usage.prompt_tokens, usage.prompt_tokens_details.cached_tokens, usage.completion_tokens
            if p < 1024:
                raise RuntimeError("Prompt is below the cacheable length")
            answer = (result.choices[0].message.content or "").strip()
            row = dict(arm=arm, pair=i, prompt_tokens=p, cached_tokens=c,
                       output_tokens=o, seconds=elapsed, correct=answer == expected,
                       estimated_usd=cost(p,c,o,rates))
            rows.append(row)
            print(json.dumps(row), flush=True)
            Path(args.output).write_text(json.dumps(rows, indent=2))
    for arm in ("dynamic-first", "stable-first"):
        group = [r for r in rows if r["arm"] == arm]
        p = sum(r["prompt_tokens"] for r in group)
        c = sum(r["cached_tokens"] for r in group)
        print(arm, json.dumps(dict(
            cached_token_share=c/p,
            request_hit_rate=sum(r["cached_tokens"]>0 for r in group)/len(group),
            median_seconds=statistics.median(r["seconds"] for r in group),
            estimated_usd=sum(r["estimated_usd"] for r in group),
            accuracy=sum(r["correct"] for r in group)/len(group),
        )))


if __name__ == "__main__":
    main()
