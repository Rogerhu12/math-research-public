"""Solve complete forward rolling-center constraints at their true normal angles, plus reverse supports against all terminal circles. Keep the resolved 4096-node physical fronts."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from numpy.polynomial.legendre import leggauss
from r940_close_the_two_actual_elliptic_exit_meridians_at_one_pole_height_and_one_intrinsic_length import axis_data
from r940_develop_noninfinitesimal_analytic_elliptic_waists_to_a_herglotz_admissible_positive_exit import dth
class Primitive:
    def __init__(self,A,z,beta,q,r):
        self.A=A;self.z=z;self.b=beta;self.t=np.pi/2+beta;self.q=q;self.r=r
        t,w=leggauss(10);self.g=(t+1)/2;self.w=w/2;self.prefix=np.zeros((len(q),3,len(q)))
        for j in range(len(q)-1):
            self.prefix[j+1]=self.prefix[j]
            for side,h in enumerate(self.piece(np.array([j]),np.array([q[j+1]]))):
                self.prefix[j+1,:,j+side]+=h[0]
    def piece(self,ids,q):
        a=self.q[ids];v=q-a;g=a[:,None]+v[:,None]*self.g
        t=(g-a[:,None])/(self.q[ids+1]-a)[:,None];s=t**3*(10-15*t+6*t*t)
        al=-self.b+self.t*g;vec=np.stack([-np.sin(al),np.cos(al),np.ones_like(al)],axis=2)
        w=v[:,None]*self.t*self.w
        return [np.sum((w*h)[:,:,None]*vec,axis=1) for h in [1-s,s]]
    def at(self,v):
        j=np.clip(np.searchsorted(self.q,v,side='right')-1,0,len(self.q)-2);ii=np.arange(len(v));M=self.prefix[j].copy()
        for side,h in enumerate(self.piece(j,v)):M[ii,:,j+side]+=h
        a=-self.b+self.t*v;nu=np.stack([np.cos(a),np.sin(a)],1);Z0=np.array([self.A,self.z])-self.r*nu
        return M,Z0,nu
    def forward(self,v,limit):
        # For fan directions the stationary point maximizes the prescribed line functional.
        # The two endpoint rows cover every direction outside the fan.
        angle=np.arctan2(v[:,1],v[:,0]);idx=(angle>=-self.b)&(angle<=np.pi/2)
        pairs=[(v,limit,np.zeros(len(v))),(v,limit,np.ones(len(v))),(v[idx],limit[idx],(angle[idx]+self.b)/self.t)]
        rs=[];ys=[]
        for u,lim,qr in pairs:
            M,Z0,_=self.at(qr);rs.append(np.einsum('ij,ijk->ik',u,M[:,:2]));ys.append(lim-(u*Z0).sum(1))
        return np.concatenate(rs),np.concatenate(ys)
def solve(F,N,ds,r,B,margin,head=None):
    q=np.unique(np.r_[0,.00001,.0001,.001,.004,np.linspace(.014,1,37)]);nn=len(q);nv=2*nn+2+int(head is not None)
    qrev=[np.unique(np.r_[q,np.linspace(0,1,129)]) for _ in ds]
    cen=F-r*N;h=(cen*N).sum(1);az=2*np.pi*np.arange(160)/160;u=np.stack([np.cos(az),np.sin(az)],1)
    base=[];bounds=[];eq=[];er=[];arcs=[]
    for i,d in enumerate(ds):
        M=Primitive(d['A'],d['z'],d['beta'],q,r);arcs.append(M);loc=slice(i*nn,(i+1)*nn);g=N[:,[i,2]]
        z=1-np.maximum(g[:,0],0)**2/(N[:,:2]**2).sum(1)
        rows,bb=M.forward(np.vstack((g,u)),np.r_[h-margin*z,np.full(len(u),(B-r)*np.cos(np.pi/160))])
        A=np.zeros((len(bb),nv));A[:,loc]=rows;base.append(A);bounds.append(bb)
        for j,tgt in enumerate([-d['A'],-d['z'],0.,d['Rend']]):
            e=np.zeros(nv)
            if j<3:e[loc]=M.prefix[-1,j]
            else:e[i*nn]=1
            if j==1:e[-2]=-1
            if j==2:e[-1]=-1
            eq.append(e);er.append(tgt)
    if head is not None:
        for i in range(2):
            idx=np.arange(1,nn);A=np.zeros((len(idx),nv));A[np.arange(len(idx)),i*nn+idx]=1;A[:,2*nn]=-1
            base.append(A);bounds.append(np.zeros(len(idx)))
    grid=np.unique(np.r_[q,np.linspace(0,1,2501)])
    hist=[];mem={}
    for it in range(8):
        AA=base.copy();bb=bounds.copy()
        for i,M in enumerate(arcs):
            mat,off,nu=M.at(qrev[i]);mc=np.max(cen[:,[i,2]]@nu.T,axis=0)
            A=np.zeros((len(nu),nv));A[:,i*nn:(i+1)*nn]=-np.einsum('ij,ijk->ik',nu,mat[:,:2]);AA.append(A)
            bb.append((nu*off).sum(1)-mc-margin*np.sin(np.pi*qrev[i])**2)
        tar=np.zeros(nv);tar[-2]=1 if head is None else .01
        if head is not None:tar[2*nn]=1
        res=linprog(tar,A_ub=np.vstack(AA),b_ub=np.concatenate(bb),A_eq=eq,b_eq=er,bounds=[(r,None)]*(2*nn)+([] if head is None else [(r,None)])+[(max(d['z'] for d in ds) if head is None else max(head,max(d['z'] for d in ds)),B),(.1,None)],method='highs')
        if not res.success:return dict(ok=False,status=res.message,history=hist),{}
        hlist=[];more=False
        for i,M in enumerate(arcs):
            m,z,nu=M.at(grid);co=res.x[i*nn:(i+1)*nn];Z=m[:,:2]@co+z;mx=np.max(cen[:,[i,2]]@nu.T,axis=0)-(Z*nu).sum(1)
            up=mx+margin*np.sin(np.pi*grid)**2;ids=np.argsort(up)[-16:];gr=grid[ids[up[ids]>2e-8]]
            if len(gr):
                union=np.union1d(qrev[i],gr);more=more or len(union)>len(qrev[i]);qrev[i]=union
            hlist.append([mx.max(),np.max(np.linalg.norm(Z,axis=1))+r])
            mat,zz,nm=M.at(q[1:]);Z=mat[:,:2]@co+zz;mem['az'+str(i)]=Z+r*nm;mem['R'+str(i)]=co
        hist.append(hlist)
        if not more:break
    mem.update(q=q,HL=res.x[-2:]);return dict(ok=True,H=res.x[-2],L=res.x[-1],history=hist),mem
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    raw=json.loads(next(inp.rglob('controlled-complete-waist-jet-and-mutual-support-comparisons.json')).read_text());done=set();rows=[];saved=[]
    for name,sha in raw['members']:
        f=next(inp.rglob(name));assert hashlib.sha256(f.read_bytes()).hexdigest()==sha
        data=np.load(f);a,b,c,e,mu,L,p,_=data['parameters'];key=(a,b,e)
        if key in done:continue
        done.add(key);Y=data['world'];n=len(Y);F=Y[:,2:5];V=Y[:,8:11];N=np.cross(dth(F),V);N/=np.linalg.norm(N,axis=1)[:,None]
        ds=[axis_data(Y,0,0,[e,mu,np.sqrt(1+.025/mu)]),axis_data(Y,n//4,1,[e,mu,np.sqrt(1+.025/mu)])]
        for B,r,margin in cfg['windows']:
            ans,mem=solve(F,N,ds,r,B,margin);rr=dict(waist=[a,b,c],eps=e,parent=sha,B=B,r=r,margin=margin,**ans)
            if mem:
                f=out/f'continuously-forward-exposed-analytic-meridians-{a}-{b}-{e}-{B}-{r}-{margin}.npz'
                np.savez_compressed(f,**mem,world=Y,J=data['J'],parameters=[e,mu,L,p,B],waist=[a,b,c],rolling_radius=r)
                ss=hashlib.sha256(f.read_bytes()).hexdigest();saved.append([f.name,ss]);rr['member']=ss
            rows.append(rr);print(json.dumps(rr),flush=True)
    (out/'complete-forward-and-exchanged-reverse-exposure-on-resolved-beta-fronts.json').write_text(json.dumps(dict(rows=rows,members=saved)))
if __name__=='__main__':main()
