"""Change the initial and intermediate torus images by material convex combinations of true surface points, with simultaneous curvature, ball and metric constraints."""
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from scipy.sparse import csr_matrix, hstack, vstack, kron, eye
from geometry import Basis
from repair_terminal_focal import Repair, principal, bump, time_weight
from coordinate_accepted_torus import contact
from canonical_joint_normal import at_coeff, report
from actual_common_full_tensor import mat


def time_pair(t, times):
    k = np.clip(np.searchsorted(times, t, side='right') - 1, 0, len(times) - 2)
    a = (t-times[k])/(times[k+1]-times[k])
    a = a*a*(3-2*a)
    return int(k), float(a)


def secant_jets(W,A):
    """Jets of (A-X)/sqrt(1+|A-X|^2) for each actual anchor A."""
    X=W[:,0];d=A[None]-X[:,None]
    U=W[:,1:3];H=W[:,3:]
    h=1./np.sqrt(1.+np.einsum('pad,pad->pa',d,d))
    g=np.einsum('pad,pid->pai',d,U)
    dh=h[:,:,None]**3*g
    gh=np.einsum('pad,pjd->paj',d,H)
    uprod=np.stack([np.einsum('pd,pd->p',U[:,i],U[:,j]) for i,j in ((0,0),(0,1),(1,1))],axis=1)
    d2h=3*h[:,:,None]**5*np.stack((g[:,:,0]**2,g.prod(axis=2),g[:,:,1]**2),axis=2)
    d2h+=h[:,:,None]**3*(gh-uprod[:,None])
    v=np.empty((len(W),len(A),6,3))
    v[:,:,0]=h[:,:,None]*d
    v[:,:,1:3]=dh[:,:,:,None]*d[:,:,None]-h[:,:,None,None]*U[:,None]
    for m,(i,j) in enumerate(((0,0),(0,1),(1,1))):
        v[:,:,3+m]=d2h[:,:,m,None]*d-dh[:,:,i,None]*U[:,None,j]-dh[:,:,j,None]*U[:,None,i]-h[:,:,None]*H[:,None,m]
    return v


PRODUCT=(((0,0,1),),((1,0,1),(0,1,1)),((2,0,1),(0,2,1)),
         ((3,0,1),(1,1,2),(0,3,1)),((4,0,1),(2,1,1),(1,2,1),(0,4,1)),
         ((5,0,1),(2,2,2),(0,5,1)))


def mix(W,V,B,c):
    q=np.stack([d@c for d in B],axis=1);out=W.copy()
    for slot,terms in enumerate(PRODUCT):
        for f,v,w in terms:out[:,slot]+=w*np.einsum('pa,pad->pd',q[:,f],V[:,:,v])
    return out


def local_rows(V,B,ids,L):
    V=V[ids];out=np.zeros((len(ids),B[0].shape[1],V.shape[1]))
    for slot,terms in enumerate(PRODUCT):
        if not np.any(L[:,slot]):continue
        for f,v,w in terms:
            dot=np.einsum('pd,pad->pa',L[:,slot],V[:,:,v])
            out+=w*B[f][ids,:,None]*dot[:,None]
    return out.reshape(len(ids),-1)


def differentiated_rows(frame, Q, r):
    T,H,N,I,k,V=principal(frame)
    s,U=np.linalg.eigh((Q@T)@(Q@T).transpose(0,2,1))
    rows=[]
    def largest(v,n):
        ids=np.argsort(v,kind='stable')[-n:]
        return ids
    def fresh(ids):return np.zeros((len(ids),6,3))
    for col,sg in ((0,-1.),(1,1.)):
        v=sg*(s[:,col]-1);i=largest(v,10);n=fresh(i)
        u=np.einsum('pji,pj->pi',Q[i],U[i,:,col])
        tu=np.einsum('pa,pad->pd',u,T[i])
        n[:,1:3]=2*sg*u[:,:,None]*tu[:,None]
        rows.append(('metric',v[i],i,n,None,None))
        f=sg*r*k[:,col];i=largest(f,10);n=fresh(i)
        u=V[i,:,col];tu=np.einsum('pa,pad->pd',u,T[i])
        hu=np.einsum('pa,pb,pabd->pd',u,u,H[i])
        al=np.einsum('pab,pbd,pd->pa',I[i],T[i],hu)
        n[:,1:3]=-r*sg*(al[:,:,None]*N[i,None]+2*k[i,col,None,None]*u[:,:,None]*tu[:,None])
        n[:,3:]=r*sg*np.c_[u[:,0]**2,2*u.prod(axis=1),u[:,1]**2][:,:,None]*N[i,None]
        rows.append(('geometry',f[i],i,n,None,None))
    _,pair,price=contact(frame,r)
    jj=largest(price,14)
    i,j,sign=pair[jj].T
    d=frame[j,0]-frame[i,0];ds=np.sum(d*d,axis=1)
    x=fresh(i);y=fresh(i)
    y[:,0]=2*((r*sign)[:,None]*N[i]-price[jj,None]*d)/ds[:,None]
    x[:,0]=-y[:,0]
    alpha=np.einsum('pab,pbd,pd->pa',I[i],T[i],d)
    x[:,1:3]=(-2*r*sign/ds)[:,None,None]*alpha[:,:,None]*N[i,None]
    rows.append(('geometry',price[jj],i,x,j,y))
    return rows


class World:
    def __init__(self,p):
        self.base=Repair(p);w=self.base
        data=np.load(p/'true-three-eighths-physical-torus-in-its-own-complete-curvature-controlled-comparison-atlas.npz')
        patch=np.load(p/'physical-terminal-focal-patch-for-the-eight-step-torus.npz')
        self.patch=patch
        self.target=np.load(p/'full-three-component-positive-comparison-tensor-on-the-corrected-eight-step-torus.npz')
        self.shape=(4,5);self.t=data['times'];self.tk=np.linspace(0,1,9)
        vals=w.old
        rows=vals[np.unique(np.concatenate([np.argsort(vals[:,i])[-18:] for i in (1,2,3)]))]
        extra=np.unique(np.vstack((rows[:,4:6],rows[:,6:8],rows[:,8:10],rows[:,10:12])),axis=0)
        src=data['site']
        src_tree=cKDTree(src%1.,boxsize=1.)
        extra=extra[src_tree.query(extra%1.)[0]>2.e-6]
        filtered=[]
        for z in extra:
            if all(np.linalg.norm((z-p+.5)%1.-.5)>2.e-6 for p in filtered):filtered.append(z)
        extra=np.asarray(filtered).reshape(-1,2)
        self.z=np.vstack((src,extra));self.ns=len(self.z);self.r=w.r
        if len(extra)==0:raise ArithmeticError('no independent exchanged physical feet')
        print('periodic material feet retained at the existing and exchanged sites',len(src),len(extra),flush=True)
        B=Basis(self.z,*self.shape,2)
        self.B=[a.toarray() for a in B.b];self.nb=self.B[0].shape[1]
        sp=Basis(src,*w.f.P.shape[1:3],2);chart=Basis(self.z,*w.ctr_shape,1)
        cc=w.f.charts(extra);a=data['jets'];self.W=[];self.Q=[]
        nc=patch['coefficients'][:,None]*patch['normals']
        pval=bump(self.z,patch['centers'],patch['widths'])@nc
        self.k=10
        for i,t in enumerate(self.t):
            orig=np.concatenate((a[i]+sp.jets(at_coeff(t,w.f.t,w.f.P)),w.frame(float(t),cc)))
            self.W.append(orig+time_weight(t)*pval)
            self.Q.append(self.target_at(t,self.z,chart))
        X=self.W[0][:len(src),0];j=np.arange(self.k);v=1-2*(j+.5)/self.k
        dirs=np.c_[np.sqrt(1-v*v)*np.cos(2.39996323*j),np.sqrt(1-v*v)*np.sin(2.39996323*j),v]
        self.ids=np.unique(np.argmax(X@dirs.T,axis=0));self.k=len(self.ids);self.n=self.k*self.nb
        self.limit=np.full(len(self.tk),.035);self.limit[0]=.003;self.limit[-1]=.0045
        self.V=[secant_jets(W,W[self.ids,0]) for W in self.W]
        check=secant_jets(self.W[0][:100],self.W[0][self.ids,0])
        if np.max(np.linalg.norm(check[:,:,0],axis=-1))>1.:raise ArithmeticError('saturated world secants')
        self.fd=None

    def target_at(self,t,z,chart):
        w=self.base;g=self.target
        x=t*len(w.chart);j=min(int(x),len(w.chart)-1);h=x-j;h=h*h*(3-2*h)
        mp=chart.jets((1-h)*w.chart[j]+h*w.chart[(j+1)%len(w.chart)])
        Y=z+mp[:,0];J=np.eye(2)+mp[:,1:3].transpose(0,2,1)
        ph=2*np.pi*Y@g['frequencies'].T
        f=w.f.A*np.exp(np.c_[np.cos(ph),np.sin(ph)]@g['logdensity'])/(.5*sum(w.f.Z))
        C=Basis(Y,*g['control_shape'],0).b[0]@g['deviation']
        T=g['S']@mat(C+np.array([1.,0.,1.]))@g['S']
        return np.linalg.inv(np.linalg.cholesky(f[:,None,None]*(J.transpose(0,2,1)@T@J)))

    def price(self,c,rows=False):
        blocks=[];rhs=[];logs=[];nt=len(self.tk)
        for it,(t,O,Q) in enumerate(zip(self.t,self.W,self.Q)):
            k,a=time_pair(t,self.tk);ct=(1-a)*c[k]+a*c[k+1]
            V=self.V[it];W=mix(O,V,self.B,ct)
            if rows:
                rr=differentiated_rows(W,Q,self.r);sv=[];gv=[]
                for typ,val,i,L,j,Lj in rr:
                    if np.max(abs(val))<1.5 or typ!='geometry':continue
                    at=int(np.argmax(abs(val)));jfar=None if j is None else self.z[j[at]].tolist()
                    raise ArithmeticError(('unexpected large physical ratio',float(t),float(val[at]),self.z[i[at]].tolist(),jfar))
                phase=[];col=[]
                for typ,val,i,L,j,Lj in rr:
                    M=local_rows(V,self.B,i,L)
                    if j is not None:M+=local_rows(V,self.B,j,Lj)
                    flag=typ=='metric'
                    phase.append(M);col.extend([-float(flag)]*len(val))
                    rhs.extend(-val if flag else .99975-val)
                    (sv if flag else gv).extend(val)
                m=csr_matrix(np.vstack(phase));l=len(col)
                blocks.append(hstack((csr_matrix((l,k*self.n)),(1-a)*m,a*m,
                    csr_matrix((l,(nt-k-2)*self.n)),csr_matrix(np.array(col)[:,None])),format='csr'))
                logs.append([max(sv),max(gv)])
                if it==0 and self.fd is None:
                    ids=rr[0][2];L=rr[0][3];direction=np.cos(np.arange(self.n)).reshape(self.nb,self.k)*.0011
                    direct=np.sum(L*(mix(O,V,self.B,direction)[ids]-O[ids]),axis=(1,2))
                    self.fd=float(np.max(abs(direct-local_rows(V,self.B,ids,L)@direction.ravel())))
                    if self.fd>1.e-10:raise ArithmeticError(('six-jet initial convex displacement load',self.fd))
            else:
                E=Q@W[:,1:3];ev=np.linalg.eigvalsh(E@E.transpose(0,2,1))
                f,_,b=contact(W,self.r);logs.append([np.max(abs(ev-1)),max(np.max(f),np.max(b))])
        return np.array(logs),blocks,rhs

    def solve(self,out):
        nt=len(self.tk);sz=nt*self.n
        cap=kron(eye(nt*self.nb),np.ones((1,self.k)),format='csr')
        c=np.zeros((nt,self.nb,self.k));hist=[];start=None;best=None
        trust=.015
        for it in range(7):
            base,blocks,b=self.price(c,True);old=np.max(base,axis=0)
            if start is None:start=old.copy()
            blocks.append(hstack((cap,csr_matrix((cap.shape[0],1))),format='csr'))
            b.extend(np.repeat(self.limit,self.nb)-c.sum(axis=-1).ravel())
            bounds=[(-min(v,trust),trust) for v in c.ravel()]+[(0,1)]
            lp=linprog(np.r_[np.repeat(.000001,sz),1.],A_ub=vstack(blocks),b_ub=b,bounds=bounds,method='highs',options={'time_limit':200})
            if not lp.success:
                hist.append(dict(it=it,solver=lp.message,base=old.tolist()));break
            d=lp.x[:-1].reshape(c.shape)
            accepted=None;trials=[]
            for h in (1.,.5,.25,.125,.0625):
                new=np.maximum(c+h*d,0.)
                # Round the defining nonnegative weights down. Binary powers strictly bound row sums after pricing.
                new=np.floor((2.**40)*new)/(2.**40)
                if np.any(new.sum(axis=2)>self.limit[:,None]+1.e-15):continue
                stat,_,_=self.price(new);e=stat.max(axis=0);trials.append([h,*e.tolist(),*stat.argmax(axis=0).tolist()])
                if e[0]<old[0]-2.e-7 and e[1]<max(.99979,old[1]+1e-8):
                    accepted=(h,new,stat,e);break
            if accepted is None:
                hist.append(dict(it=it,accepted=False,base=old.tolist(),maximum_times=base.argmax(axis=0).tolist(),lp_prediction=float(lp.x[-1]),trials=trials))
                print('saturated world secant trial prices',hist[-1],flush=True)
                trust*=.38;continue
            h,c,table,best=accepted
            hist.append(dict(it=it,h=h,observed=best.tolist(),initial_row_max=float(c[0].sum(axis=1).max()),terminal_row_max=float(c[-1].sum(axis=1).max())))
            print('initial and intermediate physical convex-hull step',hist[-1],flush=True)
            np.savez_compressed(out/'two-ended-saturated-convex-material-secant-torus-physical-controls.npz',coefficients=c,
                time_knots=self.tk,spatial_shape=self.shape,anchor_labels=self.z[self.ids],limits=self.limit,
                training_times=self.t,observed=table,target_deviation=self.target['deviation'])
        return dict(initial=start.tolist(),final=None if best is None else best.tolist(),events=hist,fd=self.fd,
            sites=self.ns,times=len(self.t),anchors=self.k,initial_control_sum=float(c[0].sum(axis=1).max()),
            terminal_control_sum=float(c[-1].sum(axis=1).max()),initial_weights_nonnegative=bool(np.min(c)>=0))


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    ans=World(p).solve(out);report(out,'actual-two-ended-saturated-convex-shape-and-the-complete-positive-comparison-metric.json',ans)
    print('whole convex physical re-forming of the actual torus',ans,flush=True)


if __name__=='__main__':main()
