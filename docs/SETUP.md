# Setup — KAMUROZAN, The Studio That Remembers

Everything below was run for real against Meko on Dec 25, 2026. No step here is hypothetical.

## 1. Meko account and datapack

1. Sign up at [mekodata.ai](https://mekodata.ai) and open the portal at `cloud.mekodata.ai`.
2. Create a datapack (ours is named `kamurozan-studio`). Note its datapack id — every memory call is scoped to it.

## 2. API key

1. In the portal: **Settings → API Keys → Generate API key**.
2. Keys start with `mko_tkn_`. Copy the full key at creation — the portal only shows the prefix afterwards. A lost key must be revoked and regenerated.

## 3. Connect an MCP client

- Endpoint: `https://mcp.mekodata.ai/mcp`
- Auth: `Authorization: Bearer <your key>`
- Always send a `User-Agent` header (for example `meko-mcp-installer/1.0`). Meko rejects requests without one — this is the single most common connection failure.
- Verify with the `tools/list` method: a healthy connection returns the full tool list (49 tools at the time of our run).

## 4. Load Canon Seed 1

`schema/canon_seed_1.md` holds 34 numbered rulings. Load them **one memory per numbered entry, exactly as written**:

1. Create a conversation: `conversation_create` with your agent id. Keep the returned conversation id — most Meko tools require it for trace nesting.
2. For each entry, call `memory_add` with the entry text, the conversation id, your datapack id, and your agent id.
3. Verify with `memory_get_all` — the total should equal the number of entries loaded (34 for the full seed).

Our loader does exactly this, with a progress file so a re-run resumes instead of duplicating: see `examples/` in the working notes, and the same pattern inside `examples/demo_run.py`.

## 5. Run the five-agent demo

`examples/demo_run.py` replays the demo flow:

1. Set your own `DATAPACK_ID` at the top of the script (and point `CLIENT` at your MCP client, or adapt the `call_tool` helper to your client library).
2. The script creates one shared conversation, then runs the five agents in order. Each agent searches the shared memory before it writes, and logs its turn with `conversation_add_message` including a short reasoning note — that is the decision trace the judges can replay.
3. It finishes with a `memory_get_all` count check and writes a transcript JSON.

Expected result on a fresh datapack loaded with Canon Seed 1: 34 seed memories + 5 demo memories = **39 total**, and a transcript showing the Render Reviewer catching the two planted drifts against seed entries 18 and 22.

## Notes and limits

- Meko's free tier meters usage per account and free allowances do not reset. Budget your memory adds and searches.
- Demo content written by the demo run is explicitly marked `DEMO ... (illustrative ...)` inside each memory, so illustrative material can never be mistaken for series canon later.
- The datapack holds studio canon and production law only. No personal data, no credentials, no private documents — that boundary is itself seed entry 34.
