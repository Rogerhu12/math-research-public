"""Render signed critical-thickness observations on their original material-control grids."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def figure(base,planfile,expected,out):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    if sha(planfile)!=expected:
        raise ValueError('Different fold figure source list')
    data=json.loads(planfile.read_bytes())
    points=data['rows']
    keys=set()
    for p in points:
        key=(p['rule'],p['angle'],p['ring'],p['K'])
        path=base/p['path']
        if key in keys or sha(path)!=p['sha256']:
            raise ValueError('Duplicate center or different signed fold observation')
        keys.add(key)
        observed=json.loads(path.read_bytes())
        for key in p['h_path']:
            observed=observed[key]
        if observed!=p['h_mm'] or observed<=0:
            raise ValueError('Signed source did not reproduce the listed critical thickness')
    out.mkdir(parents=True,exist_ok=True)
    stem='free_fold_original_and_source_ring_resolution_4f20805d'
    table=out/(stem+'.csv')
    with table.open('w',newline='') as fp:
        writer=csv.writer(fp)
        writer.writerow(('rule','angle_deg','native_grid_radial_rows','K','critical_h_mm','local_sides_checked',
                         'spatial_h_2pct_verified','signed_source','sha256'))
        writer.writerows((p['rule'],p['angle'],p['ring'],p['K'],p['h_mm'],p['source_sides_checked'],
                          p['spatial_h_2pct_verified'],p['path'],p['sha256']) for p in points)
    color={30:'#0072B2',45:'#D55E00',60:'#008568',90:'#794F9A'}
    marker={48:'o',64:'D'}
    fig,axes=plt.subplots(1,2,figsize=(9.2,4.0),sharey=True)
    for ax,(rule,title) in zip(axes,(('native','Original native quadrature'),('source','Source-aligned G3/G5'))):
        for angle in color:
            for ring in marker:
                group=sorted((p for p in points if p['rule']==rule and p['angle']==angle and p['ring']==ring),
                             key=lambda p:p['K'])
                if not group:
                    continue
                ax.plot([p['K'] for p in group],[p['h_mm'] for p in group],color=color[angle],marker=marker[ring],
                        linestyle='-' if len(group)>1 else 'none',lw=1.5,markersize=6,markeredgewidth=1.3,
                        markerfacecolor='white' if ring==64 else color[angle])
        ax.set_title(title,loc='left',fontsize=11,fontweight='bold')
        ax.set_xlabel('Meridional basis order K')
        ax.set_xticks([21,25,33,49] if rule=='source' else [21,25])
        ax.set_xlim((19,51) if rule=='source' else (20,26))
        ax.grid(axis='y',color='#D5D9DA',linewidth=.65)
        ax.spines[['right','top']].set_visible(False)
    axes[0].set_ylabel('Local fold thickness, mm')
    handles=[Line2D([0],[0],color=c,lw=2,label=f'{a}°') for a,c in color.items()]
    handles.extend(Line2D([0],[0],marker=mk,linestyle='none',color='#37434A',
        markerfacecolor='white' if n==64 else '#37434A',label=f'{n}-row material grid') for n,mk in marker.items())
    fig.legend(handles=handles,loc='lower center',ncol=6,frameon=False,fontsize=8,bbox_to_anchor=(.51,.005))
    fig.suptitle('Critical thickness by angle and displacement resolution',x=.06,ha='left',fontsize=15,fontweight='bold')
    fig.text(.06,.885,'Same-ring spatial convergence of critical thickness remains open at all four angles.',fontsize=9)
    fig.subplots_adjust(left=.09,right=.98,top=.76,bottom=.245,wspace=.20)
    image=out/(stem+'.png')
    fig.savefig(image,dpi=150,facecolor='white')
    plt.close(fig)
    res=dict(source_plan_sha256=expected,signed_observations=len(points),new_equilibria=0,
             new_field_integrations=0,png_sha256=sha(image),csv_sha256=sha(table),plot_script_sha256=sha(Path(__file__)),scope=data['scope'])
    (out/'fold_figure_receipt.json').write_text(json.dumps(res,indent=2)+'\n')


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--plan',type=Path,required=True)
    ap.add_argument('--plan-sha',required=True)
    ap.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    args=ap.parse_args()
    figure(args.base,args.base/args.plan,args.plan_sha,args.out)


if __name__=='__main__':
    main()
