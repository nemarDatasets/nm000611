# Configurable paths in `code/`

No absolute machine paths are shipped. Paths come from environment variables and default to the `<PATH_TO_DATA>` placeholder.

| file | variable | what to set |
|---|---|---|
| `code/convert_osf_8yxde.py` | `RUN` (required) | per-run working directory; the OSF 8yxde archive must be extracted under `$RUN/osf_8yxde/x/` |
| `code/bids_conversion_helpers.py` | `R` (default `<PATH_TO_DATA>`) | root of the local working tree (`source/` and `bids_work/` subfolders) |
| `code/bids_io_helpers.py` | `R` (default `<PATH_TO_DATA>`) | root of the local working tree (not used for file access) |
