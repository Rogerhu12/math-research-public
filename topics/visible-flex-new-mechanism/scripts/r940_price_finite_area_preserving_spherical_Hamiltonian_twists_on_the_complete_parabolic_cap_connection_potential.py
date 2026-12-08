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


def polar(N,A,B,orientation):
    m=A-orientation*np.cross(N,B)
    den=np.linalg.norm(m,axis=-1)
    if den.min()<1e-12:raise ArithmeticError('zero trace polar factor')
    T=m/den[...,None];V=orientation*np.cross(N,T)
    largest=.5*(den+np.linalg.norm(A+orientation*np.cross(N,B),axis=-1))
    return T,V,den,largest


def hjet(v,threshold):
    width=1-threshold
    y=np.maximum((v-threshold)/width,0.)
    return width*y**5,5*y**4,20*y**3/width


def around(X,axis,C,S):
    return C[...,None]*X+S[...,None]*np.cross(axis,X)+((1-C)*np.sum(axis*X,axis=-1))[...,None]*axis


def apply(N,A,B,T,V,psi,axis,thr,step,orientation):
    dot=N@axis;h,hp,hpp=hjet(dot,thr)
    chi=-orientation*step*hp
    cs,ss=np.cos(chi),np.sin(chi)
    tang=np.cross(axis,N);chi2=-orientation*step*hpp
    newN=around(N,axis,cs,ss)
    newA=around(A+(chi2*(A@axis))[...,None]*tang,axis,cs,ss)
    newB=around(B+(chi2*(B@axis))[...,None]*tang,axis,cs,ss)
    rigidT=around(T,axis,cs,ss);rigidV=orientation*np.cross(newN,rigidT)
    newT,newV,den,k=polar(newN,newA,newB,orientation)
    angle=np.arctan2(np.sum(newT*rigidV,axis=-1),np.sum(newT*rigidT,axis=-1))
    newpsi=psi+angle+step*(h-dot*hp)
    return newN,newA,newB,newT,newV,newpsi,den,k


def summary(psi,weights,k):
    mn=(psi*weights).sum()/weights.sum();v=psi-mn
    return (float(np.sqrt(np.sum(weights*v*v)/weights.sum())),float(np.max(abs(v))),
            float(np.max(k)),float(np.sqrt(np.sum(weights*np.maximum(k-1/.941,0)**2)/weights.sum())))


def read_full(raw,stored,n,which):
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
    with np.load(stored) as cache:
        ts=cache['radial_nodes']
        if np.max(abs(cache['curvature_normal_azimuth']-ab))>1e-10 or np.max(abs(cache['weighted_inverse_mean']-mean_u))>1e-10:
            raise ArithmeticError('different saved Gauss registration')
    NN=[];AA=[];BB=[];phase=[];UL=[];UB=[];GG=[];UBT=[];quad=[];radial=[]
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
            raise ArithmeticError(('stored chart failed restored positivity',t))
        sh=np.sqrt(w*(2-w));nn=sh[:,None]*er+(1-w)[:,None]*ey
        nw=((1-w)/sh)[:,None]*er-ey
        nb=wb[:,None]*nw+(sh*sign*ap)[:,None]*ep
        nt=wt[:,None]*nw
        jx=L/R*(t-(2/3)*c*t**3+(1/5)*c*t**5)
        aN=sigma*nb/(jx*ub)[:,None];bN=-(nt-(ut/ub)[:,None]*nb)/L
        T,V,den,kmax=polar(nn,aN,bN,ort)
        e0=sign*ep
        gam=np.arctan2(np.sum(T*ort*np.cross(nn,e0),axis=-1),np.sum(T*e0,axis=-1))
        pr=gam+(-1+ca*tau)*(a*d1+b*d2+f*d3)-ca*(ai*d1+bi*d2+fi*d3)
        NN.append(nn);AA.append(aN);BB.append(bN);phase.append(pr)
        UL.append(ut);UB.append(ub);radial.append(jx)
    NN,AA,BB,phase,UL,UB,radial=map(np.asarray,(NN,AA,BB,phase,UL,UB,radial))
    phase=np.unwrap(np.unwrap(phase,axis=1),axis=0)
    weights=np.gradient(ts)[:,None]*radial[:,None]*UB
    return NN,AA,BB,phase,UL,UB,radial,weights,ort,ts,sigma,L,W,N,ca,c


def solve(raw,stored,n,which,out):
    z=read_full(raw,stored,n,which)
    N,A,B,psi,ut,ub,J,weights,ori,ts,sigma,L,W,nb,ca,c=z
    T,V,den,k=polar(N,A,B,ori)
    base=summary(psi,weights,k);history=[];initial=psi.copy();moves=[]
    axes=[]
    for angle,count in ((0.,1),(.38,8),(.76,12),(1.05,16),(1.27,20),(1.42,24)):
        for z in np.arange(count)*2*np.pi/count:
            axis=np.array([np.sin(angle)*np.cos(z),np.cos(angle),np.sin(angle)*np.sin(z)])
            thr=max(np.cos(.84),float(np.max(nb@axis))+.006)
            if thr<.998:axes.append((axis,thr))
    # Independent differential of the actual finite map on a deterministic interior subset.
    test=np.ix_(np.arange(0,len(ts),7),np.arange(0,n,19))
    if axes:
        axis,thr=axes[len(axes)//2]
        inputs=[X[test] for X in (N,A,B,T,V,psi)]
        ds=den[test];dot=inputs[0]@axis;h,hp,hpp=hjet(dot,thr)
        expected=h-dot*hp+hpp*((inputs[1]@axis)*(inputs[3]@axis)+(inputs[2]@axis)*(inputs[4]@axis))/ds
        small=2.e-6
        plus=apply(*inputs,axis,thr,small,ori)[5]
        minus=apply(*inputs,axis,thr,-small,ori)[5]
        fd=float(np.max(abs((plus-minus)/(2*small)-expected)))
        if fd>2e-7:raise ArithmeticError(('finite Gauss-phase derivative',fd))
        print('INDEPENDENT_HAMILTONIAN_POLAR_PHASE_DIFFERENCE',which,n,fd,flush=True)
    # Use sampled columns only to select directions. Every accepted finite twist is priced on the complete restored chart.
    rid=np.unique(np.r_[np.arange(0,len(ts),3),len(ts)-1]);cid=np.arange(0,n,4)
    sub=np.ix_(rid,cid)
    for it in range(12):
        Ns,As,Bs,Ts,Vs,ds,ws,ps=N[sub],A[sub],B[sub],T[sub],V[sub],den[sub],weights[sub],psi[sub]
        wsum=ws.sum();vv=ps-np.sum(ws*ps)/wsum
        cols=[]
        for j,(axis,thr) in enumerate(axes):
            dot=Ns@axis;h,hp,hpp=hjet(dot,thr)
            wr=((As@axis)*(Ts@axis)+(Bs@axis)*(Vs@axis))/ds
            col=h-dot*hp+hpp*wr
            col-=np.sum(ws*col)/wsum
            vcol=np.sum(ws*col*col)/wsum
            if vcol>1e-10:
                slope=float(np.sum(ws*vv*col)/wsum)
                take=float(np.clip(-slope/vcol,-.06,.06))
                cols.append((2*take*slope+take*take*vcol,j,take))
        old=summary(psi,weights,k);ok=False
        for predicted,j,take in sorted(cols)[:4]:
            axis,thr=axes[j]
            for fraction in (1.,.5,.25,.125):
                step=take*fraction
                ans=apply(N,A,B,T,V,psi,axis,thr,step,ori)
                trial=summary(ans[5],weights,ans[7])
                if trial[0]>=old[0]*(1-1e-8) or trial[2]>old[2]*(1+3e-10) or trial[3]>old[3]*1.003+1e-7:
                    del ans
                    continue
                N,A,B,T,V,psi,den,k=ans
                rec=dict(iteration=it+1,axis=axis.tolist(),threshold=thr,coefficient=step,diagnostics=trial)
                history.append(rec);moves.append((axis.tolist(),thr,step));ok=True
                break
            if ok:break
        if not ok:break
    Xs=J[:,None,None]*ub[:,:,None]/sigma*T
    Xt=J[:,None,None]*ut[:,:,None]/sigma*T-L*V
    F=cumulative_trapezoid(Xt,ts,axis=0,initial=0)
    F+=W[None,:,0,:]-F[-1].copy()
    pole=F[0]-ts[0]*Xt[0];pole0=pole.mean(axis=0)
    ang=max(float(np.linalg.norm(deriv(F[i])-Xs[i],axis=1).max()) for i in range(len(ts)) if ts[i]>.02)
    report=dict(grid=n,chart=which,initial=base,final=summary(psi,weights,k),accepted=len(moves),
        raw_pole_radius=float(np.linalg.norm(pole-pole0,axis=1).max()),rim_normal_error=float(np.linalg.norm(N[-1]-nb,axis=1).max()),
        rim_frame_error=float(np.linalg.norm(T[-1]-W[:,1]/(J[-1]),axis=1).max()),
        actual_angular_primitive_error=ang,gauss_mass_error=ca/c-1,active_controls=len(axes),
        phase_range_on_boundary=float(np.ptp(psi[-1])),principal_curvature_status='computed on proposed Gauss differential; realization requires constant phase')
    name=f'positive-cap-Hamiltonian-phase-moves-{which}-{n}'
    (out/(name+'.json')).write_text(json.dumps(dict(report=report,moves=history)))
    np.savez_compressed(out/(name+'.npz'),radial_nodes=ts,phase_stride4=psi[:,::4],
                        old_phase_stride4=initial[:,::4],pole=pole,primitive_world=F[::4,::4],actual_angular_coframe=Xs[::4,::4],
                        normal=N[::4,::4],reference_normal=nb,material_u_t=ut[::4,::4],material_u_beta=ub[::4,::4])
    print('TWELVE_POSSIBLE_EXACT_AREA_PRESERVING_SPHERICAL_TWISTS_ON_THE_COMPLETE_CAP',json.dumps(report),flush=True)
    if history:print('FIRST_AND_LAST_ACCEPTED_NORMAL_CONTROL',json.dumps([history[0],history[-1]]),flush=True)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    for n,which in cfg['retained_charts']:
        case=f'whole-positive-Gauss-cap-and-its-actual-primitive-{which}-{n}.npz'
        stored=member(root/str(cfg['normal_atlas']),case)
        raw=member(root/str(cfg['parent_archive']),f'complete-nonconstant-curvature-saddle-and-cone-{n}.npz')
        solve(raw,stored,n,which,out)


if __name__=='__main__':main()
