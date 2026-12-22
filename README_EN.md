# ContextDock

**Pick up a project in a new Codex session.** Keep decisions, verification notes and reusable methods in local Markdown files. Find them by project directory or tag without moving the project.

[中文](README.md) · [User guide in Chinese](docs/guide.md) · [Contributing](CONTRIBUTING.md) · [MIT](LICENSE)

Suppose the newest monthly report is a layout experiment. The [handoff note](examples/demo-workspace/projects/monthly-report.md) points to the approved version and the next check. Codex can use that note to locate the original evidence before editing.

## Try it without installing

Use Python 3.11+ and its standard library. If you [download the ZIP](https://github.com/Answerjy/ContextDock/archive/refs/heads/main.zip), open a terminal in the extracted directory and skip the first two commands.

```powershell
git clone https://github.com/Answerjy/ContextDock.git
cd ContextDock
python skills/contextdock/scripts/contextdock.py lookup report --home examples/demo-workspace
python skills/contextdock/scripts/contextdock.py show projects/monthly-report.md --home examples/demo-workspace
```

The first query returns a relative path and title. The second prints the note. Try the English tags `research`, `editing`, `study` and `import` with the [fictional examples](examples/demo-workspace). The examples include Chinese notes.

## Install for Codex

The following commands use Windows PowerShell. Review the [managed instructions](templates/agents.md) first. Choose a private directory you control, separate from the source tree.

```powershell
$privateDir = Join-Path $HOME 'ContextDock-Private'
python scripts/install.py "$privateDir"
```

This copies the skill into `~/.agents/skills/contextdock`, appends a marked section to the global `AGENTS.md` in `CODEX_HOME` (default `~/.codex`), and saves a backup and uninstall manifest under the private directory's `.state` folder. Installation does not import chats or move projects.

Open a fresh Codex session in your actual project directory.

> Use $contextdock to register this project. Link to its existing status document. Record the approved version, open questions and next step. Leave project files untouched.

In a new session, ask:

> Use $contextdock to resume this project read-only. What was approved, where is the evidence, and what comes next?

## Inspect and maintain notes

```powershell
$tool = Join-Path $HOME '.agents/skills/contextdock/scripts/contextdock.py'
python $tool lookup
python $tool candidates
python $tool check
python $tool reindex
```

Use `lookup` with an optional query. A record matches when the current directory is under its registered root or the query contains a complete tag, ignoring case. Use `show` with a returned path. Search does not match arbitrary words in the body.

For manual edits, copy [the template](templates/record.md) to a private category such as `projects/`. Set a title, string tags and a status. An optional `root` is an absolute project path. Use `active` for regular results and `candidate` for proposals. Both `stale` and `disabled` stay out of results. Run `reindex` after editing. Defaults in `config.toml` limit results to five hits and 1,200 characters per note.

## Privacy and limitations

The CLI runs locally. Material read by Codex enters the model context. Keep credentials, personal data, installed skill copies and private records out of public repositories. Only use a trusted private directory. Do not erase `.state` while installed.

Codex decides when to use the skill and write back. There is no background monitor. Use `$contextdock` explicitly for important handoffs. The `pending` command compares a supplied JSON map of conversation IDs and modification times with a local checkpoint. It does not fetch chats or advance that checkpoint. Windows is the primary tested environment.

## Uninstall or upgrade

From the original framework directory, use the same private path.

```powershell
python scripts/install.py "$privateDir" --uninstall
```

This keeps the private library. If managed content has changed, inspect differences before retrying. To upgrade, uninstall the old copy, install from the new version and start a fresh session.

Inspired by the project handoff and selective reading practices in [AI Workbench](https://github.com/AIPanda0222/ai-workbench).
