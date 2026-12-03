"""Exact cubic knot insertion in the interior of the q151 polar trial space."""
import numpy as np
from scipy.interpolate import BSpline


def inject(x,coarse,fine,m,n_extra):
    coarse=np.asarray(coarse,dtype=float)
    fine=np.asarray(fine,dtype=float)
    x=np.asarray(x,dtype=float)
    n=len(coarse)-1
    if (coarse[0]!=-1. or coarse[-1]!=1. or not (np.diff(fine)>0).all()
            or not np.isin(coarse,fine).all() or not np.array_equal(coarse[:3],fine[:3])
            or not np.array_equal(coarse[-3:],fine[-3:]) or x.shape!=(3*((n-1)*m+6)+n_extra,)):
        raise ValueError("polar knot supports, angular size or source coefficient dimensions differ")
    src=x[:-n_extra].reshape(-1,3)
    # Each analytic first harmonic is supported on the untouched second
    # radial basis function at its pole. Only the interior tensor rows mix.
    coeff=np.zeros((n+3,m,3))
    coeff[2:-2]=src[3:-3].reshape(n-1,m,3)
    spline=BSpline(np.r_[[coarse[0]]*3,coarse,[coarse[-1]]*3],coeff,3)
    for t in np.setdiff1d(fine,coarse):
        spline=spline.insert_knot(t)
    if (not np.array_equal(spline.t,np.r_[[fine[0]]*3,fine,[fine[-1]]*3])
            or np.any(spline.c[:2]) or np.any(spline.c[-2:])):
        raise ArithmeticError("insertion changed an analytic polar coefficient")
    dest=np.vstack((src[:3],spline.c[2:-2].reshape(-1,3),src[-3:]))
    return np.r_[dest.ravel(),x[-n_extra:]]


def audit(x,y,deep,plans,source_nodes=None,target_nodes=None):
    from amplitude_free_spline import _basis,_coordinates
    from amplitude_meridian_common96_c813950b import meridians
    if source_nodes is None and target_nodes is None:
        coarse,fine,_=meridians()
    elif source_nodes is not None and target_nodes is not None:
        coarse,fine=np.asarray(source_nodes),np.asarray(target_nodes)
    else:
        raise ValueError("both trial meshes are required for the insertion audit")
    u=plans.u;m=64;k=28
    if not np.array_equal(x[-k:],y[-k:]):
        raise ValueError("global enrichments differ")
    # The global enrichments and exact rigid rotations are exactly identical.
    # Audit their common local coefficient part independently at every
    # positive node. Here physical weights include the natural surface Jacobian.
    norms=np.zeros((2,6));maxima=np.zeros((2,6));area=0.;count=0
    for side in (1,-1):
        for chart in ("shoulder","cap"):
            qs,ws,u,wu=plans.integration(chart,side)
            for lo in range(0,len(qs),12):
                q=qs[lo:lo+12];t,tq,tqq=_coordinates(chart,side,q)
                nat=deep.geometry.jets(chart,q,u,side=side)
                jac=deep.length**2*np.linalg.norm(np.cross(nat[1],nat[2]),axis=-1)
                weight=(np.outer(ws[lo:lo+len(q)],wu)*jac).ravel()
                pairs=zip(_basis(t,tq,tqq,u,len(coarse)-1,m,meridian_nodes=coarse),
                          _basis(t,tq,tqq,u,len(fine)-1,m,meridian_nodes=fine),strict=True)
                for j,(b,c) in enumerate(pairs):
                    v=(b@x[:-k]).reshape(-1,3);d=(c@y[:-k]).reshape(-1,3)-v
                    for i,data in enumerate((v,d)):
                        sq=np.einsum("ij,ij->i",data,data)
                        norms[i,j]+=weight@sq;maxima[i,j]=max(maxima[i,j],np.sqrt(sq.max()))
                area+=weight.sum();count+=len(weight)
    rms=np.sqrt(norms/area)
    rr=rms[1]/np.maximum(1.,rms[0]);mr=maxima[1]/np.maximum(1.,maxima[0])
    ok=bool(max(rr)<=1e-10 and max(mr)<=1e-9)
    return dict(passed=ok,source_local_rms=rms[0].tolist(),error_rms=rms[1].tolist(),
                scaled_error_rms=rr.tolist(),max_error=maxima[1].tolist(),scaled_max_error=mr.tolist(),
                jet_order=["X","Xq","Xu","Xqq","Xqu","Xuu"],area_mm2=float(area),points=count,
                identical_global_coefficients=True,integration_sha256=plans.metadata()["integration_sha256"])
