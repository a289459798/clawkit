# Changelog

**Languages:** [English](CHANGELOG.en.md) · [简体中文](CHANGELOG.md)

All notable changes to **macOS disk images (`.dmg`) published from this repository** are documented here. For application code and feature-level history, refer to the **clawx** source repository; this distribution repo is updated when tagged builds are produced from clawx.

Entries are listed in reverse chronological order. Suggested sections: **Added**, **Changed**, **Fixed**, **Security**, **Known issues**.

---

## [Unreleased]

- (Nothing yet; accumulate changes here before the next release.)

---

## [0.1.2] — 2026-05-09

### Added

- Initial **macOS** artifacts: `ClawKit_0.1.2_aarch64.dmg` (Apple Silicon), `ClawKit_0.1.2_x64.dmg` (Intel).
- README and screenshot assets under `assets/screenshots/article/`.
- This changelog for ongoing release notes.

### Notes

- App `version` matches clawx `src-tauri/tauri.conf.json` (`0.1.2`).
- **OpenClaw** with a working local Gateway remains mandatory; see <https://docs.openclaw.ai/install>.

---

## Maintenance

1. When shipping a new `.dmg`, add a `[x.y.z] — YYYY-MM-DD` section with user-visible deltas; fold any confirmed `[Unreleased]` items into it.
2. For documentation/screenshot-only updates without a new binary, add a **Docs** bullet under the current release or keep in `[Unreleased]` until the next artifact ships.
3. **Security** fixes must be called out explicitly and mirrored on the GitHub Release where applicable.
