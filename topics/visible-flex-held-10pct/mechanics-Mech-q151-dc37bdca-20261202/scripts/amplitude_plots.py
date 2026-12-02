"""Scientific figures for free-shell fixed-amplitude and angle-only continuations."""
import argparse
import csv
import gzip
import hashlib
import json
from collections import defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import MaxNLocator

COLORS = {"U_J":"#25465e","Um_J":"#ab642a","Ub_J":"#087f79",
          "forward":"#315797","reverse":"#bc542e"}
ENERGY = {"U_J":"Total","Um_J":"Membrane","Ub_J":"Bending"}
ANGLES = (0.,30.,45.,60.,90.)
STYLE = {"font.size":10,"axes.labelcolor":"#28353b","text.color":"#213238",
         "axes.edgecolor":"#b3bfc1","xtick.color":"#526166","ytick.color":"#526166",
         "axes.spines.right":False,"axes.spines.top":False,"axes.grid":True,"grid.alpha":.28,
         "grid.linewidth":.55,"axes.axisbelow":True,"legend.frameon":False,"savefig.facecolor":"white"}


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def records(path):
    opener = gzip.open if path.suffix==".gz" else open
    with opener(path, "rt", newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        for key in ("h_mm","alpha_deg","C_mm","C0_mm","U_J","Um_J","Ub_J","torque_Nmm","level_order"):
            r[key] = float(r[key])
        for key in ("fraction","angle_step_deg"):
            r[key] = float(r[key]) if r.get(key) else None
    return rows


def finest(rows, keys):
    """Display one measured grid per curve. Lower-level endpoints are never spliced in."""
    groups = defaultdict(list)
    for r in rows:
        groups[tuple(r[k] for k in keys)].append(r)
    result = {}
    for k, group in groups.items():
        last = max(r["level_order"] for r in group)
        best = [r for r in group if r["level_order"]==last]
        steps = [r["angle_step_deg"] for r in best if r["angle_step_deg"] is not None]
        result[k] = [r for r in best if not steps or r["angle_step_deg"]==min(steps)]
    return result


def trace(ax, rows, xkey, ykey, color, marker="o", status_key="spatial_check"):
    x = [r[xkey] for r in rows]
    y = [r[ykey] for r in rows]
    passed = [r.get(status_key)=="observables_pass" for r in rows]
    for i in range(1,len(rows)):
        ax.plot(x[i-1:i+1], y[i-1:i+1], color=color, linewidth=1.35,
                linestyle="-" if passed[i-1] and passed[i] else (0,(3,2)))
    for status in (False,True):
        axis_x = [v for v,p in zip(x,passed) if p==status]
        axis_y = [v for v,p in zip(y,passed) if p==status]
        ax.plot(axis_x,axis_y,color=color,linewidth=0,marker=marker,markersize=3.8,
                markeredgewidth=.85,markeredgecolor=color,markerfacecolor=color if status else "white")


def handle(color,label,marker="o",ls="-",filled=True):
    return Line2D([],[],color=color,linewidth=1.4,linestyle=ls,marker=marker,markersize=4,
                  markerfacecolor=color if filled else "white",markeredgewidth=.8,label=label)


def states(label="Adjacent checks pass"):
    return [handle("#50616a",label),
            handle("#50616a","Unresolved / single level",ls="--",filled=False)]


def header(fig,title,subtitle,handles):
    height = fig.get_figheight()
    fig.text(.075,1-.10/height,title,fontsize=17,fontweight="bold",va="top")
    fig.text(.075,1-.40/height,subtitle,fontsize=10,va="top")
    fig.legend(handles=handles,loc="upper left",bbox_to_anchor=(.07,1-.66/height),
               ncol=len(handles),borderaxespad=0,columnspacing=1.4,fontsize=9)
    fig.subplots_adjust(left=.075,right=.985,top=1-1.32/height,bottom=.54/height,hspace=.54,wspace=.30)


def save(fig,path):
    fig.savefig(path,dpi=145)
    plt.close(fig)
    if path.stat().st_size>5_000_000:
        raise ValueError(f"Figure exceeds repository size limit: {path.name}")
    return path


def single_fixed_case_energy(group, out, frame_label):
    size, h, alpha = group[0]["size"], group[0]["h_mm"], group[0]["alpha_deg"]
    fig, axes = plt.subplots(1, 3, figsize=(11, 4.45), sharex=True)
    fig.text(.077, .96, f"{size}  ·  Fixed-amplitude shell energy", fontsize=17, fontweight="bold", va="top")
    phase = rf"$h={h:g}$ mm   ·   $\alpha={alpha:g}^\circ$   ·   {frame_label}"
    fig.text(.077, .856, phase, fontsize=10)
    levels = sorted({(r["level_order"], r["level"]) for r in group})
    palette = plt.get_cmap("tab10")
    handles = []
    for index, (order, level) in enumerate(levels):
        color = palette(index % 10)
        marker = ("o", "s", "^", "v")[index % 4]
        label = level.rsplit("-L", 1)[-1].replace("x", " × ")
        handles.append(handle(color, label, marker=marker, ls="--", filled=False))
        rows = sorted((r for r in group if r["level_order"]==order), key=lambda r:-r["fraction"])
        for ax, key in zip(axes, ENERGY):
            trace(ax, rows, "fraction", key, color, marker=marker)
    for ax, key in zip(axes, ENERGY):
        ax.set_title(ENERGY[key], fontsize=12)
        ax.set_xlabel(r"$C/C_0$")
        ax.set_xlim(1.03, -.03)
        ax.set_xticks([1, .75, .5, .25, 0])
        ax.yaxis.set_major_locator(MaxNLocator(5, min_n_ticks=3))
        ax.set_ylabel("Energy (J)")
    fig.legend(handles=handles, loc="upper right", bbox_to_anchor=(.976,.924),
               borderaxespad=0, ncol=min(len(handles), 4))
    if all(r["spatial_check"]!="observables_pass" for r in group):
        status = "All curves are spatially unresolved."
    else:
        status = "Open symbols and dashed segments mark unresolved spatial checks."
    fig.text(.077, .05, status+" Each mesh shows one sampled state per amplitude from the two continuations.", fontsize=9)
    fig.subplots_adjust(left=.077, right=.981, top=.74, bottom=.21, wspace=.42)
    return save(fig, out/f"amplitude_energy_{size}.png")


def energy_figures(rows,out,frame_label):
    paths = []
    candidates = [r for r in rows if r["branch"]=="fixed" and r["selected_for_plot"]=="True"]
    observed = {(r["size"],r["h_mm"],r["alpha_deg"]) for r in candidates}
    if len(observed)==1:
        return [single_fixed_case_energy(candidates,out,frame_label)]
    cases = finest(candidates,("size","h_mm","alpha_deg"))
    for size in sorted({k[0] for k in cases}):
        thickness = sorted({k[1] for k in cases if k[0]==size})
        fig,axes = plt.subplots(len(thickness),len(ANGLES),figsize=(15.6,2.4*len(thickness)+1.65),
                                squeeze=False,sharex=True,sharey="row")
        header(fig,f"{size}  ·  Energy along the amplitude sweep  ·  {frame_label}",
               "Each panel holds orientation fixed. Lines join the lowest sampled solutions stable at fixed amplitude and orientation, where available.",
               [handle(COLORS[k],v) for k,v in ENERGY.items()]+states())
        for i,h in enumerate(thickness):
            for j,a in enumerate(ANGLES):
                ax = axes[i,j]
                group = sorted(cases.get((size,h,a),[]),key=lambda r:-r["fraction"])
                if i==0:
                    ax.set_title(rf"$\alpha={a:g}^\circ$",pad=6,fontsize=11)
                if j==0:
                    ax.set_ylabel(f"$h={h:g}$ mm\nEnergy (J)")
                if i==len(thickness)-1:
                    ax.set_xlabel(r"$C/C_0$")
                ax.set_xlim(1.025,-.025)
                ax.set_xticks([1,.5,0])
                ax.yaxis.set_major_locator(MaxNLocator(4,min_n_ticks=3))
                if not group:
                    ax.text(.5,.5,"No samples",ha="center",transform=ax.transAxes,color="#66767b")
                for key in ENERGY:
                    trace(ax,group,"fraction",key,COLORS[key])
            axes[i,0].set_ylim(bottom=0)
        paths.append(save(fig,out/f"amplitude_energy_{size}.png"))
    return paths


def cycle_figures(rows,out,frame_label):
    paths = []
    cases = finest((r for r in rows if r["branch"] in ("forward","reverse")),("size","h_mm","branch"))
    for size in sorted({k[0] for k in cases}):
        thickness = sorted({k[1] for k in cases if k[0]==size})
        fig,axes = plt.subplots(len(thickness),3,figsize=(12.3,2.25*len(thickness)+1.65),squeeze=False,sharex=True)
        header(fig,f"{size}  ·  Orientation loading and return  ·  {frame_label}",
               "Each point records a free-amplitude solve at the imposed orientation. Opposite markers distinguish the two traversals.",
               [handle(COLORS["forward"],"Forward"),handle(COLORS["reverse"],"Return",marker="x")]+states("C, energy, torque spatial checks pass"))
        metrics = (("C_mm","Lobe amplitude (mm)"),("U_J","Elastic energy (J)"),("torque_Nmm","Driving torque (N mm)"))
        for i,h in enumerate(thickness):
            for j,(key,title) in enumerate(metrics):
                ax = axes[i,j]
                if i==0:
                    ax.set_title(title,pad=7,fontsize=11)
                if j==0:
                    ax.set_ylabel(f"$h={h:g}$ mm")
                if i==len(thickness)-1:
                    ax.set_xlabel(r"Material orientation $\alpha$ (degrees)")
                ax.set_xlim(-4,184)
                ax.set_xticks([0,45,90,135,180])
                ax.yaxis.set_major_locator(MaxNLocator(4,min_n_ticks=3))
                for branch,m in (("forward","o"),("reverse","x")):
                    group = sorted(cases.get((size,h,branch),[]),key=lambda r:r["alpha_deg"],reverse=branch=="reverse")
                    trace(ax,group,"alpha_deg",key,COLORS[branch],m,"cycle_primary_spatial_check")
        paths.append(save(fig,out/f"amplitude_cycle_{size}.png"))
    return paths


def full_amplitude_reference_climb_figure(rows,out,frame_label):
    """Ordered H150 comparison using the same sampled-climb definition as the table."""
    ref_path = Path(__file__).resolve().parents[1]/"results/engineering_summary.json"
    ref = json.loads(ref_path.read_text())["fine"]["models"]["q151"]["bending_max_J"]
    selected = (r for r in rows if r["size"]=="H150" and r["branch"]=="fixed" and r["selected_for_plot"]=="True")
    curves = finest(selected,("h_mm","alpha_deg"))
    by_angle = defaultdict(list)
    for (h,a), group in curves.items():
        ordered = sorted(group,key=lambda r:-r["fraction"])
        first,last = ordered[0],ordered[-1]
        if abs(first["fraction"]-1)>1e-9 or abs(last["fraction"])>1e-9:
            continue
        peak = max(ordered,key=lambda r:r["U_J"])
        climb = peak["U_J"]-first["U_J"]
        status = "observables_pass" if all(r["spatial_check"]=="observables_pass" for r in ordered) else "unresolved"
        by_angle[a].append(dict(h=h,climb=climb,ratio=climb/(ref*(h/.6)**3),spatial_check=status))
    if max((len(v) for v in by_angle.values()),default=0)<2:
        return [],None
    fig,axes = plt.subplots(2,5,figsize=(15.3,6.6),squeeze=False,sharex=True,sharey="row")
    header(fig,f"H150  ·  Sampled climb above the full-amplitude endpoint  ·  {frame_label}",
           "The climb is the largest sampled energy minus the relaxed energy at full amplitude. The ratio uses the prescribed-family bending barrier at each thickness.",
           states())
    for j,a in enumerate(ANGLES):
        group = sorted(by_angle.get(a,[]),key=lambda r:r["h"])
        for i,(k,title) in enumerate((("climb","Climb above full amplitude (J)"),("ratio","Endpoint climb / bending barrier"))):
            ax = axes[i,j]
            ax.yaxis.set_major_locator(MaxNLocator(4,min_n_ticks=3))
            if i==0:
                ax.set_title(rf"$\alpha={a:g}^\circ$",fontsize=11)
            else:
                ax.set_xlabel("Thickness (mm)")
            if j==0:
                ax.set_ylabel(title)
            ax.set_xticks([.1,.2,.4,.6,.8])
            ax.set_xlim(.065,.835)
            if group:
                trace(ax,group,"h",k,"#25465e")
            else:
                ax.text(.5,.5,"No complete curves",ha="center",transform=ax.transAxes,color="#66767b")
        for ax in axes[:,j]:
            ax.set_ylim(bottom=0)
    return [save(fig,out/"amplitude_full_amplitude_reference_climb_H150.png")],digest(ref_path)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--records",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    args = p.parse_args()
    data = records(args.records)
    frames = {r.get("frame") for r in data}
    if len(frames)!=1 or not all(frames):
        raise ValueError("Plot a single explicitly recorded frame from the current collector")
    frame = frames.pop()
    frame_label = {"area_eckart":"full-area frame", "polar_caps":"polar-cap frame"}.get(frame,frame)
    args.out.mkdir(parents=True,exist_ok=True)
    with plt.rc_context(STYLE):
        paths = energy_figures(data,args.out,frame_label)+cycle_figures(data,args.out,frame_label)
        extra,reference_sha = full_amplitude_reference_climb_figure(data,args.out,frame_label)
        paths.extend(extra)
    if not paths:
        raise ValueError("No recorded free-shell solutions to plot")
    receipt = dict(source_sha256=digest(__file__),records_sha256=digest(args.records),frame=frame,
                   matplotlib_version=matplotlib.__version__,prescribed_bending_reference_sha256=reference_sha,files={p.name:digest(p) for p in paths},
                   scope="Solid segments require both endpoints to pass the relevant spatial observables and stability checks (C, energy and torque for cycles; all listed observables for fixed paths). Open symbols/dashed segments denote single-level, incomplete or unresolved observations. Connections do not establish a continuous branch or angular-step convergence.")
    (args.out/"amplitude_plots.json").write_text(json.dumps(receipt,indent=2)+"\n")


if __name__=="__main__":
    main()
