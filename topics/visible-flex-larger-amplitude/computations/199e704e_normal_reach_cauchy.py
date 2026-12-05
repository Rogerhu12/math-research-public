"""Continue a measured two-boundary central world from its own full field and physical radial jets."""
import argparse,hashlib,json
from pathlib import Path
import numpy as np
from scipy.interpolate import PPoly
from scipy.integrate import solve_ivp
import importlib
public=importlib.import_module('199e704e_normal_quarter_rings')
install,gc,rc,audit=public.install,public.gc,public.rc,public.audit
def vectors(z,q,order=0):
    k=np.arange(z.shape[-2]);e=np.exp(1j*k[:,None]*q);e[1:]*=2;e[-1]*=.5
    return np.einsum('...kc,kq,k->...qc',z,e,(1j*k)**order,optimize=True).real

def solve(a):
    field=np.load(a.fields);world=np.load(a.world);e=world['knots'];old=world['jet_coefficients'];f=PPoly(field['coeff'],field['knots'])
    j=a.modes;model=gc.base.Collar(Path('continuation-inputs'));g=install(a.metric,1.)(model,j,6*j+8,np.ones(1))
    if g.target_key!=field['target'].item() or g.target_key!=world['target'].item():raise ValueError('identity')
    ng=2*(old.shape[2]-1);q=np.linspace(0,np.pi/2,ng//4+1);Q=len(q);C=np.cos(q[:,None]*g.k);S=np.sin(q[:,None]*g.k);k=g.k[:,None];j0=int(field['j'])
    edges=np.unique(np.r_[g.extra_knots,model.ch.R.t,np.array([float(x) for x in rc.EDGES]),np.load(a.donor)['v']])
    allv=[e];allh=[old]
    for end,dest,i in ((e[0],a.left,0),(e[-1],a.right,-1)):
        dir=np.sign(dest-end);ed=np.r_[end,np.sort(edges[(edges>min(end,dest))&(edges<max(end,dest))])[::int(dir)],dest];ed=ed[np.r_[True,abs(np.diff(ed))>1e-11]]
        v=np.r_[np.concatenate([np.linspace(l,r,int(np.ceil(abs(l-r)/a.step))+1)[:-1] for l,r in zip(ed[:-1],ed[1:])]),dest]
        A,r,Av,p,K=[b[0] for b in g.profile([end])];X,V,VV=[vectors(h,q) for h in old[i]]
        B=-V/A;T=vectors(old[i,0],q,1)/r;N=np.cross(B,T);N/=np.linalg.norm(N,axis=1)[:,None]
        w=f(end);y=np.zeros(2*j+1);y[:j0+1]=w[:j0+1];y[j+1:j+j0+1]=w[j0+1:];d=2*j+1
        def rhs_profile(w,y,A,r,Av,p,K):
            z=y[:d];n0=-np.sqrt(1-p*p)/r;n=n0*np.exp(g.Z@z[:j+1]);m=g.S@z[j+1:];el=(K+m*m)/n
            dm=g.Z[:,1:]@(g.k*z[j+1:]);dz=-A/r*(g.Pz@(dm/n+p*(el/n-K/n0**2)));dm=-A/r*(-g.k*(g.Pz[1:]@el)-2*p*z[j+1:])
            nq=n0*np.exp(z[0]+C@z[1:j+1]);mq=S@z[j+1:];lq=((K+mq*mq)/nq)[:,None];mq=mq[:,None]
            X,B,T,N=y[d:].reshape(4,Q,3)
            return np.r_[dz,dm,(-A*np.stack((B,lq*N,mq*N,-lq*B-mq*T))).ravel()]
        def rhs(w,y):return rhs_profile(w,y,*(z[0] for z in g.profile([w])))
        def stop(w,y):
            A,r,Av,p,K=[z[0] for z in g.profile([w])];n=-np.sqrt(1-p*p)/r*np.exp(g.Z@y[:j+1]);m=g.S@y[j+1:d];l=(K+m*m)/n
            return 8-np.max(np.abs((l+n)/2)+np.hypot((l-n)/2,m))
        stop.terminal=True
        yy=np.r_[y,np.stack((X,B,T,N)).ravel()]
        sol=solve_ivp(rhs,(end,dest),yy,t_eval=v,rtol=2e-10,atol=3e-12,max_step=.0013,method='DOP853',events=stop)
        v=sol.t;z=sol.y[:d];X,B,T,N=sol.y[d:].T.reshape(len(v),4,Q,3).transpose(1,0,2,3);A,r,Av,p,K=g.profile(v)
        n=-np.sqrt(1-p*p)/r*np.exp(z[0]+C@z[1:j+1]);m=S@z[j+1:];l=((K+m*m)/n).T
        V=np.stack((X,-A[:,None,None]*B,-Av[:,None,None]*B+(A*A)[:,None,None]*l[:,:,None]*N),axis=1)
        V[:,:,0,1]=V[:,:,-1,2]=0.
        F=np.concatenate((V,V[:,:,-2:0:-1]*[1,1,-1],V[:,:,0:-1]*[1,-1,-1],V[:,:,-1:0:-1]*[1,-1,1]),axis=2);h=np.fft.rfft(F,axis=2)/ng
        # The Fourier/quintic representation shares its complete two-jet with the accepted center panel.
        mismatch=np.max(np.abs(h[0]-old[i]),axis=(1,2));h[0]=old[i]
        print(json.dumps(dict(side=i,returned=sol.message,span=[float(v.min()),float(v.max())],nfev=sol.nfev,seam=mismatch.tolist())),flush=True)
        lab=[.084,.154,.184,.205,.215,.224,.44,.459,.48,.51,.53,.555,.62]
        ev=v[::int(dir)];eh=h[::int(dir)]
        for l,r1 in zip(lab[:-1],lab[1:]):
            w=(ev>=l-1e-12)&(ev<=r1+1e-12)
            if w.sum()>2:
                print(json.dumps(dict(trial='continued',interval=[float(l),float(r1)])),flush=True)
                audit(dict(knots=ev[w],jet_coefficients=eh[w]),g,121,.35,.47)
        w=v!=end;allv.append(v[w]);allh.append(h[w])
    v=np.concatenate(allv);h=np.concatenate(allh);idx=np.argsort(v);out=dict(knots=v[idx],jet_coefficients=h[idx],initial_fourier=world['initial_fourier'],target=g.target_key,clock_modes=0)
    if a.keep:
        low,high=map(float,a.keep.split(','));mask=(out['knots']>=low-1e-14)&(out['knots']<=high+1e-14)
        for key in ('knots','jet_coefficients'):out[key]=out[key][mask]
        if max(abs(out['knots'][0]-low),abs(out['knots'][-1]-high))>1e-12:raise ValueError('unsampled keep endpoint')
        for nq,off,frac in ((175,.293,.31),(241,.411,.62),(277,.387,.76)):audit(out,g,nq,off,frac)
    np.savez_compressed(a.out,**out);print(json.dumps(dict(path=str(a.out),sha=hashlib.sha256(a.out.read_bytes()).hexdigest())),flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('fields',type=Path);p.add_argument('world',type=Path);p.add_argument('metric',type=Path);p.add_argument('donor',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--modes',type=int,default=36);p.add_argument('--left',type=float,default=.154);p.add_argument('--right',type=float,default=.555);p.add_argument('--step',type=float,default=.0005)
    p.add_argument('--keep');solve(p.parse_args())
