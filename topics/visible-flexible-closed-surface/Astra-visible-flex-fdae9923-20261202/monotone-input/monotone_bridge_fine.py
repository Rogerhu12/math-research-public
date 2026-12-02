"""True knot insertion and angular refinement of the protected complete fixed-g2 bridge."""
import argparse
import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse import vstack
from monotone_closed import PARS,physical_spline
from monotone_fixed import FixedChart,Grid,basis,EXPECTED,digest
from monotone_refine import raise_space,system
from monotone_bridge import branch_rows
from monotone_splice import Metric,Patch,target
from monotone_active import constrained_direction


def inserted(archive,modes):
    data=np.load(archive)
    original=np.pad(data['control'],((3,3),(0,0)))
    spl=BSpline(data['knots'],original,5)
    yy=np.unique(spl.t)
    for left,right in zip(yy[:-1],yy[1:]):
        spl=spl.insert_knot((left+right)/2)
    n0=int(data['modes'])
    assert n0<=modes and np.max(abs(spl.c[:3]))==np.max(abs(spl.c[-3:]))==0
    ctrl=np.pad(spl.c[3:-3],((0,0),(0,3*(modes-n0))))
    return BSpline(spl.t,np.eye(len(spl.t)-6),5),ctrl


def grids(a,spnew):
    inp=np.load(a.start)
    m0=int(inp['modes'])
    os=len(np.unique(inp['knots']))-1
    ro,co=raise_space(a.start,os,m0)
    old=np.load(a.bridge)
    assert str(old['parent'])==digest(co) and int(old['contact'])==1
    ti,to=old['inner'],old['outer']
    sp,_=physical_spline(PARS,output=True)
    assert digest(sp.c)==EXPECTED
    chart=FixedChart(sp,768)
    metric=Metric(chart,a.metric_rows,1)
    inner,outer=[Patch(metric,sg,ro,co,m0) for sg in ('inner','outer')]
    configs=[(89,47,.41,.23),(157,71,.317,.731),(113,61,.23,.591),(173,83,.693,.389),
             (229,103,.157,.183),(293,127,.829,.637)]
    ans=[]
    curves=[]
    metricdiff=0.
    for num,conf in enumerate(configs):
        g=Grid(chart,ro,os,m0,*conf)
        dat=[]
        curve=[]
        for i,(y,(phys,_,G,hy,hu)) in enumerate(zip(g.y,g.data)):
            r,dr,ddr=[v[i] for v in g.rad]
            w,wu,wuu=g.w
            p,dp,ddp=r@co,dr@co,ddr@co
            extra=(w@p,w@dp,wu@p,w@ddp,wu@dp,wuu@p)
            pos=tuple(x+v for x,v in zip(phys,extra))
            for patch,win in ((inner,ti),(outer,to)):
                dy=patch.jets(y,g.u,win)
                if dy is not None:
                    pos=tuple(x+v for x,v in zip(pos,dy))
            E,Ep,rr,rp,rpp=metric.spline(y)
            if num>=4:
                val=target(chart,y,True)
                metricdiff=max(metricdiff,abs(E-val[0]))
                E,Ep,rr,rp,rpp=val
            dat.append((pos,E,G,hy,hu))
            curve.append(-rpp/(rr*E)+rp*Ep/(2*rr*E*E))
        g.data=dat
        g.w=basis(g.u,a.modes)
        yy=np.clip(g.y,ti[0],to[1])
        g.rad=[spnew(yy,nu=j)[:,3:-3] for j in range(3)]
        g.shape=(g.rad[0].shape[1],g.w[0].shape[-1])
        ans.append(g)
        curves.append(np.asarray(curve))
    print('two additional direct metric rows versus old tabulated E bound',metricdiff,flush=True)
    return ans,curves,ti,to


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--start',required=True)
    p.add_argument('--bridge',required=True)
    p.add_argument('--modes',type=int,default=10)
    p.add_argument('--metric-rows',type=int,default=2048)
    p.add_argument('--cap',type=float,default=7.32)
    p.add_argument('--iters',type=int,default=18)
    p.add_argument('--output',required=True)
    a=p.parse_args()
    sp,ctrl=inserted(a.bridge,a.modes)
    nrad=len(np.unique(sp.t))-1
    gs,kg,ti,to=grids(a,sp)
    for it in range(a.iters+1):
        vals=[g.evaluate(ctrl) for g in gs]
        peak=max(v[0][0] for v in vals)
        k=max(v[3] for v in vals)
        protected=[]
        for g,v in zip(gs,vals):
            norm=v[5].reshape(len(g.y),-1)
            protected.append([norm[g.y<=ti[0]].max(),norm[g.y>=to[1]].max()])
        C,b,worst=branch_rows(gs,ctrl,a.cap,kg)
        print('fine bridge',it,'N',ctrl.size,'ctrl',digest(ctrl),'six peaks',[float(v[0][0]) for v in vals],
              'curv',k,'branch',worst,'protected',np.max(protected,axis=0),'worst y,u',
              vals[int(np.argmax([v[0][0] for v in vals]))][0][1:],flush=True)
        if it==a.iters:
            break
        M,r,c=system(gs,ctrl,a.cap)
        M=vstack([M,C],format='csr')
        r=np.r_[r,b]
        c=np.r_[c,np.zeros(len(b))]
        accepted=False
        for ridge,pen in ((.006,.005),(.025,.02),(.002,.002),(.06,.05)):
            d=constrained_direction(M,r,c,None,ctrl,nrad,peak,ridge,pen)
            d*=min(1.,.0008/max(np.max(abs(d)),1e-30))
            for t in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
                trial=ctrl+t*d
                ev=[g.evaluate(trial) for g in gs]
                err=max(v[0][0] for v in ev)
                cur=max(v[3] for v in ev)
                if err>=peak*(1-1e-6) or cur>max(a.cap+.025,k-1e-5):
                    continue
                _,_,branch=branch_rows(gs,trial,a.cap,kg)
                if branch>max(worst+.01,.03):
                    continue
                ctrl=trial
                accepted=True
                print('fine accepted',ridge,pen,t,flush=True)
                break
            if accepted:
                break
        if not accepted:
            print('no admissible fine step',flush=True)
            break
    np.savez(a.output,control=ctrl,knots=sp.t,modes=a.modes,contact=1,inner=ti,outer=to,
             parent=digest(np.load(a.start)['control']))


if __name__=='__main__':
    main()
