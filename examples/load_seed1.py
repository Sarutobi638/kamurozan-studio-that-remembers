#!/usr/bin/env python3
"""Load Canon Seed 1 into the Meko datapack `kamurozan-studio`, one memory per
numbered entry, exactly as written in kamurozan-studio-canon-seed-1.md.

Progress is tracked in load_progress.json beside this script so a re-run
resumes instead of duplicating. Each memory_add result is verified by parsing
the returned memory id; the run ends with a memory_get_all count check.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
SEED = HERE / "kamurozan-studio-canon-seed-1.md"
PROGRESS = HERE / "load_progress.json"
CLIENT = Path.home() / "workspace/custom-connectors/custom.meko/bin/client.py"
CONVERSATION_ID = "7c89e40bd480c26196b0025aa7a2b8b6"
DATAPACK_ID = "4e8710aa-cbc6-4e74-b7e3-83dbc3d0ed59"
AGENT_ID = "kamurozan"


def call_tool(name, args):
    args_file = HERE / ".args_tmp.json"
    args_file.write_text(json.dumps(args))
    proc = subprocess.run(
        [sys.executable, str(CLIENT), "call-tool", "--name", name,
         "--arguments-file", str(args_file)],
        capture_output=True, text=True, timeout=120,
    )
    args_file.unlink(missing_ok=True)
    if proc.returncode != 0:
        raise RuntimeError(f"{name} failed: {proc.stdout} {proc.stderr}")
    outer = json.loads(proc.stdout)
    text = outer["content"][0]["text"]
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return {"raw": text}


def parse_entries():
    text = SEED.read_text()
    entries = {}
    pattern = re.compile(r"^(\d+)\.\s+(.*?)(?=^\d+\.\s+|\Z)", re.M | re.S)
    for m in pattern.finditer(text):
        entries[int(m.group(1))] = " ".join(m.group(2).split())
    return entries


def find_memory_id(result):
    if isinstance(result, dict):
        for key in ("id", "memory_id"):
            if result.get(key):
                return result[key]
        for value in result.values():
            found = find_memory_id(value)
            if found:
                return found
    if isinstance(result, list):
        for value in result:
            found = find_memory_id(value)
            if found:
                return found
    return None


def main():
    entries = parse_entries()
    expected = list(range(1, 35))
    if sorted(entries) != expected:
        print(f"PARSE MISMATCH: got {sorted(entries)}")
        sys.exit(1)
    progress = {}
    if PROGRESS.exists():
        progress = json.loads(PROGRESS.read_text())
    for n in expected:
        if str(n) in progress:
            print(f"entry {n}: already loaded ({progress[str(n)]})")
            continue
        result = call_tool("memory_add", {
            "text": entries[n],
            "conversation_id": CONVERSATION_ID,
            "datapack_id": DATAPACK_ID,
            "agent_id": AGENT_ID,
            "metadata": json.dumps({"seed": "canon-seed-1", "entry": n}),
        })
        if isinstance(result, dict) and result.get("error"):
            print(f"entry {n}: ERROR {result}")
            sys.exit(1)
        memory_id = find_memory_id(result)
        if not memory_id:
            print(f"entry {n}: NO ID in result: {json.dumps(result)[:300]}")
            sys.exit(1)
        progress[str(n)] = memory_id
        PROGRESS.write_text(json.dumps(progress, indent=2))
        print(f"entry {n}: loaded -> {memory_id}")
    listing = call_tool("memory_get_all", {
        "conversation_id": CONVERSATION_ID,
        "datapack_id": DATAPACK_ID,
        "page_size": 100,
    })
    print(f"VERIFY total memories in datapack: {listing.get('total')}")


if __name__ == "__main__":
    main()
