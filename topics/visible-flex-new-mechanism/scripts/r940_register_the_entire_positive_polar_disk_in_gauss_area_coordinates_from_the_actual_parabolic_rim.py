"""Construct an area-registered Gauss map over an entire positive cap and price its world coframe against the true parabolic shoulder."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.special import betaln,betainc
from joined_material import member


def deriv(v):
    n=len(v);w=np.arange(n//2+1,dtype=float);w[-1]=0.
    return np.fft.irfft((1j*w).reshape((-1,)+(1,)*(v.ndim-1))*np.fft.rfft(v,axis=0),n=n,axis=0)


def primitive(v):
    n=len(v);h=np.fft.rfft(v-v.mean());h[0]=0.;h[-1]=0.
    h[1:-1]/=1j*np.arange(1,len(h)-1)
    f=np.fft.irfft(h,n=n);return f-f[0]


def smooth(x):
    x=np.clip(x,0.,1.)
    return x**3*(10+x*(-15+6*x))


def run(raw,n,which,out):
    with np.load(raw) as z:
        P=float(z['period']);R=P/(2*np.pi);sigma=1/R
        J=float(z['cone_initial_J']);j=float(z['cone_initial_Jprime'])
        W=z['cone_initial_six'];N=z['world_outward'][-1]
        k,m,_=z['inward_orthonormal_shape'][-1].T
        q=z['cone_q'];old=z['angular_derivative_errors'][-1].tolist()
    beta=np.arange(n)*2*np.pi/n
    c=1+R*j;L=R*J/(1-7*c/15)
    if which=='round_control':
        q=np.zeros(n);w=np.full(n,c);sh=np.sqrt(c*(2-c))
        er=np.column_stack((np.cos(beta),np.zeros(n),np.sin(beta)))
        N=sh*er+np.array([0.,1-c,0.])
        W=np.zeros((n,6,3));W[:,0]=R*J*er;W[:,1]=J*np.column_stack((-np.sin(beta),np.zeros(n),np.cos(beta)))
        W[:,2]=(c-1)*er+np.array([0.,sh,0.])
        k=np.full(n,sh/(R*J));m=np.zeros(n)
    theta=np.unwrap(np.arctan2(N[:,2],N[:,0]))
    sign=float(np.sign(np.median(np.diff(theta))))
    ab=sign*(theta-theta[0]);raw_a=1+deriv(ab-beta)
    ns=k[:,None]*W[:,1]+(J*m)[:,None]*W[:,2]
    shape_a=sign*(N[:,0]*ns[:,2]-N[:,2]*ns[:,0])/(np.sum(N[:,[0,2]]**2,axis=1)*sigma)
    prelim=dict(grid=n,chart=which,raw_longitude_min=float(raw_a.min()),shape_longitude_min=float(shape_a.min()),
                 norm_angular_derivative_error=old,longitude_winding=sign,shape_winding=float(shape_a.mean()),
                 circumference=J*P,positive_metric_meridian_length=L)
    if which=='integrated':
        ap=shape_a/shape_a.mean();ab=beta+primitive(ap-1)
    else:ap=raw_a
    if ap.min()<=0:
        print('UNAVAILABLE_GAUSS_LONGITUDE_OF_THE_SAVED_FULL_RIM',json.dumps(prelim),flush=True)
        return
    w0=1-N[:,1];ca=(ap*w0).mean()
    mean_u=beta+primitive(ap*w0/ca-1)
    d1=beta-ab;d2=mean_u-ab;d3=-sigma*L*q/(2*J)
    d1p=1-ap;d2p=ap*(w0/ca-1);d3p=deriv(d3)
    power=max(512,int(np.ceil(16/ap.min())))
    shear=max(1000000,int(np.ceil((14*abs(d3p).max())**2)))
    A=1/(power+1);C=np.exp(betaln(shear+1,1.5))
    rs=[d1p/ap,d2p/ap,d3p/ap];dr=[deriv(v) for v in rs]
    er=np.column_stack((np.cos(theta[0]+sign*ab),np.zeros(n),np.sin(theta[0]+sign*ab)))
    ep=np.column_stack((-er[:,2],np.zeros(n),er[:,0]))
    ey=np.array([0.,1.,0.])
    ort=np.sign(np.median(np.sum(np.cross(W[:,1],W[:,2])*N,axis=1)))
    ts=np.unique(np.r_[np.linspace(.00001,1,161 if n<=2048 else 321),
                       1-np.geomspace(1.e-9,.1,101 if n<=2048 else 181),1.])
    vals=[];ds=[];us=[];ubs=[];uts=[];js=[];worst=[np.inf,np.inf,0.,0.]
    for t in ts:
        tau=2*t*t-t**4;tau=np.clip(tau,0,1);tau_t=4*t*(1-t*t)
        b=30*tau**2*(1-tau)**2;bt=60*tau*(1-tau)*(1-2*tau)*tau_t
        bi=tau**3*(10-15*tau+6*tau*tau)
        a=tau**power-A*b;ai=tau**(power+1)*A-A*bi
        at=power*tau**(power-1)*tau_t-A*bt
        f=(1-t*t)*tau**shear-C*b;fi=C*(betainc(shear+1,1.5,tau)-bi)
        ft=-2*t*tau**shear+(1-t*t)*shear*tau**(shear-1)*tau_t-C*bt
        u=ab+a*d1+b*d2+f*d3;ub=ap+a*d1p+b*d2p+f*d3p;ut=at*d1+bt*d2+ft*d3
        w=ca*(tau+ai*rs[0]+bi*rs[1]+fi*rs[2])
        wb=ca*(ai*dr[0]+bi*dr[1]+fi*dr[2]);wt=ca*tau_t*ub/ap
        if min(ub)<=0 or min(w)<=0 or max(w)>=2:
            print('FAILED_WHOLE_POSITIVE_GAUSS_REGISTRATION',json.dumps(dict(**prelim,t=t,
                  min_u_beta=float(ub.min()),min_w=float(w.min()),max_w=float(w.max()),power=power,shear=shear)),flush=True)
            return
        sh=np.sqrt(w*(2-w));nn=sh[:,None]*er+(1-w)[:,None]*ey
        nw=((1-w)/sh)[:,None]*er-ey
        nb=wb[:,None]*nw+(sh*sign*ap)[:,None]*ep
        nt=wt[:,None]*nw
        jx=L/R*(t-(2/3)*c*t**3+(1/5)*c*t**5)
        aN=sigma*nb/(jx*ub)[:,None];bN=-(nt-(ut/ub)[:,None]*nb)/L
        W0=aN-ort*np.cross(nn,bN);den=np.linalg.norm(W0,axis=1)
        if min(den)<1e-11:raise ArithmeticError('signed polar coframe vanished')
        T=W0/den[:,None];V=ort*np.cross(nn,T)
        Xt=(jx*ut/sigma)[:,None]*T-L*V;Xb=(jx*ub/sigma)[:,None]*T
        splus=(den+np.linalg.norm(aN+ort*np.cross(nn,bN),axis=1))/2
        worst=[min(worst[0],float(ub.min())),min(worst[1],float(den.min())),
               max(worst[2],float(splus.max())),max(worst[3],float(abs(np.sum(np.cross(aN,bN)*nn,axis=1)*ort-
                       (4*c*(1-t*t)/(L**2*(1-(2/3)*c*t*t+(1/5)*c*t**4)))*ca/c).max()))]
        vals.append(Xt);ds.append(Xb);us.append(u);ubs.append(ub);uts.append(ut);js.append(jx)
    Xt=np.array(vals);Xb=np.array(ds);u=np.array(us);ub=np.array(ubs);ut=np.array(uts);js=np.array(js)
    integ=cumulative_trapezoid(Xt,ts,axis=0,initial=0)
    rawX=W[None,:,0,:]+integ-integ[-1]
    pole=rawX[0]-ts[0]*Xt[0]
    P0=pole.mean(axis=0);P0[[0,2]]=0
    spread=np.linalg.norm(pole-P0,axis=1)
    # A positive-width interpolation closes the pole exactly at the continuum level
    # when the exact radial integral replaces quadrature. It leaves the original whole rim in place.
    take=1-smooth((ts-.16)/.48)
    X=rawX-take[:,None,None]*(pole-P0)[None]
    measured=np.empty((len(ts),4))
    xt=np.gradient(X,ts,axis=0,edge_order=2)
    # Use a separate spectral derivative of actual XYZ; do not substitute the coframe.
    for i,t in enumerate(ts):
        xb=deriv(X[i]);E=sigma*xb/(js[i]*ub[i])[:,None]
        Vc=-(xt[i]-(ut[i]/ub[i])[:,None]*xb)/L
        G=np.empty((n,2,2))
        G[:,0,0]=np.einsum('ij,ij->i',E,E);G[:,0,1]=G[:,1,0]=np.einsum('ij,ij->i',E,Vc)
        G[:,1,1]=np.einsum('ij,ij->i',Vc,Vc);ev=np.linalg.eigvalsh(G)
        measured[i]=[ev[:,0].min(),ev[:,1].max(),np.linalg.norm(xb-Xb[i],axis=1).max(),
                     np.linalg.norm(deriv(rawX[i])-Xb[i],axis=1).max()]
    interior=(ts>.02)&(ts<1-1e-7)
    # End-point orientation and derivative data remain independently visible in the receipt.
    report=dict(**prelim,gauss_measure_from_rim=float(ca),gauss_measure_from_intrinsic_metric=float(c),
        relative_mass_error=float(ca/c-1),polar_axis_position=P0.tolist(),raw_pole_RMS=float(np.sqrt(np.mean(spread**2))),
        raw_pole_max=float(spread.max()),min_material_longitude_jac=worst[0],min_polar_factor_denominator=worst[1],
        max_gauss_map_singular_value=worst[2],pointwise_area_ratio_identity_error=worst[3],cutoff_power=power,
        shear_power=shear,rim_T_error=float(np.linalg.norm(T-W[:,1]/J,axis=1).max()),
        rim_V_error=float(np.linalg.norm(V-W[:,2],axis=1).max()),projected_disk_min_G=float(measured[interior,0].min()),
        projected_disk_max_G=float(measured[interior,1].max()),raw_primitive_angular_error=float(measured[interior,3].max()),
        radial_quadrature_rows=len(ts),certified_exact_cap=False)
    print('ENTIRE_PARABOLIC_RIM_AND_POSITIVE_GAUSS_CAP_RESULT',json.dumps(report),flush=True)
    name=f'whole-positive-Gauss-cap-and-its-actual-primitive-{which}-{n}'
    np.savez_compressed(out/(name+'.npz'),material_boundary_angle=beta,radial_nodes=ts,
        raw_pole=pole,pole=P0,projected_world_subsample=X[::3,::max(1,n//512)],bending_primitive_t=Xt[::3,::max(1,n//512)],
        curvature_normal_azimuth=ab,weighted_inverse_mean=mean_u,arc_length_map=u[::3,::max(1,n//512)],
        checked_radial_spectrum=measured,period=P,waist_end_J=J,waist_end_Jprime=j,positive_meridian_length=L)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    for n in (2048,4096):
        path=member(root/str(cfg['parent_archive']),f'complete-nonconstant-curvature-saddle-and-cone-{n}.npz')
        if n==2048:run(path,n,'round_control',out)
        for chart in ('raw','integrated'):run(path,n,chart,out)


if __name__=='__main__':main()
