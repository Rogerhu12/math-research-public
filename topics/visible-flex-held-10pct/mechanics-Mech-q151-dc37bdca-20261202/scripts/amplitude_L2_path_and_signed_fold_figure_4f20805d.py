"""Continue the requested H060 path and publish a separate read-only chart of signed critical-thickness results."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time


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
             new_field_integrations=0,png_sha256=sha(image),csv_sha256=sha(table),scope=data['scope'])
    (out/'fold_figure_receipt.json').write_text(json.dumps(res,indent=2)+'\n')


PATH_SHA='2d2d4020f157fd693806053a36bd6be63f3007dea48c8078d4c75bb5110a9482'


def resume_physical_driver(arguments):
    """Preserve both wrapper/physical identities and restore the original physical field contract."""
    from shutil import copy2
    import amplitude_H060_signed_L2_path_segments_4f20805d as physical
    from amplitude_nested_spectrum_4f20805d import fetch_members
    original=physical.restore
    if sha(Path(physical.__file__))!=PATH_SHA:
        raise ValueError('Different actual physical path driver')
    def authenticated(a,plan,contract,tmp):
        if not a.resume:
            raise ValueError('No signed producer on the wrapper-specific restore path')
        run,attempt,case,number,signature=a.resume.split('/')
        mf=json.loads((a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'run.json').read_bytes())
        if mf['script_sha256']==PATH_SHA:
            return original(a,plan,contract,tmp)
        if (mf['script_sha256']!=sha(Path(__file__)) or mf['job']['script']!=Path(__file__).name or
            mf['case']!=case or str(mf['run_id'])!=run):
            raise ValueError('Unknown outer workflow producer for path resume')
        argv=mf['job']['args']
        if '--plan-sha' not in argv or argv[argv.index('--plan-sha')+1]!=a.plan_sha:
            raise ValueError('Different physical path plan under wrapper')
        entries=mf['outputs']
        small=[n for n in entries if n.startswith('points/') and n.endswith('/progress.json')]
        for folder in ('G3_originals','G5_corrected'):
            small.extend(n for n in (folder+'/first_block_validation.json',folder+'/bank.json') if n in entries)
        small.append('path_source.json')
        part,proof=fetch_members(a,a.resume,small,tmp)
        meta=json.loads((part/'path_source.json').read_bytes())
        if meta['contract']!=contract:
            raise ValueError('Signed material, physical code or field chain no longer reproduces')
        targets=set(small)
        for n in small:
            raw=json.loads((part/n).read_bytes())
            if n.endswith('/progress.json'):
                targets.add(raw['field']['member'])
            elif n.endswith('/bank.json'):
                targets.update(str(Path(n).parent/v['file']) for v in raw['shards'])
        for n in targets:
            if Path(n).is_absolute() or '..' in Path(n).parts:
                raise ValueError('Invalid path member')
        part,proof=fetch_members(a,a.resume,sorted(targets),tmp)
        for n in targets:
            dst=a.out/n
            dst.parent.mkdir(parents=True,exist_ok=True)
            copy2(part/n,dst)
        audit=dict(actual_workflow_wrapper_sha256=mf['script_sha256'],physical_driver_sha256=PATH_SHA,
                   physical_contract=contract,original_receipt_sha256=proof['receipt_sha256'],
                   restored_signed_members=len(targets),original_partial_status_preserved=True)
        (a.out/'physical_wrapper_resume.json').write_text(json.dumps(audit,indent=2)+'\n')
    physical.restore=authenticated
    sys.argv=[str(physical.__file__),*arguments]
    physical.main()


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--figure-plan',type=Path,required=True)
    ap.add_argument('--figure-plan-sha',required=True)
    args,rest=ap.parse_known_args()
    if '--out' not in rest:
        ap.error('The physical path output directory is required')
    out=Path(rest[rest.index('--out')+1])
    base=Path(__file__).resolve().parents[1]
    entry=base/'scripts/amplitude_H060_signed_L2_path_segments_4f20805d.py'
    expected=PATH_SHA
    if sha(entry)!=expected:
        raise ValueError('The physical continuation driver differs')
    start=time.monotonic()
    command=([sys.executable,str(Path(__file__)), '--resume-physical-stage',*rest] if '--resume' in rest else
             [sys.executable,str(entry),*rest])
    run=subprocess.run(command,check=False)
    record=dict(path_driver_sha256=expected,path_exit_code=run.returncode,path_seconds=time.monotonic()-start)
    out.mkdir(parents=True,exist_ok=True)
    try:
        figure(base,base/args.figure_plan,args.figure_plan_sha,out/'fold_figure')
        record['figure_complete']=True
    except Exception as exc:
        record.update(figure_complete=False,figure_exception=type(exc).__name__,figure_message=str(exc))
    (out/'path_and_fold_figure_stages.json').write_text(json.dumps(record,indent=2)+'\n')
    raise SystemExit(run.returncode if run.returncode else int(not record['figure_complete']))


if __name__=='__main__':
    if sys.argv[1:2]==['--resume-physical-stage']:
        resume_physical_driver(sys.argv[2:])
    else:
        main()
