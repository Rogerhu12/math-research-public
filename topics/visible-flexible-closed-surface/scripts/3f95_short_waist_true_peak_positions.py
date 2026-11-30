"""Physical all-grid Rayleigh exchange on the complete R395 waist, at its original frozen metric."""
import argparse, hashlib, importlib.util,json
from pathlib import Path
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from scipy.spatial import cKDTree
def mod(n):
    sp=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'));o=importlib.util.module_from_spec(sp);sp.loader.exec_module(o);return o
A=mod('3f95_short_waist_outer_rotating_solve');D=mod('3f95_short_waist_outer_metric_design')
Green=mod('3f95_strong_99958_sobolev_exchange')
dot=A.J.dot
def pairs(z):return np.hypot(z[:,0]-z[:,2],np.sqrt(2)*z[:,1])+abs(z[:,0]+z[:,2])

class Data:
    def __init__(self,g,c):
        self.g=g;self.S=g.S;self.c=c
        self.p,self.V,self.U,self.A,self.B,self.D=[q+b@c for q,b in zip(g.init,g.B)]
        self.v=g.l[:,None]*self.V;self.u=g.m[:,None]*self.U
        self.G=self.grams(self.v,self.u);self.K=self.curvature()
        labels=np.asarray(g.labels);self.bins=labels[:,0].astype(int)*4096+(labels[:,1]*14).astype(int)*64+(labels[:,2]*24/(2*np.pi)).astype(int)
        self.off=np.cumsum([0]+[r.shape[0]*a.shape[0] for r,a in g.B[0].factors])
    def grams(self,v,u):
        return np.stack([(dot(v,v)-1)/2,dot(v,u)/np.sqrt(2),(dot(u,u)-1)/2],axis=1)
    def curvature(self):
        V,U=self.V,self.U;N=np.cross(V,U);s=np.linalg.norm(N,axis=-1);N/=s[:,None];self.N=N
        E=dot(V,V);F=dot(V,U);self.first=(E,F,dot(U,U),s**2)
        h,j,k=dot(N,self.A),dot(N,self.B),dot(N,self.D)
        a=1/np.sqrt(E);b=-F*a/s;d=1/(s*a);H=a*a*h;M=a*(b*h+d*j);L=b*b*h+2*b*d*j+d*d*k
        arg=np.arctan2(2*M,H-L)/2;co=np.cos(arg);si=np.sin(arg)
        self.dirs=[(a*co+b*si,d*si),(-a*si+b*co,d*co)]
        return np.column_stack([p*p*h+2*p*q*j+q*q*k for p,q in self.dirs])
    def basis(self,k,ii):
        S=self.S;out=np.empty((len(ii),S.nr,S.nu))
        for n,(r,a) in enumerate(self.g.B[k].factors):
            pos=np.nonzero((ii>=self.off[n])&(ii<self.off[n+1]))[0]
            l=ii[pos]-self.off[n]
            out[pos]=r.toarray()[l//len(a),:,None]*a[l%len(a),None,:]
        return out
    def candidates(self,values,limit):
        best=np.argsort(values)[::-1];out=[];used=set()
        for i in best:
            key=self.bins[i]
            if key in used:continue
            out.append(i);used.add(key)
            if len(out)>=limit:break
        return np.array(out,dtype=int)
    def metric(self,trial,num):
        # Trial eigenvectors price the actual parent. Both signs stay valid Rayleigh affine rows.
        T=trial.G
        val=[]
        for sign in (-1,1):
            e,f,g=T.T
            phi=np.arctan2(sign*np.sqrt(2)*f,sign*(e-g))/2
            pp=np.cos(phi);qq=np.sin(phi)
            wall=sign*(e+g)+np.hypot(e-g,np.sqrt(2)*f);idx=trial.candidates(wall,num)
            p=pp[idx];q=qq[idx];X=p[:,None]*self.v[idx]+q[:,None]*self.u[idx]
            a=self.basis(1,idx)*(p*self.g.l[idx])[:,None,None]+self.basis(2,idx)*(q*self.g.m[idx])[:,None,None]
            J=2*sign*a[:,:,:,None]*X[:,None,None,:];b=sign*(dot(X,X)-1)
            val.append((J,b))
        return val
    def walls(self,num,ceiling,peak,scale=.028):
        vals=[];E,F,G,d2=self.first
        for col in range(2):
            k=self.K[:,col];i=self.candidates(abs(k),num);sign=np.sign(k[i]);p,q=[a[i] for a in self.dirs[col]]
            s=self.basis(1,i);u=self.basis(2,i);ss=self.basis(3,i);su=self.basis(4,i);uu=self.basis(5,i)
            t=self.V[i]*p[:,None]+self.U[i]*q[:,None]
            acc=self.A[i]*(p*p)[:,None]+2*self.B[i]*(p*q)[:,None]+self.D[i]*(q*q)[:,None]
            aa=dot(acc,self.V[i]);bb=dot(acc,self.U[i])
            L=(G[i]*aa-F[i]*bb)/d2[i];M=(E[i]*bb-F[i]*aa)/d2[i]
            f=ss*(p*p)[:,None,None]+2*su*(p*q)[:,None,None]+uu*(q*q)[:,None,None]-s*L[:,None,None]-u*M[:,None,None]
            a=f[:,:,:,None]*self.N[i,None,None,:]-(s*p[:,None,None]+u*q[:,None,None])[:,:,:,None]*(2*k[i,None]*t)[:,None,None,:]
            vals.append((a*(scale*sign)[:,None,None,None],peak+scale*(abs(k[i])-ceiling)))
        return vals
class Riesz:
    def __init__(self,S,ell):
        z,w=np.polynomial.legendre.leggauss(6)
        x=((np.arange(S.spans)[:,None]+.5+z/2)/S.spans).ravel();w=np.tile(w/(2*S.spans),S.spans)
        a,b,c=[S.bs(x,k)/S.L**k for k in range(3)];self.f=[]
        t=[r.T@(w[:,None]*r) for r in (a,b,c)]
        for k in np.r_[0,S.ks,S.ks]:
            mix=1+(k*ell)**2
            self.f.append(cho_factor(t[0]*mix**2+2*ell**2*mix*t[1]+ell**4*t[2],lower=True))
    def inverse(self,J):
        ns,nr,na,_=J.shape;z=np.empty_like(J)
        for a,h in enumerate(self.f):
            x=J[:,:,a,:].transpose(1,0,2).reshape(nr,-1)
            z[:,:,a,:]=cho_solve(h,x).reshape(nr,ns,3).transpose(1,0,2)
        return z

def main():
    p=argparse.ArgumentParser();p.add_argument('--warm',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    p.add_argument('--spans',type=int,default=64);p.add_argument('--degree',type=int,default=19);p.add_argument('--steps',type=int,default=16)
    p.add_argument('--sample',type=int,default=78);p.add_argument('--angles',type=int,default=120);p.add_argument('--sites',type=int,default=52);o=p.parse_args()
    m=A.O.Outer();S=A.Space(m,o.spans,np.arange(1,o.degree+1));c=D.load(o.warm,S);tr=A.Grid(S,o.sample,o.angles,.271)
    ck=A.Grid(S,o.sample+11,o.angles+18,.813);third=A.Grid(S,o.sample+19,o.angles+24,.39)
    meshes=[tr,ck,third];radii=[Riesz(S,ell) for ell in (.12,.07,.037)]
    def see(c):return [g.evaluate(c) for g in meshes]
    before=see(c);hist=[];o.out.mkdir(parents=True,exist_ok=True)
    for step in range(o.steps):
        old=see(c);peak=max(r['peak'] for r in old);P=[Data(g,c) for g in meshes];winner=None
        for hi,H in enumerate(radii):
            points=[a for q in P for a in q.metric(q,o.sites)+q.walls(7,2.689,peak)]
            for exchange in range(3):
                J=np.concatenate([a for a,b in points]);b=np.concatenate([b for a,b in points]);Z=H.inverse(J)
                jj=J.reshape(len(J),-1);zz=Z.reshape(len(J),-1);K=jj@zz.T
                norm=max(1e-20,np.median(np.diag(K)));trialrows=None
                for tau in (.3,1.7,7.):
                    w,info=Green.pairwise_simplex(K/norm,b/peak,tau)
                    move=(-tau*peak/norm*(w@zz)).reshape(c.shape)
                    for sc in (1.,.6,.32,.17,.08,.035):
                        y=c+sc*move;rows=see(y)
                        if max(z['K'] for z in rows)>2.695 or not all(z['peak']<r['peak'] for z,r in zip(rows,old)):continue
                        best=max(z['peak'] for z in rows)
                        if winner is None or best<winner[0]:
                            # This gate concerns the full physical images and does not pin either rim sample.
                            held=ck.compare(y)
                            if held['held_sample']<.19 or held['D_sample']>3.70:continue
                            winner=(best,y,rows,dict(sc=sc,tau=tau,ell=hi,exchange=exchange,dual=info,hold=held))
                    if tau==1.7:trialrows=[Data(g,c+move) for g in meshes]
                if exchange<2:points.extend(a for q,t in zip(P,trialrows) for a in q.metric(t,14))
            if winner:break
        if winner is None:break
        _,c,rows,stats=winner;hist.append(dict(rows=rows,detail=stats));print('priced',step+1,max(z['peak'] for z in rows),stats,flush=True)
        np.savez(o.out/'field.npz',c=c,spans=o.spans,ks=S.ks,eps=m.eps,roots=m.bs)
    out=dict(parent=hashlib.sha256(np.load(o.warm)['c'].tobytes()).hexdigest(),coeff=hashlib.sha256(c.tobytes()).hexdigest(),seed=before,final=see(c),
             comparison=ck.compare(c),accepted=len(hist),steps=hist,source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (o.out/'actual.json').write_text(json.dumps(out,default=float))
    print('final',json.dumps({k:v for k,v in out.items() if k!='steps'},default=float),flush=True)
if __name__=='__main__':main()
