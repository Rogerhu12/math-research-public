"""A second positive global marking using the actual spatial directions of the outward parallel."""
from pathlib import Path
import json,sys
import numpy as np
from r940_evaluate_the_global_positive_material_clock_on_the_gated_rolling_sphere import MaterialWorld,unit,outer,frames,load_single

class SpatialWorld(MaterialWorld):
    def __init__(self,w,pg,t):
        super().__init__(w,pg,t);c=self.c;s=c.nodes;Y,T,_=c.contour(s)
        B=Y+c.r*np.stack([T[:,1],-T[:,0]],axis=1)-c.C
        self.phi=np.unwrap(np.arctan2(B[:,1],B[:,0]));assert np.all(np.diff(self.phi)>0)
    def lookup(self,v):
        c=self.c;a=np.arctan2(v[:,2],v[:,0]);a=self.phi[0]+np.remainder(a-self.phi[0],2*np.pi)
        j=np.clip(np.searchsorted(self.phi,a,'right')-1,0,len(c.nodes)-2);lo=c.nodes[j];hi=c.nodes[j+1]
        for _ in range(44):
            s=(lo+hi)/2;Y,T,_=c.contour(s)
            Z=Y+c.r*np.stack([T[:,1],-T[:,0]],axis=1)-c.C
            test=Z[:,0]*v[:,2]-Z[:,1]*v[:,0]
            lo=np.where(test>=0,s,lo);hi=np.where(test>=0,hi,s)
        s=(lo+hi)/2;Y,T,_=c.contour(s);N=np.stack([T[:,1],np.zeros(len(s)),-T[:,0]],axis=1)
        Z=Y+c.r*N[:,[0,2]]-c.C
        d=np.einsum('ij,ij->i',Z,N[:,[0,2]])/np.maximum(1e-24,np.einsum('ij,ij->i',N,v))
        m=np.stack([c.lo+s,d*v[:,1]],axis=1);ok=(s>c.dl)&(s<c.L-c.dr)&(np.linalg.norm(m,axis=1)<5.79)
        return m,ok,T,N,d
    def chart_factor(self,x):return np.ones_like(x)
    def forward(self,m):
        c=self.c;Y,T,_=c.base(m[:,0]);Z=Y+c.r*np.stack([T[:,1],-T[:,0]],axis=1)-c.C
        p=np.stack([Z[:,0],m[:,1],Z[:,1]],axis=1);d=np.linalg.norm(p,axis=1);v=p/d[:,None]
        B=np.zeros((len(m),3,2));B[:,0,0]=T[:,0];B[:,2,0]=T[:,1];B[:,1,1]=1
        return v,(np.eye(3)-outer(v,v))@B/d[:,None,None]
    def radial(self,v):
        c=self.c;E=frames(v);x=v.copy();count=np.zeros(len(v),int)
        for amount in c.r*np.array([.03,.15,.43,.75,1.]):
            active=np.arange(len(v))
            for it in range(30):
                if len(active)==0:break
                u=x[active];X,N,_,DX=c.ray(u,differential=True,parallel=amount)
                e=E[active];D=X-c.C3;res=(e.transpose(0,2,1)@D[:,:,None])[:,:,0];err=np.linalg.norm(res,axis=1)
                good=(err<1e-8)&(np.einsum('ij,ij->i',D,v[active])>0)
                active=active[~good];u=u[~good];e=e[~good];DX=DX[~good];res=res[~good];err=err[~good]
                if len(active)==0:break
                q=frames(u);J=e.transpose(0,2,1)@DX@q;rhs=np.linalg.pinv(J,rcond=1e-13)@(-res[:,:,None]);step=(q@rhs)[:,:,0]
                step/=np.maximum(1.,np.linalg.norm(step,axis=1)/.25)[:,None];todo=np.arange(len(active))
                for power in range(24):
                    if len(todo)==0:break
                    y=unit(u[todo]+step[todo]*2.**(-power));Q=c.ray(y,parallel=amount)[0]-c.C3
                    new=np.linalg.norm((e[todo].transpose(0,2,1)@Q[:,:,None])[:,:,0],axis=1)
                    accepted=new<err[todo]
                    x[active[todo[accepted]]]=y[accepted];todo=todo[~accepted]
                count[active]+=1
        X,N,k=c.ray(x);vec=X-c.C3;d=np.einsum('ij,ij->i',vec,v);res=np.linalg.norm(vec-d[:,None]*v,axis=1)
        self.last_res=np.where(d>0,res,np.inf);self.last_count=count
        J=d[:,None,None]*(np.eye(3)-outer(v,N)/np.maximum(1e-15,np.einsum('ij,ij->i',v,N))[:,None,None])
        return X,N,k,J

def main():
    data=json.loads(Path(sys.argv[1]).read_text())['waists'];pg=load_single(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    j=np.arange(512);z=1-(2*j+1)/len(j);a=j*np.pi*(3-np.sqrt(5));u=np.stack([np.sqrt(1-z*z)*np.cos(a),z,np.sqrt(1-z*z)*np.sin(a)],axis=1)
    init=SpatialWorld(data[pg['waist']],pg,0.);xy=np.array([[-2.14,4.56],[-2.10,4.59],[-3.70,0.],[-4.285,0.]])
    v=unit(np.vstack([init.forward(xy)[0],u]));F=frames(v);X,A=init.at(v);Q,R=np.linalg.qr(A@F);inv=np.linalg.inv(R)
    rows=[];positions=[];derivatives=[];solved=[]
    for t in (0.,.5,1.):
        w=SpatialWorld(data[pg['waist']],pg,t);Y,B=w.at(v)
        ok=(init.last_res<1e-7)&(w.last_res<1e-7);vals=np.linalg.svd((B[ok]@F[ok])@inv[ok],compute_uv=False)**2
        row=dict(t=t,converged=int(ok.sum()),total=len(v),inversion_residual=float(w.last_res.max()),spectral_low=float(vals.min()),spectral_high=float(vals.max()),pair_chord=float(np.linalg.norm(Y[0]-Y[1])),pair_solved=bool(ok[:2].all()))
        rows.append(row);positions.append(Y);derivatives.append(B);solved.append(ok);print(json.dumps(row),flush=True)
    np.savez_compressed(out/'actual-spatial-material-movie.npz',world=positions,derivative=derivatives,ok=solved,v=v,ts=[0.,.5,1.])
    (out/'spatial-clock.json').write_text(json.dumps(rows))
if __name__=='__main__':main()
