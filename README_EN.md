<p align="center">
  <img src="docs/assets/cover-en.png" width="100%" alt="ContextDock — Your preferences, across sessions.">
</p>

<p align="center">
  <a href="README.md">中文</a> · <strong>English</strong> · <a href="docs/guide.md">User guide (Chinese)</a> · <a href="CONTRIBUTING.md">Contributing</a> · <a href="LICENSE">MIT</a>
</p>

# ContextDock · An editable personal guide for Codex

> “When we practice, ask one question at a time. Give me a hint if I get stuck. If I’m just looking up a definition, answer directly.”

That last sentence matters. A useful preference tells Codex **when to make an exception**.

ContextDock pairs a Codex skill with local Markdown notes and a small Python CLI. Keep personal preferences, project decisions and reusable methods in a directory you control. New preferences start as proposals. You decide what gets activated.

## How a preference becomes searchable

![PowerShell replay showing candidate isolation, explicit activation and lookup from a different directory](docs/assets/personalize.gif)

The replay renders real CLI output from a fictional library. The first query finds nothing. Once the user activates the note and rebuilds the index, a second lookup from another folder retrieves the learning preference above. `dock` is a temporary PowerShell function. [Replay the commands](docs/personalization.md).

| Use case | Example |
|---|---|
| Personal tutoring | [Give a hint before the answer](examples/demo-workspace/profile/learning.md) |
| Weekly reporting | [Use the approved version, even if a newer draft exists](examples/demo-workspace/projects/monthly-report.md) |
| Editorial work | [Apply a house style to newsletters but skip internal minutes](examples/demo-workspace/experience/editorial.md) |
| Software development | [Resume with the missing test cases](examples/demo-workspace/projects/import.md) |

You can also ask Codex to look for repeated workflows worth turning into a skill. Suggestions stay separate from installed skills. Creating one requires confirmation.

## Try it without installing

Use Python 3.11+ and its standard library. If you [download the ZIP](https://github.com/Answerjy/ContextDock/archive/refs/heads/main.zip), open a terminal in the extracted directory and skip the first two commands.

```powershell
git clone https://github.com/Answerjy/ContextDock.git
cd ContextDock
python skills/contextdock/scripts/contextdock.py candidates learning --home examples/demo-workspace
python skills/contextdock/scripts/contextdock.py show profile/learning.md --home examples/demo-workspace
```

Try replacing `candidates` with `lookup`. The example is still pending, so the regular query returns nothing. To find an active note, try `lookup report`. The fictional notes include Chinese text.

## Install for Codex

These commands use Windows PowerShell. Review the [managed instructions](templates/agents.md) first. Choose a trusted private directory outside the source tree.

```powershell
$privateDir = Join-Path $HOME 'ContextDock-Private'
python scripts/install.py "$privateDir"
```

The installer copies the skill into `~/.agents/skills/contextdock`, appends a marked section to the global `AGENTS.md` in `CODEX_HOME` (default `~/.codex`), and saves the backup and uninstall manifest under the private directory's `.state` folder. It does not import chats or move projects.

Open a new Codex session in your actual project directory. Try these prompts in order.

1. “Use $contextdock to propose this study preference. Quiz me one question at a time, but answer definitions directly.”
2. “I approve the preference for practice sessions only. Activate it, rebuild the index and verify the lookup.”
3. In a fresh session, “Use $contextdock to check my study preferences and quiz me on SQL.” Then ask for a definition and compare the response.

## Inspect and maintain notes

```powershell
$tool = Join-Path $HOME '.agents/skills/contextdock/scripts/contextdock.py'
python $tool lookup
python $tool candidates
python $tool check
python $tool reindex
```

A record matches when the current directory is under its registered root or the query contains a complete tag, ignoring case. Use `show` with a returned path. Search does not match arbitrary words in the body.

For manual edits, copy [the template](templates/record.md) to a private category such as `projects/`. Set a title, string tags and a status. An optional `root` is an absolute project path. Use `active` for regular results and `candidate` for proposals. Both `stale` and `disabled` stay out of results. Run `reindex` after editing. Defaults in `config.toml` limit results to five hits and 1,200 characters per note.

## Privacy and limitations

The CLI runs locally. Material read by Codex enters the model context. Keep credentials, personal data, installed skill copies and private records out of public repositories. Do not erase `.state` while installed.

Codex decides when to use the skill and write back. There is no background monitor. Use `$contextdock` explicitly for important handoffs. The `pending` command compares a supplied JSON map of conversation IDs and modification times with a local checkpoint. It does not fetch chats or advance that checkpoint. Windows is the primary tested environment.

## Uninstall or upgrade

From the original framework directory, use the same private path.

```powershell
python scripts/install.py "$privateDir" --uninstall
```

Private notes stay in place. If managed content has changed, inspect differences before retrying. To upgrade, uninstall the old copy, install from the new version and start a fresh session.

Inspired by the project handoff and selective reading practices in [AI Workbench](https://github.com/AIPanda0222/ai-workbench).
