# iEEG Session Quality Control: Automated Reports for Brain Recordings, Stimulation, and Cognitive Experiments (single-session example)

## Overview

Source: https://osf.io/8yxde/ ("iEEG Session Quality Control: Automated Reports for Brain Recordings, Stimulation, and Cognitive Experiments"), file `Example_data_M1025_ses-0.zip`.

This release is a single-session example subset containing 1 participant (`sub-M1025`), 1 session (`ses-0`), and 2 continuous stereo-EEG (SEEG) EDF recordings of task `EfrCourierOpenLoop` (Externalized Free Recall Courier: virtual-town delivery and free recall with open-loop electrical stimulation at encoding), acquired on a Blackrock system at 1000 Hz (3199 s duration):
- `acq-monopolar`: 199 SEEG contacts (mastoid reference)
- `acq-bipolar`: 175 SEEG bipolar pairs

## Conversion notes

- EDF headers were anonymized (`patient` field `X X X X`, `recording` field `Startdate X X X X`, start date `01.01.85`, start time `00.00.00` per the EDF+ anonymization convention; signal data records are byte-identical and SHA-256 verified).
- `electrodes.tsv` lists the 199 monopolar contacts with `n/a` coordinates (coordinates are not included in the source release).
- Source `channels.json` sidecars were retained (defining `lead`, `lead1`, and `lead2`); channel types were updated from `MISC` to `SEEG` matching the source `ieeg.json` counts, and `EEGReference` was updated to `iEEGReference`.
- Session `events.tsv` is provided for each acquisition, and original behavioral event files are retained in `sourcedata/osf/beh/`.

## File layout

- `dataset_description.json`: BIDS dataset metadata, source citation, license, and ethics approval.
- `README.md`: dataset overview, conversion notes, and file layout.
- `CHANGES`: release version history.
- `LICENSE`: CC-BY-NC-4.0 license text.
- `participants.tsv` / `participants.json`: participant table (1 participant).
- `task-EfrCourierOpenLoop_events.json`: task event column definitions.
- `sub-M1025/ses-0/ieeg/`: anonymized monopolar and bipolar SEEG EDF recordings, sidecars, channel tables, event tables, and electrode/coordsystem metadata.
- `code/`: conversion scripts (`code/convert_osf_8yxde.py`, `code/bids_conversion_helpers.py`, `code/bids_io_helpers.py`) and conversion summaries.
- `sourcedata/osf/`: source behavioral event files (`sourcedata/osf/beh/`) and OSF record metadata/checksums.

## License and ethics

License: `CC-BY-NC-4.0` (see `LICENSE`). The public OSF record (https://osf.io/8yxde/) lists CC BY-NC 4.0, matching `dataset_description.json`; the authors granted CC BY-NC 4.0 for this NEMAR release on 2026-11-30 and updated the OSF record accordingly.

Ethics: De-identified intracranial EEG data collected under an experimental protocol approved by the Thomas Jefferson University Institutional Review Board (IRB #2023-2484), as reported in doi:10.64898/2026.08.06.743130.
