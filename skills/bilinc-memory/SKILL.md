---
name: bilinc-memory
description: Use Bilinc memory to keep decisions, facts and context across sessions. Use when the user asks to remember something, recall earlier context, correct or remove a stored fact, or compare and restore memory with checkpoints.
---

# Bilinc memory

Bilinc stores memories in the user's Bilinc workspace through the `bilinc` remote MCP server (`https://mcp.bilinc.space/mcp`).

## Tools

- `recall`: search memories with a natural-language query. Each result has a `version`, its source and when it last changed.
- `remember`: store a new memory under a key that does not exist yet. It never overwrites.
- `revise`: change an existing memory. Pass `expected_version` from `recall` so a newer value is never overwritten.
- `forget`: remove a memory from active recall, with a `reason`.
- `create_snapshot` / `list_snapshots`: save and list checkpoints of the whole workspace.
- `diff`: show what changed since a checkpoint, with before and after values.
- `preview_rollback` / `rollback`: see exactly what restoring a checkpoint would change, then restore it with the preview's confirmation token.
- `status`: show the workspace, plan and whether this connection can write.

## Check the connection when asked to set up or verify Bilinc

- Use the existing connection. Call `status` and confirm workspace and access with the user. If several connections are present, ask which one to use. Leave configuration and permissions unchanged.
- For the first check, agree on a harmless fact and a key. Explain that searches and saves can use credits. Use `recall` and look for the exact key. If the result is truncated or ambiguous, stop and ask the user to check the exact key under Memory in the workspace dashboard before writing.
- With read-only access, check an existing permitted key. If the search succeeds and nothing matches, say “Connected for reading. No matching memory was returned.” If the search fails or is unavailable, report that the read is unverified and stop.
- For an approved new key, call `remember` once. If the key exists, report a match or ask before changing it. After an interrupted write, read before considering another write.
- Use `recall` again. Compare the actual value and version with the saved entry. Report its source and version when available. Say which fields are missing if you cannot verify them.
- To check a fresh session, offer the user a prompt for a new chat with only the workspace and key, without the answer. A second app is optional.

## Guidance

- Recall before you write, so a new memory doesn't duplicate or contradict an existing one.
- Use stable, descriptive keys, for example `project.<name>.decision.<topic>`.
- Store decisions and facts the user confirmed, not guesses. Revise, forget or roll back only when the user asks for it or agrees.
- Show the rollback preview to the user before restoring a checkpoint.
- Never store secrets, credentials or API keys in memory.
