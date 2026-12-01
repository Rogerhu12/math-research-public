"""Integrate the physical metric derivative at finite annular solutions against their Jacobi fields."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicHermiteSpline
from q151_macro_remote import inputs,bump,WINDOWS
from q151_annulus import R,W,digest
from annulus_lobatto import physical,assemble


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('field','history','geometry','boundary','direct','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--angles',type=int,default=264)
    p.add_argument('--audit-angles',type=int,default=512);p.add_argument('--radial-order',type=int,default=8)
    a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True)
    md,field,t,y,v,_,key,_,_=inputs(a);m=md.M;H=field['Hphysical']
    direct=np.load(a.direct);assert direct['field'].item()==digest(a.field) and direct['metric'].item()==key and np.array_equal(H,direct['physical_H'])
    assert direct['inner_boundary'].item()==digest(a.boundary) and json.loads(direct['windows'].item())==[list(i) for i in WINDOWS]
    _,dom=assemble(md,t,np.c_[y,v],1.);assert dom>0
    grid=md.background(t)[0];offset=max(0,np.searchsorted(grid,min(w[1] for w in WINDOWS))-1)
    assert int(direct['macro_start'])==offset
    xx=direct['macro_H_tangents'];x=xx[:,0];xv=xx[:,1]
    summary=json.loads(a.direct.with_name('macro-columns.json').read_text());assert summary['packet']==digest(a.direct)
    bw=max(summary['relative_by_block'].values())
    t=t[offset:];y=y[offset:];v=v[offset:];r,w,A=md.background(t)
    yr=CubicHermiteSpline(t,y,v);xr=CubicHermiteSpline(t,x,xv)
    rw=(r*w)[:,None]
    mean=CubicHermiteSpline(t,rw*x[:,m],rw*((1+A[:,None])*x[:,m]+xv[:,m])).antiderivative()
    th=2*np.pi*np.arange(a.audit_angles)/a.audit_angles;k=2*np.arange(m+1)[:,None]
    ct=np.cos(k*th);st=-k*np.sin(k*th);c2=-k*k*ct;assert a.audit_angles>=12*m
    rhs=np.zeros((m+1,len(WINDOWS)));delta_error=0.;z,qw=np.polynomial.legendre.leggauss(a.radial_order)
    edges=np.unique(np.r_[t,[np.log(s/md.ri) for _,lo,hi in WINDOWS for s in (lo,hi)]])
    assert edges[0]>=t[0] and edges[-1]<=t[-1]
    for left,right in zip(edges,edges[1:]):
        points=left+(1+z)*(right-left)/2
        rr,ww,aa=md.background(points);eta,etap=bump(md,points)
        if not np.any(eta):continue
        Y=yr(points);V=yr(points,1);X=xr(points);M0=mean(points)-mean(t[-1]);rcol=rr[:,None];wcol=ww[:,None]
        fr=wcol*(1+Y[:,m:]@ct);frr=wcol/rcol*(aa[:,None]*(1+Y[:,m:]@ct)+V[:,m:]@ct)
        ft=rcol*wcol*(Y[:,:m]@st[1:]);ftt=rcol*wcol*(Y[:,:m]@c2[1:]);frt=wcol*(Y[:,m:]@st)
        for j in range(len(points)):
            rad=rr[j];base=ww[j];E=1+base*base;wp=base*aa[j]/rad;Ep=2*base*wp
            xi=2*base*eta[j]/E;xip=2*(wp*eta[j]+base*etap[j])/E-Ep/E*xi
            D=1-fr[j]**2/E-(ft[j]/rad)**2;assert min(D)>0
            T=rad+fr[j]*ftt[j]-ft[j]**2/rad
            coeff=(T[:,None]*xip[None,:]/(2*rad)+fr[j,:,None]*frr[j,:,None]*xi[None,:]/E)/(np.sqrt(E)*D[:,None]**1.5)
            uu=np.column_stack([np.ones(a.audit_angles),M0[j]+(rad*base)*(ct[1:].T@X[j,:m])])
            rhs+=((uu.T@coeff)/a.audit_angles)*(rad*qw[j]*(right-left)/2)
            step=1e-25
            ec=E+1j*step*E*xi;ep=Ep+1j*step*(Ep*xi+E*xip)
            f1=fr[j,:,None];f2=frr[j,:,None];ang=ft[j,:,None];ang2=ftt[j,:,None];mix=frt[j,:,None]
            pert=(f2-ep*f1/(2*ec))*(ang2+rad*f1/ec)-(mix-ang/rad)**2-rad*ep/(2*ec)*(1-f1**2/ec-(ang/rad)**2)
            exact=-T[:,None]*xip/2-rad*f1*f2*xi/E
            delta_error=max(delta_error,float(np.max(abs(pert.imag/step-exact))))
    rhs[1:]*=2
    E=1+W*W;fr=W*(1+y[-1,m:]@ct);D=1-fr**2/E-(H@st[1:]/R)**2
    weight=(H@c2[1:]+R*fr/E)/(R*np.sqrt(E)*D**1.5)
    weighted=(ct*weight)@ct.T/a.audit_angles;weighted[1:]*=2
    inferred=np.linalg.solve(weighted,rhs);actual=direct['slopes']
    discrepancy=weighted@actual-rhs
    dest=a.out/'green-columns.npz';np.savez_compressed(dest,metric=key,source_field=digest(a.field),windows=direct['windows'],inferred_slopes=inferred,direct_slopes=actual,exterior_weight=weighted,interior_forcing=rhs,weak_defect=discrepancy)
    report=dict(packet=digest(dest),field=digest(a.field),metric=key,direct=digest(a.direct),native_source=digest(a.boundary),tangent_backward_error=bw,radial_order=a.radial_order,angles=a.audit_angles,pointwise_fixed_height_derivative_check=delta_error,maximum_weak_defect_per_window=np.max(abs(discrepancy),axis=0).tolist(),inferred_m2=inferred[1].tolist(),direct_m2=actual[1].tolist(),inferred_m4=inferred[2].tolist(),direct_m4=actual[2].tolist(),finite_scope='The comparison samples finite unprojected data. Unresolved harmonics, interior flux, and residual fields can contribute to its discrepancy.')
    report.update(weak_flux_difference=discrepancy.tolist(),ordinary_slope_difference=(actual-inferred).tolist(),exterior_weight_condition=float(np.linalg.cond(weighted)),scope_detail='The boundary term includes the inner circle unless true deep continuation cancels it. Nonzero Darboux residual gives 3 e D^(-5/2) <df, u dp-p du>; nonzero L_f u and the variation of the raw physical residual supply further volume terms. Those omitted contributions, radial discretization and higher harmonics are retained in the measured difference. No zero weak-error threshold is imposed.')
    assert np.isfinite(discrepancy).all() and np.isfinite(inferred).all() and delta_error<1e-10
    (a.out/'green-columns.json').write_text(json.dumps(report,indent=2)+'\n');print(report,flush=True)
if __name__=='__main__':main()
