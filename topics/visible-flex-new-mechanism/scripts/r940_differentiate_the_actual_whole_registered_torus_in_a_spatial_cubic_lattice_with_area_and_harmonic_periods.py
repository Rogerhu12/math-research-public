"""Periodic primal and adjoint response of one immersed torus to a spatial displacement."""
import numpy as np
from scipy.sparse.linalg import LinearOperator, cg

def geometry(tangent):
    gram = tangent @ tangent.swapaxes(-1, -2)
    jac = np.sqrt(np.linalg.det(gram))
    inv = np.linalg.inv(gram)
    return jac, inv, jac[..., None, None] * inv

class PeriodicForms:
    def __init__(self, tangent):
        self.tangent = np.asarray(tangent)
        self.shape = self.tangent.shape[:2]
        if any(n % 2 == 0 for n in self.shape):
            raise ValueError("Use an odd periodic grid on each circle")
        self.jac, self.inv, self.conductivity = geometry(self.tangent)
        freq = [2*np.pi*np.fft.fftfreq(n, d=1/n) for n in self.shape]
        self.k = np.stack(np.broadcast_arrays(freq[0][:, None], freq[1][None, :]), -1)
        self.lap = (self.k**2).sum(axis=-1)
        self.lap[0, 0] = 1.
        self.forms = []
        self.resid = []
        for fixed in np.eye(2):
            field = self.conductivity @ fixed
            self.forms.append(fixed - self.solve(field))
        self.forms = np.stack(self.forms, axis=-1)
        self.H = np.einsum('...ia,...ij,...jb->...ab', self.forms,
                           self.conductivity, self.forms).mean(axis=(0, 1))
        self.area = self.jac.mean()

    def grad(self, field):
        return np.fft.ifft2(1j*self.k*np.fft.fft2(field)[..., None], axes=(0, 1)).real

    def star(self, field):
        transformed = np.fft.fft2(field, axes=(0, 1))
        return np.fft.ifft2((-1j*self.k*transformed).sum(axis=-1)).real

    def solve(self, flux):
        rhs = self.star(flux)
        def apply(x):
            p = x.reshape(self.shape)
            grad = self.grad(p)
            current = (self.conductivity @ grad[..., None])[..., 0]
            return (self.star(current) + p.mean()).ravel()
        def pre(x):
            return np.fft.ifft2(np.fft.fft2(x.reshape(self.shape))/self.lap).real.ravel()
        size = rhs.size
        op = LinearOperator((size, size), matvec=apply, dtype=float)
        pc = LinearOperator((size, size), matvec=pre, dtype=float)
        x, code = cg(op, rhs.ravel(), M=pc, rtol=2e-12, atol=1e-14, maxiter=1500)
        defect = np.linalg.norm(op@x-rhs.ravel()) / max(1., np.linalg.norm(rhs))
        if code or not np.isfinite(defect) or defect > 1e-10:
            raise RuntimeError(("harmonic solve", code, defect))
        self.resid.append(float(defect))
        return self.grad(x.reshape(self.shape))

    @staticmethod
    def symouter(a, b):
        p = a[..., :, None] * b[..., None, :]
        return (p + p.swapaxes(-1, -2))*.5

    def energy_stress(self, u, v):
        # S:dG is the change of u^T (J G^-1) v at fixed u and v.
        gu = (self.inv@u[..., None])[..., 0]
        gv = (self.inv@v[..., None])[..., 0]
        return self.jac[..., None, None] * (
            .5 * (u*gv).sum(-1)[..., None, None]*self.inv - self.symouter(gu, gv))

    def rows(self, direction):
        e = np.asarray(direction, dtype=float)
        alpha = self.forms@e
        ga = (self.inv@alpha[..., None])[..., 0]
        speed = np.sqrt((alpha*ga).sum(axis=-1))
        if np.min(speed) <= 1e-10:
            raise ArithmeticError("Unresolved harmonic form near a zero")
        energy = float(e@self.H@e)
        mean_length = (self.jac*speed).mean()
        divisor = np.sqrt(self.area*energy)
        affinity = mean_length/divisor
        adjoint = self.solve(self.jac[..., None]*ga/speed[..., None])
        sa = .5*self.jac[..., None, None]*self.inv
        se = self.energy_stress(alpha, alpha)
        sb = (sa*speed[..., None, None]
              -.5*(self.jac/speed)[..., None, None]*self.symouter(ga,ga)
              -self.energy_stress(adjoint, alpha))/divisor
        sb -= .5*affinity*(sa/self.area+se/energy)
        hpairs = [(0,0),(0,1),(1,1)]
        sh = [self.energy_stress(self.forms[...,i],self.forms[...,j]) for i,j in hpairs]
        return np.array([self.area,self.H[0,0],self.H[0,1],self.H[1,1],affinity]),np.stack([sa,*sh,sb])

    def directional(self, stress, dtangent):
        gram_change = self.tangent@dtangent.swapaxes(-1,-2)
        gram_change += gram_change.swapaxes(-1,-2).copy()
        return (stress*gram_change).sum(axis=(-1,-2)).mean(axis=(-1,-2))

def check_true_direction(tangent, d_tangent, direction, steps=(2e-4,1e-4)):
    center = PeriodicForms(tangent)
    value, stress = center.rows(direction)
    prediction = center.directional(stress,d_tangent)
    rows = []
    for h in steps:
        minus = PeriodicForms(tangent-h*d_tangent).rows(direction)[0]
        plus = PeriodicForms(tangent+h*d_tangent).rows(direction)[0]
        fd = (plus-minus)/(2*h)
        rows.append({"h":h,"fd":fd.tolist(),"max_error":float(np.max(np.abs(fd-prediction)))})
    return {"value":value.tolist(),"derivative":prediction.tolist(),"fd":rows,
            "solve_relative_residuals":center.resid}


"""Compact cardinal cubic world displacements, six jets, and the transpose for an integrated shape stress."""
import itertools
import numpy as np

class WorldGrid:
    def __init__(self, origin, spacing, count=9):
        self.origin = np.asarray(origin,dtype=float)
        self.spacing = np.broadcast_to(np.array(spacing,dtype=float),(3,)).copy()
        self.count = int(count)
        if np.any(self.spacing<=0) or self.count<2:
            raise ValueError("positive cubic lattice spacing required")

    @staticmethod
    def basis(t):
        t2=t*t
        b=np.stack([(1-t)**3,3*t**3-6*t2+4,-3*t**3+3*t2+3*t+1,t**3],axis=-1)/6
        f=np.stack([-3*(1-t)**2,9*t2-12*t,-9*t2+6*t+3,3*t2],axis=-1)/6
        q=np.stack([6*(1-t),18*t-12,6-18*t,6*t],axis=-1)/6
        return b,f,q

    def entries(self,x,second=False):
        z=(x-self.origin)/self.spacing
        base=np.floor(z).astype(int)
        b,f,q=self.basis(z-base)
        f=f/self.spacing[:,None]
        q=q/self.spacing[:,None]**2
        for off in itertools.product(range(4),repeat=3):
            idx=base+np.array(off)-1
            valid=((idx>=0)&(idx<self.count)).all(axis=-1)
            if not np.any(valid):
                continue
            idx=np.clip(idx,0,self.count-1)
            key=(idx[...,0]*self.count+idx[...,1])*self.count+idx[...,2]
            u=[b[...,j,off[j]] for j in range(3)]
            du=[f[...,j,off[j]] for j in range(3)]
            val=valid*u[0]*u[1]*u[2]
            grad=np.stack([valid*du[j]*u[(j+1)%3]*u[(j+2)%3] for j in range(3)],axis=-1)
            hess=None
            if second:
                hess=np.empty((*valid.shape,3,3))
                for j in range(3):
                    hess[...,j,j]=valid*q[...,j,off[j]]*u[(j+1)%3]*u[(j+2)%3]
                    for k in range(j):
                        hess[...,j,k]=hess[...,k,j]=valid*du[j]*du[k]*u[3-j-k]
            yield key,val,grad,hess

    def transpose(self,x,tangent,stress):
        # Adjoint to the exact material derivative of F -> F+V(F).
        force=2*(tangent.swapaxes(-1,-2)@stress@tangent)
        out=np.zeros((self.count**3,3))
        count_sites=int(np.prod(x.shape[:-1]))
        for key,_,grad,_ in self.entries(x):
            term=(force@grad[...,None])[...,0]
            np.add.at(out,key.ravel(),term.reshape(-1,3))
        return out/count_sites

    def jets(self,six,control):
        x,tu,tv,xuu,xuv,xvv=six
        c=np.asarray(control).reshape(self.count**3,3)
        out=np.zeros_like(np.asarray(six),dtype=float)
        for idx,w,g,h in self.entries(x,True):
            a=c[idx]
            out[0]+=w[...,None]*a
            out[1]+=(tu*g).sum(-1)[...,None]*a
            out[2]+=(tv*g).sum(-1)[...,None]*a
            for j,left,right in ((3,tu,tu),(4,tu,tv),(5,tv,tv)):
                coef=(six[j]*g).sum(-1)+np.einsum('...i,...ij,...j->...',left,h,right)
                out[j]+=coef[...,None]*a
        return out

    def gram_and_area_response(self,x,tangent,gram_stress,area_stress,area):
        # Tensors for the physical shape rescaled to restore its true area.
        current=tangent@tangent.swapaxes(-1,-2)
        factor=np.einsum('...ij,...ij->...',gram_stress,current).mean()/area
        return self.transpose(x,tangent,gram_stress-factor*area_stress)


def harmonic_controls(field, grid, xyz, tangent, period=(1.,0.)):
    # Physical derivatives at the identical prepared object for all five rows.
    vals, stress=field.rows(period)
    return vals, np.asarray([grid.transpose(xyz,tangent,row) for row in stress])

def contact_coefficients(x,tangent,hessian,radius,side):
    """Differential of signed r*k at a simple top or bottom principal eigenpair."""
    from scipy.linalg import eigh
    cross=np.cross(tangent[0],tangent[1])
    jac=np.linalg.norm(cross)
    n=cross/jac
    gram=tangent@tangent.T
    b=hessian@n
    eig,vec=eigh(b,gram)
    j=1 if side>0 else 0
    v=vec[:,j]
    k=eig[j]
    curvature_vector=np.einsum('i,j,ijc->c',v,v,hessian)
    tangent_coordinates=np.linalg.solve(gram,tangent@curvature_vector)
    tangent_weight=-np.outer(tangent_coordinates,n)-2*k*np.outer(v,v@tangent)
    hessian_weight=v[:,None,None]*v[None,:,None]*n
    return side*radius*tangent_weight,side*radius*hessian_weight,side*k

def ordered_foot_coefficients(p,q,tangent,radius,side):
    """Gradient of side 2r n_p dot (q-p) / |q-p|^2."""
    chord=q-p
    cross=np.cross(tangent[0],tangent[1])
    n=cross/np.linalg.norm(cross)
    norm2=chord@chord
    if norm2<=0:
        raise ValueError("distinct ordered material feet must have distinct images")
    proj=n@chord
    val=side*2*radius*proj/norm2
    dchord=side*2*radius*(n-2*proj*chord/norm2)/norm2
    a=np.linalg.solve(tangent@tangent.T,tangent@chord)
    dtangent=-side*2*radius*np.outer(a,n)/norm2
    return val,-dchord,dchord,dtangent


def spectrum_mode(field, grid, xyz, tangent, reference, sign, tau):
    """Soft maximum on genuine sampled nodes, relative to one held tensor.
    The point-weights are ordinary quadrature, and the reference is not varied.
    """
    l=np.linalg.cholesky(reference)
    li=np.linalg.inv(l)
    gram=tangent@tangent.swapaxes(-1,-2)
    spec,vec=np.linalg.eigh(li@gram@li.swapaxes(-1,-2))
    which=1 if sign>0 else 0
    value=sign*(spec[...,which]-1.)
    raw=np.exp((value-value.max())/tau)
    w=raw/raw.mean()
    v=(li.swapaxes(-1,-2)@vec[...,which,None])[...,0]
    sg=(sign*w)[...,None,None]*v[..., :,None]*v[...,None,:]
    ja=.5*field.jac[...,None,None]*field.inv
    return float(value.max()),grid.gram_and_area_response(xyz,tangent,sg,ja,field.area)

def riesz(rows, smoothing=.2):
    """Positive preconditioner on the complete finite control cube, with zero exterior."""
    from scipy.fft import dstn,idstn
    n=round(rows.shape[-2]**(1./3.))
    if n**3!=rows.shape[-2]:
        raise ValueError("noncubic control net")
    x=rows.reshape(*rows.shape[:-2],n,n,n,3)
    axes=(-4,-3,-2)
    a=2*(1-np.cos(np.pi*np.arange(1,n+1)/(n+1)))
    mult=(1+smoothing*(a[:,None,None]+a[None,:,None]+a[None,None,:]))**-2
    return idstn(dstn(x,axes=axes,type=1,norm="ortho")*mult[...,None],
                 axes=axes,type=1,norm="ortho").reshape(rows.shape)

def linearly_independent_directions(rows,max_count=None):
    row=np.asarray(rows,float)
    a=row.reshape(len(row),-1)
    denom=np.linalg.norm(a,axis=-1)
    keep=denom>1e-14
    if not np.any(keep):
        raise ArithmeticError("no nonzero shape stress")
    scaled=(a[keep]/denom[keep,None]).reshape(-1,*row.shape[1:])
    smooth=riesz(scaled).reshape(len(scaled),-1)
    u,s,vh=np.linalg.svd(smooth,full_matrices=False)
    count=int(np.sum(s>s[0]*1e-8))
    if max_count is not None:
        count=min(count,max_count)
    vectors=vh[:count].reshape(-1,*row.shape[1:])
    return vectors/np.max(np.linalg.norm(vectors,axis=-1),axis=-1)[:,None,None]


"""A matrix-free check on each accepted physical knot before using projected controls."""
def verify_projection(six,reference,origin,spacing,direction=(1.,0.),seed=117):
    x=np.asarray(six[0])
    T=np.stack(six[1:3],axis=-2)
    domain=PeriodicForms(T)
    grid=WorldGrid(origin,spacing)
    generator=np.random.default_rng(seed)
    c=generator.standard_normal((grid.count**3,3))
    c=riesz(c[None])[0]
    c/=np.linalg.norm(c,axis=-1).max()
    jets=grid.jets(six,c)
    dT=np.stack(jets[1:3],axis=-2)
    vals,rows=domain.rows(direction)
    pred=domain.directional(rows,dT)
    push=np.asarray([(grid.transpose(x,T,row)*c).sum() for row in rows])
    result=check_true_direction(T,dT,direction)
    result['transpose_error']=float(np.max(np.abs(push-pred)))
    peaks={}
    for side in (-1,1):
        _,p=spectrum_mode(domain,grid,x,T,reference,side,.01)
        pred=float((p*c).sum())
        test=[]
        for h in (2e-4,1e-4):
            vals=[]
            for sign in (-1,1):
                TT=T+sign*h*dT
                jac,inv,conduct=geometry(TT)
                l=np.linalg.inv(np.linalg.cholesky(reference))
                gg=TT@TT.swapaxes(-1,-2)
                eig=np.linalg.eigvalsh(l@gg@l.swapaxes(-1,-2))*(domain.area/jac.mean())
                score=side*(eig[...,1 if side>0 else 0]-1)
                vmax=score.max()
                vals.append(float(vmax+.01*np.log(np.exp((score-vmax)/.01).mean())))
            test.append((vals[1]-vals[0])/(2*h))
        peaks[str(side)]={'prediction':pred,'fd':test,'absolute_error':abs(test[-1]-pred)}
    result['two_spectrum_rows']=peaks
    return result

def signed_focal_and_foot_tests(six, delta, r, pairs):
    x,T0,T1,H0,H1,H2=np.asarray(six).reshape(6,-1,3)
    dx,dT0,dT1,dH0,dH1,dH2=np.asarray(delta).reshape(6,-1,3)
    T=np.stack((T0,T1),axis=1)
    dT=np.stack((dT0,dT1),axis=1)
    E=np.stack((np.stack((H0,H1),axis=1),np.stack((H1,H2),axis=1)),axis=1)
    dE=np.stack((np.stack((dH0,dH1),axis=1),np.stack((dH1,dH2),axis=1)),axis=1)
    def curv(t,h):
        n=np.cross(t[:,0],t[:,1]);n/=np.linalg.norm(n,axis=-1)[:,None]
        b=np.einsum('pijc,pc->pij',h,n)
        li=np.linalg.inv(np.linalg.cholesky(t@t.swapaxes(-1,-2)))
        return np.linalg.eigvalsh(li@b@li.swapaxes(-1,-2))
    eig=curv(T,E)
    def swing(fn,h):
        return (fn(h)-fn(-h))/(2*h)
    out={}
    for side in (-1,1):
        col=1 if side>0 else 0
        ind=int(np.argmax(side*eig[:,col]))
        u,v,z=contact_coefficients(x[ind],T[ind],E[ind],r,side)
        pred=float((u*dT[ind]).sum()+(v*dE[ind]).sum())
        fn=lambda h:side*r*curv((T+h*dT)[ind:ind+1],(E+h*dE)[ind:ind+1])[0,col]
        out['focal'+str(side)]={'index':ind,'eig_gap':float(eig[ind,1]-eig[ind,0]),'pred':pred,'fd':swing(fn,1e-5)}
        records=[]
        for i,j in pairs:
            val,p,q,t=ordered_foot_coefficients(x[i],x[j],T[i],r,side)
            records.append((val,int(i),int(j),p,q,t))
        if records:
            val,i,j,p,q,t=max(records,key=lambda row:row[0])
            pred=float(p@dx[i]+q@dx[j]+(t*dT[i]).sum())
            fn=lambda h:ordered_foot_coefficients(x[i]+h*dx[i],x[j]+h*dx[j],T[i]+h*dT[i],r,side)[0]
            out['ordered_foot'+str(side)]={'i':i,'j':j,'pred':pred,'fd':swing(fn,1e-5)}
    return out

def extend_cubic_directions(six,reference,origin,spacing,active_pairs,r,step=1e-5):
    """Generate a finite trial subspace at one *actual* knot. All spatial control
    vectors are retained in each row before reduction; amplitude selection is
    deferred to the simultaneous physical path and its fixed target.
    """
    x=np.asarray(six[0]);T=np.stack(six[1:3],axis=-2)
    field=PeriodicForms(T);grid=WorldGrid(origin,spacing)
    values,rows=field.rows((1.,0.))
    controls=[grid.transpose(x,T,row) for row in rows[1:]]
    for side in (-1,1):
        _,c=spectrum_mode(field,grid,x,T,reference,side,.0125)
        controls.append(c)
    E=np.stack((np.stack((six[3],six[4]),axis=-2),np.stack((six[4],six[5]),axis=-2)),axis=-3)
    T=T.reshape(-1,2,3);E=E.reshape(-1,2,2,3);X=x.reshape(-1,3)
    n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=-1)[:,None]
    b=np.einsum('pijc,pc->pij',E,n)
    li=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(-1,-2)))
    eig=np.linalg.eigvalsh(li@b@li.swapaxes(-1,-2))
    area_row=grid.transpose(x,field.tangent,rows[0])
    for side,col in ((-1,0),(1,1)):
        i=int(np.argmax(side*eig[:,col]))
        dt,d2,_=contact_coefficients(X[i],T[i],E[i],r,side)
        # Curvature/radius ratio rises by +1/2 dlogA when the world is renormalized.
        ratio=side*r*eig[i,col]
        c=local_transpose(grid,X[i],T[i],E[i],np.zeros(3),dt,d2)
        c+=ratio/(2*field.area)*area_row
        controls.append(c)
        local=[]
        for i,j in active_pairs:
            val,dp,dq,dt=ordered_foot_coefficients(X[i],X[j],T[i],r,side)
            local.append((val,int(i),int(j),dp,dq,dt))
        if local:
            val,i,j,dp,dq,dt=max(local,key=lambda entry:entry[0])
            c=local_transpose(grid,X[i],T[i],E[i],dp,dt,np.zeros((2,2,3)))
            c+=local_transpose(grid,X[j],T[j],E[j],dq,np.zeros((2,3)),np.zeros((2,2,3)))
            c+=val/(2*field.area)*area_row
            controls.append(c)
    return values,linearly_independent_directions(controls),np.asarray(controls)

def local_transpose(grid,x,tangent,hessian,w0,w1,w2):
    c=np.zeros((grid.count**3,3))
    for idx,v,g,H in grid.entries(np.asarray(x)[None,:],True):
        d=tangent @ g[0]
        d2=hessian @ g[0]+tangent@H[0]@tangent.T
        c[idx[0]]+=v[0]*w0+d@w1+np.einsum('ij,ijc->c',d2,w2)
    return c

def extrema_rows(six,ref,grid,controls,area,cut=24,sides=(-1,1)):
    """Derivatives of true active directions before knot interpolation.
    Nonlinear acceptance evaluates the complete independent array.
    """
    x=np.asarray(six[0]); T=np.stack(six[1:3],axis=-2)
    gram=T@T.swapaxes(-1,-2)
    li=np.linalg.inv(np.linalg.cholesky(ref))
    eig,vec=np.linalg.eigh(li@gram@li.swapaxes(-1,-2))
    vals=[]; signatures=[]; rows=[]; alljets=[]
    J,inv,_=geometry(T)
    for ctrl in controls:
        ds=grid.jets(six,ctrl)
        dT=np.stack(ds[1:3],axis=-2)
        dG=T@dT.swapaxes(-1,-2)
        dG+=dG.swapaxes(-1,-2).copy()
        dlogA=np.einsum('...ij,...ij->...',.5*J[...,None,None]*inv,dG).mean()/area
        alljets.append(dG-dlogA*gram)
    dG=np.asarray(alljets).reshape(len(controls),-1,2,2)
    for side in sides:
        j=1 if side>0 else 0
        scores=side*(eig[...,j]-1.)
        pick=np.argsort(scores.ravel())[-min(cut,scores.size):][::-1]
        v=(li.swapaxes(-1,-2)@vec[...,j,None])[...,0].reshape(-1,2)[pick]
        rows.extend(side*np.einsum('qi,kqij,qj->qk',v,dG[:,pick],v))
        vals.extend(scores.ravel()[pick])
        signatures.extend((side,int(index)) for index in pick)
    return np.asarray(vals),np.asarray(rows),signatures

def area_moments(six,material_directions):
    """Finite quadrature of the time/site-specific area Hessian coefficients.
    Every material_directions[k] is the two-row true derivative of one
    three-dimensional displacement. Rows must use the same registered section.
    """
    e1,e2=np.asarray(six[1]),np.asarray(six[2])
    count=int(np.prod(e1.shape[:-1]))
    old=np.stack((e1,e2),axis=-2).reshape(count,2,3)
    cross=np.cross(old[:,0],old[:,1])
    J=np.linalg.norm(cross,axis=-1)
    normal=cross/J[:,None]
    u=old[:,0]/np.linalg.norm(old[:,0],axis=-1)[:,None]
    unit=np.stack((u,np.cross(normal,u)),axis=1)
    B=np.linalg.inv(old@unit.swapaxes(-1,-2))
    U=np.stack(material_directions).reshape(-1,count,2,3)
    D=B[None]@U
    L=D@unit.swapaxes(-1,-2)
    H=(D@normal[:, :,None])[...,0]
    weights=J/count
    linear=np.einsum('ksii,s->k',L,weights)
    prod=np.einsum('ks,ls,s->kl',L[...,0,0],L[...,1,1],weights)
    prod-=np.einsum('ks,ls,s->kl',L[...,0,1],L[...,1,0],weights)
    tang=.5*(prod+prod.T)
    N=np.einsum('ksi,lsi,s->kl',H,H,weights)
    return J.mean(),linear,tang,N

def price_area_moments(moments,coefficients,q):
    A,lin,L,H=moments
    c=np.asarray(coefficients)
    if not 0<=q<1:
        raise ValueError("need a genuine ambient derivative bound less than one")
    P=A+c@lin+c@L@c
    w=c@H@c
    lower=(1-q)/((1+q)*(1+np.hypot(1,q/(1-q))))
    upper=.5*(1+q)/(1-q)
    return np.array((P+lower*w,P+upper*w))

def normalized_direction_window(eps,Astar,gvalue,world_tangent,world_loads,moments,q):
    """Two sufficient polynomials value + linear@c + c'Hc >= 0.
    world_tangent and each load are evaluated on one identical material direction.
    moments must be integrals for the entire same physical section.
    """
    A,lin,L,H=moments
    upper=.5*(1+q)/(1-q)
    lower=(1-q)/((1+q)*(1+np.hypot(1,q/(1-q))))
    if not 0<=q<1 or not 0<=eps<1 or min(Astar,gvalue)<=0:
        raise ValueError("positive definite target and finite trust window required")
    x=np.asarray(world_tangent)
    Y=np.asarray(world_loads)
    energy=x@x
    change=2*(Y@x)
    quadratic=Y@Y.T
    wlo=(1-eps)*gvalue
    whi=(1+eps)*gvalue
    return [(Astar*energy-wlo*A,Astar*change-wlo*lin,Astar*quadratic-wlo*(L+upper*H)),
            (whi*A-Astar*energy,whi*lin-Astar*change,whi*(L+lower*H)-Astar*quadratic)]

def concave_minorant(poly):
    value,gradient,H=poly
    lam,Q=np.linalg.eigh(.5*(H+H.T))
    neg=lam<0.
    # Sufficient constraint ||factor@c||^2 <= value + gradient@c.
    return value,gradient,np.sqrt(-lam[neg])[:,None]*Q[:,neg].T

def normalized_matrix_windows(eps,Astar,g,T,U,moments,q):
    """Return two LMI inner windows, each exact at zero to first order.
    For (b,d,R), require b + sum(c_k d_k) >= (R (c tensor I))^T(R (c tensor I)).
    This single 2x2 Schur complement handles every tangent direction at the site.
    """
    if not 0<=q<1 or not 0<=eps<1:
        raise ValueError("invalid trust or spectral radius")
    A,lin,L,H=moments
    k=len(lin)
    upper=.5*(1+q)/(1-q)
    lower=(1-q)/((1+q)*(1+np.hypot(1,q/(1-q))))
    G=T@T.T
    mix=U@T.T
    dG=mix+mix.swapaxes(-1,-2)
    flat=np.asarray(U).reshape(2*k,3)
    square=flat@flat.T
    out=[]
    for side,w,area_quad in ((1,1-eps,L+upper*H),(-1,1+eps,L+lower*H)):
        base=side*(Astar*G-w*A*g)
        grad=side*(Astar*dG-w*lin[:,None,None]*g)
        quadratic=side*(Astar*square-w*np.kron(area_quad,g))
        lam,Q=np.linalg.eigh(.5*(quadratic+quadratic.T))
        neg=lam<0.
        factor=np.sqrt(-lam[neg])[:,None]*Q[:,neg].T
        out.append((base,grad,factor.reshape(-1,k,2)))
    return out

def price_matrix_window(window,coefficients):
    b,d,R=window
    c=np.asarray(coefficients)
    r=np.einsum('nki,k->ni',R,c)
    return b+np.einsum('k,kij->ij',c,d)-r.T@r

def direction_bound_from_controls(grid,directions,scales):
    """A single derivative norm bound valid in the entire coefficient box.
    Exterior zeros must be included when differencing the compact spline.
    """
    n=grid.count
    C=np.asarray(directions).reshape(-1,n,n,n,3)
    C=np.pad(C,((0,0),(1,1),(1,1),(1,1),(0,0)))
    h=np.stack([np.linalg.norm(np.diff(C,axis=j+1),axis=-1).max(axis=(1,2,3))/grid.spacing[j]
                for j in range(3)],axis=-1)
    # Apply triangle inequality in each column before the Frobenius bound.
    return float(np.linalg.norm(np.asarray(scales)@h))

def checked_area_bounds(six,increments,coefs,q):
    T=np.stack(six[1:3],axis=-2)
    inc=np.asarray(increments)
    actual=T+np.einsum('k,k...ij->...ij',coefs,inc)
    actual_area=geometry(actual)[0].mean()
    moments=area_moments(six,inc)
    lo,hi=price_area_moments(moments,np.asarray(coefs),q)
    error=max(lo-actual_area,actual_area-hi,0)
    if error>3e-12*actual_area:
        raise ValueError(("area window missed the actual quadrature",lo,actual_area,hi))
    return lo,actual_area,hi
