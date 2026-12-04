"""Replot the original 125 amplitude controls with the measured midpoint and zero-end connections."""
import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image


def require(condition, message):
    if not condition:
        raise ValueError(message)


def signed_source(base, spec):
    data = (base / spec["path"]).read_bytes()
    require(len(data) == spec["bytes"] and hashlib.sha256(data).hexdigest() == spec["sha256"],
            "Different evidence at " + spec["path"])
    return data


def curves(base, plan):
    data = {key: signed_source(base, spec) for key, spec in plan["provenance"].items()}
    summary = json.loads(data["table_summary"])
    interior = json.loads(data["interior"])
    terminal = json.loads(data["terminal"])
    require(summary["csv_sha256"] == hashlib.sha256(data["controls"]).hexdigest()
            and summary["native"] == [48,128,57,5], "Unexpected table")
    require(interior["five_sampled_interior_meetings_pass"] and terminal["all_five_sampled_terminal_meetings"],
            "Missing measured connections")
    rows = list(csv.DictReader(io.StringIO(data["controls"].decode())))
    ends = {entry["degree"]:entry for entry in terminal["terminal_connections"]}
    expected = plan["angles"]
    require(len(rows) == 125 and set(ends) == set(expected), "Wrong branch count")
    series = {}
    for degree in expected:
        section = [item for item in rows if int(item["angle_deg"]) == degree]
        require([int(r["i_from_full"]) for r in section] == list(range(25)), "Missing amplitude control")
        midpoint = interior["cases"]["a"+str(degree)]
        m, n = midpoint["indices"]
        end = ends[degree]
        require(midpoint["degree"] == degree and n == m+1 and midpoint["history_meeting_at_engineering_resolution"]
                and end["sampled_meeting"], "Different branch")
        require([r["x_sha256"] for r in section[m:n+1]] == [f["x_sha256"] for f in midpoint["i_parent_fields"]]
                and end["i23"]["x_sha256"] == section[23]["x_sha256"]
                and end["accepted_common"]["x_sha256"] == section[24]["x_sha256"], "Connection belongs to different endpoint fields")
        require([i for i,r in enumerate(section) if i and r["parent_is_previous_i"] != "1"] == [n,24],
                "Additional interval without predecessor")
        for i, r in enumerate(section):
            require(r["dual_rule_stationary"] == "1" and math.isclose(float(r["C_over_C0"]),1-i/24,abs_tol=1e-12)
                    and math.isclose(float(r["total_J"]),float(r["membrane_J"])+float(r["bending_J"]),
                                     rel_tol=1e-12,abs_tol=1e-14), "Failed table control or energy identity")
        series[degree] = section
    return series


def draw(series, path):
    fig, axes=plt.subplots(2,3,figsize=(13,7.8),sharex=True,sharey=True)
    fig.subplots_adjust(left=.073,right=.982,bottom=.15,top=.82,hspace=.41,wspace=.18)
    fig.text(.073,.952,"Energy along five lobe-amplitude paths",size=23,weight="bold",color="#15384c")
    fig.text(.073,.900,"H150  ·  0.6 mm wall  ·  25 controls per angle  ·  Original 48 material rings, L2 / M5 / F15",size=11,color="#3b5361")
    colors=["#163d56","#b74a26","#007d75"]
    labels=["Total","Membrane","Bending"]
    keys=["total_J","membrane_J","bending_J"]
    for ax,(angle,rows) in zip(axes.flat,series.items()):
        f=[float(r["C_over_C0"]) for r in rows]
        ax.set_title(f"{angle}°",loc="left",weight="bold",fontsize=14,pad=6)
        for i,key in enumerate(keys):
            y=[1000*float(r[key]) for r in rows]
            ax.plot(f,y,lw=[2.1,1.65,1.65][i],ls=["-","-","--"][i],color=colors[i],marker=[".","",""][i],ms=3.8,
                    label=labels[i],zorder=[3,4,5][i])
        ax.set_xlim(-.025,1.025);ax.set_xticks([0,.25,.5,.75,1],["0",".25",".5",".75","1"])
        ax.tick_params(colors="#405660",labelsize=9,width=.65)
        ax.grid(axis="y",lw=.55,color="#cfdadd")
        ax.spines[["top","right"]].set_visible(False)
        ax.spines[["left","bottom"]].set_color("#8fa1a8")
    for ax in axes[:,0]:ax.set_ylabel("Koiter energy (mJ)")
    for ax in axes[-1,:2]:ax.set_xlabel("Prescribed amplitude C/C₀")
    axes[0,2].tick_params(labelbottom=True);axes[0,2].set_xlabel("Prescribed amplitude C/C₀")
    legend=axes[1,2];legend.axis("off")
    legend.legend(*axes[0,0].get_legend_handles_labels(),loc="upper left",frameon=False,fontsize=12,title="Energy components",title_fontsize=13)
    legend.text(.03,.34,"Amplitude decreases from right to left.\nLines connect measured controls.\nThe zero-amplitude endpoints agree\nwithin the measured resolution.",transform=legend.transAxes,fontsize=10,color="#364f5b",va="top",linespacing=1.55)
    fig.text(.073,.084,"Five internal connections and five zero-amplitude connections were checked against the existing fields.",size=10,color="#364f5b")
    fig.text(.073,.048,"Displacement-space convergence is unresolved along parts of the curves. The plotted controls do not establish a continuous-path barrier.",size=9.3,color="#364f5b")
    path.parent.mkdir(exist_ok=True,parents=True)
    with io.BytesIO() as buf:
        fig.savefig(buf,format="png",dpi=132,facecolor="white");plt.close(fig);buf.seek(0)
        with Image.open(buf) as im:im.convert("RGB").quantize(colors=128).save(path,format="PNG",optimize=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base",type=Path,default=Path("."))
    parser.add_argument("--plan",type=Path,required=True)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    draw(curves(args.base,json.loads(args.plan.read_bytes())),args.output)


if __name__=="__main__":
    main()
