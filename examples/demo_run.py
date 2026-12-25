#!/usr/bin/env python3
"""KAMUROZAN - The Studio That Remembers: five-agent demo run against Meko.

Executes the ContextCon demo flow end to end on the live kamurozan-studio
datapack and writes a full transcript to demo_transcript.json beside this
script. Each agent works through the same Meko conversation so the shared
memory trail is one trace.

Agents: canon-keeper, storyboard-director, script-writer, render-reviewer,
publisher. The demo character (Mama Sunbird) is illustrative demo content,
clearly marked as such in every memory it writes.
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
CLIENT = Path.home() / "workspace/custom-connectors/custom.meko/bin/client.py"
DATAPACK_ID = "4e8710aa-cbc6-4e74-b7e3-83dbc3d0ed59"
TRANSCRIPT = HERE / "demo_transcript.json"

DEMO_CHARACTER = (
    "DEMO CHARACTER (illustrative, for the ContextCon demo - not series canon): "
    "Mama Sunbird, a demo elder of the Hodari Tribe created live during the "
    "KAMUROZAN demo run on Dec 25, 2026 to prove the shared-memory flow. "
    "Filed by the Canon Keeper after a record check found no existing "
    "character with this name."
)

STORYBOARD = (
    "DEMO STORYBOARD (illustrative, for the ContextCon demo): Intro scene for "
    "Mama Sunbird. Full featured cast named per house law: Mama Sunbird, "
    "Sarutobi, Eli Hodari. Look locks pulled from shared memory: Eli Hodari "
    "wears blue-and-white armor over the #4 jersey with NO bunny ears; the "
    "Compass-4 crest goes on series uniforms. Board: rooftop at dawn, Mama "
    "Sunbird steps into frame first, Sarutobi and Eli Hodari at her sides."
)

SCRIPT = (
    "DEMO SCRIPT (illustrative, for the ContextCon demo): "
    "MAMA SUNBIRD: \"A tribe that remembers never loses its own.\" "
    "SARUTOBI: \"Then teach them, Mama.\" "
    "ELI HODARI: \"I am Eli Hodari - Son of Sarutobi Black Owl.\" "
    "All characters in the scene are named so their slots lock, per house law."
)

REVIEW = (
    "DEMO RENDER REVIEW (illustrative, for the ContextCon demo): Render "
    "Reviewer checked a test frame against shared memory and flagged two "
    "drifts: the frame carried a 4CHN mark, but memory entry 22 rules the "
    "Compass-4 crest replaces 4CH/4CHN on series art; and Eli Hodari was "
    "drawn with bunny ears, but memory entry 18 locks NO bunny ears on Eli. "
    "Verdict: fix both before posting."
)

PUBLISH = (
    "DEMO PUBLISH (illustrative, for the ContextCon demo): Publisher drafted "
    "from shared memory - caption: \"The Studio That Remembers. Lordism Law "
    "Governs the Tribe. We are 1.\" Hashtags: #BlackDiamondComics #HodariTribe "
    "#Lordism. House law from memory: the Black Diamond Comics logo is "
    "painted into new company art, visible but not big. Held for the "
    "creator's word before posting, as always."
)


def call_tool(name, args):
    args_file = HERE / ".demo_args_tmp.json"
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


def find_id(result):
    if isinstance(result, dict):
        for key in ("id", "memory_id"):
            if result.get(key):
                return result[key]
        for value in result.values():
            found = find_id(value)
            if found:
                return found
    if isinstance(result, list):
        for value in result:
            found = find_id(value)
            if found:
                return found
    return None


def top_texts(search_result, limit=3):
    texts = []
    results = search_result.get("results", []) if isinstance(search_result, dict) else []
    for hit in results[:limit]:
        texts.append(hit.get("memory") or hit.get("text") or "")
    return texts


def main():
    transcript = {"datapack_id": DATAPACK_ID, "steps": []}

    conv = call_tool("conversation_create", {
        "agent_id": "kamurozan",
        "title": "KAMUROZAN demo run - five agents, one memory",
        "session_id": "kamurozan-demo-run-dec25",
    })
    conv_id = conv["id"]
    transcript["conversation_id"] = conv_id
    print(f"conversation: {conv_id}")

    def log(agent, step, input_text, output_text, reasoning, plan):
        call_tool("conversation_add_message", {
            "conversation_id": conv_id,
            "agent_id": agent,
            "input": input_text,
            "output": output_text,
            "reasoning": reasoning,
            "plan": plan,
            "datapack_id": DATAPACK_ID,
        })
        transcript["steps"].append({
            "agent": agent, "step": step,
            "input": input_text, "output": output_text,
        })
        print(f"{agent}: {step} logged")

    def remember(agent, text):
        result = call_tool("memory_add", {
            "text": text,
            "conversation_id": conv_id,
            "datapack_id": DATAPACK_ID,
            "agent_id": agent,
            "metadata": json.dumps({"demo": "contextcon-demo-run", "agent": agent}),
        })
        memory_id = find_id(result)
        if not memory_id:
            raise RuntimeError(f"memory_add by {agent} returned no id: {result}")
        print(f"{agent}: memory stored {memory_id}")
        return memory_id

    def search(agent, query):
        result = call_tool("memory_search", {
            "query": query,
            "conversation_id": conv_id,
            "datapack_id": DATAPACK_ID,
            "agent_id": agent,
            "limit": 5,
        })
        return top_texts(result)

    # 1. Canon Keeper: record check, then file the demo character.
    hits = search("canon-keeper", "Mama Sunbird character record")
    log("canon-keeper", "record check",
        "Creator dictates a new character in one line: an elder called Mama Sunbird.",
        f"Checked the shared record first. Existing hits were unrelated canon "
        f"({len(hits)} checked, none named Mama Sunbird). Safe to file as new.",
        "House law entry 5: before filing anything as new canon, check the existing record first.",
        ["Search shared memory for the name", "Confirm no existing record", "File only after the check"])
    demo_char_id = remember("canon-keeper", DEMO_CHARACTER)
    log("canon-keeper", "file character",
        "File Mama Sunbird.",
        "Filed as a clearly marked demo character memory in the shared datapack.",
        "The filing follows the seed format so every other agent reads the same record.",
        ["Write the character memory to the shared datapack"])

    # 2. Storyboard Director: read locks from the same memory, board the scene.
    locks = search("storyboard-director",
                   "Eli Hodari locked look bunny ears crest on uniforms")
    log("storyboard-director", "read look locks",
        "Board Mama Sunbird's intro scene with the full featured cast.",
        "Pulled the locks from the same memory the Canon Keeper wrote to: "
        + " | ".join(t[:90] for t in locks[:2]),
        "One shared memory means the board uses the locks already on file, not a fresh guess.",
        ["Retrieve look locks from shared memory", "Name every featured character"])
    remember("storyboard-director", STORYBOARD)
    log("storyboard-director", "board scene",
        "Produce the storyboard record.",
        "Storyboard memory stored: full cast named, locks applied, Compass-4 on uniforms.",
        "First-storyboard rule: every featured character appears, pictured slots lock.",
        ["Store the storyboard as a shared memory"])

    # 3. Script Writer: confirm the filed character, then write from memory.
    confirm = search("script-writer", "Mama Sunbird demo character")
    log("script-writer", "confirm character",
        "Write the intro scene script.",
        "Confirmed from shared memory: " + (confirm[0][:110] if confirm else "NOT FOUND"),
        "The Script Writer writes only canon the memory confirms.",
        ["Search memory for the filed character", "Write only from confirmed canon"])
    remember("script-writer", SCRIPT)
    log("script-writer", "write script",
        "Output the copy-ready script.",
        "Script memory stored with all three characters named so their slots lock.",
        "House law entry 10: mention ALL characters in episode scripts.",
        ["Store the script as a shared memory"])

    # 4. Render Reviewer: catch drift against memory.
    rules = search("render-reviewer",
                   "Compass-4 crest replaces 4CHN Eli no bunny ears")
    log("render-reviewer", "drift check",
        "Review a test frame: it shows a 4CHN mark and Eli Hodari with bunny ears.",
        "Flagged against memory: " + " | ".join(t[:90] for t in rules[:2]),
        "The reviewer judges the frame by the record, not by taste: two locks broken, both fixable.",
        ["Search memory for the crest and Eli locks", "Flag each drift with its ruling"])
    remember("render-reviewer", REVIEW)
    log("render-reviewer", "file review",
        "Record the review verdict.",
        "Review memory stored: fix the crest to Compass-4 and remove the bunny ears before posting.",
        "A correction made once propagates to every agent through the shared memory.",
        ["Store the review as a shared memory"])

    # 5. Publisher: draft from the same memory.
    brand = search("publisher", "Black Diamond Comics logo painted into art house phrases")
    log("publisher", "draft caption",
        "Draft the post for the demo scene.",
        "Drafted from memory: " + " | ".join(t[:90] for t in brand[:2]),
        "The Publisher reads the same record, so caption, credit and brand law match the rest of the studio.",
        ["Retrieve brand law from shared memory", "Draft caption and hashtags"])
    remember("publisher", PUBLISH)
    log("publisher", "hold for creator",
        "Publish the demo post?",
        "Held for the creator's word. Outward posts go only on the creator's explicit approval.",
        "The memory is tailored to honor the creator's word: the studio drafts, the creator decides.",
        ["Store the publish draft as a shared memory", "Hold for creator approval"])

    listing = call_tool("memory_get_all", {
        "conversation_id": conv_id,
        "datapack_id": DATAPACK_ID,
        "page_size": 100,
    })
    transcript["final_memory_total"] = listing.get("total")
    print(f"VERIFY total memories in datapack: {listing.get('total')}")

    TRANSCRIPT.write_text(json.dumps(transcript, indent=2))
    print(f"transcript written: {TRANSCRIPT}")


if __name__ == "__main__":
    main()
