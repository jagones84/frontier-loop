# Sourced by the scripts: one place that answers "where is the repository, where is the archive".
# Values come from config/archive.conf (gitignored); every path is relative to the repository root
# unless it starts with a slash. Nothing here hardcodes a machine path.

_repo_root() { cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd; }

conf_value() {
  [ -f "$(_repo_root)/config/archive.conf" ] || return 0
  sed -n "s/^$1=//p" "$(_repo_root)/config/archive.conf" 2>/dev/null | tail -n 1 | tr -d '\r'
}

# A config value that names a path, resolved against the repository root.
conf_path() {
  value=$(conf_value "$1")
  [ -n "$value" ] || return 0
  case $value in
    /*) printf '%s\n' "$value" ;;
    *) printf '%s/%s\n' "$(_repo_root)" "$value" ;;
  esac
}

repo_root() { _repo_root; }

archive_root() {
  value=$(conf_value ARCHIVE_ROOT)
  value=${value:-.}
  case $value in
    /*) printf '%s\n' "$value" ;;
    *) ( cd "$(_repo_root)/$value" 2>/dev/null && pwd ) ;;
  esac
}

# `skill <name> <path>` lines: what this checkout links into SKILLS/ instead of owning.
skill_links() {
  [ -f "$(_repo_root)/config/archive.conf" ] || return 0
  sed -n 's/^skill //p' "$(_repo_root)/config/archive.conf" | tr -d '\r'
}
