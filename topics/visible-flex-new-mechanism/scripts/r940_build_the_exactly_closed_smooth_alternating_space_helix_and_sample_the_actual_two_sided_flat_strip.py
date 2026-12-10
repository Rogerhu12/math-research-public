"""Four helices with smoothed axes and a genuine common-metric screw strip."""
from pathlib import Path
import sys,json,hashlib
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import root
from scipy.spatial.distance import cdist

def proj(A,B):
    return np.einsum('...j,...j->...',A,B)
def norm(a):
    return np.sqrt(proj(a,a))
U=np.array([1.,1.,0.])/np.sqrt(2.)
Y=np.array([-1.,1.,0.])/np.sqrt(2.)
Z=np.array([0.,0.,1.])
def step(t):
    t=np.clip(t,0,1)
    return t**5*(126+t*(-420+t*(540+t*(-315+70*t)))),630*t**4*(1-t)**4

class Arc:
    def __init__(self,w,eps):
        self.w=w;self.eps=eps
        def err(x):
            lam,beta=x
            c=w/np.sqrt(1+lam*lam)
            f=np.concatenate([np.zeros(3),np.cos(beta)*Y-np.sin(beta)*Z,U,np.sin(beta)*Y+np.cos(beta)*Z])
            def rhs(t,u):
                X,T,N,V=u.reshape(4,3)
                m=-lam*c*step((1-t)/eps)[0]
                return np.array([-T,c*N,-c*T-m*V,m*N]).ravel()
            sol=solve_ivp(rhs,(0.,1.),f,method="DOP853",rtol=1.e-13,atol=3.e-15,dense_output=True,max_step=eps*.25)
            x,t,_,_=sol.y[:,-1].reshape(4,3)
            self.base=-x[1]*np.sqrt(2.)*U
            self.lam=lam;self.beta=beta;self.c=c;self.sol=sol.sol
            return t[[0,2]]
        ret=root(err,[1.,.78],tol=1.e-11)
        self.defect=np.linalg.norm(err(ret.x))
        assert self.defect<1.e-10
    def whole(self,x):
        # s=0 at one diagonal. The axes occur at odd integers.
        s=(x+1)%2-1
        k=np.rint((x-s)*.5).astype(int)%4
        X,T,N,V=self.sol(abs(s)).reshape(4,3,-1).transpose(0,2,1)
        X+=self.base
        v,d=step((1-abs(s))/self.eps)
        p=-self.lam*v
        dp=self.lam*d*np.sign(s)/self.eps
        i=s>0
        for r,a in zip([X,T,N,V],[1,-1,1,-1]):
            r[i]=r[i][:,[1,0,2]]*[a,a,-a]
            A=r[:,0].copy();B=r[:,1].copy()
            r[:,0]=np.choose(k,[A,-B,-A,B])
            r[:,1]=np.choose(k,[B,A,-B,-A])
            r[:,2]*=1-2*(k%2)
        sign=1.-2.*(k%2)
        V*=sign[:,None];p*=sign;dp*=sign
        return X,T,N,V,p,dp
    def strip(self,x,b):
        b=np.broadcast_to(b,x.shape)
        s=x.copy()
        for j in range(9):
            p,dp=self.whole(s)[-2:]
            s-=(s-b*p-x)/(1-b*dp)
        X,T,N,V,p,dp=self.whole(s)
        assert np.max(abs(s-b*p-x))<2.e-13
        return X+b[:,None]*(V-p[:,None]*T),T,N,V,self.c/(1-b*dp),p

def exposure(X,N,r,chunk=192):
    # Return the minimum squared empty-ball slack for each normal sign.
    vals=[]
    for sign in (1,-1):
        worst=[1.e9,0,0];ratio=[1.e9,0,0]
        for i in range(0,len(X),chunk):
            P=X[i:i+chunk]
            A=sign*N[i:i+chunk]
            D=cdist(P,X,'sqeuclidean')
            E=2*(A@X.T-proj(P,A)[:,None])
            Q=D-r*E
            Q[D<1.e-9]=np.inf
            loc=np.unravel_index(np.argmin(Q),Q.shape)
            worst=min(worst,[float(Q[loc]),int(loc[0]+i),int(loc[1])])
            H=D/np.maximum(1.e-20,E)
            H[D<1.e-9]=np.inf
            loc=np.unravel_index(np.argmin(H),H.shape)
            ratio=min(ratio,[float(H[loc]),int(loc[0]+i),int(loc[1])])
        vals.append([worst,ratio])
    return vals

def test(a,cfg):
    x=np.arange(1024)*8/1024
    b=cfg['turn']/2
    X,T,N,V,p,dp=a.whole(x)
    A=a.whole(np.array([-b,0.,-1.]))[0]
    h=A[0,2];rho=norm(A[0,:2])
    lower=min(2*h,np.sqrt(2.)*cfg["axis"]) if rho**2>=2*h*h else 0.
    half=cfg['edge'];slope=a.lam*step(.5)[1]/a.eps
    peak=cfg["R"]*a.c*(1+a.lam**2)/(1-half*slope)
    return dict(w=a.w,eps=a.eps,beta=a.beta,c=a.c,lam=a.lam,defect=a.defect,peak=peak,
       peak_radius=float(norm(X).max()),mark=float(lower),rho=float(rho),diameter=float(lower/.3),
       spare=float(1-a.eps-b-a.lam*half),axis=A[2].tolist(),diag=float(norm(A[1])),
       phi=float(min(proj(N,X))),frame=float(max(norm(np.cross(N,T)-V))),min_z=float(V[:,2].min()),
       max_tilt=float(abs(N[:,2]).max()))
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    n=cfg["ns"];x=np.arange(n)*8./n;edge=cfg['edge']
    data=[]
    for eps in cfg["steps"]:
        rows=[]
        for w in [cfg["w"]]+cfg["tests"]:
            a=Arc(w,eps)
            r=test(a,cfg)
            rows.append(r);data.append(r)
        selected=max(rows,key=lambda r:r["mark"] if r["peak"]<.92 and r["spare"]>0 and r["min_z"]>0 else -10.)
        for k,row in enumerate([rows[0],selected]):
            if k and selected==rows[0]:continue
            a=Arc(row["w"],eps)
            X,T,N,V,c,p=a.strip(x,0.)
            rim=a.strip(x,edge)
            band=np.vstack([f for f in [np.hstack(a.strip(x[::4],j*edge)[:4]) for j in (-1,-.5,0,.5,1)]])
            row["two_sided"]=exposure(band[:,:3],band[:,6:9],cfg["R"])
            row["seam"]=float(np.max(abs(proj(T,V))))
            row["max_shell"]=float(max(norm(band[:,:3])))
            t=np.arange(77)/76.*cfg["turn"]
            A=np.stack(a.strip(-cfg["turn"]/2+t,.5*edge)[:4])
            Q=A[1:].transpose(1,2,0)@A[1:,0,:]
            # Test one off-center patch moved by the screw determined at its center.
            miss=0.
            for off,db in [(edge*.1,-edge*.36),(-.00031,edge*.25)]:
                P=a.strip(-cfg["turn"]/2+t+off,.5*edge+db)[0]
                miss=max(miss,float(np.max(norm(P-A[0]-Q@(P[0]-A[0,0])))))
            row["patch"]=miss
            f=dest/f'alternating-helix-{eps}-{k}.npz'
            np.savez_compressed(f,x=x,waist=np.hstack([X,T,N,V,c[:,None],p[:,None]]),
               rim=np.hstack(list(rim[:4])+[v[:,None] for v in rim[4:]]),params=[a.w,a.eps,a.beta,a.lam,edge])
            row["sha"]=hashlib.sha256(f.read_bytes()).hexdigest()
            print("SPACE_WAIST",k,json.dumps(row),flush=True)
        print("SPACE_RANGE",eps,json.dumps([[v["w"],v["mark"],v["min_z"],v["peak"],v["spare"]] for v in rows]),flush=True)
    summary=dest/'physical-strip.json'
    summary.write_text(json.dumps(data))
    print("SPACE_LIST",hashlib.sha256(summary.read_bytes()).hexdigest(),flush=True)
if __name__=='__main__':main()
