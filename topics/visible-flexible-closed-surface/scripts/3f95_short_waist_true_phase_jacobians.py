"""Coupled even/odd physical Newton solve at each true phase of a frozen thick-waist initial metric."""
import argparse,importlib.util,json
from pathlib import Path
import numpy as np

s=importlib.util.spec_from_file_location('initial',Path(__file__).with_name('3f95_short_waist_full_initial_metric_phases.py'))
P=importlib.util.module_from_spec(s);s.loader.exec_module(P)
L,N=P.L,P.N


class Both:
    def __init__(self,space,active):
        self.e=P.Color(space,active,False);self.o=P.Color(space,active,True)
        self.S=space;self.n=self.e.n+self.o.n
    def angular(self,u,b):return np.concatenate([self.e.angular(u,b),self.o.angular(u,b)],axis=1)
    def split(self,z):return self.e.pack(z[:,:self.e.n]),self.o.pack(z[:,self.e.n:])
    def pack(self,z):return sum(self.split(z))


def system(view,col,x,ks,h,weight):
    g=view.g;nu=view.nu;state=np.einsum('k,kij->ij',P.time_basis(ks,h),x)
    dv,du=view.components([state])[0];v0,u0=view.v+dv,view.u+du;r=view.target(h)
    e=1+2*r[:,0];f=np.sqrt(2)*r[:,1];G=1+2*r[:,2]
    alpha=1/np.sqrt(e);gamma=1/np.sqrt(G-f*f/e);beta=-gamma*f/e
    v=v0*alpha[:,None];u=u0*gamma[:,None]+v0*beta[:,None]
    res=np.stack([(P.inner(v,v)-1)/2,P.inner(v,u)/np.sqrt(2),(P.inner(u,u)-1)/2],axis=1)
    pk=abs(res[:,0]+res[:,2])+np.hypot(res[:,0]-res[:,2],np.sqrt(2)*res[:,1])
    wt=1+weight*(pk/max(max(pk),1e-18))**3
    an=col.angular(g.u,0);au=col.angular(g.u,1);nn=col.n*col.S.nr
    H=np.zeros((6*col.n,nn));rhs=np.zeros((nn,1));start=0
    for (rr,_),(rs,_) in zip(g.B[0].factors,g.B[1].factors):
        rr,rs=rr.toarray(),rs.toarray()
        for i in range(len(rr)):
            sl=slice(start,start+nu);start+=nu
            ids=np.flatnonzero((rr[i]!=0)|(rs[i]!=0))
            if not len(ids):continue
            def cls(field,ang,rad,scale):
                y=np.einsum('uc,ukc->uk',field,ang)
                return (y[:,None,:]*(scale[:,None]*rad[i,ids][None,:])[:,:,None]).reshape(nu,-1)
            vd=lambda field:cls(field,an,rs,g.l[sl]*alpha[sl])
            ud=lambda field:cls(field,au,rr,g.m[sl]*gamma[sl])+cls(field,an,rs,g.l[sl]*beta[sl])
            mat=np.stack([vd(v[sl]),(vd(u[sl])+ud(v[sl]))/np.sqrt(2),ud(u[sl])],axis=1)
            sw=np.sqrt(wt[sl]);J=(mat*sw[:,None,None]).reshape(3*nu,-1)
            target=(-res[sl]*sw[:,None]).ravel()
            ix=(ids[:,None]*col.n+np.arange(col.n)).ravel();ii,jj=np.tril_indices(len(ix))
            H[ix[ii]-ix[jj],ix[jj]]+=(J.T@J)[ii,jj]
            rhs[ix,0]+=J.T@target
    return H,rhs,pk,res,v,u,(alpha,beta,gamma),wt


def nodes_to_modes(even,odd):
    n=len(even);a=2*np.pi*np.multiply.outer(np.arange(1,n+1),np.arange(1,n+1))/(2*n+1)
    fc=np.tensordot(4*np.cos(a)/(2*n+1),np.array(even),axes=(1,0))
    fs=np.tensordot(4*np.sin(a)/(2*n+1),np.array(odd),axes=(1,0))
    return np.stack([fc,fs],axis=1).reshape(2*n,*fc.shape[1:])


def raw_solve(H,b,mu):
    from scipy.linalg import cholesky_banded,cho_solve_banded
    d=np.sqrt(np.maximum(H[0],1e-16));B=H.copy();B[0]=B[0]/d**2+mu
    for i in range(1,len(B)):B[i,:-i]/=d[i:]*d[:-i]
    return cho_solve_banded((cholesky_banded(B,lower=True),True),b[:,0]/d)/d


def fixture():
    rng=np.random.default_rng(375);S=N.Eq.space(N.A,N.A.O.Outer(),8,np.arange(1,11),3);col=Both(S,10)
    c=col.e.pack(rng.normal(size=(S.nr,col.e.n))*2e-5)
    v=P.View(S,c,10,60,.16);g=v.g;ks=np.array([3,6,9]);x=[]
    for _ in ks:
        xe,xo=col.split(rng.normal(size=(S.nr,col.n))*2e-5);x.extend([xe,xo])
    x=np.array(x);n=len(ks);hs=2*np.pi*np.arange(1,n+1)/(3*(2*n+1));h=hs[1]
    H,b,pk,r,V,U,(a,be,ga),wt=system(v,col,x,ks,h,3.)
    z=rng.normal(size=(S.nr,col.n))*.003;d=col.pack(z);dv,du=v.components([d])[0]
    dV=dv*a[:,None];dU=du*ga[:,None]+dv*be[:,None]
    jac=np.stack([P.inner(V,dV),(P.inner(U,dV)+P.inner(V,dU))/np.sqrt(2),P.inner(U,dU)],axis=1)
    zz=z.ravel();H2=H[0]@(zz**2)+2*sum(H[i,:-i]@(zz[i:]*zz[:-i]) for i in range(1,len(H)))
    errors=[abs(H2-(wt[:,None]*jac**2).sum())/H2,
            abs(zz@b[:,0]+(wt[:,None]*jac*r).sum())]
    def direct(v0,u0):return np.stack([(P.inner(v0,v0)-1)/2,P.inner(v0,u0)/np.sqrt(2),(P.inner(u0,u0)-1)/2],axis=1)
    delta=2e-5
    errors.append(float(abs((direct(V+delta*dV,U+delta*dU)-direct(V-delta*dV,U-delta*dU))/(2*delta)-jac).max()))
    e=rng.normal(size=(n,2));o=rng.normal(size=(n,2));m=nodes_to_modes(e,o)
    for i,hi in enumerate(hs):
        b0=P.time_basis(ks,hi)
        errors.extend([float(abs(b0[::2]@m[::2]-e[i]).max()),float(abs(b0[1::2]@m[1::2]-o[i]).max())])
    if max(errors)>2e-9:raise ArithmeticError(errors)
    print('coupled each true phase differential and signed interpolation',errors,flush=True)


def main():
    p=argparse.ArgumentParser();p.add_argument('parent',nargs='?',type=Path);p.add_argument('warm',nargs='?',type=Path);p.add_argument('out',nargs='?',type=Path)
    p.add_argument('--fixture',action='store_true');p.add_argument('--order',type=int,default=8);p.add_argument('--active',type=int,default=34)
    p.add_argument('--rad',type=int,default=82);p.add_argument('--angles',type=int,default=264);p.add_argument('--steps',type=int,default=5);o=p.parse_args()
    if o.fixture:fixture();return
    f=np.load(o.parent);w=np.load(o.warm);S=N.Eq.space(N.A,N.A.O.Outer(),int(f['spans']),f['ks'],int(f['equator_multiplicity']) if 'equator_multiplicity' in f else 1)
    c=N.Eq.load(o.parent,S);cc=L.sha(c);ks=3*np.arange(1,o.order+1);n=len(ks)
    if str(w['parent'])!=cc or not np.array_equal(w['time_modes'],ks[:len(w['time_modes'])]):raise ValueError('foreign temporal ancestor')
    x=np.zeros((2*n,*c.shape));x[:len(w['x'])]=w['x'];start=L.sha(x);col=Both(S,o.active)
    vs=[P.View(S,c,o.rad+d,o.angles+j,b) for d,j,b in [(0,0,.31),(9,12,.79),(6,24,0.)]]
    phases=[np.unique(np.r_[0,np.pi/3,np.pi*(np.arange(o.order*3+4+d)+b)/(3*(o.order*3+4+d))]) for d,b in [(0,.23),(5,.71),(8,.44)]]
    hs=2*np.pi*np.arange(1,n+1)/(3*(2*n+1))
    o.out.mkdir(exist_ok=True,parents=True)
    def obs(y):return [v.observe(v.components(y),ks,ph)[:2] for v,ph in zip(vs,phases)]
    initial=obs(x);history=[];print('true per-phase start',cc,L.sha(w['x']),initial,flush=True)
    for it in range(o.steps):
        old=obs(x);vw=vs[it%3];mus=(1e-7,.000015,.0015,.065);ev=[[] for mu in mus];od=[[] for mu in mus]
        for i,h in enumerate(hs):
            H,b,*_=system(vw,col,x,ks,h,8.)
            for k,mu in enumerate(mus):
                ze,zo=col.split(raw_solve(H,b,mu).reshape(S.nr,col.n));ev[k].append(ze);od[k].append(zo)
            del H,b
        win=None;best=None
        for k,mu in enumerate(mus):
            dx=nodes_to_modes(ev[k],od[k])
            for a in (1.,.73,.45,.24,.12,.055,.022):
                y=x+a*dx;rows=obs(y);pk=max(p[0] for p in rows)
                if best is None or pk<best[0]:best=pk,k,a
                if (win and pk>=win[0]) or not all(r[0]<s[0] for r,s in zip(rows,old)):continue
                high=[0.,0.,0.];g=vs[-1].g
                for geom_h in np.linspace(0,np.pi/3,n+7):
                    z=np.einsum('k,kij->ij',P.time_basis(ks,geom_h),y)
                    row=g.evaluate(c+z)
                    high=np.maximum(high,[row['K'],row['rmax'],np.linalg.norm(g.B[0]@z,axis=1).max()])
                if high[0]<2.697 and high[1]<1.849 and high[2]<.006:win=pk,y,rows,dict(mu=mu,scale=a,geometry=high.tolist())
        if not win:print('no true per-phase step',it,best,old,flush=True);break
        pk,x,rows,info=win;history.append(dict(final=rows,**info));print('true per-phase accepted',it+1,L.sha(x),pk,info,flush=True)
        np.savez(o.out/'field.npz',x=x,parent=cc,time_modes=ks)
    np.savez(o.out/'field.npz',x=x,parent=cc,time_modes=ks)
    r=dict(parent=cc,warm=L.sha(w['x']),initial_field=start,field=L.sha(x),initial=initial,final=obs(x),accepted=len(history),history=history)
    (o.out/'actual.json').write_text(json.dumps(r,default=float));print('final',json.dumps(r,default=float),flush=True)
if __name__=='__main__':main()
