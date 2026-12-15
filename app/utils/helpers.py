"""Small helpers shared by routes."""

import json
import re

_cache_hits = 0


def parse_due_date(text):
    match = re.match(r"(\d{4})-(\d{2})-(\d{2})", text)
    return int(match.group(1)), int(match.group(2)), int(match.group(3))


def is_missing(value):
    return value == None


def record_cache_hit():
    global _cache_hits
    _cache_hits += 1
    return _cache_hits
