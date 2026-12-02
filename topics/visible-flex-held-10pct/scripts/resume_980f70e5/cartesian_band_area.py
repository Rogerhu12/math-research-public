"""Enclose both tangents and support of the exact mean-registered band over every material angle."""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
import numpy as np

from cartesian_band_domain import sha,read,up,low,sqrt_up
from cartesian_rim_registration import field_data,number,mag,vmax,table,cosine,polar_shoulder,iv


class Dual:
    def __init__(self,value,angle=None):self.v=value;self.t=iv.exact(0.) if angle is None else angle
    def __add__(self,b):
        b=asdual(b);return Dual(iv.add(self.v,b.v),iv.add(self.t,b.t))
    __radd__=__add__
    def __neg__(self):return Dual(iv.neg(self.v),iv.neg(self.t))
    def __sub__(self,b):return self+-asdual(b)
    def __rsub__(self,b):return asdual(b)+-self
    def __mul__(self,b):
        b=asdual(b);return Dual(iv.mul(self.v,b.v),iv.add(iv.mul(self.v,b.t),iv.mul(self.t,b.v)))
    __rmul__=__mul__
    def __truediv__(self,b):
        b=asdual(b);v=iv.div(self.v,b.v);return Dual(v,iv.div(iv.sub(self.t,iv.mul(v,b.t)),b.v))
    def sqrt(self):
        v=iv.sqrt(self.v);return Dual(v,iv.div(self.t,iv.scale(v,2.)))


def asdual(q):return q if isinstance(q,Dual) else Dual(number(Q(q)))
def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True))
def cross(a,b):return [a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3)]
def diff(a,b):return [x-y for x,y in zip(a,b,strict=True)]
def add(a,b):return [x+y for x,y in zip(a,b,strict=True)]
def mul(a,k):return [x*k for x in a]
def div(a,k):return [x/k for x in a]
def tangent_derivative(V,A):
    n=dot(V,V).sqrt();u=div(V,n)
    return n,u,div(diff(A,mul(u,dot(A,u))),n)


def source_support(knots,jets,odd,even,n):
    cs,ss=iv.trig_intervals(odd,n);ce,se=iv.trig_intervals(even,n)
    m=len(odd);iz=2*m;cuts=(slice(0,m),slice(m,iz),slice(iz,None))
    const=iv.exact(np.ones((1,n)));z0=tuple(np.concatenate((x,y)) for x,y in zip(const,ce))
    zy=iv.scale(se,-even[:,None]);z1=tuple(np.concatenate((x,y)) for x,y in zip(iv.exact(np.zeros((1,n))),zy))
    trig=((cs,ss,z0),(iv.scale(ss,-odd[:,None]),iv.scale(cs,odd[:,None]),z1))
    floor=None;area_floor=None
    for i in range(0,len(knots)-1,16):
        sl=slice(i,min(i+17,len(knots)));co=[]
        for k in (0,1):
            cc=iv.hermite_bernstein(knots[sl],jets[:,:,sl],k)
            co.append((cc[0].min(axis=0),cc[1].max(axis=0)))
        def field(i,j):
            v=co[i];return iv.stack([iv.linear_field((v[0][k],v[1][k]),b) for k,b in zip(cuts,trig[j])],-1)
        X=field(0,0);Xs=field(1,0);Xt=field(0,1);normal=iv.cross(Xt,Xs)
        area=iv.sqrt(iv.norm2(normal));actual=iv.div(iv.dot(X,normal),area)
        v=Q(float(np.min(actual[0])));w=Q(float(np.min(area[0])))
        floor=v if floor is None else min(floor,v);area_floor=w if area_floor is None else min(area_floor,w)
    return floor,area_floor


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ('field','geometry','tensor','domain','positions','registration','params','shoulder-summary','placed','out'):ap.add_argument('--'+name,type=Path,required=True)
    ap.add_argument('--boxes',type=int,default=1024);a=ap.parse_args()
    domain=read(a.domain);reg=read(a.registration);pos=read(a.positions);par=read(a.params);sh=read(a.shoulder_summary);placed=read(a.placed)
    assert domain['registration']==sha(a.registration)==pos['registration']==placed['registration']
    assert domain['position']==sha(a.positions) and domain['summary']==sha(a.shoulder_summary) and domain['parameters_sha256']==sha(a.params)
    assert sha(a.field)==par['field']==reg['field'] and sha(a.geometry)==reg['geometry']
    assert sha(a.tensor)==domain['tensor']==par['tensor']==reg['tensor']==sh['tensor']==placed['tensor']
    f,_,_,r,jets,means,hsha=field_data(a.field,a.geometry);assert hsha==reg['physical_height_jets']
    R=Q(r[-1]);W=Q(f['W'].item());E=1+W*W;n=a.boxes;vals=table(n)
    with np.load(a.tensor) as z:
        alljet=z['jets'][:,:,-par['spans']-1:];sj=alljet[:,:,-1];odd=z['odd'];even=z['even'];knots=z['knots'][-par['spans']-1:]
        rs=Q(z['radius_jets'][1,0,-1]);assert z['radius_jets'][2,0,-1]==0
    h=[list(map(Q,x[-1])) for x in jets];mn=[Q(0),W+Q(means[0][-1]),Q(means[1][-1])];freq=[0,*even]
    def hdu(i,j):
        coeff=[number(v) for v in [mn[i],*h[i]]]
        return Dual(cosine(coeff,freq,j,vals),cosine(coeff,freq,j+1,vals))
    p,q,pr,pt=hdu(1,0),hdu(0,1),hdu(2,0),hdu(1,1)
    A=(E-p*p).sqrt();br0=-(p*q)/A
    c=(R**2-q*q-br0*br0).sqrt();ar=-(p*pr)/A
    br=-(pr*q+p*pt+br0*ar)/A;cr=(R-q*pt-br0*br)/c
    wr=-(q*pr*E)/(A*A*A*c)
    wt=(cr+br0*wr)/A
    def shoulder(i):
        vv=polar_shoulder(sj,odd,i,0,number(Q(1)),vals)
        tt=polar_shoulder(sj,odd,i,1,number(Q(1)),vals)
        kz=[number(Q(x)) for x in sj[i,2*len(odd):]]
        return [Dual(v,t) for v,t in zip(vv,tt,strict=True)]+[Dual(cosine(kz,freq,0,vals),cosine(kz,freq,1,vals))]
    T=shoulder(1);D=shoulder(2)
    # Work in the common polar basis but store components of the global Cartesian derivative in the Dual.
    ang=Q(pos['relative_frame_angle_upper']);su=mag((T[0].v,T[1].v))
    ux,uy=[iv.neg(iv.div(t.v,su)) for t in T[:2]]
    co=(number(1-ang**2/2)[0],1.);si=(-up(ang),up(ang))
    ex=iv.sub(iv.mul(ux,co),iv.mul(uy,si));ey=iv.add(iv.mul(ux,si),iv.mul(uy,co))
    ch=reg['cartan_rim_errors']['chi'];wta=iv.add(wt.v,(-ch,ch))
    ex,ey=Dual(ex,iv.neg(iv.mul(ey,wta))),Dual(ey,iv.mul(ex,wta))
    V=mul([A*ex,A*ey,-p],rs);Ac=mul([ar*ex-A*wr*ey,ar*ey+A*wr*ex,-pr],rs**2)
    a0,u,du=tangent_derivative(T,D);a1,v,dv=tangent_derivative(V,Ac)
    den=1+dot(u,v);qe=div(cross(u,v),den)
    qd=div(diff(add(cross(du,v),cross(u,dv)),mul(qe,dot(du,v)+dot(u,dv))),den)
    lam=a1/a0
    ld=lam*(dot(V,Ac)/(a1*a1)-dot(T,D)/(a0*a0))
    getnorm=lambda vec:Q(vmax(mag(tuple(x.t for x in vec))))
    qet,qdt=getnorm(qe),getnorm(qd);lt,ldt=Q(vmax(lam.t)),Q(vmax(ld.t))
    coeff=[sum(abs(Q(float.fromhex(row[i])))*row[0] for row in par['coefficients_hex']) for i in (1,2,3)]
    ps=list(map(Q,domain['coefficient_l1_upper']));w=Q(domain['material_width'])
    qt=qet+Q(4,27)*w*qdt+(sum(coeff)+ps[0]+ps[1])/16
    lamt=lt+Q(4,27)*w*ldt
    M=Q(domain['shoulder_speed_bounds'][1]);de=Q(domain['relative_speed_factor_change_upper']);qm=Q(domain['full_half_angle_upper'])
    freq=np.r_[odd,odd,0,even];mixed=Q(0)
    for start in range(0,len(knots)-1,32):
        sl=slice(start,min(start+33,len(knots)))
        b=iv.hermite_bernstein(knots[sl],alljet[:,:,sl],1)
        # The norm of a trigonometric-vector derivative is at most the sum of its coefficient magnitudes.
        upper=np.max(np.maximum(abs(b[0]),abs(b[1])),axis=0)
        at=iv.interval_sum_terms(iv.mul(iv.exact(freq[:,None]),iv.exact(upper)),0)[1]
        mixed=max(mixed,Q(float(np.max(at))))
    dvel=M*(lamt+2*(1+de)*qt)+(de+2*(1+de)*qm)*mixed
    dth=Q(reg['full_cartesian_sup_upper']['theta'])+w*dvel
    # At any s, (1-B) times the integral on the first portion minus B times the integral on the second.
    dx=Q(domain['actual_position_padding_upper']);ds=M*(de+2*(1+de)*qm)+Q(15,8)*dx/w
    eps=Q(sh['physical_metric_upper']);Mt=sqrt_up(1+eps)*Q(sh['physical_radius_upper'])*(1+Q(sh['material_chart_warp_magnitude_upper']))
    da=M*dth+Mt*ds+ds*dth;area=Q(sh['area_lower']);assert da<area
    local_support,local_area=source_support(knots,alljet,odd,even,96)
    area=max(area,local_area);normal=sqrt_up(Q(2))*da/area
    support=max(Q(sh['support_lower']),local_support)-dx-normal*Q(placed['aligned_origin_radius_upper'])
    unionD=Q(placed['aligned_union_diameter_upper'])+2*dx;G=Q(sh['analytic_core_axis_gap_exact'])
    result=dict(source=sha(Path(__file__)),domain=sha(a.domain),params=sha(a.params),placement=sha(a.placed),quadrant_boxes=n,
        lambda_theta_upper=up(lt),lambda_s_theta_upper=up(ldt),terminal_q_theta_upper=up(qet),terminal_q_s_theta_upper=up(qdt),
        rotation_parameter_theta_upper=up(qt),lambda_factor_theta_upper=up(lamt),shoulder_mixed_norm_upper=up(mixed),
        complete_band_velocity_change_theta_upper=up(dvel),band_Xs_change_upper=up(ds),band_Xtheta_change_upper=up(dth),
        source_support_96=low(local_support),source_area_96=low(local_area),source_boxes=(len(knots)-1)*96,area_vector_change_upper=up(da),band_area_lower=low(area-da),normal_change_upper=up(normal),band_outward_support_lower=low(support),
        full_union_diameter_upper=up(unionD),marked_gap_over_full_diameter_lower=low(G/unionD),
        scope='Full material collar as a C2 Cartesian map with common actual endpoint jet functions. The source shoulder outward orientation extends by the area homotopy. Metric and full curvature gates require their own estimates.')
    a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n');print(json.dumps(result))
if __name__=='__main__':main()
