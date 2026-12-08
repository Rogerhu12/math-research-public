"""Physical, reflection-equivariant world test fields on the entire measured Green annulus."""
from itertools import product
import numpy as np
from scipy.spatial import cKDTree
from broad_profile import H, R, const, mul, lift, smooth
from all_soft_release import A,C
from scipy.linalg import eigh
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from true_two_ends import screen,wall_screen

def gate(W,L):
    n=len(W);x,y,z=W[:,:,0],W[:,:,1],W[:,:,2]
    ay=y*np.sign(y[:,:1])
    b=(ay-const(H,n))/.6
    wall=lift(b,*smooth(b[:,0]))
    near=np.hypot(x[:,0],z[:,0])<.80
    pole=const(1.,n)
    if np.any(near):
        w=x[near]+1j*z[near];a=w.copy()
        for _ in range(12):
            t=np.conj(a);a=w+C*mul(mul(t,t),t)
        e=ay[near]-const(H+L+.03+R-.003,len(a))-A*(mul(a.real,a.real)-mul(a.imag,a.imag))
        ee=e[:,0]/.7;ex=np.exp(-ee**2)
        hg=lift(e,-np.expm1(-ee**2),2*ee*ex/.7,2*(1-2*ee**2)*ex/.49)
        r2=mul(a.real,a.real)+mul(a.imag,a.imag)
        radial=const(0.,len(a));active=r2[:,0]>.07**2
        if np.any(active):
            p=r2[active];rad=np.sqrt(p[:,0]);r=lift(p,rad,.5/rad,-.25/rad**3)
            rr=(r-const(.07,len(r)))/.63
            radial[active]=lift(rr,*smooth(rr[:,0]))
        pole[near]=radial+mul(const(1.,len(a))-radial,hg)
    return mul(wall,pole)


class OrbitFields:
    def __init__(self, centers, radii, components):
        self.centers=np.asarray(centers,float)
        self.radii=np.asarray(radii,float)
        self.components=np.asarray(components,int)
        if self.centers.shape!=(len(self.radii),3) or len(self.components)!=len(self.radii):
            raise ValueError("inconsistent orbit field list")
        self.signs=np.asarray(list(product((-1.,1.),repeat=3)))
        self.orbits=[]
        for c,ax in zip(self.centers,self.components):
            allc,inv=np.unique(self.signs*c,axis=0,return_inverse=True)
            signed=np.bincount(inv,weights=self.signs[:,ax])/np.bincount(inv)
            self.orbits.append([(p,weight) for p,weight in zip(allc,signed) if weight])

    @classmethod
    def cover(cls, z, center_count=60):
        X=np.abs(z['V'])
        # A physical absolute-coordinate net is shared by both independent meshes.
        unique=np.unique(np.rint(X[::7]/.04).astype(np.int64),axis=0)*.04
        candidates=unique[unique[:,1]>H+.01]
        ids=[int(np.argmax(candidates[:,1]))];d2=np.full(len(candidates),np.inf)
        for _ in range(min(center_count,len(candidates))-1):
            d2=np.minimum(d2,np.sum((candidates-candidates[ids[-1]])**2,axis=1))
            ids.append(int(np.argmax(d2)))
        rows=[(c,r,ax) for c in candidates[ids] for r in (.54,1.05,1.80)
              for ax in range(3) if c[ax]>.012]
        height=float(z['L'])+H+.03+R-.003
        # The formerly held .07--.08 part and its adjoining cap are physically open.
        # Center and support use physical coordinates; the analytic gate fixes the true cut.
        for rho in (.075,.12,.26,.48):
            for theta in (np.pi/12,np.pi/4,5*np.pi/12):
                re,im=rho*np.cos(theta),rho*np.sin(theta)
                zeta=re+1j*im;w=zeta-C*np.conj(zeta)**3
                c=np.array([w.real,height+A*(re*re-im*im),w.imag])
                rows.extend((c,r,ax) for r in (.19,.46) for ax in range(3))
        return cls(*zip(*rows))

    def subset(self,ids):
        return OrbitFields(self.centers[ids],self.radii[ids],self.components[ids])

    def value_sparse(self, V, tree, j):
        r=self.radii[j];pieces=[]
        for center,weight in self.orbits[j]:
            ids=np.asarray(tree.query_ball_point(center,r),int)
            if len(ids):
                d=V[ids]-center;x=np.maximum(0.,1.-np.einsum('ij,ij->i',d,d)/r**2)
                pieces.append((ids,weight*x**6))
        return pieces

    def work(self,z,world_loads):
        V=z['V'];tree=cKDTree(V);sh=gate(z['W6'],float(z['L']))[:,0]
        work=np.zeros((len(world_loads),len(self.radii)))
        for j,ax in enumerate(self.components):
            for ids,val in self.value_sparse(V,tree,j):
                for k,G in enumerate(world_loads):work[k,j]+=np.dot(G[ids,ax],val*sh[ids])
        return work

    def material_field(self,W,shield,tree,j):
        v=W[:,0];r=self.radii[j];result=np.zeros((len(W),6))
        for center,weight in self.orbits[j]:
            ids=np.asarray(tree.query_ball_point(center,r),int)
            if not len(ids): continue
            X=W[ids];diff=X[:,0]-center
            u=1.-np.einsum('ij,ij->i',diff,diff)/r**2
            t=np.maximum(0.,u);grad=-12.*(t**5/r**2)[:,None]*diff
            E=X[:,1:3];tang=np.einsum('nij,nj->ni',E,diff)
            jet=np.einsum('nid,nd->ni',X,grad);jet[:,0]=t**6
            for k,(i,l) in enumerate(((0,0),(0,1),(1,1)),3):
                jet[:,k]+=120*t**4*tang[:,i]*tang[:,l]/r**4-12*t**5*np.sum(E[:,i]*E[:,l],axis=1)/r**2
            result[ids]+=weight*mul(shield[ids],jet)
        return result

    def fields(self,W,L):
        sh=gate(W,L);tree=cKDTree(W[:,0])
        return np.stack([self.material_field(W,sh,tree,j) for j in range(len(self.radii))],axis=2)

    def move(self,W,L,coefs):
        D=np.zeros_like(W);sh=gate(W,L);tree=cKDTree(W[:,0])
        for j in np.flatnonzero(coefs):
            D[:,:,self.components[j]]+=coefs[j]*self.material_field(W,sh,tree,j)
        return D

    def vertex_callback(self,z):
        tree=cKDTree(z['V']);sh=gate(z['W6'],float(z['L']))[:,0]
        def callback(j):
            value=np.zeros(len(z['V']))
            for ids,val in self.value_sparse(z['V'],tree,j):value[ids]+=val*sh[ids]
            return int(self.components[j]),value
        return callback

def geometry_rows(z, N, ids, bank, radius_work, diameter, ray, floor):
    W = z['W6'][ids]
    n = N[ids]
    jets = bank.fields(W, float(z['L']))
    X, E, second = W[:, 0], W[:, 1:3], W[:, 3:6]
    g = E @ E.transpose(0, 2, 1)
    l, m, k = np.einsum('nij,nj->ni', second, n).T
    B = np.empty_like(g)
    B[:, 0, 0], B[:, 0, 1], B[:, 1, 0], B[:, 1, 1] = l, m, m, k
    vals = np.empty((len(ids), 2))
    vectors = np.empty_like(g)
    for i in range(len(ids)):
        vals[i], vectors[i] = eigh(B[i], g[i], check_finite=False)
    dphi = jets[:, 1:3]
    scalar_rows, budgets = [], []
    for j in range(2):
        v = vectors[:, :, j]
        vv = np.stack((v[:, 0]**2, 2*v[:, 0]*v[:, 1], v[:, 1]**2), axis=1)
        unit = np.einsum('ni,nij->nj', v, E)
        acceleration = np.einsum('ni,nij->nj', vv, second)
        conn = np.einsum('nij,nj->ni', E, acceleration)
        christoffel = np.linalg.solve(g, conn[..., None])[..., 0]
        hess = np.einsum('ni,nij->nj', vv, jets[:, 3:6])
        hess -= np.einsum('ni,nij->nj', christoffel, dphi)
        derivative = (n[:, bank.components] * hess -
                      2 * vals[:, j, None] * unit[:, bank.components] * np.einsum('ni,nij->nj', v, dphi))
        for sign in (-1, 1):
            scalar_rows.append(sign * derivative)
            budgets.append(1 / radius_work - sign * vals[:, j])
    w = (X - 2 * radius_work * n) * ray
    tangent = np.linalg.solve(g, np.einsum('nij,nj->ni', E, w)[..., None])[..., 0]
    dp = n[:, bank.components] * (ray[bank.components] * jets[:, 0] - np.einsum('ni,nij->nj', tangent, dphi))
    support = ((X - radius_work * n) * n) @ ray
    scalar_rows.append(-dp)
    budgets.append(support - floor)
    radius = np.linalg.norm(X, axis=1)
    scalar_rows.append(2 * X[:, bank.components] / radius[:, None] * jets[:, 0])
    budgets.append(diameter - 2 * radius)
    return np.vstack(scalar_rows), np.concatenate(budgets)


def residual_quadratics(z, bank):
    indices=np.arange(len(bank.radii))
    vertex_field=bank.vertex_callback(z)
    V,F,u,psi=z['V'],z['F'],z['u'],z['psi']
    n=len(z['s']);hhat=2*np.pi*H/((z['s'][1]-z['s'][0])*n)
    X=V[F]
    a=X[:,1]-X[:,0];b=X[:,2]-X[:,0]
    normal=np.cross(a,b)
    da=np.linalg.norm(normal,axis=1);area=da/2
    B=np.stack((np.cross(a-b,normal),np.cross(b,normal),np.cross(normal,a)),axis=1)/da[:,None,None]**2
    uface=u[F]-u[F][:,:1]
    wface=psi[F]-psi[F][:,:1]
    P=np.einsum('nij,ni->nj',B,uface)
    Q=np.einsum('nij,ni->nj',B,wface)
    h=np.linalg.norm(P,axis=1)
    if np.min(h)<=1e-12:raise ArithmeticError('zero discrete potential gradient')
    wedge=(np.roll(uface,1,axis=1)-np.roll(uface,-1,axis=1))/2
    base=(area[:,None,None]*(B@B.swapaxes(1,2))).ravel()
    rr=np.repeat(F,3,axis=1).ravel();cc=np.tile(F,(1,3)).ravel()
    Kfree=coo_matrix((base,(rr,cc)),shape=(len(V),len(V))).tocsc()
    free=np.arange(n,len(V)-n)
    Dir=Kfree[free][:,free].tocsc()
    edge=np.arange(len(V)-n,len(V));belt=np.arange(n)
    TD=screen(n)[0];TW=wall_screen(n,hhat)[0]
    rc=np.r_[np.repeat(edge,n),np.repeat(belt,n)];dc=np.r_[np.tile(edge,n),np.tile(belt,n)]
    K=Kfree+coo_matrix((np.r_[TD.ravel(),TW.ravel()],(rc,dc)),shape=Kfree.shape).tocsc()
    del rc,dc,rr,cc,base,Kfree,X,a,b,normal
    harmonic=splu(K);del K
    # One scalar factor is shared by all components and subdirections.
    count=len(indices);source=np.empty((len(free),count))
    ends=np.empty((2*n,count))
    maxres=0.
    def assemble(loc):
        return np.bincount(F.ravel(),weights=loc.ravel(),minlength=len(V))
    for k,idx in enumerate(indices):
        component,values=vertex_field(int(idx))
        sv=values[F]
        grad=np.einsum('nij,ni->nj',B,sv-sv[:,:1])
        div=grad[:,component]
        def dk(grad_field):
            dot=np.sum(grad*grad_field,axis=1)
            amp=div[:,None]*grad_field-grad*grad_field[:,component,None]
            amp[:,component]-=dot
            return assemble(area[:,None]*np.einsum('nij,nj->ni',B,amp))
        rhs=-dk(P)
        du=harmonic.solve(rhs)
        ends[:n,k]=du[edge]-np.mean(du[edge]);ends[n:,k]=du[belt]-np.mean(du[belt])
        df=du[F]-du[F][:,:1]
        dp=np.einsum('nij,ni->nj',B,df)
        log_h=(np.sum(P*dp,axis=1)-P[:,component]*np.sum(grad*P,axis=1))/h**2
        dd=(np.roll(df,1,axis=1)-np.roll(df,-1,axis=1))/2
        rhs_weak=assemble((dd-wedge*log_h[:,None])/h[:,None])-.5*dk(Q)
        source[:,k]=rhs_weak[free]
    del harmonic
    weak_pull=np.asarray(psi[free]@source)
    lu=splu(Dir);Gw=np.empty((count,count))
    for lo in range(0,count,6):
        sl=slice(lo,min(count,lo+6));p=lu.solve(source[:,sl])
        maxres=max(maxres,float(np.max(abs(Dir@p-source[:,sl]))))
        Gw[:,sl]=source.T@p
    T0=np.r_[u[edge]-np.mean(u[edge]),u[belt]-np.mean(u[belt])]
    weights=np.vstack((TD@ends[:n],TW@ends[n:]))
    hard_pull=T0@weights
    Gh=ends.T@weights
    def psd(a):
        a=(a+a.T)/2
        val,v=np.linalg.eigh(a)
        if np.min(val)<-1e-7*max(1.,np.max(val)):raise ArithmeticError(('indefinite Gauss-Newton kernel',val))
        return a,val
    Gw,sw=psd(Gw);Gh,sh=psd(Gh)
    data=dict(weak_response_eigenvalues=sw.tolist(),trace_response_eigenvalues=sh.tolist(),
              backsolve_error=maxres,columns=list(map(int,indices)),source_vertices=len(free))
    return Gh/z['T'],Gw/z['J'],hard_pull/z['T'],weak_pull/z['J'],data
