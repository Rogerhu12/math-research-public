"""Enclose the metric, true curvature, embedding and normal chords of the algebraically joined Cartesian disk."""
import argparse
from fractions import Fraction as Q
import json,math
from pathlib import Path
import numpy as np
from mpmath import iv
from regular_cap_certify import BITS,UNIT,Box,box,cheb,ceildiv,down,up,trig
from regular_cap_darboux import R,W,METRIC,digest,write
from regular_tensor_cap import polynomials,F

def convert(row,mode,axis,kind,D,*,radius=R):
    z=[[0,0] for _ in range(D+1)];R0=F(radius)
    for p,c in enumerate(row):
        if not c:continue
        if kind=='position':offset=0;factor=1
        elif kind=='radial':offset=1;factor=p/R0
        elif kind=='angular':offset=1;factor=(1 if axis==1 else -1)*mode/R0
        elif kind=='rr':offset=2;factor=p*(p-1)/R0**2
        elif kind=='rt':offset=2;factor=(1 if axis==1 else -1)*mode*(p-1)/R0**2
        else:offset=2;factor=(p-mode**2)/R0**2
        if not factor:continue
        k=p-offset;assert k>=0
        v=Q(factor)*c*UNIT;z[k]=[v.numerator//v.denominator,ceildiv(v.numerator,v.denominator)]
    raw=cheb(z);mid=np.zeros(D+1);rad=np.zeros_like(mid)
    for i,(l,h) in enumerate(raw):
        v=float(Q(l+h,2*UNIT));lo=down(float(Q(l,UNIT)));hi=up(float(Q(h,UNIT)));mid[i]=v;rad[i]=up(max(v-lo,hi-v))
    return mid,rad
class Audit:
    def __init__(self,polys,phi=4096,theta=2048,*,radius=R):
        self.radius=radius
        self.polys=polys;self.D=max(map(len,polys.values()))-1;self.M=max(k[1] for k in polys)
        self.phi=phi;self.theta=theta;self.radial=np.arange(phi//2+1);self.angular=np.arange(theta//4+1)
        c0,_=trig(phi);cc,ss=trig(theta);self.x=(Box(down(c0[self.radial,None]-4e-16),up(c0[self.radial,None]+4e-16))+1)/2
        self.cosrad=c0[np.outer(self.radial,np.arange(self.D+1))%phi];self.cc=cc;self.ss=ss;self.errors={}
    def field(self,axis,kind):
        tags=sorted(k for k in self.polys if k[0]==axis);ms=np.array([k[1] for k in tags])
        mid,rad=map(np.array,zip(*(convert(self.polys[tag],tag[1],axis,kind,self.D,radius=self.radius) for tag in tags)))
        sine=(axis==1)^(kind in ('angular','rt'))
        table=(self.ss if sine else self.cc)[np.outer(ms,self.angular)%self.theta]
        val=(self.cosrad@mid.T)@table
        # Two floating dense products; plus the fixed-point Chebyshev interval and verified trig-table errors.
        budget=up((rad.sum()+16*(self.D+len(ms)+24)*np.finfo(float).eps*np.sum(abs(mid))+1e-289)*(1+1e-10))
        self.errors[str((axis,kind))]=float(budget)
        return Box(down(val-budget),up(val+budget))
    def bound(self,v,ds,mt):
        e=(Q(22*ds,7*self.phi)**2+Q(22*mt,7*self.theta)**2)/2
        assert e<Q(1,2);ee=up(float(e));lo=v.l.min();hi=v.h.max()
        a=up(max(abs(lo),abs(hi))/down(1-ee))
        return dict(absolute=float(a),lower=float(down(lo-up(ee*a))),upper=float(up(hi+up(ee*a))),sample=[float(lo),float(hi)])
def interval(q):return iv.mpf(str(q)) if isinstance(q,int) else iv.mpf(q.as_integer_ratio()[0])/q.as_integer_ratio()[1]
def hi(q):return float(up(float(q.b)))
def lo(q):return float(down(float(q.a)))
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ['tensor','capstate','base','out']:p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--config',type=Path)
    a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True)
    if a.config:
        from regular_cap_factory import RegularDiskMetric
        spec=RegularDiskMetric.read(a.config,digest(a.config));radius,slope,metric=spec.radius,spec.slope,spec.sha256
    else:radius,slope,metric=R,W,METRIC
    polys,definition=polynomials(a.tensor,a.capstate,a.base,radius=radius,slope=slope,metric_sha=metric)
    q=Audit(polys,radius=radius)
    with np.load(a.base) as dat:align=dat['align'].tolist()
    dr=[q.field(k,'radial') for k in range(3)];dt=[q.field(k,'angular') for k in range(3)]
    x=q.x;w=slope*x*(15-10*x.sq()+3*x.sq().sq())/8;E=1+w.sq()
    a11=sum((v.sq() for v in dr),box(0))-E;a22=sum((v.sq() for v in dt),box(0))-1
    a12=sum((v*t for v,t in zip(dr,dt)),box(0))
    metrics=[q.bound(z,2*q.D,2*q.M) for z in [a11,a12,a22]]
    v=[interval(a['absolute']) for a in metrics]
    er=iv.mpf(max(hi(v[0]),hi(v[2])))+v[1]
    # Compare to the exact material Cartesian identity up to the orientation used for the two fitted axes.
    j=q.angular
    cc=Box(down(q.cc[j]-4e-16),up(q.cc[j]+4e-16));ss=Box(down(q.ss[j]-4e-16),up(q.ss[j]+4e-16))
    deviations=[dr[0]-align[0]*cc,dr[1]-align[1]*ss,dt[0]+align[0]*ss,dt[1]-align[1]*cc]
    rho=iv.sqrt(sum(interval(q.bound(u,q.D,q.M)['absolute'])**2 for u in deviations));lam=1-rho
    assert lo(lam)>0 and hi(er)<.01 and int(align[0])*int(align[1])>0
    hess=[]
    for axis in range(3):
        v=[q.bound(q.field(axis,k),q.D,q.M)['absolute'] for k in ('rr','rt','tt')]
        hess.append(v)
    K2=iv.sqrt(sum((interval(max(v[0],v[2]))+interval(v[1]))**2 for v in hess))
    zr=interval(q.bound(dr[2],q.D,q.M)['absolute']);zt=interval(q.bound(dt[2],q.D,q.M)['absolute'])
    height_derivative=iv.sqrt(zr**2+zt**2);r=interval(radius);ep=1+interval(slope)**2
    zaxis=polys[2,0][0];zaxis=iv.mpf(zaxis.numerator)/zaxis.denominator
    zmin=zaxis-r*height_derivative;zmax=zaxis+r*height_derivative;radius=r*(1+rho)
    assert lo(zmin)>0
    normal_z=lam**2/(iv.sqrt(ep)*(1+er))
    assert 0<lo(normal_z)<=1
    support=zmin*normal_z-radius*iv.sqrt(1-normal_z**2)
    ret=dict(**definition,metric_sha256=metric,tensor_sha256=digest(a.tensor),cap_state_sha256=digest(a.capstate),
             radial_degree=q.D,angular_order=q.M,phi_nodes=q.phi,theta_nodes=q.theta,metric_entries=metrics,
             continuous_relative_metric_operator_error=hi(er),all_domain_embedding_horizontal_lower=lo(lam),
             ordinary_cartesian_hessian=hi(K2),actual_principal_curvature_max=hi(K2/(1-er)),
             same_cap_normal_chord_radius=lo(lam**2/K2),unit_normal_vertical_lower=lo(normal_z),
             outward_support_lower=lo(support),global_radius_upper=hi(iv.sqrt(zmax**2+radius**2)),
             height_range=[lo(zmin),hi(zmax)],hessian_component_ceilings=hess,
             largest_trig_rounding_budget=max(q.errors.values()),
             scope='Exact full Cartesian polynomial disk and common two-jet with specified prefix tensor, not a closed family or cross-piece reach proof.')
    write(a.out/'continuous-cartesian-cap.json',ret)
    print(json.dumps(ret))
if __name__=='__main__':main()
