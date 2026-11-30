"""Develop a physical switched height patch and compare its six Cartesian fields to the original whole-circle development."""
import argparse,hashlib,json
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson
from angular_edges import diff

def primitive(z):
    n=z.shape[-1];k=np.fft.fftfreq(n,1/n)
    f=np.fft.fft(z,axis=-1);f[...,0]=0;f[...,n//2]=0
    ix=(k!=0)&(k!=-n//2)
    f[...,ix]/=1j*k[ix]
    return np.fft.ifft(f,axis=-1)

def interpolate(z,theta):
    n=z.shape[-1];k=np.fft.fftfreq(n,1/n)
    return (np.fft.fft(z,axis=-1)/n)@np.exp(1j*k[:,None]*theta)

def develop_source(P,Q,r,E,n,theta):
    a=2*np.pi*np.arange(n)/n;m=np.arange(2,49,2)
    p=P[:,0,None]+P[:,1:]@np.cos(m[:,None]*a)
    v=Q@np.sin(m[:,None]*a);vtheta=(Q*m)@np.cos(m[:,None]*a)
    S=1-v*v/r[:,None]**2;D=E[:,None]*S-p*p
    omega=(1+p*vtheta/(r[:,None]*S))/np.sqrt(D)
    phase=a[None,:]+primitive(omega).real
    circum=r[:,None]*np.sqrt(S)
    T=1j*np.exp(1j*phase);Xt=circum*T
    X=interpolate(primitive(Xt),theta)
    T0=interpolate(T,theta[:1]).ravel()
    return X.T,T0,float(max(abs(Xt.mean(axis=1)))),float(max(abs(omega.mean(axis=1)-1)))

def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('--work',type=Path,required=True)
    d=a.parse_args().work;old=json.loads((d/'angular-pull.json').read_text());rows=old['seq']
    with np.load(d/'angular-state.npz') as f:r,t,un,p,v=[f[k] for k in ('r','theta','u','p','u_theta')]
    m=np.arange(2,49,2);P=np.array([z['pcoef'] for z in rows]);Q=np.array([z['qcoef'] for z in rows]);E=np.array([z['E'] for z in rows])
    ref,T0,mean_tan,hol=develop_source(P,Q,r,E,384,t)
    ref768,T768,_,_=develop_source(P,Q,r,E,768,t);ref1536,T1536,_,_=develop_source(P,Q,r,E,1536,t)
    mid=len(r)//2;integrate=lambda z,grid:cumulative_simpson(z.real,x=grid,initial=0,axis=-1)+1j*cumulative_simpson(z.imag,x=grid,initial=0,axis=-1)
    rt=lambda z:diff(z,r,7);th=lambda z:diff(z.T,t,5).T
    theta_ref=np.cos(t[:,None]*m)@(-Q/m).T;zref=cumulative_simpson(P[:,0],x=r,initial=0)[None,:]+theta_ref
    zref+=un[0,mid]-zref[0,mid]
    vt=th(v);pt=th(p);S=1-v*v/r**2;D=E*S-p*p;circ=r*np.sqrt(S)
    omega=(1+p*vt/(r*S))/np.sqrt(D);alpha=-p*v/circ;beta=np.sqrt(D/S)
    St=-2*v*vt/r**2;Dt=E*St-2*p*pt;bt=.5*beta*(Dt/D-St/S)
    phase_r=(alpha*omega-bt)/circ
    phase0=cumulative_simpson(phase_r[0],x=r,initial=0)
    phase0+=np.angle(T0[mid])-phase0[mid]
    T0new=np.exp(1j*phase0);Yr0=(alpha[0]-1j*beta[0])*T0new
    new0=integrate(Yr0,r);new0+=ref[0,mid]-new0[mid]
    phase=cumulative_simpson(omega.T,x=t,initial=0).T+phase0[None,:]
    Y=new0[None,:]+integrate((circ*np.exp(1j*phase)).T,t).T
    def cart(z,h):
        # Use one common translation before differentiation to reduce cancellation.
        return np.stack([z.real-ref[0,mid].real,z.imag-ref[0,mid].imag,h],axis=0)
    def jets(x):
        der_r=lambda a:np.array([rt(v) for v in a])
        der_t=lambda a:np.array([th(v) for v in a])
        pr=der_r(x);qt=der_t(x)
        return dict(X=x,Xr=pr,Xt=qt,Xrr=der_r(pr),Xrt=der_r(qt),Xtt=der_t(qt))
    of=jets(cart(ref,zref));nf=jets(cart(Y,un));old768=jets(cart(ref768,zref))
    def metric(j):
        R=j['Xr'];T=j['Xt'];rr=np.sum(R*R,axis=0)/E-1
        tt=np.sum(T*T,axis=0)/r**2-1;rt=np.sum(R*T,axis=0)/(r*np.sqrt(E))
        return .5*(abs(rr+tt)+np.sqrt((rr-tt)**2+4*rt**2))
    def norm(a):return np.sqrt(np.sum(a*a,axis=0))
    selections={'theta_start':(0,slice(None)),'theta_end':(-1,slice(None)),'radius_low':(slice(None),0),'radius_high':(slice(None),-1),
        'heldout':(slice(None),abs(r-old['center'])<=.00023),'heldout_theta_end':(-1,abs(r-old['center'])<=.00023)}
    om=metric(of);nm=metric(nf);edges={}
    for name,sl in selections.items():
        edges[name]=dict(cartesian_six_jet_euclidean_gaps={k:float(max(norm(nf[k]-of[k])[sl].ravel())) for k in of},
                         original_actual_metric=float(max(om[sl].ravel())),new_actual_metric=float(max(nm[sl].ravel())))
    out=d/'cartesian-patch.npz'
    np.savez_compressed(out,r=r,theta=t,**{'original_'+k:v for k,v in of.items()},**{'switched_'+k:v for k,v in nf.items()})
    summary=dict(complete_cartesian_sha256=hashlib.sha256(out.read_bytes()).hexdigest(),shape=list(of['X'].shape),
          alignment='One common base point and horizontal angle at the center radius and starting angular time.',
          original_angular_holonomy=hol,original_mean_planar_tangent=mean_tan,
          canonical_384_to_768_position=float(np.max(abs(ref-ref768))),canonical_768_to_1536_position=float(np.max(abs(ref768-ref1536))),
          phase_cross_partial_defect_inner=float(np.max(abs(th(phase_r)[:,abs(r-old['center'])<=.00023]-rt(omega)[:,abs(r-old['center'])<=.00023]))),
          original_384_to_768_heldout_six_jet={k:float(norm(of[k]-old768[k])[:,abs(r-old['center'])<=.00023].max())for k in of},edges=edges)
    (d/'cartesian-edges.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary))
if __name__=='__main__':main()
