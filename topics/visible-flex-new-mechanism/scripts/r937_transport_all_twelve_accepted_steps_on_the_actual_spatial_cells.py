"""Transport the actual twelve-step controls over the complete radial and angular domain."""
import argparse,hashlib,io,json,zipfile
from bisect import bisect_right
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import numpy as np
from r937_transfer_the_swept_geometric_margins_to_seven_accepted_steps import (
    checked,member,clock,vec,dot,sqrt_bounds)
from r937_prove_the_actual_held_waist_motion_against_every_opposite_material_point import prove

SIX='2e5b0b8ff7011d2588955a897c6767a7e070f0afcf0cdc20ddc75fdc52fc06fd'
SEVEN='6492a5f556c5dc3f9d2fafd1e78f0d1cfedefe6a2760c75ff77408bf5a631c53'
TWELVE='e25fb525b97e5b637d3c245fc03b7b2f09c9302fb766dbe3f8aa5ca9e9b329c8'
ENDPOINT='86056717dbf2649926132f7dc0b0620946dc6988f8ae160346b3daf5213e3987'


def read_levels(path):
    with checked(path,TWELVE) as z:
        sr=member(z,'summary.json')
        if hashlib.sha256(sr).hexdigest()!=ENDPOINT:raise ValueError('different five-step endpoint')
        h=json.loads(sr);levels=h['levels'];out=[]
        if not h['complete'] or h.get('error') or len(levels)!=2:raise ValueError('incomplete global shape')
        for block,want in zip(levels,((12,18,2),(18,26,3)),strict=True):
            n,m,k=want;chosen=[a['selected'] for a in block['steps'] if a['selected'] is not None]
            if tuple(block['level'])!=want or len(chosen)!=k:raise ValueError('missing a real accepted spatial correction')
            raw=member(z,f'current-{n}-{m}.npz')
            with np.load(io.BytesIO(raw),allow_pickle=False) as f:
                data={s:f[s].copy() for s in f.files}
            if int(data['angular_count'])!=m:raise ValueError('different angular count')
            out.append((data,dict(level=want,chosen=chosen,member_sha256=hashlib.sha256(raw).hexdigest())))
        return out


def cast(v):return Q.from_float(float(v))


class Controls:
    def __init__(self,state):
        self.x=vec(state['nodes']);self.k=vec(state['knots']);self.n=int(state['angular_count'])
        count,lower=clock(state['nodes'],state['speed_hermite'],state['knots'])
        p=state['q']
        if p.shape!=(count*self.n,3) or not np.isfinite(p).all():raise ValueError('malformed complete spline field')
        self.q=[[vec(v) for v in z] for z in p.reshape(count,self.n,3)]
        self.minimum_speed=lower;co=[vec(row) for row in state['speed_hermite']]
        y=list(co[3]);yp=list(co[2]);h=self.x[-1]-self.x[-2]
        y.append(((co[0][-1]*h+co[1][-1])*h+co[2][-1])*h+co[3][-1])
        yp.append((3*co[0][-1]*h+2*co[1][-1])*h+co[2][-1])
        self.mass=[Q(0)];self.bern=[]
        for i,(a,b) in enumerate(zip(self.x[:-1],self.x[1:],strict=True)):
            h=b-a;speed=[y[i],y[i]+h*yp[i]/3,y[i+1]-h*yp[i+1]/3,y[i+1]]
            prim=[self.mass[-1]]
            for v in speed:prim.append(prim[-1]+h*v/4)
            self.bern.append(prim);self.mass.append(prim[-1])

    @lru_cache(None)
    def coord(self,t):
        if t<=self.x[0]:return Q(0)
        if t>=self.x[-1]:return Q(1)
        j=bisect_right(self.x,t)-1;u=(t-self.x[j])/(self.x[j+1]-self.x[j])
        p=self.bern[j]
        while len(p)>1:p=[(1-u)*v+u*w for v,w in zip(p[:-1],p[1:],strict=True)]
        return p[0]/self.mass[-1]

    @lru_cache(None)
    def radial(self,x):
        k=self.k;last=len(k)-5
        @lru_cache(None)
        def b(i,d):
            if d==0:return Q(int(k[i]<=x<k[i+1] or (x==1 and i==last)))
            z=Q(0)
            if k[i+d]>k[i]:z+=(x-k[i])/(k[i+d]-k[i])*b(i,d-1)
            if k[i+d+1]>k[i+1]:z+=(k[i+d+1]-x)/(k[i+d+1]-k[i+1])*b(i+1,d-1)
            return z
        val={};der={}
        for i in range(3,last-2):
            val[i-3]=b(i,3)
            der[i-3]=3*(b(i,2)/(k[i+3]-k[i])-b(i+1,2)/(k[i+4]-k[i+1]))
        return val,der

    @lru_cache(None)
    def azimuth(self,p):
        z=p*self.n;vals={};ders={}
        for j in range(self.n):
            u=(z-j+Q(self.n,2))%self.n-Q(self.n,2);a=abs(u);s=int(u>0)-int(u<0)
            if a<=1:v=Q(2,3)-a*a+a**3/2;d=s*(-2*a+3*a*a/2)
            elif a<2:v=(2-a)**3/6;d=-s*(2-a)**2/2
            else:v=d=Q(0)
            vals[j]=v;ders[j]=self.n*d
        return vals,ders

    @staticmethod
    def weights(edges,f):
        z=[]
        for a,b in zip(edges[:-1],edges[1:],strict=True):
            v,d=f(a);w,e=f(b);t=(b-a)/3
            for row in (v,{i:v[i]+t*d[i] for i in v},{i:w[i]-t*e[i] for i in w},w):
                z.append(tuple((i,y) for i,y in row.items() if y))
        return tuple(dict.fromkeys(z))

    @lru_cache(None)
    def radial_controls(self,a,b):
        v,w=self.coord(a),self.coord(b)
        if w<=v:return []
        den=2**64;l=Q((v*den).__floor__(),den);r=Q((w*den).__ceil__(),den)
        weights=self.weights(sorted({l,r}|{j for j in self.k if l<j<r}),self.radial)
        return [tuple(tuple(sum((c*self.q[i][j][d] for i,c in ray),Q(0)) for d in range(3))
                      for j in range(self.n)) for ray in weights]

    @lru_cache(None)
    def angle_weights(self,p,v):
        return self.weights(sorted({p,v}|{Q(i,self.n) for i in range(1,self.n) if p<Q(i,self.n)<v}),self.azimuth)

    def bound(self,a,b,p,v):
        z=Q(0)
        for r in self.radial_controls(a,b):
            for w in self.angle_weights(p,v):
                x=tuple(sum((c*r[j][d] for j,c in w),Q(0)) for d in range(3))
                z=max(z,dot(x,x))
        return sqrt_bounds(z)[1]


def main():
    ap=argparse.ArgumentParser()
    for arg in ('six','seven','twelve','out'):ap.add_argument(arg,type=Path)
    a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    with checked(a.six,SIX) as f:
        old=json.loads(member(f,'summary.json'));data=member(f,'spatial-cells.json')
        if hashlib.sha256(data).hexdigest()!=old['spatial-cells_sha256'] or old['cell_count']!=2592:raise ValueError('different certified six-step table')
        cells=json.loads(data)
    with checked(a.seven,SEVEN) as f:s=json.loads(member(f,'summary.json'))
    if not all(s[x] for x in ('held_macro','all_time_both_orders_both_signs_mixed','grip_diameter_gate')):raise ValueError('missing seventh geometry')
    e7=Q(s['seventh_uniform_displacement_upper'])
    stages=read_levels(a.twelve);fields=[Controls(z) for z,_ in stages]
    slabs={};rows=[];dmax=Q(0);sep=None
    for row in cells:
        l,r,p,v=map(Q,row['cell']);debit=sum((z.bound(l,r,p,v) for z in fields),Q(0))
        dmax=max(dmax,debit)
        extra=Q(row['displacement_upper'])+e7+debit
        slabs[l,r]=max(slabs.get((l,r),Q(0)),extra)
        separation=sqrt_bounds(Q(row['corrected_core_to_entire_static_squared_lower']))[0]-e7-debit
        sep=separation if sep is None else min(sep,separation)
        rows.append([row['cell'],str(debit),str(separation)])
    oldD=Q(s['whole_motion_diameter_upper'])
    proof=prove(dict(whole_motion_diameter_upper=str(oldD+2*dmax),full_mixed_both_signs_both_orders_all_times=False),
                [(l,r,d) for (l,r),d in sorted(slabs.items())],4)
    D=Q(proof['whole_motion_diameter_upper']);r=3*D/100
    held=max(Q(proof['held_lower']),Q(s['held_displacement_lower'])-dmax)
    raw=json.dumps(rows,separators=(',',':')).encode();(a.out/'spatial-cells.json').write_bytes(raw)
    result=dict(previous_run='46335265441',source_steps=12,stages=[v for _,v in stages],cells=len(rows),
       cells_sha256=hashlib.sha256(raw).hexdigest(),increment_upper=str(dmax),diameter_upper=str(D),
       radius_upper=str(r),held_lower=str(held),held_excess=str(held-3*D/10),mixed_distance=str(sep),
       mixed_slack=str(sep-2*r),complete_mixed_all_times=bool(sep>2*r and Q(86,10)*r<1 and 2*r<Q(9,10)),
       complete_held_macro=held>3*D/10,grip_diameter_gate=Q(61,100)>D/5,
       whole_metric_verified=False,moving_to_moving_rolling_verified=False)
    (a.out/'summary.json').write_text(json.dumps(result,separators=(',',':'))+'\n');print(json.dumps(result),flush=True)


if __name__=='__main__':main()
