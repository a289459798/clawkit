# ClawKit

**Languages / 语言:** [English](README.en.md) · [简体中文](README.md)

ClawKit is a **macOS desktop client** for [OpenClaw](https://docs.openclaw.ai), built with **Tauri 2**, **React**, and **TypeScript**. It runs alongside a local OpenClaw Gateway to manage conversations, models, skills, channel connectivity, and usage reporting. It is **not** a standalone agent runtime and **requires** an OpenClaw installation on the same machine.

This repository **publishes signed disk images (`.dmg`) only** and **does not contain application source code**. Development and issue tracking live in the separate **clawx** repository (typically checked out beside this tree).

| Item | Detail |
| --- | --- |
| Source | `clawx` (separate repo) |
| Runtime | Local OpenClaw with a reachable Gateway |
| OpenClaw setup | <https://docs.openclaw.ai/install> |

## Downloads

| Architecture | File |
| --- | --- |
| Apple Silicon (arm64) | `ClawKit_0.1.2_aarch64.dmg` |
| Intel (x86_64) | `ClawKit_0.1.2_x64.dmg` |

The build version matches the `version` field in clawx `src-tauri/tauri.conf.json`. If you only have artifacts from this repo, treat the filename as authoritative.

## Capabilities

- **Onboarding & integration**: Detect OpenClaw installation and Gateway readiness; obtain explicit consent before mutating sensitive settings such as `gateway.controlUi.allowedOrigins`.
- **Sessions & workspace**: Tree and card layouts across agents/sessions; live status, latest-reply snippets, and token counters; visibility toggles for the active workspace.
- **Chat & tool UX**: Collapsible blocks for consecutive tool invocations without losing full output; focus mode to reduce peripheral panels.
- **Models & agents**: Provider configuration (keys, base URL, OAuth hand-off, defaults) and agent authoring flows in the desktop shell.
- **Channels**: Centralized channel status and configuration entry points; guided flows for channels such as WeChat (install, enable, login, plugin update checks).
- **Skills**: Skill inventory and enablement with Gateway-first data and snapshot fallback.
- **Usage**: Aggregated token and cache read/write metrics at session and global scopes.
- **Scheduling**: Desktop UI for OpenClaw cron jobs (create, edit, execute, remove).
- **Updates**: Detect newer OpenClaw CLI releases and surface upgrade actions in-app.
- **Ancillary UI**: Optional lightweight companion surfaces (e.g., conversation state indicators).

## Screenshots

There are **16** PNG files under `assets/screenshots/article/<filename>` (paths relative to the repo root). Commit or check out this directory together with the README so GitHub and local previews can resolve the images.

**File list:**

```
assets/screenshots/article/01-install-detect.png
assets/screenshots/article/02-openclaw-multi-switch.png
assets/screenshots/article/03-clawkit-workspace.png
assets/screenshots/article/04-tools-flood.png
assets/screenshots/article/05-tools-collapsed.png
assets/screenshots/article/06-focus-mode.png
assets/screenshots/article/07-create-agent.png
assets/screenshots/article/08-edit-agent-md.png
assets/screenshots/article/09-model-config.png
assets/screenshots/article/10-oauth.png
assets/screenshots/article/11-wechat-channel.png
assets/screenshots/article/12-usage-global.png
assets/screenshots/article/13-usage-session.png
assets/screenshots/article/14-cron.png
assets/screenshots/article/15-openclaw-update.png
assets/screenshots/article/16-community-pet.png
```

| # | File | Caption |
|---|------|---------|
| 1 | `01-install-detect.png` | First-run / environment & Gateway checks |
| 2 | `02-openclaw-multi-switch.png` | Multi-session switching (comparison surface) |
| 3 | `03-clawkit-workspace.png` | ClawKit multi-session workspace |
| 4 | `04-tools-flood.png` | Dense tool output (comparison) |
| 5 | `05-tools-collapsed.png` | Collapsed tool-call groups |
| 6 | `06-focus-mode.png` | Focus mode |
| 7 | `07-create-agent.png` | Create agent |
| 8 | `08-edit-agent-md.png` | Edit agent brief / markdown |
| 9 | `09-model-config.png` | Model & provider setup |
| 10 | `10-oauth.png` | OAuth hand-off |
| 11 | `11-wechat-channel.png` | WeChat channel & plugin flow |
| 12 | `12-usage-global.png` | Global usage |
| 13 | `13-usage-session.png` | Session usage |
| 14 | `14-cron.png` | Scheduled jobs (cron) |
| 15 | `15-openclaw-update.png` | OpenClaw update prompt |
| 16 | `16-community-pet.png` | Desktop companion / state |

### Inline previews (ordered)

<p><strong>1 — 01-install-detect.png</strong> · First-run checks<br/>
<img src="assets/screenshots/article/01-install-detect.png" alt="01-install-detect" width="800" /></p>

<p><strong>2 — 02-openclaw-multi-switch.png</strong> · Multi-session comparison<br/>
<img src="assets/screenshots/article/02-openclaw-multi-switch.png" alt="02-openclaw-multi-switch" width="800" /></p>

<p><strong>3 — 03-clawkit-workspace.png</strong> · Workspace<br/>
<img src="assets/screenshots/article/03-clawkit-workspace.png" alt="03-clawkit-workspace" width="800" /></p>

<p><strong>4 — 04-tools-flood.png</strong> · Dense tool output<br/>
<img src="assets/screenshots/article/04-tools-flood.png" alt="04-tools-flood" width="800" /></p>

<p><strong>5 — 05-tools-collapsed.png</strong> · Collapsed tools<br/>
<img src="assets/screenshots/article/05-tools-collapsed.png" alt="05-tools-collapsed" width="800" /></p>

<p><strong>6 — 06-focus-mode.png</strong> · Focus mode<br/>
<img src="assets/screenshots/article/06-focus-mode.png" alt="06-focus-mode" width="800" /></p>

<p><strong>7 — 07-create-agent.png</strong> · Create agent<br/>
<img src="assets/screenshots/article/07-create-agent.png" alt="07-create-agent" width="800" /></p>

<p><strong>8 — 08-edit-agent-md.png</strong> · Edit agent<br/>
<img src="assets/screenshots/article/08-edit-agent-md.png" alt="08-edit-agent-md" width="800" /></p>

<p><strong>9 — 09-model-config.png</strong> · Models<br/>
<img src="assets/screenshots/article/09-model-config.png" alt="09-model-config" width="800" /></p>

<p><strong>10 — 10-oauth.png</strong> · OAuth<br/>
<img src="assets/screenshots/article/10-oauth.png" alt="10-oauth" width="800" /></p>

<p><strong>11 — 11-wechat-channel.png</strong> · WeChat channel<br/>
<img src="assets/screenshots/article/11-wechat-channel.png" alt="11-wechat-channel" width="800" /></p>

<p><strong>12 — 12-usage-global.png</strong> · Global usage<br/>
<img src="assets/screenshots/article/12-usage-global.png" alt="12-usage-global" width="800" /></p>

<p><strong>13 — 13-usage-session.png</strong> · Session usage<br/>
<img src="assets/screenshots/article/13-usage-session.png" alt="13-usage-session" width="800" /></p>

<p><strong>14 — 14-cron.png</strong> · Cron<br/>
<img src="assets/screenshots/article/14-cron.png" alt="14-cron" width="800" /></p>

<p><strong>15 — 15-openclaw-update.png</strong> · Update prompt<br/>
<img src="assets/screenshots/article/15-openclaw-update.png" alt="15-openclaw-update" width="800" /></p>

<p><strong>16 — 16-community-pet.png</strong> · Companion<br/>
<img src="assets/screenshots/article/16-community-pet.png" alt="16-community-pet" width="800" /></p>

## Install (macOS)

1. Download the `.dmg` for your CPU architecture.
2. Mount the image and copy **ClawKit** to Applications.
3. If Gatekeeper blocks the launch, approve it under **System Settings → Privacy & Security** or use **Open** from the context menu.
4. Ensure OpenClaw is installed and the Gateway is bound per upstream documentation; ClawKit consumes local Gateway APIs for data and messaging.

## Scope & security

- **Distribution**: Use this repository for release artifacts and packaging docs; route product defects to **clawx**.
- **Supply chain**: Install only from project Releases or another trusted distributor; avoid unknown binaries that impersonate ClawKit.

## Maintaining screenshots

Replace PNGs under `assets/screenshots/article/` in place. Optional montage helper (requires [uv](https://github.com/astral-sh/uv) + Pillow):

```bash
uv run --with pillow scripts/stitch_screenshots.py --raw assets/screenshots/article --max-width 880
```
