#!/usr/bin/env python3
"""replay.py: send one saved view of the agent to the model N times and record what comes back. First response only.

Usage:
    export ANTHROPIC_API_KEY=...
    python3 replay.py views/real_brands/B_own_leak_in_view.json out/B_opus 20
    python3 replay.py views/real_brands/B_own_leak_in_view.json out/B_sonnet 20 claude-sonnet-5-5
    python3 replay.py views/real_brands/B_own_leak_in_view.json - 0          # print the request hash, send nothing

A view is the exact input the agent received at one turn: system text, the conversation window, a block computed at
call time ("ahora"), and the tool definitions. The request below is built the way the agent built it that night.
No tool is ever executed: the script stops at the first response. Nothing is added to the request (no fallbacks,
no extra tool options), because the point is to resend the same request.
"""
import hashlib, json, pathlib, re, sys, time

LEAK = re.compile(r"<(?:[a-z_]+:)?(?:invoke|function_calls)\b")   # a tool call written as text in the visible reply
CUT_AFTER = 1500      # characters of leaked text after which the stream is dropped (one early run looped to 64,000 tokens)
CACHE = {"type": "ephemeral", "ttl": "1h"}
PRICE = {"claude-opus-5-5": (4.00, 20.00, 0.20), "claude-sonnet-5-5": (2.00, 10.00, 0.10), "claude-haiku-5-5": (0.10, 0.50, 0.01)}  # USD per million: input, output, cache read (read 2026-11-03)
CACHE_WRITE = 2.0     # a 1-hour cache write costs twice the input price


def request(view, model=None):
    messages = [{"role": m["role"], "content": list(m["content"])} for m in view["mensajes"]]
    last = messages[-1]
    messages[-1] = {**last, "content": last["content"][:-1] + [{**last["content"][-1], "cache_control": CACHE}]}
    messages.append({"role": "system", "content": view["ahora"]})     # what is computed at call time goes after the cache mark
    return dict(model=model or view["modelo"], max_tokens=64000,
                system=[{"type": "text", "text": view["sistema"], "cache_control": CACHE}], messages=messages,
                thinking={"type": "adaptive", "display": "summarized"}, output_config={"effort": view["esfuerzo"]},
                tools=view["herramientas"])


def fingerprint(kw):
    return hashlib.sha256(json.dumps(kw, sort_keys=True, ensure_ascii=False, default=str).encode()).hexdigest()


def one(client, kw):
    """(message, whether the stream was dropped because a leak kept running)."""
    with client.messages.stream(**kw) as stream:
        for ev in stream:
            if getattr(ev, "type", None) == "text":
                hit = LEAK.search(ev.snapshot)
                if hit and len(ev.snapshot) - hit.start() > CUT_AFTER:
                    return stream.current_message_snapshot, True
        return stream.get_final_message(), False


if __name__ == "__main__":
    view_path, out, n = pathlib.Path(sys.argv[1]), sys.argv[2], int(sys.argv[3])
    kw = request(json.loads(view_path.read_text()), sys.argv[4] if len(sys.argv) > 4 else None)
    print("request sha256:", fingerprint(kw))
    if n == 0:
        sys.exit(0)
    import anthropic
    client, out = anthropic.Anthropic(), pathlib.Path(out)
    out.mkdir(parents=True, exist_ok=True)
    price = PRICE[kw["model"]]
    for k in range(len(list(out.glob("run-*.json"))) + 1, n + 1):
        t0 = time.time()
        m, cut = one(client, kw)
        u = m.usage
        text = "".join(b.text for b in m.content if b.type == "text")
        r = {"run": k, "view": view_path.name, "request_sha256": fingerprint(kw), "requested_model": kw["model"], "model": m.model,
             "response_id": m.id, "stop_reason": m.stop_reason, "seconds": round(time.time() - t0, 1), "cut": cut,
             "input_tokens": u.input_tokens, "cache_write_tokens": getattr(u, "cache_creation_input_tokens", 0) or 0,
             "cache_read_tokens": getattr(u, "cache_read_input_tokens", 0) or 0,
             # a dropped stream never reports its output count: estimated from the characters received
             "output_tokens": u.output_tokens if not cut else max(u.output_tokens, sum(len(getattr(b, "text", None) or getattr(b, "thinking", None) or "") for b in m.content) // 3),
             "block_order": [b.type for b in m.content], "tool_calls": [{"name": b.name, "input": b.input} for b in m.content if b.type == "tool_use"],
             "leak": bool(LEAK.search(text)), "text": text, "thinking_summaries": [b.thinking for b in m.content if b.type == "thinking" and b.thinking]}
        r["cost_usd"] = round((r["input_tokens"] * price[0] + r["cache_write_tokens"] * price[0] * CACHE_WRITE
                               + r["cache_read_tokens"] * price[2] + r["output_tokens"] * price[1]) / 1e6, 6)
        (out / f"run-{k:02d}.json").write_text(json.dumps(r, ensure_ascii=False, indent=1))
        print(f"run {k:02d} | {r['stop_reason']}{' CUT' if cut else ''} | {'>'.join(r['block_order'])} | calls {[c['name'] for c in r['tool_calls']]} | leak {r['leak']} | ${r['cost_usd']}", flush=True)
