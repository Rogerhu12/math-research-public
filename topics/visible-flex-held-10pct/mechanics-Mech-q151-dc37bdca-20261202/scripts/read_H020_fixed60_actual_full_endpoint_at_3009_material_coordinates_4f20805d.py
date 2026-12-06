"""Read the original H020/60 intermediate full-amplitude field without new integration."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np
import read_H010_45_selected_fixed_amplitude_material_sources_and_responses_4f20805d as archive

check = archive.require
digest = archive.digest
TAGS = ("G3", "G5")


def document(z, name):
    body, ref = archive.raw(z, name)
    return json.loads(body), ref


def main(a):
    a.base = archive.original.BASE
    p = archive.original.registered([str(a.request), a.request_sha])
    physical = archive.original.registered(p["physical_plan"])
    fine = archive.curve.inputs.document(a, p["accepted_fine"])
    evidence = archive.curve.inputs.document(a, physical["original_source_index"])
    check(archive.curve.radial.sha(a.base / p["worker"][0]) == p["worker"][1]
          and physical["controls"] == [0] and evidence["selected_controls"] == [0, 24]
          and (fine["h_mm"], fine["degree"], fine["index"]) == (.2, 60, 0)
          and fine["physical_coefficients"] == 3045 and fine["fixed_directions"] == 3037
          and fine["actual_field"]["iteration"] == 81
          and fine["actual_field"]["x_sha256"] == physical["fine_x"]
          and fine["actual_field"]["g_sha256"] == physical["fine_gradient"],
          "Different original intermediate solver or accepted higher field")
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        path = Path(tmp) / "original_H020_a60_middle.zip"
        archive.original.archived.archive_download(p["archive"], path)
        with ZipFile(path) as z:
            check(len(z.namelist()) == len(set(z.namelist())), "Duplicate archive member")
            ident, iref = document(z, "intermediate_identity.json")
            summary, sref = document(z, "H020_fixed60_full_intermediate_material_response.json")
            prefix = "fields/i00/"
            embedded, eref = document(z, prefix + "original_embedded_state.json")
            ptr, pref = document(z, prefix + "correction/progress.json")
            check(set(summary) == {"0"} and set(ident["controls"]) == {"0"},
                  "Different selected fixed-amplitude control")
            original_x = evidence["controls"]["0"]["original_x"]
            gradients = {}
            for tag, count in (("G3", 328), ("G5", 556)):
                v = embedded["source"][tag]
                old = v["measured_original_source"]
                src = evidence["sources"][tag]
                check(v["original_published_field"] == old["original_field"] == original_x
                      and old["shared_source_member"] == src["member"]
                      and old["shared_source_sha256"] == src["sha256"]
                      and old["gradient_3045_sha256"] == src["fields"]["0"]["full_g"]
                      and old["completed_blocks"] == src["completed"] == src["total"] == count
                      and v["embedded_3009_x"] == embedded["source"]["G3"]["embedded_3009_x"],
                      "Different original complete material source or zero-extended field")
                gradients[tag] = v["retained_3009_gradient_sha256"]
            expected = dict(request=p["physical_plan"][1], natural_H0=evidence["natural_reference"],
                            degree=60, h_mm=.2, dimensions=[2985, 3009, 3045], fixed_C_S=3001,
                            controls={"0": dict(target=dict(degree=60, target_mm=fine["target_C_mm"]),
                                                legacy_x=original_x,
                                                embedded_x=embedded["source"]["G3"]["embedded_3009_x"],
                                                gradient=gradients, fine_x=fine["actual_field"]["x_sha256"])})
            check(ident == expected, "Different material model, full endpoint or intermediate identity")
            contract = archive.signature([ident, 0])
            record = summary["0"]
            f = ptr["field"]
            check(contract == embedded["contract"] == record["contract"] == ptr["contract"]
                  and record["control"] == 0 and record["target_C_mm"] == fine["target_C_mm"]
                  and record["current"] == f and record["current_source"] == ptr["source"],
                  "Different actual current field and source pointer")
            bank, fref = archive.arrays(z, prefix + f["member"], f["sha256"])
            with bank:
                x, g = bank["x"], bank["g"]
                check(x.shape == g.shape == (3009,) and np.isfinite(x).all() and np.isfinite(g).all()
                      and digest(x) == f["x_sha256"] and digest(g) == f["g_sha256"]
                      and str(bank["contract"]) == contract and int(bank["iteration"]) == f["iteration"],
                      "Different actual 3009-coordinate field")
            result = dict(archive=p["archive"], physical_plan=p["physical_plan"],
                          worker=p["worker"], accepted_higher_source=p["accepted_fine"],
                          identity=ident, identity_member=iref, summary_member=sref,
                          original_embedded_member=eref, progress_member=pref,
                          original_sources=embedded["source"], original_observed=embedded["observed"],
                          current=f, current_member=fref, current_source=ptr["source"],
                          stop=record["stop"], stationary=record["stationary"],
                          previously_accepted_3045_field=fine["actual_field"],
                          actual_summary=record, new_equilibria=0, new_source_integrations=0)
            name = prefix + "material_midpoint_responses.json"
            if name in z.namelist():
                response, rref = document(z, name)
                check(response["contract"] == contract and response["physical_coefficients"] == 3009
                      and response["measured_fixed_directions"] == 3001
                      and response["source_stationarity"] == record["stationary"],
                      "Different actual intermediate material response")
                result["response_member"] = rref
                result["measured_sources"] = response["measured_sources"]
                result["response_field"] = response["actual_field"]
                if record["stationary"]:
                    check(response["actual_field"] == record["actual_field"] == f
                          and record["G3_to_G5"] == response["between_two_integrations"],
                          "Different stationary observation and actual field")
                    for tag, count in (("G3", 328), ("G5", 556)):
                        ob = response["measured_sources"][tag]
                        check(ob["qualified"], "Unqualified final material source")
                        own = ob["current_force_provenance"]
                        if "member" in own:
                            source, ref = archive.arrays(z, prefix + own["member"], own["sha256"])
                            with source:
                                check(source["gradient"].shape == (3009,)
                                      and digest(source["gradient"]) == own["gradient_sha256"]
                                      and str(source["contract"]) == own["coverage"]["contract"]
                                      and int(source["done"]) == own["coverage"]["blocks"] == count
                                      and Path(own["member"]).name.endswith("-" + f["x_sha256"] + ".npz"),
                                      "Different complete source at the actual current field")
                            result.setdefault("signed_current_source_members", {})[tag] = ref
                        else:
                            check(f["x_sha256"] == embedded["source"][tag]["embedded_3009_x"],
                                  "Reused gradient belongs to another field")
                        comparisons = record["actual_3009_to_actual_3045"][tag]
                        for key in fine["main_quantities"]:
                            expected_fine = fine["spatial"][tag][key]["second"]
                            check(comparisons[key]["second"] == expected_fine,
                                  "Different accepted fine comparison quantity: " + tag + "/" + key)
                    for key in ("G3_to_G5", "original_2985_to_3009", "actual_3009_to_actual_3045"):
                        result[key] = record[key]
            else:
                check(not record["stationary"], "Missing stationary response")
            archive.curve.save_summary(a.out / "H020_fixed60_actual_3009_field_and_comparisons.json", result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for flag in ("out", "grid-dir", "request"):
        parser.add_argument("--" + flag, type=Path, required=True)
    parser.add_argument("--request-sha", required=True)
    main(parser.parse_args())
