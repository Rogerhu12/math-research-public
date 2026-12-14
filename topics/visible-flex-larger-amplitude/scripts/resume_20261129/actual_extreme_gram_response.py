"""Actual signed generalized metric eigenvalues, searched on each validation phase."""
import numpy as np
import symmetric_tail_dwell_torus as field
import mixed_type_lip_waypoints as control

ORIGINAL_ANGLE=3.1860985495156484
ORIGINAL_LENGTH=(.353287037037037,.5002314814814814)


def eigen(j,b,branches=False):
    A=j[...,1:3,:]
    A0=b[...,1:3,:]
    g=A@A.swapaxes(-1,-2)
    L=np.linalg.cholesky(A0@A0.swapaxes(-1,-2))
    H=np.linalg.solve(L,g)
    H=np.linalg.solve(L,H.swapaxes(-1,-2)).swapaxes(-1,-2)
    H=(H+H.swapaxes(-1,-2))*.5
    if not branches:
        return np.linalg.eigvalsh(H)-1.
    vals,v=np.linalg.eigh(H)
    u=np.linalg.solve(L.swapaxes(-1,-2),v)
    return vals,u


class Selected:
    def __init__(self,w,side,t,sites,z,coefficient,current_jets,initial_jets):
        self.sites=sites
        self.weight=coefficient
        l,self.ri=np.unique([r[0] for r in sites],return_inverse=True)
        q,self.qi=np.unique([r[1] for r in sites],return_inverse=True)
        self.w,self.side,self.t,self.z=w,side,t,z
        self.angles,self.lengths=q,l
        self.cur=self.base=None
        self.j=current_jets
        self.b=initial_jets
        self.mu,self.u=eigen(self.j,self.b,True)
        self.r=self.weight*(self.mu-1.)
        self.gauges=[]
        for a,mu in ((self.j,np.ones_like(self.mu)),(self.b,-self.mu)):
            tangent=np.einsum("sic,sik->skc",a[:,1:3],self.u)
            self.gauges.append(2*self.weight*mu[:,:,None,None]*
                    tangent[:,:,None,:]*self.u.swapaxes(1,2)[:,:,:,None])

    def tiles(self):
        if self.cur is None:
            self.cur=field.Tile(self.w,self.side,self.angles,self.lengths,self.t,None)
            self.base=self.cur if self.t==0 else field.Tile(self.w,self.side,self.angles,self.lengths,0.,None)
            self.cur.words(self.z)
            if self.base is not self.cur:self.base.words(self.z)

    def mat(self,dz):
        self.tiles()
        jc=self.cur.mat(dz)
        jb=jc if self.base is self.cur else self.base.mat(dz)
        return sum(np.einsum("skic,sic->sk",grad,a[self.ri,self.qi,1:3])
                   for grad,a in zip(self.gauges,(jc,jb)))

    def adj(self,force):
        self.tiles()
        total=0
        for tile,c in zip((self.cur,self.base),self.gauges):
            f=np.zeros_like(tile.guide)
            points=np.einsum("sk,skic->sic",force,c)
            np.add.at(f[:,:,1:3,:],(self.ri,self.qi),points)
            total=total+tile.adj(f)
        return total


class ValidationMetric:
    def __init__(self,w,sp):
        self.w=w
        self.sp=sp
        self.times=np.unique(np.r_[np.linspace(0,1,sp["probe_phases"]),
                                    np.linspace(0,1,sp["intervals"]+1),.875])
        x=(np.arange(sp["probe_radial"])+.31)/sp["probe_radial"]
        extra=control.extra_local(w.edge)
        x=np.unique(np.r_[0.,x,extra,1-extra,1.])
        x=x[np.r_[True,np.diff(x)>1.e-10]]
        self.l=[]
        for side in range(2):
            l=control.clock(x if side==0 else 1-x)[0]
            self.l.append(np.unique(np.r_[l[(l>w.edge+1.e-12)&(l<control.L-w.edge-1.e-12)],
                                            ORIGINAL_LENGTH[side]]))
        self.q=np.unique(np.r_[2*np.pi*(np.arange(sp["probe_angles"])+.17)/sp["probe_angles"],
                           .003,.009,.013,w.donor.center,w.donor.center+w.donor.shift,ORIGINAL_ANGLE])
        self.anchors={}
        self.groups=[]
        self.weight=sp["validation_eigen_weight"]/np.sqrt(2*len(self.times)*3)

    def jets(self,side,t,z):
        shell=field.Shell(self.w,side,float(t))
        word=field.Words(self.w,self.q,t).values(z)
        model=field.Model(self.w,side,shell.collar,self.q,word,t)
        return shell.physical(self.l[side],self.q,model=model)

    def prepare(self,z):
        self.groups=[]
        self.rows=[]
        parts=[]
        for side in range(2):
            zero=self.jets(side,0.,z[side])
            for t in self.times:
                j=zero if t==0 else self.jets(side,t,z[side])
                vals=eigen(j,zero)
                if not np.all(np.isfinite(vals)):
                    raise ArithmeticError("nonfinite metric eigenvalue in complete independent-phase search")
                i,k,b=np.unravel_index(np.argmax(abs(vals)),vals.shape)
                site=(float(self.l[side][i]),float(self.q[k]))
                previous=self.anchors.get((side,float(t)),site)
                sites=(site,(ORIGINAL_LENGTH[side],ORIGINAL_ANGLE),previous)
                ls=[np.searchsorted(self.l[side],x[0]) for x in sites]
                qs=[np.searchsorted(self.q,x[1]) for x in sites]
                current=Selected(self.w,side,float(t),sites,z[side],self.weight,j[ls,qs],zero[ls,qs])
                parts.append(current.r.ravel())
                self.groups.append((side,current))
                self.rows.append(dict(side=side,phase=float(t),full_central_sites=int(vals.shape[0]*vals.shape[1]),
                    physical_l=site[0],psi=site[1],signed_branch=float(vals[i,k,b]),both_signed=vals[i,k].tolist(),
                    original_material_site_signed=(current.mu[1]-1.).tolist(),
                    previous_accepted_site=list(previous),previous_accepted_site_signed=(current.mu[2]-1.).tolist(),
                    eigen_gap=float(vals[i,k,1]-vals[i,k,0])))
        return np.concatenate(parts)

    def remember(self):
        self.anchors={(r["side"],r["phase"]):(r["physical_l"],r["psi"]) for r in self.rows}

    def mat(self,dz):
        return np.concatenate([g.mat(dz[side]).ravel() for side,g in self.groups])

    def adj(self,y,dz):
        pos=0
        for side,g in self.groups:
            n=g.r.size
            dz[side]+=g.adj(y[pos:pos+n].reshape(g.r.shape))
            pos+=n
        if pos!=len(y):
            raise ValueError("extra generalized eigenvalue observations")

    def facts(self):
        worst=[max((r for r in self.rows if r["side"]==i),key=lambda r:abs(r["signed_branch"])) for i in range(2)]
        return dict(phase_count=len(self.times),full_central_metric_sites=sum(r["full_central_sites"] for r in self.rows),
                    phases=self.times.tolist(),worst_by_lip=worst,
                    minimum_addressed_eigengap=min(r["eigen_gap"] for r in self.rows),
                    original_at_phase_0p875=[r for r in self.rows if r["phase"]==.875])

    def checks(self,z):
        # A selected pair of actual material sites, including a nonzero phase.
        # This is a derivative of the two selected eigenvalues themselves.
        side,g=max(((s,g) for s,g in self.groups),key=lambda pair:np.max(abs(pair[1].r)))
        shape=z[side].shape
        d=np.sin(.71+.812*np.arange(np.prod(shape))).reshape(shape)/np.sqrt(np.prod(shape))
        f=np.cos(.41+.723*np.arange(g.r.size)).reshape(g.r.shape)
        tangent=g.mat(d)
        adj=float(abs(np.sum(f*tangent)-np.sum(d*g.adj(f))))
        difference=[]
        for h in (2.e-5,1.e-5):
            samples=[]
            for sign in (-1,1):
                trial=z[side]+sign*h*d
                c=g.cur.words(trial)
                b=c if g.base is g.cur else g.base.words(trial)
                samples.append(g.weight*eigen(c[g.ri,g.qi],b[g.ri,g.qi]))
            difference.append(float(np.max(abs((samples[1]-samples[0])/(2*h)-tangent))))
        g.cur.words(z[side])
        if g.base is not g.cur:g.base.words(z[side])
        return dict(side=side,phase=float(g.cur.alpha),maximum_real_secant_disagreements=difference,
                    transpose_contraction_disagreement=adj,eigen_gap_by_site=(g.mu[:,1]-g.mu[:,0]).tolist())


# Material variants supply the physical field and the selected-column type.
def selected_tiles(field, self):
    if self.cur is not None:
        return
    self.cur=field.Tile(self.w,self.side,self.angles,self.lengths,self.t,None)
    self.base=self.cur if self.t==0 else field.Tile(self.w,self.side,self.angles,self.lengths,0.,None)
    self.cur.words(self.z)
    if self.base is not self.cur:
        self.base.words(self.z)


def material_jets(field, self,side,t,z):
    shell=field.Shell(self.w,side,float(t))
    word=field.Words(self.w,self.q,t).values(z)
    model=field.Model(self.w,side,shell.collar,self.q,word,t)
    return shell.physical(self.l[side],self.q,model=model)


def prepare_extreme_gram(Selected, original, self,z):
    self.groups=[]
    self.rows=[]
    parts=[]
    for side in range(2):
        zero=self.jets(side,0.,z[side])
        old_target=(original.ORIGINAL_LENGTH[side],original.ORIGINAL_ANGLE)
        extras=[]
        for row in self.addresses:
            marked=(row["upper_to_lower_arclength"],row["psi"])
            if row["side"]==side and marked!=old_target and marked not in extras:
                extras.append(marked)
        for t in self.times:
            j=zero if t==0 else self.jets(side,t,z[side])
            vals=original.eigen(j,zero)
            if not np.all(np.isfinite(vals)):
                raise ArithmeticError("nonfinite metric eigenvalue in complete actual moving-dwell search")
            i,k,b=np.unravel_index(np.argmax(abs(vals)),vals.shape)
            site=(float(self.l[side][i]),float(self.q[k]))
            previous=self.anchors.get((side,float(t)),site)
            sites=[site,old_target,previous,*extras]
            ls=[np.searchsorted(self.l[side],x[0]) for x in sites]
            qs=[np.searchsorted(self.q,x[1]) for x in sites]
            current=Selected(self.w,side,float(t),sites,z[side],self.weight,j[ls,qs],zero[ls,qs])
            parts.append(current.r.ravel())
            self.groups.append((side,current))
            self.rows.append(dict(side=side,phase=float(t),full_central_sites=int(vals.shape[0]*vals.shape[1]),
                physical_l=site[0],psi=site[1],signed_branch=float(vals[i,k,b]),both_signed=vals[i,k].tolist(),
                original_material_site_signed=(current.mu[1]-1.).tolist(),
                previous_accepted_site=list(previous),previous_accepted_site_signed=(current.mu[2]-1.).tolist(),
                historic_material_sites=extras,historic_material_sites_signed=(current.mu[3:]-1.).tolist(),
                eigen_gap=float(vals[i,k,1]-vals[i,k,0])))
    return np.concatenate(parts)
