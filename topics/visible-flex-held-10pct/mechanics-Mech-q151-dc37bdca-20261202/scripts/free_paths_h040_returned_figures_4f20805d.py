"""Recover the h040 audit tables and render the four returned H150 thicknesses."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

BASE = Path(__file__).resolve().parents[1]
STEM = "free_shell_H150_h040_K17_archive_audit_4f20805d"
AUDIT_HASHES = {
    STEM + ".csv": "e75ab2c8d71dc414fd98a40e278c83da5d2a3c56bb6d0b5d76a3f359380aa237",
    STEM + ".json": "ec8fd721c7293a2900c9cf55a56a4585761857baaf1874ae8775cb380c176f02",
}
TAGS = ["010", "020", "040", "060"]


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def checked(path, expected):
    if digest(path) != expected:
        raise ValueError("SHA-256 mismatch: " + str(path))


def publish(source, dest):
    tmp = dest.with_name(dest.name + ".partial")
    shutil.copyfile(source, tmp)
    tmp.replace(dest)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--archive", type=Path, help="Previously downloaded original h040 Actions ZIP")
    args = p.parse_args()
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    params = BASE / "parameters/free_shell_H150_h040_K17_summary_4f20805d.json"
    checked(params, "6d0ef8dc56685c328b2e9a6a3c2667806b28251b198246948c6a172ef53f7cb0")
    cfg = json.loads(params.read_bytes())
    audit = BASE / cfg["audit_script"]
    checked(audit, cfg["audit_script_sha256"])
    plot = BASE / "scripts/amplitude_returned_plots_4f20805d.py"
    checked(plot, "1f656f18ee9a5fc6255281eff09077d88841608388dff5fd9fb0e6d2e6d4807c")
    previous = BASE / "results/amplitude_returned_plots_4f20805d.json"
    checked(previous, "e83215078512fe7e8872c270743d1de3c7e8b72cb415693204d77a3c15603841")
    old = json.loads(previous.read_bytes())
    with TemporaryDirectory(prefix="q151-h040-postprocess-") as work:
        tmp = Path(work)
        archive = args.archive
        if archive is None:
            downloader = BASE.parent / "scripts/resume_a1252693/recover_artifacts.py"
            subprocess.run([sys.executable, downloader, "--out", tmp, str(cfg["artifact_id"])],
                           check=True, stdout=subprocess.DEVNULL)
            archive = tmp / (str(cfg["artifact_id"]) + ".zip")
        generated = tmp / "audit"
        subprocess.run([sys.executable, audit, "--archive", archive, "--receipt", BASE / cfg["argv"][0],
                        "--parameters", params, "--out", generated], check=True)
        for name, expected in AUDIT_HASHES.items():
            checked(generated / name, expected)
            publish(generated / name, out / name)

        rendered = tmp / "plots"
        subprocess.run([sys.executable, plot, "--tags", ",".join(TAGS), "--out", rendered], check=True)
        result = json.loads((rendered / "amplitude_returned_plots_4f20805d.json").read_bytes())
        if result["tags"] != TAGS or result["plotted_records"] != 4 * (250 + 74) or result["new_equilibrium_solves"] != 0:
            raise ValueError("Incomplete returned plot data")
        old_figures = {}
        for tag in old["tags"]:
            if old["inputs_sha256"][tag] != result["inputs_sha256"][tag]:
                raise ValueError("Previously returned source changed at h" + tag)
            name = "q151_amplitude_H150_h" + tag + "_K17_4f20805d.png"
            checked(BASE / "figures" / name, old["files"][name]["sha256"])
            checked(rendered / name, result["files"][name]["sha256"])
            old_figures[name] = dict(published=old["files"][name]["sha256"],
                                     current_render=result["files"][name]["sha256"])
        generated_names = {
            "q151_amplitude_H150_h040_K17_4f20805d.png": "q151_amplitude_H150_h040_K17_4f20805d.png",
            "q151_phase_only_returned_K17_4f20805d.png": "q151_phase_only_H150_h010_h020_h040_h060_K17_4f20805d.png",
        }
        for source_name, new_name in generated_names.items():
            checked(rendered / source_name, result["files"][source_name]["sha256"])
            publish(rendered / source_name, out / new_name)
        products = [*AUDIT_HASHES, *generated_names.values()]
        receipt = dict(schema="q151-returned-h040-audit-four-thickness-figures-v1",
                       source_run=result["source_run"], source_revision=result["source_revision"],
                       archive_id=cfg["artifact_id"], archive_sha256=cfg["artifact_sha256"],
                       run_receipt_sha256=cfg["receipt_sha256"], parameters_sha256=digest(params),
                       audit_script_sha256=digest(audit), plot_script_sha256=digest(plot),
                       adapter_sha256=digest(Path(__file__)), tags=TAGS, plotted_records=result["plotted_records"],
                       inputs_sha256=result["inputs_sha256"], previous_plot_receipt_sha256=digest(previous),
                       retained_previous_amplitude_figures=old_figures,
                       plot_data_sha256=result["files"]["amplitude_returned_plot_data_4f20805d.csv"]["sha256"],
                       h020_summary_replay=result["h020_summary_actual_node_replay"], python=result["python"],
                       matplotlib=result["matplotlib"], new_equilibrium_solves=0,
                       accepted_complete_physical_case=False,
                       files={name: dict(bytes=(out/name).stat().st_size, sha256=digest(out/name)) for name in products})
        name = "free_paths_h040_returned_figures_4f20805d.json"
        (tmp / name).write_text(json.dumps(receipt, indent=2, allow_nan=False) + "\n")
        publish(tmp / name, out / name)
        print(json.dumps({"plotted_records": receipt["plotted_records"], "outputs": list(receipt["files"])}))


if __name__ == "__main__":
    main()
