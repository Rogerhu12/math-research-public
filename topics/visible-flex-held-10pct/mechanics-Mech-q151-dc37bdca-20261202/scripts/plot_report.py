"""Report plots from exact q151 jets and native-span Koiter sweep outputs."""
import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection, PolyCollection
from matplotlib.colors import Normalize
from matplotlib.lines import Line2D
import numpy as np
from scipy.integrate import quad

from q151_geometry import Q151Geometry
from koiter import forms, surface_fields

INK='#20303d'
MUTED='#526372'
BLUE='#186a96'
RED='#aa463b'
GREEN='#23816b'
GOLD='#a76c16'
D=(2.9798748+2.98005629)/2


def common_style():
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,
        'text.color':INK,'axes.labelcolor':INK,'axes.edgecolor':'#98a6ae',
        'xtick.color':MUTED,'ytick.color':MUTED,'axes.titlecolor':INK,
        'figure.facecolor':'white','axes.facecolor':'white','savefig.facecolor':'white',
        'axes.spines.top':False,'axes.spines.right':False,'axes.titlesize':11,
        'axes.titleweight':'semibold','legend.frameon':False,'figure.dpi':100})


def save(fig,out,name):
    path=out/(name+'.png')
    fig.savefig(path,dpi=155,bbox_inches='tight',pad_inches=.13)
    plt.close(fig)
    if path.stat().st_size>=1_000_000:
        raise ValueError(f'Figure too large: {path.name}')
    print(path.name,path.stat().st_size,flush=True)


def camera():
    az,el=np.deg2rad([-69.,16.])
    return np.array([[-np.sin(az),np.cos(az),0.],
                     [-np.cos(az)*np.sin(el),-np.sin(az)*np.sin(el),np.cos(el)],
                     [np.cos(az)*np.cos(el),np.sin(az)*np.cos(el),np.sin(el)]])


def shape(geom,out):
    fig,axes=plt.subplots(1,3,figsize=(11.4,4.65),gridspec_kw={'wspace':.015})
    fig.subplots_adjust(top=.83,bottom=.19,left=.015,right=.985)
    fig.suptitle('q151 at three material phases',x=.02,y=.99,ha='left',
                 fontsize=17,weight='bold')
    fig.text(.02,.895,'Orthographic view, identical camera and scale. Natural shape A has a pole-to-pole height of 150 mm.',
             fontsize=10,color=MUTED)
    ang=2*np.pi*np.arange(216)/216
    uclosed=np.r_[ang,2*np.pi]
    scale=150/geom.height
    M=camera()
    dcap=quad(lambda r:np.sqrt(geom.target('cap',[r])[0][0]),0,geom.R)[0]
    cut=geom.L+dcap-.1*D
    meridians=[(0,BLUE),(60,RED),(120,GREEN)]
    for ax,phase in zip(axes,(0,45,90)):
        verts,depths,colors,segments,line_colors=[],[],[],[],[]
        alpha=np.deg2rad(phase)
        for side in (1,-1):
            for chart,grid in (('shoulder',np.unique(np.r_[np.linspace(0,geom.L,122),cut])),
                               ('cap',np.linspace(0,geom.R,20))):
                X=geom.jets(chart,grid,uclosed,alpha=alpha,side=side)
                coord=X[0]*scale@M.T
                quadverts=np.stack((coord[:-1,:-1],coord[1:,:-1],
                                    coord[1:,1:],coord[:-1,1:]),axis=2)
                cross=np.cross(X[1],X[2])*(side if chart=='cap' else -side)
                normal=cross/np.maximum(1e-30,np.linalg.norm(cross,axis=-1))[...,None]
                if chart=='cap':
                    normal[0,...]=[0.,0.,float(side)]
                normal=normal@M.T
                cell_n=(normal[:-1,:-1]+normal[1:,:-1]+normal[1:,1:]+normal[:-1,1:])/4
                shade=np.clip(.75+.20*cell_n[...,2]-.16*cell_n[...,0]+.12*cell_n[...,1],.50,1.)
                base=np.array([.77,.836,.852])
                rgb=np.clip(base[None,None,:]*shade[...,None],0,1)
                front=cell_n[...,2]>-.011
                verts.extend(quadverts[front,:,:2])
                depths.extend(quadverts[front,:,2].mean(axis=1))
                colors.extend(rgb[front])
                for deg,col in meridians:
                    for offset in (0,180):
                        k=int((deg+offset)*len(ang)/360)
                        line=np.stack((coord[:-1,k],coord[1:,k]),axis=1)
                        keep=normal[:-1,k,2]>.025
                        segments.extend(line[keep,:,:2])
                        line_colors.extend([col]*sum(keep))
                if chart=='shoulder':
                    idx=np.flatnonzero(grid==cut)[0]
                    ring=coord[idx]
                    line=np.stack((ring[:-1],ring[1:]),axis=1)
                    keep=(normal[idx,:-1,2]>.015)&((np.arange(len(ang))//4)%2==0)
                    segments.extend(line[keep,:,:2])
                    line_colors.extend([INK]*sum(keep))
        order=np.argsort(depths)
        ax.add_collection(PolyCollection(np.asarray(verts)[order],
            facecolors=np.asarray(colors)[order],edgecolors='face',linewidths=.22))
        ax.add_collection(LineCollection(segments,colors=line_colors,linewidths=1.25,capstyle='round'))
        ax.set(aspect='equal',xlim=(-100,100),ylim=(-95,95))
        ax.axis('off')
        ax.set_title(f'Phase {phase}°',pad=2,fontsize=12)
    axes[0].plot([-87,-37],[-88,-88],color=INK,lw=2)
    axes[0].text(-62,-85,'50 mm',ha='center',va='bottom',fontsize=9)
    legend=[Line2D([],[],color=c,lw=2,label=f'u = {deg}° / {deg+180}°') for deg,c in meridians]
    legend.append(Line2D([],[],color=INK,lw=1.6,ls='--',label='Grip boundary, 0.1D from pole'))
    fig.legend(handles=legend,loc='lower center',bbox_to_anchor=(.5,.025),ncol=4,fontsize=9)
    save(fig,out,'q151_material_phases')


def load_csv(path):
    return np.genfromtxt(path,delimiter=',',names=True,encoding='utf-8')


def select_sweep(results):
    candidates=list(results.rglob('phase_summary_n*_g*.json'))
    for summary in sorted(candidates,key=lambda x:(int(x.stem.split('_n')[-1].split('_')[0]),
                                                  int(x.stem.split('_g')[-1])),reverse=True):
        tag=summary.stem.split('phase_summary_')[-1]
        paths=[summary.with_name(f'phase_{r}_{tag}.csv') for r in ('q151','revolution')]
        paths.append(summary.with_name(f'harmonics_q151_{tag}.csv'))
        if all(p.exists() and p.stat().st_size for p in paths):
            return [load_csv(p) for p in paths],json.loads(summary.read_text())
    raise FileNotFoundError('No complete phase sweep found under '+str(results))


def phase_curves(results,out):
    (a,b,harm),summary=select_sweep(results)
    fig=plt.figure(figsize=(11.45,5.7))
    grid=fig.add_gridspec(2,2,width_ratios=[1.92,1],hspace=.53,wspace=.28,
                          left=.078,right=.98,bottom=.13,top=.76)
    en=fig.add_subplot(grid[0,0])
    tq=fig.add_subplot(grid[1,0],sharex=en)
    bars=fig.add_subplot(grid[:,1])
    fig.suptitle('Work and torque over a full phase sweep',x=.063,y=.985,ha='left',
                 fontsize=17,weight='bold')
    fig.text(.063,.89,f"Uniform 0.60 mm wall   |   Height 150 mm   |   E = 1.3 GPa, ν = 0.38   |   {summary['n_angle']} angles, order {summary['gauss_order_native']} per shoulder interval",
             fontsize=10,color=MUTED)
    for ax,field,mult,title,ylabel in ((en,'U_J',1,'Stored elastic energy','Energy (J)'),
                        (tq,'restoring_torque_Nm',1,'Restoring torque on the phase','Torque (N m)')):
        ax.axvspan(180,360,color='#edf2f4',zorder=0)
        ax.plot(a['alpha_deg'],a[field]*mult,color=BLUE,lw=2.2,label='A  q151 natural shape')
        ax.plot(b['alpha_deg'],b[field]*mult,color=RED,lw=1.6,ls='--',label='B  rotation-based natural shape')
        ax.set(xlim=(0,360),xticks=np.arange(0,361,60),ylabel=ylabel)
        ax.set_title(title,loc='left',pad=6)
        ax.grid(axis='y',alpha=.17)
    handles,labels=en.get_legend_handles_labels()
    fig.legend(handles,labels,loc='upper left',bbox_to_anchor=(.062,.872),ncol=2,fontsize=8.7)
    en.set_ylim(-.003,.181)
    tq.set_ylim(-.19,.19)
    en.tick_params(labelbottom=False)
    tq.tick_params(labelbottom=True)
    from matplotlib.ticker import FormatStrFormatter
    tq.xaxis.set_major_formatter(FormatStrFormatter('%d'))
    tq.set_xlabel('Phase α (degrees)   ·   period 180°')
    harm=harm[harm['mode']>0]
    harm=np.sort(harm,order='torque_amplitude_Nm')[-8:][::-1]
    k=np.arange(len(harm))
    bars.barh(k,harm['torque_amplitude_Nm'],color=[BLUE]+['#92b9c6']*(len(harm)-1),height=.63)
    bars.set_xscale('log')
    bars.set(xlim=(7e-6,.55),yticks=k,yticklabels=[str(int(m)) for m in harm['mode']])
    bars.invert_yaxis()
    bars.set_title('A  torque harmonics',loc='left',pad=12)
    bars.set_ylabel('Angular harmonic order')
    bars.set_xlabel('Amplitude (N m, log scale)')
    bars.grid(axis='x',alpha=.17)
    bars.text(harm[0]['torque_amplitude_Nm']*1.1,k[0],f"{harm[0]['torque_amplitude_Nm']:.3f}",va='center',fontsize=8)
    save(fig,out,'q151_phase_energy_torque')


def read_hotspots(path):
    """Accept both the original optimizer ledger and the published compact audit."""
    data=json.loads(path.read_text())
    if 'levels' not in data:
        return data
    ordered=sorted(data['levels'],key=lambda x:(-x['radial_stride'],x['angles_per_half_turn']),reverse=True)
    result={}
    for field in ('strain','vm'):
        result[field]=[]
        for level in ordered:
            r=level[field]
            result[field].append(dict(value=r['polished_peak'],q=r['s_model'],
                                      u0=r['u_rad'],alpha_degrees=r['alpha_deg']))
    return result


def map_fields(geom,record):
    scale=150/geom.height
    degrees=np.linspace(-45,135,241)
    hot={k:record[k] for k in ('strain','vm')}
    row0=max((r for r in hot['strain'] if abs(r['alpha_degrees']-81.67276)<.03),key=lambda r:r['value'])
    row1=max(hot['vm'],key=lambda r:r['value'])
    uhot=lambda row:(np.rad2deg(row['u0'])+45)%180-45
    u=np.deg2rad(np.unique(np.r_[degrees,uhot(row0),uhot(row1)]))
    phases=np.deg2rad([row0['alpha_degrees'],90.])
    qs=np.unique(np.r_[np.linspace(0,geom.L,390),row0['q'],row1['q']])
    rc=np.linspace(geom.R,3e-7,64)[1:]
    d=geom.L+np.array([quad(lambda x:geom.target('cap',[x])[0][0]**.5,v,geom.R)[0] for v in rc])
    length=np.r_[qs,d]*scale
    fields=[[[],[]],[[],[]]]
    for chart,mer in (('shoulder',qs),('cap',rc)):
        for q in np.array_split(mer,max(1,(len(mer)+29)//30)):
            def forms_at(alpha):
                return forms(tuple(v*scale for v in geom.jets(chart,q,u,alpha=alpha)))[:2]
            a0,b0=forms_at(0.)
            for i,alpha in enumerate(phases):
                a,b=forms_at(alpha)
                ep,vm=surface_fields(a,b,a0,b0)
                fields[i][0].append(100*np.max(abs(ep),axis=(-2,-1)))
                fields[i][1].append(np.max(vm,axis=-1))
    return np.rad2deg(u),length,np.array([[np.concatenate(v) for v in row] for row in fields]),(row0,row1)


def stress_map(geom,hotspot,out):
    record=read_hotspots(hotspot)
    u,d,Z,points=map_fields(geom,record)
    fig,axes=plt.subplots(2,2,figsize=(10.5,7.2),sharex=True,sharey=True)
    fig.subplots_adjust(top=.82,bottom=.23,left=.095,right=.96,hspace=.25,wspace=.20)
    fig.suptitle('Where the shell carries its largest face strain and stress',x=.055,y=.988,ha='left',fontsize=16,weight='bold')
    fig.text(.055,.926,'Natural shape A   |   Larger value across the two faces   |   Upper hemisphere shown; the lower hemisphere mirrors it.',
             color=MUTED,fontsize=9.7)
    scale=150/geom.height
    norms=[Normalize(0,1),Normalize(0,16)]
    labels=['Max. absolute principal strain (%)','Max. von Mises stress (MPa)']
    cs=['magma','viridis']
    for j in range(2):
        for i in range(2):
            ax=axes[i,j]
            v=Z[i,j]
            im=ax.pcolormesh(u,d,v,shading='auto',cmap=cs[j],norm=norms[j],rasterized=True)
            ax.axhline(geom.L*scale,color='white',lw=.65,ls=(0,(3,3)),alpha=.8)
            loc=np.unravel_index(np.argmax(v),v.shape)
            ax.plot(u[loc[1]],d[loc[0]],marker='o',ms=6,markerfacecolor='none',
                    markeredgecolor='white',markeredgewidth=1.25)
            title=f"α = {(points[0]['alpha_degrees'] if i==0 else 90):.2f}°"
            value=f'{v[loc]:.3f}%' if j==0 else f'{v[loc]:.2f} MPa'
            ax.set_title(f'{title}     peak {value}',fontsize=10.5,loc='left')
            ax.set_ylim(0,d[-1]);ax.set_xlim(-45,135)
            ax.set_xticks([-45,0,45,90,135])
            if i==1:ax.set_xlabel('Material angle u (degrees)')
            if j==0:ax.set_ylabel('Distance from equator (mm)')
            if i==0:
                ax.text(.01,1.14,labels[j],transform=ax.transAxes,fontsize=12,weight='bold')
        pos=axes[1,j].get_position()
        cax=fig.add_axes([pos.x0,.105,pos.width,.018])
        cb=fig.colorbar(im,cax=cax,orientation='horizontal')
        cb.set_label('Strain (%)' if j==0 else 'Stress (MPa)',fontsize=9,labelpad=1)
        cb.ax.tick_params(labelsize=8)
    fig.text(.096,.008,'White circle: peak on the mapped field. Dashed line: shoulder–cap seam. One material half-turn is shown.',
             color=MUTED,fontsize=9)
    save(fig,out,'q151_face_hotspots')


def size_wall(results,hotspot,out):
    """Use the project's screening calculation with the refined baseline extrema."""
    from screening import PARAMS,screening
    from types import SimpleNamespace
    _,summary=select_sweep(results)
    m=summary['models']['q151']
    opt=read_hotspots(hotspot)
    vals=SimpleNamespace(peak_strain=max(r['value'] for r in opt['strain']),
                         peak_vm=max(r['value'] for r in opt['vm']),
                         peak_torque=m['bending_torque_peak_Nm'],
                         energy_max=m['bending_max_J'],membrane_bound=None)
    data=screening(vals,json.loads(PARAMS.read_text()))
    rows=data['size_wall']
    heights=sorted(set(r['height_mm'] for r in rows))
    walls=sorted(set(r['thickness_mm'] for r in rows))
    lookup={(r['height_mm'],r['thickness_mm']):r for r in rows}
    eps=np.array([[lookup[h,w]['max_abs_surface_strain_central_percent'] for w in walls] for h in heights])
    fig,(ax,bx)=plt.subplots(1,2,figsize=(10.3,4.6),gridspec_kw={'width_ratios':[1.12,1]})
    fig.subplots_adjust(top=.73,bottom=.20,left=.083,right=.95,wspace=.35)
    fig.suptitle('Size and wall thickness change the bending response',x=.045,y=.99,ha='left',
                 fontsize=16,weight='bold')
    fig.text(.045,.895,'Geometrically similar q151 shells following the same prescribed phase path in material coordinates.',
             color=MUTED,fontsize=9.5)
    cmap=plt.get_cmap('YlGnBu')
    im=ax.imshow(eps,origin='upper',cmap=cmap,aspect='auto',vmin=0,vmax=1.4)
    for i,h in enumerate(heights):
        for j,w in enumerate(walls):
            row=lookup[h,w]
            txt=f'{eps[i,j]:.3f}%'
            ax.text(j,i,txt,ha='center',va='center',fontsize=10,
                    color='white' if eps[i,j]>.75 else INK,weight='bold' if eps[i,j]>1 else 'normal')
            if eps[i,j]>1:
                ax.add_patch(plt.Rectangle((j-.47,i-.47),.94,.94,fill=False,edgecolor='#f49e54',lw=2.3))
    ax.set(xticks=np.arange(len(walls)),xticklabels=walls,yticks=np.arange(len(heights)),yticklabels=heights,
           xlabel='Wall thickness (mm)',ylabel='Shell height (mm)')
    ax.set_title('Max. absolute face strain',loc='left',pad=12)
    tx=np.array(walls)
    ty=np.array([lookup[heights[0],w]['max_bending_torque_Nm'] for w in walls])
    dense=np.linspace(tx[0],tx[-1],101)
    bx.plot(dense,vals.peak_torque*(dense/.6)**3,color=BLUE,lw=2.4)
    bx.scatter(tx,ty,s=28,c=BLUE,zorder=3)
    for x,y in zip(tx,ty):
        bx.annotate(f'{y:.3f}',(x,y),xytext=(0,8),textcoords='offset points',ha='center',fontsize=9,color=INK)
    bx.set(xlabel='Wall thickness (mm)',ylabel='Peak torque (N m)',xticks=walls,xlim=(.14,.86),ylim=(0,1.20*ty.max()))
    bx.set_title('Peak bending torque',loc='left',pad=12)
    bx.grid(axis='y',alpha=.18)
    fig.text(.083,.045,'Orange outline: the evaluated face strain exceeds 1%. Torque follows the wall thickness cubed at fixed shape.',
             color=MUTED,fontsize=9)
    save(fig,out,'q151_size_wall')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',required=True,type=Path)
    p.add_argument('--results',required=True,type=Path,help='Directory containing phase CSVs, optionally in subdirectories.')
    p.add_argument('--out',type=Path,default=Path('/tmp/q151-figures'))
    p.add_argument('--hotspots',type=Path,help='Independent exact-jet extrema JSON.')
    args=p.parse_args()
    common_style()
    args.out.mkdir(exist_ok=True,parents=True)
    geo=Q151Geometry.from_cache(args.cache)
    shape(geo,args.out)
    phase_curves(args.results,args.out)
    hot=args.hotspots
    if hot is None:
        candidates=[p for root in (args.results,args.cache.parent) for p in root.rglob('*hotspot*.json')
                    if p.name in ('hotspot_fine.json','hotspot_audit.json')]
        if not candidates:
            raise FileNotFoundError('Supply --hotspots with the mechanical hotspot-audit JSON.')
        hot=min(candidates,key=lambda p:p.name!='hotspot_fine.json')
    stress_map(geo,hot,args.out)
    size_wall(args.results,hot,args.out)
