[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm000611-blue)](https://doi.org/10.82901/nemar.nm000611)

# iEEG Session Quality Control: example session with stereo-EEG of one patient during a courier free-recall task with open-loop stimulation

The original source files (sourcedata/) are not part of this NEMAR copy: they were removed on 2026-12-25. Statements below about sourcedata/ describe earlier versions.

## Overview

Source: https://osf.io/8yxde/ ("iEEG Session Quality Control: Automated Reports for Brain Recordings, Stimulation, and Cognitive Experiments"), file `Example_data_M1025_ses-0.zip`.

This release is a single-session example subset containing 1 participant (`sub-M1025`), 1 session (`ses-0`), and 2 continuous stereo-EEG (SEEG) EDF recordings of task `EfrCourierOpenLoop` (Externalized Free Recall Courier: virtual-town delivery and free recall with open-loop electrical stimulation at encoding), acquired on a Blackrock system at 1000 Hz (3199 s duration):
- `acq-monopolar`: 199 SEEG contacts (mastoid reference)
- `acq-bipolar`: 175 SEEG bipolar pairs

## Conversion notes

- EDF headers were anonymized (`patient` field `X X X X`, `recording` field `Startdate X X X X`, start date `01.01.85`, start time `00.00.00` per the EDF+ anonymization convention; signal data records are byte-identical and SHA-256 verified).
- `sub-M1025_ses-0_space-Other_electrodes.tsv` lists the 199 monopolar contacts with `n/a` coordinates (coordinates are not included in the source release).
- Source `channels.json` sidecars were retained (defining `lead`, `lead1`, and `lead2`); channel types were updated from `MISC` to `SEEG` matching the source `ieeg.json` counts, and `EEGReference` was updated to `iEEGReference`.

## File layout

Top level:
- `dataset_description.json`: BIDS dataset metadata, source citation, license, and ethics approval.
- `README.md`: dataset overview, conversion notes, and file layout.
- `CHANGES`: release version history.
- `LICENSE`: CC-BY-NC-4.0 license text.
- `participants.tsv` / `participants.json`: participant table (1 participant).
- `task-EfrCourierOpenLoop_events.json`: task event column definitions.
- `.bidsignore`: excludes `sourcedata/` and `code/` from BIDS validation.
- `.gitignore`: ignores `.nemar/`.
- `.nemar/metadata.json`: NEMAR publication metadata.
- `.github/workflows/`: repository CI workflows (`bids-validation.yml`, `pr-merge.yml`, `version-check.yml`).

`sub-M1025/ses-0/`:
- `sub-M1025_ses-0_scans.tsv`: scan list (the two EDF recordings; `acq_time` is `n/a`).
- `ieeg/`: per acquisition (`acq-monopolar`, `acq-bipolar`): `*_ieeg.edf` recording, `*_ieeg.json` sidecar, `*_channels.tsv` and `*_channels.json` channel tables, and `*_events.tsv` event table. Also `sub-M1025_ses-0_space-Other_electrodes.tsv` and `sub-M1025_ses-0_space-Other_coordsystem.json` (coordinates `n/a`).

`code/`:
- `convert_osf_8yxde.py`: conversion entry point.
- `bids_conversion_helpers.py` and `bids_io_helpers.py`: helper modules imported by the entry point.
- `conversion_report.json` and `summary.json`: conversion summaries.
- `README.md` and `PATHS.md`: usage notes and path placeholders.


## Task and events summary

This dataset contains intracranial EEG recordings from the `EfrCourierOpenLoop` task (`acq-monopolar` and `acq-bipolar` acquisitions for `sub-M1025/ses-0`). Event onsets, durations, and trial markers for task phases and experimental events are stored in `*_events.tsv`, with full protocol and stimulation details in the associated publication (`doi:10.64898/2026.08.06.743130`).

## License and ethics

License: `CC-BY-NC-4.0` (see `LICENSE`), matching `dataset_description.json`. The dataset creator granted CC BY-NC 4.0 for this release on 2026-11-30, and the OSF API project license relationship (`https://osf.io/8yxde/`, license ID `60bf992258510b0009a5a9a6`) specifies CC BY-NC 4.0.

Ethics: De-identified intracranial EEG data collected under an experimental protocol approved by the Thomas Jefferson University Institutional Review Board (IRB #2023-2484), as reported in doi:10.64898/2026.08.06.743130.
