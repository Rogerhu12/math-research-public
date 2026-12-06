"""Use the exact Euclidean-period primitive and a bracketed ruling foot for stored non-radial positive outlets."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.signal import resample
import nonradial as lib

def primitive(u,P,p):
    n=len(u);m=p.mean();freq=np.fft.fftfreq(n,1/n)
    if min(abs(m+freq))<.25:raise ArithmeticError('small developed rotation denominator')
    b=np.fft.fft(p-m);b[1:]/=1j*freq[1:];b[0]=0;b[len(u)//2]=0
    chi=np.fft.ifft(b).real
    A=1j*P*np.exp(1j*chi)
    B=np.fft.ifft(np.fft.fft(A)/(1j*(freq+m)))
    # Oversampling the periodic amplitudes gives the lift arbitrarily many turns
    # without extending or interpolating the non-periodic developed positions.
    nu=len(u)*8
    v=np.arange(nu)*2*np.pi/nu
    cw=lib.periodic(v,resample(chi,nu))
    bw=lib.periodic(v,resample(B,nu))
    e=lambda x:np.exp(1j*(m*x+cw(x)))
    g=lambda x:np.exp(1j*m*x)*bw(x)
    check=np.max(abs(lib.D(B)+1j*m*B-A))
    # D for real data returns real, use full complex transform for this check.
    check=np.max(abs(np.fft.ifft(1j*freq*np.fft.fft(B))+1j*m*B-A))
    if check>1e-9:raise ArithmeticError(('developed curve primitive',check))
    return e,g
def fixed_foot(u,data,zgrid):
    P,p,S,G=data;m,k=S[:,1:].T;beta=m/k;A=p*(1+beta**2)-lib.D(beta)
    e,g=primitive(u,P,p)
    # Interpolate beta as the quotient of the separate analytic shape entries.
    # It has far narrower complex singularities than either entry.
    N=len(u);dense=8*N;vv=np.arange(dense)*2*np.pi/dense
    mm,kk,pp,ps=[resample(v,dense) for v in (m,k,P,p)]
    densebeta=mm/kk
    AA=ps*(1+densebeta**2)-(lib.D(mm)*kk-mm*lib.D(kk))/kk**2
    source=lib.periodic(vv,np.column_stack([pp,ps,densebeta,AA,kk,resample(G,dense,axis=0).reshape(dense,12)]))
    E=e(u)
    def rhs(z,y):
        v=y;d=e(v)/E
        sr=d.real-beta*d.imag
        if sr.min()<.98:raise ArithmeticError('backward material radius')
        f=source(v)
        return (-d.imag-beta*d.real)/((f[:,0]+z*f[:,1])*sr)
    sol=solve_ivp(rhs,(0,max(zgrid)),u,t_eval=zgrid,method='DOP853',rtol=2e-11,atol=2e-12,max_step=.025)
    if not sol.success:raise ArithmeticError(sol.message)
    du=2*np.pi/N;fields=[]
    for z,v in zip(zgrid,sol.y.T):
        theta=np.r_[v,v[0]+2*np.pi]
        if np.min(np.diff(theta))<=0:raise ArithmeticError('unregistered material order')
        tgt=v[0]+np.mod(u-v[0],2*np.pi)
        j=np.clip(np.searchsorted(theta,tgt,side='right')-1,0,N-1)
        offset=u-tgt
        target=g(u)+z*e(u)
        def equation(x):
            f=source(x)
            rest=(target-g(x))/e(x)
            return rest.imag+f[:,2]*rest.real,rest.real
        low=(j-1)*du+offset;high=(j+2)*du+offset
        vl,_=equation(low);vr,_=equation(high)
        if np.min(vl)<-1e-10 or np.max(vr)>1e-10:raise ArithmeticError(('local material foot bracket',z,vl.min(),vr.max()))
        for _ in range(54):
            w=(low+high)/2;value,l=equation(w)
            low=np.where(value>=0,w,low);high=np.where(value<0,w,high)
        w=(low+high)/2;value,l=equation(w)
        if np.max(abs(value))>5e-11 or l.min()<-1e-11:raise ArithmeticError('physical incidence')
        f=source(w);P0,p0,b0,A0,k0=f[:,:5].T
        F,Er,T,Nr=np.moveaxis(f[:,5:].reshape(N,4,3),1,0)
        X=F+l[:,None]*(Er-b0[:,None]*T)
        D=e(u)/e(w);co,si=D.real,D.imag
        E1=co[:,None]*Er+si[:,None]*T;T1=-si[:,None]*Er+co[:,None]*T
        jac=P0+l*A0
        if np.min(jac)<=0:raise ArithmeticError('singular ruled development')
        h=k0*P0/jac;nr=b0*co+si;nt=co-b0*si
        S1=np.stack([h*nr**2,h*nr*nt,h*nt**2],axis=1)
        G1=np.stack([X,E1,T1,Nr],axis=1);P1=P+p*z
        fields.append(dict(P=P1,p=p,S=S1,G=G1,six=lib.six(P1,p,S1,G1),z=z,feet=w,jac=jac))
    return fields

def main(folder,out):
    out=Path(out);out.mkdir(exist_ok=True,parents=True)
    rows=[]
    for width in (.003,.012):
        for targetN in [384,768]:
            base=None
            for j in range(5):
                file=Path(folder)/f'width-{width}-phase-{j}.npz'
                z=np.load(file)
                u=z['u'][::768//targetN];zgrid=z['z'];it=len(z['transition'])-1
                P=z['shared_P'][it];p=(z['shared_P'][-1]-P)/zgrid[-1]
                data=[v[::768//targetN] for v in [P,p,z['S'][it],z['G'][it]]]
                fields=fixed_foot(u,data,zgrid)
                G=np.stack([x['G'] for x in fields]);S=np.stack([x['S'] for x in fields]);six=np.stack([x['six'] for x in fields])
                tau=float(z['time']);shift=round(tau*targetN/(2*np.pi))
                if base is None:base=G
                direct=np.linalg.norm(G-np.roll(base,-shift,axis=1)@lib.rotation(-tau).T,axis=-1).max(axis=1)
                reads=[lib.field_read(x) for x in fields]
                row=dict(width=width,N=targetN,j=j,position_jet_residual=max(v['angular'] for v in reads),
                         gram=max(v['gram'] for v in reads),peak_kappa=max(v['kappa'] for v in reads),
                         X_conjugate_residual=float(direct[-1,0]),N_conjugate_residual=float(direct[-1,3]),
                         new_screens=[lib.flat.lower_screen(x['G'][:,0],x['G'][:,3]) for x in fields])
                if targetN==384:
                    np.save(out/f'coarse-{width}-{j}.npy',G)
                else:
                    pr=out/f'coarse-{width}-{j}.npy'
                    coarse=np.load(pr);pr.unlink()
                    row['label_refinement']=float(np.linalg.norm(G[:,::2,0]-coarse[:,:,0],axis=-1).max())
                    np.savez_compressed(out/f'exact-foot-width-{width}-phase-{j}.npz',u=u,z=zgrid,S=S,G=G,six=six,
                                         foot=np.stack([x['feet'] for x in fields]),P=np.stack([x['P'] for x in fields]),
                                         radial_speed=p,tau=tau)
                rows.append(row)
                print('REGISTERED_NONRADIAL',json.dumps(row),flush=True)
    (out/'registered-nonradial-motion.json').write_text(json.dumps(rows,allow_nan=False,indent=2))
if __name__=='__main__':main(*sys.argv[1:])
