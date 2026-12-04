"""Compare the two native held cycles for the registered 0.2 mm fixtures."""
import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path
import zipfile

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

RMS = "full_native_material_position_RMS_mm"


def signed_bytes(path, expected):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError(f"Different source bytes in {path}")
    return data


def original_readings(archives, fixture, source):
    archive = source["source"]
    data = signed_bytes(archives / f"{archive['artifact_id']}.zip", archive["zip_sha256"])
    if len(data) != archive["zip_bytes"]:
        raise ValueError("Different first-cycle archive size")
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        curve = json.loads(z.read("cycle.json"))
        fields = list(csv.DictReader(io.StringIO(z.read("readback.csv").decode())))
    params = curve["parameters"]
    if [params["h"], params["step"], params["K"], params["M"]] != [.2, 5, 12, 8]:
        raise ValueError("Different original thickness, angular step or displacement space")
    if f"h020-{params['gap']}-{params['end']}" != fixture:
        raise ValueError("Wrong fixture")
    rows = curve["states"]
    fields = [r for r in fields if r["group"] == "loaded"]
    if [s["index"] for s in rows] != list(range(145)) or [int(r["index"]) for r in fields] != list(range(145)):
        raise ValueError("First cycle has incomplete or repeated controls")
    for i in (0, 72, 144):
        if fields[i]["coefficient_raw_sha256"] != source["states"][str(i)]["x_sha256"]:
            raise ValueError("First-cycle endpoint field differs")
    return np.array([[s["theta_deg"], sum(f["outward_center_force_N"] for f in s["fingers"])/2,
                      s["drive_torque_Nm"], s["projected_amplitude_ratio"]] for s in rows])


def measured_fixture(base, archives, plan, closure, fixture):
    p = plan["fixtures"][fixture]
    accepted = json.loads(signed_bytes(base / p["receipt"], p["receipt_sha256"]))[p["key"]]
    first_source = closure[fixture]
    first = original_readings(archives, fixture, first_source)
    if accepted["first_terminal_x"] != first_source["states"]["144"]["x_sha256"] or accepted["physical_steps"] != 144:
        raise ValueError("The measured second cycle has a different first endpoint")
    actual = accepted["run"]
    data = signed_bytes(archives / f"{actual['artifact_id']}.zip", actual["zip_sha256"])
    if len(data) != actual["zip_bytes"]:
        raise ValueError("Different second-cycle archive size")
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        csvdata = z.read(f"{fixture}_second_cycle.csv")
    rows = list(csv.DictReader(io.StringIO(csvdata.decode())))
    if [int(row["index"]) for row in rows] != list(range(1, 145)) or not all(r["stationary"] == "True" for r in rows):
        raise ValueError("The second cycle contains an unmeasured control or unresolved state")
    current = [[float(r["theta_deg"]), (float(r["plus_force_N"])+float(r["minus_force_N"]))/2,
                float(r["torque_Nm"]), float(r["amplitude_ratio"])] for r in rows]
    second = np.vstack((first[-1], current))
    controls = 5*np.minimum(np.arange(145), np.arange(144, -1, -1))
    if not np.allclose(first[:,0], controls, atol=1e-12, rtol=0) or not np.allclose(second[:,0], controls, atol=1e-12, rtol=0):
        raise ValueError("Different control history")
    for curve, label in ((first,"first"),(second,"second")):
        work = float(np.sum(np.diff(np.deg2rad(curve[:,0]))*(curve[1:,2]+curve[:-1,2])/2))
        if not np.isfinite(curve).all() or not math.isclose(work, accepted[label+"_turn_trapezoidal_common_moment_work_J"],
                                                               rel_tol=1e-12,abs_tol=1e-14):
            raise ValueError("Signed drive work differs")
    rms = np.array([first_source["raw_RMS_mm"]]+[float(row[RMS]) for row in rows])
    if not np.isfinite(rms).all() or np.any(rms < 0) or rms[-1] != accepted["terminal"][RMS]:
        raise ValueError("Different same-control material position error")
    return first, second, rms


def draw(panels, output):
    n = len(panels)
    fig, axes = plt.subplots(4,n,figsize=(3.1*n+1.1,8.7),sharex=True,sharey="row",squeeze=False)
    fig.subplots_adjust(left=.083,right=.985,top=.851,bottom=.103,hspace=.26,wspace=.11)
    fig.text(.083,.96,"How the 0.2 mm shell repeats a turn",fontsize=20,weight="bold",color="#173549")
    fig.text(.083,.917,"F15 displacement space  ·  5° controls  ·  First and second turns at the same imposed angle",fontsize=11)
    ticks=[0,36,72,108,144];labels=["0°","180°","360°","180°","0°"]
    for col,(fixture,(first,second,rms)) in enumerate(panels.items()):
        _,gap,end=fixture.split("-")
        axes[0,col].set_title(("Fixed finger gap" if gap=="fixed" else "Elastic fingers")+"\n"
                              +("Free lower end" if end=="free" else "Synchronous lower end"),fontsize=10,loc="left")
        for k in range(3):
            ax=axes[k,col]
            ax.plot(first[:,k+1],color="#245779",lw=1.8,label="First turn")
            ax.plot(second[:,k+1],color="#b74331",lw=1.35,ls="--",label="Second turn")
        ax=axes[3,col]
        ax.set_yscale("symlog",linthresh=1e-7)
        ax.plot(rms,color="#157069",lw=1.25)
        for ax in axes[:,col]:
            ax.axvspan(72,144,color="#f0f3f5",zorder=-2)
            ax.axvline(72,color="#95a5ac",lw=.65)
            ax.grid(axis="y",color="#ced8dd",lw=.55)
            ax.spines[["top","right"]].set_visible(False)
            ax.set_xlim(0,144);ax.set_xticks(ticks,labels);ax.tick_params(labelsize=8)
    for axis,lab in zip(axes[:,0],("Mean force\nper finger (N)","Total drive\ntorque (N·m)","Lobe amplitude\nratio","Shape RMS\n(mm)")):
        axis.set_ylabel(lab,fontsize=9)
    axes[3,0].set_yticks([0,1e-6,1e-4,1e-2,1.],["0","10⁻⁶","10⁻⁴","10⁻²","1"])
    fig.legend(*axes[0,0].get_legend_handles_labels(),loc="center right",bbox_to_anchor=(.982,.96),frameon=False,ncols=2,fontsize=9)
    fig.text(.083,.054,"Controls follow the loading order. Shading marks the return. Shape RMS compares material positions in the fixed hand frame.",fontsize=9)
    fig.text(.083,.026,"Displacement-space and angular-step convergence of the full histories remain unverified.",fontsize=9)
    output.parent.mkdir(parents=True,exist_ok=True)
    with io.BytesIO() as buf:
        fig.savefig(buf,format="png",dpi=140,facecolor="white");plt.close(fig);buf.seek(0)
        with Image.open(buf) as im: im.convert("RGB").quantize(colors=128).save(output,optimize=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base",type=Path,required=True)
    parser.add_argument("--plan",type=Path,required=True)
    parser.add_argument("--archives",type=Path,required=True)
    parser.add_argument("--output",type=Path,required=True)
    a=parser.parse_args();plan=json.loads(a.plan.read_bytes())
    closure=json.loads(signed_bytes(a.base/plan["first_cycle_comparisons"],plan["first_cycle_comparisons_sha256"]))["cases"]
    panels={fixture:measured_fixture(a.base,a.archives,plan,closure,fixture) for fixture in plan["fixtures"]}
    draw(panels,a.output)


if __name__=="__main__":
    main()
