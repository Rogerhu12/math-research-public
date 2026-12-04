"""Plot five measured fixed-amplitude paths with each independently measured zero-end connection."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('table','summary','out'):
        p.add_argument('--'+key,required=True,type=Path)
    p.add_argument('--summary-sha',required=True)
    a=p.parse_args()
    data=json.loads(a.summary.read_bytes())
    if sha(a.summary)!=a.summary_sha or sha(a.table)!=data['csv_sha256']:
        raise ValueError('The five-curve table or its provenance changed')
    with a.table.open(newline='') as f:
        table=list(csv.DictReader(f))
    nterminal=data['terminal_controls_measured']
    if nterminal not in (0,5) or len(table)!=120+nterminal or data['full_counts']!=len(table):
        raise ValueError('Signed positive-amplitude coverage or terminal endpoint count differs')
    fig,axes=plt.subplots(2,3,figsize=(11.7,6.7),layout='constrained',sharex=True)
    style=[('U_J','Total','#202527','-',1.7),('Um_J','Membrane','#aa4d08','-.',1.2),
           ('Ub_J','Bending','#167083','--',1.4)]
    for ax,deg in zip(axes.flat[:5],(0,30,45,60,90),strict=True):
        rows=[r for r in table if int(r['degree'])==deg]
        rows.sort(key=lambda e:int(e['i']))
        if len(rows)!=24+nterminal//5:
            raise ValueError('Missing controls at '+str(deg))
        for field,_,color,ls,lw in style:
            groups=[]
            for r in rows:
                if not groups or r['previous_field_link']!='true':
                    groups.append([])
                groups[-1].append(r)
            for group in groups:
                x=[float(r['C_over_C0']) for r in group]
                y=[1000*float(r[field]) for r in group]
                ax.plot(x,y,color=color,linestyle=ls if len(x)>1 else 'none',linewidth=lw,
                        marker='o',markersize=2.2,markeredgewidth=0,zorder=3)
        if data['by_angle'][str(deg)]['terminal_connected_to_reference_zero'] is not True:
            levels=[data['separate_reference_zero_J'],data['separate_reference_zero_Um_J'],data['separate_reference_zero_Ub_J']]
            for val,(_,_,color,_,_) in zip(levels,style,strict=True):
                ax.scatter([0],[1000*val],s=24,facecolors='white',edgecolors=color,linewidths=1.1,zorder=4)
        ax.set_title(f'{deg}°',loc='left',fontweight='bold',fontsize=12)
        ax.grid(axis='y',linewidth=.45,color='#d6d8d5')
        ax.spines[['top','right']].set_visible(False)
        ax.set_xlim(-.035,1.035)
        ax.set_ylim(bottom=0)
        ax.tick_params(axis='both',labelsize=9)
        ax.set_xlabel('Prescribed amplitude  C/C₀',fontsize=9)
        ax.tick_params(labelbottom=True)
    for ax in (axes[0,0],axes[1,0]):
        ax.set_ylabel('Koiter energy (mJ)',fontsize=10)
    legend=axes.flat[-1]
    legend.axis('off')
    handles=[Line2D([],[],label=label,color=color,ls=ls,lw=lw,marker='o',ms=3)
             for _,label,color,ls,lw in style]
    handles.append(Line2D([],[],label='Independent zero reference',color='#555',ls='none',marker='o',mfc='white',ms=5))
    legend.legend(handles=handles,loc='upper left',bbox_to_anchor=(.02,.96),frameon=False,fontsize=10)
    legend.text(.04,.47,'Points follow the path from full amplitude.\nThe five panels use each history at its\nown imposed azimuth and amplitude.',
                transform=legend.transAxes,va='top',fontsize=9,linespacing=1.5)
    fig.suptitle(f'Fixed-amplitude equilibria of the {data["h_mm"]:g} mm {data["body"]} free shell\n'
                 f'L2 meridian space, M5, F15, G5 / 128-angle source  •  C₀ = {data["C0_mm"]:.5f} mm',
                 fontsize=14,fontweight='semibold')
    a.out.mkdir(parents=True,exist_ok=True)
    file=a.out/(a.table.stem+'.png')
    fig.savefig(file,dpi=155,facecolor='white')
    plt.close(fig)
    (a.out/(a.table.stem+'_figure_source.json')).write_text(json.dumps(dict(
        points=len(table),positive_amplitude_controls=120,terminal_controls_measured=nterminal,table_sha256=sha(a.table),summary_sha256=sha(a.summary),renderer_sha256=sha(Path(__file__)),
        figure_sha256=sha(file),figure_bytes=file.stat().st_size,physical_solves=0,source_integrations=0,
        independent_branches_joined_by_plot=False),indent=2)+'\n')


if __name__=='__main__':
    main()
