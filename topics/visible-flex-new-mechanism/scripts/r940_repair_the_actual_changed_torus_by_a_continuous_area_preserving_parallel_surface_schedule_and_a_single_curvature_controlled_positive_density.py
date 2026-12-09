"""Constant-total-area parallel tori on the actual seven-step physical end
field. Select the continuous offset schedule and one smooth positive material
density using complete registered two-by-two spectra and both curvature signs."""
from pathlib import Path
import json
import numpy as np
from scipy.spatial import cKDTree
from scipy.interpolate import PchipInterpolator
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,vstack,hstack,eye,diags
from joint_terminal_world_and_induced_target_curvature import Family,scalar_jets,time_pair,map_at,map_hessian,frame,material,orient,product_curvature,reg_jet,report
from geometry import Basis
OFF=np.linspace(-.018,.018,121);OFF[60]=0.;SH=11,13

class Shape(Family):
 def setup(self,k):
    self.at(1.,self.mark);self.select(material((31,37),.461))
    self.x=k['control'];self.area0=None;self.area_m={};self.aq=material((89,103),.381)
 def changed(self,t,p,registered=True):
    if registered:z,J=map_at(t,p,self.layers)
    else:z=p;J=None
    W=self.raw(t,z);i,h=time_pair(t,self.tau);c=(1-h)*self.x[i]+h*self.x[i+1];base=W.copy()
    for ci,(kind,cc,v,r,di) in zip(c,self.spec):
        if ci==0:continue
        sel=np.flatnonzero(np.sum((base[:,0]-cc)**2,axis=1)<r*r)
        W[sel]+=ci*scalar_jets(base[sel],kind,cc,v,r)[:,:,None]*di
    return W,J
 def measure(self,t):
    if t not in self.area_m:
        W,_=self.changed(t,self.aq,False);N,rho,G,k,V=frame(W);A=rho.mean()
        if t==0:self.area0=A
        S=(self.area0/A)**.5
        self.area_m[t]=S,float(np.sum(rho*k.mean(axis=1))/(S*rho.sum())),A
    return self.area_m[t]
class Pos:pass
def pos(f,t,p):
 W,J=f.changed(t,p);s,H,A=f.measure(t);N,rho,g,k,D=frame(W);T=W[:,1:3]
 B=np.einsum('ni,nji->nj',N,W[:,3:])[:,[0,1,1,2]].reshape(-1,2,2)
 dN=-B@np.linalg.solve(g,T);RT=J.transpose(0,2,1)@T*s;RN=J.transpose(0,2,1)@dN
 v=Pos();v.X=s*W[:,0];v.N=N;v.K=k/s;v.T=RT;v.dN=RN;v.H=H;v.A=A;v.J=J;v.W=W;v.s=s
 if t in (0.,1.):_,v.C=map_hessian(t,p,f.layers)
 return v
def sympack(A):return A[:,[0,0,1],[0,1,1]]
def eigen(a):
 g,b,c=a.T;disc=np.hypot(g-c,2*b)
 return (g+c-disc)/2,(g+c+disc)/2
def cand(x,normal,k,r,hm):
 d=OFF;den=1-2*d*hm
 if min(den)<=0 or max(abs(d))*abs(k).max()>.25:raise ArithmeticError('parallel regularity at finite sites')
 kl,ku=k.min(),k.max()
 return r*np.sqrt(den)*np.maximum(abs(kl/(1-d*kl)),abs(ku/(1-d*ku)))
def ball_data(X,N,r,d,hm):
 Z=X+d*N;rr=r*np.sqrt(1-2*d*hm);tree=cKDTree(Z);rows=[]
 for sg in (-1,1):
    _,j=tree.query(Z+sg*rr*N,k=18);i=np.broadcast_to(np.arange(len(Z))[:,None],j.shape)
    v=Z[j]-Z[i];ds=np.sum(v*v,axis=-1);power=2*rr*sg*np.einsum('nki,ni->nk',v,N)/np.maximum(ds,1e-20);power[ds<1e-12]=-np.inf
    q=np.argsort(power.ravel())[-112:];rows.extend(np.column_stack((i.ravel()[q],j.ravel()[q])).tolist())
 return np.unique(rows,axis=0)
def workball(X,N,r,hm,ids,d):
 i,j=ids.T;v=X[j]-X[i];n=N[j]-N[i];a=(v*N[i]).sum(axis=1);b=(n*N[i]).sum(axis=1);s=(v*v).sum(axis=1);z=(v*n).sum(axis=1);h=(n*n).sum(axis=1)
 D=np.atleast_1d(d)[:,None];return (2*r*np.sqrt(1-2*D*hm)*abs(a+D*b)/(s+2*D*z+D*D*h)).max(axis=1)
class Target:
 def __init__(self,f,p):
    a=pos(f,0.,p);b=pos(f,1.,p);ss=lambda x:dict(W=x.W,s=x.s)
    s0,s1=ss(a),ss(b);k,*_=product_curvature(a,s0,b,s1);T0,U0=reg_jet(a,s0);T1,U1=reg_jet(b,s1)
    T=np.concatenate((T0,T1),axis=-1)/np.sqrt(2);U=np.concatenate((U0,U1),axis=-1)/np.sqrt(2);H=T@T.transpose(0,2,1);self.Q=np.linalg.inv(np.linalg.cholesky(H))
    inv=np.linalg.inv(H);gamma=U@(inv@T).transpose(0,2,1);w=np.stack([inv[:,0,0],2*inv[:,0,1],inv[:,1,1]],axis=1);div=(w[:,:,None]*gamma).sum(axis=1)
    self.B=Basis(p,*SH,2).b;self.L=sum(self.B[j+3].multiply(w[:,j,None]) for j in range(3))-sum(self.B[j+1].multiply(div[:,j,None]) for j in range(2))
    self.inv=inv;self.k=k;self.r=f.cap/10
 def price(self,z,grad=False):
    a,g,h=[b@z for b in self.B[:3]];lap=self.L@z;G=np.stack([g,h],axis=1);GG=np.einsum('nij,nj->ni',self.inv,G);e=(G*GG).sum(axis=1)
    K=self.k/a-lap/(2*a*a)+e/(2*a**3)
    if not grad:return a,self.r**2*K
    J=self.B[0].multiply((-self.k/a**2+lap/a**3-1.5*e/a**4)[:,None])-self.L.multiply((.5/a**2)[:,None])
    J+=sum(self.B[i+1].multiply((GG[:,i]/a**3)[:,None]) for i in range(2))
    return a,self.r**2*K,self.r**2*J
class Data:
 def __init__(self,f,t,p,target):
    z=pos(f,t,p);self.h=z.H;Q=target.Q;T=Q@z.T;D=Q@z.dN;mix=T@D.transpose(0,2,1)
    self.g=[sympack(T@T.transpose(0,2,1)),sympack(mix+mix.transpose(0,2,1)),sympack(D@D.transpose(0,2,1))]
    r=f.cap/10;self.focus=cand(z.X,z.N,z.K,r,z.H)
    ids=np.unique(np.vstack([ball_data(z.X,z.N,r,d,z.H) for d in (OFF[0],0.,OFF[-1])]),axis=0)
    self.ball=workball(z.X,z.N,r,z.H,ids,OFF);self.signs=np.ones((len(OFF),3))*10
    if t==1:
        a=pos(f,1.,np.vstack((f.mark,f.chords)));M=len(f.mark)
        for j,d in enumerate(OFF):
            y=(a.X+d*a.N)/np.sqrt(1-2*d*a.H)
            self.signs[j]=[orient(f.x0,y[:M],v)[0]**.5/f.cap for v in f.measures]+[(np.linalg.norm(y[-1]-y[-2])-f.cap)/2]
 def spec(self,d):
    return eigen((self.g[0]+d*self.g[1]+d*d*self.g[2])/(1-2*d*self.h))
 def row(self,d,a):
    l,h=self.spec(d);return max(1-np.min(l/a),np.max(h/a)-1)
def schedule(data,z,ts):
    er=np.array([[g.row(d,z) for d in OFF] for g in data]);ge=np.array([np.maximum(g.focus,g.ball) for g in data]);valid=np.ones_like(ge,dtype=bool)
    valid[0]=False;valid[0,60]=True;valid[-1]&=(data[-1].signs[:,:2].min(axis=1)>.3005)&(data[-1].signs[:,2]>.045)
    if not np.all(valid.any(axis=1)):raise ArithmeticError('endpoint window empty')
    cap=max(.99982,np.where(valid,ge,np.inf).min(axis=1).max()+1e-6);valid&=ge<=cap
    e=np.where(valid,er,np.inf).min(axis=1).max();valid&=er<=e+.00011
    cost=np.where(valid[0],0.,np.inf);paths=[]
    for i in range(1,len(ts)):
        allc=cost[:,None]+(OFF[:,None]-OFF[None,:])**2/max(1e-8,ts[i]-ts[i-1])
        idx=allc.argmin(axis=0);cost=np.where(valid[i],allc[idx,np.arange(len(OFF))]+1e-4*OFF**2,np.inf);paths.append(idx)
    ix=[int(cost.argmin())]
    for q in paths[::-1]:ix.append(int(q[ix[-1]]))
    ix=np.array(ix[::-1]);return ix,e,cap
def fit(tg,data,ix,z):
    l,u=zip(*(g.spec(d) for g,d in zip(data,OFF[ix])));lo=np.min(l,axis=0);hi=np.max(u,axis=0)
    B=tg.B[0];old,K,J=tg.price(z,True);kc=max(.992,abs(K).max()+1e-5);n=len(z)
    A=vstack([B,-B,J,-J]).tocsr();I=eye(n,format='csr')
    C=vstack([hstack((A,csr_matrix((A.shape[0],n)))),hstack((I,-I)),hstack((-I,-I))]).tocsr()
    def test(e):
        rhs=np.r_[lo/(1-e),-hi/(1+e),kc-K+J@z,kc+K-J@z,np.ones(n),-np.ones(n)]
        return linprog(np.r_[np.zeros(n),np.ones(n)],A_ub=C,b_ub=rhs,bounds=[(.65,1.45)]*n+[(0.,.5)]*n,method='highs')
    a=0.;b=max(1-min(lo/old),max(hi/old)-1)+.000002;best=z.copy()
    for i in range(15):
        e=.5*(a+b);res=test(e)
        if res.success:b=e;best=res.x[:n]
        else:a=e
    for t in (1.,.5,.25,.125,.0625):
        c=np.rint((z+t*(best-z))*2**32)/2**32;zz,k=tg.price(c)
        if min(c)>0 and max(abs(k))<=kc+.00001 and max(1-min(lo/zz),max(hi/zz)-1)<max(1-min(lo/old),max(hi/old)-1):return c
    return z
def inspect(f,t,p,tg,z,d):
    a=pos(f,t,p);Q=tg.Q;g=Q@(a.T+d*a.dN);g=g@g.transpose(0,2,1)/(1-2*d*a.H);den,k=tg.price(z);w=np.linalg.eigvalsh(g)/den[:,None]
    r=f.cap/10;foc=r*np.sqrt(1-2*d*a.H)*np.max(abs(a.K/(1-d*a.K)))
    ids=ball_data(a.X,a.N,r,d,a.H);ball=float(workball(a.X,a.N,r,a.H,ids,[d])[0])
    return [t,d,w[:,0].min(),w[:,1].max(),foc,ball,max(abs(k))]
def main():
 p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
 k=np.load(p/'actual_endpoint_physical_controls_after_all_time_peak_feedback_and_true_area_derivatives.npz');f=Shape(p);f.setup(k);f.measure(0.)
 ww=k['held_witness'];v=k['full_held_records'][1];ts=np.unique(v[:,0]);hot=set()
 for field in (2,3,4,5):
    ids=np.argsort(v[:,field] if field==2 else -v[:,field])[:90]
    for j in ids:hot.update(map(tuple,ww[j,1:].reshape(-1,2)))
 extra=np.array(sorted(hot));grid=np.vstack((material((31,43),.315),extra));tg=Target(f,grid);ds=[Data(f,t,grid,tg) for t in ts]
 z=np.ones(np.prod(SH));hist=[]
 for it in range(4):
    i,e,g=schedule(ds,tg.price(z)[0],ts);z0=z.copy();z=fit(tg,ds,i,z);hist.append([it,e,g,float(max(abs(z-z0)))])
 ix,e,g=schedule(ds,tg.price(z)[0],ts);offset=OFF[ix];interp=PchipInterpolator(ts,offset)
 audit_t=np.unique(np.r_[ts,(ts[1:]+ts[:-1])/2,(np.arange(37)+.318)/37])
 def audit(shape,off):
    q=np.vstack((material(shape,off),extra));T=Target(f,q);rows=[]
    for t in audit_t:rows.append([inspect(f,t,q,T,np.ones(len(z)),0.),inspect(f,t,q,T,z,float(interp(t)))])
    return np.array(rows)
 arr=audit((53,67),.713);R=np.transpose(arr,(1,0,2));scores=[[max(1-a[:,2].min(),a[:,3].max()-1),a[:,4].max(),a[:,5].max(),a[:,6].max()] for a in R]
 np.savez_compressed(out/'true_area_preserving_parallel_torus_schedule_and_one_positive_common_density.npz',time=ts,offset_rational_indices=ix,offset=offset,density_controls=z,numerator=np.rint(z*2**32).astype(np.int64),
           full_audit=arr,contact_points=extra,endpoint_window=ds[-1].signs[ix[-1]],reference_controls=k['control'])
 rr=dict(work_frames=len(ts),independent_frames=len(audit_t),audit_points=53*67+len(extra),work_metric=e,work_geo=g,history=hist,range_offset=[offset.min(),offset.max()],
    endpoint=offset[-1],new_marked_and_unmarked=ds[-1].signs[ix[-1]].tolist(),actual_field_old_and_new=scores,
    positive_density_control_range=[min(z),max(z)],old_and_new_time_of_max_focal=[float(a[a[:,4].argmax(),0]) for a in R])
 report(out,'actual-parallel-area-preserving-physical-repair-with-one-true-smooth-target-density.json',rr)
 print('constant-area-parallel-physical-torus-and-target',rr,flush=True)
if __name__=='__main__':main()
