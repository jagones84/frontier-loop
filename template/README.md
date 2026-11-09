# Template

Copy what you need, then let the scripts fill the rest.

```bash
mkdir -p data scripts/batches config
cp template/SOURCES.md SOURCES.md
cp template/batches/example.txt scripts/batches/$(date +%F)_first.txt
cp config/archive.conf.example config/archive.conf      # edit ARCHIVE_ROOT if the archive lives elsewhere
```

`tree.txt` is the shape the archive takes. `bash scripts/fetch_sources.sh` creates `data/` from the
batches; the render scripts create every generated file from the registry.
