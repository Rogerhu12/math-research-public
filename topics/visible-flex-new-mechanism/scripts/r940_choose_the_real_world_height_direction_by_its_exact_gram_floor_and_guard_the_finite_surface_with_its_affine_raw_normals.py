"""Finite height changes in one fixed world direction selected by the true spectral floor."""
from pathlib import Path
from fractions import Fraction
import json
import sys
import numpy as np
import clarabel
from scipy import sparse
from scipy.spatial import cKDTree
from r940_change_the_entire_attained_fixed_metric_cap_by_a_two_dimensional_height_with_its_true_darboux_and_focal_response import Source,Vertical,Equations,sym
from r940_release_the_two_horizontal_tangent_directions_of_the_attained_macro_cap_by_complete_height_dependent_plane_maps import Table,inverse_frame,audit,report,pk

class Parent(Source):
    def __init__(self,root,aux):
        super().__init__(root,aux);self.height_updated=None
        q=report(aux,'angular-height-Darboux-and-fixed-first-world-physical-audits.json')
        if q['selected']:
            a=np.load(next(aux.rglob('selected-angular-height-whole-world.npz')))
            P=Vertical(a['time'],a['spline'][-1])
            if not np.array_equal(P.knots,a['spline']) or not np.array_equal(P.wave,a['wave']) or not np.array_equal(P.phase,a['phase']):raise ValueError('wrong acquired vertical world')
            self.height_updated=P,a['coeff']
        self.hot+=sum((v['extrema'] for i,v in q['audits']),[])
    def evaluate(self,t,y,u):
        X=super().evaluate(t,y,u)
        return X if self.height_updated is None else self.height_updated[0].at(X,t,self.height_updated[1])

class Heights(Vertical):
    def __init__(self,t,z,e):
        super().__init__(t,z);self.e=np.asarray(e,float)
        if abs(self.e@self.e-1)>2e-14:raise ValueError('world direction')
    def local(self,X,c,jet=None):return np.einsum('ntij,ij,a->nta',self.pieces(X),c,self.e)
    def columns(self,X):return self.pieces(X).reshape(len(X),6,1,-1)*self.e[None,None,:,None]
    def line_bound(self,c):
        lower=super().monotonic(c,True);Q=Fraction.from_float
        row=abs(Q(float(self.e[2])))*(1-Q(lower))
        for k,f in enumerate(self.wave):
            s=abs(Q(float(self.e[0]))*Q(float(f[0]))+Q(float(self.e[1]))*Q(float(f[1])))
            row+=s*Q(float(abs(c[:,:,k]).max()))
        return float(np.nextafter(float(1-row),-np.inf))

def point_floor(B,e,details=False):
    best=-1.;s=None
    for t,X in zip(B.ts,B.base):
        T=B.L@X[:,1:3];w=T@e;A=T@T.swapaxes(1,2)-w[:,:,None]*w[:,None,:]
        lm=.5*(A[:,0,0]+A[:,1,1]+np.hypot(A[:,0,0]-A[:,1,1],2*A[:,0,1]))
        residual=abs(lm-1);i=int(residual.argmax())
        if residual[i]>best:best=float(residual[i]);s=[float(t),float(B.y[i]),float(B.u[i]),float(lm[i])]
    return [best,s] if details else best
def floor_axes(B):
    # Vectorize all spatial sites, block the world directions.
    T=np.concatenate([B.L@x[:,1:3] for x in B.base]);A=T@T.swapaxes(1,2)
    z=(np.arange(127)+.5)/127;phi=np.arange(127)*np.pi*(3-np.sqrt(5))
    axes=np.vstack((np.eye(3),np.stack((np.sqrt(1-z*z)*np.cos(phi),np.sqrt(1-z*z)*np.sin(phi),z),1)))
    costs=[]
    for j in range(0,len(axes),8):
        E=T@axes[j:j+8].T;p,q=E[:,0],E[:,1]
        a=A[:,0,0,None]-p*p;b=A[:,0,1,None]-p*q;c=A[:,1,1,None]-q*q
        costs.extend(np.max(abs(.5*(a+c+np.hypot(a-c,2*b))-1),axis=0))
    i=int(np.argmin(costs));return axes[i],np.array(costs),axes

class Cones:
    def __init__(self,P,C,trust):
        self.P=P;self.C=C;self.n=C.size;self.dim=C.size+1;self.rows=[];self.rhs=[];self.cones=[]
        self.trust=trust
    def put(self,z,b,c):
        self.rows.append(sparse.csc_matrix(-z));self.rhs.extend(np.ravel(b));self.cones.append(c)
    def scalar(self,v,d):
        self.put(d.reshape(1,-1),[v],clarabel.NonnegativeConeT(1))
    def add(self,B,j,ids,pairs):
        t=B.ts[j]
        if t==0:return
        P=self.P;w=P.time(t);e=P.e;L=B.L[ids];org=B.base[j][ids];C=self.C;X=P.at(org,t,C)
        J=P.pieces(org).reshape(len(ids),6,-1);n=self.n;D=self.dim;R=B.M.r
        def full(v):return (w[:,None]*v[None,:]).ravel()
        def row(v):return np.r_[full(v),0.]
        def symjet(t):return np.array([[t[0],t[1]],[t[1],t[2]]])
        for i in range(len(ids)):
            T=L[i]@X[i,1:3];S=np.einsum('ij,jk->ik',L[i],J[i,1:3]);p=T@e;G=T@T.T
            DG=p[:,None,None]*S[None,:,:]+p[None,:,None]*S[:,None,:]
            N=B.orientation[j]*np.cross(T[0],T[1]);size=np.linalg.norm(N);nr=N/size
            dN=B.orientation[j]*(np.cross(e,T[1])[:,None]*S[0]+np.cross(T[0],e)[:,None]*S[1])
            # The raw normal component along e is constant, including its sign.
            H=L[i]@symjet(X[i,3:]@N)@L[i].T
            bh=np.einsum('sa,ak->sk',X[i,3:],dN)+(e@N)*J[i,3:]
            DH=np.einsum('ai,ijk,bj->abk',L[i],symjet(bh),L[i])
            ell=.9995*size
            self.scalar(size-ell,row(nr@dN))
            def cone2(A,Q,eps):
                val=np.asarray(pk(A));coeff=np.stack([row(v) for v in pk(Q.transpose(2,0,1)).T]);coeff[0,-1]+=eps
                self.put(coeff,val,clarabel.SecondOrderConeT(3))
            cone2(G-np.eye(2),DG,1.)
            # [ (1+eps)I-G-linear, S dc ; (S dc)^T, 1 ] >=0 is the exact upper Gram inequality.
            A=np.eye(2)-G;rt=np.sqrt(2.)
            v=np.array([A[0,0],rt*A[0,1],A[1,1],0.,0.,1.])
            z=np.stack([row(-DG[0,0]),row(-rt*DG[0,1]),row(-DG[1,1]),row(rt*np.linalg.norm(e)*S[0]),row(rt*np.linalg.norm(e)*S[1]),np.zeros(D)])
            z[[0,2],-1]=1.;self.put(z,v,clarabel.PSDTriangleConeT(3))
            for sign in (-1.,1.):cone2(ell*G+sign*R*H,ell*DG+sign*R*DH,0.)
            # Both Euclidean supports and upper/lower reflected-body guards use the same real normal.
            val=N@X[i,0];ds=X[i,0]@dN+(N@e)*J[i,0]
            # An exact upper bound on |N+dN| would be needed for a finite star support radius,
            # so use positivity here and check support>R on the actual world before accepting.
            self.scalar(val,row(ds))
            for sg in (-1.,1.):
                self.scalar(ell*X[i,0,2]+sg*R*N[2],row(ell*e[2]*J[i,0]+sg*R*dN[2]))
            for q in pairs.get(int(ids[i]),[]):
                Y=P.at(B.base[j][q:q+1],t,C)[0];Jq=P.pieces(B.base[j][q:q+1]).reshape(6,-1)
                d=Y[0]-X[i,0];dist=d@d
                if dist<1e-10:continue
                dv=Jq[0]-J[i,0];dc=d@dN+(N@e)*dv
                for sg in (-1.,1.):
                    self.scalar(ell*dist+sg*2*R*(N@d),row(2*ell*(d@e)*dv+sg*2*R*dc))
    def solve(self):
        n=self.n;D=self.dim
        q=np.zeros((1,D));q[0,-1]=1.;self.put(q,[0],clarabel.NonnegativeConeT(1))
        for sign in (-1,1):
            self.put(sparse.hstack((sign*sparse.eye(n),sparse.csc_matrix((n,1)))),
                     np.minimum(self.trust,.06+sign*self.C.ravel()),clarabel.NonnegativeConeT(n))
        S=clarabel.DefaultSettings();S.verbose=False;S.max_iter=120
        prob=clarabel.DefaultSolver(sparse.diags(np.r_[np.full(n,.003),0],format='csc'),np.r_[np.zeros(n),1.],
              sparse.vstack(self.rows,format='csc'),np.array(self.rhs),self.cones,S)
        sol=prob.solve()
        return np.asarray(sol.x[:n]).reshape(self.P.shape) if str(sol.status) in ('Solved','AlmostSolved') else None

def contacts(B,j,ids,X,r):
    Y=X[:,0];T=X[:,1:3];N=B.orientation[j]*np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    tree=cKDTree(Y);out={}
    for sg in (-1,1):
        _,q=tree.query(Y[ids]+sg*r*N[ids],k=12)
        for i,row in zip(ids,q):
            d=Y[row]-Y[i];l=(d*d).sum(axis=1);v=np.where(l>1e-9,2*r*sg*(d@N[i])/np.maximum(l,1e-24),-np.inf)
            ok=np.flatnonzero(v>.66)
            if len(ok):
                take=ok[np.argsort(v[ok])[-2:]];out.setdefault(int(i),set()).update(row[take].tolist())
    return out
def candidate(P,C,T,S,trust):
    cone=Cones(P,C,trust)
    for B,rows in zip(T,S):
        for j,(t,ss) in enumerate(zip(B.ts,rows)):
            if t==0:continue
            i=np.array(sorted(ss),int);X=P.at(B.base[j],t,C);pairs=contacts(B,j,i,X,B.M.r)
            cone.add(B,j,i,pairs)
    return cone.solve()
def direct_audit(P,B):
    j=len(B.ts)-1;X=B.base[j][::max(1,len(B.y)//37)];I=np.arange(0,len(B.y),max(1,len(B.y)//37));L=B.L[I]
    C=np.random.default_rng(193).normal(size=P.shape[1:])*.003
    V=P.local(X,C);t=L@X[:,1:3];S=L@V[:,1:3];e=P.e;a=np.cross(t[:,0],t[:,1]);b=np.cross(S[:,0],t[:,1])+np.cross(t[:,0],S[:,1])
    N=np.cross(t[:,0]+S[:,0],t[:,1]+S[:,1])
    hh=np.einsum('nsa,na->ns',X[:,3:],a)+np.einsum('nsa,na->ns',V[:,3:],a)+np.einsum('nsa,na->ns',X[:,3:],b)
    H=np.einsum('nsa,na->ns',X[:,3:]+V[:,3:],N)
    ds=np.roll(X[:,0],1,axis=0)-X[:,0];dv=np.roll(V[:,0],1,axis=0)-V[:,0]
    residual=[float(abs(N-a-b).max()),float(abs(H-hh).max()),float(abs((N*(ds+dv)).sum(axis=1)-(a*(ds+dv)).sum(axis=1)-(b*ds).sum(axis=1)).max())]
    if max(residual)>2e-8:raise ValueError(('unscaled physical normal and indexed chord audit',residual))
    return residual
def main(root,aux,out):
    out.mkdir(exist_ok=True);M=Parent(root,aux);kt=M.oldmap.t;ts=np.unique(np.r_[kt,(kt[:-1]+kt[1:])/2,.160194809375,.16125,.16248,.1631])
    P=Heights(kt,M.oldmap.hi,[0,0,1]);W=Table(M,P,18,29,kt,.347);H=Table(M,P,25,37,ts,.612)
    e,values,axes=floor_axes(H);P.e=e;C=np.zeros(P.shape);baseline=[point_floor(H,x,True) for x in np.eye(3)]
    actual=point_floor(H,e,True);direct=direct_audit(P,H);seeds=[W.extrema(C,5),H.extrema(C,3)]
    def comb(A,B):
        a=W.peak(A);b=H.peak(B);return max(a[0],b[0]),max(a[1],b[1]),min(a[2],b[2])
    base=comb(W.price(C),H.price(C));cur=base;series=[C.copy()];data=[];trust=.0036
    (out/'physical_world_height_direction_and_sharp_site_floors.json').write_text(json.dumps(dict(axes=axes.tolist(),
         costs=values.tolist(),coordinate_axes=baseline,chosen=actual,selected_direction=e.tolist(),gates=direct)))
    print('TRUE RANK ONE HEIGHT FLOORS AND UNNORMALIZED RESPONSE',baseline,actual,e,direct,flush=True)
    for it in range(12):
        d=candidate(P,C,[W,H],seeds,trust)
        if d is None:
            trust*=.60
            if trust<.00005:break
            continue
        best=None
        for j in range(7):
            tr=C+d*2.**-j
            if P.line_bound(tr)<=.08:continue
            A=W.price(tr);B=H.price(tr);v=comb(A,B)
            for rows,vs in zip(seeds,[A,B]):
                for s,a,b,z in zip(rows,*vs):s.update([int(a.argmax()),int(b.argmax()),int(z.argmin())])
            if v[0]>=cur[0]-2e-8 or v[1]>=max(.99997,base[1])+1e-9 or v[2]<=0:continue
            if best is None or v[0]<best[0][0]:best=v,j,tr
        if not best:
            trust*=.5
            if trust<.00005:break
            continue
        cur,j,C=best;series.append(C.copy());data.append([it,j,*cur,P.line_bound(C)]);trust=min(.013,trust*1.18)
        np.savez_compressed(out/('actual-one-direction-finite-pencil-step-%02d.npz'%(len(series)-1)),coeff=C,time=kt,e=e,knots=P.knots,wave=P.wave,phase=P.phase)
        print('ACTUAL RAW FOCAL AND CHORD CONSTRAINED PHYSICAL STEP',data[-1],flush=True)
    F=Table(M,P,51,73,np.unique(np.r_[ts,np.linspace(0.,M.end,31),.15831,.16008,.16168,.16248,.1631]),.474)
    idx=sorted(range(1,len(series)),key=lambda i:F.peak(F.price(series[i]))[0])
    saved=[];chosen=None;baseline=None;s0=list(M.hot)
    for i in [0]+idx[:5]:
        z=audit(M,P,series[i],F,s0);saved.append([i,z]);s0+=z['extrema'];lb=P.line_bound(series[i])
        if not i:baseline=z['peak']
        if i and lb>0 and z['accepted'] and z['support']>M.r and z['peak']<baseline-2e-8 and (not chosen or z['peak']<chosen[1]):
            chosen=[i,z['peak']];np.savez_compressed(out/'attained-one-direction-entire-height-with-finite-focal-and-chord-pencils.npz',coeff=series[i],e=e,time=kt,knots=P.knots,wave=P.wave,phase=P.phase)
        print('INDEPENDENT ACTUAL ONE-DIRECTION WORLD',i,z,lb,flush=True)
    (out/'whole_real_rank_one_window_and_tilted_world_audit.json').write_text(json.dumps(dict(direction=e.tolist(),work=data,records=saved,chosen=chosen,space=len(F.y),phases=len(F.ts))))
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
