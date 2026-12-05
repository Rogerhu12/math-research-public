"""Reconstruct an explicit closed mirror surface from a two-ended Gauss-Codazzi field."""
import argparse,importlib,json
from pathlib import Path
import numpy as np
from scipy.interpolate import PPoly
from scipy.integrate import solve_ivp
gc=importlib.import_module('199e704e_normal_gc_bvp')
def main():
    p=argparse.ArgumentParser();p.add_argument('inputs',type=Path);p.add_argument('fields',type=Path);p.add_argument('ref',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--angular',type=int,default=256);p.add_argument('--step',type=float,default=.00025);a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True)
    z=np.load(a.fields,allow_pickle=False);f=PPoly(z['coeff'],z['knots']);j=int(z['j']);clock=z['clock']
    model=gc.base.Collar(a.inputs);g=gc.GC(model,j,int(z['spectral']),clock)
    t0,t1=z['knots'][[0,-1]];v=np.linspace(t0,t1,round((t1-t0)/a.step)+1);H=np.load(a.ref,allow_pickle=False)['initial_fourier']
    A,r,Av,rp,K=g.profile(v);modes=g.k;coef=f(v).T
    def meridian(x,y):
        aa,rr,_,pr,kk=[t[0] for t in g.profile([x])];n=-np.exp(f(x)[:j+1].sum());l=kk/n
        return [-aa*l,-aa*np.cos(y[0]),-aa*np.sin(y[0])]
    mer=solve_ivp(meridian,(t0,t1),[0.,0.,0.],t_eval=v,atol=4e-13,rtol=3e-12,method='DOP853')
    psi,x,z0=mer.y;c=np.cos(psi);s=np.sin(psi);zero=np.zeros(len(v));one=np.ones(len(v))
    B=np.stack((c,zero,s),axis=1);T=np.stack((zero,one,zero),axis=1);N=np.stack((-s,zero,c),axis=1);X=np.stack((x,zero,z0),axis=1)
    def nm(p):
        return -np.exp(coef[0]+np.cos(p*modes)@coef[1:j+1]),np.sin(p*modes)@coef[j+1:]
    def rhs(p,y):
        X,B,T,N=y.reshape(4,len(v),3);n,m=nm(p);w=g.weight(p)
        return (w*np.stack((r[:,None]*T,rp[:,None]*T+(r*m)[:,None]*N,
                            -rp[:,None]*B+(r*n)[:,None]*N,-(r*m)[:,None]*B-(r*n)[:,None]*T))).ravel()
    pn=np.linspace(0,np.pi/2,a.angular//4+1)
    rr=solve_ivp(rhs,(0.,np.pi/2),np.stack((X,B,T,N)).ravel(),t_eval=pn,atol=4e-13,rtol=3e-12,method='DOP853')
    X,B,T,N=rr.y.T.reshape(len(pn),4,len(v),3).transpose(1,2,0,3)
    yaxis=-T[0,0];other=-T[0,-1];zaxis=other-np.dot(other,yaxis)*yaxis;zaxis/=np.linalg.norm(zaxis);xaxis=np.cross(yaxis,zaxis)
    orient=np.stack((xaxis,yaxis,zaxis),axis=-1)
    X=X@orient;B=B@orient;N=N@orient
    X[:,:,1]-=X[0,0,1];X[:,:,2]-=X[0,-1,2]
    # A free translation along the common mirror intersection fixes the plotting gauge.
    center=np.argmin(abs(v-.26));anchor=(np.trapezoid(X[center,:,0],pn)/(np.pi/2))
    X[:,:,0]+=float(H[0,0].real)-anchor
    n,m=map(np.array,zip(*[nm(p) for p in pn]));ell=((K+m*m)/n).T
    Y=np.stack((X,-A[:,None,None]*B,-Av[:,None,None]*B+(A*A)[:,None,None]*ell[...,None]*N),axis=1)
    mirror_gap=float(max(np.max(abs(Y[:,:,0,1])),np.max(abs(Y[:,:,-1,2]))))
    Y[:,:,0,1]=0.;Y[:,:,-1,2]=0.
    full=np.concatenate((Y,Y[:,:,-2:0:-1]*[1,1,-1],Y[:,:,0:-1]*[1,-1,-1],Y[:,:,-1:0:-1]*[1,-1,1]),axis=2)
    if full.shape[2]!=a.angular:raise ValueError('phase partition')
    h=np.fft.rfft(full,axis=2)/a.angular;seed=np.zeros((a.angular//2+1,3),complex);seed[:min(len(H),len(seed))]=H[:len(seed)]
    np.savez_compressed(a.out/'strip.npz',knots=v,jet_coefficients=h,initial_fourier=seed,seed_v=.26,target=gc.base.TARGET,core=gc.base.CORE)
    print(json.dumps(dict(mirror_gap=mirror_gap,meridian_steps=mer.nfev,quarter_frames=rr.nfev,radial=len(v),angular=a.angular)),flush=True)
    aux=object.__new__(gc.base.Strip);aux.model=model;aux.N=a.angular;aux.k=np.arange(len(seed));aux.H=seed;aux.lat=.26
    for shift,n in ((0,487),(.267,512)):print(json.dumps(aux.audit(v,h,shift,n)),flush=True)
if __name__=='__main__':main()
