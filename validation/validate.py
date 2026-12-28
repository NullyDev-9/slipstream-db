#!/usr/bin/env python3
"""Validate the declarative game database and reject executable behavior fields."""

import hashlib
import json
from pathlib import Path
import sys

try:
    from jsonschema import Draft202012Validator, FormatChecker
except ImportError as exc:
    raise SystemExit("Install jsonschema to validate database records") from exc

ROOT = Path(__file__).resolve().parents[1]
FORBIDDEN = {"command", "commands", "script", "scripts", "shell", "plugin", "plugins", "code", "remoteCode", "writePath", "writePaths", "executablePath", "arbitraryPath"}


def load(path):
    raw = path.read_bytes()
    if len(raw) > 1_000_000:
        raise ValueError(f"oversized JSON: {path}")
    return json.loads(raw)


def walk(value, where="root", depth=0):
    if depth > 32:
        raise ValueError(f"maximum nesting exceeded at {where}")
    if isinstance(value, dict):
        if len(value) > 256:
            raise ValueError(f"oversized object at {where}")
        for key, child in value.items():
            if key in FORBIDDEN:
                raise ValueError(f"prohibited field {where}.{key}")
            walk(child, f"{where}.{key}", depth + 1)
    elif isinstance(value, list):
        if len(value) > 256:
            raise ValueError(f"oversized array at {where}")
        for i, child in enumerate(value):
            walk(child, f"{where}[{i}]", depth + 1)
    elif isinstance(value, str) and len(value) > 10000:
        raise ValueError(f"oversized string at {where}")


def main():
    schemas = {p.name.removesuffix(".schema.json"): load(p) for p in (ROOT / "schemas").glob("*.schema.json")}
    validators = {name: Draft202012Validator(schema, format_checker=FormatChecker()) for name, schema in schemas.items()}
    manifest = load(ROOT / "manifest.json")
    validators["manifest"].validate(manifest) if "manifest" in validators else None
    if manifest.get("schemaVersion") != 1 or not manifest.get("databaseVersion"):
        raise ValueError("invalid manifest version")
    engine_hashes = manifest.get("engineSha256", {})
    if set(engine_hashes) != set(manifest.get("engines", [])):
        raise ValueError("engine checksum map does not match engine list")
    seen = set()
    for item in manifest.get("games", []):
        game_id = item["id"]
        if game_id in seen:
            raise ValueError(f"duplicate game id: {game_id}")
        seen.add(game_id)
        file_hashes = item.get("sha256", {})
        for key, schema, digest_key in (("path", "game", "game"), ("detectionPath", "detection", "detection"), ("optimizationPath", "optimization", "optimization")):
            rel = Path(item[key])
            if rel.is_absolute() or ".." in rel.parts:
                raise ValueError(f"unsafe manifest path: {rel}")
            raw = (ROOT / rel).read_bytes()
            if file_hashes.get(digest_key) and hashlib.sha256(raw).hexdigest() != file_hashes[digest_key]:
                raise ValueError(f"sha256 mismatch: {rel}")
            doc = json.loads(raw)
            walk(doc, str(rel))
            if doc.get("gameId", doc.get("id")) != game_id:
                raise ValueError(f"game id mismatch in {rel}")
            if schema in validators:
                validators[schema].validate(doc)
    for rel in manifest.get("engines", []):
        path = Path(rel)
        if path.is_absolute() or ".." in path.parts:
            raise ValueError(f"unsafe manifest path: {rel}")
        doc = load(ROOT / path)
        if hashlib.sha256((ROOT / path).read_bytes()).hexdigest() != engine_hashes[rel]:
            raise ValueError(f"sha256 mismatch: {rel}")
        walk(doc, str(path))
        validators["engine"].validate(doc)
    print(f"Validated {len(seen)} game records and {len(manifest.get('engines', []))} engine records.")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"validation failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
