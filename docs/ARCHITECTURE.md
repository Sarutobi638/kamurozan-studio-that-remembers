# Architecture — how Meko is used

## One memory, five agents

```text
                         ┌─────────────────────────────┐
   Creator one-liners ──►│  Meko datapack              │
                         │  kamurozan-studio           │
        ┌────────────────┤  - Canon Seed 1 (34)        ├────────────────┐
        │                │  - character filings        │                │
        │                │  - boards, scripts, reviews │                │
        │                │  - conversation traces      │                │
        │                └─────────────────────────────┘                │
        │                       ▲        ▲        ▲                     │
   Canon Keeper        Storyboard    Script    Render        Publisher
   (checks, files)     Director      Writer    Reviewer      (drafts,
                        (boards)     (writes)  (flags drift)  holds)
```

Every agent works through the **same datapack** and, during a production run, the **same Meko conversation**, so the whole run is one replayable trace. No agent keeps a private copy of canon. There is nothing to sync because there is only one record.

## The memory operations

| Operation | Meko tool | Who uses it |
| --- | --- | --- |
| Check the record before filing | `memory_search` | Canon Keeper, Script Writer, Render Reviewer |
| File a ruling, character, board, script, review | `memory_add` | all five agents |
| Count and audit the record | `memory_get_all` | Canon Keeper (verification) |
| Open a run | `conversation_create` | the run itself |
| Log a turn with its reasoning | `conversation_add_message` | all five agents |
| Cross-source retrieval (memory + knowledge base + conversation) | `context_search` | Storyboard Director, Publisher |
| Long-form reference documents | `knowledgebase_upload_document` | Canon Keeper |
| Group the entry for review | `project_create`, `project_add_datapack` | the studio |

## Why this shape wins

- **Corrections propagate.** A ruling is edited in one place; the next search by any agent returns the corrected version. In the demo run, the Render Reviewer's catches cite the exact seed entries (18 and 22) that the Storyboard Director had already used — same record, two jobs.
- **Reasoning is stored, not implied.** Each `conversation_add_message` carries a short reasoning note and a plan. "Why does she look like that?" is answered by replaying the trace, which is also the demo video's backbone.
- **Retrieval beats context stuffing.** Agents search for the slice they need (a look lock, a crest rule, a closing line) instead of carrying the whole canon in every prompt. With 200+ characters, that is the difference between a workable studio and an expensive one.
- **The creator stays the authority.** The Publisher drafts from memory and holds. Nothing goes out without the creator's word — the memory is tailored to honor the creator's word, not to route around him.

## Data boundaries

The datapack holds studio canon and production law only. Seed entry 34 states the boundary in the record itself: no passwords, keys, codes, addresses, phone numbers, or private family documents ever enter the shared studio brain. Illustrative demo content is marked as demo inside the memory text, so it can never be confused with canon by a later agent.

## Metrics from the live run (Dec 25, 2026)

- Canon Seed 1: **34 memories**, loaded verbatim, count-verified.
- Demo run: **5 agents, 10 logged turns, 5 new memories**, final datapack total **39**.
- Drift detection: **2 of 2** planted drifts caught, each cited against the governing seed entry.
- Connection: MCP over HTTPS with a personal access token; 49 tools available.
