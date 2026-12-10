"""Test the true uncentered tangent-plane translation from one saved physical mouth, without redoing GC."""
from pathlib import Path
import hashlib,json,sys
import numpy as np
P2=2*np.pi
def unit(x):return x/np.linalg.norm(x)
def dot(x,y):return np.einsum('ij,ij->i',x,y)
def frame(e):
    v=unit(np.cross(e,[0.,1.,0.]));return np.stack([v,np.cross(e,v)],axis=1)
def winding(f):
    b=np.roll(f,-1,axis=0);prod=f[:,0]*b[:,1]-f[:,1]*b[:,0];inn=dot(f,b)
    turns=np.arctan2(prod,inn);dif=b-f
    u=np.clip(-dot(f,dif)/np.maximum(1e-30,dot(dif,dif)),0,1)
    sep=np.sqrt(np.min(np.sum((f+u[:,None]*dif)**2,axis=1)))
    return int(np.rint(turns.sum()/P2)),float(sep),float(abs(turns).max())
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
    f=next(Path(sys.argv[3]).rglob(cfg['member']));assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sha']
    z=np.load(f);U=z['state'];rho,p=U[:,:2].T;X,T,V,N=np.split(U[:,4:],4,axis=1);nu=int(z['frequency']);n=len(X);r=cfg['r']
    J=float(z['J'])*float(z['period'])/P2;j=float(z['Jp'])*float(z['period'])/P2
    W=(J/rho)[:,None]*(V-p[:,None]*T)-j*N;Y=J*T
    rows=[];best=None
    aa=P2*np.arange(n)/n;ii=np.arange(0,n,max(1,n//256));jj=np.arange(0,n,max(1,(n//nu)//6))
    for slope,ang in cfg['axes']:
        e=unit(np.array([slope*np.cos(ang),slope*np.sin(ang),1.]));basis=frame(e)
        w=W@e;xx=X@basis;ww=W@basis;xe=X@e;ne=N@e
        if min(w)<.02:continue
        for H in cfg['heights']:
            if np.min(H-xe-r*(1-ne))<0:continue
            E=xx+(np.cross(e,Y)@basis-(xe-H)[:,None]*ww)/w[:,None]
            # The slowly varying part of the caustic locates possible positive-winding islands.
            cc=np.fft.rfft(E,axis=0);cc[max(8,nu//6):]=0;slow=np.fft.irfft(cc,n=n,axis=0)
            candidates=np.vstack([slow[ii],np.zeros((1,2)),.99*slow[ii],1.01*slow[ii],.9*slow[ii]])
            full=np.round(candidates,9);candidates=full[np.unique(full,axis=0,return_index=True)[1]]
            ok=0;good=0;mx=-10**8;bestrow=None
            for pt in candidates:
                P=basis@pt+H*e
                if not np.linalg.norm(P)<cfg['center_radius']:continue
                if np.min(dot(N[jj],X[jj]-P)-r*(1-ne[jj]))<-.00001:continue
                G=w[jj,None]*(pt-E[jj]);wind,sep,step=winding(G)
                if wind<mx and wind<3:continue
                rr=np.min(dot(N,X-P)-r*(1-ne))
                if rr<0:continue
                G=w[:,None]*(pt-E);wind,sep,step=winding(G)
                # Directly form the two projected translations, then rotate the normal-plane coordinates by 90 degrees.
                check=(Y-np.cross(W,X-P))@basis
                err=np.max(abs(check-np.c_[-G[:,1],G[:,0]]))
                if err>3e-9:raise ArithmeticError(('projection mismatch',err))
                ok+=1;good+=wind>=3 and sep>1e-6
                key=(wind>=3,sep if wind>=3 else wind,rr)
                row=dict(degree=wind,separation=sep,turn=step,room=float(rr),P=P.tolist(),e=e.tolist(),height=H)
                if bestrow is None or key>bestrow[0]:bestrow=(key,row)
                mx=max(mx,wind)
                if best is None or key>best[0]:best=(key,row,check.copy())
                if good>=5:break
            rows.append(dict(slope=slope,angle=ang,H=H,complete_retested=ok,passing=good,maxw=mx,best=None if bestrow is None else bestrow[1]))
    if best is None:ans=dict(rows=rows,selected=None)
    else:
        dest=out/'actual-projected-translation-candidate-and-its-registered-mouth.npz'
        np.savez_compressed(dest,projected=best[2],P=best[1]['P'],e=best[1]['e'],source=cfg['sha'])
        ans=dict(rows=rows,selected=best[1],member=hashlib.sha256(dest.read_bytes()).hexdigest())
    (out/'all-axes-heights-and-tested-pole-windings.json').write_text(json.dumps(ans))
    print(json.dumps(dict(test_groups=len(rows),maxw=max((z['maxw'] for z in rows),default=None),selected=ans['selected'],member=ans.get('member'))),flush=True)
if __name__=='__main__':main()
