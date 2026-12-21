"""Strip markup and control characters so a compromised vendor page cannot inject HTML/JS into our JSON or UI."""
import html, re

_SCRIPT = re.compile(r"(?is)<(script|style|iframe|object|embed|link|meta)[^>]*>.*?</\1>")
_TAG = re.compile(r"(?s)<[^>]+>")
_CTRL = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")

def clean_text(value):
    if value is None or not isinstance(value, str):
        return value
    s = _SCRIPT.sub(" ", value)
    s = _TAG.sub(" ", s)
    s = html.unescape(s)
    s = _CTRL.sub("", s)
    s = re.sub(r"[ \t]+", " ", s)
    return s.strip()

def clean_obj(obj):
    if isinstance(obj, str):
        return clean_text(obj)
    if isinstance(obj, list):
        return [clean_obj(x) for x in obj]
    if isinstance(obj, dict):
        return {k: clean_obj(v) for k, v in obj.items()}
    return obj
