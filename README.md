# iEEG Session Quality Control: Automated Reports for Brain Recordings, Stimulation, and Cognitive Experiments (single-session example) (osf:8yxde)

Source: https://osf.io/8yxde/ ("iEEG Session Quality Control: Automated Reports for Brain Recordings, Stimulation, and
Cognitive Experiments"), file Example_data_M1025_ses-0.zip. It is a complete BIDS-like session, not a toy: sub-M1025 ses-0,
task EfrCourierOpenLoop (virtual-town delivery and free recall with open-loop electrical stimulation at encoding), Blackrock,
1000 Hz, 3199 s; monopolar (199 contacts, mastoid reference) and bipolar (175 pairs) EDF, events with stimulation parameters.

Changes: EDF headers anonymised (patient field X X X X, recording field 'Startdate X X X X', startdate 01.01.85 and start
time 00.00.00 per the EDF+ anonymisation convention; data records byte-identical, sha256 checked); electrodes.tsv with n/a
coordinates (contacts of the monopolar montage); source channels.json kept (they define lead / lead1 / lead2);
channel type MISC -> SEEG (the source ieeg.json counts all 199 channels as SEEG); EEGReference -> iEEGReference; the session
events.tsv is given for each acq; behavioural events kept in sourcedata/osf/beh/; .ipynb_checkpoints dropped.
## Licence and scope

Licence: CC-BY-NC-4.0. The public OSF record for this dataset (OSF project 8yxde: https://osf.io/8yxde/) now lists CC BY-NC 4.0, matching dataset_description.json; the authors granted CC BY-NC 4.0 for this NEMAR release on 2026-11-30 and updated the OSF record accordingly. This conversion contains only the exact example data converted here: file Example_data_M1025_ses-0.zip (sub-M1025 ses-0, task EfrCourierOpenLoop), as described above.

## Who may use the data
Use is governed by CC-BY-NC-4.0 (see Licence above). The source record is https://osf.io/8yxde/.
