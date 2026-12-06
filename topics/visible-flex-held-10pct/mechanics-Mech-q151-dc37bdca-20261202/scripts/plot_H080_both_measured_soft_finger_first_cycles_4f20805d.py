"""Compare the two measured H080 compliant-finger histories with synchronous and free lower-pole rotation."""
import argparse
import csv
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from zipfile import ZipFile

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D
from matplotlib.ticker import MaxNLocator

import read_H080_soft_free_measured_244_full_chronological_grip_path_4f20805d as original


columns = ["index", "theta_deg", "endpoint_sha256", "opening_0_N", "opening_1_N", "upper_Nm", "lower_Nm",
           "total_Nm", "amplitude_ratio", "membrane_J", "bending_J", "total_potential_J",
           "middle_abs", "exterior_abs", "interior_abs"]
require = original.require


def checked_bytes(spec):
    name, digest = spec
    raw = (original.previous.BASE / name).read_bytes()
    require(original.source.checksum(raw) == digest, "Changed published cycle input: " + name)
    return raw


def read_synchronous(spec):
    table = csv.reader(StringIO(checked_bytes(spec).decode("utf-8")))
    require(next(table) == columns, "The synchronous source CSV has different units or column order")
    return [[int(r[0]), float(r[1]), r[2], *(float(s) for s in r[3:])] for r in table]


def read_free(plan, folder):
    checked_bytes(plan["free_reader"])
    require(original.source.checksum(Path(original.__file__).read_bytes()) == plan["free_reader"][1],
            "Unexpected imported archive receiver")
    record = json.loads(checked_bytes(plan["free_measurements"]))
    require(record["first_return_reached"] and record["accepted_count"] == 145
            and record["added_columns"] == columns, "The free-pole source does not end at first return")
    options = SimpleNamespace(plan=Path(plan["free_plan"][0]), plan_sha256=plan["free_plan"][1],
                              out=folder/"read", grid_dir=folder/"temporary")
    # The signed original physical ZIP contains all 145 nodes. The receiver checks their parameters,
    # predecessors, saved state and G5 arrays, then writes the parts in this temporary directory.
    original.main(options)
    observed = json.loads((options.out/"H080_soft_free_signed_path.json").read_bytes())
    for key in ("physical_archive", "checked_original_parts", "added_columns", "added_controls",
                "last_accepted", "interval_extrema"):
        require(observed[key] == record[key], "Different free-pole source: " + key)
    all_nodes = []
    with ZipFile(options.out/"verified_held_sources.zip") as archive:
        for part in record["checked_original_parts"]:
            nodes = original.checked.checked(archive, part)
            require(part["first"] == len(all_nodes) and part["stop"] == len(all_nodes) + len(nodes),
                    "Discontinuous original free-pole source")
            all_nodes.extend(nodes)
    require(len(all_nodes) == 145 and all_nodes[-1] == record["last_accepted"]
            and all_nodes[0]["x"] == all_nodes[-1]["x"] and all_nodes[0]["d"] == all_nodes[-1]["d"],
            "Unexpected free-pole terminal state")
    rows = [[x["index"], x["theta_deg"], Path(x["endpoint"]).stem, *original.compact.response(x)] for x in all_nodes]
    require(rows[record["previously_published_controls"]:] == record["added_controls"],
            "Different original engineering values")
    return rows, record["physical_archive"]


def draw(histories, destination):
    fig, axes = plt.subplots(3, 2, figsize=(12.4, 9.5), sharex=True)
    fig.subplots_adjust(left=.09, right=.98, bottom=.10, top=.825, hspace=.52, wspace=.24)
    fig.suptitle("Two grip cycles on the 0.8 mm shell", x=.09, y=.981,
                 ha="left", fontsize=19, fontweight="bold", color="#203944")
    fig.text(.09, .931, "Compliant waist fingers, 1 N/mm each   •   145 measured controls per fixture   •   5° steps",
             color="#40535b", fontsize=11)
    styles = [("-", 1.7), ("--", 1.45)]
    fixtures = ["Synchronous poles", "Lower pole free"]
    fig.text(.09, .852, "Measured path space. The report gives separate convergence checks for the extrema.",
             ha="left", va="center", fontsize=8, color="#455762")
    fig.legend([Line2D([0],[0], color="#283943", linestyle=ls, lw=lw) for ls,lw in styles], fixtures,
               loc="upper left", bbox_to_anchor=(.082,.913), ncol=2, frameon=False, fontsize=10)
    panels = [
        ("Opening force at each finger", "N", [(3, "Finger 1", 1), (4, "Finger 2", 1)]),
        ("Drive torque", "N m", [(5, "Upper", 1), (6, "Lower", 1), (7, "Total", 1)]),
        ("Second-harmonic amplitude", "Ratio to natural amplitude", [(8, "Magnitude", 1)]),
        ("Total potential and shell energies", "J", [(11, "Total potential", 1), ("elastic", "Shell elastic", 1), (10, "Bending", 1)]),
        ("Shell membrane energy", "mJ", [(9, "Membrane", 1000)]),
        ("Peak absolute strain at source points", "% strain", [(12, "Middle", 100), (13, "Outer", 100), (14, "Inner", 100)]),
    ]
    colors = ["#176382","#a14e1a","#44784a"]
    for ax,(title,unit,series) in zip(axes.flat,panels,strict=True):
        ax.axvspan(360,720,color="#edf2f3",zorder=0)
        ax.axvline(360,color="#a5b4ba",lw=.7)
        labels = []
        for j,(column,label,factor) in enumerate(series):
            labels.append(Line2D([0],[0],color=colors[j],lw=1.7,label=label))
            for mode,states in enumerate(histories):
                ls,lw=styles[mode]
                values=[(s[9]+s[10] if column=="elastic" else s[column])*factor for s in states]
                ax.plot([s[0]*5 for s in states], values, color=colors[j], ls=ls, lw=lw,
                        marker=["o","^"][mode], markersize=2.4, markerfacecolor="white",
                        markeredgewidth=.55, markevery=(1+3*j+6*mode,18), zorder=2+j+.1*mode)
        ax.set_title(title,loc="left",fontsize=11,fontweight="bold")
        ax.set_ylabel(unit,fontsize=9)
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
        ax.grid(axis="y",color="#d6e0e3",lw=.6)
        ax.yaxis.set_major_locator(MaxNLocator(nbins=5))
        ax.margins(x=0,y=.14)
        ax.set_xlim(0,720)
        if len(series)>1:
            ax.legend(handles=labels,loc="upper right",frameon=False,ncol=len(labels),fontsize=7.5,
                      handlelength=1.5,columnspacing=.8)
    ticks=list(range(0,721,90))
    for ax in axes[-1]:
        ax.set_xticks(ticks)
        ax.set_xticklabels([f"{min(v,720-v)}°" for v in ticks])
    fig.text(.53,.04,"Controlled angle in acquisition order     •     Outgoing 0°–360°   |   Return 360°–0° (shaded)",
             fontsize=10, ha="center",color="#40535b")
    for dpi in (110,100,90,80):
        fig.savefig(destination,dpi=dpi,facecolor="white")
        if destination.stat().st_size<=295000:
            break
    plt.close(fig)
    require(destination.stat().st_size<=295000,"PNG exceeds the publication allowance")
    return dpi


def main(a):
    plan=original.previous.signed([str(a.plan),a.plan_sha256])
    sync=read_synchronous(plan["synchronous_csv"])
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as work:
        free,archive=read_free(plan,Path(work))
    for states in (sync,free):
        require(len(states)==145 and all(len(row)==len(columns) and row[0]==i and
                abs(row[1] - 5*min(i,144-i))<1e-8 and np.isfinite(row[3:]).all()
                for i,row in enumerate(states)), "Different observed schedule or incomplete engineering values")
    table=a.out/"H080_soft_free_145_actual_held_controls.csv"
    with table.open("w",encoding="utf8",newline="") as opened:
        writer=csv.writer(opened,lineterminator="\n")
        writer.writerow(columns)
        writer.writerows(free)
    figure=a.out/"H080_two_soft_finger_cycles.png"
    dpi=draw([sync,free],figure)
    meta=dict(source_records=plan,free_pole_physical_archive=archive,control_count_per_fixture=145,
              case_order=["synchronous","free lower pole"],free_pole_terminal_endpoint=free[-1][2],
              angle_step_deg=5,turn_index=72,terminal_index=144,png_dpi=dpi,new_equilibria=0,
              new_source_integrations=0,energy_units="J, except the membrane panel in mJ",
              peak_readout="actual absolute source quadrature extrema, by layer",
              outputs={p.name:dict(bytes=p.stat().st_size,sha256=original.source.checksum(p.read_bytes())) for p in (table,figure)})
    (a.out/"actual_two_held_cycles_figure.json").write_text(json.dumps(meta,indent=2)+"\n",encoding="utf8")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ("plan","out","grid-dir"):
        parser.add_argument("--"+name,type=Path,required=True)
    parser.add_argument("--plan-sha256",required=True)
    main(parser.parse_args())
