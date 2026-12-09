"""Test the intrinsic infinitesimal bending equation, second compatibility, and actual finite worlds on one fixed torus metric."""
from pathlib import Path
import numpy as np
from scipy.sparse import vstack,hstack,bmat,block_diag,csc_matrix
from scipy.sparse.linalg import splu,eigsh,LinearOperator
from supported_world_step import receiver,Basis,SH,DEN,points
from time_dependent_material_clocks_of_frozen_section import range0
from joint_true_area_material_torus import area_and_gradient
from constant_area_parallel_repair import report
from off_grid_period_repair import curvature
from scipy.spatial.distance import pdist
from flint import ctx
from measured_class_world_step import true_cap

def cols(D,weight):
    return hstack([D.multiply(v[:,None]) for v in weight.T],format='csr')

def gauge(X,mu,B):
    # Each Cartesian block of unknowns has identical scalar coordinate basis.
    W=np.zeros((len(mu),3,6));W[:,:,:3]=np.eye(3)[None]
    base=X-np.average(X,axis=0,weights=mu)
    for k in range(3):W[:,:,3+k]=np.cross(np.eye(3)[k],base)
    C=np.concatenate([np.asarray(B.T@(mu[:,None]*W[:,k])).T for k in range(3)],axis=1)
    C/=np.linalg.norm(C,axis=1)[:,None]
    return C

class Mesh:
    def __init__(self,F,q,size,scale):
        self.q=q;self.W=scale*Basis(q,*SH,2).jets(F)
        self.T=self.W[:,1:3];G=self.T@self.T.swapaxes(1,2);self.G=G
        self.inv=np.linalg.inv(np.linalg.cholesky(G))
        self.unit=self.inv@self.T
        am=np.sqrt(np.linalg.det(G));self.mu=am/am.sum()
        self.B=Basis(q,*size,2)
        D=[(self.B.b[1].multiply(self.inv[:,k,0,None])+self.B.b[2].multiply(self.inv[:,k,1,None])).tocsr() for k in (0,1)]
        U=self.unit;w=np.sqrt(self.mu)[:,None]
        self.L=vstack([cols(D[0],w*U[:,0]),cols(D[1],w*U[:,1]),
                       (cols(D[1],w*U[:,0])+cols(D[0],w*U[:,1]))/np.sqrt(2.)],format='csr')
        b=self.B.b[0];m=b.T@b.multiply(self.mu[:,None])
        self.M=block_diag([m,m,m],format='csc')
        self.C=gauge(self.W[:,0],self.mu,b)
        self.size=size

    def vector(self,v):
        return v.reshape(3,*self.size).transpose(1,2,0)

    def field(self,v):
        return self.B.jets(self.vector(v))

    def stats(self,V,Z):
        """Undivided finite G residuals, with their whitening by the actual target."""
        u=self.unit;dv=self.inv@V[:,1:3];dz=self.inv@Z[:,1:3]
        first=u@dv.swapaxes(1,2)+dv@u.swapaxes(1,2)
        forcing=dv@dv.swapaxes(1,2)
        second=forcing+.5*(u@dz.swapaxes(1,2)+dz@u.swapaxes(1,2))
        def summary(A):
            return [float(np.sqrt(np.sum(self.mu*np.sum(A*A,axis=(1,2))))),
                    float(np.max(abs(np.linalg.eigvalsh(A))))]
        return summary(first),summary(forcing),summary(second)

    def force(self,v):
        dv=self.inv@self.field(v)[:,1:3];A=dv@dv.swapaxes(1,2)
        return np.concatenate([A[:,0,0],A[:,1,1],np.sqrt(2)*A[:,0,1]])*np.tile(np.sqrt(self.mu),3)

    def complementary_witness(self,v):
        if not hasattr(self,'least_solve'):
            self.least_solve=factor((self.L.T@self.L).tocsc()+2.e-12*self.M,self.C)
            self.mass_solve=splu(self.M)
            self.minv_c=self.mass_solve.solve(self.C.T)
            self.cs=self.C@self.minv_c
        f=self.force(v);z=self.least_solve(-(self.L.T@f));rem=f+self.L@z
        size=float(np.linalg.norm(rem))
        if size<1.e-15:return dict(residual=size,conditional_lower=[0.,0.,0.,0.])
        w=rem/size;pair=float(w@f)
        if pair<0:w=-w;pair=-pair
        p=self.L.T@w;im=self.mass_solve.solve(p);eta=np.linalg.solve(self.cs,self.C@im)
        dual=p-self.C.T@eta;leak=float(np.sqrt(max(0.,dual@self.mass_solve.solve(dual))))
        acc=float(np.sqrt(max(0.,z@(self.M@z))))
        limits=[1.,5.,20.,acc]
        return dict(residual=size,forcing_pair=pair,adjoint_mass_dual_leak=leak,
                    acceleration_limits=limits,conditional_lower=[max(0.,pair-a*leak) for a in limits],
                    independent_optimized_acceleration_norm=acc)

    def stiffness(self):
        B=self.B.b
        # Regularization is reported separately. It controls the physical
        # Cartesian displacement fields in the specified periodic raw parameters.
        w=self.mu[:,None];H=B[3].T@B[3].multiply(w)+2*B[4].T@B[4].multiply(w)+B[5].T@B[5].multiply(w)
        return block_diag([H,H,H],format='csc')/(2*np.pi)**4

def factor(A,C):
    nc=len(C);d=A.shape[0]
    f=splu(bmat([[A,csc_matrix(C.T)],[csc_matrix(C),csc_matrix((nc,nc))]],format='csc'))
    def solve(x):
        return f.solve(np.r_[x,np.zeros(nc)])[:d]
    return solve

def modes(mesh,alpha):
    M=mesh.M;L=mesh.L;C=mesh.C
    stiff=mesh.stiffness();K=(L.T@L).tocsc()+alpha*stiff
    sigma=2.e-7
    inv=factor(K+sigma*M,C);d=M.shape[0]
    e,V=eigsh(K,k=4,M=M,sigma=-sigma,
              OPinv=LinearOperator((d,d),matvec=inv,dtype=float),
              which='LM',tol=2.e-8,maxiter=1500,v0=np.sin(np.arange(d)+.311))
    out=[];Z=[];info=[]
    for j,lam in enumerate(e):
        v=V[:,j];v=v/np.sqrt(v@(M@v))
        tar=mesh.force(v)
        ar=K@v-lam*(M@v)
        lag=np.linalg.lstsq(C.T,ar,rcond=1.e-12)[0]
        residual=np.linalg.norm(ar-C.T@lag)
        if np.max(abs(C@v))>1.e-6:raise ArithmeticError('six rigid velocities leaked through the work gauge')
        out.append(v)
        info.append(dict(penalized_eigenvalue=float(lam),first_half_rms=float(np.linalg.norm(L@v)),
                         smoothing_energy=float(v@(stiff@v)),gauge=float(np.max(abs(C@v))),eigen_residual=float(residual)))
    # The actual LS family below evaluates the unregularized second forcing
    # and the regularized solve separately on the independent mesh.
    sol=factor((L.T@L).tocsc()+1.e-9*stiff+2.e-10*M,C)
    for v in out:Z.append(sol(-(L.T@mesh.force(v))))
    return np.stack(out),np.stack(Z),info

def procrustes(x,y,mu):
    xx=x-np.average(x,axis=0,weights=mu);yy=y-np.average(y,axis=0,weights=mu)
    A=(mu[:,None]*xx).T@yy
    U,s,V=np.linalg.svd(A)
    d=np.linalg.det(U@V);ss=np.sum(mu*np.sum(xx*xx+yy*yy,axis=1))
    return [float(np.sqrt(max(0.,ss-2*(s[0]+s[1]+sg*np.sign(d)*s[2])))) for sg in (1.,-1.)]

def state(mesh,V,Z,h,D):
    F=mesh.W+h*V+.5*h*h*Z
    T=mesh.inv@F[:,1:3]
    gram=T@T.swapaxes(1,2)
    lam=np.linalg.eigvalsh(gram);kr=curvature(F)[0]
    sig=procrustes(mesh.W[:,0],F[:,0],mesh.mu)
    return [float(lam[:,0].min()),float(lam[:,1].max()),float(abs(kr).max()*.1*D),*sig]

def main():
    ctx.prec=170;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);read=lambda n:np.load(p/n)
    f,old,_,_,_,_=receiver(read)
    g=read('one_actual_certified_embedded_reference_torus_section_with_an_independent_positive_metric_chart.npz')
    tau=float(g['section']);ts=f['time'];idx=int(np.argmin(abs(ts-tau)))
    if ts[idx]!=tau:raise ArithmeticError('fixed embedded section is not the stored integer control knot')
    P=old[idx];F=P/DEN;BA=Basis(points((83,91),.277),*SH,1)
    aa=area_and_gradient(old[0]/DEN,BA);scale=np.sqrt(aa/area_and_gradient(F,BA))
    nd,dd=true_cap(P);D=scale*nd/dd
    # D is a quadrature-rescaled trial cap here, not the original movie's certified initial diameter.
    grids=[((9,11),(39,43)),((15,17),(51,55)),((23,25),(65,69))]
    hold=points((83,91),.683);rows=[];log=[];saved={};best=None
    for level,(size,grid) in enumerate(grids):
        m=Mesh(F,points(grid,.147),size,scale);test=Mesh(F,hold,size,scale)
        rigidity_floor=min(np.linalg.svd(m.C,compute_uv=False))
        for regime,alpha in enumerate((2.e-5,2.e-7)):
            V,Z,diag=modes(m,alpha)
            saved['velocity_%d_%d'%(level,regime)]=np.stack([m.vector(v) for v in V])
            saved['acceleration_%d_%d'%(level,regime)]=np.stack([m.vector(z) for z in Z])
            for i,(v,z,entry) in enumerate(zip(V,Z,diag)):
                vv=m.field(v);zz=m.field(z)
                vh=test.field(v);zh=test.field(z)
                sw=m.stats(vv,zz);sh=test.stats(vh,zh)
                # Projected second residual is an upper estimate of the genuine
                # compatibility defect. This finite calculation proves no kernel.
                entry.update(level=level,size=size,alpha=alpha,mode=i,work=sw,held=sh,
                             held_rms_velocity=float(np.sqrt(np.sum(test.mu*np.sum(vh[:,0]**2,axis=1)))),
                             held_rigid_leak=float(np.max(abs(test.C@v))),rigid_row_rank_floor=float(rigidity_floor))
                entry['finite_adjoint_test']=test.complementary_witness(v)
                log.append(entry)
                for s in (-1.,1.):
                    for h in (.032,.10,.22,.33):
                        amp=s*h*D
                        val=state(test,vh,zh,amp,D)
                        err=max(1-val[0],val[1]-1)
                        item=[level,regime,i,amp,err,val[2],min(val[3:])/D,*val]
                        rows.append(item)
                        # Primarily rank actual nonrigid displacement at a bounded
                        # common-metric error, with continuous geometry still open.
                        score=err+4*max(0.,val[2]-1.)+3*max(0.,.3-item[6])
                        if best is None or score<best[0]:best=(score,item,vh,zh,test)
            print('true smooth fixed-section bending system',level,size,alpha,'rigid rank',rigidity_floor,
                  'first four independent held first/second residuals',[[z['held'][0],z['held'][2]] for z in diag],flush=True)
    _,item,v,z,test=best;path=np.array([state(test,v,z,x*item[3],D) for x in np.linspace(0,1,21)])
    saved['finite_endpoints']=np.asarray(rows);saved['selected_path']=path
    np.savez_compressed(o/'periodic_bending_vectors_and_second_order_corrections_of_the_actual_fixed_embedded_torus_section.npz',**saved)
    print('actual low-velocity candidate and independently repriced whole path samples',item,
          path[:,0].min(),path[:,1].max(),path[:,2].max(),flush=True)
    report(o,'three_resolution_rigid_quotiented_linearized_isometry_and_quadratic_compatibility_of_the_fixed_torus_metric.json',
           dict(section=tau,knot=idx,raw_initial_diameter=[nd,dd],numerical_rescaled_cap=D,levels=grids,systems=log,
                selected=item,diameter_scope='exact raw control net bound; physical area scaling numerical here',
                scope='finite trial spaces and finite quadrature; neither absence of infinitesimal bendings nor integrability inferred'))
if __name__=='__main__':main()
