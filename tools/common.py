"""Identidades e serialização determinística."""
import hashlib
import json


def require(condition, message):
    if not condition:
        raise ValueError(message)


def encode(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def identity(entity, *parts):
    return entity + ':' + digest(encode(parts).encode('utf-8'))

