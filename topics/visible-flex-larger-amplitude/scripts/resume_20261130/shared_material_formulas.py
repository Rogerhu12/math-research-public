"""Shared material formulas, with original caller dependencies passed explicitly."""


def simplex_dual(np, matrix, intercept, preferred, mu, weights, cfg):
    """Frank-Wolfe on a genuine finite simplex; return its actual dual gap."""
    gram = matrix @ matrix.T
    h = intercept + matrix @ preferred
    product = gram @ weights
    gap = np.inf
    used = 0
    for used in range(1, cfg['geometry_dual_iterations'] + 1):
        gradient = mu * product - h
        vertex = int(np.argmin(gradient))
        gap = max(0., float(weights @ gradient - gradient[vertex]))
        if gap <= cfg['geometry_dual_tolerance']:
            break
        denominator = mu * float(gram[vertex, vertex] - 2.*product[vertex] + weights @ product)
        fraction = min(1., gap / max(denominator, 1.e-300))
        weights *= 1. - fraction
        weights[vertex] += fraction
        product = (1. - fraction) * product + fraction * gram[:, vertex]
    # Recompute after the last real update, including an iteration-budget end.
    gradient = mu * (gram @ weights) - h
    gap = max(0., float(weights @ gradient - gradient.min()))
    return weights, gap, used


def direct(Table, np, self, chart, a, u, t):
    av,uv=np.broadcast_arrays(np.asarray(a,float),np.asarray(u,float));sh=av.shape
    tab=Table(self,np.full(av.size,chart,dtype=object),av.ravel(),uv.ravel())
    return tab.field(t,self.at(t)).reshape(sh+(6,3))


def support_lip_mark(np, shape):
    # Preserve the original R1152 marked lip address and every original mesh node.
    # It is a valid material witness, not an asserted support maximizer of the
    # new carrier or of any fitted corrected surface.
    right = 1.
    left = 0.
    s = shape.MAX_SINE
    wanted = s / (np.sqrt(1. - s*s) + s)
    for _ in range(53):
        mid = (left+right)/2.
        if mid**3*(10.+mid*(-15.+6.*mid)) < wanted:
            left = mid
        else:
            right = mid
    return shape.LIP*(left+right)/2.


def mat(np, self, dj):
    vals=[np.einsum('nij,nij->n',h,dj[i]) for i,h,_ in self.group]
    if self.pair is not None:
        i,q,h,g,_=self.pair;vals.append(np.sum(h*dj[i]+g*dj[q],axis=(1,2)))
    if self.volume is not None:vals.append(np.array([np.sum(self.volume[1]*dj[:,0])]))
    return np.concatenate(vals)


def adj(np, self, y):
    out=np.zeros((self.n,6,3));off=0
    for ids,h,values in self.group:
        m=len(values);np.add.at(out,ids,h*y[off:off+m,None,None]);off+=m
    if self.pair is not None:
        i,q,h,g,values=self.pair;m=len(values);w=y[off:off+m,None,None]
        np.add.at(out,i,h*w);np.add.at(out,q,g*w);off+=m
    if self.volume is not None:out[:,0]+=y[off]*self.volume[1]
    return out


def volume_gradient(np, p, tri):
    a,b,c=(p[tri[:,k]] for k in range(3))
    v=float(np.sum(a*np.cross(b,c))/6)
    d=np.zeros_like(p)
    for k,h in enumerate((np.cross(b,c),np.cross(c,a),np.cross(a,b))):
        np.add.at(d,tri[:,k],h/6)
    return v,d


def init(HELD_DIRECTION, Mesh, Table, base, np, timeword, volume_gradient, self, w, cfg):
    self.w=w;self.cfg=cfg;self.mesh=Mesh(cfg['training_radial'],cfg['training_angular'])
    m=self.mesh;self.tab=Table(w,m.labels,m.a,m.u)
    f=self.tab.ref[:,1:3];self.inv=np.linalg.inv(np.linalg.cholesky(f@f.transpose(0,2,1)))
    self.vol,_=volume_gradient(self.tab.ref[:,0],m.faces)
    self.initial_held_support=float(np.max(self.tab.ref[:,0]@HELD_DIRECTION))
    self.ph=np.linspace(0.,1.,cfg['training_phases'])
    self.tau=np.stack([timeword(w.degree,t) for t in self.ph])
    self.raw=np.stack([base(m.labels,m.a,m.u,t) for t in self.ph],axis=2)
    modes=np.linalg.norm(np.asarray(w.keys)[:,:3]*np.array([.5,1.,.25]),axis=1)
    freq=1+modes*modes
    self.reg=np.broadcast_to(cfg['regularization']*(1+np.arange(w.degree+1)[:,None,None])*
                             freq[None,:,None],w.shape)
    self.norm=np.sqrt(len(self.ph))


def apply(np, self, z):
    w=self.w;m=self.mesh
    effective=np.einsum('pd,dkc->kpc',self.tau,z).reshape(len(w.keys),-1)
    return (self.tab.b@effective).reshape(len(m.a),6,len(self.ph),3)


def transpose(np, self, dj):
    eff=(self.tab.b.T@dj.reshape(6*len(self.mesh.a),-1)).reshape(len(self.w.keys),len(self.ph),3)
    return np.einsum('pd,kpc->dkc',self.tau,eff)


def eval(Rows, np, self, z):
    j=self.raw+self.apply(z)
    rows=[Rows(j[:,:,i],self.mesh,self.inv,self.vol,t,self.cfg,self.initial_held_support) for i,t in enumerate(self.ph)]
    vec=np.concatenate([r.val/self.norm for r in rows]+[(self.reg*z).ravel()])
    return rows,vec


def operator(LinearOperator, np, self, rows, length):
    ends=np.r_[0,np.cumsum([len(r.val) for r in rows])]
    nw=self.w.z.size
    def mat(x):
        x=x.reshape(self.w.shape);delta=self.apply(x)
        return np.concatenate([r.mat(delta[:,:,i])/self.norm for i,r in enumerate(rows)]+[(self.reg*x).ravel()])
    def adj(y):
        dj=np.stack([r.adj(y[ends[i]:ends[i+1]])/self.norm for i,r in enumerate(rows)],axis=2)
        return (self.transpose(dj)+self.reg*y[ends[-1]:].reshape(self.w.shape)).ravel()
    return LinearOperator((length,nw),matvec=mat,rmatvec=adj,dtype=float)


def signed_ball_queries(np, tree, p, n, radius):
    """Nearest distinct material point for each signed ball, no pair subsampling."""
    count=len(p);origin=np.tile(np.arange(count),2)
    signs=np.r_[np.ones(count),-np.ones(count)]
    centres=p[origin]+(radius*signs)[:,None]*n[origin]
    distances,near=tree.query(centres,k=2)
    take=np.where(near[:,0]!=origin,0,1)
    target=near[np.arange(2*count),take]
    distances=distances[np.arange(2*count),take]
    at=int(np.argmin(distances))
    return dict(origin=origin,target=target,signs=signs,distances=distances,
                minimum=float(distances[at]),worst=at)
