"""Plot measured free-shell paths, phase cycles, activation barriers and folds."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import textwrap

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np


COLORS=['#185b8e','#258476','#bf691e','#78509b','#ac3655','#4b4d4e','#8d8531']
DASH={'from-full':'-','from-revolution':(0,(2,2)),'forward':'-','return':(0,(2,2))}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_files(paths):
    return [(path,json.loads(path.read_text()),digest(path)) for path in paths]


def style(ax):
    ax.spines[['top','right']].set_visible(False)
    ax.grid(axis='y',color='#dde2e5',linewidth=.6)
    ax.tick_params(labelsize=8)


def statuses(records,approved):
    return ['accepted' if sha in approved else 'provisional' for _,_,sha in records]


def save_plot(fig,out,key,records,approved,manifest,detail,top=.88):
    status=statuses(records,approved)
    title=('ACCEPTED' if status and all(v=='accepted' for v in status) else
           'PROVISIONAL' if all(v=='provisional' for v in status) else 'MIXED ACCEPTANCE')
    height=fig.get_figheight()
    footer=textwrap.fill(title+'    '+detail,width=max(55,int(13*fig.get_figwidth())))
    bottom=(.80+.13*len(footer.splitlines()))/height
    fig.subplots_adjust(top=top,bottom=bottom,wspace=.34,hspace=.5)
    fig.text(.08,.17/height,footer,fontsize=8,color='#42494a',va='bottom')
    inputs=[]
    for (path,data,h),decision in zip(records,status):
        parts=path.parts
        marker='mechanics-Mech-q151-dc37bdca-20261202'
        locator='/'.join(parts[parts.index(marker)+1:]) if marker in parts else path.name
        src=data.get('provenance',{})
        inputs.append(dict(file=locator,sha256=h,acceptance=decision,
                           raw_angles_deg=data.get('raw_angles_deg'),
                           phase_snapshot_spacing_deg=data.get('family_step_deg'),
                           run_id=data.get('run_id',src.get('run_id')),
                           source_revision=data.get('source_revision',src.get('source_revision'))))
    identity=hashlib.sha256(json.dumps(inputs,sort_keys=True).encode()).hexdigest()
    fig.text(.08,.035/height,'Input set '+identity[:16]+'   |   figure_sources_4f20805d.json',fontsize=6.5,color='#4a5359')
    file=out/(key+'_4f20805d.png')
    fig.savefig(file,dpi=165,bbox_inches='tight',facecolor='white',
                metadata={'Title':key,'Description':title+'; input set SHA-256 '+identity})
    plt.close(fig)
    manifest[key]=dict(file=file.name,png_sha256=digest(file),input_set_sha256=identity,
                       acceptance=title,source_receipts=inputs)


def handles(values,colors,fmt):
    return [Line2D([0],[0],color=colors[x],marker='o',markersize=3,linewidth=1.5,label=fmt(x)) for x in values]


def legend_histories(histories):
    return [Line2D([0],[0],color='#43494b',linestyle=DASH[h],linewidth=1.3,
                   label=h.replace('-',' ')) for h in histories]


def select_case(files,grid):
    out={}
    for item in files:
        _,r,_=item
        if r.get('status')!='complete_solver_grid':
            raise ValueError(f'incomplete source {item[0]}')
        if grid and [r[k] for k in ('nr','nt','K','M')]!=grid:
            continue
        k=(r['size'],r['h_mm'])
        if k in out:
            raise ValueError('multiple receipts for the same case: select one with --grid')
        out[k]=item
    return dict(sorted(out.items(),key=lambda x:(x[0][0]!='H150',x[0][1])))


def pair_metadata(amps,cycles,allow_mixed):
    pairs=[]
    for case in sorted(set(amps)&set(cycles)):
        a=amps[case][1];c=cycles[case][1]
        if 'raw_angles_deg' not in a or 'raw_angles_deg' not in c:
            raise ValueError('missing material phase snapshots in requested path pairing')
        equal=a['raw_angles_deg']==c['raw_angles_deg']
        if not equal and not allow_mixed:
            raise ValueError('amplitude and cycle have different raw_angles_deg; draw as explicitly separate diagnostic series or select a common trial space')
        pairs.append(dict(size=case[0],h_mm=case[1],same_phase_snapshot_space=equal,
                          amplitude_raw_angles_deg=a['raw_angles_deg'],cycle_raw_angles_deg=c['raw_angles_deg']))
    return pairs


def amplitude_groups(r):
    groups={}
    for row in r['states']:
        groups.setdefault((row['degree'],row['branch']),[]).append(row)
    for states in groups.values():
        states.sort(key=lambda row:row['index'])
    return groups


def panel_title(case,r,status):
    return f'{case[0]}   h = {case[1]:g} mm   |   K{r["K"]} M{r["M"]}'+('   [A]' if status=='accepted' else '')


def amplitude_plots(cases,out,approved,manifest):
    vals=list(cases.values())
    angles=sorted({row['degree'] for _,r,_ in vals for row in r['states']})
    colors={x:COLORS[i%len(COLORS)] for i,x in enumerate(angles)}
    hist=sorted({row['branch'] for _,r,_ in vals for row in r['states']})
    legend=handles(angles,colors,lambda a:f'{a:g}°')+legend_histories(hist)
    cols=min(len(cases),3)
    rows=(len(cases)+cols-1)//cols
    fig,axs=plt.subplots(rows,cols,figsize=(max(5.9,4.1*cols),2.9*rows+1.6),squeeze=False)
    for ax,((case,item),status) in zip(axs.flat,zip(cases.items(),statuses(vals,approved))):
        _,r,_=item
        for (a,histname),points in amplitude_groups(r).items():
            ax.plot([p['C_over_C0'] for p in points],[1000*p['total_J'] for p in points],
                    color=colors[a],linestyle=DASH[histname],marker='o',markersize=2.1,linewidth=1.15)
        ax.set(xlim=(1.02,-.02),xlabel='$C/C_0$',ylabel='$U$ (mJ)',title=panel_title(case,r,status))
        style(ax)
    for ax in list(axs.flat)[len(cases):]:
        ax.set_visible(False)
    fig.suptitle('Fixed lobe amplitude: relaxed total energy',y=.99,fontsize=14)
    fig.legend(handles=legend,loc='upper center',bbox_to_anchor=(.5,.946),ncol=min(len(legend),7),frameon=False,fontsize=8)
    save_plot(fig,out,'free_amplitude_energy',vals,approved,manifest,'Markers are computed equilibria. Lines follow the recorded continuation.',top=.81 if rows==1 else .86)
    # A pair of detailed material panels at the requested common wall thickness.
    # A one-case smoke or subset instead displays its available wall thickness.
    detail=[v for v in cases.items() if abs(v[0][1]-.6)<1e-10] or list(cases.items())[:1]
    fields=(('membrane_J',1000,'Membrane energy (mJ)'),('bending_J',1000,'Bending energy (mJ)'),
            ('mid_abs',100,'Peak membrane strain (%)'),('surface_abs',100,'Peak surface strain (%)'))
    for case,item in detail:
        _,r,_=item
        fig,axs=plt.subplots(2,2,figsize=(8.3,6.6))
        for ax,(key,factor,label) in zip(axs.flat,fields):
            for (a,histname),points in amplitude_groups(r).items():
                ax.plot([p['C_over_C0'] for p in points],[factor*p[key] for p in points],color=colors[a],
                        linestyle=DASH[histname],marker='o',markersize=2.2,linewidth=1.2)
            ax.set(xlim=(1.02,-.02),xlabel='$C/C_0$',ylabel=label)
            style(ax)
        fig.suptitle(f'{case[0]}, h = {case[1]:g} mm: energy partition and principal strain',y=.99,fontsize=14)
        fig.legend(handles=legend,loc='upper center',bbox_to_anchor=(.5,.945),ncol=min(len(legend),7),frameon=False,fontsize=8)
        suffix=f'{case[0]}_h{case[1]:g}'.replace('.','p')
        save_plot(fig,out,'free_amplitude_partition_'+suffix,[item],approved,manifest,
                  'Peak absolute principal strain, sampled on the solver grid.',top=.85)


def cycle_plots(cases,out,approved,manifest):
    vals=list(cases.values())
    dims=list(dict.fromkeys(k[0] for k in cases))
    heights=sorted({c[1] for c in cases})
    colors={h:COLORS[i%len(COLORS)] for i,h in enumerate(heights)}
    fig,axs=plt.subplots(3,len(dims),figsize=(5.3*len(dims),8.1),squeeze=False)
    for j,dimension in enumerate(dims):
        for n,(key,factor,label) in enumerate((('C_over_C0',1,'Lobe amplitude $C/C_0$'),
                            ('total_J',1000,'Total energy (mJ)'),('torque_Nm',1,'External torque (N m)'))):
            ax=axs[n,j]
            for (dim,h),(_,r,_) in cases.items():
                if dim!=dimension:
                    continue
                for branch in ('forward','return'):
                    states=sorted((p for p in r['states'] if p['branch']==branch),key=lambda p:p['index'])
                    ax.plot([p['degree'] for p in states],[factor*p[key] for p in states],
                            color=colors[h],linestyle=DASH[branch],marker='o' if branch=='forward' else 'x',
                            markersize=2.7,linewidth=1.15)
            ax.set(xticks=[0,45,90,135,180],xlim=(-2,182),ylabel=label)
            if key=='torque_Nm' and max(abs(p[key]) for (dim,h),(_,r,_) in cases.items() if dim==dimension for p in r['states'])<1.e-8:
                ax.set_ylim(-1.e-8,1.e-8)
            if n==0: ax.set_title(dimension)
            if n==2: ax.set_xlabel('Imposed orientation (degrees)')
            style(ax)
    fig.suptitle('Orientation-only continuation: outward and return paths',y=.99,fontsize=14)
    legend=handles(heights,colors,lambda h:f'{h:g} mm')+legend_histories(['forward','return'])
    fig.legend(handles=legend,loc='upper center',bbox_to_anchor=(.5,.952),ncol=min(len(legend),7),frameon=False,fontsize=8)
    save_plot(fig,out,'free_phase_cycle',vals,approved,manifest,'At C = 0 the imposed ray has no physical lobe orientation.',top=.86)


def fold_plots(records,out,approved,manifest):
    points=[]
    table=[]
    for path,r,sha in records:
        if 'folds' in r:
            candidates=[(p['angle_deg'],p['grid'],p['h_mm'],p['C_over_C0'],p['locally_verified'],
                         p['receipt_sha256']) for p in r['folds'] if 'h_mm' in p]
        else:
            candidates=[(r['angle_deg'],r['grid'],r['fold']['h_mm'],r['fold']['C_over_C0'],
                         r['bracket_verified'],sha)]
        for a,grid,h,c,ok,raw_sha in candidates:
            points.append((a,grid,h,c,ok))
            table.append([a,*grid,h,c,ok,'accepted' if sha in approved else 'provisional',raw_sha,sha])
    csvpath=out/'free_fold_resolution_4f20805d.csv'
    with csvpath.open('w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['alpha_deg','nr','nt','K','M','h_fold_mm','C_over_C0','local_bracket_verified',
                         'spatial_status','original_receipt_sha256','figure_source_sha256'])
        writer.writerows(sorted(table))
    vals=sorted({a for a,grid,h,c,ok in points})
    colors={a:COLORS[i%len(COLORS)] for i,a in enumerate(vals)}
    modes=sorted({g[3] for _,g,_,_,_ in points})
    marker={m:['o','s','D','^','v','P'][i%6] for i,m in enumerate(modes)}
    fig,axs=plt.subplots(1,2,figsize=(9.4,4.4))
    for a,grid,h,c,ok in points:
        K,M=grid[-2:]
        for ax,y in zip(axs,(h,c)):
            ax.scatter(K,y,marker=marker[M],s=33,facecolor=colors[a] if ok else 'none',edgecolor=colors[a],linewidth=.9)
    axs[0].set(xlabel='Meridional basis order K',ylabel='Near-full branch fold thickness (mm)',yscale='log')
    axs[1].set(xlabel='Meridional basis order K',ylabel='Fold amplitude $C/C_0$')
    for ax in axs: style(ax)
    fig.suptitle('Fold candidates on the computed approximation spaces',y=.99,fontsize=14)
    h1=handles(vals,colors,lambda a:f'{a:g}°')
    h2=[Line2D([0],[0],linestyle='none',color='#414549',marker=marker[m],label=f'M{m}') for m in modes]
    fig.legend(handles=h1+h2,loc='upper center',bbox_to_anchor=(.5,.93),ncol=min(9,len(h1+h2)),frameon=False,fontsize=8)
    save_plot(fig,out,'free_fold_resolution',records,approved,manifest,
              'Markers are discrete local branch folds. Open markers indicate failed local bracket checks.',top=.77)
    manifest['free_fold_resolution'].update(plot_data=csvpath.name,plot_data_sha256=digest(csvpath))


def barrier_plot(files,out,approved,manifest):
    points=[]
    for path,r,h in files:
        for p in r['profiles']:
            if p['branch']=='from-full':
                points.append((r['size'],r['h_mm'],p))
    angles=sorted({p['degree'] for _,_,p in points})
    colors={'H150':'#185b8e','D150':'#bf691e'}
    cols=min(3,len(angles))
    rows=(len(angles)+cols-1)//cols
    fig,axs=plt.subplots(rows,cols,figsize=(max(6.,3.9*cols),2.8*rows+1.65),squeeze=False)
    for ax,a in zip(axs.flat,angles):
        for size,h,p in points:
            if p['degree']!=a:
                continue
            ax.scatter(h,p['above_full_over_phase_bending'],marker='o',facecolor='none',edgecolor=colors[size],s=36)
            ax.scatter(h,p['uphill_over_phase_bending'],marker='s',facecolor='none',edgecolor=colors[size],s=40)
            for root in p.get('checked_interior_activation_barriers',[]):
                ax.scatter(h,root['over_phase_bending'],marker='D',color=colors[size],s=20)
        ax.axhline(1,color='#717879',linewidth=.8,linestyle='--')
        ax.set_yscale('symlog',linthresh=.05)
        ax.set(title=f'{a:g}°',xlabel='Thickness (mm)',ylabel='Energy ratio',ylim=(0,None))
        style(ax)
    for ax in list(axs.flat)[len(angles):]:
        ax.set_visible(False)
    fig.suptitle('Amplitude barriers relative to prescribed-family bending barrier',y=.99,fontsize=13)
    legend=[Line2D([0],[0],marker=m,linestyle='none',color='#40494d',markerfacecolor='none' if m!='D' else '#40494d',label=l)
            for m,l in [('o','peak above full amplitude'),('s','largest sampled uphill climb'),('D','resolved minimum to saddle')]]
    legend+=handles(sorted({s for s,h,p in points}),colors,str)
    fig.legend(handles=legend,loc='upper center',bbox_to_anchor=(.5,.945),ncol=min(5,len(legend)),frameon=False,fontsize=8)
    save_plot(fig,out,'free_barrier_ratio',files,approved,manifest,
              'Ratios use the recorded phase bending maximum and its fixed-shape thickness scaling.',top=.81 if rows==1 else .85)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('amplitude','cycle','fold','profile'):
        p.add_argument('--'+name,nargs='*',type=Path,default=[])
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--allow-mixed-path-families',action='store_true',help='draw separate diagnostic panels from different amplitude and cycle snapshot spaces and record both maps')
    p.add_argument('--grid',help='select one nr,nt,K,M for amplitude/phase files')
    p.add_argument('--acceptance',type=Path,help='JSON mapping accepted source SHA-256 to a decision file and its SHA-256')
    args=p.parse_args()
    out=args.out
    out.mkdir(parents=True,exist_ok=True)
    approved={}
    if args.acceptance:
        for h,item in json.loads(args.acceptance.read_text()).items():
            decision=args.acceptance.parent/item['file']
            if len(h)!=64 or digest(decision)!=item['sha256']:
                raise ValueError('acceptance reference mismatch')
            approved[h]=dict(file=item['file'],sha256=item['sha256'])
    grid=list(map(int,args.grid.split(','))) if args.grid else None
    figmap={}
    amps=select_case(load_files(args.amplitude),grid)
    cycles=select_case(load_files(args.cycle),grid)
    pairs=pair_metadata(amps,cycles,args.allow_mixed_path_families)
    folds=load_files(args.fold)
    profiles=load_files(args.profile)
    if amps: amplitude_plots(amps,out,approved,figmap)
    if cycles: cycle_plots(cycles,out,approved,figmap)
    if folds: fold_plots(folds,out,approved,figmap)
    if profiles: barrier_plot(profiles,out,approved,figmap)
    if not figmap:
        raise ValueError('no matching numerical inputs')
    result=dict(schema='q151-free-figure-sources-v1',script_sha256=digest(Path(__file__)),
                acceptance_evidence=approved,paired_path_sources=pairs,figures=figmap)
    (out/'figure_sources_4f20805d.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    main()
