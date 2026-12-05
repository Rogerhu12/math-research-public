"""Compute explicit whole-surface Gram and curvature for a rolled-cap pose and a smooth two-ended physical transition."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.spatial.transform import Rotation
from scipy import sparse
import osqp
from c9e73f4a_true_volterra import dot,box
from c9e73f4a_volterra_physical_fit import Directional,theta
from c9e73f4a_fixed_shoulder import fourth_order
def Bfunctions(S,s,q,ns=12,modes=3):
    a=.012*S;b=S-.012*S
    knots=np.r_[[a]*3,np.linspace(a,b,ns),[b]*3];B=BSpline(knots,np.eye(len(knots)-4)[:,3:-3],3)
    w=(s>=a)&(s<=b);rad=[B(np.clip(s,a,b),k)*w[:,None] for k in range(3)];k=2*np.arange(modes+1);ang=[np.cos(q[:,None]*k),-k*np.sin(q[:,None]*k),-k*k*np.cos(q[:,None]*k)]
    return rad,ang
def wg(S,s,q,c):
    rb,ab=Bfunctions(S,s,q);C=c.reshape(rb[0].shape[1],ab[0].shape[1])
    lo=.32*S;hi=.72*S;v=np.clip((s-lo)/(hi-lo),0,1);g=[box(v),30*v*v*(1-v)**2/(hi-lo),60*v*(1-v)*(1-2*v)/(hi-lo)**2]
    return [rb[i]@C@ab[j].T+(g[i][:,None] if j==0 else 0) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
def pose(z):return Rotation.from_rotvec([0,z[2],0]).as_matrix(),np.array([z[0],0,z[1]])
class Diagonal:
    def __init__(self,m,nq=96,stride=2):
        Directional.shoot=fourth_order;f=Directional(m,nq);o=f.build([],False);s=m.s
        ol=o['OL'];orr=o['OR'];R=o['rot'];X=o['xl'];xr=o['xr'];mid=o['mid'];self.q=f.q;self.body=m.body
        a=o['h'][:,:,None]/m.r[:,None,None];ex=np.array([1.,0,0])
        c0,c1,c2=f.Ls;cl=X-c0[None];V=ol[...,0];C=[np.stack([v[i] for v in f.rc]) for i in range(6)]
        ix=np.unique(np.r_[np.arange(0,len(s),stride),len(s)-1]);self.ids=ix;self.s=s[ix];self.S=s[-1];self.r=m.r[ix,None]
        self.L=[v[ix] for v in [X,V,c1[None]+theta(cl),a*ol[...,2],theta(V),c2[None]+theta(theta(cl))]]
        w=xr-C[0];ox=X[mid,0]-R@xr[mid,0];v=orr[...,0]
        self.R=[(z[ix]@R.T+(ox if i==0 else 0)) for i,z in enumerate([xr,v,C[2]+theta(w),a*orr[...,2],C[4]+theta(v-C[1]),C[5]+theta(theta(w))])]
        self.rb,self.ab=Bfunctions(self.S,self.s,self.q);self.block=self.rb[0].shape[1]*self.ab[0].shape[1];self.n=3+3*self.block
        self.fixed=wg(self.S,self.s,self.q,np.zeros(self.block))
    def world(self,z):
        R,T=pose(z);D=[y@R.T-x+(T if i==0 else 0) for i,(x,y) in enumerate(zip(self.L,self.R))]
        cc=z[3:].reshape(3,self.rb[0].shape[1],self.ab[0].shape[1]);w,ws,wu,wss,wsu,wuu=[np.stack([a+self.rb[i]@c@self.ab[j].T for c in cc],axis=-1) for a,(i,j) in zip(self.fixed,((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)))]
        X,V,U,P,Y,Z=[x+w*d for x,d in zip(self.L,D)];V+=ws*D[0];U+=wu*D[0];P+=2*ws*D[1]+wss*D[0];Y+=ws*D[2]+wu*D[1]+wsu*D[0];Z+=2*wu*D[2]+wuu*D[0]
        E,F,G=dot(V,V),dot(V,U),dot(U,U);N=np.cross(V,U);det=dot(N,N)
        if np.min(det)<1e-11:raise ArithmeticError('singular blend')
        N/=np.sqrt(det[...,None]);A,B,C=dot(N,P),dot(N,Y),dot(N,Z);me=(G*A-2*F*B+E*C)/(2*det);k=abs(me)+np.sqrt(np.maximum(0,me**2-(A*C-B*B)/det))
        e=E-1;f=F/self.r;g=G/self.r**2-1;d=np.hypot(e-g,2*f);L=np.stack([.5*(e+g+d),.5*(e+g-d)])
        return L,k,2*np.linalg.norm(X,axis=-1),np.array([w.min(),w.max(),X[...,0].min()])
def top(x,k):
    flat=x.ravel();return np.unique(np.r_[np.argpartition(flat,-min(k,len(flat)))[-k:],np.arange(0,len(flat),max(1,len(flat)//80))])
def fit_diagonal(p,guard,z,iters=10,checkpoint=None):
    def diag(obj,z):
        L,K,D,w=obj.world(z);return np.array([abs(L).max(),K.max()*D.max(),D.max(),np.mean(L**2)**.5])
    history=[]
    for it in range(iters):
        L,K,D,_=p.world(z);ig=top(abs(L),660);ik=top(K,260);id=top(D,180);nr=len(z)
        def rows(obj,z):
            l,k,d,_=obj.world(z);return np.r_[l.ravel()[ig],k.ravel()[ik],d.ravel()[id]]
        v=rows(p,z);J=np.stack([(rows(p,z+1.5e-5*k)-v)/1.5e-5 for k in np.eye(nr)],axis=1);G,B,C=np.split(J,[len(ig),len(ig)+len(ik)]);g,k,d=np.split(v,[len(ig),len(ig)+len(ik)])
        A=np.vstack([np.c_[G,-np.ones(len(g)),np.zeros((len(g),2))],np.c_[-G,-np.ones(len(g)),np.zeros((len(g),2))],np.c_[B,np.zeros(len(k)),-np.ones(len(k)),np.zeros(len(k))],np.c_[C,np.zeros((len(d),2)),-np.ones(len(d))]])
        rhs=np.r_[-g,g,-k,-d];orig=diag(guard,z);best=None
        for ang,wa,pen,reg in [(.015,.25,.03,.0004),(.035,.65,.05,.001),(.075,.9,.08,.003)]:
            bounds=[(-ang,ang)]*3+[(-wa,wa)]*(nr-3)+[(0,abs(L).max()*1.005),(0,1.002*K.max()),(0,1.0008*D.max())]
            norm=1./len(g);H=norm*G.T@G+np.diag(np.r_[np.full(3,4.0*reg),np.full(nr-3,reg)]);obj=np.r_[norm*G.T@g,1,pen*D.max(),pen*K.max()]
            bounds=np.array(bounds);mat=sparse.vstack([sparse.csc_matrix(A),sparse.eye(nr+3)],format='csc');PP=sparse.block_diag((sparse.csc_matrix(H),sparse.csc_matrix((3,3))),format='csc');qp=osqp.OSQP();qp.setup(P=PP,q=obj,A=mat,l=np.r_[np.full(len(rhs),-np.inf),bounds[:,0]],u=np.r_[rhs,bounds[:,1]],max_iter=2500,verbose=False,eps_abs=7e-5,eps_rel=4e-5);lp=qp.solve();del qp
            if lp.x is None or not np.all(np.isfinite(lp.x)) or lp.info.status_val not in (1,2,7):continue
            for a in [1,.5,.2,.075,.025]:
                trial=z+a*lp.x[:nr];vv=diag(guard,trial)
                if not np.all(np.isfinite(vv)) or vv[0]>orig[0]*1.0002 or vv[1]>orig[1]+.0002 or vv[2]>max(orig[2],p.body.mark/.2)+.0001:continue
                val=vv[0]+.065*vv[1]+.25*vv[3]
                if best is None or val<best[0]:best=val,trial,vv
        if best is None:break
        z=best[1];history.append([orig.tolist(),best[2].tolist()]);
        if checkpoint is not None:checkpoint(z,it,history)
        print('blend',it,history[-1],flush=True)
    return z,history

class MatrixBlend(Diagonal):
    def __init__(self,m,angles=100,stride=2,radial=15,modes=4):
        super().__init__(m,angles,stride);self.radial=radial;self.modes=modes;L=self.S
        self.knots=np.r_[[.001*L]*3,np.linspace(.001*L,.995*L,radial),[.995*L]*3];self.spl=BSpline(self.knots,np.eye(len(self.knots)-4)[:,3:-3],3)
        self.nc=self.spl.c.shape[1]*(modes+1);self.n=3+9*self.nc
        self.rad,self.angle=self.banks(self.s,self.q);self.dsdu=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
    def banks(self,s,q):
        lo=self.knots[0];hi=self.knots[-1];rr=[self.spl(np.clip(s,lo,hi),i)*((s>=lo)&(s<=hi))[:,None] for i in range(3)];n=2*np.arange(self.modes+1)
        ag=np.array([[np.cos(q[:,None]*n),-n*np.sin(q[:,None]*n),-n*n*np.cos(q[:,None]*n)],[np.sin(q[:,None]*(n+2)),(n+2)*np.cos(q[:,None]*(n+2)),-(n+2)**2*np.sin(q[:,None]*(n+2))]])
        return rr,ag
    def weights(self,s,q,z):
        rad,ag=self.banks(s,q);v=np.clip((s-.32*self.S)/(.4*self.S),0,1);defa=[box(v),30*v*v*(1-v)**2/(.4*self.S),60*v*(1-v)*(1-2*v)/(.4*self.S)**2]
        out=[]
        for d,e in self.dsdu:
            Y=np.zeros((len(s),len(q),3,3));cv=z[3:].reshape(3,3,rad[0].shape[1],self.modes+1)
            for i in range(3):
                for j in range(3):
                    mirror=int((i==1)!=(j==1));Y[:,:,i,j]=rad[d]@cv[i,j]@ag[mirror,e].T
                    if i==j and e==0:Y[:,:,i,j]+=defa[d][:,None]
            if getattr(self,'inherited',None) is not None:
                rb,ab=Bfunctions(self.S,s,q);co=self.inherited[3:].reshape(3,rb[0].shape[1],ab[0].shape[1])
                for j in range(3):Y[:,:,j,j]+=rb[d]@co[j]@ab[e].T
            out.append(Y)
        return out
    def field(self,z):
        R,T=pose(z);D=np.stack([h@R.T-l+(T if i==0 else 0) for i,(l,h) in enumerate(zip(self.L,self.R))])
        w=self.weights(self.s,self.q,z);H=np.stack(self.L).copy()
        for k,terms in enumerate([[(0,0,1)],[(0,1,1),(1,0,1)],[(0,2,1),(2,0,1)],[(0,3,1),(1,1,2),(3,0,1)],[(0,4,1),(1,2,1),(2,1,1),(4,0,1)],[(0,5,1),(2,2,2),(5,0,1)]]):
            for j,i,f in terms:H[k]+=f*(w[j]@D[i,...,None])[...,0]
        return H,D
    @staticmethod
    def measures(H,r):
        X,T,U,P,Y,Z=H;E,F,G=dot(T,T),dot(T,U),dot(U,U);N=np.cross(T,U);det=dot(N,N)
        if not np.all(np.isfinite(det)) or np.min(det)<=1e-12:raise ArithmeticError('singular physical join')
        N/=np.sqrt(det[...,None]);a,b,c=dot(N,P),dot(N,Y),dot(N,Z);me=(G*a-2*F*b+E*c)/(2*det);k=abs(me)+np.sqrt(np.maximum(0,me**2-(a*c-b*b)/det))
        e=E-1;h=G/r**2-1;d=np.hypot(e-h,2*F/r);return np.stack([.5*(e+h+d),.5*(e+h-d)]),k,2*np.linalg.norm(X,axis=-1)
    def diag(self,z):
        h,_=self.field(z);L,K,D=self.measures(h,self.r);return np.array([abs(L).max(),K.max()*D.max(),D.max(),np.mean(L**2)**.5])
    def linear(self,z):
        H,D=self.field(z);L,K,X=self.measures(H,self.r);ij=[];branch=[];tags=[];counts=[]
        for a,k,typ in [(abs(L),800,'strain'),(K,320,'curvature'),(X,170,'diameter')]:
            ind=top(a,k);idx=np.unravel_index(ind,a.shape);ij.extend(zip(idx[-2],idx[-1]));branch.extend(idx[0] if typ=='strain' else np.zeros(len(ind),int));tags.extend([typ]*len(ind));counts.append(len(ind))
        ii,jj=np.asarray(ij).T;branch=np.asarray(branch);tags=np.asarray(tags);rows=np.arange(len(ii));s0=H[:,ii,jj];dc=D[:,ii,jj];r=self.r[ii,0]
        def measurement(X):
            l,k,d=self.measures(X,r);return np.where(tags=='strain',l[branch,rows],np.where(tags=='curvature',k,d))
        v=measurement(s0);der=np.zeros((6,3,len(v)))
        for k in range(6):
            for j in range(3):
                q=s0.copy();q[k,:,j]+=1e-6;der[k,j]=(measurement(q)-v)/1e-6
        J=np.zeros((len(v),self.n))
        for j in range(3):
            zz=z.copy();zz[j]+=1e-6;h,_=self.field(zz);J[:,j]=(measurement(h[:,ii,jj])-v)/1e-6
        terms=[[(0,0,1)],[(0,1,1),(1,0,1)],[(0,2,1),(2,0,1)],[(0,3,1),(1,1,2),(3,0,1)],[(0,4,1),(1,2,1),(2,1,1),(4,0,1)],[(0,5,1),(2,2,2),(5,0,1)]]
        for i in range(3):
            for j in range(3):
                mirror=int((i==1)!=(j==1));B=[(self.rad[t][ii,:,None]*self.angle[mirror,u,jj,None,:]).reshape(len(v),-1) for t,u in self.dsdu]
                sl=slice(3+(3*i+j)*self.nc,3+(3*i+j+1)*self.nc)
                for k,term in enumerate(terms):
                    for l,h,c in term:J[:,sl]+=(der[k,i]*dc[h,:,j]*c)[:,None]*B[l]
        return tuple(np.split(J,np.cumsum(counts)[:-1])),tuple(np.split(v,np.cumsum(counts)[:-1]))
def fit_matrix(p,g,z,steps=10,checkpoint=None):
    for it in range(steps):
        (G,B,C),(a,b,c)=p.linear(z);old=g.diag(z);train=p.diag(z);n=len(z)
        A=np.vstack([np.c_[G,-np.ones(len(a)),np.zeros((len(a),2))],np.c_[-G,-np.ones(len(a)),np.zeros((len(a),2))],np.c_[B,np.zeros(len(b)),-np.ones(len(b)),np.zeros(len(b))],np.c_[C,np.zeros((len(c),2)),-np.ones(len(c))]])
        rhs=np.r_[-a,a,-b,-c];A=sparse.vstack([sparse.csc_matrix(A),sparse.eye(n+3)],format='csc');best=None
        for t,w,reg in [(.03,.025,.0008),(.07,.06,.0014),(.13,.12,.0035)]:
            scale=1/len(a);H=scale*G.T@G+np.diag(reg*np.r_[np.full(3,3.),np.full(n-3,1.)]);obj=np.r_[scale*G.T@a,1.,w*train[2],w*train[1]/train[2]]
            trust=np.r_[np.full(3,t),np.full(n-3,8*t)];lo=np.r_[np.full(len(rhs),-np.inf),-trust,0.,0.,0.];up=np.r_[rhs,trust,1.001*train[0],1.002*train[1]/train[2],1.001*train[2]]
            qp=osqp.OSQP();qp.setup(P=sparse.block_diag((sparse.csc_matrix(H),sparse.csc_matrix((3,3))),format='csc'),q=obj,A=A,l=lo,u=up,max_iter=2600,verbose=False,eps_abs=.00008,eps_rel=.00006)
            ans=qp.solve();del qp
            if ans.x is None or not np.all(np.isfinite(ans.x)) or ans.info.status_val not in (1,2,7):continue
            for step in [1.,.5,.22,.085,.03]:
                trial=z+step*ans.x[:n];d=g.diag(trial)
                if d[0]>old[0]*1.008 or d[1]>max(old[1],10.0)+.005 or d[2]>max(old[2],p.body.mark/.2004)+.001:continue
                score=d[0]+.14*max(0,d[1]-9.98)+.25*d[3]+2*max(0,d[2]-p.body.mark/.2005)
                base=old[0]+.14*max(0,old[1]-9.98)+.25*old[3]+2*max(0,old[2]-p.body.mark/.2005)
                if score<base and (best is None or score<best[0]):best=(score,trial,d)
        if best is None:break
        z=best[1];
        if checkpoint is not None:checkpoint(z,it,best[2]);
        print('matrix step',it,old.tolist(),best[2].tolist(),flush=True)
    return z
