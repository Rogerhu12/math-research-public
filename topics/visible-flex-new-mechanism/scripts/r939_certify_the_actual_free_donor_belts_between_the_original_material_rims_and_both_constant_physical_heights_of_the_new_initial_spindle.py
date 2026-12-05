"""Directed certificates on the free donor portions outside the central changing-height profile."""
import json,sys,time
from fractions import Fraction
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from flint import arb,ctx
import r939_enclose_cartesian_shared_hermite_cells_in_their_actual_nonuniform_periodic_parameter as B
from r939_enclose_the_entire_upper_spindle_disk_and_both_hard_gauge_and_field_clearances_of_the_corrected_initial_surface import arf,join,between
I=B.I


def lower(src,op,r,budget,lim,lo,theta):
    with np.load(src/op['source']) as z:
        table=np.moveaxis(z['native_nodes'],3,2)
        w=SimpleNamespace(table=table,grid=z['native_rad'],angle=z['native_grid'],count=table.shape[1])
    preceding=int(np.searchsorted(w.grid,.045,side='left')-1)
    winding=0
    for j in range(w.count):
        def normal(k):
            U=table[0,k%w.count,0,1];T=table[0,k%w.count,1,0]
            if U[2]!=0 or np.any(T[:2]!=0) or T[2]<=0:raise ArithmeticError("The waist normal planar reduction failed")
            return Fraction(float(U[1])), -Fraction(float(U[0]))
        x,y=normal(j);xx,yy=normal(j+1)
        if y<=0<yy and x*yy-y*xx>0:winding+=1
        if yy<=0<y and x*yy-y*xx<0:winding-=1
    total=0;outer=0;extra=0;maxrad=0.;minz=np.inf;minJ=np.inf;ming=np.inf;minn=np.inf;last=0.;top=np.inf
    for i in range(len(w.grid)-1):
        for q in range(0,w.count,160):
            ids=np.arange(q,min(q+160,w.count));c,ref,ds,du=B.controls2(w,i,ids)
            X=B.hull(c)+ref
            use=X[...,2].l<=lo.h
            outer+=int((~use).sum())
            if i>preceding:top=min(top,float(X[...,2].l.min()))
            if not use.any():continue
            c,rf,du=c[:,:,use,:],ref[use],du[use]
            X,T,U,A,M,C=B.surface(c,rf,ds,du)
            raw=B.cross(U,T);ms=B.cross(M,T)+B.cross(U,A);mu=B.cross(C,T)+B.cross(U,M)
            zs,zu=T[...,2],U[...,2]
            js=(raw[...,0]*ms[...,1]-raw[...,1]*ms[...,0])
            ju=(raw[...,0]*mu[...,1]-raw[...,1]*mu[...,0])
            J=zs*ju-zu*js
            minz=min(minz,float(zs.l.min()));minJ=min(minJ,float(J.l.min()))
            if i==0:
                o=I(table[0,ids[use],0,1,:])
                cp=raw[...,0]*o[...,1]-raw[...,1]*o[...,0]
                minn=min(minn,float(cp.l.min()))
            hxy=X[...,0].sq()+X[...,1].sq();rad=(hxy+X[...,2].sq()).sqrt()
            maxrad=max(maxrad,float(rad.h.max()))
            arg=lim.sq()*(budget.sq()-X[...,2].sq())-hxy
            ming=min(ming,float(arg.l.min()));last=max(last,float(w.grid[i+1]))
            total+=int(use.sum())
            if i>preceding:extra+=int(use.sum())
    return dict(active_lower_cells=total,excluded_higher_cells=outer,previous_last_interval=int(preceding),
                old_certificate_last_s=float(w.grid[preceding+1]),last_possible_interval_upper=last,
                additional_uncovered_focal_cells=extra,minimum_excluded_radial_band_height=float(top),
                minimum_height_derivative=minz,minimum_normal_angle_J_numerator=minJ,
                angular_knot_homotopy_product=minn,exact_waist_turning=winding,
                lower_radius_upper=maxrad,lower_polar_gauge_squared_gap=ming)


def upper(op,r,budget,lim,hi,theta):
    ctx.prec=112;n=op['n'];a0=op['rectangle'];S,h,H=[I(op[k]) for k in ('S','initial_h','H')]
    A=(hi-H+S*h)/(S*h)
    if float(arf(arb(a0).cos()).h)>=float(A.l):raise ArithmeticError("Unproved containing angular rectangle")
    eta=[arb(a0)*i/n for i in range(n+1)]
    s=[arf(a.sin()) for a in eta];c=[arf(a.cos()) for a in eta]
    sw=[arf((a/arb(op['initial_h'])).sin()) for a in eta];cw=[arf((a/arb(op['initial_h'])).cos()) for a in eta]
    D=[(I(1)-(h*a).sq()).sqrt() for a in s];E=[I(0)]
    for i in range(n):E.append(E[-1]+I(a0)/n*between(D[i+1],D[i]))
    ann=lambda l:join([between(a,b) for a,b in zip(l[:-1],l[1:])])
    s0,c0,d0,e0=(ann(a)[...,None] for a in (s,c,D,E));c1,s1=ann(cw),ann(sw)
    z=H-S*h+S*h*c0*c1
    capcos=arf(arb(op['cut']).cos())
    mask=(z.h>=float(hi.l)) & ((c0*ann(c)).l<=float(capcos.h))
    nz=d0*c1
    kmax=max(float((d0/(S*h*c0)).h.max()),float((h*c0/(S*d0)).h.max()))
    flowmin=np.inf;gmin=np.inf;Rmax=0.
    Axx,Axy,Ayy,Azz,bx,by=theta
    for sx in (-1,1):
        for sy in (-1,1):
            X,Y=S*e0*sx,S*h*c0*s1*sy;nx,ny=h*s0*sx,d0*s1*sy
            xx,yy,zz=X-r*nx,Y-r*ny,z-r*nz
            q=nx*(Axx*xx+Axy*yy-bx)+ny*(Axy*xx+Ayy*yy-by)+nz*Azz*zz
            gg=lim.sq()*(budget.sq()-z.sq())-X.sq()-Y.sq()
            flowmin=min(flowmin,float(q.l[mask].min()));gmin=min(gmin,float(gg.l[mask].min()))
            Rmax=max(Rmax,float((X.sq()+Y.sq()+z.sq()).sqrt().h[mask].max()))
    return dict(new_upper_boxes=4*int(mask.sum()),corner_threshold=float(A.l),
                upper_k=kmax,upper_flow=flowmin,upper_radius_upper=Rmax,upper_polar_gauge_squared_gap=gmin)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());src,out=map(Path,sys.argv[2:4]);op=cfg['disk'];start=time.perf_counter()
    meta=json.loads((src/op['source'].replace('.npz','.json')).read_text());lo,hi=I(meta['domain_lo']),I(meta['domain_hi'])
    with np.load(src/op['potential']) as w:theta=[I(float(v)) for v in w['theta']]
    with np.load(src/'bounded-reference-endpoint-0.npz') as w:
        kk=w['knots'];ids=np.flatnonzero(np.any(w['coeff'].reshape(-1,int(w['angular']),3)!=0,axis=(1,2)))+3
        zlo=float(kk[ids.min()]);zhi=float(kk[ids.max()+6])
    b=I(op['initial_radius']);g=I(op['gauge_width']);lim=(I(1)-g)/(I(1)+g);r=I(356055)/1000000
    low=lower(src,op,r,b,lim,lo,theta);up=upper(op,r,b,lim,hi,theta)
    ok=(low['minimum_height_derivative']>0 and low['minimum_normal_angle_J_numerator']>0 and low['exact_waist_turning']==1
        and low['angular_knot_homotopy_product']>0 and low['additional_uncovered_focal_cells']==0
        and low['lower_radius_upper']<1.7793 and up['upper_radius_upper']<1.7793
        and min(low['lower_polar_gauge_squared_gap'],up['upper_polar_gauge_squared_gap'],up['upper_flow'])>0
        and up['upper_k']<float((I(1)/r).l) and float(lo.h)<min(.058,zlo) and float(hi.l)>max(.94,zhi))
    v=dict(**low,**up,lo=float(lo.l),hi=float(hi.h),remaining_central_physical_height=[float(lo.l),float(hi.h)],
           prior_hard_focal_run=47566706298,positive_rational_radius=[356055,1000000],both_free_belts_verified=bool(ok),
           seconds=time.perf_counter()-start)
    (out/'summary.json').write_text(json.dumps(v,allow_nan=False));print('REGISTERED_FREE_DONORS',json.dumps(v,allow_nan=False),flush=True)
    if not ok:raise ArithmeticError("At least one additional free-donor component needs refinement")
if __name__=='__main__':main()
