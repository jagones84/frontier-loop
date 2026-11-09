"""Where things live: the repository, and the archive it renders.

`ARCHIVE_ROOT` comes from the environment or from `config/archive.conf` (gitignored, copied from
`config/archive.conf.example`); a relative value is resolved against the repository root. Nothing
here hardcodes a machine path.
"""
from __future__ import annotations

import os

LIB = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.dirname(LIB)
REPO = os.path.dirname(SCRIPTS)
CONFIG = os.path.join(REPO, "config", "archive.conf")


def conf() -> dict[str, str]:
    """`KEY=value` lines from the config file; an absent file simply yields no keys."""
    values: dict[str, str] = {}
    if not os.path.isfile(CONFIG):
        return values
    with open(CONFIG, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            values[key.strip()] = value.strip().strip('"')
    return values


def repo_root() -> str:
    """The checkout that holds `scripts/`, `SKILLS/` and this file."""
    return REPO


def archive_root() -> str:
    """Where `data/`, `SOURCES.md` and the generated files live. Defaults to the repository."""
    raw = os.environ.get("ARCHIVE_ROOT") or conf().get("ARCHIVE_ROOT") or "."
    return os.path.abspath(raw if os.path.isabs(raw) else os.path.join(REPO, raw))
