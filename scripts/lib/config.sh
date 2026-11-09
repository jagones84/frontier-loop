# Sourced by the bash scripts: the repository root and the archive root.
# The repository is the archive; `ARCHIVE_ROOT` overrides it for an archive that lives elsewhere.

_repo_root() { cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd; }

repo_root() { _repo_root; }

archive_root() {
  value=${ARCHIVE_ROOT:-.}
  case $value in
    /*) printf '%s\n' "$value" ;;
    *) printf '%s\n' "$(_repo_root)/$value" ;;
  esac
}
