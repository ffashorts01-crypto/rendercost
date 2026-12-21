#!/usr/bin/env python3
"""Shared helpers for the Qwen-backed GitHub Actions jobs (articles + collector triage).

Standard library only. The API key is read from RENDERCOST_QWEN_API_KEY and is never printed.
Defaults: international DashScope OpenAI-compatible endpoint, model qwen-max.
Override with QWEN_BASE_URL / QWEN_MODEL (environment or workflow env).
"""
import json, os, re, sys, time, urllib.request, urllib.error

DEFAULT_BASE_URL = "https://dashscope-intl.aliyuncs.com/compatible-mode/v1"
DEFAULT_MODEL = "qwen-max"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def log(msg):
    print(msg, file=sys.stderr, flush=True)


def qwen_chat(messages, *, temperature=0.2, max_tokens=8000, json_mode=True, timeout=600, retries=3):
    key = os.environ.get("RENDERCOST_QWEN_API_KEY", "").strip()
    if not key:
        raise SystemExit("RENDERCOST_QWEN_API_KEY is not set")
    base = (os.environ.get("QWEN_BASE_URL") or DEFAULT_BASE_URL).rstrip("/")
    model = os.environ.get("QWEN_MODEL") or DEFAULT_MODEL
    body = {"model": model, "messages": messages, "temperature": temperature, "max_tokens": max_tokens}
    if json_mode:
        body["response_format"] = {"type": "json_object"}
    data = json.dumps(body).encode()
    last = None
    for attempt in range(1, retries + 1):
        req = urllib.request.Request(base + "/chat/completions", data=data, method="POST", headers={
            "Authorization": "Bearer " + key, "Content-Type": "application/json"})
        t0 = time.time()
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                resp = json.loads(r.read().decode())
            usage = resp.get("usage", {})
            log(f"qwen {model}: {time.time() - t0:.1f}s, tokens in={usage.get('prompt_tokens')} out={usage.get('completion_tokens')}")
            choice = resp["choices"][0]
            if choice.get("finish_reason") == "length":
                raise RuntimeError("Qwen output truncated (finish_reason=length)")
            return choice["message"]["content"]
        except urllib.error.HTTPError as e:
            detail = e.read().decode(errors="replace")[:500].replace(key, "[redacted]")
            last = f"HTTP {e.code}: {detail}"
            if e.code in (400, 401, 403, 404):
                break
        except Exception as e:  # network / timeout / truncated
            last = f"{type(e).__name__}: {str(e).replace(key, '[redacted]')}"
        log(f"qwen attempt {attempt} failed: {last}")
        time.sleep(5 * attempt)
    raise SystemExit(f"Qwen request failed: {last}")


def parse_json(text):
    text = text.strip()
    m = re.match(r"^\x60\x60\x60(?:json)?\s*(.*?)\s*\x60\x60\x60$", text, re.S)
    if m:
        text = m.group(1)
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        start, end = text.find("{"), text.rfind("}")
        if start >= 0 and end > start:
            return json.loads(text[start:end + 1])
        raise


def gh_api(method, path, payload=None):
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    repo = os.environ.get("GITHUB_REPOSITORY")
    if not token or not repo:
        raise RuntimeError("GH_TOKEN / GITHUB_REPOSITORY not set")
    url = f"https://api.github.com/repos/{repo}{path}"
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={
        "Authorization": "Bearer " + token, "Accept": "application/vnd.github+json",
        "Content-Type": "application/json", "User-Agent": "rendercost-bot"})
    with urllib.request.urlopen(req, timeout=60) as r:
        raw = r.read().decode()
    return json.loads(raw) if raw else None
