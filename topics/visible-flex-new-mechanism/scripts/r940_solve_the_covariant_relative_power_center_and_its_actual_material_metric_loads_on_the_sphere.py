"""Positive metric power center on complete material fibers, with a tangent bound and physical envelope loads."""
import numpy as np

I=np.eye(2)
BASIS=np.array([[[1.,0.],[0.,0.]],[[0.,2**-.5],[2**-.5,0.]],[[0.,0.],[0.,1.]]])


def form(z):
    return np.einsum('...j,jab->...ab',z,BASIS)


def powers(H,G,p,delta,deriv=False):
    L=np.linalg.cholesky(G);C=np.linalg.inv(L)
    K=C[:,None]@H@C[:,None].transpose(0,1,3,2)
    eig,V=np.linalg.eigh(K);assert np.all(eig>0)
    a=1/eig
    b=delta+(a-1)**2/(2*a);scale=np.max(b,axis=(1,2));base=b/scale[:,None,None]
    tot=np.sum(base**p,axis=(1,2))
    value=np.log(scale)+np.log(tot)/p
    if not deriv:return value
    weight=base**(p-1);sh=.5*(a-1/a);g=weight*sh
    U=np.einsum('nsai,kab,nsbj->nskij',V,BASIS,V,optimize=True)
    d=np.einsum('nsj,nskjj->nk',g,U,optimize=True)
    diag=(p-1)*weight*sh**2/b+weight/a
    aa,ab=a[:,:,0],a[:,:,1];da=aa-ab
    cross=np.divide(ab*g[:,:,0]-aa*g[:,:,1],da,out=np.zeros_like(da),where=da!=0)
    # Evaluate divided differences near repeated eigenvalues by the positive
    # scalar Hessian integral, with independently scaled powers at each node.
    close=abs(da)<2e-5*np.maximum(np.maximum(abs(aa-1),abs(ab-1)),np.sqrt(2*delta))
    if close.any():
        ix=np.nonzero(close);ca=aa[ix];cb=ab[ix];su=np.zeros_like(ca);d0=scale[ix[0]]
        nodes,weights=np.polynomial.legendre.leggauss(5)
        for t,w in zip(nodes,weights):
            z=ca+(cb-ca)*(1+t)/2;bb=delta+(z-1)**2/(2*z);ww=(bb/d0)**(p-1)
            su+=w*ww*((p-1)*(.5*(1-1/z**2))**2/bb+1/z**3)/2
        cross[ix]=ca*cb*su
    assert np.min(cross)>-1e-8
    he=np.einsum('nsj,nskjj,nsljj->nkl',diag,U,U,optimize=True)
    he+=2*np.einsum('ns,nsk,nsl->nkl',np.maximum(cross,0),U[:,:,:,0,1],U[:,:,:,0,1],optimize=True)
    return value,d,he,L,eig,V,scale,tot,g


def solve(H,orders=(2,8,32,128),delta=5e-15,start=None,iterations=48):
    # H has axes (material sites, physical clocks, 2, 2).
    G=np.mean(H,axis=1) if start is None else start.copy()
    for p in orders:
        for j in range(iterations):
            cost,d,h,L,*_=powers(H,G,p,delta,True)
            size=np.maximum(np.max(abs(h),axis=(1,2)),1e-100)
            v=-np.linalg.solve(h/size[:,None,None]+2e-12*np.eye(3),(d/size[:,None])[:,:,None])[:,:,0]
            tangent=form(v);width=np.max(abs(np.linalg.eigvalsh(tangent)),axis=1)
            if width.max()<1e-11:break
            tangent*=np.minimum(1.,.4/np.maximum(1e-15,width))[:,None,None]
            good=np.zeros(len(G),dtype=bool);moved=np.zeros(len(G))
            for k in range(18):
                ix=np.flatnonzero(~good)
                if not len(ix):break
                factor=2.**(-k)
                candidate=L[ix]@(I+factor*tangent[ix])@L[ix].transpose(0,2,1)
                new=powers(H[ix],candidate,p,delta)
                pick=np.isfinite(new)&(new<=cost[ix]+2e-15)
                G[ix[pick]]=candidate[pick];moved[ix[pick]]=np.minimum(.4,width[ix[pick]])*factor;good[ix[pick]]=True
            if moved.max()<1e-11:break
    p=orders[-1];value,d,h,L,eig,V,scale,tot,g=powers(H,G,p,delta,True)
    tau=np.max(abs(np.log(eig)),axis=(1,2));raw=np.exp(value)
    # A supporting-plane bound at this numerical G applies to the true
    # Chebyshev minimizer, which lies between exp(+-2*tau)G.
    gradient=form(d);v=np.linalg.eigvalsh(gradient)
    minus=np.maximum(0.,v).sum(axis=1)*(1-np.exp(-2*tau))
    plus=np.maximum(0.,-v).sum(axis=1)*np.expm1(2*tau)
    ratio=1-p*(minus+plus)/(scale*tot)
    floor=np.full(len(tau),0.)
    ok=ratio>0
    xx=np.maximum(0,raw[ok]*(ratio[ok]/(2*H.shape[1]))**(1/p)-delta)
    floor[ok]=2*np.arcsinh(np.sqrt(xx/2))
    # The smooth objective is the logarithmic error implied by the unaveraged
    # trace sum. Its derivative at the exact minimizer is an envelope load.
    xx=np.maximum(raw-delta,0.);smoothed=2*np.arcsinh(np.sqrt(xx/2))
    physical=-g*raw[:,None,None]/np.maximum(1e-300,(np.sqrt(xx*(2+xx))*scale*tot)[:,None,None])
    return G,tau,floor,smoothed,physical,ratio


def fixed_prices(H,G):
    L=np.linalg.inv(np.linalg.cholesky(G))
    out=L[:,None]@H@L[:,None].transpose(0,1,3,2)
    return np.max(abs(np.log(np.linalg.eigvalsh(out))),axis=2)


def matrix_eigenvalues(design,co,world):
    val,_,_,pack=design.evaluate(co,world);V=pack[4]
    return (V*np.exp(val)[:,None,:])@V.transpose(0,2,1)


def relative_scalar(H):
    v=np.log(np.linalg.eigvalsh(H));lo=v.min(axis=(1,2));hi=v.max(axis=(1,2))
    return (hi-lo)/2,(lo+hi)/2


def assert_derivative(H,center,p,delta):
    """Independent central difference of the true minimized physical objective."""
    rng=np.random.default_rng(88291);nm=min(7,len(H));H=H[:nm];center=center[:nm]
    v=rng.normal(size=H.shape);v=(v+v.transpose(0,1,3,2))/2
    _,_,_,_,g,_=solve(H,(p,),delta,center,16)
    L=np.linalg.inv(np.linalg.cholesky(center));K=L[:,None]@H@L[:,None].transpose(0,1,3,2)
    lam,Q=np.linalg.eigh(K);v0=L[:,None]@v@L[:,None].transpose(0,1,3,2)
    dlog=np.einsum('nsaj,nsab,nsbj->nsj',Q,v0,Q,optimize=True)/lam
    grad=np.sum(g*dlog,axis=(1,2));h=3e-7
    pa=solve(H+h*v,(p,),delta,center,20)[3];mi=solve(H-h*v,(p,),delta,center,20)[3]
    err=np.max(abs((pa-mi)/(2*h)-grad));assert err<.004,err
    return err

class PhysicalPowerLoads:
    def __init__(self,grid,cs,worlds,count,p,delta):
        H=np.stack([matrix_eigenvalues(grid,c,w) for c,w in zip(cs,worlds)],axis=1)
        self.p=p;self.delta=delta
        # The implicit target is evaluated on every work point before selecting active loads.
        G,tau,floor,cost,_,ratio=solve(H,tuple(dict.fromkeys(q for q in (2,8,32,p) if q<=p)),delta)
        self.all_statistics=np.array([tau.max(),floor.max(),cost.max(),np.min(ratio)])
        self.station=np.argsort(cost)[-count:];self.value=cost[self.station]
        self.center=G[self.station];self.all_reference=G
        from r940_change_the_centered_spherical_endpoint_and_a_smooth_material_map_by_the_two_complete_physical_gram_eigenvalues import Grid
        g=Grid.__new__(Grid)
        for name in ('n','H','P','Q','xp','x','A','B'):
            setattr(g,name,getattr(grid,name)[self.station].copy())
        old=np.stack((g.A,g.B),axis=2)
        inverse=np.linalg.inv(np.linalg.cholesky(self.center)).transpose(0,2,1)
        normalized=old@inverse
        g.A=normalized[:,:,0];g.B=normalized[:,:,1]
        self.grid=g
        self.input=H[self.station]
    def evaluate(self,cs,worlds,perturbations=None,nm=None,sl=None,ns=None,N=None,times=None):
        from r940_apply_actual_balanced_frame_loads_to_the_parallel_spherical_movie_with_a_common_full_tensor import physical_time_weights
        logs=np.stack([self.grid.evaluate(c,w)[0] for c,w in zip(cs,worlds)],axis=1)
        b=self.delta+2*np.sinh(logs/2)**2;scale=b.max(axis=(1,2));r=b/scale[:,None,None]
        total=np.sum(r**self.p,axis=(1,2));raw=scale*total**(1/self.p)
        xx=np.maximum(raw-self.delta,0);price=2*np.arcsinh(np.sqrt(xx/2))
        if perturbations is None:return price
        loads=(r**(self.p-1))*np.sinh(logs)*(raw/(scale*total*np.sqrt(xx*(2+xx))))[:,None,None]
        D=np.zeros((len(price),N+1))
        for i,(co,sc,t) in enumerate(zip(cs,worlds,times)):
            der=self.grid.design(co,sc,perturbations[i],[],with_map=t>0)[0]
            vals=np.einsum('nk,nkj->nj',loads[:,i],der)
            wt=physical_time_weights(t,len(ns))
            for j,alpha in enumerate(wt):D[:,sl[j]]+=alpha*vals[:,:ns[j]]
            if t>0:
                start=len(perturbations[i]);source=vals[:,start:start+3*nm]
                for j,alpha in enumerate(wt[1:]):D[:,sl[len(ns)+j]]+=alpha*source
        return price,D
