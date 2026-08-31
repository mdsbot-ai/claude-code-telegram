---
name: claude-code-telegram-repo-skill-manifest
metadata:
  config: {
    "schema": "mds.repo-skill-manifest.v1",
    "repo": "claude-code-telegram",
    "updated_at": "2026-08-31",
    "source_window": {
      "branch": "feature/persona-bootstrap",
      "commit": "fa008b375ece8b1a9d109c093b6e98ac744af62c"
    },
    "entrypoints": [
      "src/main.py",
      "src/bot/orchestrator.py",
      "src/claude/facade.py",
      "src/claude/sdk_integration.py"
    ],
    "skills": [],
    "skill_requests": []
  }
---

# Repo Skill Manifest

## Reader Contract

Read root `CLAUDE.md` first. The repository has no repo-local `SKILL.md` files, so `CLAUDE.md` is the governing repo law and assigned agents may then load only the matching companion skills.

## Source Inventory

- Primary instructions: `CLAUDE.md`, `README.md`, `SECURITY.md`.
- Package/tooling: `pyproject.toml`, `Makefile`, `.github/workflows/`.
- Runtime: `src/` with bot, Claude SDK, configuration, security, storage, webhook, scheduler, notification, and project-thread surfaces.
- Verification: `tests/unit/` suites for Claude SDK, configuration, bot, security, storage, events, API, scheduler, and projects.
- Existing repo-local skills: none found before this manifest.
- Excluded: generated caches, local environment files, installed-package state, and credentials.

## Architecture Map

- Telegram entry/routing: `src/main.py`, `src/bot/`.
- Claude execution: `src/claude/facade.py` delegates to `src/claude/sdk_integration.py`; session state is in `src/claude/session.py`.
- Configuration: `src/config/settings.py` plus loader/environment overlays.
- Security boundary: `src/security/` and Claude tool callbacks in `src/claude/sdk_integration.py` / `src/claude/monitor.py`.
- External triggers: `src/api/`, `src/events/`, `src/scheduler/`, `src/notifications/`.
- Persistence: `src/storage/`.

## Source-to-Runtime Matrix

| Source concept | Evidence path | Runtime destination | Gate/output/test affected | Skill owner | Status |
|---|---|---|---|---|---|
| SDK system prompt and project settings | `src/claude/sdk_integration.py` | `ClaudeAgentOptions` | `tests/unit/test_claude/test_sdk_integration.py` | Repo `CLAUDE.md` + Python companion | active |
| Required runtime configuration | `src/config/settings.py` | Pydantic environment settings | `tests/unit/test_config.py` | Repo `CLAUDE.md` | active |
| Approved-directory/tool validation | `src/security/`, `src/claude/monitor.py` | SDK permission callback and tool lists | security + SDK tests | Repo `CLAUDE.md` | active |
| User-visible Claude failures | `src/claude/exceptions.py`, `src/bot/handlers/message.py` | Telegram error rendering | exception/bot tests | Repo `CLAUDE.md` | active |

## Skill Coverage

No repo-local skills exist. For persona bootstrap, root `CLAUDE.md` governs; companions are `agent-github` for fork/branch/PR delivery and `agent-python-architecture` for typed-Python/test discipline. The mdsOS `core/` three-layer rule does not apply to this external package.

## Gaps / Skill Requests

No durable repo-local skill request is justified by this bounded change.

## Maintenance Notes

- Source window: upstream `main` at `fa008b375ece8b1a9d109c093b6e98ac744af62c`.
- The v1.6.0 tag and this source window are identical for the targeted source/test paths.
- Host-installed v1.6.0 has ten additional prompt/permission lines. This fork preserves those installed approved-directory and `permission_mode` behaviors before adding persona bootstrap.
- Confidence loopholes checked: tagged/source/installed drift, duplicate project instructions, persona symlink escape, missing/unreadable sources, log content leakage, approved-directory behavior, and tool-validation regression.
- Live installation and service verification remain Q-owned.
