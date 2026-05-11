# ClawKit

**语言 / Languages:** [简体中文](README.md) · [English](README.en.md)

ClawKit 是面向 [OpenClaw](https://docs.openclaw.ai) 的 **macOS 桌面客户端**，基于 **Tauri 2**、**React** 与 **TypeScript**。它在本地与本机 OpenClaw Gateway 协同工作，用于集中管理会话、模型、技能、通道连接与用量；**不能**脱离 OpenClaw 环境单独作为独立智能体后端使用。

本仓库 **仅提供已签名的磁盘映像（`.dmg`）**，**不包含应用源码**。开发与缺陷跟踪请在 **clawx** 仓库进行（可与本仓库并列检出）。

| 项目 | 说明 |
| --- | --- |
| 源码 | `clawx`（单独仓库） |
| 运行时依赖 | 本机已安装并可通过 Gateway 访问的 OpenClaw |
| 官方安装说明 | <https://docs.openclaw.ai/install> |

## 下载

| 架构 | 文件 |
| --- | --- |
| Apple Silicon (arm64) | `ClawKit_0.1.2_aarch64.dmg` |
| Intel (x86_64) | `ClawKit_0.1.2_x64.dmg` |

版本号与 **clawx** 中 `src-tauri/tauri.conf.json` 的 `version` 字段保持一致；若仅持有本仓库构建产物，以文件名中的版本为准。

## 功能概览

- **引导与集成**：启动时检测 OpenClaw 安装与 Gateway 可用性；在写入 `gateway.controlUi.allowedOrigins` 等敏感配置前进行确认，降低「界面可用但后端未联通」的误判。
- **会话与工作区**：多 Agent、多会话的树形与卡片视图；状态、最近回复摘要与 token 用量在列表侧增量刷新；支持工作区内展示的显示/隐藏控制。
- **对话与工具展示**：连续工具调用可折叠呈现，完整输出仍可查；提供专注模式以收敛次要面板。
- **模型与 Agent**：Provider、API 密钥、Base URL、OAuth 与默认模型等以界面流程维护；Agent 创建与说明文件编辑在桌面端完成。
- **通道**：Channel 状态与配置入口集中展示；支持微信等通道的安装、启用、登录与插件更新检查等流程。
- **技能**：Skills 列表与启用状态管理（以 Gateway 为主数据源，本地快照为降级方案）。
- **用量**：会话级与全局维度的 token、缓存读写等统计汇总。
- **计划任务**：与 OpenClaw cron 能力对接的桌面端管理界面（创建、编辑、运行与删除等）。
- **更新**：检测 OpenClaw CLI 新版本并在客户端内提供更新入口。
- **附属 UI**：可选桌面伴侣窗口等轻量可视化，用于展示当前会话状态。

## 截图

共 **16** 张 PNG，路径相对于仓库根目录为 `assets/screenshots/article/<文件名>`。请将该目录与 README 一并提交或检出，远程主页与本地预览才能加载图片。

**文件列表：**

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

| # | 文件 | 说明 |
|---|------|------|
| 1 | `01-install-detect.png` | 首次运行、环境与 OpenClaw / Gateway 检测 |
| 2 | `02-openclaw-multi-switch.png` | 多会话切换（对照界面） |
| 3 | `03-clawkit-workspace.png` | ClawKit 多会话工作区 |
| 4 | `04-tools-flood.png` | 高密度工具输出（对照） |
| 5 | `05-tools-collapsed.png` | 工具调用折叠展示 |
| 6 | `06-focus-mode.png` | 专注模式 |
| 7 | `07-create-agent.png` | 创建 Agent |
| 8 | `08-edit-agent-md.png` | 编辑 Agent 说明 / Markdown |
| 9 | `09-model-config.png` | 模型与 Provider 配置 |
| 10 | `10-oauth.png` | OAuth 授权入口 |
| 11 | `11-wechat-channel.png` | 微信通道与插件流程 |
| 12 | `12-usage-global.png` | 全局用量统计 |
| 13 | `13-usage-session.png` | 会话级用量 |
| 14 | `14-cron.png` | 计划任务（cron） |
| 15 | `15-openclaw-update.png` | OpenClaw 更新提示 |
| 16 | `16-community-pet.png` | 桌面伴侣 / 状态展示 |

### 预览（按序号嵌入）

<p><strong>1 — 01-install-detect.png</strong> · 首次运行与环境检测<br/>
<img src="assets/screenshots/article/01-install-detect.png" alt="01-install-detect" width="800" /></p>

<p><strong>2 — 02-openclaw-multi-switch.png</strong> · 多会话切换（对照）<br/>
<img src="assets/screenshots/article/02-openclaw-multi-switch.png" alt="02-openclaw-multi-switch" width="800" /></p>

<p><strong>3 — 03-clawkit-workspace.png</strong> · ClawKit 工作区<br/>
<img src="assets/screenshots/article/03-clawkit-workspace.png" alt="03-clawkit-workspace" width="800" /></p>

<p><strong>4 — 04-tools-flood.png</strong> · 高密度工具输出（对照）<br/>
<img src="assets/screenshots/article/04-tools-flood.png" alt="04-tools-flood" width="800" /></p>

<p><strong>5 — 05-tools-collapsed.png</strong> · 工具调用折叠<br/>
<img src="assets/screenshots/article/05-tools-collapsed.png" alt="05-tools-collapsed" width="800" /></p>

<p><strong>6 — 06-focus-mode.png</strong> · 专注模式<br/>
<img src="assets/screenshots/article/06-focus-mode.png" alt="06-focus-mode" width="800" /></p>

<p><strong>7 — 07-create-agent.png</strong> · 创建 Agent<br/>
<img src="assets/screenshots/article/07-create-agent.png" alt="07-create-agent" width="800" /></p>

<p><strong>8 — 08-edit-agent-md.png</strong> · 编辑 Agent 说明<br/>
<img src="assets/screenshots/article/08-edit-agent-md.png" alt="08-edit-agent-md" width="800" /></p>

<p><strong>9 — 09-model-config.png</strong> · 模型与 Provider<br/>
<img src="assets/screenshots/article/09-model-config.png" alt="09-model-config" width="800" /></p>

<p><strong>10 — 10-oauth.png</strong> · OAuth 授权<br/>
<img src="assets/screenshots/article/10-oauth.png" alt="10-oauth" width="800" /></p>

<p><strong>11 — 11-wechat-channel.png</strong> · 微信通道<br/>
<img src="assets/screenshots/article/11-wechat-channel.png" alt="11-wechat-channel" width="800" /></p>

<p><strong>12 — 12-usage-global.png</strong> · 全局用量<br/>
<img src="assets/screenshots/article/12-usage-global.png" alt="12-usage-global" width="800" /></p>

<p><strong>13 — 13-usage-session.png</strong> · 会话用量<br/>
<img src="assets/screenshots/article/13-usage-session.png" alt="13-usage-session" width="800" /></p>

<p><strong>14 — 14-cron.png</strong> · 计划任务<br/>
<img src="assets/screenshots/article/14-cron.png" alt="14-cron" width="800" /></p>

<p><strong>15 — 15-openclaw-update.png</strong> · OpenClaw 更新提示<br/>
<img src="assets/screenshots/article/15-openclaw-update.png" alt="15-openclaw-update" width="800" /></p>

<p><strong>16 — 16-community-pet.png</strong> · 桌面伴侣<br/>
<img src="assets/screenshots/article/16-community-pet.png" alt="16-community-pet" width="800" /></p>

## 安装（macOS）

1. 下载与机器架构匹配的 `.dmg`。
2. 挂载映像并将 **ClawKit** 拖入「应用程序」。
3. 若被 Gatekeeper 拦截，在「系统设置 → 隐私与安全性」中允许，或对应用使用右键「打开」。
4. 确保本机 OpenClaw 已按文档完成安装并完成 Gateway 绑定；ClawKit 通过本地 Gateway 访问数据与发送指令。

## 仓库范围与安全

- **分发物**：此处 Issue/PR 仅适用于安装包与文档；**应用行为与源码** 请在 **clawx** 提交。
- **获取渠道**：请从本项目 Releases 或你信任的构建来源获取 `.dmg`，勿执行来源不明的同名程序。

## 维护文档配图

替换 `assets/screenshots/article/` 中同名 PNG 即可。若需将多张图拼接为单张素材，可使用仓库内脚本（需 [uv](https://github.com/astral-sh/uv) 与 Pillow）：

```bash
uv run --with pillow scripts/stitch_screenshots.py --raw assets/screenshots/article --max-width 880
```
