---
name: zotero-refs
description: Query the user's local Zotero library and find papers on Semantic Scholar using the pyzotero CLI (run via uvx, no install). Use when the user wants to search references they have in Zotero, check whether a paper/DOI is already in their library, look up a paper's citations / references / related work, search Semantic Scholar, get DOIs or local PDF paths, or manage references while writing a paper. Requires a running local Zotero (v7+).
---

# Zotero + Semantic Scholar references (pyzotero CLI)

The `pyzotero` CLI talks to the **local** Zotero HTTP API (read-only) and to the
**Semantic Scholar** Graph API. It is ideal for reference management while writing:
search your own library, then find related/citing/referenced papers on Semantic
Scholar and see which you already have.

## How to run (uvx, no install)

Always invoke through `uvx` with the `cli` extra. In zsh/bash the brackets MUST be
quoted (otherwise the shell tries to glob `[cli]`):

```sh
uvx --from "pyzotero[cli]" pyzotero <command> [options]
```

The first call downloads the package (a second or two); `uvx` caches it afterward.
Add `--quiet` to suppress uv's "Installed N packages" line. To pin a version use
`--from "pyzotero[cli]==1.6.x"`.

For a working session, set an alias once and reuse it **within the same Bash call**
(shell state does not persist across separate tool calls):

```sh
pz() { uvx --quiet --from "pyzotero[cli]" pyzotero "$@"; }
pz test && pz search -q "momentum" --limit 5
```

## Prerequisites — check first

- Zotero **7+** must be **running** on this machine (the CLI is local-only; there
  is no remote/API-key mode in the CLI).
- The local API listens on `http://localhost:23119`. If it is off, enable it in
  Zotero → Settings → Advanced ("Allow other applications on this computer to
  communicate with Zotero").
- The local API is **read-only**. This skill never modifies the library. To add or
  edit items, use Zotero itself or the full pyzotero Python library with an API key.
- Verify connectivity before anything else: `uvx --from "pyzotero[cli]" pyzotero test`
  (prints "Connection successful"). If it fails, tell the user Zotero isn't running
  or the local API is disabled.

## Local Zotero commands

| Command | Purpose | Key options |
|---|---|---|
| `test` | Check the local Zotero connection | — |
| `search` | Search the library | `-q/--query TEXT`, `--fulltext`, `--itemtype TYPE` (repeatable), `--collection ID`, `--tag TAG` (repeatable, AND), `--limit N`, `--offset N`, `--json` |
| `listcollections` | List collections (id, name, item count, parent) | `--limit N` |
| `itemtypes` | List valid Zotero item types | — |
| `item KEY` | Fetch one item by its 8-char key | `--json` |
| `children KEY` | Child items (PDF attachments, notes) of an item | `--json` |
| `subset KEY...` | Fetch many items by key in one call (≤50) | `--json` |
| `tags` | List tags in the library | `--collection ID`, `--json` |
| `fulltext KEY` | Extract indexed full-text of an attachment | — |
| `doiindex` | Dump the complete DOI→item-key map | — |
| `alldoi [DOI...]` | Look up specific DOIs in the library (or all) | `--json` |

Notes:
- **Always pass `--limit`** to `search` — its default is effectively unlimited and a
  large library will flood the output. Start with `--limit 10`.
- Item/collection identifiers are 8-character keys (e.g. `JHQAVNDD`). Get an item's
  key from `search`, then drill in with `item KEY` / `children KEY`.
- `children KEY` returns the local PDF path (`file://.../storage/<KEY>/...pdf`),
  useful for then reading the PDF.
- `--json` makes any command emit machine-readable JSON — pipe to `jq`.

Examples:

```sh
# Find a paper and its local PDF
uvx --from "pyzotero[cli]" pyzotero search -q "who gambles in the stock market" --limit 5
uvx --from "pyzotero[cli]" pyzotero children JHQAVNDD          # -> local PDF path

# Full-text search, restricted to journal articles in a collection
uvx --from "pyzotero[cli]" pyzotero search -q "convenience yield" --fulltext \
    --itemtype journalArticle --collection PRWJKWZK --limit 20

# Browse structure
uvx --from "pyzotero[cli]" pyzotero listcollections --limit 50
uvx --from "pyzotero[cli]" pyzotero tags --collection PRWJKWZK

# Is a specific DOI already in the library?
uvx --from "pyzotero[cli]" pyzotero alldoi 10.1111/j.1540-6261.2009.01483.x --json
```

## Semantic Scholar commands

These query the public Semantic Scholar Graph API. By default (`--check-library`,
on unless `--no-check-library`) each result is cross-referenced against the local
Zotero library by DOI, so the output flags which papers you **already have** versus
which are **missing** — the core workflow for filling reference gaps.

| Command | Purpose | Key options |
|---|---|---|
| `s2search` | Search Semantic Scholar for papers | `-q/--query TEXT` (required), `--limit N` (20), `--year YYYY`/`YYYY-`/`-YYYY`, `--open-access`, `--sort [citations\|year]`, `--min-citations N`, `--check-library/--no-check-library` |
| `references --doi DOI` | Papers **cited by** the given paper (its bibliography) | `--doi DOI` (required), `--limit N` (100, max 1000), `--min-citations N`, `--check-library/--no-check-library` |
| `citations --doi DOI` | Papers that **cite** the given paper | `--doi DOI` (required), `--limit N` (100, max 1000), `--min-citations N`, `--check-library/--no-check-library` |
| `related --doi DOI` | Papers **related/recommended** for the given paper | `--doi DOI` (required), `--limit N` (20), `--min-citations N`, `--check-library/--no-check-library` |

Each result reports: title, authors, year, venue, citation count, DOI, open-access
PDF URL (when available), and a library-match indicator.

Examples:

```sh
# Search S2, highly-cited first; the output flags which results are already in
# the library (cross-referenced by DOI via --check-library, on by default)
uvx --from "pyzotero[cli]" pyzotero s2search -q "equilibrium pricing electricity forward markets" \
    --limit 10 --sort citations --min-citations 50

# Build out a literature review around a known paper (by DOI):
uvx --from "pyzotero[cli]" pyzotero references --doi 10.1111/j.1540-6261.2009.01483.x --limit 50  # its bibliography
uvx --from "pyzotero[cli]" pyzotero citations  --doi 10.1111/j.1540-6261.2009.01483.x --limit 50  # who cites it
uvx --from "pyzotero[cli]" pyzotero related    --doi 10.1111/j.1540-6261.2009.01483.x --limit 20  # recommendations
```

Typical academic workflow: `search` the local library for a seed paper → grab its
DOI → run `citations`/`references`/`related` on that DOI → the match flags reveal
which suggested papers are missing from Zotero so the user can add them.

## Gotchas & limits

- **Semantic Scholar rate limits.** The CLI uses the *unauthenticated* public S2
  API (no API-key support in the CLI) and does **no** automatic retry. Calls often
  return `Error: Rate limit exceeded. Please wait and try again.` This is expected,
  not a bug. Handle it by waiting and retrying with backoff, and keep `--limit`
  modest. Example retry loop:

  ```sh
  for i in 1 2 3 4 5; do
    out=$(uvx --quiet --from "pyzotero[cli]" pyzotero s2search -q "compute futures" --limit 5 2>&1)
    echo "$out"; echo "$out" | grep -q "Rate limit" || break
    sleep 20
  done
  ```

  Local Zotero commands are **not** rate-limited — only the S2 ones (`s2search`,
  `citations`, `references`, `related`).
- **Local, read-only.** No writes; requires Zotero running on *this* machine.
- **zsh quoting.** Always quote `"pyzotero[cli]"`.
- **DOIs for `--doi`.** Pass a bare DOI (e.g. `10.1111/j.1540-6261.2009.01483.x`),
  not a URL. Get DOIs from `search` output or `doiindex`/`alldoi`.
- Use `--json` and pipe to `jq` whenever you need to extract fields programmatically
  (e.g. collect all DOIs missing from the library).
