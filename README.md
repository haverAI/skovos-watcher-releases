# Skovos live session Watcher

Follow a local Claude Code session or Codex rollout. The Watcher reads transcript events and displays observed tool calls, results, and policy flags. Local observation works without a Skovos API key.

## Install the CLI with live Watcher

With Node.js 18 or newer, install or update [Skovos from npm](https://www.npmjs.com/package/skovos).

```sh
npm install -g skovos
skovos watch
```

For the exact package tested with this preview, [download the CLI 2.8.1 tarball](https://github.com/haverAI/skovos-watcher-releases/releases/download/v0.1.0-preview.2/skovos-2.8.1.tgz) and run `npm install -g ./skovos-2.8.1.tgz`.

The default command follows the most recently active local Claude Code session. To choose a session, use its file path.

```sh
skovos watch /path/to/claude-session.jsonl
skovos watch --no-claude --codex /path/to/codex-rollout.jsonl
```

In CLI 2.8.1, `skovos watch --demo` runs the scripted demo. The earlier CLI 2.8.0 runs the demo whenever you invoke `skovos watch`.

## Install just the Watcher

On macOS or Linux with Homebrew, use the Skovos tap.

```sh
brew install haverAI/skovos/skovos-watcher
skovos-watcher
```

On Windows with Scoop, add the bucket once and install the standalone command.

```powershell
scoop bucket add skovos https://github.com/haverAI/skovos-cli
scoop install skovos/skovos-watcher
skovos-watcher
```

## Download just the Watcher

Pick the archive for your OS and CPU. Extract it and open a terminal in the extracted directory.

| Platform | x64 | ARM64 |
| --- | --- | --- |
| macOS | [Intel](https://github.com/haverAI/skovos-watcher-releases/releases/download/v0.1.0-preview.2/skovos-watcher-macos-x64.tar.gz) | [Apple Silicon](https://github.com/haverAI/skovos-watcher-releases/releases/download/v0.1.0-preview.2/skovos-watcher-macos-arm64.tar.gz) |
| Windows | [Intel and AMD](https://github.com/haverAI/skovos-watcher-releases/releases/download/v0.1.0-preview.2/skovos-watcher-windows-x64.zip) | [Arm](https://github.com/haverAI/skovos-watcher-releases/releases/download/v0.1.0-preview.2/skovos-watcher-windows-arm64.zip) |
| Linux | [Intel and AMD](https://github.com/haverAI/skovos-watcher-releases/releases/download/v0.1.0-preview.2/skovos-watcher-linux-x64.tar.gz) | [Arm](https://github.com/haverAI/skovos-watcher-releases/releases/download/v0.1.0-preview.2/skovos-watcher-linux-arm64.tar.gz) |

Run `./skovos-watcher` on macOS or Linux, or `.\skovos-watcher.exe` on Windows. The standalone executable accepts the same session paths, `--no-claude`, `--codex`, `--summary` and `--dump` options as the live CLI. Press `Ctrl+C` to quit. With the agent prompt enabled, you can also enter `/quit`.

The watcher observes tool activity and shows what local policy would decide. It can also read the local desktop sensor feed if one is present, and accepts input for a local IT agent. Add `--no-agent --no-desktop` for transcript-only viewing.

These preview builds lack publisher signatures and Apple notarization. [SHA256SUMS](https://github.com/haverAI/skovos-watcher-releases/releases/download/v0.1.0-preview.2/SHA256SUMS) lists hashes for the six archives and the combined CLI package.

The [release archive tests](https://github.com/haverAI/skovos-watcher-releases/actions/runs/48893397370) and [npm install tests](https://github.com/haverAI/skovos-watcher-releases/actions/runs/48895734483) use disposable Claude Code and Codex transcripts. Each test appends an event after startup and checks that the Watcher counts the new tool call.
