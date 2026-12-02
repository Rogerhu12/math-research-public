"""Repair the entire bridge while preserving both material Cauchy bands and their endpoint jets."""
import argparse
import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse import csr_matrix,vstack
from monotone_closed import PARS,physical_spline
from monotone_fixed import FixedChart,Grid,basis,EXPECTED,digest
from monotone_refine import raise_space,row_state,system
from monotone_active import constrained_direction
from monotone_splice import Metric,Patch,target


def branch_rows(grids,ctrl,cap,datarad):
    values=[]
    indices=[]
    offsets=[0]
    bnds=[]
    worst=0.
    for grid,ref in zip(grids,datarad):
        for i,kg in enumerate(ref):
            if kg<=.005:
                continue
            y=grid.y[i]
            g=row_state(grid,i,ctrl)
            # All positive-K portions of this bridge belong to the negative definite
            # branch met on the outer connected band for the fixed chosen normal.
            k=g['k1']
            need=k+kg/cap
            worst=max(worst,np.max(need))
            sel=np.argsort(need)[-4:]
            R,R1,R2=(v[i] for v in grid.rad)
            rr=np.flatnonzero((R!=0)|(R1!=0)|(R2!=0))
            if len(rr)==0:
                continue
            idx=(rr[:,None]*ctrl.shape[1]+np.arange(ctrl.shape[1])).ravel()
            for j in sel:
                if need[j]<-.05:
                    continue
                kap=k[j]
                a=g['l'][j]-kap*g['v1'][j]
                b=g['m'][j]-kap*g['v2'][j]
                c=g['c'][j]-kap*g['v3'][j]
                vy,vu=(-b,a) if a*a+b*b>b*b+c*c else (-c,b)
                mag=np.sqrt(g['v1'][j]*vy**2+2*g['v2'][j]*vu*vy+g['v3'][j]*vu**2)
                if mag<1e-12:
                    continue
                vy/=mag
                vu/=mag
                xy,xu,xyy,xyu,xuu,n=[g[key][j] for key in ('xy','xu','xyy','xyu','xuu','n')]
                v=vy*xy+vu*xu
                vv=vy*vy*xyy+2*vy*vu*xyu+vu*vu*xuu
                c1,c2=vv@xy,vv@xu
                u1=(g['v3'][j]*c1-g['v2'][j]*c2)/g['det'][j]
                u2=(g['v1'][j]*c2-g['v2'][j]*c1)/g['det'][j]
                W,Wu,Wuu=[a[j] for a in grid.w]
                r0,r1,r2=[v[rr,None] for v in (R,R1,R2)]
                d=(vy**2*r2-u1*r1)*(n@W)+(2*vy*vu*r1-u2*r0)*(n@Wu)+vu**2*r0*(n@Wuu)
                d-=2*kap*(vy*r1*(v@W)+vu*r0*(v@Wu))
                values.extend(d.ravel())
                indices.extend(idx)
                offsets.append(len(values))
                bnds.append(-need[j] if need[j]<=0 else -.3*need[j])
    C=csr_matrix((values,indices,offsets),shape=(len(bnds),ctrl.size))
    return C,np.asarray(bnds),worst


def prepare(args):
    data=np.load(args.start)
    oldm=int(data['modes'])
    oldspans=len(np.unique(data['knots']))-1
    sp,_=physical_spline(PARS,output=True)
    assert digest(sp.c)==EXPECTED
    chart=FixedChart(sp,768)
    metric=Metric(chart,args.metric_rows,args.contact)
    ro,co=raise_space(args.start,oldspans,oldm)
    inner=Patch(metric,'inner',ro,co,oldm)
    outer=Patch(metric,'outer',ro,co,oldm)
    ti,to=args.inner,args.outer
    lo,hi=ti[0],to[1]
    knots=np.r_[np.full(6,lo),np.linspace(lo,hi,args.spans+1)[1:-1],np.full(6,hi)]
    spnew=BSpline(knots,np.eye(len(knots)-6),5)
    configs=[(89,47,.41,.23),(157,71,.317,.731),(113,61,.23,.591),(173,83,.693,.389)]
    grids=[]
    kg=[]
    for conf in configs:
        g=Grid(chart,ro,oldspans,oldm,*conf)
        values=[]
        kgrow=[]
        for i,(y,(raw,E,G,hy,hu)) in enumerate(zip(g.y,g.data)):
            rr,dr,ddr=[a[i] for a in g.rad]
            w,wu,wuu=g.w
            p,dp,ddp=rr@co,dr@co,ddr@co
            add=[w@p,w@dp,wu@p,w@ddp,wu@dp,wuu@p]
            pos=tuple(a+b for a,b in zip(raw,add))
            for patch,windows in ((inner,ti),(outer,to)):
                plus=patch.jets(y,g.u,windows)
                if plus is not None:
                    pos=tuple(a+b for a,b in zip(pos,plus))
            E,Ep,rv,rp,rpp=metric.spline(y)
            kgrow.append(-rpp/(rv*E)+rp*Ep/(2*rv*E*E))
            values.append((pos,E,G,hy,hu))
        g.data=values
        g.w=basis(g.u,args.modes)
        yy=np.clip(g.y,lo,hi)
        g.rad=[spnew(yy,nu=j)[:,3:-3] for j in range(3)]
        g.shape=(g.rad[0].shape[1],g.w[0].shape[-1])
        grids.append(g)
        kg.append(np.asarray(kgrow))
    return grids,kg,knots


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--start',required=True)
    p.add_argument('--spans',type=int,default=64)
    p.add_argument('--modes',type=int,default=8)
    p.add_argument('--iters',type=int,default=12)
    p.add_argument('--cap',type=float,default=7.32)
    p.add_argument('--contact',type=int,default=1)
    p.add_argument('--metric-rows',type=int,default=2048)
    p.add_argument('--inner',type=float,nargs=2,default=[.14,.39])
    p.add_argument('--outer',type=float,nargs=2,default=[.735,.88])
    p.add_argument('--output',required=True)
    a=p.parse_args()
    grids,kg,knots=prepare(a)
    ctrl=np.zeros(grids[0].shape)
    for it in range(a.iters+1):
        obs=[g.evaluate(ctrl) for g in grids]
        peak=max(z[0][0] for z in obs)
        cur=max(z[3] for z in obs)
        preserved=[(np.max(z[5].reshape(len(g.y),-1)[g.y<=a.inner[0]]),
                    np.max(z[5].reshape(len(g.y),-1)[g.y>=a.outer[1]])) for g,z in zip(grids,obs)]
        C,cb,branch=branch_rows(grids,ctrl,a.cap,kg)
        print('bridge step',it,'target',a.contact,'controls',digest(ctrl),'peaks',[float(z[0][0]) for z in obs],
              'curvature',cur,'positive-K violation',branch,'protected bands',np.max(preserved,axis=0),flush=True)
        if it==a.iters:
            break
        J,r,c=system(grids,ctrl,a.cap)
        J=vstack((J,C),format='csr')
        r=np.r_[r,cb]
        c=np.r_[c,np.zeros(len(cb))]
        ok=False
        for ridge,pen in ((.006,.005),(.025,.02),(.002,.002),(.06,.05)):
            d=constrained_direction(J,r,c,None,ctrl,a.spans,peak,ridge,pen)
            d*=min(1.,.00085/max(np.max(abs(d)),1e-30))
            for frac in (1.,.5,.25,.125,.0625,.03125,.015625):
                trial=ctrl+frac*d
                val=[g.evaluate(trial) for g in grids]
                e,k=max(z[0][0] for z in val),max(z[3] for z in val)
                if e>=peak*(1-1e-6) or k>max(cur-.00001,a.cap+.025):
                    continue
                _,_,nextbranch=branch_rows(grids,trial,a.cap,kg)
                if nextbranch>max(branch+.015,.035):
                    continue
                print('accepted bridge signed step',ridge,pen,frac,flush=True)
                ctrl=trial
                ok=True
                break
            if ok:
                break
        if not ok:
            print('no accepted bridge step',flush=True)
            break
    np.savez(a.output,control=ctrl,knots=knots,modes=a.modes,contact=a.contact,
             inner=a.inner,outer=a.outer,parent=digest(np.load(a.start)['control']))


if __name__=='__main__':
    main()
