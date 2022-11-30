# PatternBox

PatternBox is a small command-line notebook for reusable patterns:
snippets of text, code, or commands that you want to save and quickly
search later.

The goal is to have a simple solo-friendly tool with:
- A lightweight local JSON storage file
- Basic commands to add, list, and search patterns
- No external services or dependencies

This repository tracks the evolution of the tool over time with small,
incremental changes, roughly mirroring how a personal side project
might grow in spare hours.

## Rough idea

- Each pattern has a `title`, `tags`, and `body`
- Data is stored in a single JSON file under the user config directory
- The CLI exposes subcommands like `add`, `list`, and `search`

## Planned commands

- `patternbox add` – add a new pattern, optionally from stdin
- `patternbox list` – list patterns, optionally filtering by tag
- `patternbox search` – fuzzy search in titles and bodies

For now everything is deliberately minimal; the first goal is to get a
rough but usable CLI working before adding convenience features.

## Very short usage notes

These are rough notes for now, mostly to remind future-me how I
intended to use the tool:

- `patternbox add "sql join" -t sql -t db` and then paste the body
- `patternbox list` to see everything
- `patternbox list -t shell` to narrow down to shell snippets
- `patternbox search join` to look for a word in the title/body/tags

The implementation is intentionally kept small and straightforward.
