# Memory schema — kamurozan-studio datapack

The datapack is a flat memory store. Structure comes from the text format of each memory and the metadata attached to it, not from tables.

## Memory record

| Field | Source | Meaning |
| --- | --- | --- |
| `text` | `memory_add` argument | The ruling, filing, board, script, or review — written to be read by any agent, verbatim where the creator dictated it |
| `id` | returned by Meko | Stable memory id; used for updates, promotion, and citation |
| `agent_id` | `memory_add` argument | Which agent wrote it (`canon-keeper`, `storyboard-director`, `script-writer`, `render-reviewer`, `publisher`, or the studio agent `kamurozan` for seed loads) |
| `datapack_id` | `memory_add` argument | The shared datapack — the same for every agent |
| `metadata` | JSON string | `{"seed": "canon-seed-1", "entry": N}` for seed rulings; `{"demo": "contextcon-demo-run", "agent": "..."}` for demo records |
| `conversation_id` | run scope | Ties the memory to the run trace that produced it |

## Text conventions

- **Seed rulings** are single numbered statements, exactly as written in `canon_seed_1.md`. One entry = one memory.
- **Character filings** state name, role, family/team links, and look locks in one paragraph.
- **Boards and scripts** name every featured character (house law: naming creates the slots that lock).
- **Reviews** cite the governing seed entry number for every flag.
- **Demo content** is prefixed `DEMO ... (illustrative, for the ContextCon demo)` inside the text, so illustrative material can never be mistaken for canon.

## Conversation trace

Each production run is one Meko conversation. Every agent turn is stored with `conversation_add_message` carrying:

- `input` — what the agent was asked
- `output` — what it concluded or produced
- `reasoning` — 1–3 sentences: the why, in plain language
- `plan` — 2–4 single-sentence actions

That trace is the studio's decision record and the demo's replay source.

## Boundaries

Studio canon and production law only. No passwords, keys, codes, addresses, phone numbers, or private family documents — the boundary is stated inside the record itself as seed entry 34.
