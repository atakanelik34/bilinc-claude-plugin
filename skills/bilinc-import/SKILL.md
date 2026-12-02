---
name: bilinc-import
description: Import the rules, decisions and project facts that already live in files (CLAUDE.md, AGENTS.md, Cursor rules, README, docs/decisions) into Bilinc memory, so every agent and tool starts with them on day one. Use when the user says "import my rules/notes/context into Bilinc", "load this project into memory", "set up Bilinc for this repo", or when recall returns nothing for a project that clearly has notes on disk.
---

# Import existing context into Bilinc

Goal: turn what the user has already written down into a small set of clean Bilinc memories, show them first, save only what the user approves, and prove it worked by recalling one back.

Uses the `bilinc` MCP tools: `status`, `recall`, `create_snapshot`, `remember`, `revise`, `diff`.

## 1. Check the connection
Call `status`. If the connection cannot write, stop and tell the user to reconnect Bilinc with write access. Do not continue in read-only mode.

## 2. Find the sources
Look only in the current project (and the user's global agent file if they ask for it). Typical files:
- `CLAUDE.md`, `.claude/CLAUDE.md`, `AGENTS.md`, `GEMINI.md`
- `.cursor/rules/*.mdc`, `.cursorrules`, `.windsurfrules`, `.github/copilot-instructions.md`
- `README.md` (only the parts about how the project works), `docs/adr/*`, `docs/decisions/*`, `CONTRIBUTING.md`

List what you found with sizes and ask which to import. Default: the agent-rule files and decision records; README and CONTRIBUTING only if the user says so.

The user can also name another source (for example a notes file or an export). Treat it the same way: read only what they named.

## 3. Extract memories (draft, nothing saved yet)
Turn the text into short, self-contained memories. One idea per memory. Keep the user's wording where it is already clear.

- **Key:** `project.<repo-name>.<kind>.<topic>`, where kind is `rule`, `decision`, `fact`, `command` or `contact`. Lowercase, dots, no spaces. Example: `project.billing-api.decision.database`.
- **Value:** one to three sentences that make sense without the file. End with the source, for example `(source: AGENTS.md, "Testing" section)`.
- **memory_type:** `procedural` for rules, commands and how-tos; `semantic` for decisions and facts.
- Skip: secrets, tokens, API keys, passwords, private keys, connection strings, personal data about other people, generated boilerplate, long code blocks, anything already obvious from the code.
- Merge duplicates across files. If two files disagree, keep both as one draft line marked CONFLICT and ask the user which one is current.

## 4. Check what Bilinc already knows
For each draft, `recall` with its topic (limit 3). Mark each draft as:
- **new**: nothing similar is stored;
- **same**: an existing memory already says this, so skip it;
- **update**: an existing memory says something different. Propose `revise` with that memory's `version` as `expected_version`.

## 5. Preview and ask
Show one table: key, short value, type, new or update, source. Show the count (for example "14 new, 2 updates, 5 skipped"). Ask the user to approve all, remove some, or edit. Save nothing before they answer.

## 6. Save, with a checkpoint first
1. `create_snapshot` with the label `before import <repo-name> <YYYY-MM-DD>`. Keep the id.
2. `remember` each approved new memory. If it says the key already exists, do not overwrite; treat it as an update and ask.
3. `revise` each approved update, passing `expected_version`.
4. `diff` against the checkpoint and report what changed in one short list.

## 7. Prove it worked
Pick one imported rule and `recall` it with a natural question (for example "how do we run tests here?"). Show the answer. Then tell the user:
- any agent connected to Bilinc (Claude, ChatGPT, Cursor, Codex and others) can now recall these;
- to undo the whole import: "roll Bilinc back to the checkpoint `before import <repo-name> ...`" (rollback always shows a preview first).

## Rules
- Never store secrets. If a file contains one, skip that line and tell the user which file has it.
- Never save without the preview in step 5.
- Never overwrite: new keys use `remember`, changes use `revise` with `expected_version`.
- Keep the import small. Prefer 10 to 40 good memories over hundreds of fragments. For a large source, import the rules and decisions first and offer the rest as a second pass.
