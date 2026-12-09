"""Whole mixed-sign periodic Gauss-Codazzi experiment on moving analytic waists."""
import argparse
import json
import numpy as np
from r940_change_the_entire_polar_outline_and_the_physical_parabolic_latitude_in_the_equal_area_sphere_family import nodes


def oval_samples(t,nfine,x):
    cv,_,_=nodes(t,nfine)
    s,k,_,_,_=cv
    return np.interp(x*s[-1],s,k),s[-1]


def develop(cfg,N,nfine,steps,t,strength):
    u=np.arange(N)/N
    k,P=oval_samples(t,nfine,u)
    lo,_=oval_samples(cfg['phases'][0],nfine,u)
    hi,_=oval_samples(cfg['phases'][-1],nfine,u)
    freq=2*np.pi*np.fft.fftfreq(N,d=P/N)
    smooth=np.exp(-.5*(cfg['smoothing']*freq)**2)
    def heat(q):
        q=(q+np.roll(q,N//2))/2
        return np.fft.ifft(np.fft.fft(q)*smooth).real
    floor=heat(np.minimum(lo,hi))
    k=heat(k)
    k*=2*np.pi/(P*k.mean())
    if min(k.min(),floor.min())<=0:
        raise ArithmeticError('input angular curvature lost positivity')
    derivative=1j*freq
    derivative[N//2]=0.
    def ds(q):
        return np.fft.ifft(derivative.reshape((N,)+(1,)*(q.ndim-1))*np.fft.fft(q,axis=0),axis=0).real
    def primitive(q):
        freq_safe=derivative.copy()
        freq_safe[[0,N//2]]=1.
        Q=np.fft.fft(q,axis=0)/freq_safe.reshape((N,)+(1,)*(q.ndim-1))
        Q[[0,N//2]]=0.
        return np.fft.ifft(Q,axis=0).real
    phi=2*np.pi*u+primitive(k-k.mean())
    E=np.stack([np.cos(phi),np.zeros(N),np.sin(phi)],axis=1)
    F=primitive(E)
    V=np.zeros_like(F);V[:,1]=1.
    normal=np.stack([np.sin(phi),np.zeros(N),-np.cos(phi)],axis=1)
    state=np.column_stack([k,0*k,F,E,V,normal])
    a=cfg['transition']
    L=strength*floor**2
    def coefficients(v):
        J=1.+L*(a*v**3/6-v**4/12)
        Jv=L*(a*v*v/2-v**3/3)
        K=L*v*(v-a)/J
        return J,Jv,K
    def second(v,S):
        J,Jv,K=coefficients(v)
        k=S[:,0];m=S[:,1]
        n=(K+m*m)/k
        return J,Jv,K,k,m,n
    def rhs(v,S):
        J,Jv,K,k,m,n=second(v,S)
        E=S[:,5:8]; V=S[:,8:11]; B=S[:,11:14]
        return np.column_stack([ds(m)/J+(Jv/J)*(n-k),
                                ds(n)/J-2*(Jv/J)*m,V,
                                -m[:,None]*B,-n[:,None]*B,
                                m[:,None]*E+n[:,None]*V])
    def report(v,S):
        J,Jv,K,k,m,n=second(v,S)
        F=S[:,2:5];E=S[:,5:8];V=S[:,8:11];B=S[:,11:14]
        Fs=ds(F)
        g00=np.sum(Fs*Fs,axis=1)/J**2-1
        g01=np.sum(Fs*V,axis=1)/J
        g11=np.sum(V*V,axis=1)-1
        eig=np.abs((g00+g11)/2)+np.hypot((g00-g11)/2,g01)
        km=np.abs((k+n)/2)+np.hypot((k-n)/2,m)
        Fs_unit=Fs/np.linalg.norm(Fs,axis=1)[:,None]
        Kg_bnd=np.sum(ds(Fs_unit)*V,axis=1)/np.linalg.norm(Fs,axis=1)
        return dict(v=float(v),min_k=float(k.min()),max_abs_principal=float(km.max()),
                    max_relative_gram=float(eig.max()),Fs_defect=float(np.linalg.norm(Fs-J[:,None]*E,axis=1).max()),
                    Vs_defect=float(np.linalg.norm(ds(V)-Jv[:,None]*E+(J*m)[:,None]*B,axis=1).max()),
                    physical_kg_defect=float(np.abs(Kg_bnd+Jv/J).max()),
                    physical_parabolic_height_swing=float(np.ptp(F[:,1])),
                    inward_support=float(np.sum(B*(F+np.array([0,.1,0])-.82*B),axis=1).min()),
                    extrinsic_rank_error=float(np.abs(np.sum(E*V,axis=1)).max()))
    dz=cfg['width']/steps
    idx=round(a/dz)
    if abs(idx*dz-a)>1e-13:
        raise ValueError('transition must be a checked station')
    metrics=[]
    saved=[]
    for i in range(steps+1):
        v=dz*i
        if i%max(1,steps//20)==0 or i in [idx,steps]:
            if not np.isfinite(state).all() or np.min(state[:,0])<=0:
                raise ArithmeticError('periodic development broke angular rank')
            metrics.append(report(v,state))
        if i in [0,idx,steps]:
            saved.append(state.copy())
        if i==steps:
            break
        r1=rhs(v,state)
        r2=rhs(v+dz/2,state+dz*r1/2)
        r3=rhs(v+dz/2,state+dz*r2/2)
        r4=rhs(v+dz,state+dz*r3)
        state+=dz*(r1+2*r2+2*r3+r4)/6
    return dict(phase=t,lambda_value=strength,N=N,period=P,
                total_negative_mass=float(P*a**3*L.mean()/6),
                common_parabolic_length=float(P*coefficients(a)[0].mean()),
                maximal_full_gram=max(q['max_relative_gram'] for q in metrics),
                max_r_abs_principal=.82*max(q['max_abs_principal'] for q in metrics),
                max_frame_integrability=max(q['Vs_defect'] for q in metrics),
                minimum_support=min(q['inward_support'] for q in metrics),
                parabolic=next(q for q in metrics if abs(q['v']-a)<1e-13),
                outer=metrics[-1]),np.stack(saved),L


def main():
    cli=argparse.ArgumentParser()
    cli.add_argument('config')
    cli.add_argument('--out',required=True)
    args=cli.parse_args()
    with open(args.config,encoding='utf8') as f:
        cfg=json.load(f)
    result=[]
    for N,nfine,steps in cfg['resolutions']:
        for strength in cfg['strengths']:
            for i,t in enumerate(cfg['phases']):
                try:
                    q,field,L=develop(cfg,N,nfine,steps,t,strength)
                    print('WHOLE_COMMON_PARABOLIC_COLLAR',json.dumps(q),flush=True)
                    np.savez_compressed(f'{args.out}/state-{N}-{strength}-{i}.npz',field=field,L=L)
                except (ArithmeticError,ValueError) as exc:
                    q=dict(phase=t,lambda_value=strength,N=N,failed=str(exc))
                    print('WHOLE_COMMON_PARABOLIC_COLLAR_FAILURE',q,flush=True)
                result.append(q)
                with open(args.out+'/summary.json','w',encoding='utf8') as f:
                    json.dump(result,f,indent=2)


if __name__=='__main__':
    main()
