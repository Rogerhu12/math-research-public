"""Resolve the first native radial cell at its original angular knots using the exact binary Hermite data."""
import argparse
import json
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
import r939_enclose_the_actual_wide_native_biquintic_center_and_its_six_support_traces_on_every_source_cell_meeting_the_initial_bridge as native


def radial(data,span):
    # One vector coefficient at a time; all operations are in the rational field.
    A,T,K,B,V,L=data
    a=A;b=T*span;c=K*span**2/2
    z=B-a-b-c;v=V*span-b-2*c;k=L*span**2-2*c
    return (a,b,c,10*z-4*v+k/2,-15*z+7*v-k,6*z-3*v+k/2)


def poly(coeff,t,d=0):
    if d:
        return poly([j*c for j,c in enumerate(coeff) if j],t,d-1)
    v=coeff[-1]
    for a in coeff[-2::-1]:v=a+t*v
    return v


def dot(a,b):return sum(a*b)


def cross(a,b):
    return np.array([a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],dtype=object)


def inspect(w,j):
    span=Q(float(w.grid[1]))-Q(float(w.grid[0]))
    out=[]
    for b in range(3):
        rows=[np.array([Q(float(k)) for k in w.table[i,j,a,b]],dtype=object) for i in (0,1) for a in range(3)]
        out.append(radial(rows,span))
    X,U,B=out;n=cross(U[0],X[1])
    first=dot(n,6*X[3])*dot(n,B[0])
    samples=[]
    for t in (Q(1,1048576),Q(1,65536),Q(1,4096),Q(1,512),Q(1,128),Q(1,64)):
        v=poly(X,t,1);u=poly(U,t);a=poly(X,t,2);b=poly(B,t);m=poly(U,t,1);n=cross(u,v)
        det=dot(n,a)*dot(n,b)-dot(n,m)**2;K=det/dot(n,n)**2
        samples.append((t,K))
    return first,samples


def main(a,c):
    start=time.perf_counter()
    raw=native.yaw.receiver.op.prior.before.read(a.input/'native',c['native']['samples'])
    w=native.yaw.receiver.old.ports.world.Wide(raw,2)
    results=[];best=None;cols=set()
    for j in range(w.count):
        low,points=inspect(w,j)
        results.append([j,float(low),[float(v) for t,v in points]])
        if any(v>0 for _,v in points):cols.add(j)
        for t,val in points:
            if best is None or val>best[0]:best=(val,t,j)
    val,t,j=best
    fp=a.out/'exact-first-cell-nodal-signs.json';fp.write_text(json.dumps(results,separators=(',',':')))
    out=dict(seconds=time.perf_counter()-start,n=w.count,positive_initial_derivatives=sum(k[1]>0 for k in results),
             positive_material_angles=len(cols),largest=float(val),at=[j,str(t)],true_s=str(t*(Q(float(w.grid[1]))-Q(float(w.grid[0])))),
             first_derivative_range=[min(k[1] for k in results),max(k[1] for k in results)],fraction_numerator=str(val.numerator),fraction_denominator=str(val.denominator),
             nodal_K_ranges=[np.array([v[2] for v in results]).min(axis=0).tolist(),np.array([v[2] for v in results]).max(axis=0).tolist()])
    (a.out/'summary.json').write_text(json.dumps(out)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('input','out','config'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);main(a,json.loads(a.config.read_bytes()))
