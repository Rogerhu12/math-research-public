"""Analytic actual-Cartesian Gauss--Newton variations, including the shared two-height gate."""
import numpy as np
from scipy.sparse.linalg import LinearOperator,lsmr
from r1028_registered_two_height_annulus import A,B,GATE,LOG,TAU,rot_y,physical_breaks,end_chord

dot=lambda a,b:np.einsum("...i,...i->...",a,b)
outer=lambda a,b:np.einsum("...i,...j->...ij",a,b)


def physical(j):
    x,y,xx,xy,yy=(j[...,i,:] for i in range(1,6))
    normal=np.cross(x,y);area=np.linalg.norm(normal,axis=-1)
    if not np.all(np.isfinite(area)) or np.min(area)<=1e-9:
        raise ArithmeticError("actual Cartesian immersion lost rank")
    n=normal/area[...,None]
    e,f,g=dot(x,x),dot(x,y),dot(y,y)
    gi=np.empty(e.shape+(2,2))
    gi[...,0,0]=g/area**2;gi[...,0,1]=gi[...,1,0]=-f/area**2;gi[...,1,1]=e/area**2
    l,m,w=dot(n,xx),dot(n,xy),dot(n,yy)
    # Columns of J orthonormalize the two actual material tangent vectors.
    J=np.zeros_like(gi)
    J[...,0,0]=1/np.sqrt(e);J[...,0,1]=-f/(np.sqrt(e)*area);J[...,1,1]=np.sqrt(e)/area
    II=np.empty_like(J);II[...,0,0]=l;II[...,0,1]=II[...,1,0]=m;II[...,1,1]=w
    k,V=np.linalg.eigh(J.swapaxes(-1,-2)@II@J)
    return n,area,gi,np.stack((e,f,g),axis=-1),k,J@V


def relop(gram,g0):
    e,f,g=np.moveaxis(g0,-1,0)
    a,b,c=np.moveaxis(gram-g0,-1,0)
    det=e*g-f*f
    if np.min(det)<=1e-16:raise ArithmeticError("singular true initial Gram")
    tr=(a*g+c*e-2*b*f)/det
    gap=np.sqrt(np.maximum(0.,tr*tr-4*(a*c-b*b)/det))
    return .5*(abs(tr)+gap)


class Model:
    def __init__(self,d,tile,z,reg):
        self.d=d;self.t=tile;self.z=z;self.reg=reg
        j=tile.jets(z);self.j=j;self.n,self.area,gi,self.gram,self.k,C=physical(j)
        self.p,self.pr,E=tile.profile(z)
        r=tile.r[:,None];self.E=E[:,None];self.r=r
        self.sc=np.stack(np.broadcast_arrays(1/self.E,np.sqrt(2)/(r*np.sqrt(self.E)),1/r**2),axis=-1)
        self.G=self.gram*self.sc-np.array([1.,0.,1.])
        self.qn=len(tile.q);self.shift=max(1,self.qn//3)
        # Real worst cells receive additional weight at each accepted state;
        # the candidate merits below use the same unweighted physical objectives.
        op=relop(self.gram,np.stack(np.broadcast_arrays(self.E+0*self.gram[...,0],0*self.gram[...,1],r*r+0*self.gram[...,2]),axis=-1))
        base=np.percentile(op,75)+.025
        self.w=np.clip(1+.75*op/base,1.,4.)[...,None]
        self.ww=1/np.sqrt(len(tile.r)*len(tile.q))
        self.rot=float(d.spec["incidence"])
        self.costk=float(d.spec["curvature"])
        self.mask=(abs(self.k)>2.65)
        self.boundk=2.65
        # Gradient of each true principal curvature against all Cartesian jets.
        self.kgrad=np.zeros(self.k.shape+(6,3))
        xr=j[...,1,:];xs=j[...,2,:]
        for i in range(2):
            vr=C[...,0,i];vs=C[...,1,i]
            v=vr[...,None]*xr+vs[...,None]*xs
            h=vr[...,None]**2*j[...,3,:]+(2*vr*vs)[...,None]*j[...,4,:]+vs[...,None]**2*j[...,5,:]
            proj=np.stack((dot(h,xr),dot(h,xs)),axis=-1)
            hh=np.einsum("...ij,...j->...i",gi,proj)
            self.kgrad[...,i,1,:]=-hh[...,0,None]*self.n-2*(self.k[...,i]*vr)[...,None]*v
            self.kgrad[...,i,2,:]=-hh[...,1,None]*self.n-2*(self.k[...,i]*vs)[...,None]*v
            for col,factor in ((3,vr*vr),(4,2*vr*vs),(5,vs*vs)):
                self.kgrad[...,i,col,:]=factor[...,None]*self.n
        # Independent native height equations on the two full physical domains.
        # At their common radial node include BOTH axes, never a reflected half-angle.
        self.height_weight=(.095,.12,.16)[list(("flux-gate","balanced-disk","normal-budget")).index(d.family)]
        self.hres=np.zeros(self.gram.shape[:-1]+(2,))
        self.hgrad=np.zeros(self.hres.shape+(6,3))
        self.hwv=np.zeros_like(self.hres);self.hwvr=np.zeros_like(self.hres)
        self.incidence=[];self.dE=2*self.p**2
        ar=(self.p*self.pr/E)[:,None];K=ar/(r*self.E);W=self.E*r*r
        for i,(axis,gate) in enumerate(((rot_y(d.theta)[:,2],tile.r<=GATE*(1+1e-14)),
                                         (np.array([0.,0.,1.]),tile.r>=GATE*(1-1e-14)))):
            h=j@axis;hr,hs,hrr,hrs,hss=(h[...,ii] for ii in (1,2,3,4,5))
            u=hrr-ar*hr;v=hrs-hs/r;y=hss+r*hr/self.E
            inc=1-hr**2/self.E-hs**2/r**2
            DD=(u*y-v*v)/W
            mask=gate[:,None]
            self.hres[...,i]=mask*(DD-K*inc)
            grad=(0*u,(-ar*y+r*u/self.E)/W+2*K*hr/self.E,2*v/(r*W)+2*K*hs/r**2,
                  y/W,-2*v/W,u/W)
            for col,scalar in enumerate(grad):
                self.hgrad[...,i,col,:]=(mask*scalar)[...,None]*axis
            ca=-hr*y/W-inc/(r*self.E)
            ce=-DD/self.E-u*r*hr/(W*self.E**2)+K*inc/self.E-K*hr**2/self.E**2
            self.hwv[...,i]=mask*(self.dE[:,None]*ce+2*self.p[:,None]*self.pr[:,None]*ca/self.E**2)
            self.hwvr[...,i]=mask*self.p[:,None]**2*ca/self.E
            self.incidence.append(float(np.min(inc[gate])))
        if hasattr(d,"frozen_metric"):
            self.dE*=0.;self.hwv*=0.;self.hwvr*=0.
        self.chord=end_chord(d.theta)
        delta=np.diff(tile.r)
        self.lw=np.r_[delta,0.]/2+np.r_[0.,delta]/2
        speed=np.sqrt(self.gram[...,0])
        self.L=self.lw@speed
        self.LE=float(self.lw@np.sqrt(self.E[:,0]))
        self.lgain=5./(self.chord*np.sqrt(len(tile.q)))
        self.egain=5./self.chord
        self.lcost=self.lgain*np.minimum(self.L-self.chord,0.)
        self.ecost=self.egain*min(self.LE-self.chord,0.)
        self.lgrad=self.lw[:,None,None]*j[...,1,:]/speed[...,None]
        self.egrad=self.lw/(2*np.sqrt(self.E[:,0]))
        self.ref_transform=None;self.fixed_block=None
        if hasattr(d,"frozen_metric"):
            # Every fixed-input correction also minimizes actual rotated Gram
            # against the unmodified ORIGINAL Cartesian F0, in its own unit frame.
            if not hasattr(tile,"original_gram"):
                od,oz=d.frozen_metric
                tile.original_gram=physical(od.tile(tile.r,tile.q).jets(oz))[3]
            gr=tile.original_gram;e,f,g=np.moveaxis(gr,-1,0)
            root=np.sqrt(e*g-f*f)
            a=1/np.sqrt(e);b=-f/(np.sqrt(e)*root);c=np.sqrt(e)/root
            zero=0*a
            T=np.stack((np.stack((a*a,zero,zero),axis=-1),
                np.stack((np.sqrt(2)*a*b,np.sqrt(2)*a*c,zero),axis=-1),
                np.stack((b*b,2*b*c,c*c),axis=-1)),axis=-2)
            self.ref_transform=T/self.sc[...,None,:]
            self.refshifts=(0,self.shift,(2*self.shift)%self.qn)
            self.fixed_block=np.stack([np.einsum("...ij,...j->...i",T,np.roll(self.gram,sh,axis=1)-gr)
                                       for sh in self.refshifts])
        self.shape=tuple(self.G.shape)
        self.N=int(np.prod(self.shape));self.Nk=int(self.k.size);self.Nh=int(self.hres.size)

    def blocks(self):
        g=self.G;shift=self.shift
        main=(self.ww*self.w*g,self.ww*self.rot*(g-g.mean(axis=1,keepdims=True)),
                self.ww*.65*(g-np.roll(g,shift,axis=1)),self.ww*self.costk*np.sign(self.k)*np.maximum(0.,abs(self.k)-self.boundk),
                self.ww*self.height_weight*self.hres,self.reg*self.z)
        if self.fixed_block is not None:main+=(self.ww*self.fixed_block/np.sqrt(3),)
        return main+(self.lcost,np.array([self.ecost]))

    def vector(self):
        return np.concatenate([x.ravel() for x in self.blocks()])

    def mat(self,dz):
        dj=self.t.linear(dz);x,y=self.j[...,1,:],self.j[...,2,:]
        dx,dy=dj[...,1,:],dj[...,2,:]
        dg=np.stack((2*dot(x,dx),dot(y,dx)+dot(x,dy),2*dot(y,dy)),axis=-1)*self.sc
        _,dr=self.d.split(dz);de=self.dE*(self.t.rad[0]@dr)
        dg[...,0]-=(self.G[...,0]+1)*(de[:,None]/self.E)
        dg[...,1]-=.5*self.G[...,1]*(de[:,None]/self.E)
        dk=np.einsum("...kjv,...jv->...k",self.kgrad,dj,optimize=True)
        dh=np.einsum("...kjv,...jv->...k",self.hgrad,dj,optimize=True)
        dh+=self.hwv*(self.t.rad[0]@dr)[:,None,None]+self.hwvr*(self.t.rad[1]@dr)[:,None,None]
        main=(self.ww*self.w*dg,
            self.ww*self.rot*(dg-dg.mean(axis=1,keepdims=True)),
            self.ww*.65*(dg-np.roll(dg,self.shift,axis=1)),self.ww*self.costk*self.mask*dk,self.ww*self.height_weight*dh,self.reg*dz)
        if self.ref_transform is not None:
            rr=[np.einsum("...ij,...j->...i",self.ref_transform,np.roll(dg,sh,axis=1)) for sh in self.refshifts]
            main+=(self.ww*np.stack(rr)/np.sqrt(3),)
        dl=np.einsum("...v,...v->...",self.lgrad,dx).sum(axis=0)
        main+=(self.lgain*(self.L<self.chord)*dl,np.array([self.egain*(self.LE<self.chord)*(self.egrad@de)]))
        return np.concatenate([v.ravel() for v in main])

    def adj(self,v):
        n=self.N;nk=self.Nk
        a,b,c=(v[k*n:(k+1)*n].reshape(self.shape) for k in range(3))
        dk=self.ww*self.costk*self.mask*v[3*n:3*n+nk].reshape(self.k.shape)
        nh=self.Nh;dh=self.ww*self.height_weight*v[3*n+nk:3*n+nk+nh].reshape(self.hres.shape)
        h=self.ww*(self.w*a+self.rot*(b-b.mean(axis=1,keepdims=True))+.65*(c-np.roll(c,-self.shift,axis=1)))
        offset=3*n+nk+nh
        left=offset+self.d.sz
        if self.ref_transform is not None:
            extra=v[left:left+self.fixed_block.size].reshape(self.fixed_block.shape)
            left+=self.fixed_block.size
            for adjrow,sh in zip(extra,self.refshifts):
                h+=self.ww*np.roll(np.einsum("...ij,...i->...j",self.ref_transform,adjrow),-sh,axis=1)/np.sqrt(3)
        radial=-np.sum(h[...,0]*(self.G[...,0]+1)+.5*h[...,1]*self.G[...,1],axis=1)*self.dE/self.E[:,0]
        hg=h*self.sc
        dj=np.einsum("...k,...kjv->...jv",dk,self.kgrad,optimize=True)
        dj+=np.einsum("...k,...kjv->...jv",dh,self.hgrad,optimize=True)
        x,y=self.j[...,1,:],self.j[...,2,:]
        dj[...,1,:]+=2*hg[...,0,None]*x+hg[...,1,None]*y
        dj[...,2,:]+=2*hg[...,2,None]*y+hg[...,1,None]*x
        dj[...,1,:]+=self.lgrad*(self.lgain*(self.L<self.chord)*v[left:-1])[None,:,None]
        radial+=self.egrad*self.dE*(self.egain*(self.LE<self.chord)*v[-1])
        ans=self.t.adjoint(dj)
        ans[self.d.nshape:]+=self.t.rad[0].T@radial
        ans[self.d.nshape:]+=self.t.rad[0].T@np.sum(self.hwv*dh,axis=(1,2))+self.t.rad[1].T@np.sum(self.hwvr*dh,axis=(1,2))
        return ans+self.reg*v[offset:offset+self.d.sz]

    def objective(self):
        g=self.G
        delta=g-np.roll(g,self.shift,axis=1)
        fixed_cost=0. if self.fixed_block is None else float(np.mean(self.fixed_block**2)+.12*np.max(abs(self.fixed_block))**2)
        return float(fixed_cost+self.lcost@self.lcost+self.ecost**2+np.mean(g*g)+self.rot**2*np.mean((g-g.mean(axis=1,keepdims=True))**2)+.65**2*np.mean(delta*delta)
                     +self.costk**2*np.mean(np.maximum(abs(self.k)-self.boundk,0.)**2)
                     +self.height_weight**2*np.mean(self.hres**2)+.12*np.max(np.abs(g))**2+float(np.sum((self.reg*self.z)**2))/3)


def train(d,z,level,seed,settings,cfg=None):
    cfg=settings["levels"][level] if cfg is None else cfg
    r=A*np.exp(LOG*np.unique(np.r_[np.linspace(0,1,cfg["training_radial"]),d.knots,d.spec["ramp"],1-d.spec["ramp"]]))
    r=np.unique(np.r_[r,physical_breaks()])
    q=np.arange(cfg["training_angular"])*TAU/cfg["training_angular"]
    t=d.tile(r,q);rng=np.random.default_rng(seed)
    reg_shape=np.broadcast_to((1+d.freq**2)[None,None,:]**.55,d.active.shape)
    reg=np.r_[reg_shape[d.active]*settings["shape_regularization"]/np.sqrt(d.nshape),
                np.full(len(d.keep),settings["profile_regularization"]/np.sqrt(len(d.keep)))]
    z=np.array(z,copy=True)
    if level==0 and not hasattr(d,"frozen_metric"):
        jitter=rng.normal(size=d.active.shape)*settings["starting_word_amplitude"]/(1+d.freq[None,None,:]**2)
        z+=d.pack(jitter,np.zeros(len(d.keep)))
    history=[];tr=cfg["trust_radius"];damp=cfg["damping"]
    for iteration in range(cfg["iterations"]):
        m=Model(d,t,z,reg);f=m.vector()
        free=d.nshape if hasattr(d,"frozen_metric") else d.sz
        expand=lambda v:np.r_[v,np.zeros(d.sz-free)]
        lin=LinearOperator((len(f),free),matvec=lambda v:m.mat(expand(v)),rmatvec=lambda v:m.adj(v)[:free],dtype=float)
        result=lsmr(lin,-f,damp=damp,atol=2e-6,btol=2e-6,maxiter=cfg["krylov"])
        direction=expand(result[0])
        norm=np.max(abs(direction[:d.nshape]),initial=0.)/tr
        norm=max(1.,norm,np.max(abs(direction[d.nshape:]),initial=0.)/.55)
        direction/=norm
        initial=m.objective();best=initial;candidate=None;scale=0.;fail=[]
        for a in (1.,.5,.25,.125,.0625):
            trial=z+a*direction
            try:
                cost=Model(d,t,trial,reg).objective()
            except (ArithmeticError,ValueError,OverflowError,np.linalg.LinAlgError) as exc:
                fail.append([a,type(exc).__name__,str(exc)]);continue
            if cost<best:
                candidate=trial;best=cost;scale=a
        history.append(dict(iteration=iteration,cost=initial,accepted_cost=best,line=scale,krylov_stop=int(result[1]),
               krylov_steps=int(result[2]),damping=damp,trust=tr,maximum_design_entry=float(np.max(abs(m.G))),
               true_maximum_principal=float(np.max(abs(m.k))),height_peaks=np.max(abs(m.hres),axis=(0,1)).tolist(),minimum_incidence=m.incidence,required_chord=m.chord,minimum_F0_meridian=float(np.min(m.L)),design_meridian=m.LE,trial_errors=fail))
        if candidate is None:
            damp=min(2.,2.1*damp);tr*=.7
        else:
            z=candidate;damp=max(.0004,.85*damp);tr=min(cfg["trust_radius"],tr*1.2)
    return z,history
