"""Standalone Claude persona bootstrap loading."""

from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
from typing import Tuple

import structlog

from .exceptions import PersonaBootstrapError

logger = structlog.get_logger()


@dataclass(frozen=True)
class PersonaSource:
    """One canonical persona source and its stable prompt label."""

    label: str
    relative_path: Path


PERSONA_SOURCES: Tuple[PersonaSource, ...] = (
    PersonaSource(
        label="STANDALONE_CLAUDE_SOUL",
        relative_path=Path("agents/claude/standalone-telegram/SOUL.md"),
    ),
    PersonaSource(
        label="STANDALONE_CLAUDE_IDENTITY",
        relative_path=Path("agents/claude/standalone-telegram/IDENTITY.md"),
    ),
)


def load_persona_bootstrap(workspace_root: Path) -> str:
    """Load canonical persona files in order with boundary and receipt checks."""
    resolved_workspace = workspace_root.resolve()
    sections = []

    for source in PERSONA_SOURCES:
        source_relative_path = source.relative_path.as_posix()
        candidate = resolved_workspace / source.relative_path

        try:
            resolved_source = candidate.resolve(strict=True)
        except (OSError, RuntimeError) as error:
            raise PersonaBootstrapError(
                code="persona_bootstrap_missing",
                source_relative_path=source_relative_path,
            ) from error

        try:
            resolved_source.relative_to(resolved_workspace)
        except ValueError as error:
            raise PersonaBootstrapError(
                code="persona_bootstrap_outside_workspace",
                source_relative_path=source_relative_path,
            ) from error

        try:
            content = resolved_source.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as error:
            raise PersonaBootstrapError(
                code="persona_bootstrap_missing",
                source_relative_path=source_relative_path,
            ) from error

        logger.info(
            "Loaded standalone Claude persona source",
            source_relative_path=source_relative_path,
            character_count=len(content),
            content_sha256=sha256(content.encode("utf-8")).hexdigest(),
        )
        sections.append(
            f"[{source.label} source={source_relative_path}]\n"
            f"{content}\n"
            f"[/{source.label}]"
        )

    return "\n\n".join(sections)
