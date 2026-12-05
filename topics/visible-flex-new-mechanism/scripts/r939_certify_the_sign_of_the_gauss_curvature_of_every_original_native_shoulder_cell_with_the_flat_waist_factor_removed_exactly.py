"""Directed sign of the intrinsic curvature on the finite native shoulder and an exact treatment of its flat edge."""
import argparse
import json
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
from flint import ctx
import r939_enclose_the_actual_wide_native_biquintic_center_and_its_six_support_traces_on_every_source_cell_meeting_the_initial_bridge as native

I=native.I
interval=native.ar


def derivative(a,axis,span):
    if axis==0:return (len(a.l)-1)*(a[1:]-a[:-1])/span
    return (a.l.shape[1]-1)*(a[:,1:]-a[:,:-1])/span


def data(w,i,j):
    c,ref,ds,du=native.controls2(w,i,j)
    t=derivative(c,0,ds);u=derivative(c,1,du)
    a=derivative(t,0,ds);m=derivative(t,1,du);b=derivative(u,1,du)
    # On s=0 both second radial and mixed derivative polynomials vanish
    # identically by their entire angular Hermite entries, not merely at 960 samples.
    if i==0:
        if np.any(w.table[0,j,2]) or np.any(w.table[0,(j+1)%w.count,2]):
            raise ArithmeticError('The certified straight collar lacks its zero radial acceleration')
        for j0 in (j,(j+1)%w.count):
            if np.any(w.table[0,j0,1,1:]) or np.any(w.table[0,j0,1,0]!=np.array([0.,0.,1.])):
                raise ArithmeticError('The true initial radial tangent is not the constant vertical vector')
        # A degree-m Bernstein polynomial with zero 0th control factors as t
        # times degree m-1 with controls m/(k+1)*b[k+1].
        def divide(v):
            deg=v.l.shape[0]-1
            return native.stack([v[k+1]*deg/(k+1) for k in range(deg)])
        a,m=divide(a),divide(m)
    return (t,u,a,m,b)


def check(fields,first,lo,hi):
    t,u,a,m,b=map(native.hull,fields)
    n=interval.cross(u,t);nn=interval.dot(n,n)
    L=interval.dot(n,a);M=interval.dot(n,m);N=interval.dot(n,b)
    mult=I(float(lo),float(hi)) if first else I(1.)
    gap=L*N-mult*M.sq()
    return gap,N,nn


def calc(a,c):
    ctx.prec=128;start=time.perf_counter()
    raw=native.yaw.receiver.op.prior.before.read(a.input/'native',c['native']['samples'])
    w=native.yaw.receiver.old.ports.world.Wide(raw,2)
    mass=Fraction(0);n=23*w.count
    out=dict(rows=[],unresolved=[],total_cells=n)
    def save():
        out['seconds']=time.perf_counter()-start;out['coverage']=str(mass/n)
        (a.out/'summary.json').write_text(json.dumps(out,allow_nan=False)+'\n')
    for i in range(23):
        stat=dict(ring=i,accepted=0,unresolved=0,largest_scaled_negative=None,min_abs_angular_numerator=None,min_area_squared=None,unresolved_area='0')
        lost=Fraction(0)
        for j0 in range(0,w.count,48):
            j=np.arange(j0,min(w.count,j0+48));d=data(w,i,j)
            pending=[(d,j,Fraction(0),Fraction(1),Fraction(0),Fraction(1))]
            for depth in range(13):
                fresh=[]
                for fields,js,l,h,v,z in pending:
                    gap,N,area=check(fields,i==0,l,h)
                    # Need nonzero angular second form as well as negative K on s>0.
                    absN=np.maximum(N.l,-N.h)
                    ok=(gap.h<0)&(absN>0)&(area.l>0)
                    measure=(h-l)*(z-v)
                    if ok.any():
                        mass+=int(ok.sum())*measure;stat['accepted']+=int(ok.sum())
                        for key,val,fn in (('largest_scaled_negative',float(gap.h[ok].max()),max),('min_abs_angular_numerator',float(absN[ok].min()),min),
                                            ('min_area_squared',float(area.l[ok].min()),min)):
                            stat[key]=val if stat[key] is None else fn(stat[key],val)
                    if ok.all():continue
                    f=tuple(vv[:,:,~ok] for vv in fields);jj=js[~ok]
                    if depth==12:
                        lost+=len(jj)*measure;stat['unresolved']+=len(jj)
                        out['unresolved'].extend([i,int(ji),str(l),str(h),str(v),str(z),float(ga),float(al)] for ji,ga,al in zip(jj,gap.h[~ok],absN[~ok]))
                    elif depth%2==0:
                        x,y=zip(*(native.halfway(s) for s in f));mid=(l+h)/2
                        fresh.extend([(x,jj,l,mid,v,z),(y,jj,mid,h,v,z)])
                    else:
                        x,y=zip(*(native.split_angular(s) for s in f));mid=(v+z)/2
                        fresh.extend([(x,jj,l,h,v,mid),(y,jj,l,h,mid,z)])
                pending=fresh
                if not pending:break
        stat['unresolved_area']=str(lost);out['rows'].append(stat);save()
    out['complete']=mass==n
    # Store full unresolved boxes in a separate replay member.
    unresolved=out.pop('unresolved');(a.out/'unresolved.json').write_text(json.dumps(unresolved,separators=(',',':')))
    out['unresolved_count']=len(unresolved);out['unresolved_first']=unresolved[:3];save()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('input','out','config'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);calc(a,json.loads(a.config.read_bytes()))
