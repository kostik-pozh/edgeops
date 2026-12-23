"""Extract a small allowlist from HTTP response headers. No network access."""
import json
import re
import sys

CACHE = frozenset("HIT MISS EXPIRED STALE BYPASS REVALIDATED UPDATING DYNAMIC NONE UNKNOWN".split())


def summarize(lines):
    block = None
    for line in lines:
        raw = line.rstrip("\r\n")
        if not raw:
            if block is not None:
                yield block
                block = None
            continue
        if block is None:
            match = re.fullmatch(r"HTTP/\d(?:\.\d)? ([1-5]\d\d)(?: .*)?", raw)
            if not match:
                return
            block = {"status": int(match[1])}
            continue
        key, _, value = raw.partition(":")
        value = value.strip()
        if key.lower() == "cf-cache-status" and value.upper() in CACHE:
            block["cache"] = value.upper()
        if key.lower() == "age" and re.fullmatch(r"[0-9]{1,10}", value):
            block["age_seconds"] = int(value)
    if block is not None:
        yield block


if __name__ == "__main__":
    data = list(summarize(sys.stdin))
    if not data:
        sys.exit("Expected HTTP response headers starting with a status line.")
    print(json.dumps(data, indent=2))
