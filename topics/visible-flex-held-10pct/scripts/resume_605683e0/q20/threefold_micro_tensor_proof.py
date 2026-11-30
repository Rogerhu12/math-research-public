"""Enclose every radius and material angle of the finite Cartesian inner cap with its exact rim correction."""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path

import numpy as np
from mpmath import iv
from regular_cap_certify import Box,box,up
from regular_cap_darboux import digest,write
from regular_tensor_certificate import interval,hi,lo
from threefold_micro_tensor_source import EXPECTED,EXPECTED_ANN,EXPECTED_NATIVE
from threefold_micro_connector import R,W

TENSOR="5ae2908e826c9d157629ba2d77c44913ea5f68f4dba09128900b05398f62bd9b"
DESIGN="efd1eb8c266fbd4756d1a0a64df97e1d93623c831adccd8c7b305c682d0eb88f"

def hull(vals):
    return Box(np.min([v.l for v in vals],axis=0),np.max([v.h for v in vals],axis=0))

def flip(a):
    return Box(a.l[:,::-1],a.h[:,::-1])

def mass(a):
    # At most 49 nonnegative summands in each row.
    return up(np.sum(np.maximum(abs(a.l),abs(a.h)),axis=1)*(1+2e-13)+1e-275)

def clip_range(v,l,h):
    return Box(np.maximum(v.l,l),np.minimum(v.h,h))

def tensor_bounds(jets,L):
    v0,v1,a0,a1,b0,b1=[box(v) for v in jets]
    s=(v1-v0)/L
    V=[v0,v0+L*a0/5,v0+2*L*a0/5+L*L*b0/20,
       v1-2*L*a1/5+L*L*b1/20,v1-L*a1/5,v1]
    mid=5*s-2*a0-2*a1+L*(b1-b0)/4
    A=[a0,a0+L*b0/4,mid,a1-L*b1/4,a1]
    B=[b0,4*(A[2]-A[1])/L,4*(A[3]-A[2])/L,b1]
    return hull(V),hull(A),hull(B)

def endpoint_correction(qfile,r,C,H,p,ms):
    rb=Q(r[-1]);L=rb-Q(r[-2]);x=rb/R
    w=W*x*(15-24*x*x+10*x**4);wp=W/R*(15-72*x*x+50*x**4)
    with np.load(qfile) as z:
        target=z["coefficients"][:,0]
        assert z["r"][0]==r[-1] and len(z["theta"])==768 and target.shape==(3,385,3)
    errs=np.zeros((3,3,3),dtype=object);errs.fill(Q(0))
    mean=Q(float(target[0,0,2].real))
    for j in range(3):
        # Exact real cosine/sine coefficients of the uncorrected last radial jet.
        base={}
        def add(ax,k,cs,v):base[ax,k,cs]=base.get((ax,k,cs),Q(0))+v
        for k,c in zip(ms,C[j,-1]):
            m=int(k)+1;value=Q(float(c))
            add(0,abs(m),0,value);add(1,abs(m),1,value*(1 if m>0 else -1))
        identity=[rb,Q(1),Q(0)][j];add(0,1,0,identity);add(1,1,1,identity)
        for k,v in enumerate(H[j,-1],1):add(2,3*k,0,Q(float(v)))
        add(2,0,0,[mean,w+Q(p[0,-1]),wp+Q(p[1,-1])][j])
        for k in range(385):
            wgt=1 if k in (0,384) else 2
            for ax in range(3):
                val=target[j,k,ax]
                desired=[Q(float(val.real))*wgt,Q(0) if k in (0,384) else -wgt*Q(float(val.imag))]
                for cs in range(2):
                    delta=desired[cs]-base.get((ax,k,cs),Q(0))
                    for a in range(3):errs[j,ax,a]+=abs(delta)*k**a
    # Unit-interval degree-five Bernstein coefficients of the three right-end interpolation polynomials.
    basis=[[0,0,0,1,1,1],[0,0,0,Q(-2,5),Q(-1,5),0],[0,0,0,Q(1,20),0,0]]
    K=np.empty((3,3),dtype=object)
    for j,row in enumerate(basis):
        for d in range(3):
            K[d,j]=max(abs(z) for z in row)*L**(j-d)
            row=[(len(row)-1)*(v-u) for u,v in zip(row[:-1],row[1:])]
    totals=np.empty((3,3),dtype=object)
    for d in range(3):
        for a in range(3):totals[d,a]=sum(K[d,j]*errs[j,ax,a] for j in range(3) for ax in range(3))
    return totals,mean

def scalar_profile(r,a,b):
    # The exact connector and microtail are below 3e-6; their heights and Hessians have separate strict bounds.
    x=r/float(R);s=x.sq();ordinary=float(W)*x*(15-24*s+10*s.sq())
    ro=float(a["r_outer"]);upper=float(np.nextafter(2.5*ro,np.inf))
    deep=b["whole_scaled_w_upper"]
    below=r.h<=ro;above=r.l>=ro
    tiny=r.h<1e-7  # safely inside the scaled template
    low=np.where(above,ordinary.l,0.)
    high=np.where(above,ordinary.h,np.where(below,upper,np.maximum(upper,ordinary.h)))
    high=np.where(tiny,deep,high)
    return Box(low,high)

def main():
    pp=argparse.ArgumentParser(description=__doc__)
    for key in ("tensor","collar","background","design","out"):pp.add_argument("--"+key,type=Path,required=True)
    a=pp.parse_args();assert digest(a.tensor)==TENSOR and digest(a.collar)==EXPECTED and digest(a.design)==DESIGN
    b=json.loads(a.background.read_text());design=json.loads(a.design.read_text())
    assert b["design_sha256"]==DESIGN and b["all_background_hessian_operator_upper"]=="2.72"
    with np.load(a.tensor) as z:
        r=z["r"];C=z["C"];H=z["H"];p=z["mean"];ms=z["m"]
        assert z["native_sha"].item()==EXPECTED_NATIVE and z["annulus_sha"].item()==EXPECTED_ANN
    M=(len(ms)-1)//2;ids=np.arange(len(r)-1);m=ms[None,:]
    widths=(box(r[1:,None])-r[:-1,None]);radius=Box(r[:-1,None],r[1:,None])
    def jets(v):return tensor_bounds([v[0,:-1],v[0,1:],v[1,:-1],v[1,1:],v[2,:-1],v[2,1:]],widths)
    c,cr,crr=jets(C)
    shifted=np.zeros((3,len(r),len(ms)))
    shifted[:,:,M+1:]=H/2;shifted[:,:,:M]=H[:,:,::-1]/2
    v,vr,vrr=jets(shifted)
    p0,p1,dp0,dp1=map(box,(p[0,:-1,None],p[0,1:,None],p[1,:-1,None],p[1,1:,None]))
    mean=hull([p0,p0+widths*dp0/3,p1-widths*dp1/3,p1])
    dmean=hull([dp0,3*(p1-p0)/widths-dp0-dp1,dp1])
    vr.l[:,M]=mean.l[:,0];vr.h[:,M]=mean.h[:,0];vrr.l[:,M]=dmean.l[:,0];vrr.h[:,M]=dmean.h[:,0]
    w=scalar_profile(radius,design,b)
    cr_re=(cr+flip(cr))/2;ct_i=((m+1)*c+(1-m)*flip(c))/2
    ct_re=((m+1)*c-(1-m)*flip(c))/2
    lrr=mass(cr_re+w*vr);lrt=mass(ct_re/radius-(cr-flip(cr))/2+m*w*v/radius);ltt=mass(ct_i/radius)
    rate=mass(cr)+mass(vr);tan=mass((m+1)*c/radius)+mass(m*v/radius)
    Rr=mass(crr)+mass(vrr)
    Rt=mass((m+1)*(cr-c/radius)/radius)+mass(m*(vr-v/radius)/radius)
    Tt=mass((cr-(m+1)**2*c/radius)/radius)+mass((vr-m*m*v/radius)/radius)
    Dxy=mass(cr)+mass((m+1)*c/radius)
    activity=mass(c)+mass(v)
    correction,mean_endpoint=endpoint_correction(a.collar,r,C,H,p,ms)
    er=lambda order,ang:interval(up(float(correction[order,ang])))
    cutmin=interval(float(r[-2]))
    dq=hi(er(1,0)+er(0,1)/cutmin);ddq=hi(er(2,0)+er(1,1)/cutmin+er(0,1)/cutmin**2+
                                      er(0,2)/cutmin**2+er(1,0)/cutmin)
    # Correction acts only on the last interval and matches all Fourier orders there.
    Dxy[-1]+=dq;activity[-1]+=hi(er(0,0));rate[-1]+=dq;tan[-1]+=dq
    lrr[-1]+=dq*(1+w.h[-1,0]);lrt[-1]+=dq*(2+w.h[-1,0]);ltt[-1]+=dq
    Rr[-1]+=ddq;Tt[-1]+=ddq;Rt[-1]+=ddq
    # All following reductions are nonnegative. This reserve dominates the <40 rounded scalar operations per box.
    inflate=lambda x:up(np.asarray(x)*(1+1e-12)+1e-265)
    metric=inflate(np.maximum(2*lrr+rate**2,2*ltt+tan**2)+lrt+rate*tan)
    perturb=inflate(np.maximum(Rr,Tt)+Rt)
    baseline=np.where(r[:-1]>=float(design["r_outer"]),2.001,2.72)
    curvature=inflate((baseline+perturb)/(1-metric))
    maxi=lambda x:dict(upper=float(np.max(x)),span=int(np.argmax(x)),radii=r[int(np.argmax(x)):int(np.argmax(x))+2].tolist())
    results={k:maxi(v) for k,v in dict(metric=metric,curvature=curvature,perturbed_hessian=perturb,
        horizontal_derivative=inflate(Dxy),nonaxisymmetric_position=inflate(activity)).items()}
    delta=interval(results["metric"]["upper"]);eps=interval(results["horizontal_derivative"]["upper"])
    radial=interval(float(r[-1]));mu=interval(float(inflate(np.max(mass(mean)))));wu=interval(float(inflate(w.h.max())))
    shift=interval(float(mean_endpoint));amp=interval(results["nonaxisymmetric_position"]["upper"]);tz=interval(1.2525705458259606)
    # Z(rb) mean exactly equals the bound collar data. The original w is everywhere nonnegative.
    zmin=tz-shift-radial*mu-amp;zmax=tz-shift+radial*(wu+mu)+amp
    hr=radial+amp;normal=(1-eps)**2/(iv.sqrt(1+wu**2)*(1+delta))
    assert 0<lo(normal)<=1 and hi(delta)<1 and lo(zmin)>0
    support=zmin*normal-hr*iv.sqrt(1-normal**2)
    results.update(normal_vertical_lower=lo(normal),global_support_lower=lo(support),global_radius_upper=hi(iv.sqrt(hr**2+zmax**2)),
        reference_rotation_uniform_position_error=hi(amp+radial*mu),vertical_placement_exact=[lo(zmin),hi(zmax)],
        endpoint_full_fourier_value_first_second_exact=True,final_correction_first=dq,final_correction_second=ddq,
        tensor_sha256=TENSOR,collar_sha256=EXPECTED,background_sha256=digest(a.background),annulus_sha256=EXPECTED_ANN,
        native_sha256=EXPECTED_NATIVE,spans=len(ids),fixed_original_physical_representative=True,
        local_free_of_perturbations_radius=float(r[0]),
        scope="Entire finite Cartesian cap through the actual positive-width collar left edge. Full physical g and two exceptional original background ports are included.")
    write(a.out,results);print(json.dumps(results),flush=True)

if __name__=="__main__":main()
