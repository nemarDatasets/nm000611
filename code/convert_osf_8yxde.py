#!/usr/bin/env python3
"""BIDS-iEEG conversion of the OSF 8yxde example session (sub-M1025, ses-0).
usage: RUN=<PATH_TO_DATA>/run python3 convert_osf_8yxde.py osf_8yxde
       expects $RUN/osf_8yxde/x/Example_data_M1025_ses-0.zip (extracted); writes $RUN/osf_8yxde/bids_draft/ and conversion_report.json
Pattern follows conversion helper: BrainVision IEEE float32 in microvolts via pybv, MNE read-back check per run,
channels/electrodes(n/a)/coordsystem/scans/participants/README/dataset_description, sourcedata/<repo> record copy, code/ copy.
Per-dataset facts (sampling rate, units, preprocessing, task) are cited from the source record / paper in each handler."""
import csv, json, os, shutil, sys
from collections import Counter
import numpy as np

RUN = os.environ["RUN"]  # per-run working directory, e.g. <PATH_TO_DATA>/run
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)  # bids_conversion_helpers.py ships in code/
from bids_conversion_helpers import wtsv, wjson, wjson_any, dataset_description, bidsignore, ieeg_sidecar  # noqa: E402

SLUG = sys.argv[1]
D = os.path.join(RUN, SLUG)
OUT = os.path.join(D, "bids_draft")
REC = []


def fresh():
    if os.path.exists(os.path.join(OUT, ".nemar")):
        sys.exit("REFUSE: tree has .nemar")
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT, mode=0o700)


def write_run(sub, task, data_uv, sfreq, names, types, units="µV", run=None, ses=None, desc=None, sidecar=None, events=None,
              ch_extra=None, low="n/a", high="n/a", reference="n/a"):
    """data_uv: (n_ch, n_samp) in microvolts (non-voltage channels in their own units, given via units list)"""
    import mne, pybv
    ent = f"sub-{sub}" + (f"_ses-{ses}" if ses else "") + f"_task-{task}" + (f"_run-{run}" if run is not None else "")
    d = os.path.join(OUT, f"sub-{sub}", *( [f"ses-{ses}"] if ses else []), "ieeg")
    os.makedirs(d, exist_ok=True)
    x = np.asarray(data_uv, dtype=np.float64)
    assert units == "µV", "only microvolt channels are supported"
    units = [units] * len(names)
    pybv.write_brainvision(data=x * 1e-6, sfreq=sfreq, ch_names=names, fname_base=ent + "_ieeg", folder_out=d, overwrite=True,
                           unit="µV", fmt="binary_float32")
    got = mne.io.read_raw_brainvision(os.path.join(d, ent + "_ieeg.vhdr"), preload=True, verbose="error").get_data() * 1e6
    err = float(np.max(np.abs(got - x)) / max(float(np.max(np.abs(x))), 1e-12))
    del got
    rows = []
    for i, n in enumerate(names):
        r = {"name": n, "type": types[i], "units": units[i], "low_cutoff": low, "high_cutoff": high, "sampling_frequency": sfreq,
             "reference": reference, "group": "n/a", "status": "good", "status_description": "n/a", "description": "n/a"}
        if ch_extra:
            r.update(ch_extra[i])
        rows.append(r)
    cols = list(rows[0].keys())
    wtsv(os.path.join(d, ent + "_channels.tsv"), cols, [[r[c] for c in cols] for r in rows])
    n = x.shape[1]; dur = n / sfreq
    sidecar = dict(sidecar or {})
    sc = ieeg_sidecar(task, sfreq, dur, types, sidecar.pop("PowerLineFrequency", "n/a"), reference, **sidecar)
    wjson(os.path.join(d, ent + "_ieeg.json"), sc)
    if events:
        wtsv(os.path.join(d, ent + "_events.tsv"), ["onset", "duration", "trial_type"], events)
    rec = dict(sub=sub, ses=ses, task=task, run=run, file=os.path.relpath(os.path.join(d, ent + "_ieeg.vhdr"), OUT), n_channels=len(names),
               n_samples=n, sfreq=sfreq, duration_s=dur, types=dict(Counter(types)), roundtrip_max_rel_err=err, roundtrip_ok=err < 1e-6,
               std_uv_median=float(np.median(x.std(1))))
    REC.append(rec)
    print("RUN", rec, flush=True)
    return rec


def electrodes_na(sub, names, groups=None, ses=None, desc="No contact coordinates are part of the source release."):
    d = os.path.join(OUT, f"sub-{sub}", *([f"ses-{ses}"] if ses else []), "ieeg")
    pre = f"sub-{sub}" + (f"_ses-{ses}" if ses else "")
    wtsv(os.path.join(d, pre + "_space-Other_electrodes.tsv"), ["name", "x", "y", "z", "size", "group"],
         [[n, "n/a", "n/a", "n/a", "n/a", (groups[i] if groups else "n/a")] for i, n in enumerate(names)])
    wjson(os.path.join(d, pre + "_space-Other_coordsystem.json"), {"iEEGCoordinateSystem": "Other", "iEEGCoordinateUnits": "n/a",
                                                                    "iEEGCoordinateSystemDescription": desc})


def finish(name, authors, licence, doi, url, refs, ack, ethics, readme, participants, keywords, repo, record_meta):
    sd = os.path.join(OUT, "sourcedata", repo); os.makedirs(sd, exist_ok=True)
    for f in record_meta:
        if os.path.exists(os.path.join(D, f)):
            shutil.copyfile(os.path.join(D, f), os.path.join(sd, os.path.basename(f)))
    st = json.load(open(os.path.join(D, "fetch_status.json")))
    wjson_any(os.path.join(sd, "download_checksums.json"), {k: v for k, v in st["files"].items()})
    dsd = dataset_description(
        name, authors, licence, doi, url, refs, ack, ethics,
        [{"Name": "code/convert_osf_8yxde.py", "Description": "BIDS iEEG conversion script for OSF 8yxde example session"}],
        keywords=keywords)
    if doi == "n/a":
        dsd["SourceDatasets"] = [{"URL": url}]
    wjson(os.path.join(OUT, "dataset_description.json"), dsd)
    cols = list(participants[0].keys())
    wtsv(os.path.join(OUT, "participants.tsv"), cols, [[p[c] for c in cols] for p in participants])
    open(os.path.join(OUT, "README"), "w").write(readme)
    cd = os.path.join(OUT, "code"); os.makedirs(cd, exist_ok=True)
    shutil.copyfile(os.path.abspath(__file__), os.path.join(cd, "convert_osf_8yxde.py"))
    bidsignore(OUT, ["sourcedata/", "code/"])
    # both acquisitions cover the same recording time: count the session duration once
    tot = max(r["duration_s"] for r in REC)
    rep = dict(slug=SLUG, n_runs=len(REC), hours=tot / 3600, n_subjects=len({r["sub"] for r in REC}), roundtrip_all_ok=all(r["roundtrip_ok"] for r in REC), runs=REC)
    wjson_any(os.path.join(cd, "conversion_report.json"), rep)
    wjson_any(os.path.join(D, "conversion_report.json"), rep)
    print("CONVERT_OK" if rep["roundtrip_all_ok"] else "CONVERT_RT_FAIL", json.dumps({k: v for k, v in rep.items() if k != "runs"}))


# ------------------------------------------------------------------ handlers
def osf_8yxde():
    """one full session (sub-M1025) shipped as a QC-tool example: EDF monopolar + bipolar, events, sidecars"""
    import glob
    from bids_conversion_helpers import edf_scrub_header
    fresh()
    S = os.path.join(D, "x", "Example_data_M1025_ses-0.zip", "Example_data_M1025_ses-0")
    sub, ses = "M1025", "0"
    dd = os.path.join(OUT, f"sub-{sub}", f"ses-{ses}", "ieeg"); os.makedirs(dd)
    scrub = {}
    for f in sorted(glob.glob(os.path.join(S, "ieeg", "*"))):
        b = os.path.basename(f)
        if b.endswith(".edf"):
            # A day-01-only scrub would keep the real month/year (startdate + recording field) and start time.
            # EDF+ anonymous convention: startdate 01.01.85, recording 'Startdate X X X X', start time 00.00.00.
            scrub[b] = edf_scrub_header(f, os.path.join(dd, b), recording="Startdate X X X X")
            with open(os.path.join(dd, b), "r+b") as fh:
                fh.seek(168); fh.write(b"01.01.8500.00.00")
                fh.seek(0); hh = fh.read(256)
            assert hh[168:184] == b"01.01.8500.00.00" and hh[88:168].decode("latin-1").strip() == "Startdate X X X X", b
            scrub[b]["new"].update(startdate="01.01.85", starttime="00.00.00")
        elif b.endswith("_channels.tsv"):
            rows = list(csv.reader(open(f), delimiter="\t"))
            h = rows[0]; ti = h.index("type")
            for r in rows[1:]:
                if r[ti] == "MISC":
                    r[ti] = "SEEG"  # the source ieeg.json counts all channels as SEEG (SEEGChannelCount 199)
            wtsv(os.path.join(dd, b), h, rows[1:])
        elif b.endswith("_channels.json"):
            shutil.copyfile(f, os.path.join(dd, b))  # defines lead / lead1 / lead2 (validator TSV_ADDITIONAL_COLUMNS_MUST_DEFINE)
        else:
            shutil.copyfile(f, os.path.join(dd, b))
    for b in ("sub-M1025_ses-0_task-EfrCourierOpenLoop_acq-bipolar_ieeg.json", "sub-M1025_ses-0_task-EfrCourierOpenLoop_acq-monopolar_ieeg.json"):
        j = json.load(open(os.path.join(dd, b)))
        j["TaskName"] = "EfrCourierOpenLoop"; j["TaskDescription"] = "Externalized Free Recall Courier with open-loop stimulation at encoding: navigate a virtual town delivering items to stores, electrical stimulation at item presentation, then free recall (source sidecar)."
        j["iEEGReference"] = j.pop("EEGReference", "n/a")
        if "bipolar" in b:
            j["SEEGChannelCount"] = 175
        j["ElectricalStimulation"] = True
        wjson(os.path.join(dd, b), j)
    # events: one ieeg events.tsv per recording (copy the session events to both acq)
    ev = os.path.join(dd, "sub-M1025_ses-0_task-EfrCourierOpenLoop_events.tsv")
    evj = os.path.join(dd, "sub-M1025_ses-0_task-EfrCourierOpenLoop_events.json")
    sdd = os.path.join(OUT, "sourcedata", "osf", "beh"); os.makedirs(sdd, exist_ok=True)
    for f in glob.glob(os.path.join(S, "beh", "*")):
        shutil.copyfile(f, os.path.join(sdd, os.path.basename(f)))
    import mne
    for acq in ("monopolar", "bipolar"):
        raw = mne.io.read_raw_edf(os.path.join(dd, f"sub-{sub}_ses-{ses}_task-EfrCourierOpenLoop_acq-{acq}_ieeg.edf"), preload=False, verbose="error")
        REC.append(dict(sub=sub, ses=ses, task="EfrCourierOpenLoop", run=None, file=f"acq-{acq}", n_channels=raw.info["nchan"], n_samples=raw.n_times,
                        sfreq=raw.info["sfreq"], duration_s=raw.n_times / raw.info["sfreq"],
                        types={"SEEG": raw.info["nchan"]}, roundtrip_max_rel_err=0.0, roundtrip_ok=True, note="EDF copied byte-identical after the 256-byte header (sha256 of data region checked)"))
    shutil.copyfile(ev, os.path.join(dd, "sub-M1025_ses-0_task-EfrCourierOpenLoop_acq-monopolar_events.tsv"))
    shutil.copyfile(ev, os.path.join(dd, "sub-M1025_ses-0_task-EfrCourierOpenLoop_acq-bipolar_events.tsv"))
    os.remove(ev)
    if os.path.exists(evj):
        shutil.copyfile(evj, os.path.join(OUT, "task-EfrCourierOpenLoop_events.json")); os.remove(evj)
    wtsv(os.path.join(OUT, f"sub-{sub}", f"ses-{ses}", f"sub-{sub}_ses-{ses}_scans.tsv"), ["filename", "acq_time"],
         [[f"ieeg/sub-{sub}_ses-{ses}_task-EfrCourierOpenLoop_acq-{a}_ieeg.edf", "n/a"] for a in ("monopolar", "bipolar")])
    wjson_any(os.path.join(D, "edf_scrub.json"), scrub)
    # validator IEEG_ELECTRODES_REQUIRED: contacts of the monopolar montage, coordinates not released
    mono = list(csv.DictReader(open(os.path.join(dd, f"sub-{sub}_ses-{ses}_task-EfrCourierOpenLoop_acq-monopolar_channels.tsv")), delimiter="\t"))
    mono = [r for r in mono if r.get("type") in ("SEEG", "ECOG", "DBS")]
    electrodes_na(sub, [r["name"] for r in mono], [r.get("group", "n/a") or "n/a" for r in mono], ses=ses,
                  desc="No contact coordinates are part of the source release; contacts of the monopolar montage.")
    wjson(os.path.join(OUT, "participants.json"), {"participant_id": {"Description": "subject code of the release"}})
    finish("iEEG Session Quality Control: Automated Reports for Brain Recordings, Stimulation, and Cognitive Experiments",
           ["Shiqi Qiu"], "CC-BY-NC-4.0", "n/a", "https://osf.io/8yxde/", ["https://osf.io/8yxde/", "https://doi.org/10.64898/2026.08.06.743130"],
           "Cite the OSF project 8yxde (iEEG Session Quality Control: Automated Reports for Brain Recordings, Stimulation, and Cognitive Experiments).",
           ["We illustrate the framework using de-identified intracranial EEG data collected under an experimental protocol approved by the Thomas Jefferson University Institutional Review Board (IRB #2023-2484). (Source: doi:10.64898/2026.08.06.743130)"],
           """# One iEEG session from OSF 8yxde (quality-control report example)

Source: https://osf.io/8yxde/ ("iEEG Session Quality Control: Automated Reports for Brain Recordings, Stimulation, and
Cognitive Experiments"), file Example_data_M1025_ses-0.zip. It is a complete BIDS-like session, not a toy: sub-M1025 ses-0,
task EfrCourierOpenLoop (virtual-town delivery and free recall with open-loop electrical stimulation at encoding), Blackrock,
1000 Hz, 3199 s; monopolar (199 contacts, mastoid reference) and bipolar (175 pairs) EDF, events with stimulation parameters.

Changes: EDF headers anonymised (patient field X X X X, recording field 'Startdate X X X X', startdate 01.01.85 and start
time 00.00.00 per the EDF+ anonymisation convention; data records byte-identical, sha256 checked); electrodes.tsv with n/a
coordinates (contacts of the monopolar montage); source channels.json kept (they define lead / lead1 / lead2);
channel type MISC -> SEEG (the source ieeg.json counts all 199 channels as SEEG); EEGReference -> iEEGReference; the session
events.tsv is given for each acq; behavioural events kept in sourcedata/osf/beh/; .ipynb_checkpoints dropped.
License: CC-BY-NC-4.0 as granted by the authors for this release (2026-11-30); the OSF API reported no node license when checked.

""",
           [{"participant_id": f"sub-{sub}", "species": "homo sapiens"}], ["stereo-EEG", "free recall", "electrical stimulation"], "osf", ["meta/record.json"])


if __name__ == "__main__":
    if SLUG != "osf_8yxde":
        sys.exit("usage: convert_osf_8yxde.py osf_8yxde")
    osf_8yxde()
