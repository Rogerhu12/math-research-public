"""Move actual Cartesian controls on the component surrounding the equator.

The two fitted rotational shoulder pieces retain their original positions and
two-jets. All angular columns, including the true equatorial radius, are free
on the connected intervening meridian interval.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np

def load(name):
    sp=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
    return m

F=load('3f95_strong_waist_rich_revolution_cap')
D=load('3f95_strong_waist_r410_modal_gauss_newton')
A=D.A


class Grid(A.Grid):
    def __init__(self,base,s,physics,ns,nu,off):
        super().__init__(base.original,s,physics,ns,nu,off)
        q0=(base.cap-1.02)/s.L
        span=s.L*(1-2*q0)
        for idx,(j,t,rb,unused,E,G) in enumerate(self.records):
            data=base.original._data(j,t)
            # s.bs is the original endpoint-clamped space on [0,1].
            q=(A.qpos(s,j,t)-q0)/(1-2*q0)
            take=((q>=0)&(q<=1))[:,None]
            q=np.clip(q,0,1)
            vx,vz,ax,az=data[4],data[5],data[8],data[9]
            speed=np.hypot(vx,vz)
            ds=(vx*ax+vz*az)/speed
            rb=[s.bs(q)*take,s.bs(q,1)*(speed/span)[:,None]*take,
                (s.bs(q,2)*(speed/span)[:,None]**2+s.bs(q,1)*(ds/span)[:,None])*take]
            y=np.moveaxis(base.six(j,t,self.u,0.),0,-2)
            self.records[idx]=(j,t,rb,y,E,G)


def displacement(c,space):
    q=A.Witness.Q
    box=A.Witness.Box
    co=A.Witness.half_controls(c.reshape(space.nr,space.nu,3),space.spans,3)
    m=len(space.ks)
    ca=[box(k)*q(1,2) for k in (2,1,-1,-2,-1,1)]
    s=A.Witness.sqrtbox(box(3))*q(1,2)
    sa=[box(0),s,s,box(0),-s,-s]
    bound=q(0)
    for i in range(6):
        row=[box(1)]+[ca[k*i%6] for k in range(1,m+1)]+[sa[k*i%6] for k in range(1,m+1)]
        v=[sum(a*b for a,b in zip(row,col,strict=True)) for col in co.T]
        upper=A.Witness.sqrtbox(box(sum(max(abs(z.l),abs(z.h))**2 for z in v))).h
        bound=max(bound,upper)
    return bound


def main():
    p=argparse.ArgumentParser()
    for k in ('parent','reference','out'):p.add_argument(k,type=Path)
    p.add_argument('--cap',type=float,default=1.069);p.add_argument('--end',type=float,default=1.17)
    p.add_argument('--spans',type=int,default=64);p.add_argument('--degree',type=int,default=37)
    p.add_argument('--warm',type=Path);p.add_argument('--angles',type=int,default=59)
    p.add_argument('--steps',type=int,default=12)
    p.add_argument('--damping',type=float,default=1e-8)
    o=p.parse_args();o.out.mkdir(parents=True,exist_ok=True)
    base=F.Family(o.parent,o.reference,o.cap,o.end,[1,-1])
    if o.end>=min(base.original._data(j,np.array([t]))[0][0] for j,t in ((0,0.),(5,1.))):
        raise ValueError('the equatorial material points must coincide with the original family')
    s=A.N.Eq.space(A.N.A,base.m,o.spans,np.arange(1,o.degree+1),3)
    physics=A.N.Physical(s)
    if o.warm is None:c=np.zeros((s.nr,physics.n))
    else:
        with np.load(o.warm,allow_pickle=False) as d:
            if str(d['physical'])!=base.physical:raise ValueError('wrong physical background')
        c=A.unpack(physics,A.N.Eq.load(o.warm,s))
    parent_mat=A.Witness.compute(o.parent)
    base_mat=A.Witness.Q(parent_mat['triangle_rms_lower'])
    grids=[Grid(base,s,physics,o.spans+(16 if i==2 else 0),o.angles+3*i,off)
           for i,off in enumerate((0.,.5,.217))]
    def save(path,y):
        np.savez(path,c=physics.pack(y),spans=s.spans,ks=s.ks,eps=base.m.eps,roots=base.m.bs,
                 equator_multiplicity=3,physical=base.physical,identity=json.dumps(base.identity,sort_keys=True),
                 remap='(L*q-(cap-1.02))/(L-2*(cap-1.02))')
    save(o.out/'field.npz',c)
    A.emit('fitted-rotational-physical-start',physical=base.physical,metric=base.original.metric_id,
           unknowns=c.size,rows=[g.score(c)[0] for g in grids])
    for it in range(o.steps):
        old=[g.score(c)[0]['peak'] for g in grids]
        win=None
        for power in (2,12,32):
            op=D.System(grids,c,power,o.damping)
            dc,info=op.solve_banded()
            for alpha in (1.,.7,.45,.25,.125,.0625,.03125,.015625):
                test=c+alpha*dc
                rows=[g.score(test)[0] for g in grids]
                ratio=max(r['peak']/v for r,v in zip(rows,old))
                if ratio>=1 or min(r['support'] for r in rows)<=.370 or max(r['K'] for r in rows)>=2.70 or max(r['D'] for r in rows)>=3.70 or (win and ratio>=win[0]):continue
                mat=base_mat-2*displacement(physics.pack(test),s)
                if mat>A.Witness.Q('0.1852'):win=(ratio,test,rows,alpha,power,info,mat)
        if win is None:
            A.emit('rotational-join-no-step',step=it+1,old=old)
            break
        ratio,c,rows,alpha,power,info,mat=win
        save(o.out/'field.npz',c)
        A.emit('rotational-join-new-position',step=it+1,rows=rows,ratio=ratio,alpha=alpha,power=power,
               material_lower=str(mat),normal=info,correction=hashlib.sha256(physics.pack(c).tobytes()).hexdigest())
    A.emit('rotational-join-terminal',rows=[g.score(c)[0] for g in grids],physical=base.physical,
           correction=hashlib.sha256(physics.pack(c).tobytes()).hexdigest(),archive=F.C.sha(o.out/'field.npz'))


if __name__=='__main__':main()

