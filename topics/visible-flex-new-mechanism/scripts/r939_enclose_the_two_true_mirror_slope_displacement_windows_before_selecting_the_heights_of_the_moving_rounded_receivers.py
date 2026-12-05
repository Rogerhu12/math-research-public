"""Enclose the two true material mirror displacements over entire time cells before measuring a new center join."""
import argparse
import hashlib
import json
import time
from pathlib import Path

import numpy as np
from flint import arb, ctx
import r939_certify_the_height_and_normal_longitude_coordinates_and_the_ball_size_of_the_original_negative_shoulder_before_its_positive_center_bridge as native

o = native.o
src = native.source
I = native.I

def A(x,d=1):
    return arb(x)/d

def ends(x):
    return [float(x.lower()),float(x.upper())]

def convert(v,i):
    return arb(float(v.l[i])).union(arb(float(v.h[i])))

def directed_lower(defn):
    n=2**24
    ids=np.array([0,n-1],dtype=np.int64)
    modes=defn['mode'].astype(int)
    cells=src.shifted_cells(defn,6,2,23)
    W=src.Waist(32768,1536)
    ini=W.initial(ids,n)
    start=ini.mid();err=o.normup(ini-I(start))
    # The two mirror cells use just these four trigonometric rows. Avoid
    # allocating the table of every unused longitude at this precision.
    idx=(2*ids[:,None]+1)*modes[None,:]
    T=[]
    for j in range(4):
        row=[[o.arbI((arb.pi()*int(k)/(4*n)+arb.pi()*j/2).cos()) for k in line] for line in idx]
        T.append(I(np.array([[v.l for v in line] for line in row]),np.array([[v.h for v in line] for line in row])))
    for cell,rows in cells:
        om,rem=src.omega(cell,rows,n,ids,modes,T,6)
        _,_,start,err=o.construct(start,om,rem,o.arbI(cell['h']),err,6)
    X,V,_,_,U,_=o.inflate(I(start),err[...,None])
    area=o.length(o.cross(U,o.E2))
    area=I(np.maximum(area.l,o.DOWN(.999999)),area.h)
    N=-o.cross(U,o.E2)/area[...,None]
    z=o.dot(X,V);mz=o.dot(N,V)
    radius=(o.dot(X,X)-z.sq()).sqrt()
    return [(convert(radius,i),convert(z,i),convert(mz,i)) for i in range(2)]

class Prices:
    def __init__(self,n=160):
        self.n=n
        self.q=A(83,100);self.S=A(11,10)
        self.vg=(self.q.sin(),self.q.cos())
        self.u=[(self.q*A(i,n)).sin()**2 for i in range(n+1)]
    def upper(self,h,height,r):
        q=self.q;S=self.S
        s,c=self.vg
        # The integrand decreases throughout the retained meridian.
        f=[(1-h*h*ss).sqrt() for ss in self.u]
        xleft=sum(f[1:],A(0))*q/self.n
        xright=sum(f[:-1],A(0))*q/self.n
        x=S*xleft.union(xright)
        nx=h*s;m=(1-nx*nx).sqrt()
        phi=q/h;si,co=phi.sin(),phi.cos()
        return [(x-r*nx,height-S*h+S*h*c-r*m,-m),
                ((S*h-r)*si,height-S*h+(S*h-r)*co,-co)]

def positive(q,d,B,clip):
    """Largest integral of normalized slope when its derivative is bounded above."""
    v=q+B*d
    if clip is None:
        if not v<1:return None
        return ((1-q*q).sqrt()-(1-v*v).sqrt())/B
    vc=v.min(clip)
    return ((1-q*q).sqrt()-(1-vc*vc).sqrt())/B+(v-clip).max(A(0))*clip/(B*(1-clip*clip).sqrt())

def one(l,u,r,reach,c):
    yo,zo,nz=l
    # Horizontal outward normal has positive radial component on each actual mirror.
    h0=yo-r*(1-nz*nz).sqrt();z0=zo-r*nz;q0=-nz
    h1,z1,q1=u
    D=z1-z0;delta=h1-h0;B=1/(reach+r)
    if not D>0:raise ArithmeticError('Actual center height is reversed at a prescribed mirror')
    free_upper=positive(q0,D,B,None);free_negative=positive(-q1,D,B,None)
    upper=positive(q0,D,B,c)-delta
    lower=delta+positive(-q1,D,B,c)
    transition=B*D-q1+q0
    return [upper,lower,transition], [free_upper-delta if free_upper is not None else None,
                                      delta+free_negative if free_negative is not None else None,transition]

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());a.out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    spec=cfg['native']['definition'];f=a.input/'native'/spec['name']
    if len(f.read_bytes())!=spec['bytes'] or hashlib.sha256(f.read_bytes()).hexdigest()!=spec['sha256']:raise ValueError('Original hard donor differs')
    ctx.prec=152
    with np.load(f,allow_pickle=False) as z:l=directed_lower(dict(z))
    doc=dict(status='running',lower_outer=[list(map(ends,x)) for x in l],rows=[])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        (a.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    write();P=Prices();c=A(199,200);n=512
    for H0,H1,rr in cfg['mirror_height_windows']:
        r=A(rr,1000);pose=[A(H0,1000),A(H1,1000)]
        row=dict(initial_height=H0/1000,final_height=H1/1000,rolling_radius=rr/1000,all_time_cells=n)
        worst=np.full((2,3),np.inf);actual=[];witness=[]
        for j in range(n+2):
            u=A(j,n).union(A(j+1,n)) if j<n else A(j-n)
            h=A(69,100)+A(31,100)*u;H=pose[0]+(pose[1]-pose[0])*u
            top=P.upper(h,H,r)
            for i in range(2):
                sufficient,necessary=one(l[i],top[i],r,r,c)
                if j<n:
                    worst[i]=np.minimum(worst[i],[float(d.lower()) for d in sufficient])
                else:
                    actual.append(dict(time=j-n,axis=i,clipped=[ends(k) for k in sufficient]))
                    for k,d in enumerate(necessary):
                        if d is not None and d<0:witness.append(dict(time=j-n,axis=i,component=k,upper=float(d.upper())))
        row.update(clipped_window_floors=worst.tolist(),endpoints=actual,unrestricted_endpoint_exclusions=witness)
        doc['rows'].append(row);write()
    doc.update(status='complete',scope='The two actual mirror meridians only. Positive window slack is an interval scalar construction test. An upper bound below zero for the unrestricted window rules out that mirror on a height-ordered center under the specified reach.');write()

if __name__=='__main__':main()
