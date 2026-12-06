"""Enclose the entire native shoulder support in actual height and horizontal normal angle on every lower donor clock."""
import json,sys,time
from fractions import Fraction as Q
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from flint import arb,ctx
import r939_enclose_cartesian_shared_hermite_cells_in_their_actual_nonuniform_periodic_parameter as B
import r939_enclose_the_actual_upper_free_spindle_bridge_at_all_normal_angles_using_its_shared_radial_curves_and_homogeneous_support_hessians as p
import r939_enclose_the_new_initial_spindle_with_correlated_radial_tangent_products_and_exact_mixed_tensor_bernstein_differences as plane
I=B.I


def entries(W):
    X,T,U,A,M,C=W
    raw=B.cross(U,T);ms=B.cross(M,T)+B.cross(U,A);mu=B.cross(C,T)+B.cross(U,M)
    mx,my,mz=[raw[...,i] for i in range(3)];nh=(mx.sq()+my.sq()).sqrt()
    if np.any(nh.l<=0):raise ArithmeticError('Native normal reaches the vertical axis')
    def normal_derivative(m):
        wx,wy,wz=[m[...,i] for i in range(3)]
        ang=(mx*wy-my*wx)/nh.sq()
        slope=-wz/nh+mz*(mx*wx+my*wy)/(nh*nh.sq())
        return ang,slope
    ps,ds=normal_derivative(ms);pu,du=normal_derivative(mu)
    zs,zu=T[...,2],U[...,2];det=zs*pu-zu*ps
    if min(zs.l.min(),det.l.min())<=0:raise ArithmeticError('The actual native height or fixed-height normal circle loses a directed orientation bound')
    x,y=X[...,0],X[...,1];nx,ny=mx/nh,my/nh
    tangent=[(zs*U[...,i]-zu*T[...,i])/det for i in (0,1)]
    support=[x*nx+y*ny,-mz/nh,(pu*ds-ps*du)/det,-x*ny+y*nx,(zs*du-zu*ds)/det,-tangent[0]*ny+tangent[1]*nx]
    return support,(mx,my),zs,det


def main(cfg,src,out):
    start=time.perf_counter();ctx.prec=120;op=cfg['native_clock'];meta=json.loads((src/op['info']).read_text())
    lo=p.q(meta['domain_lo']);dslist=[p.q(meta['normalized_d'])]+[p.q(v[0]) for v in meta['released_options']['clocks']]
    upper=lo+max(Q(3,2)*d for d in dslist)
    zmin=p.bound(lo);zmax=p.bound(upper)
    nz=op['heights'];na=op['angles'];row=np.arange(na)
    angles=[2*arb.pi()*i/na for i in row.tolist()]
    co=p.join([p.arf(t.cos()) for t in angles]);si=p.join([p.arf(t.sin()) for t in angles])
    levels=[lo+(upper-lo)*i/nz for i in range(nz+1)]
    lbound=np.array([float(p.bound(z).l) for z in levels]);ubound=np.array([float(p.bound(z).h) for z in levels])
    L=np.full((6,nz*na),np.inf);H=np.full_like(L,-np.inf)
    with np.load(src/op['data']) as a:
        tab=np.moveaxis(a['native_nodes'],3,2);w=SimpleNamespace(table=tab,grid=a['native_rad'],angle=a['native_grid'],count=tab.shape[1])
    minJ=minZ=np.inf;minend=np.inf;visited=0;raw_read=0;excluded=0;minrho=np.inf
    for i in range(len(w.grid)-1):
        for j in range(0,w.count,op['batch']):
            ids=np.arange(j,min(j+op['batch'],w.count));C,ref,ds,du=B.controls2(w,i,ids)
            if i==len(w.grid)-2:
                top=B.hull(C[-1:])+ref;minend=min(minend,float(top[...,2].l.min()))
            Z=(B.hull(C)+ref)[...,2]
            use=(Z.l<=zmax.h)&(Z.h>=zmin.l)
            if not np.any(use):
                excluded+=len(ids);continue
            todo=[C[:,:,use,:]]
            for k in range(op['radial_bisections']):todo=[child for cell in todo for child in B.halfway(cell)]
            for C0 in todo:
                X=B.hull(C0)+ref[use];Z=X[...,2];ii=(Z.l<=zmax.h)&(Z.h>=zmin.l)
                if not np.any(ii):continue
                W=B.surface(C0[:,:,ii,:],ref[use][ii],ds/(2**op['radial_bisections']),du[use][ii])
                v,(mx,my),zs,det=entries(W);minZ=min(minZ,float(zs.l.min()));minJ=min(minJ,float(det.l.min()))
                minrho=min(minrho,float(v[-1].l.min()));raw_read+=ii.sum()
                az=plane.midpoint_arc(mx,my,co,si);Z=Z[ii]
                # A target chamber is possibly incident if its lower endpoint <= Z.h and its upper endpoint >= Z.l.
                lower=np.maximum(0,np.searchsorted(ubound[1:],Z.l,side='left'))
                higher=np.minimum(nz-1,np.searchsorted(lbound[:-1],Z.h,side='right')-1)
                good=lower<=higher
                if not np.any(good):continue
                for d in range(int(np.max(higher[good]-lower[good]))+1):
                    mask=good&(lower+d<=higher);target=(lower[mask,None]+d)*na+az[mask]
                    if not len(target):continue
                    visited+=target.size
                    for k,V in enumerate(v):
                        np.minimum.at(L[k],target,V.l[mask,None]);np.maximum.at(H[k],target,V.h[mask,None])
    holes=int(np.sum(~np.isfinite(L[0])))
    if minend<=zmax.h or minrho<=0 or holes:raise ArithmeticError(('Native chart or coverage verification failed',minend,float(zmax.h),float(minrho),holes))
    labels=np.array([[str(l.numerator),str(l.denominator)] for l in levels])
    np.savez_compressed(out/'complete-native-physical-height-and-normal-angle-support-boxes.npz',lower=L.reshape(6,nz,na),
        upper=H.reshape(6,nz,na),height_fractions=labels,angles=na)
    report=dict(seconds=time.perf_counter()-start,lower=str(lo),upper=str(upper),end_lower=minend,
        z_s=minZ,angle_height_determinant=minJ,rho_lower=minrho,source_radial_subcells=int(raw_read),
        chambers=nz*na,uncovered=holes,incidences=int(visited),excluded_unclipped_native_cells=int(excluded),
        degree_anchor='47572732584 actual lower height circle and degree one')
    (out/'summary.json').write_text(json.dumps(report,allow_nan=False));print('REGISTERED_NATIVE_STATION_ATLAS',json.dumps(report),flush=True)

if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
