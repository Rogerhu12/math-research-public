"""Joint pointwise spectral directions, full-time physical rolling checks, and
nonlinear reevaluation at the displaced material location on the actual spine."""
import json,pathlib
import numpy as np
import scipy.sparse as sp
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import pdist
import clarabel
import r940_keep_the_entire_spine_curvature_profile_while_unwinding_a_thick_closed_torus_and_measure_the_only_remaining_shear as sc
import r940_transport_an_actual_parallel_normal_frame_around_both_redistributed_spines_and_price_every_registered_meridian as bsh
TAU=2*np.pi;R=.95;D0MAX=9.5
def sph(t,h,b,m):return sc.tangent(t,h,b,m)
def peri(t,Y):
    return CubicSpline(t,np.concatenate((Y,Y[:1])),axis=0,bc_type='periodic')
class Oracle:
    def __init__(self,P,h,b,m):
        t,grid,s,L,ell,C,kap,dk,s0p,ell0=P
        T,N,B,speed,kg,w=sph(t,h,b,m);turn=sc.integ(speed);ori=CubicSpline(ell0,grid)(np.clip(turn[:-1],0,C))
        z=sph(ori,0,0,m);cap=z[3]/(bsh.S*z[-1]);pos=sc.integ(T*(speed/cap)[:,None]);pos-=np.linspace(0,1,len(grid))[:,None]*pos[-1]
        # All true spines have quarter symmetry. Keep its fixed origin for every trial.
        q4=len(t)//4;center=pos[[0,q4,2*q4,3*q4]].mean(axis=0)
        self.xy=peri(grid,pos[:-1]-center);U,_=bsh.normal_transport(T,q4//2);self.uv=peri(grid,U)
        self.it=CubicSpline(s0p,grid);self.ie=CubicSpline(grid,ell0);self.ia=CubicSpline(turn,grid)
        self.h,self.b,self.m,self.L=h,b,m,L
    def read(self,s,u):
        o=self.it(s%self.L);e=self.ie(o);t=self.ia(e)
        T,N,B,_,kg,_=sph(t,self.h,self.b,self.m);q=sph(o,0,0,self.m)
        kap=q[3]/(bsh.S*q[-1]);U=self.uv(t);U-=T*np.sum(T*U,axis=1)[:,None];U/=np.linalg.norm(U,axis=1)[:,None]
        V=np.cross(T,U);co=np.cos(u)[:,None];si=np.sin(u)[:,None];C=co*U+si*V;E=-si*U+co*V
        nr=np.sum(N*C,axis=1);A=1-kap*nr;Au=-kap*np.sum(N*E,axis=1)
        # d/ds of original kappa via the same smooth initial material function.
        dh=2e-5;up=sph(o+dh,0,0,self.m);dn=sph(o-dh,0,0,self.m)
        dkap=(up[3]/(bsh.S*up[-1])-dn[3]/(bsh.S*dn[-1]))/(2*dh*bsh.S*q[-1])
        As=-dkap*nr-kap*kap*kg*np.sum(B*C,axis=1)
        return self.xy(t)+C,T,E,C,A,As,Au,kap,nr
def temporal(h):return np.array([1,h,4*h*(1-h)])
def matbasis(s,u,L):
    q=TAU*s/L;w=TAU/L
    modes=[(0,0,0),(1,0,0),(1,0,1),(2,0,0),(2,0,1),(4,0,0),(4,0,1),
           (0,1,0),(0,1,1),(1,1,0),(1,-1,0),(2,1,1),(2,-1,1)]
    vals=[];ss=[];uu=[]
    for m,n,k in modes:
        a=m*q+n*u;b=np.cos(a) if k==0 else np.sin(a);d=-np.sin(a) if k==0 else np.cos(a)
        vals.append(b);ss.append(w*m*d);uu.append(n*d)
    return np.array(vals).T,np.array(ss).T,np.array(uu).T
def physbasis(X,P):
    d=X[:,None]-P[None];weight=np.exp(-np.sum(d*d,axis=2)/(2*2.1**2))
    beta=np.concatenate((X/4,weight),axis=1)
    grad=np.concatenate((np.broadcast_to(np.eye(3)[None]/4,(len(X),3,3)),-weight[...,None]*d/(2.1**2)),axis=1)
    return beta,grad
def hess_dir(X,P,V,W):
    d=X[:,None]-P[None];a=np.exp(-np.sum(d*d,axis=2)/(2*2.1**2))
    h=a*(np.sum(d*V[:,None],axis=2)*np.sum(d*W[:,None],axis=2)/(2.1**4)-np.sum(V*W,axis=1)[:,None]/(2.1**2))
    return np.column_stack((np.zeros((len(X),3)),h))
def eigpair(G):
    # Both directions are tested. det and trace of H^{-1}G give both eigenvalues.
    det=G[...,0]*G[...,2]-G[...,1]**2;npnt=G.shape[1];big=np.ones(npnt)
    for j in range(len(G)):
        for k in range(j):
            u,v=G[j],G[k]
            tr=(u[:,0]*v[:,2]+u[:,2]*v[:,0]-2*u[:,1]*v[:,1])/det[k]
            ratio=det[j]/det[k];up=(tr+np.sqrt(np.maximum(0,tr*tr-4*ratio)))/2
            big=np.maximum(big,np.maximum(up,up/ratio))
    return float(np.log(big).max()),int(np.argmax(big)),big
class Fit:
    def __init__(self,states,ns,nu,L):
        self.O=states;self.ns=ns;self.nu=nu;self.L=L
        self.s,self.u=np.meshgrid(np.arange(ns)*L/ns,np.arange(nu)*TAU/nu,indexing='ij');self.s=self.s.ravel();self.u=self.u.ravel()
        self.B=matbasis(self.s,self.u,L);self.nm=self.B[0].shape[1]
        self.M=[o.read(self.s,self.u) for o in states];self.nt=len(states)
        self.anchors=[m[0].reshape(ns,nu,3)[(np.arange(10)*ns//10),(np.array([0,2,1,3,2,0,2,1,3,2])*nu//4)] for m in self.M]
        self.np=13;self.block=self.np*3+2*self.nm;self.nvar=3*self.block
        self.sc=np.r_[np.full(self.np*3,.06),np.full(self.nm,.12),np.full(self.nm,.12)]
    def totjac(self,local,j):
        return np.kron(temporal(j/(self.nt-1)),local*self.sc)
    def alpha(self,v,j):
        return (temporal(j/(self.nt-1))@v.reshape(3,self.block))*self.sc
    def positive_row(self,j,idx,vs,vu):
        X,T,E,C,A,As,Au,kap,nr=self.M[j];A=A[idx];ds=(A*vs)[:,None]*T[idx]+vu[:,None]*E[idx]
        den=np.sum(ds*ds,axis=1);_,grad=physbasis(X[idx],self.anchors[j])
        b,bs,bu=(v[idx] for v in self.B);vB=vs[:,None]*bs+vu[:,None]*bu
        ph=(2*np.sum(grad*ds[:,None],axis=2)[...,None]*ds[:,None]/den[:,None,None]).reshape(len(idx),-1)
        axs=(2*A*As[idx]*vs**2)[:,None]*b+2*(A*A*vs)[:,None]*vB
        pol=(2*A*Au[idx]*vs**2)[:,None]*b+2*vu[:,None]*vB
        return self.totjac(np.column_stack((ph,axs/den[:,None],pol/den[:,None])),j)
    def rows(self):
        lp=[];rhs=[];nt=self.nt;ns=self.ns;nu=self.nu;allA=np.array([q[4] for q in self.M]);nsu=ns*nu
        rg=np.arange(nsu).reshape(ns,nu);peak0=float(np.max(2*np.log(allA.max(axis=0)/allA.min(axis=0))))
        ds=2*np.log(allA.max(axis=0)/allA.min(axis=0))
        top=np.argpartition(ds,-180)[-180:];idx=np.unique(np.r_[rg[::6,::4].ravel(),top])
        A=allA[:,idx]
        for ang in [0,.28,-.28,.65,-.65,1.12,-1.12,np.pi/2]:
            vs=np.full(len(idx),np.cos(ang));vu=np.full(len(idx),np.sin(ang));d=np.log((A*vs[None])**2+vu[None]**2)
            order=np.argsort(d,axis=0);J=np.stack([self.positive_row(j,idx,vs,vu) for j in range(nt)])
            ar=np.arange(len(idx))
            for hi,lo in [(-1,0),(-1,1),(-2,0)]:
                jj,kk=order[hi],order[lo];gap=d[jj,ar]-d[kk,ar];sel=gap>=max(0.,peak0-1.4)
                if ang==np.pi/2:sel=ar%4==0
                if np.any(sel):
                    v=J[jj,ar]-J[kk,ar];lp.append(np.column_stack((v[sel],-np.ones(sum(sel)))));rhs.append(-gap[sel])
        idx=rg[::6,::4].ravel()
        for j,m in enumerate(self.M):
            X,T,E,C,A,_,__,kap,nr=m;_,grad=physbasis(X[idx],self.anchors[j])
            for field,lam in [(T,kap*nr/A),(E,-np.ones_like(A))]:
                V=field[idx];N=C[idx];k=lam[idx];vg=np.sum(grad*V[:,None],axis=2)
                ng=np.sum(grad*N[:,None],axis=2);hs=hess_dir(X[idx],self.anchors[j],V,V)
                J=((hs+k[:,None]*ng)[...,None]*N[:,None]-2*(k[:,None]*vg)[...,None]*V[:,None]).reshape(len(idx),-1)
                jac=self.totjac(np.column_stack((J,np.zeros((len(idx),2*self.nm)))),j)
                for sign in [-1,1]:
                    lp.append(np.column_stack((sign*jac,np.zeros(len(idx)))));rhs.append(1/.955-sign*k)
        mat=np.vstack(lp);b=np.concatenate(rhs);return mat,b,peak0
    def trial(self,v,alpha):
        v=v*alpha;grams=[];mins=[];balls=[];marks=[];diams=[];Ks=[]
        Bs,Bss,Bsu=self.B
        for j,o in enumerate(self.O):
            coef=self.alpha(v,j);P=self.anchors[j];nn=self.np*3
            cf=coef[:nn].reshape(self.np,3);aa=coef[nn:nn+self.nm];bb=coef[nn+self.nm:]
            sm=self.s+Bs@aa;um=self.u+Bs@bb;ss=1+Bss@aa;su=Bsu@aa;us=Bss@bb;uu=1+Bsu@bb
            mins.append(float(np.min(ss*uu-su*us)))
            X,T,E,_,A,*_=o.read(sm,um);phi,grad=physbasis(X,P);V=X+phi@cf
            jac=np.eye(3)[None]+np.einsum('pbi,bj->pji',grad,cf)
            D1=(ss*A)[:,None]*T+us[:,None]*E;D2=(su*A)[:,None]*T+uu[:,None]*E
            D1=np.einsum('pij,pj->pi',jac,D1);D2=np.einsum('pij,pj->pi',jac,D2)
            grams.append(np.column_stack([np.sum(D1*D1,axis=1),np.sum(D1*D2,axis=1),np.sum(D2*D2,axis=1)]))
            marks.append(np.linalg.norm(V[(self.ns//8)*self.nu]-V[(5*self.ns//8)*self.nu]))
            X,T,E,N,A,__,___,kap,nr=self.M[j];phi,grad=physbasis(X,P);V=X+phi@cf
            M=np.eye(3)[None]+np.einsum('pbi,bj->pji',grad,cf)
            nh=np.linalg.solve(M.swapaxes(-1,-2),N[...,None])[...,0];norm=np.linalg.norm(nh,axis=1)
            Q=np.stack([T,E],axis=1)@M.swapaxes(-1,-2);ic=np.linalg.inv(np.linalg.cholesky(Q@Q.swapaxes(-1,-2)))
            H=[]
            for v0,v1,base in [(T,T,kap*nr/A),(T,E,0.),(E,E,-1.)]:
                acc=hess_dir(X,P,v0,v1)@cf;H.append((np.sum(nh*acc,axis=1)+base)/norm)
            H=np.stack([H[0],H[1],H[1],H[2]],axis=1).reshape(-1,2,2)
            Ks.append(float(abs(np.linalg.eigvalsh(ic@H@ic.swapaxes(-1,-2))).max()))
            nom=nh/norm[:,None];tree=cKDTree(V);of=V+R*nom;inf=V-R*nom
            balls.append([tree.query(of)[0].min()-R,tree.query(inf)[0].min()-R,cKDTree(of).query(inf)[0].min()-2*R])
            if j in [0,self.nt-1]:diams.append(float(pdist(V[ConvexHull(V).vertices]).max()))
        log,ix,_=eigpair(np.array(grams))
        return dict(pair_log=log,active=int(ix),macro=abs(marks[-1]-marks[0])/2,D0=diams[0],Dend=diams[-1],
                    max_kappa=max(Ks),active_k=int(np.argmax(Ks)),target_balls=np.min(balls,axis=0).tolist(),min_chart_det=min(mins))
def main():
    rep=json.load(open(next(pathlib.Path('.').rglob('complete-fixed-curvature-torus-transport-and-physical-geometry.json'))))
    tab=next(r for r in rep if r['m']==6 and r['grid'][0]==1152)['phases'][:20]
    P=bsh.prep(384,12288);states=[Oracle(P,r['h'],r['b'],6) for r in tab]
    fit=Fit(states,96,32,P[3]);M,b,start=fit.rows();n=fit.nvar
    M=sp.vstack([sp.csc_matrix(M),sp.hstack([sp.eye(n),sp.csc_matrix((n,1))]),sp.hstack([-sp.eye(n),sp.csc_matrix((n,1))])],format='csc')
    b=np.r_[b,np.ones(2*n)];cost=np.r_[np.zeros(n),1.];Q=sp.diags(np.r_[np.full(n,.0015),0.],format='csc')
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=100;settings.max_threads=1
    sol=clarabel.DefaultSolver(Q,cost,M,b,[clarabel.NonnegativeConeT(len(b))],settings).solve()
    v=np.array(sol.x[:n]);full=Fit(states,192,48,P[3]);baseline=full.trial(v,0.)
    vals=[];chosen=None
    for h in (1.,.75,.5,.35,.25,.15,.08,.04,.02,.01,.003,.001):
        row=full.trial(v,h);vals.append(dict(alpha=h,**row))
        if row['pair_log']<baseline['pair_log']-1e-7 and row['max_kappa']<1/R and min(row['target_balls'])>=-1e-7 and row['D0']<=D0MAX and row['Dend']>row['D0']+.05 and row['macro']>=.3*D0MAX and row['min_chart_det']>.25:
            chosen=vals[-1];break
    out=dict(status=str(sol.status),rows=len(b),variables=n,predicted=float(sol.x[-1]),linear_start=start,
             baseline=baseline,accepted=chosen,trials=vals)
    np.savez_compressed('whole-physical-and-material-spectral-exchange-direction.npz',direction=v,accepted=0 if chosen is None else chosen['alpha'])
    with open('complete-temporal-spectrum-and-natural-focal-composition.json','w') as f:json.dump(out,f)
    print('RESULT '+json.dumps(out,separators=(',',':')))
if __name__=='__main__':main()
