"""Continuous material Hessian and developed Cartesian shape-operator bounds for one fixed thirteen-window annular field."""
import argparse,json
from bisect import bisect_left,bisect_right
from fractions import Fraction as F
from pathlib import Path

import numpy as np

from affine_macro_cartan import field_data
from affine_macro_polynomials import regular_bounds
from annulus_lobatto import R,fl,digest
from bernstein_laurent import Poly,angular_height,mean_slope
from height_hessian_exact import log_bounds,radial_coeffs,sub,trig_table


def upper(v):
    return float(np.nextafter(float(v),np.inf))


def matrix_norm(rr,rt,tt):
    """Outward integer cover of (|trace|+sqrt((rr-tt)^2+4rt^2))/2."""
    assert max(np.max(abs(a)) for a in (rr,rt,tt))<8
    scale=10**8
    # Each entry has error below 1e-9 by the R161 coefficient / dot-product estimate.
    # Eight units cover each sum, difference, doubling and final conversion.
    q=lambda a:(np.ceil(abs(a)*scale)+8).astype(np.int64)
    tr=q(rr+tt);diag=q(rr-tt);off=q(2*rt)
    assert max(np.max(diag),np.max(off))<1600000020
    normsq=diag*diag+off*off
    root=(np.sqrt(normsq)+1).astype(np.int64)
    root+=(root*root<normsq).astype(np.int64)
    assert np.all(root*root>=normsq)
    return F(int(np.max(tr+root)),2*scale)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('field','geometry','metric','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--sub',type=int,default=3);p.add_argument('--quarter',type=int,default=1024)
    a=p.parse_args();z,cells,controls,r,jets,means,hsha=field_data(a.field,a.geometry)
    cert=json.loads(a.metric.read_text());key=z['geometry'].item();M=len(z['Hphysical']);N=a.quarter;ns=a.sub
    assert cert['field_sha256']==digest(a.field) and cert['geometry_sha256']==key and cert['physical_radius_height_jets_sha256']==hsha
    assert M==32 and 512<=N<=4096 and 1<=ns<=24
    ends=[u for _,u,_ in cells];ac=[c for _,_,c in cells]
    wpc=[[k+b for k,b in zip(c,fl.lift(fl.derivative(c,u-l)))]for l,u,c in cells]
    B=ends[-1];ro=F(1,100000);rc=next(F(v) for v in r if F(v)>=ro);rim=F(R)
    def bg(l,u):
        values=[];slopes=[]
        if l<ro:
            left=log_bounds(l/ro)[0]+B;right=min(B,log_bounds(min(u,ro)/ro)[1]+B)
            assert left>=0
            for j in range(bisect_right(ends,left),min(len(cells)-1,bisect_left(ends,right))+1):
                b,c,_=cells[j];v=(max(b,left)-b)/(c-b);w=(min(c,right)-b)/(c-b)
                if v>=1:continue
                values.extend(sub(ac[j],v,w));slopes.extend(sub(wpc[j],v,w))
        if u>=ro:
            lo,hi,sl,sh=regular_bounds(max(l,ro),u,fl.K,rim,controls) if u>max(l,ro) else (fl.K,fl.K,fl.K,fl.K)
            values.extend((lo,hi));slopes.extend((sl,sh))
        return min(values),max(values),min(slopes),max(slopes)
    co,si=trig_table(N,M);fac=1-F((2*M)**2,2*N*N)
    maxfr=maxq=F(0);hess=[F(0),F(0)];bgin=[F(0),F(0)];wpa=[F(0),F(0)]
    for i in range(len(r)-1):
        l,u=F(r[i]),F(r[i+1]);d=u-l;rad=Poly.rational([[l],[d]])
        h=angular_height(jets,i,d);hr=h.radial_derivative(d);P=hr+mean_slope(means,i,d)
        ht=h.angular();mats=(P.radial_derivative(d)*rad*rad,hr.angular()*rad-ht,-ht.angular()+P*rad)
        cls=int(l>=rc)
        for j in range(ns):
            ll=l+d*F(j,ns);uu=ll+d/ns;al,ah,wl,wh=bg(ll,uu)
            bgin[cls]=max(bgin[cls],abs(al),abs(ah));wpa[cls]=max(wpa[cls],abs(wl),abs(wh))
            v=[radial_coeffs(pol,ll,ns,j) for pol in mats]
            base=np.array([float(F(((5-k)*(4-k)*ll**2+2*k*(5-k)*ll*uu+k*(k-1)*uu**2),20*ll**2))for k in range(6)])
            v[0][:,M]+=float((wl+wh)/2)*base;v[2][:,M]+=float((al+ah)/2)*base
            assert max(np.max(np.sum(abs(b),axis=1)) for b in v)<100
            rr=v[0][:,M,None]+2*v[0][:,M+1:]@co
            rt=-2*v[1][:,M+1:]@si
            tt=v[2][:,M,None]+2*v[2][:,M+1:]@co
            k=matrix_norm(rr,rt,tt)/fac+max(ah-al,wh-wl)/2
            hess[cls]=max(hess[cls],k)
        maxfr=max(maxfr,P.upper()/l);maxq=max(maxq,ht.upper()/l**2)
    # R161's bounds, with every quantity recalculated for this input.
    r0=F(r[0]);D=F(cert['lower_D']);Wmax=F(cert['max_abs_background_slope'])
    sqrtE=1+Wmax**2/2;d=D
    H=max(hess);wp=max(wpa);fr=Wmax+rim*maxfr;q=rim*maxq;b0=fr*q/d
    ar=(Wmax*wp+fr*H)/d
    br=(H*q+fr*H+b0*ar)/d;cr=(q*H+b0*br)/d
    omega_r=q*sqrtE*(H+Wmax*wp*fr)/d**3
    omega_t=(1+rim*cr+rim*b0*omega_r)/d
    mass=F(cert['prefix_integral_over_r']);freq=4*M;cf=sqrtE/D**2
    chi=11000*r0+cf*mass
    chi_t=2*M*11000*r0+cf*(freq+F(3,2)*freq*(1-D)/D)*mass
    ae_t=fr*(q+rim*H)/d+sqrtE*(omega_t+rim*chi)
    V=4000*r0+sqrtE*chi/2
    Vt=2*M*4000*r0+(ae_t*chi+sqrtE*chi_t)/2
    form=[]
    micro_w=bgin[0]*rc;micro_fr=(bgin[0]+maxfr)*rc
    micro_D=1-micro_fr**2-(maxq*rc)**2;assert micro_D>0
    form.append((hess[0]+micro_w*micro_fr*max(wpa[0],bgin[0]))/micro_D)
    form.append((hess[1]+Wmax*fr*max(wpa[1],bgin[1]))/D)
    error=2*(sqrtE*chi+V)+chi+Vt
    metric=F(cert['relative_metric_upper']);assert metric<1
    K=(max(form)+error)/(1-metric)
    result=dict(field_sha256=digest(a.field),geometry_sha256=key,cartan_sha256=digest(a.metric),physical_radius_height_jets_sha256=hsha,
                nodes=len(r),modes=M,sub=ns,quarter=N,micro_and_regular_hessian=list(map(upper,hess)),micro_and_regular_formal_shape=list(map(upper,form)),
                max_abs_wprime=list(map(upper,wpa)),max_abs_w_over_r=list(map(upper,bgin)),fr_correction_over_r=upper(maxfr),ftheta_over_r2=upper(maxq),
                chi_over_r=upper(chi),dtheta_chi_over_r=upper(chi_t),V_over_r2=upper(V),dtheta_V_over_r2=upper(Vt),frame_shape_error=upper(error),
                continuous_actual_absolute_principal=upper(K),scope='R160 circular horizontal initial frame on the finite positive-radius annulus; both initial values and angular derivatives included. Full surface reach additionally needs collars, remaining pieces and global normal chords.')
    a.out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True)
if __name__=='__main__':main()
