"""Price true spacetime Rayleigh extrema by physical thick-waist displacements and a radial strain inverse."""
import argparse,importlib.util,json
from pathlib import Path
import numpy as np
from scipy.linalg import cholesky_banded,cho_solve_banded


def module(n):
    s=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m


P=module('3f95_short_waist_full_initial_metric_phases');L,N=P.L,P.N
Green=module('3f95_strong_99958_sobolev_exchange')


def material(v,h,y):
    r=v.target(h);a,b,c=1+2*r[:,0],np.sqrt(2)*r[:,1],1+2*r[:,2]
    p=1/np.sqrt(a);q=1/np.sqrt(c-b*b/a);x=-q*b/a
    v0,u0=v.v+y[0],v.u+y[1]
    V=v0*p[:,None];U=u0*q[:,None]+v0*x[:,None]
    e=P.inner(V,V)-1;f=P.inner(V,U);g=P.inner(U,U)-1
    return V,U,e,f,g,p,x,q


def extrema(views,x,ks,phases,n):
    rows=[]
    for iv,(v,hh) in enumerate(zip(views,phases)):
        comp=v.components(x);labels=np.array(v.g.labels)
        ub=np.floor(np.remainder(labels[:,2],2*np.pi/3)/(.1*np.pi/3)).astype(int)
        rb=labels[:,0].astype(int)*100+np.floor(labels[:,1]*35).astype(int)
        spacekey=rb*100+ub
        for h in hh:
            if h==0:continue
            tw=P.time_basis(ks,h);delta=[sum(t*a[j] for t,a in zip(tw,comp)) for j in range(2)]
            V,U,e,f,g,*_=material(v,h,delta)
            for sign in (-1,1):
                phi=np.arctan2(sign*2*f,sign*(e-g))/2
                y=sign*(e+g)/2+np.hypot(e-g,2*f)/2
                selected=np.argpartition(y,-min(len(y),n*8))[-n*8:]
                order=selected[np.argsort(y[selected])[::-1]];seen=set();pp=int(np.floor(h*24/np.pi))
                for i in order:
                    key=(pp,int(spacekey[i]),sign)
                    if key in seen:continue
                    seen.add(key);rows.append((float(y[i]),key,iv,float(h),int(i),sign,float(np.cos(phi[i])),float(np.sin(phi[i]))))
                    if len(seen)>=12:break
    found=[];used=set()
    for r in sorted(rows,reverse=True):
        if r[1] in used:continue
        used.add(r[1]);found.append(r)
        if len(found)>=n:break
    return found


def jacobians(views,x,ks,cols,sites):
    ss=[np.zeros((len(sites),c.S.nr*c.n)) for c in cols];bs=np.zeros(len(sites));times=[];cache={}
    for ia,(_,kk,iv,h,i,sg,p,q) in enumerate(sites):
        v=views[iv];g=v.g
        if (iv,h) not in cache:
            target=v.target(h);sn=len(g.u);z=np.einsum('k,kij->ij',P.time_basis(ks,h),x)
            delta=v.components([z])[0];V,U,*_,l,m,n=material(v,h,delta)
            cache[iv,h]=(V,U,l,m,n)
        V,U,l,m,n=cache[iv,h];w=p*V[i]+q*U[i];bs[ia]=sg*(w@w-1)
        t=P.time_basis(ks,h);times.append(t)
        j=i
        for (r,_),(s,_) in zip(g.B[0].factors,g.B[1].factors):
            count=r.shape[0]*len(g.u)
            if j<count:break
            j-=count
        jv,ja=divmod(j,len(g.u))
        rr=r.getrow(jv).toarray().ravel();rs=s.getrow(jv).toarray().ravel();u=g.u[ja:ja+1]
        for k,col in enumerate(cols):
            a=col.angular(u,0)[0]@w;b=col.angular(u,1)[0]@w
            J=2*sg*(np.outer(rs,a)*(p*l[i]+q*m[i])*g.l[i]+np.outer(rr,b)*q*n[i]*g.m[i])
            ss[k][ia]=J.ravel()
    return ss,np.array(times),bs


def fixture():
    rng=np.random.default_rng(431);S=N.Eq.space(N.A,N.A.O.Outer(),8,np.arange(1,11),3)
    cols=[P.Color(S,10,i) for i in (0,1)];c=cols[0].pack(2e-5*rng.normal(size=(S.nr,cols[0].n)))
    ks=np.array([3,6,9]);v=P.View(S,c,8,60,.23);ph=[np.array([.171,.396,.718,.994])]
    z=[rng.normal(size=(S.nr,cols[j%2].n))*.00005 for j in range(2*len(ks))]
    dx=np.array([cols[j%2].pack(a) for j,a in enumerate(z)]);x=dx*.217
    sites=extrema([v],x,ks,ph,11);js,times,bs=jacobians([v],x,ks,cols,sites)
    test=sum((js[j%2]@z[j].ravel())*times[:,j] for j in range(len(z)))
    def ray(y,site):
        _,key,j,h,i,sign,a,b=site
        p=np.einsum('k,kij->ij',P.time_basis(ks,h),y);ab=v.components([p])[0]
        vv,uu,*_=material(v,h,ab);chosen=a*vv[i]+b*uu[i]
        return sign*(chosen@chosen-1)
    eps=.00003;fd=(np.array([ray(x+eps*dx,r) for r in sites])-np.array([ray(x-eps*dx,r) for r in sites]))/(2*eps)
    err=max(abs(fd-test));base=max(abs(bs-np.array([ray(x,r) for r in sites])))
    if err>2e-9 or base>3e-14:raise ArithmeticError(('signed true point differential',err,base))
    print('true rotating waist spacetime Rayleigh differential',err,base,flush=True)


def main():
    p=argparse.ArgumentParser()
    for k in ('parent','warm','out'):p.add_argument(k,type=Path,nargs='?')
    p.add_argument('--fixture',action='store_true')
    p.add_argument('--order',type=int,default=7);p.add_argument('--active',type=int,default=31)
    p.add_argument('--rad',type=int,default=67);p.add_argument('--angles',type=int,default=246);p.add_argument('--sites',type=int,default=95);p.add_argument('--steps',type=int,default=8);o=p.parse_args()
    if o.fixture:fixture();return
    f=np.load(o.parent);w=np.load(o.warm);S=N.Eq.space(N.A,N.A.O.Outer(),int(f['spans']),f['ks'],int(f['equator_multiplicity']) if 'equator_multiplicity' in f else 1)
    c=N.Eq.load(o.parent,S);cc=L.sha(c);ks=3*np.arange(1,o.order+1);cols=[P.Color(S,o.active,j) for j in (0,1)]
    if str(w['parent'])!=cc or not np.array_equal(w['time_modes'],ks[:len(w['time_modes'])]):raise ValueError('foreign true initial metric')
    x=np.zeros((2*len(ks),*c.shape));x[:len(w['x'])]=w['x']
    vs=[P.View(S,c,o.rad+d,o.angles+j,b) for d,j,b in [(0,0,.37),(9,12,.73),(4,24,0.)]]
    ph=[np.unique(np.r_[0,np.pi/3,np.pi*(np.arange(3*o.order+d)+b)/(3*(3*o.order+d))]) for d,b in [(3,.13),(7,.71),(6,.43)]]
    def obs(y):return [v.observe(v.components(y),ks,gg)[:2] for v,gg in zip(vs,ph)]
    initial=obs(x);hist=[];weights=np.ones(len(vs[0].v));hs=[]
    for col in cols:
        H,b=P.equations(vs[0],col,np.zeros((len(weights),3,1)),weights);d=np.sqrt(np.maximum(H[0],1e-15));H[0]/=d*d
        for i in range(1,len(H)):H[i,:-i]/=d[i:]*d[:-i]
        hs.append((H,d))
    o.out.mkdir(exist_ok=True,parents=True);oldx=L.sha(x)
    for it in range(o.steps):
        old=obs(x);pm=max(r[0] for r in old);sites=extrema(vs,x,ks,ph,o.sites);win=None;diag=[]
        for mu in (.00008,.002,.045):
            factors=[]
            for H,d in hs:
                b=H.copy();b[0]+=mu;factors.append((cholesky_banded(b,lower=True),True))
            found=sites[:]
            for exchange in range(2):
                J,t,b=jacobians(vs,x,ks,cols,found);Z=[];cov=np.zeros((len(b),len(b)));weight=1/(1+(.07*ks)**2)
                for k,(j,fac,(H,d)) in enumerate(zip(J,factors,hs)):
                    z=cho_solve_banded(fac,(j/d).T).T/d;Z.append(z)
                    ftime=t[:,k::2];cov+=(j@z.T)*((ftime*weight)@ftime.T)
                scale=max(1e-20,np.median(np.diag(cov)));proposal=None
                for trust in (.6,2.5,8.):
                    lam,info=Green.pairwise_simplex(cov/scale,b/pm,trust)
                    yy=[]
                    for j in range(len(ks)):
                        for k,col in enumerate(cols):
                            z=(-trust*pm*weight[j]/scale)*((lam*t[:,2*j+k])@Z[k])
                            yy.append(col.pack(z.reshape(S.nr,col.n)))
                    dx=np.array(yy)
                    for a in (1.,.57,.28,.12,.049):
                        y=x+a*dx;rows=obs(y);pk=max(z[0] for z in rows)
                        diag.append(pk)
                        if (win is not None and pk>=win[0]) or not all(v[0]<u[0] for u,v in zip(old,rows)):continue
                        g=vs[-1].g;hi=[0.,0.,0.]
                        for h in np.linspace(0,np.pi/3,len(ks)+6):
                            dc=np.einsum('k,kij->ij',P.time_basis(ks,h),y)
                            row=g.evaluate(c+dc);hi=np.maximum(hi,[row['K'],row['rmax'],np.linalg.norm(g.B[0]@dc,axis=1).max()])
                        if hi[0]<2.697 and hi[1]<1.849 and hi[2]<.008:
                            win=pk,y,rows,dict(mu=mu,trust=trust,exchange=exchange,a=a,hi=hi.tolist())
                    if trust==2.5:proposal=x+dx
                if exchange<1:found+=extrema(vs,proposal,ks,ph,max(25,o.sites//2))
            if win:break
        if not win:print('no spacetime peak step',old,min(diag),flush=True);break
        pk,x,rows,rec=win;hist.append(dict(rows=rows,**rec));print('actual spacetime peak step',it+1,pk,L.sha(x),rec,flush=True)
        np.savez(o.out/'field.npz',x=x,parent=cc,time_modes=ks)
    np.savez(o.out/'field.npz',x=x,parent=cc,time_modes=ks)
    d=dict(parent=cc,temporal_parent=oldx,field=L.sha(x),initial=initial,final=obs(x),accepted=len(hist),history=hist)
    (o.out/'actual.json').write_text(json.dumps(d,default=float));print('final',json.dumps(d,default=float),flush=True)
if __name__=='__main__':main()
