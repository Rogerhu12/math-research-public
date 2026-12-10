"""Scaled drawing of the H150, 0.6 mm yaw-only waist with two fixed tangent pads."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import csv
import io
import json
import os

import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Circle
import numpy as np

HERE=Path(__file__).resolve()
ROOT=HERE.parents[1]


def require(ok,message):
    if not ok:raise ValueError(message)


def signed(pair):
    data=(ROOT/pair[0]).read_bytes()
    require(sha256(data).hexdigest()==pair[1],'Changed drawing input')
    return data.decode()


def run(a):
    ref=[a.plan.resolve().relative_to(ROOT).as_posix(),a.plan_sha256]
    p=json.loads(signed(ref))
    require(p['entry']==[HERE.relative_to(ROOT).as_posix(),sha256(HERE.read_bytes()).hexdigest()]
            and p['case']==os.environ['CASE'],'Different figure')
    geom=json.loads(signed(p['tensor']))
    stats=json.loads(signed(p['results']))
    table=csv.DictReader(io.StringIO(signed(p['positions'])))
    pts={float(r['theta_deg']):r for r in table if float(r['h_mm'])==.6}
    profiles=[v for v in stats['profiles'] if v['h']==.6]
    require(len(profiles)==1 and geom['ready'] and len(pts)==21,'Different waist series')
    row=profiles[0]
    L=150/geom['height']
    n=np.asarray(geom['n'])
    c=np.asarray(geom['c'])
    b=row['C']
    ink='#162e40'
    muted='#4d6572'
    jade='#007970'
    coral='#c74421'
    sand='#f8dcbd'
    light='#d9e4ea'
    blue='#295f9c'

    def skin(theta,t,tx,ty):
        ang=(np.asarray(t)[...,None]-np.deg2rad(theta))*n
        h=L*(1+np.cos(ang)@c)+.3
        d=-L*(np.sin(ang)@(c*n))
        return tx+h*np.cos(t)-d*np.sin(t),ty+h*np.sin(t)+d*np.cos(t)

    mpl.rcParams.update({'font.family':'DejaVu Sans','text.color':ink,'axes.labelcolor':ink,
                         'xtick.color':muted,'ytick.color':muted,'font.size':10})
    fig=plt.figure(figsize=(11.4,6.95),facecolor='white')
    fig.text(.049,.942,'Two pads can stay tangent while the shell slides sideways',
             fontsize=17,weight='bold')
    fig.text(.05,.898,'H150   /   0.6 mm     •     Free lateral motion     •     Rigid A, no preload, no friction',
             color=muted,fontsize=11)
    normal_grid=np.linspace(0,2*np.pi,801)
    errors=[]
    for col,theta in enumerate((0,45,90)):
        left=.036+.319*col
        ax=fig.add_axes([left,.405,.298,.433])
        ax.set(aspect='equal',xlim=(-101,84),ylim=(-89,85))
        ax.axis('off')
        r=pts[theta]
        tx,ty=float(r['tx_mm']),float(r['ty_mm'])
        ax.text(.5,1.005,'%d°'%theta,ha='center',transform=ax.transAxes,fontsize=13,weight='bold')
        X,Y=skin(theta,normal_grid,tx,ty)
        require(X.min()>-101 and X.max()<84 and Y.min()>-89 and Y.max()<85,'Clipped shell')
        ax.fill(X,Y,fc='#e6f4f0',ec=jade,lw=1.9)
        ax.plot([0,0],[-82,82],ls=(0,(3,3)),lw=1,color='#a8b7c2')
        ax.plot(0,0,'+',ms=11,color=ink,mew=1.8,zorder=5)
        if theta:
            ax.plot([0,tx],[0,ty],color=blue,lw=1.8)
        ax.plot(tx,ty,'o',ms=6,color=blue,zorder=6)
        for side,key in [(1,'normal_plus_deg'),(-1,'normal_minus_deg')]:
            t=np.deg2rad(float(r[key]))
            x,y=skin(theta,t,tx,ty)
            errors.append(float(np.hypot(x+10*np.cos(t),y+10*np.sin(t)-side*b)))
            ax.add_patch(Circle((0,side*b),10,fc=sand,ec='#955a28',lw=1.1,zorder=3))
            ax.plot([0,x],[side*b,y],color='#955a28',lw=.9,zorder=4)
            ax.plot(x,y,'o',ms=6,color=coral,mec='white',mew=.7,zorder=6)
        ax.text(.5,-.056,'Offset  (%+.2f, %+.2f) mm'%(tx,ty),fontsize=10,ha='center',
                transform=ax.transAxes)
    require(max(errors)<2.e-6,'Displaced tangent after rounding')
    fig.legend(handles=[
        Line2D([],[],color=jade,lw=2,label='Outer skin'),
        Line2D([],[],ls='',color='#955a28',marker='o',mfc=sand,ms=9,label='Fixed pad'),
        Line2D([],[],ls='',color=coral,marker='o',label='Tangency'),
        Line2D([],[],ls='',color=ink,marker='+',mew=1.6,ms=9,label='Initial axis'),
        Line2D([],[],ls='',color=blue,marker='o',label='Shell centre')],
        loc='center',bbox_to_anchor=(.5,.328),ncol=5,frameon=False,handletextpad=.6)
    ax=fig.add_axes([.09,.089,.83,.188])
    ax.spines[['top','left','right']].set_visible(False)
    ax.spines['bottom'].set_color(light)
    deg=np.array(sorted(pts))
    delta=np.array([float(pts[v]['offset_mm']) for v in deg])
    x=np.r_[deg,180-deg[-2::-1]]
    y=np.r_[delta,delta[-2::-1]]
    ax.set(xlim=(-1,181),ylim=(0,46),xticks=np.arange(0,181,30),yticks=[0,10,20,30,40])
    ax.tick_params(length=0,pad=5)
    ax.grid(axis='y',color=light,lw=.8)
    ax.plot(x,y,color=blue,lw=1.6,marker='.',markersize=4)
    ax.set_ylabel('Offset (mm)',labelpad=8)
    ax.set_xlabel('End rotation (degrees)    /    Repeats every 180°; unloading can retrace the path',labelpad=7)
    peak=row['peaks'][-1]
    for u in (peak['peak_angle'],180-peak['peak_angle']):
        ax.scatter(u,peak['peak_mm'],s=26,color=coral,zorder=5)
    ax.text(90,21,'%.2f mm  /  sampled maximum'%peak['peak_mm'],
            color=ink,ha='center',weight='bold',fontsize=11)
    ax.text(90,10,'Both contacts carry zero force',color=muted,ha='center',fontsize=10)
    a.out.mkdir(exist_ok=True,parents=True)
    png=a.out/'q151_H060_yaw_only_two_contacts.png'
    fig.savefig(png,dpi=145,facecolor='white',metadata={'Software':'q151 mechanics'})
    plt.close(fig)
    require(png.stat().st_size<500000,'Unexpected image size')
    note=dict(plan=ref,source=os.environ['GITHUB_SHA'],run=os.environ['GITHUB_RUN_ID'],
              script=p['entry'],file=png.name,sha256=sha256(png.read_bytes()).hexdigest(),
              bytes=png.stat().st_size,rounded_table_reconstructed_centre_error_mm=max(errors))
    (a.out/'H060_yaw_figure_check.json').write_text(json.dumps(note,indent=2)+'\n')


if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    for k in ('plan','out'):
        parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
