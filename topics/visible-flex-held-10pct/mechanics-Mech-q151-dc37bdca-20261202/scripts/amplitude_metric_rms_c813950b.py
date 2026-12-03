"""Bound the material-area RMS metric strain on paired, saved H150 fixed-C states."""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results/amplitude_c813950b"
PAIR_TABLE = RESULTS / "official_h010_h060_alpha30_L24x32_normalized.csv"
E_MPA, NU = 1300., 0.38


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rms_interval_pct(energy_J, thickness_mm, area_mm2):
    """Bounds follow from the minimum and maximum eigenvalues of plane-stress Q."""
    if (not all(map(math.isfinite, (energy_J, thickness_mm, area_mm2))) or
            energy_J < 0 or thickness_mm <= 0 or area_mm2 <= 0):
        raise ValueError("Invalid native energy, thickness, or material area")
    base = 2 * 1000 * energy_J / (E_MPA * thickness_mm * area_mm2)
    return 100 * math.sqrt((1 - NU) * base), 100 * math.sqrt((1 + NU) * base)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    with PAIR_TABLE.open() as stream:
        pairs = list(csv.DictReader(stream))
    sources = {}
    rows = []
    for pair in pairs:
        row = {k:pair[k] for k in ("model", "level", "alpha_deg", "direction", "fraction",
                                   "run_id", "source_commit", "g4_sha256", "spatial_status")}
        for label, case in (("thin", "H150-h010"), ("thick", "H150-h060")):
            key = case, pair["direction"]
            if key not in sources:
                path = (RESULTS / "runs" / pair["run_id"] / f"{case}-P-F24-L24x32-a30" /
                        f"{case}_P-F24-L24x32_a30_from_{pair['direction']}.json")
                doc = json.loads(path.read_bytes())
                sources[key] = (digest(path), float(doc["h_mm"]),
                                {r["state"]["sha256"]:r for r in doc["records"]})
            receipt_hash, h, states = sources[key]
            state_hash = pair[label+"_state_sha256"]
            raw = states[state_hash]
            rb = raw["native_readback"]
            if (receipt_hash != pair[label+"_receipt_sha256"] or state_hash != rb["state_sha256"] or
                    state_hash != raw["native_polish"]["state_sha256"] or
                    rb["native_quadrature_identity"] != pair["g4_sha256"] or
                    not math.isclose(raw["fraction"], float(pair["fraction"]), abs_tol=1e-12) or
                    rb["Um_J"] != float(pair[label+"_Um_J"]) or h != float(pair["h_"+label+"_mm"])):
                raise ValueError("Mismatch between paired inputs and the native state")
            area = rb["B_registration_area_A_mm2"]
            low, high = rms_interval_pct(rb["Um_J"], h, area)
            fields = dict(h_mm=h, A0_mm2=area, Um_J=rb["Um_J"], rms_lower_pct=low,
                          rms_upper_pct=high, receipt_sha256=receipt_hash, state_sha256=state_hash)
            row.update({label+"_"+k:v for k,v in fields.items()})
        if not math.isclose(row["thin_A0_mm2"], row["thick_A0_mm2"], rel_tol=1e-13):
            raise ValueError("Inconsistent positive-weight material areas")
        row["thin_over_thick_rms_lower"] = row["thin_rms_lower_pct"]/row["thick_rms_upper_pct"]
        row["thin_over_thick_rms_upper"] = row["thin_rms_upper_pct"]/row["thick_rms_lower_pct"]
        rows.append(row)
    if len(rows) != 26 or len({(r["direction"], r["fraction"]) for r in rows}) != 26:
        raise ValueError("Expected both complete 13-point fixed-amplitude continuations")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="") as f:
        writer = csv.DictWriter(f, rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
