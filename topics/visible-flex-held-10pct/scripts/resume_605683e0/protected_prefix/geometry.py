"""Continuous geometry of Q(s,psi)+A(s)(Gamma-P) including the full core."""
import argparse
import hashlib
import json
import sys
import time
from pathlib import Path
import numpy as np

SCRIPTS=Path(__file__).resolve().parents[2]
sys.path[:0]=[str(SCRIPTS),str(SCRIPTS/"resume_closed"),str(SCRIPTS/"resume_605683e0/regular_prefix")]
import tensor_interval_geometry as g
from interval_geometry import exact_coefficients


def full_bound(coeff):
    return (coeff[0].min(axis=0),coeff[1].max(axis=0))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("data","material","out"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--expected-sha",required=True)
    p.add_argument("--angular-quadrant",type=int,default=1024)
    p.add_argument("--curvature",type=float,default=3.)
    p.add_argument("--support",type=float,default=.45)
    p.add_argument("--diameter",type=float,default=3.2)
    p.add_argument("--batch",type=int,default=8)
    args=p.parse_args();start=time.monotonic()
    digest=hashlib.sha256(args.data.read_bytes()).hexdigest()
    if digest!=args.expected_sha:raise ValueError("Different exact protected tensor")
    with np.load(args.data,allow_pickle=False) as z:data={k:z[k] for k in z.files}
    cert=json.loads(args.material.read_text())
    if "data_sha256" in cert and cert["data_sha256"]!=digest:raise ValueError("The full material enclosure describes another map")
    assert cert["phase_segments"]==int(data["phase_count"])
    eps=[cert[k] for k in ("position_from_exact_central_symmetry_upper",
                          "first_angular_derivative_upper","second_angular_derivative_upper")]
    knots=data["knots"];jets=data["jets"];alpha=data["alpha_jets"]
    odd=data["odd"];even=data["even"];nodd=len(odd);iz=2*nodd;N=args.angular_quadrant
    assert np.all(np.diff(knots)>0) and np.isfinite(jets).all()
    assert jets.shape==(3,iz+1+len(even),len(knots)) and alpha.shape==(3,1,len(knots))
    coeff=[full_bound(exact_coefficients(knots,jets,j)) for j in range(3)]
    ac=[full_bound(exact_coefficients(knots,alpha,j)) for j in range(3)]
    an=[g.up(np.maximum(abs(a[0][0]),abs(a[1][0]))) for a in ac]
    cs,ss=g.trig_intervals(odd,N);ce,se=g.trig_intervals(even,N)
    bases=[]
    for j in range(3):
        if j==0:bx,by,bz=cs,ss,ce
        elif j==1:bx,by,bz=g.neg(ss),cs,g.neg(se)
        else:bx,by,bz=g.neg(cs),g.neg(ss),g.neg(ce)
        bx=g.scale(bx,odd[:,None]**j);by=g.scale(by,odd[:,None]**j);bz=g.scale(bz,even[:,None]**j)
        constant=g.exact(np.ones((1,N)) if j==0 else np.zeros((1,N)))
        bz=(np.concatenate((constant[0],bz[0])),np.concatenate((constant[1],bz[1])))
        bases.append([bx,by,bz])
    cuts=[slice(0,nodd),slice(nodd,iz),slice(iz,None)]
    summary=dict(support_lower=np.inf,radius_upper=0.,area_lower=np.inf,
                 curvature_psd_diagonal_lower=np.inf,curvature_psd_det_lower=np.inf,
                 planar_radial_projection_lower=np.inf,azimuth_numerator_lower=np.inf)
    failed=0;checked=0;first=[]
    for start_i in range(0,len(knots)-1,args.batch):
        sl=slice(start_i,min(start_i+args.batch,len(knots)-1));fields=[]
        for d,j in ((0,0),(1,0),(2,0),(0,1),(0,2),(1,1)):
            cr=(coeff[d][0][:,sl],coeff[d][1][:,sl])
            parts=[g.linear_field((cr[0][cut],cr[1][cut]),B) for cut,B in zip(cuts,bases[j])]
            value=g.stack(parts,-1)
            err=g.up(an[d][sl,None]*eps[j])
            # R is planar. A full vector norm bound encloses each of its
            # two Cartesian coordinates; the height is exactly unchanged.
            lower=value[0].copy();upper=value[1].copy()
            lower[:,:,:2]=g.dn(lower[:,:,:2]-err[:,:,None])
            upper[:,:,:2]=g.up(upper[:,:,:2]+err[:,:,None])
            fields.append((lower,upper))
        X,Xs,Xss,Xp,Xpp,Xsp=fields
        normal=g.cross(Xp,Xs);area=g.sqrt(g.norm2(normal))
        if np.any(area[0]<=0):raise ValueError("Whole-box area needs angular/radial refinement")
        support=g.div(g.dot(X,normal),area);radius=g.sqrt(g.norm2(X))
        x=(X[0][...,0],X[1][...,0]);y=(X[0][...,1],X[1][...,1])
        xp=(Xp[0][...,0],Xp[1][...,0]);yp=(Xp[0][...,1],Xp[1][...,1])
        azimuth=g.sub(g.mul(x,yp),g.mul(y,xp))
        radial=g.add(g.mul(x,(cs[0][0][None,:],cs[1][0][None,:])),
                     g.mul(y,(ss[0][0][None,:],ss[1][0][None,:])))
        E,F,G=g.norm2(Xs),g.dot(Xs,Xp),g.norm2(Xp)
        L,M,Z=[g.div(g.dot(v,normal),area) for v in (Xss,Xsp,Xpp)]
        diag=np.full_like(area[0],np.inf);det=diag.copy()
        for sign in (-1,1):
            a=g.add(g.scale(E,args.curvature),g.scale(L,sign))
            b=g.add(g.scale(F,args.curvature),g.scale(M,sign))
            c=g.add(g.scale(G,args.curvature),g.scale(Z,sign))
            diag=np.minimum(diag,np.minimum(a[0],c[0]))
            det=np.minimum(det,g.sub(g.mul(a,c),g.square(b))[0])
        values=dict(support_lower=float(support[0].min()),radius_upper=float(radius[1].max()),
                    area_lower=float(area[0].min()),curvature_psd_diagonal_lower=float(diag.min()),
                    curvature_psd_det_lower=float(det.min()),planar_radial_projection_lower=float(radial[0].min()),
                    azimuth_numerator_lower=float(azimuth[0].min()))
        for k,v in values.items():summary[k]=(max if k=="radius_upper" else min)(summary[k],v)
        bad=(support[0]<args.support)|(radius[1]>args.diameter/2)|(diag<=0)|(det<=0)|(radial[0]<=0)|(azimuth[0]<=0)
        failed+=int(bad.sum());checked+=bad.size
        for i,j in np.argwhere(bad)[:max(0,16-len(first))]:
            first.append(dict(span=start_i+int(i),angle=int(j),support=float(support[0][i,j]),
                              radius=float(radius[1][i,j]),psd_diag=float(diag[i,j]),psd_det=float(det[i,j])))
    out=dict(scope=__doc__,success=failed==0,covered_radial=[float(knots[0]),float(knots[-1])],
             radial_spans=len(knots)-1,angular_quadrant_boxes=N,boxes=checked,failed_boxes=failed,first_failures=first,
             bounds=summary,thresholds=dict(curvature=args.curvature,support=args.support,diameter=args.diameter),
             full_material_remainder_bounds=eps,exact_circular_arc=cert["exact_circular_arc"],
             data_sha256=digest,material_certificate_sha256=hashlib.sha256(args.material.read_bytes()).hexdigest(),
             complete_reference_retained=True,closed_cap_certified=False,seconds=time.monotonic()-start)
    args.out.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n");print(json.dumps(out),flush=True)
if __name__=="__main__":main()
