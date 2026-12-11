"""Change reciprocal profiles and rotate odd Gauss supports on their exact area level."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.linalg import qr
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from scipy.spatial.transform import Rotation
from numpy.polynomial.legendre import Legendre
import r940_change_a_thick_spherical_movie_and_one_global_positive_tensor_built_from_its_actual_pullback_metrics as prior
import r940_solve_the_covariant_relative_power_center_and_its_actual_material_metric_loads_on_the_sphere as power

core,joint,free=prior.core,prior.joint,prior.free

def transpose(X):return X.swapaxes(-1,-2)

def clock(t):
    m=4*t*(1-t)
    return np.array([1-t,t,m,m*(2*t-1),m*m])

def normal_frame(n):
    E=np.cross(n,np.array([0.,0.,1.]));bad=np.linalg.norm(E,axis=1)<.15
    E[bad]=np.cross(n[bad],np.array([0.,1.,0.]));E/=np.linalg.norm(E,axis=1)[:,None]
    return np.stack((E,np.cross(n,E)),axis=2)

class Support:
    def __init__(self,degrees):
        self.blocks=[];q=[]
        i=np.arange(87);z=1-(2*i+1)/len(i);rho=np.sqrt(1-z*z);a=np.pi*(3-np.sqrt(5))*i
        candidates=np.stack((rho*np.cos(a),rho*np.sin(a),z),axis=1)
        for k in degrees:
            pol=Legendre.basis(k);d=2*k+1
            M=pol(candidates@candidates.T)
            ids=qr(M,pivoting=True)[2][:d];axis=candidates[ids];axis=axis/np.linalg.norm(axis,axis=1)[:,None]
            G=4*np.pi/d*pol(axis@axis.T);normalizer=np.linalg.inv(np.linalg.cholesky(G).T)
            assert np.linalg.eigvalsh(G)[0]>.001
            self.blocks.append((pol,axis,normalizer));q.extend([k*(k+1)/2-1]*d)
        self.sq=np.sqrt(q);self.dim=len(q)
    def basis(self,N,all_jets=False):
        E=core.frames(N) if all_jets else None
        Ys=[];directions=[];Qs=[]
        for p,axes,C in self.blocks:
            v=N@axes.T;z=p(v);Ys.append(z@C)
            if not all_jets:continue
            d=p.deriv()(v);dd=p.deriv(2)(v)
            A=axes[None]-v[:,:,None]*N[:,None,:]
            directions.append(np.einsum('nki,kj->nji',z[:,:,None]*N[:,None,:]+d[:,:,None]*A,C))
            B=np.einsum('nxi,nkx->nki',E,A)
            T=(z-v*d)[:,:,None,None]*np.eye(2)+dd[:,:,None,None]*B[:,:,:,None]*B[:,:,None,:]
            Qs.append(np.einsum('nkxy,kj->njxy',T,C))
        if all_jets:return np.concatenate(directions,axis=1),np.concatenate(Qs,axis=1),E
        return np.concatenate(Ys,axis=1)
    def action(self,b,v):
        c=b/(2*self.sq);c2=c@c;d=v/(1+c2);dc=d@c
        A=c2*d-dc*c;rho=max(0.,c2*(d@d)-dc*dc)
        z=2*(rho*c-A)/(1+rho)
        assert abs(2*(c@z)-z@z)<1e-10*(1+c2)
        return z/self.sq

def surface(raw,n,sc,moments=False):
    u,g,h,a,b,c=raw.B@sc.c;f=normal_frame(n);G=np.stack((g,h),axis=1)
    sq=u*u+g*g+h*h;w=np.sqrt(sq);N=(u[:,None]*n+(f@G[:,:,None])[:,:,0])/w[:,None]
    if moments:
        T=a+c-(a*g*g+2*b*g*h+c*h*h)/sq
        return N,sc.s*T/(u*u)
    B=np.stack((a,b,b,c),axis=1).reshape(-1,2,2)
    NX=f@B;NX=(NX-N[:,:,None]*np.einsum('ni,nij->nj',N,NX)[:,None,:])/w[:,None,None]
    DX=sc.s*(f/u[:,None,None]-n[:,:,None]*G[:,None,:]/u[:,None,None]**2)+sc.d*NX
    X=sc.s*n/u[:,None]+sc.d*N
    return X,N,DX,NX,f

class Sites:
    def __init__(self,axes,n,T=None):
        self.n=n;self.raw=free.first.last.RawGeometry(axes,n);fr=normal_frame(n)
        self.T=transpose(fr)@T if T is not None else None
    def field(self,sc,support):
        X,N,DX,NX,_=surface(self.raw,self.n,sc)
        D,Q,B=support.basis(N,True);JN=transpose(B)@NX
        J=transpose(B)@DX
        if self.T is not None:J=J@self.T;JN=JN@self.T
        return X,N,D,J,JN,Q

def positions(st,h):
    return st[0]+np.einsum('nki,k->ni',st[2],h)

def forms(st,h,need=None):
    X,N,D,J,JN,Q=st
    V=J+np.einsum('nkij,k->nij',Q,h)@JN
    if need is None:return transpose(V)@V
    det=np.linalg.det(V)
    if det.min()<=1e-8:raise ArithmeticError('changed surface loses its original outward orientation')
    S=JN@np.linalg.inv(V);eig=np.linalg.eigvalsh((S+transpose(S))/2)
    h0=np.einsum('ni,ni->n',positions(st,h),N)
    return np.stack((1-need*eig[:,1],1+need*eig[:,0],h0/need-1),axis=1)

def marked(X,Y,weights):
    return np.array([core.smooth_motion(X,Y,w,sgn)[0] for w,sgn in zip(weights,(1,-1))])

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    get=lambda n:np.load(next(root.rglob(n)))
    seed=get('actual-higher-angular-and-physical-sphere-from-the-saved-eight-power-updates.npz')
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    saved=get('continuous-contact-candidates-and-real-parallel-repair-of-the-full-tensor-sphere.npz')
    axes=seed['axes'];P=seed['physical'].copy();rawfield=seed['field'];mat=seed['material']
    L=int(np.sqrt(rawfield.shape[1]))-1
    def coefficients(t):
        a=(1-t)*rawfield[0]+t*rawfield[1]+t*(1-t)*np.einsum('j,jab->ab',np.cos(np.arange(len(rawfield)-2)*np.arccos(2*t-1)),rawfield[2:])
        a[:mat.shape[1]]+=np.einsum('j,jab->ab',clock(t)[1:],mat)
        return a
    def material(t,n):
        a=coefficients(t)
        H,Px,Py=core.smooth.basis(n,L);v=H@a;z=np.linalg.norm(v,axis=1);R=v/z[:,None]
        F=np.stack((Px@a,Py@a),axis=2)
        F=(F-R[:,:,None]*np.einsum('ni,nij->nj',R,F)[:,None,:])/z[:,None,None]
        return Sites(axes,R,F)
    model=joint.Model(6);model.centers=list(np.split(axes,np.cumsum([2*k+1 for k in range(6)])))
    pts,ws=joint.quad(cfg['quad']);tab=model.tab(pts);raw=free.first.last.RawGeometry(axes,pts)
    ref=raw.B@old['coeff'][0];don=old['donor']
    _,_,A0,M0,_=free.geo.moments(ref,np.zeros_like(ref),raw.B@don,ws,0.,0.,True)
    off=float(bal['offset'])+float(saved['offset'])
    def section(c):return free.prev.Section(model,c,off,tab,ws,don,[M0,M0*M0-4*np.pi*A0])
    sup=Support(cfg['degrees']);m=sup.dim;scoef=np.zeros((5,m));indices=cfg['physical_indices'];jlen=len(indices)
    nP=5*jlen;nv=nP+5*m;np.random.seed(137)
    q,area=joint.quad(cfg['support_quad']);area=4*np.pi*area/np.sum(area)
    qraw=free.first.last.RawGeometry(axes,q)
    def mixed(sc):
        N,T=surface(qraw,q,sc,True)
        return (area*T)@sup.basis(N)
    work=np.asarray(seed['times']);audit=np.linspace(0,1,cfg['audit_times'])
    train=joint.sphere(cfg['work'])[0]@Rotation.from_rotvec([.026,.055,.079]).as_matrix()
    test=joint.sphere(cfg['audit'])[0]@Rotation.from_rotvec([-.051,.093,.017]).as_matrix()
    contact=Sites(axes,joint.sphere(cfg['geom'])[0]@Rotation.from_rotvec([.031,-.026,.145]).as_matrix())
    mark=saved['marked'];weights=saved['weights'];endpoint=[Sites(axes,mark),material(1.,mark)]
    D=prior.movie.Diameter(model,joint.sphere(3)[0])
    def base_tensor(rays):
        models=[material(t,rays) for t in work]
        input=np.stack([forms(g.field(section(clock(t)@P),sup),np.zeros(m)) for t,g in zip(work,models)],axis=1)
        centers=[]
        for i in range(0,len(rays),128):centers.append(power.solve(input[i:i+128],(2,8,32,64),5e-15)[0])
        return np.linalg.inv(np.linalg.cholesky(np.concatenate(centers)))
    whitener=base_tensor(train);testwhite=base_tensor(test)
    workmat=[material(t,train) for t in work];testmat=[material(t,test) for t in audit]
    def values(i,t,c,v,geo,white,r,guard,marks):
        s=section(c);b=mixed(s);h=sup.action(b,v)
        F=geo.field(s,sup);G=forms(F,h)
        log=np.log(np.linalg.eigvalsh(white@G@transpose(white)))
        fm=forms(contact.field(s,sup),h,r) if guard else None
        X=positions(endpoint[0 if t==0 else 1].field(s,sup),h) if marks else None
        return log,fm,X,b,h
    def evaluate(P,C,independent=False,exchange=False):
        s=section(P[0])
        if exchange:D.exchange(s)
        d=np.max(D.values(s));need=d/10+cfg['tube_slack']
        times,sites,W=(audit,testmat,testwhite) if independent else (work,workmat,whitener)
        rows=[];end=[]
        for i,(t,g) in enumerate(zip(times,sites)):
            w=clock(t);u=values(i,t,w@P,w@C,g,W,need,True,t==0 or t==1)
            rows.append(u)
            if u[2] is not None:end.append(u[2])
        mag=marked(*end,weights);peak=max(np.max(abs(z[0])) for z in rows);margin=min(z[1].min() for z in rows)
        merit=peak+cfg['geometry_weight']*max(-margin,0)+cfg['motion_weight']*max(.3*d+cfg['mark_slack']-min(mag),0)
        return np.r_[merit,peak,margin,d,mag],rows
    # Independently differentiate one nonzero equal-area deformation in the two angular directions.
    tprobe=.375;sc=section(clock(tprobe)@P);b=mixed(sc)
    v=.04*np.sin(np.arange(m)+.3);h=sup.action(b,v)
    sample=joint.sphere(1)[0]@Rotation.from_rotvec([.09,-.13,.05]).as_matrix()
    st=Sites(axes,sample).field(sc,sup);X,N,dir0,J,JN,Q=st
    derivatives=core.frames(N)@(J+np.einsum('nkij,k->nij',Q,h)@JN)
    e=normal_frame(sample);eps=1.2e-5
    errors=[]
    for k in range(2):
        aa=core.normalize(sample-eps*e[:,:,k]);bb=core.normalize(sample+eps*e[:,:,k])
        ya=positions(Sites(axes,aa).field(sc,sup),h);yb=positions(Sites(axes,bb).field(sc,sup),h)
        errors.append(np.max(abs((yb-ya)/(2*eps)-derivatives[:,:,k])))
    assert max(errors)<2e-6 and np.linalg.norm(h)>1e-9,(errors,b,h)
    print('NONZERO EXACT-LEVEL SUPPORT TWO-DIRECTION PHYSICAL JACOBIAN',np.linalg.norm(b),np.linalg.norm(h),errors,flush=True)
    history=[];trials=[];e0=6e-7
    for it in range(cfg['steps']+1):
        st,rows=evaluate(P,scoef,False,True)
        au,_=evaluate(P,scoef,True) if it in (0,cfg['steps']) else (st,None)
        print('TRUE ODD SUPPORT AND RECIPROCAL SPHERE',it,st.tolist(),'audit',au.tolist(),flush=True)
        history.append(np.r_[it,st,au]);basepositions=[rows[0][2],rows[-1][2]]
        np.savez_compressed(out/'actual-reciprocal-sphere-with-an-area-level-gauss-support.npz',physical=P,support=scoef,axes=axes,degrees=cfg['degrees'],history=history,trials=trials)
        if it==cfg['steps']:break
        As=[];Bs=[]
        def add(A,b):As.append(np.atleast_2d(A));Bs.extend(np.atleast_1d(b))
        def fill(w,dat):
            o=np.zeros(dat.shape[:-1]+(nv+2,))
            for j in range(5):
                o[...,j*jlen:(j+1)*jlen]=w[j]*dat[...,:jlen]
                o[...,nP+j*m:nP+(j+1)*m]=w[j]*dat[...,jlen:]
            return o
        diam=st[3];need=diam/10+cfg['tube_slack'];ds=[]
        for i,(t,g) in enumerate(zip(work,workmat)):
            w=clock(t);c=w@P;v=w@scoef
            log,fm,X,b,h=rows[i]
            Z=g.field(section(c),sup);Zg=contact.field(section(c),sup)
            Zm=endpoint[i!=0].field(section(c),sup) if X is not None else None
            specs=[];fg=[];Xs=[]
            for k in range(jlen+m):
                if k<jlen:
                    k0=indices[k];de=np.zeros_like(c);de[k0]=e0
                    aa=values(i,t,c-de,v,g,whitener,need,True,X is not None)
                    bb=values(i,t,c+de,v,g,whitener,need,True,X is not None)
                    if t==0:ds.append((D.values(section(c+de))-D.values(section(c-de)))/(2*e0))
                else:
                    dy=np.zeros(m);dy[k-jlen]=e0
                    def once(q):
                        hh=sup.action(b,q);S=whitener@forms(Z,hh)@transpose(whitener)
                        return np.log(np.linalg.eigvalsh(S)),forms(Zg,hh,need),positions(Zm,hh) if Zm is not None else None
                    aa=once(v-dy);bb=once(v+dy)
                specs.append((bb[0]-aa[0])/(2*e0));fg.append((bb[1]-aa[1])/(2*e0))
                if X is not None:Xs.append((bb[2]-aa[2])/(2*e0))
            specs=fill(w,np.stack(specs,axis=-1));fg=fill(w,np.stack(fg,axis=-1))
            for sign in (-1,1):
                for side in range(2):
                    choose=np.argsort(sign*log[:,side])[-cfg['active']:]
                    R=sign*specs[choose,side];R[:,-1]=-1
                    add(R,-sign*log[choose,side])
            for side in range(3):
                choose=np.argsort(fm[:,side])[:cfg['active']]
                R=-fg[choose,side];R[:,-2]=(1-fm[choose,side])/(10*need) if side<2 else (1+fm[choose,side])/(10*need)
                add(R,fm[choose,side])
            if X is not None:
                Dm=fill(w,np.stack(Xs,axis=-1))
                if i==0:firstD=Dm
                else:
                    for jj,sign in enumerate((1,-1)):
                        d0=core.smooth_motion(basepositions[1],basepositions[0],weights[jj],sign)[1]
                        d1=core.smooth_motion(basepositions[0],basepositions[1],weights[jj],sign)[1]
                        R=-np.einsum('ni,nij->j',d0,firstD)-np.einsum('ni,nij->j',d1,Dm);R[-2]=.3
                        add(R,st[4+jj]-.3*diam-cfg['mark_slack'])
        dd=np.zeros((len(ds[0]),nv+2));dd[:,:jlen]=np.stack(ds,axis=1);dd[:,-2]=-1
        add(dd,diam-D.values(section(P[0])))
        obj=np.zeros(nv+2);obj[-1]=1
        res=linprog(obj,A_ub=csr_matrix(np.vstack(As)),b_ub=Bs,bounds=[(-cfg['physical_step'],cfg['physical_step'])]*nP+[(-cfg['support_step'],cfg['support_step'])]*(nv-nP)+[(None,None),(0,None)],method='highs')
        if not res.success:print('SUPPORT MODEL STATUS',res.message,flush=True);break
        accepted=False
        for rate in .5**np.arange(10):
            PP=P.copy();PP[:,indices]+=rate*res.x[:nP].reshape(5,jlen)
            CC=scoef+rate*res.x[nP:nv].reshape(5,m)
            try:
                tr,_=evaluate(PP,CC,False,True);oldst,_=evaluate(P,scoef)
            except (ArithmeticError,np.linalg.LinAlgError):continue
            trials.append(np.r_[it,rate,tr])
            if tr[0]<oldst[0]-1e-6 and tr[2]>-.0001 and min(tr[4:])>.3*tr[3]:
                P,scoef=PP,CC;accepted=True;break
        if not accepted:print('NO ADMISSIBLE ACTUAL SUPPORT STEP',flush=True);break
    final,_=evaluate(P,scoef,True,True)
    print('FINAL INDEPENDENT PHYSICAL SUPPORT WORLD',final.tolist(),flush=True)
    audit_rays,audit_area=joint.quad(cfg['integral_audit'])
    audit_area=4*np.pi*audit_area/np.sum(audit_area);audit_sites=Sites(axes,audit_rays)
    checks=[]
    for t in (0.,.1875,.5,.8125,1.):
        w=clock(t);sc=section(w@P);b=mixed(sc);h=sup.action(b,w@scoef)
        Z=audit_sites.field(sc,sup);X,N,S,J,JN,Q=Z
        J2=J+np.einsum('nkij,k->nij',Q,h)@JN
        def moments(A):
            density=np.linalg.det(A)
            H=np.trace(JN@np.linalg.inv(A),axis1=1,axis2=2)/2
            return np.array([audit_area@density,(audit_area*density)@H])
        before,after=moments(J),moments(J2)
        _,trueT=surface(audit_sites.raw,audit_rays,sc,True)
        bf=(audit_area*trueT)@sup.basis(N)
        x=positions(Z,h)
        direct=core.physical(sc,audit_rays)[1]
        assert np.max(abs(X-direct))<1e-10
        checks.append(np.r_[t,np.linalg.norm(b),np.max(abs(b-bf)),after-before,(bf@h)-(sup.sq*h)@(sup.sq*h)])
    print('INDEPENDENT NORMAL MOMENTS AND TWO DIRECT PHYSICAL INTEGRALS',np.asarray(checks).tolist(),flush=True)
    np.savez_compressed(out/'independent-area-and-mean-curvature-of-the-normal-support-sphere.npz',table=checks)

    np.savez_compressed(out/'actual-reciprocal-sphere-with-an-area-level-gauss-support.npz',physical=P,support=scoef,axes=axes,degrees=cfg['degrees'],history=history,trials=trials,final=final)


if __name__=='__main__':main()
