"""Separate every ordered time pair and spatial direction in the actual linear matrix inequality of the quartic torus."""
from pathlib import Path
import json
import numpy as np
from scipy.sparse import csr_matrix,vstack,hstack
from scipy.optimize import linprog
import covector_cone as base
from covector_rows import gram_direct,hodge_rows,geometric_rows
from covector_world import structure,array,material
from return_jets import invariants

def pack(G):
    return G[...,0,0],G[...,0,1],G[...,1,1]

def whiten(G):
    # Q G Q^T=I, Q lower triangular. Pack the three entries of Q.
    x,y,z=pack(G);a=1/np.sqrt(x);d=1/np.sqrt(z-y*y/x);b=-y*d/x
    return a,b,d

def max_pencil(P,Qinv):
    a,b,d=Qinv;x,y,z=pack(P)
    u=a*a*x;v=a*(b*x+d*y);w=b*b*x+2*b*d*y+d*d*z
    return .5*(u+w)+np.hypot(.5*(u-w),v)

def direction(P,G):
    a,b,d=whiten(G);x,y,z=pack(P)
    u=a*a*x;v=a*(b*x+d*y);w=b*b*x+2*b*d*y+d*d*z
    th=.5*np.arctan2(2*v,u-w);ct,st=np.cos(th),np.sin(th)
    return np.stack([a*ct+b*st,d*st],axis=-1)

class Field:
    def __init__(self,z,basis,times,world,kn):
        self.z=z;self.basis=basis;self.kn=kn;self.times=times
        js=basis.jets(z);self.phi=js[0,0];self.p1=js[1,0];self.p2=js[0,1]
        G=[];B=[];C=[]
        for t in times:
            g,b,c=structure(world(t).jets(z,False))
            G.append(g);B.append(b);C.append(c)
        self.g=np.array(G);self.b=np.array(B);self.c=np.array(C)
        self.wh=[whiten(g) for g in self.g]
    def change(self,x):
        x=x.reshape(len(self.kn)+2,-1);a=self.phi@x[:2].T
        da=self.p1@x[:2].T;db=self.p2@x[:2].T
        f=np.column_stack([self.phi@base.local(x,t,self.kn).reshape(3,-1)[-1] for t in self.times]).T
        v=np.stack([2*da[:,0],da[:,1]+db[:,0],2*db[:,1]],1)[None]-2*np.einsum('tpjk,pk->tpj',self.c,a)-2*self.b*f[:,:,None]
        return v[...,[[0,1],[1,2]]]
    def separation(self,x,R):
        F=self.g+self.change(x);n=F.shape[1];best=np.full(n,-np.inf)
        high=np.zeros(n,int);low=np.zeros(n,int)
        for j in range(len(F)):
            for i in range(len(F)):
                if i==j:continue
                hi=max_pencil(F[i]-R*F[j],self.wh[j]);active=hi>best
                best[active]=hi[active];high[active]=i;low[active]=j
        return best,high,low,F
    def rows(self,ids,i,j,v,R):
        n=len(ids);width=(len(self.kn)+2)*self.basis.size;flat=[]
        base_rhs=np.einsum('pi,pij,pj->p',v,R*self.g[j,ids]-self.g[i,ids],v)
        zz=np.zeros((n,width))
        for k,t in enumerate(self.times):
            h=np.flatnonzero((i==k)|(j==k))
            if not len(h):continue
            idh=ids[h];b=self.b[k,idh];c=self.c[k,idh];q=self.phi[idh];vv=v[h]
            weights=np.c_[vv[:,0]**2,2*vv[:,0]*vv[:,1],vv[:,1]**2]
            cv=np.einsum('pj,pja->pa',weights,c)
            e=vv[:,0,None]*self.p1[idh]+vv[:,1,None]*self.p2[idh]
            w=np.c_[2*vv[:,0,None]*e-2*cv[:,0,None]*q,2*vv[:,1,None]*e-2*cv[:,1,None]*q,-2*(weights*b).sum(1)[:,None]*q]
            w*=np.where(i[h]==k,1.,-R)[:,None]
            zz[h]+=base.expand(w,t,self.kn,self.basis.size).toarray()
        return csr_matrix(zz),base_rhs
    def cut(self,sep,R,count,quota,rounds):
        gap,i,j,F=sep;ids=np.argsort(-gap)[:count];i=i[ids];j=j[ids]
        d=direction(F[i,ids]-R*F[j,ids],self.g[j,ids])
        rows,rhs=self.rows(ids,i,j,d,R);pieces=[rows];rr=[rhs]
        if rounds<2:
            use=min(quota,len(ids));g=self.g[j[:use],ids[:use]];a,b,c=whiten(g)
            for th in np.arange(4)*np.pi/4:
                v=np.stack([a*np.cos(th)+b*np.sin(th),c*np.sin(th)*np.ones_like(a)],1)
                u,r=self.rows(ids[:use],i[:use],j[:use],v,R);pieces.append(u);rr.append(r)
        return vstack(pieces,format='csr'),np.concatenate(rr)

def solve(fam,pars,basis,kn,oldwork,world,geo,cap,marks,labs):
    times=np.unique(np.r_[oldwork,(np.arange(28)+.243)/28])
    z=np.concatenate([material((43,49),.274),material((53,57),.471)])
    F=Field(z,basis,times,world,kn);k=basis.size;n=(len(kn)+2)*k
    zero=np.zeros(n);root=F.separation(zero,0.)[0].max();R=root*np.exp(-.009)
    coeff=np.load(Path('previous')/'physical-spectral-covector-normal-control.npz')['coefficients'].ravel()
    histories=[]
    for fraction in [0.,.001,.1,1.]:
        sep=F.separation(coeff*fraction,R)
        histories.append(dict(previous_fraction=fraction,pencil=float(sep[0].max()),pencil_at_zero=float(root-R)))
    # Independent tensor differentiation at material points and phases.
    use=np.arange(5);t=times[len(times)//2]
    m=np.where(times==t)[0][0];w=world(t);Y,V=base.velocity(w,z[use],basis,base.local(coeff.reshape(-1,k),t,kn))
    T=Y[:,1:3];U=V[:,1:3];s=U@T.swapaxes(-1,-2);actual=s+s.swapaxes(-1,-2)
    err=float(abs(actual-F.change(coeff)[m,use]).max());assert err<1.e-8
    E=[];A=[];bounds=[];sh=(49,55);zh=material(sh,.383)
    for t in times:
        w=world(t);W=w.jets(zh,False);g,dg=gram_direct(W,basis,zh)
        v,o=invariants(array(W),sh);E.append(base.expand(hodge_rows(o,dg),t,kn,k))
        val,jac=geometric_rows(w,geo,basis,cap,-1 if t==0 else 1 if t==1 else 0)
        A.append(base.expand(jac,t,kn,k));bounds.extend(np.maximum(0.,-val))
    val,jac=base.marked_rows(world(0.),world(1.),marks,labs,basis,cap,kn)
    A.append(jac);bounds.extend(-val)
    E=vstack(E,format='csr');A=vstack(A,format='csr');D=hstack([A,csr_matrix((A.shape[0],1))],format='csr')
    eq=hstack([E,csr_matrix((E.shape[0],1))],format='csr');bb=[np.array(bounds)];rows=[D]
    x=zero;sep=F.separation(x,R);record=[];best=x.copy();bestval=sep[0].max()
    for it in range(13):
        add,rhs=F.cut(sep,R,135 if it else 420,45,it);rows.append(hstack([add,csr_matrix(-np.ones((len(rhs),1)))],format='csr'));bb.append(rhs)
        lp=linprog(np.r_[np.zeros(n),1.],A_ub=vstack(rows,format='csr'),b_ub=np.concatenate(bb),A_eq=eq,b_eq=np.zeros(eq.shape[0]),
            bounds=[(-.002,.002)]*n+[(-.3,.3)],method='highs')
        if not lp.success:raise ArithmeticError(lp.message)
        x=lp.x[:-1];sep=F.separation(x,R);v=sep[0].max()
        if v<bestval:bestval=v;best=x.copy()
        record.append([it,len(rhs),float(lp.fun),float(v),float(bestval)])
        print('all ordered two-by-two matrix inequality contacts',record[-1],flush=True)
        if v<-.0006:break
    diag=dict(original_peak=float(np.log(root)),original_pencil=float(root-R),target_R=R,returned_pencil=float(bestval),previous=histories,iterations=record,
              actual_jet_derivative_crosscheck=err,variables=n,period_area_tangent=float(np.max(abs(E@best))),geometric_excess=float(np.max(A@best-bounds)))
    return best.reshape(-1,k),diag

def main():
    # Run the same nonlinear invariant return on a new held set and true physical jets.
    import inspect
    s=inspect.getsource(base.main).replace("material(hi,.471)","material(hi,.813)").replace("hi=(83,91)","hi=(87,95)")
    s=s.replace("(np.arange(47)+.243)/47","(np.arange(61)+.593)/61").replace("np.array([0.,.0625,.1875,.375,.625,1.])","np.array([0.,.125,.375,.70,1.])")
    s=s.replace("out/'physical-spectral-covector-normal-control.npz'","out/'all-loewner-covector-normal-control.npz'").replace('actual-spectral-covector-projectors-and-implicit-affine-returns','all-loewner-covector-implicit-returns').replace('held-covector-spectral-and-retracted-physical-results','all-loewner-covector-held-results')
    ns=vars(base).copy();ns['solve']=solve;exec(s,ns);ns['main']()
if __name__=='__main__':main()
