"""Directed upper free-belt geometry of the corrected initial spindle, in physical height and normal angle."""
from bisect import bisect_right
from fractions import Fraction as Q
from pathlib import Path
import json
import sys
import time

import numpy as np
from flint import arb,fmpq,ctx
import r939_certify_all_four_released_frozen_supports_and_the_actual_additive_area_polynomial_without_restoring_the_world as coeff
from r939_enclose_cartesian_shared_hermite_cells_in_their_actual_nonuniform_periodic_parameter import I,DOWN,UP,iv
from r939_enclose_the_entire_upper_spindle_disk_and_both_hard_gauge_and_field_clearances_of_the_corrected_initial_surface import arf,join


def q(x):
    return x if isinstance(x,Q) else Q(float(x))


def aq(q0):
    return arb(fmpq(q0.numerator,q0.denominator))


def bound(a,b=None):
    return I(DOWN(float(a)),UP(float(a if b is None else b)))


def clip(v,a,b):
    def split(row,t):
        left=[row[0]];right=[row[-1]]
        while len(row)>1:
            row=[(1-t)*x+t*y for x,y in zip(row,row[1:])]
            left.append(row[0]);right.append(row[-1])
        return left,right[::-1]
    if b<1:v=split(v,b)[0]
    if a>0:v=split(v,a/b)[1]
    return v


class Table:
    def __init__(self,knots,polys):
        self.knots=knots
        self.polys=polys
    @classmethod
    def hermite(cls,d):
        kn=list(map(Q,d['knots']))
        jets=[list(map(Q,v)) for v in d['jets']]
        return cls(kn,[coeff.cert.controls(x,y,b-a) for a,b,x,y in zip(kn,kn[1:],jets,jets[1:])])
    def span(self,a,b):
        i=bisect_right(self.knots,(a+b)/2)-1
        l,u=self.knots[i:i+2]
        if not l<=a<=b<=u:raise ValueError('A coefficient interval crosses its polynomial span')
        out=[];co=self.polys[i]
        for k in range(3):
            v=clip(co,(a-l)/(u-l),(b-l)/(u-l))
            out.append(bound(min(v),max(v)))
            co=coeff.cert.derivative(co,u-l)
        return out
    def value(self,a):
        if a==self.knots[-1]:return self.polys[-1][-1]
        i=bisect_right(self.knots,a)-1;l,u=self.knots[i:i+2]
        if a==l:return self.polys[i][0]
        return clip(self.polys[i],(a-l)/(u-l),(a-l)/(u-l))[0]


def lookup_sum(v,weights):
    """Reference subtraction also retains the exact nearly-unit sum of stored binary weights."""
    largest=int(np.argmax([p.mid() for p in weights[:-1]]))
    ref=v[largest]
    result=weights[-1]*ref
    for i in range(len(v)):
        if i!=largest:result=result+weights[i]*(v[i]-ref)
    return result


class Frozen:
    def __init__(self,data):
        t=Table.hermite(data);p=t.knots[-1]-t.knots[0]
        if t.knots[0]!=0:raise ValueError('Frozen period must begin at zero')
        scale=arf(aq(p)/(2*arb.pi()))
        self.axes=[bound(t.value(Q(0))),bound(t.value(p/4))]
        records=[]
        for i,(a,b) in enumerate(zip(t.knots,t.knots[1:])):
            v=t.polys[i];dv=coeff.cert.derivative(v,b-a)
            dd=coeff.cert.elevate(coeff.cert.derivative(dv,b-a),5)
            rho=[bound(x)+scale.sq()*bound(y) for x,y in zip(v,dd)]
            records.append((bound(min(v),max(v)),scale*bound(min(dv),max(dv)),
                            I(min(float(x.l) for x in rho),max(float(x.h) for x in rho))))
        self.values=[join([r[j] for r in records]) for j in range(3)]
        a=[2*arb.pi()*aq(k/p) for k in t.knots[:-1]]
        self.cos=join([arf(k.cos()) for k in a]);self.sin=join([arf(k.sin()) for k in a])
        self.approx=np.array([float(k/p) for k in t.knots]);self.size=len(records)
        # Each candidate arc used for the angular cone must have width strictly below pi.
        self.maxspan=max(b-a for a,b in zip(t.knots,t.knots[1:]))/p
    def read(self,x,y):
        angle=np.mod(np.arctan2(y.mid(),x.mid())/(2*np.pi),1)
        lead=np.searchsorted(self.approx,angle,side='right')-1
        for w in (2,4,8,16,32,64):
            if (2*w+1)*self.maxspan>=Q(1,2):raise ValueError('Angle cone exceeds a half turn')
            left=(lead-w)%self.size;right=(lead+w+1)%self.size
            a=self.cos[left]*y-self.sin[left]*x
            b=x*self.sin[right]-y*self.cos[right]
            ok=(a.l>0)&(b.l>0)
            if np.all(ok):
                arrival=[]
                for r in self.values:
                    ids=(lead[:,None]+np.arange(-w,w+1))%self.size
                    arrival.append(I(r.l[ids].min(axis=1),r.h[ids].max(axis=1)))
                return arrival
        raise ArithmeticError('True transformed angle is not enclosed by a verified support cone')


def trigonometry(n):
    a=[2*arb.pi()*j/n for j in range(n+1)]
    cells=[v.union(w) for v,w in zip(a,a[1:])]
    return {m:(join([arf((m*v).cos()) for v in cells]),join([arf((m*v).sin()) for v in cells])) for m in (0,1,2,4,6,8,10,12)}


def components(mer,fr,profiles,trig):
    (A,Az,Azz),(B,Bz,Bzz)=mer
    co,si=trig[1]
    def one(ax,ay,profile):
        X,Y=A*co/ax,B*si/ay
        vx,vy=Az*co/ax,Bz*si/ay
        wx,wy=-A*si/ax,B*co/ay
        zzx,zzy=Azz*co/ax,Bzz*si/ay
        ztx,zty=-Az*si/ax,Bz*co/ay
        cross_z=X*vy-Y*vx
        cross_t=(A*B)/(ax*ay)
        if isinstance(profile,Frozen):
            h,b,rho=profile.read(X,Y)
            norm=(X.sq()+Y.sq()).sqrt()
            g0=(h*X-b*Y)/norm;g1=(h*Y+b*X)/norm
            hess=rho/(norm*norm.sq())
            v=norm*h
        else:
            m00,m01,m11=profile
            gx=m00*X+m01*Y;gy=m01*X+m11*Y
            v=(m00*X.sq()+2*m01*X*Y+m11*Y.sq()).sqrt()
            g0=gx/v;g1=gy/v
            hess=(m00*m11-m01.sq())/(v*v.sq())
        return [v,g0*vx+g1*vy,g0*zzx+g1*zzy+hess*cross_z.sq(),g0*wx+g1*wy,
                g0*ztx+g1*zty+hess*cross_z*cross_t,hess*cross_t.sq()]
    out=[one(*f.axes,f) for f in fr]
    for terms in profiles:
        rr=[one(I(1),I(1),mat) for mat,scale in terms]
        out.append([sum((v[i]/scale for v,(_,scale) in zip(rr,terms)),I(0)) for i in range(6)])
    return out


def profiles(z,m):
    allterms=[]
    for i in range(9):
        p=f'profile_{i}_'
        rows=[]
        if m[p+'type']=='Rounded':
            b=I(m[p+'b']);scale=I(m[p+'scale'])
            for phi in z[p+'angles']:
                realphi=aq(q(phi));c=arf(realphi.cos());s=arf(realphi.sin())
                mat=(c.sq()+b.sq()*s.sq(),(I(1)-b.sq())*s*c,s.sq()+b.sq()*c.sq())
                rows.append((mat,scale))
        elif m[p+'type']=='SymmetricEllipses':
            for v in z[p+'matrices']:
                rows.append(((I(v[0,0]),(I(v[0,1])+I(v[1,0]))/2,I(v[1,1])),I(1)))
        else:raise ValueError('Unknown normalized section component')
        allterms.append(rows)
    return allterms


def controls(z,lo,hi):
    knots=[q(x) for x in z['normalized_knots']]
    W=[[q(v) for v in row] for row in z['normalized_weights']]
    corr=[[Q(0)]*7 for _ in range(3)]+[[q(v) for v in row] for row in z['area_shape_coeff']]+[[Q(0)]*7 for _ in range(3)]
    if len(W)!=len(corr):raise ValueError('Unequal radial basis')
    controls=[w+[sum(w)]+d for w,d in zip(W,corr)]
    unique=sorted(set(knots));polys=[]
    for a,b in zip(unique,unique[1:]):
        polys.append(coeff.spline_cell_controls(knots,controls,a,b))
    Z=[lo+(hi-lo)*x for x in unique]
    return [Table(Z,[[row[j] for row in cell] for cell in polys]) for j in range(len(controls[0]))]


def angular_corrections(trig):
    _,s2=trig[2];c4,s4=trig[4];g=s2.sq();gd=2*s4;gdd=8*c4
    out=[]
    for i in range(7):
        m=2*i;c,s=trig[m]
        out.append([g*c,gd*c-m*g*s,(g+gdd-m*m*g)*c-2*m*gd*s])
    return out


def full(mer,fr,terms,trig,weights,extra):
    H=components(mer,fr,terms,trig);count=len(H)
    lam=[[w[d] for w in weights[:count+1]] for d in range(3)]
    def mix(k,d):
        return lookup_sum([s[k] for s in H],lam[d])
    V=[mix(i,0) for i in range(6)]
    V[1]=V[1]+mix(0,1);V[2]=V[2]+2*mix(1,1)+mix(0,2);V[4]=V[4]+mix(3,1)
    c=weights[count+1:]
    if len(c)!=7:raise ValueError('Unexpected angular correction count')
    for i,(d,a) in enumerate(((0,0),(1,0),(2,0),(0,1),(1,1),(0,2))):
        V[i]=V[i]+sum((w[d]*g[a] for w,g in zip(c,extra)),I(0))
    return V


def certify(z,H,trig,theta,op):
    h,p,k,d,b,rho=H;c,s=trig[1]
    aa=(1+p.sq()).sqrt();r=I(356055)/I(1000000)
    if np.any(rho.l<=0) or np.any(h.l<=0):
        n=len(rho.l);return np.zeros(n,dtype=bool),{},None
    c1=I(1)/(aa*rho);cm=-b*c1/aa;cn=(b.sq()/rho-k)/(aa*aa.sq())
    low=I(1)-r*c1;top=I(1)+r*c1
    detlo=low*(I(1)-r*cn)-(r*cm).sq();dethi=top*(I(1)+r*cn)-(r*cm).sq()
    x=h*c-d*s;y=h*s+d*c
    nx=c/aa;ny=s/aa;nz=-p/aa
    A,off,B,C,dx,dy=[I(v) for v in theta]
    u=x-r*nx;v=y-r*ny;t=z-r*nz
    nflow=nx*(A*u+off*v-dx)+ny*(off*u+B*v-dy)+nz*C*t
    radi=h.sq()+d.sq()
    sphere=I(op['budget']);w=I(op['width'])
    gauge=((I(1)-w)/(I(1)+w)).sq()*(sphere.sq()-z.sq())-radi
    inner=I(op['radial_identity']).sq()-radi-z.sq()
    vals=dict(h=h,rho=rho,first_lower=low,first_upper=top,det_lower=detlo,det_upper=dethi,inner_flow=nflow,
              old_gauge=gauge,new_radial=inner)
    ok=np.logical_and.reduce([v.l>0 for v in vals.values()])
    return ok,{name:float(np.min(v.l)) for name,v in vals.items()},(radi+z.sq()).sqrt()


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());src,out=map(Path,sys.argv[2:4]);op=cfg['support_belt']
    start=time.perf_counter();ctx.prec=110
    doc=json.loads((src/'rational-shared-hermite-spindle-input.json').read_text())
    meta=json.loads((src/op['metadata']).read_text())
    lo,hi=q(meta['domain_lo']),q(meta['domain_hi'])
    d,fade=q(meta['normalized_d']),q(meta['normalized_fade'])
    lower=max(Q(op['low']),q(meta['released_options']['end']),lo+2*d+fade,lo+Q(1,5000))
    upper=min(Q(op['high']),hi-2*d-fade,hi-Q(1,5000))
    if lower>=upper or lower<=Q(1035,1000):raise ValueError('No upper belt free of all the lower or frozen transitions')
    with np.load(src/op['metadata'].replace('.json','.npz')) as z:
        terms=profiles(z,meta);wt=controls(z,lo,hi)
    with np.load(src/'inner-physical-flow-0-quadratic.npz') as f:theta=f['theta']
    mer=[Table.hermite(m) for m in doc['meridians']]
    frozen=[Frozen(doc[f'angular_{i}'][0]) for i in (0,1)]
    grid=sorted(set([lower,upper]+[x for T in mer+[wt[0]] for x in T.knots if lower<x<upper]))
    cells=[]
    for a,b in zip(grid,grid[1:]):
        num=max(1,int(np.ceil(float((b-a)*op['z_parts_per_unit']))))
        cells.extend((a+(b-a)*j/num,a+(b-a)*(j+1)/num) for j in range(num))
    logs=[];sectors=op['sectors'];trig=trigonometry(sectors);extra=angular_corrections(trig)
    for i,(a,b) in enumerate(cells):
        V=full([m.span(a,b) for m in mer],frozen,terms,trig,[w.span(a,b) for w in wt],extra)
        ok,mins,R=certify(bound(a,b),V,trig,theta,op)
        failed=np.flatnonzero(~ok)
        line=dict(z=[str(a),str(b)],angular_cells=sectors,passed=int(ok.sum()),minima=mins,
                  failed_cells=failed.tolist(),radius_upper=None if R is None else float(R.h.max()))
        logs.append(line)
    (out/'all-physical-belt-intervals.json').write_text(json.dumps(logs,allow_nan=False))
    passing=[v for v in logs if v['passed']==sectors];strips=[]
    for v in passing:
        if strips and strips[-1][1]==v['z'][0]:strips[-1][1]=v['z'][1]
        else:strips.append(v['z'].copy())
    result=dict(seconds=time.perf_counter()-start,height_domain=[str(lower),str(upper)],angular_cells=sectors,
                radial_intervals=len(cells),verified_boxes=sum(v['passed'] for v in logs),total_boxes=len(cells)*sectors,
                full_circle_verified_height_strips=strips,global_minima={k:min(v['minima'][k] for v in logs if k in v['minima']) for k in set().union(*(v['minima'] for v in logs))},
                upper_radius=max((v['radius_upper'] for v in logs if v['radius_upper'] is not None),default=None))
    (out/'summary.json').write_text(json.dumps(result,allow_nan=False))
    print('REGISTERED_UPPER_FREE_BELT',json.dumps(result,allow_nan=False),flush=True)

if __name__=='__main__':main()
