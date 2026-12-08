"""Price the actual complete positive disk in world coordinates, starting from all incoming Cauchy rim data."""
import json,sys
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import polar
from joined_material import member


def spectral(x):
    return np.fft.rfft(x,axis=0)/len(x)


def values(c,n):
    return np.fft.irfft(c*n,n=n,axis=0)


def radial(t,c):
    t=np.asarray(t)
    x,w=leggauss(32)
    v=t[...,None]+(1-t[...,None])*(1+x)/2
    poly=1-2*c*v*v/3+c*v**4/5
    smooth_v=c*v*(2/3-v*v/5)/poly
    rho=t*np.exp(-(1-t)*np.sum(w*smooth_v,axis=-1)/2)
    f=t*(1-2*c*t*t/3+c*t**4/5)
    return rho,f


def world_coefficients(W,R,J,c,L):
    n=len(W);degrees=np.arange(n//2+1)[:,None]
    A=spectral(W[:,0]);d=-spectral(W[:,2]);dd=spectral(W[:,5])
    boundary_radius=R*J;first=boundary_radius*d
    second=boundary_radius**2*dd-c*first
    # f'(1)=1-c, hence 1-f'(1)=c.
    coeff=np.zeros((5,len(degrees),3),complex)
    coeff[0]=A;coeff[1]=(degrees*A-first)/2
    coeff[2]=(second-degrees*(degrees-1)*A+(4*degrees+2)*coeff[1])/8
    return coeff,first-degrees*A


def center_adjusted(original,lam,K,height,aspect):
    C=original.copy()
    frame=np.stack([2*C[:,1].sum(0).real,-2*C[:,1].sum(0).imag],axis=1)
    frame[1,:]=0.;q,_=polar(frame)
    if np.linalg.matrix_rank(frame)!=2:raise ArithmeticError('singular nominal center trial')
    C[3,1]=lam*(q[:,0]-1j*q[:,1])/2-C[:,1].sum(0)
    k1=np.sqrt(K)*np.exp(aspect);k2=np.sqrt(K)*np.exp(-aspect)
    y=np.array([0.,1.,0.])
    S=C[:,0].sum(0);u=height*y-S
    initial_radial=-np.einsum('i,ij->j',np.arange(5),C[:,0])
    v=-lam**2*(k1+k2)*y/4-initial_radial
    C[4,0]=-v-3*u;C[3,0]=u-C[4,0]
    C[3,2]=-lam**2*(k1-k2)*y/8-C[:,2].sum(0)
    return C


def field(C,rho):
    # Fourier coefficients of F, rho*F_rho, rho^2*F_rhorho. Full at the boundary as well.
    n=np.arange(C.shape[1])[:,None];s=1-rho*rho
    b=sum(C[j]*s**j for j in range(5))
    bs=sum(j*C[j]*s**(j-1) for j in range(1,5))
    bss=sum(j*(j-1)*C[j]*s**(j-2) for j in range(2,5))
    rn=rho**n
    x=rn*b
    v=rn*(n*b-2*rho*rho*bs)
    vv=rn*(n*(n-1)*b-(4*n+2)*rho*rho*bs+4*rho**4*bss)
    return (x,1j*n*x,v,-n*n*x,1j*n*v,vv)


def source_lower(data,c,L,r):
    n=np.arange(len(data));t,w=leggauss(384)
    t=(1+t)/2;w=w/2
    rho,f=radial(t,c);a=L*f
    mass=L*w*a;K=4*c*(1-t*t)/(L**2*(1-2*c*t*t/3+c*t**4/5))
    denom=np.exp(2*np.outer(np.log(rho),n)).T@mass
    un=np.sum(abs(data)**2,axis=1)/denom
    un[1:-1]*=2
    return dict(required_per_2pi=float(un.sum()),allowed_per_2pi=float(mass@((1/r+r*K)**2)),
                largest_modes=np.argsort(-un)[:8].tolist(),contributions=np.sort(un)[-8:][::-1].tolist(),
                source_moment_first_129=un[:129].tolist())


def price(C,W,ts,rhos,f,L,J,R,idx,stash=False):
    n=len(W);M=np.arange(n//2+1)[:,None]
    errs=[];jets=[];base_max=0.;rankmin=np.inf;logmax=0.;curv=0.;detmin=np.inf;maxdist=0.;flags=0;kk=[]
    for i,(t,rho,ft) in enumerate(zip(ts,rhos,f)):
        fc=field(C,float(rho))
        if stash:
            A=np.stack([values(a,n) for a in fc],axis=1)
        else:
            A=np.stack([values(a,n)[idx] for a in fc],axis=1)
        X,U,V,UU,UV,VV=A.transpose(1,0,2)
        a=L*ft
        E=U/a;B=V/a
        area=np.cross(E,B);area_abs=np.linalg.norm(area,axis=1)
        N=area/np.maximum(area_abs,1e-25)[:,None]
        G=np.stack([np.sum(E*E,axis=1),np.sum(E*B,axis=1),np.sum(B*B,axis=1)],axis=-1)
        hi=.5*(G[:,0]+G[:,2]+np.hypot(G[:,0]-G[:,2],2*G[:,1]))
        lo=area_abs**2/np.maximum(hi,1.e-30)
        gmax=max(abs(np.log(np.maximum(lo,1.e-40))).max(),abs(np.log(np.maximum(hi,1.e-40))).max())
        qb=np.stack([np.sum(d*N,axis=1)/a**2 for d in (UU,UV,VV)],axis=-1)
        den=np.maximum(area_abs**2,1.e-24)
        kdet=(qb[:,0]*qb[:,2]-qb[:,1]**2)/den
        tr=(G[:,2]*qb[:,0]+G[:,0]*qb[:,2]-2*G[:,1]*qb[:,1])/den
        eig=.5*(abs(tr)+np.sqrt(np.maximum(0.,tr*tr-4*kdet)))
        dnorm=2*np.linalg.norm(X,axis=1).max()
        row=[gmax,lo.min(),hi.max(),eig.max(),kdet.min(),dnorm,area_abs.min()]
        errs.append(row);rankmin=min(rankmin,lo.min());logmax=max(logmax,gmax);curv=max(curv,eig.max())
        maxdist=max(maxdist,dnorm);detmin=min(detmin,kdet.min());flags+=np.count_nonzero(kdet<=0)
        if stash:jets.append(A[::max(1,n//256)])
    er=np.array(errs)
    rep=dict(log_peak=float(logmax),gram_min=float(rankmin),gram_max=float(er[:,2].max()),
             principal_curvature_max=float(curv),gauss_curvature_min=float(detmin),
             nonpositive_observations=int(flags),twice_max_radius=float(maxdist),
             worst_curvature_t=float(ts[er[:,3].argmax()]),min_world_jac=float(er[:,6].min()))
    if stash:
        fc=field(C,1.)
        X,U,V,UU,UV,VV=[values(a,n) for a in fc]
        ratio=R*J
        # 1-f'(1)=c for this exact polynomial profile.
        ca=(15./7)*(1-ratio/L)
        rep['rim_position_error']=float(np.linalg.norm(X-W[:,0],axis=1).max())
        rep['rim_first_normal_parameter_error']=float(np.linalg.norm(V/ratio+W[:,2],axis=1).max())
        rep['rim_second_normal_parameter_error']=float(np.linalg.norm((VV+ca*V)/ratio**2-W[:,5],axis=1).max())
        rep['input_rim_consistency_Xu']=float(np.linalg.norm(U-R*W[:,1],axis=1).max())
        rep['input_rim_consistency_mixed']=float(np.linalg.norm(UV/ratio+R*W[:,4],axis=1).max())
    return rep,np.array(jets),er


def run(raw,n,out):
    with np.load(raw) as z:
        R=float(z['period'])/(2*np.pi);J=float(z['cone_initial_J']);c=1+R*float(z['cone_initial_Jprime'])
        W=z['cone_initial_six'];N=z['world_outward'][-1]
    L=R*J/(1-7*c/15);K0=4*c/L**2
    st,wt=leggauss(48);v=(st+1)/2
    lam=L*np.exp(np.sum(wt*c*v*(2/3-v*v/5)/(1-2*c*v*v/3+c*v**4/5))/2)
    rawC,data=world_coefficients(W,R,J,c,L)
    dual=source_lower(data,c,L,.941)
    print('TRUE_POSITIVE_CAP_CAUCHY_DATA_AND_ALL_HARMONIC_SOURCE_MOMENTS',n,json.dumps({k:v for k,v in dual.items() if k!='source_moment_first_129'}),flush=True)
    small=np.unique(np.r_[np.linspace(.0001,1,49),1-np.geomspace(1.e-7,.1,24)])
    rho,f=radial(small,c)
    summaries=[]
    for height in (3.3,3.7,4.1,4.45,4.7):
        for a in (-.9,-.45,0.,.45,.9):
            ctrl=center_adjusted(rawC,lam,K0,height,a)
            rep,_,_=price(ctrl,W,small,rho,f,L,J,R,np.arange(0,n,12))
            summaries.append(dict(height=height,aspect=a,**rep))
    # A valid finite optimum needs an actual immersion and the prescribed curvature.
    # Score orders physical overages together with logarithmic metric error, without identifying them.
    def merit(r):
        return (r['log_peak']+np.log1p(.941*r['principal_curvature_max'])+max(0.,r['twice_max_radius']-9.62))
    best=min(summaries,key=merit)
    C=center_adjusted(rawC,lam,K0,best['height'],best['aspect'])
    ts=np.unique(np.r_[np.linspace(.0001,1,193 if n==2048 else 289),1-np.geomspace(1e-8,.15,96)])
    rs,fs=radial(ts,c)
    rep,alljets,rows=price(C,W,ts,rs,fs,L,J,R,np.arange(n),True)
    rep.update(grid=n,height=best['height'],aspect=best['aspect'],C=c,R=R,L=L,center_scale=lam,
               selection=summaries,dual={k:v for k,v in dual.items() if k!='source_moment_first_129'})
    pref=f'complete-world-cap-from-both-material-boundary-jets-and-its-closed-pole-{n}'
    (out/(pref+'.json')).write_text(json.dumps(rep))
    np.savez_compressed(out/(pref+'.npz'),cartesian_fourier_polynomial=C,rim_six=W,rim_normal=N,
                        true_cap_constants=[c,R,J,L,lam],radial_nodes=ts,conformal_radius=rs,
                        sampled_world_six=alljets,all_row_price=rows,material_angle_ids=np.arange(0,n,max(1,n//256)),
                        lower_bound_modes=dual['source_moment_first_129'])
    print('ACTUAL_COMPLETE_WORLD_CAP_FROM_ALL_THREE_BOUNDARY_TRACES',json.dumps({k:v for k,v in rep.items() if k!='selection'}),flush=True)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    for n in (2048,4096):
        raw=member(root/str(cfg['parent_archive']),f'complete-nonconstant-curvature-saddle-and-cone-{n}.npz')
        run(raw,n,out)


if __name__=='__main__':main()
