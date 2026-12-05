"""Three independent mirror-equivariant Cartesian displacement fields with the saved material map and full metric fixed."""
import numpy as np
from scipy import sparse
import osqp
from c9e73f4a_repaired_audit import WorldBank,CARRIER,META
from c9e73f4a_transport_solve import STATE,FROZEN,MATERIAL,Companion
from c9e73f4a_true_core_joint import check,Shoulder
from c9e73f4a_transport_parent import reopen
import json
WIDE='2396da47dba8eba60c2ab6ca752fd7c8f18b5a159e8d1d80b24c203e0463334f'
def restored(z):
    g,ch,c,*_=reopen(z.source,z.warm,z.collar,z.state,WIDE,z.guide,z.harmonic)
    a=json.loads(check(z.anchor,STATE));m=json.loads(check(z.carrier,CARRIER));q=json.loads(check(z.metadata,META))
    frozen=json.loads(check(z.frozen,FROZEN));fix=c[ch.nv+ch.nq:].copy()
    if (m['anchor'],m['frozen'],m['original_guide'],m['mix'])!=(STATE,FROZEN,MATERIAL,1.) or q['material_transport_sha256']!=CARRIER or fix.tolist()!=frozen['coordinates_and_fixed_metric'][-len(fix):]:raise ValueError('parent restoration')
    old=Shoulder(g.base,a['shape_modes'],np.unique(a['shape_knots']),a['shape'])
    ch.transport=Companion(old,m['t'],m['coefficients']);ch.transport_mix=1.
    return g,ch,c
from c9e73f4a_shape_integrals import radial
ORDER=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
BANDS=((.015,.115),(.030,.23),(.075,.35),(.125,.365),(.15,.55),(.25,.75),(.46,.92),(.66,.98))
def world(g,t,u):
    x=[g.base.at(t,u,*k) for k in ORDER];r=[radial(g,t,u,*k) for k in ORDER]
    return np.stack([x[0]*r[0],x[1]*r[0]+x[0]*r[1],x[2]*r[0]+x[0]*r[2],
        x[3]*r[0]+2*x[1]*r[1]+x[0]*r[3],x[4]*r[0]+x[1]*r[2]+x[2]*r[1]+x[0]*r[4],x[5]*r[0]+2*x[2]*r[2]+x[0]*r[5]]).transpose(0,2,3,1)
def observations(g,ch,c,t,u):
    X=[];wh=[]
    for i in range(0,len(t),2):
        ti=t[i:i+2];bank=WorldBank(g,ch,ti,u);v,vt,vu,_,ht,hu=bank.fields(c)
        R,_,A,*_=ch.reference(v,ch.fixed_radius,c,False);M=np.stack([A*vt,A*vu,R*ht,R*hu],axis=-1).reshape(-1,2,2)
        L=np.linalg.inv(M).reshape(len(ti),len(u),2,2)
        if not np.all(np.isfinite(L)):raise ValueError('frozen material map lost rank')
        X.append(world(g,ti,u));wh.append(L)
    return np.concatenate(X,axis=1),np.concatenate(wh,axis=0)
RELEASE=((2.**-22,.005),(2.**-22,.014),(.0011,.0085),(.002,.024),(.006,.045),(.011,.077),(.935,.999))
def bump(t,l,r,d):
    x=(2*t-l-r)/(r-l);v=np.maximum(0,1-x*x);p=2/(r-l)
    if d==0:return v**3
    if d==1:return -6*p*x*v*v
    return np.where(abs(x)<1,p*p*(-6+36*x*x-30*x**4),0.)
class Frame:
    def __init__(self,t,u,X,W,bands=BANDS,modes=6):
        self.t=t;self.u=u;self.X=X;self.W=W;self.bands=bands;self.m=modes;self.n=3*len(bands)*modes
        self.B=[np.array([.0015*bump(t,l,r,d) for l,r in bands]).T for d in range(3)]
        self.units=np.concatenate([np.repeat([min(1.,(b-a)/.1)**(1 if j==0 else 2) if (a,b) in RELEASE else 1. for a,b in bands],modes) for j in range(3)])
        self.T=[]
        for j in range(3):
            n=2*np.arange(modes)+(j!=0);phase=u[:,None]*n
            self.T.append([(np.sin if j==1 else np.cos)(phase+d*np.pi/2)*n**d for d in range(3)])
    def selected(self,z,i,j):
        C=z.reshape(3,-1,self.m)
        return np.stack([self.X[k,i,j]+np.stack([np.einsum('ij,jk,ik->i',self.B[a][i],C[l],self.T[l][b][j],optimize=True) for l in range(3)],axis=-1) for k,(a,b) in enumerate(ORDER)])
    def full(self,z):
        C=z.reshape(3,-1,self.m)
        return np.stack([self.X[k]+np.stack([self.B[a]@C[l]@self.T[l][b].T for l in range(3)],axis=-1) for k,(a,b) in enumerate(ORDER)])
    @staticmethod
    def values(H,W):
        X,T,U,P,Y,Z=H;first=T*W[...,0,0,None]+U*W[...,1,0,None];second=T*W[...,0,1,None]+U*W[...,1,1,None]
        dot=lambda a,b:(a*b).sum(-1)
        a,b,d=dot(first,first)-1,dot(first,second),dot(second,second)-1;h=np.hypot(a-d,2*b)
        ev=np.stack([.5*(a+d+h),.5*(a+d-h)])
        N=np.cross(T,U);det=dot(N,N)
        if np.min(det)<=0 or not np.all(np.isfinite(det)):raise ArithmeticError('deformed world lost rank')
        N/=np.sqrt(det[...,None]);E,F,G=dot(T,T),dot(T,U),dot(U,U);aa,ab,bb=dot(N,P),dot(N,Y),dot(N,Z)
        m=(G*aa-2*F*ab+E*bb)/(2*det);k=abs(m)+np.sqrt(np.maximum(0,m*m-(aa*bb-ab*ab)/det))
        return ev,k,np.linalg.norm(X,axis=-1)
    def diag(self,z,detail=False):
        ev,k,d=self.values(self.full(z),self.W);out=np.array([np.abs(ev).max(),np.max(abs(1/(1+ev)-1)),k.max(),d.max(),2*k.max()*d.max(),np.mean(ev*ev)**.5])
        return (out,(ev,k,d)) if detail else out
    def linear(self,z):
        _,(ev,k,d)=self.diag(z,True);points=[];targets=[];lens=[]
        for t,x in enumerate([ (abs(ev[0]),850),(abs(ev[1]),850),(k,650),(d,300) ]):
            a,n=x;flat=a.ravel();idx=np.argpartition(flat,-min(n,len(flat)))[-n:];more=[]
            for aa in np.array_split(np.arange(len(self.t)),min(20,len(self.t))):
                for bb in np.array_split(np.arange(len(self.u)),min(6,len(self.u))):
                    l,r=np.unravel_index(a[aa[:,None],bb].argmax(),(len(aa),len(bb)));more.append(aa[l]*len(self.u)+bb[r])
            idx=np.unique(np.r_[idx,more,np.arange(0,len(flat),max(1,len(flat)//70))]);ii,jj=np.unravel_index(idx,a.shape);points.extend(zip(ii,jj));targets.extend([t]*len(ii));lens.append(len(ii))
        i,j=np.asarray(points).T;tag=np.asarray(targets);H=self.selected(z,i,j);W=self.W[i,j]
        def obs(x):
            e,k,d=self.values(x,W);return np.choose(tag,(e[0],e[1],k,d))
        v=obs(H);J=np.zeros((len(v),self.n));block=self.n//3
        for a,(ds,du) in enumerate(ORDER):
            for l in range(3):
                step=1e-7;up=H.copy();dn=H.copy();up[a,:,l]+=step;dn[a,:,l]-=step
                sens=(obs(up)-obs(dn))/(2*step)
                bs=(self.B[ds][i,:,None]*self.T[l][du][j,None,:]).reshape(len(v),-1)
                J[:,l*block:(l+1)*block]+=sens[:,None]*bs
        self.row_indices=i,j,tag
        cuts=np.cumsum([lens[0]+lens[1],lens[2]])
        return np.split(J,cuts),np.split(v,cuts)
def fit(p,guard,z,rounds=3,save=None):
    baseline=guard.diag(np.zeros_like(z))
    for it in range(rounds):
        (G,K,D),(a,k,d)=p.linear(z);G,K,D=[v*p.units for v in (G,K,D)];old=guard.diag(z);n=len(z);m=len(a);A=sparse.vstack([np.c_[G,-np.ones(m)],np.c_[-G,-np.ones(m)],np.c_[K,0*k],np.c_[D,0*d],sparse.eye(n+1)],format='csc');best=None
        # Tighten both independently at the original physical extremal stations; use whole-grid acceptance as well.
        wall_k=max(3.8919955017,baseline[2]);wall_r=max(1.2846194733,baseline[3]);goal=np.r_[-a,a,wall_k-k,wall_r-d]
        for trust,reg in ((.025,2e-4),(.09,.00014),(.30,.00010)):
            H=(G.T@G)/m+reg*np.eye(n);l=np.r_[np.full(len(goal),-np.inf),np.full(n,-trust),0.];u=np.r_[goal,np.full(n,trust),1.008*abs(a).max()]
            qp=osqp.OSQP();qp.setup(P=sparse.block_diag([H,sparse.csc_matrix((1,1))],format='csc'),q=np.r_[G.T@a/m,1.],A=A,l=l,u=u,max_iter=4000,eps_abs=5e-7,eps_rel=2e-6,verbose=False)
            res=qp.solve();del qp
            if res.x is None or res.info.status_val not in (1,2,7) or not np.all(np.isfinite(res.x)):continue
            for alpha in (1.,.5,.2,.075,.025,.008):
                trial=z+alpha*res.x[:n]*p.units;diag=guard.diag(trial)
                if diag[2]>wall_k+3e-7 or diag[3]>wall_r+5e-8 or diag[4]>max(9.9996,baseline[4])+3e-6 or diag[0]>old[0]+2e-7:continue
                val=diag[0]+.20*diag[5]
                if val<old[0]+.20*old[5] and (best is None or val<best[0]):best=val,trial,diag
        if best is None:print('hold',it,old.tolist(),flush=True);break
        z=best[1]
        if save is not None:save(z,best[2])
        print('accept native Cartesian',it,old.tolist(),best[2].tolist(),flush=True)
    return z
