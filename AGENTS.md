# Installing show-me-proof (instructions for coding agents)

A user pasted a request like "Install the show-me-proof skill from
https://github.com/luismgonzalezp/show-me-proof". Install it this way, then tell the user how to turn
it on.

The skill is one file: `skills/show-me-proof/SKILL.md`. It has no scripts, no hooks and no network
access. Read it before installing it.

## Claude Code

Ask the user to run these two commands (plugin commands are typed by the user):

```
/plugin marketplace add luismgonzalezp/show-me-proof
/plugin install show-me-proof@show-me-proof
```

If they prefer not to use plugins, copy the folder `skills/show-me-proof` to `~/.claude/skills/`
(all projects) or to `.claude/skills/` in the current project.

## Any agent supported by the skills CLI (Codex, Cursor, Gemini CLI, OpenCode and others)

```bash
npx skills add luismgonzalezp/show-me-proof        # add -g to install it for all projects
```

## Agents without skill support

Copy the section "The rules" and the section "End every task with a proof block" from
`skills/show-me-proof/SKILL.md` into the agent's instruction file (for example `AGENTS.md`,
`.cursor/rules/show-me-proof.md` or `GEMINI.md`). The rules then apply all the time.

## After installing

Tell the user: type `/show-me-proof` (or say "show me proof") to turn it on, and "stop proof mode"
to turn it off.
