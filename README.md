# KAMUROZAN — The Studio That Remembers

**ContextCon: Remember Everything** — entry by **Ellis Nash**, Founder & Creator of **Black Diamond Comics** (Champaign, Illinois).

Black Diamond Comics produces a serialized anime universe — *Tales of the Hodari Tribe* — with 200+ characters, strict canon laws, and likeness locks, built daily. The production problem every AI studio hits: **agents forget.** Faces drift, canon breaks, a character redesigned in episode 3 contradicts episode 1.

Our answer already runs in production: **one shared memory that every agent reads and writes** — Meko, YugabyteDB's context engine.

## The agents (all sharing one Meko memory)

1. **Canon Keeper** — checks every new character, team, or technique against the existing record before filing it as new; attaches updates to what is on file.
2. **Storyboard Director** — boards scenes from the shared cast vault: look locks, negative locks, first-storyboard full-cast rule.
3. **Script Writer** — writes copy-ready scene scripts using only canon the memory confirms; names every character so slots lock.
4. **Render Reviewer** — reviews generated frames against memory: face locks, brand marks, lettering; flags drift before posting.
5. **Publisher** — captions, hashtags, and credits from the same memory; never re-asks the creator.

## The principle — honor the creator's word

> "Ours is tailored to honor the creators word!!"
> "When it explains it reasons, I don't see many people thinking that way, they thinking faster dollar not customer satisfaction."
> — Ellis Nash, Dec 15, 2026

A ruling the creator sets is carried **exactly**. Every agent can explain its reasoning from the record. The build serves the creator and the audience who trust the story — satisfaction over the faster dollar.

## Why shared memory is the product

- A correction made once ("Jaeko is the Reaper Type") propagates to every agent instantly — no agent re-invents the old version.
- Decision traces: every canon ruling is stored with its reasoning, so the studio answers "why does she look like that?" with a record, not a guess.
- Retrieval over stuffing: agents pull the exact canon slice they need instead of loading 200 characters into every prompt.
- The creator dictates in one-liners; the memory turns one line into studio-wide law.

## What is live

- **Datapack `kamurozan-studio`** in Meko, loaded with **Canon Seed 1**: 34 creator rulings (house law, locked canon, production memory), each stored as an individual memory, exactly as written.
- **A five-agent demo run** executed against the live datapack on Dec 25, 2026: the Canon Keeper record-checked and filed a demo character; the Storyboard Director boarded her intro from the stored locks; the Script Writer confirmed her from memory before writing; the Render Reviewer caught two deliberate drifts (a retired crest, bunny ears on a character locked without them) against the stored rulings; the Publisher drafted from the same record and held for the creator's word. Datapack total after the run: **39 memories**. Full transcript: [`examples/demo_transcript.json`](examples/demo_transcript.json).
- **Meko project** "ContextCon - KAMUROZAN The Studio That Remembers" holding the datapack.

## Run it yourself

See [`docs/SETUP.md`](docs/SETUP.md) for the full walkthrough. In short:

1. Create a Meko account and a datapack.
2. Generate an API key in the Meko portal (Settings → API Keys; keys start with `mko_tkn_`).
3. Point any MCP client at `https://mcp.mekodata.ai/mcp` with the key as a Bearer token and a `User-Agent` header (Meko rejects requests without one).
4. Load [`schema/canon_seed_1.md`](schema/canon_seed_1.md) one numbered entry per `memory_add` call.
5. Run [`examples/demo_run.py`](examples/demo_run.py) with your own datapack and conversation ids to replay the five-agent flow.

## Repository layout

- `agents/` — the five agent definitions: role, memory reads, memory writes, house rules.
- `schema/` — the memory schema and the public-safe Canon Seed 1.
- `examples/` — the runnable demo script and the real transcript of the Dec 25, 2026 run.
- `docs/` — setup instructions and the architecture / how-Meko-is-used documentation.

## License

MIT — see [`LICENSE`](LICENSE). The canon seed data is a public-safe subset of the Black Diamond Comics studio record, shared for this hackathon.
