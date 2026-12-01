"""Numerical checks of the R152 material jet adapter and the fixture assumption."""
import argparse
import json
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.spatial.distance import pdist
from scipy.special import roots_legendre
from q151_geometry import Q151Geometry, JET_ORDERS, INNER, OUTER, RADIUS, SLOPE, METRIC, _rotate
from phase_mesh import shoulder,cap_surface,cap_radial_coefficients
from regular_tensor_cap import polynomials

D_LO,D_HI=2.9798748,2.98005629


def invariants(X,E0,G0):
    _,a,b,aa,ab,bb=X
    E,F,G=(np.einsum('...i,...i->...',p,q) for p,q in ((a,a),(a,b),(b,b)))
    n=np.cross(a,b)
    dA=np.linalg.norm(n,axis=-1)
    n/=dA[...,None]
    e,f,g=(np.einsum('...i,...i->...',n,v) for v in (aa,ab,bb))
    mean=(G*e-2*F*f+E*g)/(2*dA**2)
    K=(e*g-f**2)/dA**2
    spread=np.sqrt(np.maximum(0.,mean**2-K))
    A=E/E0[:,None]-1
    B=F/np.sqrt(E0*G0)[:,None]
    C=G/G0[:,None]-1
    eps=abs(.5*(A+C))+.5*np.hypot(A-C,2*B)
    return dA,K,abs(mean)+spread,eps


def integrate(geom,rule,nr,nu,ref):
    angle=2*np.pi*np.arange(nu)/nu
    area=integral=peak_curvature=metric_error=zmax=0.
    for chart,extent in (('shoulder',geom.L),('cap',geom.R)):
        if rule=='source_spans':
            cuts=geom.rep.x if chart=='shoulder' else np.unique(np.r_[0.,np.geomspace(INNER,OUTER,9),
                                                                      np.linspace(OUTER,RADIUS,17)])
            gx,gw=roots_legendre(nr)
            c,w=.5*(cuts[1:]+cuts[:-1]),.5*np.diff(cuts)
            nodes=(c[:,None]+w[:,None]*gx).ravel()
            weights=(w[:,None]*gw).ravel()
        else:
            nodes=(np.arange(nr)+.5)*extent/nr
            weights=np.full(nr,extent/nr)
        for i in range(0,len(nodes),24):
            q=nodes[i:i+24]
            X=geom.jets(chart,q,angle,reference=ref)
            dA,K,k,eps=invariants(X,*geom.target(chart,q))
            weight=4*np.pi/nu*weights[i:i+24,None]
            area+=float((weight*dA).sum())
            integral+=float((weight*dA*K).sum())
            peak_curvature=max(peak_curvature,float(k.max()))
            metric_error=max(metric_error,float(eps.max()))
            zmax=max(zmax,float(X[0][...,2].max()))
    return dict(radial_rule=rule,radial_samples_or_order=nr,n_angular=nu,reference=ref,
                area=area,sampled_max_abs_curvature=peak_curvature,sampled_metric_defect=metric_error,
                integral_gaussian_curvature=integral,maximum_sampled_z=zmax)


def rim_witness(geom):
    """Direct rational calculation from the common original Fourier rim."""
    Q=Fraction
    odd,even=geom.data['odd'],geom.data['even']
    values=[Q.from_float(float(v)) for v in geom.rep.jets[0,:,-1]]
    n=len(odd)
    x0=sum(values[:n])
    xa=sum(v*int((-1)**int((m-1)//2)) for m,v in zip(odd,values[n:2*n]))
    z0=sum(values[2*n:])
    za=values[2*n]+sum(v*int((-1)**int(m//2)) for m,v in zip(even,values[2*n+1:]))
    sq=(x0-xa)**2+(z0-za)**2
    assert sq>Q('0.0017')**2*Q('2.98005629')**2
    # |B'| <= W. In the logarithmic transition the slope is <1e-5;
    # marker gradients inside the planar disk are <8.40e-14 (R151–153).
    radius_bound=RADIUS*np.sqrt((1+SLOPE**2)*(1+5.590867e-7))
    return dict(cap_radius=RADIUS,material_angle=0.,alpha_pair=[0.,np.pi/2],
                X_initial=[float(x0),0.,float(z0)],X_final=[float(xa),0.,float(za)],
                displacement_squared_exact=[str(sq.numerator),str(sq.denominator)],
                displacement_model=float(sq)**.5,displacement_over_upper_D=float(sq)**.5/D_HI,
                distance_to_pole_upper=radius_bound,tenth_lower_D=.1*D_LO)


def audit(geom,cache):
    alpha=.639
    s=np.r_[0.,.005,.03,.04,.045,.31,.81,1.74,1.9,geom.L]
    u=2*np.pi*np.arange(97)/97
    orig=shoulder(geom.data,geom.rep,s,u-alpha)
    _rotate([orig],alpha,1)
    rs=np.r_[0.,.5*INNER,INNER,1e-8,OUTER,.02,.171,RADIUS]
    polys,_=polynomials(cache/'15391484434/tensor.npz',cache/'15391678210/cap-field.npz',
                        cache/'joined/cartesian-cap-basis.npz',radius=RADIUS,slope=SLOPE,metric_sha=METRIC)
    orig_cap=cap_surface(polys,cap_radial_coefficients(polys,rs),rs,u,alpha)
    gaps={'point_shoulder_vs_original_max_abs':float(np.max(abs(orig-geom.jets('shoulder',s,u,alpha)[0]))),
          'point_cap_vs_original_max_abs':float(np.max(abs(orig_cap-geom.jets('cap',rs,u,alpha)[0])))}
    for ref in ('q151','revolution'):
        cap=geom.jets('cap',[RADIUS],u,alpha,reference=ref)
        sh=geom.jets('shoulder',[geom.L],u,alpha,reference=ref)
        gaps[ref+'_seam_jet_linf']=[float(np.max(abs(b-geom.rim_rate**k*a)))
                                     for a,b,(k,_) in zip(cap,sh,JET_ORDERS)]
    fd=[]
    for chart,qs in (('shoulder',[.013,.45,1.63]),('cap',[.041,.152,.275])):
        for step in (1e-4,5e-5,2.5e-5):
            worst=np.zeros(3)
            for q in qs:
                X=geom.jets(chart,[q],u,alpha)
                qm,qp=(geom.jets(chart,[q+sign*step],u,alpha) for sign in (-1,1))
                um,up=(geom.jets(chart,[q],u+sign*step,alpha) for sign in (-1,1))
                chk=((qp[1]-qm[1])/(2*step),(up[1]-um[1])/(2*step),(up[2]-um[2])/(2*step))
                worst=np.maximum(worst,[np.max(abs(an-num)) for an,num in zip(X[3:],chk)])
            fd.append(dict(chart=chart,step=step,max_abs_error_qq_qu_uu=worst.tolist()))
    dcap=quad(lambda x:np.sqrt(geom.target('cap',[x])[0][0]),0,RADIUS,
              points=[INNER,OUTER],epsabs=1e-13)[0]
    scut=geom.L-(.1*D_HI-dcap)/.9999999999999999
    worst={}
    for count in (64,128,256,512):
        u=np.arange(count)*np.pi/count
        peak=0.
        for chart,pts in [('cap',np.linspace(INNER,geom.R,30)),('shoulder',np.linspace(scut,geom.L,9))]:
            X=geom.jets(chart,pts,u)[0]
            for row in X:
                z=(row[:,0]+1j*row[:,1])*np.exp(-1j*u)
                points=np.column_stack((z.real,z.imag,row[:,2]))
                peak=max(peak,float(pdist(points).max()))
        worst[str(count)]=dict(displacement_model=peak,displacement_over_lower_D=peak/D_LO)
    u=np.arange(1024)*np.pi/1024
    scut_inner=geom.L-(.1*D_LO-dcap)/1.0000000000000002
    initial=geom.jets('shoulder',[scut_inner],u)[0]
    def maximum_motion(a):
        X=geom.jets('shoulder',[scut_inner],u,alpha=a)[0]
        return np.linalg.norm(X-initial,axis=-1).max()
    stop=brentq(lambda a:maximum_motion(a)-.0017*D_HI,1.0,np.pi/2)
    midpoint=[integrate(geom,'midpoint',nr,nu,ref) for nr,nu in ((32,64),(64,128),(128,256),(256,512))
              for ref in ('q151','revolution')]
    source_spans=[integrate(geom,'source_spans',n,nu,'q151') for n,nu in ((2,96),(3,128),(5,192))]
    return dict(H_model_pole_to_pole=geom.height,H_revolution_model=2*geom.reference_pole,
                meter_per_model=.15/geom.height,meridian_length_cap=dcap,outermost_held_shoulder_coordinate=scut,
                verification=gaps,derivative_central_difference=fd,grid_refinement=midpoint,
                original_span_gauss_quadrature=source_spans,explicit_held_witness=rim_witness(geom),
                sampled_held_full_phase_diameter=worst,
                sampled_alpha_for_0p0017D_motion_at_outer_held_ring=stop,
                notes='Metric maxima, curvature maxima and fixture displacement scans are samples. The rim witness independently exceeds the proposed 0.0017D ceiling using the exact finite source coefficients.')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',required=True,type=Path)
    p.add_argument('--out',required=True,type=Path)
    args=p.parse_args()
    result=audit(Q151Geometry.from_cache(args.cache),args.cache)
    args.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
