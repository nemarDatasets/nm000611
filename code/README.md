# Conversion code

Conversion entry point: `code/convert_osf_8yxde.py` (the `osf_8yxde` handler, which converts the OSF 8yxde example session).

Helper modules shipped alongside the entry point:
- `code/bids_conversion_helpers.py`: shared BIDS metadata and EDF header anonymization utilities imported by `code/convert_osf_8yxde.py`.
- `code/bids_io_helpers.py`: TSV/JSON and checksum I/O utilities imported by `code/bids_conversion_helpers.py`.
- `code/conversion_report.json` and `code/summary.json`: summary metadata recorded during conversion.

Third-party Python packages imported (not shipped): `h5py`, `mne`, `numpy`, `pybv`, `pyxdf`, `scipy`. Every other import resolves to the Python standard library or to a module in this `code/` folder.

See `code/PATHS.md` for configurable path placeholders (`<PATH_TO_DATA>`).
