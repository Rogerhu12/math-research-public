"""Continue the saved six-step cap movie using full relative tangent frames."""
import json
import sys
from pathlib import Path
import numpy as np
import clarabel
from scipy import sparse
from scipy.optimize import minimize_scalar
from scipy.spatial.transform import Rotation
from r940_join_the_two_attained_worlds_along_the_true_waist_homotopy_and_correct_the_interior_phases_in_one_fixed_material_metric import Movie,FinalPair,Chart,Lattice,cardinal,TAU,selection,price,guard,deriv,curvature

class Family(Movie):
    def __init__(self,root,world,chart,known,sy,su,ts,m):
        super().__init__(world,chart,known,sy,su,ts,m)
        f,=root.rglob('selected-fixed-initial-metric-time-bubble.npz');old=np.load(f);P=Lattice(self,world.d,int(old['m']))
        if not np.array_equal(P.centers,old['centers']) or not np.array_equal(old['chart'],known):raise ValueError('inconsistent six-step time parent')
        self.previous=(P.a@old['coeff']).reshape(-1,6,3);self.base=[self.at(t) for t in self.s]
        xx,dx,_=cardinal(-P.centers[:,0]);yy,dy,_=cardinal(-P.centers[:,1])
        self.previous_pole=P.m*np.stack((dx*yy,xx*dy))@old['coeff']
    def at(self,t,ids=None):
        X=super().at(t,ids)
        if not hasattr(self,'previous'):return X
        prev=self.previous if ids is None else self.previous[ids]
        return X+4*t*(1-t)*prev
    def increments(self,C):return [(self.P.a@q).reshape(-1,6,3) for q in C]
    def temporal_weights(self,t):return 4*t*(1-t),4*t*(1-t)*(2*t-1)
    def peak_weight(self,t):return 1.
    def target_stretch(self,t,S):return (1-t)*np.eye(2)+t*S
    def guide_fraction(self,t):return t
    def varying(self,S,t):
        a,b=self.temporal_weights(t)
        return a*S[0]+b*S[1]
    def pole(self,C,t):
        T=(1-t)*self.pole0+t*self.pole1
        return T+4*t*(1-t)*self.previous_pole+self.varying([self.pole_basis@q for q in C],t)
    def scan(self,C,balls):
        add=self.increments(C);rows=[];errors=[];foc=[]
        for s,X in zip(self.s,self.base):
            v,e,f=price(np.stack((self.left,X+self.varying(add,s))),self.r,balls)
            i=int(e.argmax());v.update(s=float(s),where=[float(self.y[i]),float(self.u[i])])
            T=self.poleL@self.pole(C,s);v['pole_peak']=float(abs(np.linalg.eigvalsh(T@T.T)-1).max())
            if v['pole_peak']>v['peak']:v['peak']=v['pole_peak'];v['where']=[1.,0.]
            rows.append(v);errors.append(e);foc.append(f[1])
        return rows,np.asarray(errors),np.asarray(foc)
    def exchange(self,C):
        field=self.increments(C);roots=[]
        for l,r in zip(self.s[:-1],self.s[1:]):
            s=(l+r)/2;X=self.at(s)+self.varying(field,s);_,e,k=price(np.stack((self.left,X)),self.r,False)
            for a,h in ((int(e.argmax()),0),(int(k[1].argmax()),1)):
                ids=np.array([a])
                def val(t):
                    x=self.at(t,ids)+self.varying([p[ids] for p in field],t);_,v,f=price(np.stack((self.left[ids],x)),self.r)
                    return float((v if h==0 else f[1])[0])
                z=minimize_scalar(lambda t:-val(t),bounds=(l,r),method='bounded',options={'maxiter':28,'xatol':2e-5})
                peak=max((val(s),float(s)),(-float(z.fun),float(z.x)));d=peak[0]-max(val(l),val(r))
                if d>2e-7:roots.append((d,peak[1],peak[0],h,float(self.y[a]),float(self.u[a])))
        use=sorted(roots,reverse=True)[:3]
        if use:
            old=dict(zip(self.s,self.base));self.s=np.unique(np.r_[self.s,[x[1] for x in use]]);self.base=[old[t] if t in old else self.at(t) for t in self.s]
        return use

def rotations(M,ids,tip=None):
    A=M.left[ids,1:3];L=np.linalg.inv(np.linalg.cholesky(A@A.swapaxes(1,2)));A=L@A;B=L@(M.right if tip is None else tip)[ids,1:3]
    v,Q=np.linalg.eigh(B@B.swapaxes(1,2));sqrt=(Q*np.sqrt(v)[:,None,:])@Q.swapaxes(1,2);U=np.linalg.solve(sqrt,B)
    frame=lambda X:np.concatenate((X,np.cross(X[:,0],X[:,1])[:,None]),axis=1)
    R=frame(A).swapaxes(1,2)@frame(U);rot=Rotation.from_matrix(R).as_rotvec()
    if abs(sqrt@A@R-B).max()>1.e-10:raise ArithmeticError('inconsistent oriented two-endpoint frames')
    return L,A,sqrt,rot

def direction(M,C,E,F,trust):
    n=C.size;k=n//3;forms=[];rhs=[];cones=[];sr=np.sqrt(2.);all_ids=np.arange(0,len(M.y),11)
    add=M.increments(C);tip=M.base[-1]+M.varying(add,1.)
    L0,A,S,rot=rotations(M,all_ids,tip);P=L0@M.P[all_ids,1:3]
    H=np.zeros((k,k));l=np.zeros((k,3))
    active=M.cone_phases(E,F) if hasattr(M,'cone_phases') else None
    for j,t in enumerate(M.s):
        h,k1=M.temporal_weights(t)
        if h==0 and k1==0:continue
        X=M.base[j]+M.varying(add,t);LJ=L0@X[all_ids,1:3]
        goal=M.target_stretch(t,S)@A@Rotation.from_rotvec(M.guide_fraction(t)*rot).as_matrix()
        W=np.concatenate((h*P,k1*P),axis=2).reshape(-1,k);H+=W.T@W;l+=W.T@(LJ-goal).reshape(-1,3)
        if active is not None and j not in active:continue
        ids=selection(M,E[j],5);L=np.linalg.inv(np.linalg.cholesky(M.left[ids,1:3]@M.left[ids,1:3].swapaxes(1,2)))
        raw=L@M.P[ids,1:3];raw=np.concatenate((raw,(M.poleL@M.pole_basis)[None]));w=np.concatenate((h*raw,k1*raw),axis=2)
        T=np.concatenate((L@X[ids,1:3],(M.poleL@M.pole(C,t))[None]));G=T@T.swapaxes(1,2);D=deriv(T,w);cnt=len(T)
        for low in (True,False):
            dim=2 if low else 5;sign=1 if low else -1;mat=np.zeros((cnt,dim*(dim+1)//2,n+1));v=np.zeros(mat.shape[:2]);k0=0
            for b in range(dim):
                for a in range(b+1):
                    if b<2:
                        f=(1 if a==b else sr)*sign;v[:,k0]=f*(G[:,a,b]-float(a==b));mat[:,k0,:-1]=f*D[:,a+b];mat[:,k0,-1]=float(a==b)/M.peak_weight(t)
                    elif a<2:mat[:,k0,b-2:n:3]=sr*w[:,a]
                    elif a==b:v[:,k0]=1
                    k0+=1
            forms.append(sparse.csc_matrix(-mat.reshape(-1,n+1)));rhs.append(v.ravel());cones.extend(clarabel.PSDTriangleConeT(dim) for _ in T)
        ii=selection(M,F[j],5);v=M.P[ii];rows,b=curvature(X[ii],np.concatenate((h*v,k1*v),axis=2),M.r)
        if len(b):forms.append(sparse.hstack((rows,sparse.csc_matrix((len(b),1))),format='csc'));rhs.append(b);cones.append(clarabel.NonnegativeConeT(len(b)))
    for sign in (1,-1):
        forms.append(sparse.hstack((sign*sparse.eye(n),sparse.csc_matrix((n,1))),format='csc'));rhs.append(np.full(n,trust));cones.append(clarabel.NonnegativeConeT(n))
    scale=5/(len(all_ids)*max(1,len(M.s)-2));Q=sparse.kron(sparse.csc_matrix(scale*H),sparse.eye(3),format='csc')+.18*sparse.eye(n,format='csc')
    st=clarabel.DefaultSettings();st.verbose=False;st.chordal_decomposition_enable=False;st.max_iter=120
    ans=clarabel.DefaultSolver(sparse.block_diag((sparse.triu(Q),sparse.csc_matrix((1,1))),format='csc'),np.r_[scale*l.ravel(),1.],sparse.vstack(forms,format='csc'),np.concatenate(rhs),cones,st).solve()
    if str(ans.status) not in ('Solved','AlmostSolved'):return None
    return np.asarray(ans.x[:-1]).reshape(C.shape)

def main(root,out):
    out.mkdir(exist_ok=True);f,=root.rglob('actual-distributed-global-two-cap-fields.npz');X=FinalPair(root,f);q,=root.rglob('actual-regular-complete-material-disk-on-the-selected-cap-worlds.npz')
    m=Chart();chart=np.load(q)['chart'];f,=root.rglob('actual-short-cap-movie.json');old=json.loads(f.read_text())
    ts=np.unique(np.r_[np.linspace(0,1,9),[x[1] for x in old['time_exchange']]]);y=np.unique(np.r_[0.,(np.arange(81)+.323)/81,np.arange(48,512,6)/512,1-4e-7]);u=TAU*(np.arange(99)+.397)/99
    M=Family(root,X,m,chart,y,u,ts,4);C=np.zeros((2,len(M.P.centers),3));rows,E,F=M.scan(C,True)
    L,A,S,rv=rotations(M,np.arange(len(M.y)));print('TRUE ROTATION RANGE',np.quantile(np.linalg.norm(rv,axis=1),[0,.5,.99,1]),'RESTORED',max(x['peak'] for x in rows),flush=True)
    stack=[];hist=[];ex=[];trust=.0018
    for i in range(10):
        if i in (0,5):
            more=M.exchange(C);ex.extend(more)
            if more:rows,E,F=M.scan(C,True)
        d=direction(M,C,E,F,trust);base=max(x['peak'] for x in rows[1:-1]);b=guard(rows);accepted=False
        if d is not None:
            for k in range(9):
                v=C+2.**-k*d;rr,ee,ff=M.scan(v,False);p=max(x['peak'] for x in rr[1:-1])
                if p>=base-1e-7 or max(max(x['focal']) for x in rr)>max(.992,b[0])+1e-9:continue
                rr,ee,ff=M.scan(v,True);g=guard(rr)
                if g[1]<min(.26,b[1])-1e-9 or g[2]>max(1.00001,b[2])+1e-9 or g[3]<min(.99999,b[3])-1e-9:continue
                C,rows,E,F=v,rr,ee,ff;hist.append((i,k,p,g));stack.append(C.copy());accepted=True;print('TRUE FRAME-GUIDED MOVIE STEP',hist[-1],flush=True);break
        trust=np.clip(trust*(1.15 if accepted else .46),.000016,.0025)
    yy=np.unique(np.r_[0.,(np.arange(123)+.713)/123,np.arange(512)[::4]/512,1-1.8e-7]);uu=TAU*(np.arange(131)+.719)/131
    full=Family(root,X,m,chart,yy,uu,np.unique(np.r_[np.linspace(0,1,17),M.s]),4)
    first,_,_=full.scan(np.zeros_like(C),True);b=guard(first);val=max(q['peak'] for q in first[1:-1]);parent=val;held=[];best=None;final=first
    if val<old['selected_interior']-2e-7:raise ValueError(('restored six steps or time sites differ',val,old['selected_interior']))
    for j,B in enumerate(stack):
        rr,_,_=full.scan(B,True);g=guard(rr);v=max(q['peak'] for q in rr[1:-1]);held.append([j,v,g])
        if v<val and g[0]<=max(.995,b[0])+1e-8 and g[1]>=min(.26,b[1])-1e-8 and g[2]<=max(1.00001,b[2])+1e-8 and g[3]>=min(.99999,b[3])-1e-8:
            val=v;best=j;final=rr;np.savez_compressed(out/'selected-two-time-frame-guided-cap-fields.npz',coeff=B,centers=full.P.centers,m=4,D0=X.D)
    result=dict(parent=parent,held=held,best=best,final=final,accepted=hist,extrema=ex)
    (out/'actual-two-time-cap-fields.json').write_text(json.dumps(result));print('INDEPENDENT FRAME-GUIDED MOVIE',json.dumps(result),flush=True)

if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]))
