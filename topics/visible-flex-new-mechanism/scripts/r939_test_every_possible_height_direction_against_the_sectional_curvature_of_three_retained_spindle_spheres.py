"""Test whether convex horizontal sections are possible, allowing the height direction to rotate arbitrarily."""
from fractions import Fraction as F
from pathlib import Path
import json
import sys

from flint import arb, ctx
import numpy as np


def exact(x):
    return F.from_float(float(x))


def form(J):
    p,u,ss,su,uu=J[1:]
    n=np.cross(p,u)
    scale=np.linalg.norm(n,axis=-1)
    b=[(w*n).sum(axis=-1) for w in (ss,su,uu)]
    op=lambda x,y:x[:,:,None]*y[:,None,:]
    Q=b[0][:,None,None]*op(u,u)-b[1][:,None,None]*(op(p,u)+op(u,p))+b[2][:,None,None]*op(p,p)
    return Q/scale[:,None,None]**3


def raw_at(jets,i):
    p,u,ss,su,uu=[[exact(x) for x in row] for row in jets[1:,i]]
    n=[p[1]*u[2]-p[2]*u[1],p[2]*u[0]-p[0]*u[2],p[0]*u[1]-p[1]*u[0]]
    dot=lambda x,y:sum(a*b for a,b in zip(x,y))
    a,b,c=[dot(n,w) for w in (ss,su,uu)]
    return [[a*u[j]*u[k]-b*(p[j]*u[k]+u[j]*p[k])+c*p[j]*p[k]
             for k in range(3)] for j in range(3)]


def query(Q,J,sign,max_depth):
    max_weak=0.;cache={};proof=[];open_cells=[]
    # Homogeneous quadratic forms are even, so three positive cube faces cover all axes.
    cells=[(d,0,0,0) for d in range(3)]
    while cells:
        axis,level,i,j=cells.pop()
        widths=2./(1<<level);a0=-1+widths*i;b0=-1+widths*j
        v=np.zeros(3);m=(axis+1)%3;k=(axis+2)%3
        v[axis]=1.;v[m]=a0+widths/2;v[k]=b0+widths/2
        vm=sign*(Q@v);center=vm@v
        # This is only a fast selecting bound. The final certificate is recomputed in Fractions.
        h=widths/2
        bound=center+2*h*(abs(vm[:,m])+abs(vm[:,k]))+h**2*(abs(Q[:,m,m])+2*abs(Q[:,m,k])+abs(Q[:,k,k]))
        candidates=np.argsort(bound)[:3]
        passed=False
        for idx in candidates:
            if not bound[idx]<0:break
            idx=int(idx)
            if idx not in cache:cache[idx]=raw_at(J,idx)
            q=cache[idx];vf=list(map(exact,v));rf=exact(h)
            x=[sign*sum(row[z]*vf[z] for z in range(3)) for row in q]
            top=sum(a*b for a,b in zip(vf,x))+2*rf*(abs(x[m])+abs(x[k]))+rf**2*(abs(q[m][m])+2*abs(q[m][k])+abs(q[k][k]))
            if top<0:
                proof.append([axis,level,i,j,idx]);passed=True;break
        if passed:continue
        if level>=max_depth:
            open_cells.append([axis,level,i,j])
            max_weak=max(max_weak,float(min(center/(v@v))))
        else:
            cells.extend((axis,level+1,2*i+da,2*j+db) for da in (0,1) for db in (0,1))
    return dict(certified=not open_cells,witness_count=len(cache),domain_boxes=len(proof),undecided_count=len(open_cells),
                retained_witnesses=proof,undecided_cells=open_cells,maximum_remaining_pointwise_margin=max_weak)


def run(cfg,out):
    report=dict(scope=cfg['scope'],frames=[],endpoint={})
    def save():(out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    ctx.prec=144
    src=json.loads(Path('latest/summary.json').read_text())
    report['new_step']={k:src.get(k) for k in ['accepted','reconstruction','max_control_norm','clock','initial_displacement_identically_zero']}
    with np.load('latest/accepted-pulse.npz') as z:
        co=z['coefficients'];clock=z['clock']
    # Endpoint clock amplitudes are exactly 1, 2, 0 or 2 in the four registered programs.
    factor=[1,2,0,2][int(clock[0])]
    mx=max(sum(arb(float(q))**2 for q in v).sqrt().upper() for v in co)
    move=mx*factor
    D0=arb('7.151795023');D1=arb('8.226760757')-2*move
    report['endpoint']=dict(maximum_control_norm=str(mx),terminal_motion=str(move),initial_diameter_upper='7.151795023',
                             terminal_diameter_lower=str(D1),unmarked_displacement_lower=str((D1-D0)/2),
                             material_displacement_lower='2.288903162')
    save()
    for name in ['older','chosen','latest']:
        with np.load(f'{name}/final-six-0.npz') as z:
            times=z['times'];jdata=z['world'];s,u=z['s'],z['u']
        for t in [0.,.5,1.]:
            it=int(np.argmin(abs(times-t)));assert abs(times[it]-t)<2e-12
            J=jdata[it];Q=form(J)
            orig=[float(Q[:,2,2].min()),float(Q[:,2,2].max())]
            rec=dict(input=name,time=float(times[it]),world_vertical_range=orig,signs=[])
            for sign in (-1,1):
                rr=query(Q,J,sign,cfg['max_depth'])
                good=rr['certified']
                filename=f'{name}-{it}-{sign}.npz'
                boxes=np.asarray(rr.pop('retained_witnesses'),np.int32).reshape(-1,5)
                open_boxes=np.asarray(rr.pop('undecided_cells'),np.int32).reshape(-1,4)
                ids=np.unique(boxes[:,4]) if len(boxes) else np.empty(0,dtype=int)
                np.savez_compressed(out/filename,boxes=boxes,undecided=open_boxes,ids=ids,jets=J[:,ids],s=s[ids],u=u[ids])
                rr.update(sign=sign,file=filename);rec['signs'].append(rr)
            report['frames'].append(rec);save()
            print('HEIGHT_AXIS_TEST',json.dumps(rec),flush=True)
    print('PULSE_ENDPOINT_AND_RECOVERY',json.dumps([report['new_step'],report['endpoint']]),flush=True)


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
