# Configurable paths in `code/`

All hardcoded environment paths in the conversion scripts have been replaced with the `<PATH_TO_DATA>` placeholder (configurable via the `R` environment variable).

| file | placeholder | what to use |
|---|---|---|
| `code/convert_osf_8yxde.py` | `<PATH_TO_DATA>` | local working directory containing the OSF 8yxde source archive |
| `code/bids_conversion_helpers.py` | `<PATH_TO_DATA>` | local working directory (`$R`) |
| `code/bids_io_helpers.py` | `<PATH_TO_DATA>` | local working directory (`$R`) |
