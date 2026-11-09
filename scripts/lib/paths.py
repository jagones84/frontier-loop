"""Where things live: the repository, and the archive it renders.

The repository **is** the archive: `data/`, `SOURCES.md` and the generated files live beside
`scripts/`. An archive that lives elsewhere is selected with the `ARCHIVE_ROOT` environment variable
(relative values are resolved against the repository root). No config file, no machine path.
"""
from __future__ import annotations

import os

LIB = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.dirname(LIB)
REPO = os.path.dirname(SCRIPTS)


def repo_root() -> str:
    """The checkout that holds `scripts/`, `SKILLS/` and this file."""
    return REPO


def archive_root() -> str:
    """Where `data/`, `SOURCES.md` and the generated files live. Defaults to the repository."""
    raw = os.environ.get("ARCHIVE_ROOT") or "."
    return os.path.abspath(raw if os.path.isabs(raw) else os.path.join(REPO, raw))
