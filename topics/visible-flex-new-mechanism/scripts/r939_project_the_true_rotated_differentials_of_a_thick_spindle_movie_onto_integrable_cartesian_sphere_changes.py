"""A common induced metric, pointwise polar alignment, and one global integrable shape field on all frames."""
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.sparse.linalg import spsolve
import r939_move_a_real_reference_frame_and_all_other_spindle_sphere_frames_with_one_integrable_spatial_field as world


def T(a):return a.swapaxes(-1,-2)


def mul(a,b):return a.multiply(b[:,None]).tocsr()


class Basis:
    def __init__(self,s,u,bound,nr,na,quadrature=True):
        knots=np.linspace(-bound,bound,nr+1);knots=np.r_[[knots[0]]*4,knots[1:-1],[knots[-1]]*4]
        spline=BSpline(knots,np.eye(len(knots)-4),3,extrapolate=False)
        h=np.clip((bound-abs(s))/.35,0,1);ds=-np.sign(s)/.35
        gate=h**3*(10-15*h+6*h*h);gs=30*h*h*(1-h)**2*ds;gss=60*h*(1-h)*(1-2*h)*ds*ds
        r,rs,rss=[np.nan_to_num(spline(s,nu=k),nan=0.) for k in [0,1,2]]
        radial=[gate[:,None]*r,gs[:,None]*r+gate[:,None]*rs,
                gss[:,None]*r+2*gs[:,None]*rs+gate[:,None]*rss]
        w=(u%(2*np.pi))*na/(2*np.pi);j=np.floor(w).astype(int);a=w-j
        factors=[np.stack([(1-a)**3,3*a**3-6*a*a+4,-3*a**3+3*a*a+3*a+1,a**3],1)/6,
                 np.stack([-3*(1-a)**2,9*a*a-12*a,-9*a*a+6*a+3,3*a*a],1)*na/(12*np.pi),
                 np.stack([6*(1-a),18*a-12,-18*a+6,6*a],1)*(na/(2*np.pi))**2/6]
        ids=(j[:,None]+np.arange(-1,3))%na
        self.n=na*len(spline.c);self.fields=[]
        for ir,iu in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]:
            R=radial[ir];i,k=np.nonzero(R)
            rr=np.repeat(i,4);cc=(k[:,None]*na+ids[i]).ravel()
            vv=(R[i,k,None]*factors[iu][i]).ravel()
            self.fields.append(sparse.csr_matrix((vv,(rr,cc)),shape=(len(s),self.n)))
        rad,inv=np.unique(s,return_inverse=True);ang=np.unique(u)
        self.cell=None
        if quadrature:
            if len(s)!=len(rad)*len(ang):
                raise ValueError('the archived integration coordinates are not a product quadrature grid')
            self.cell=np.gradient(rad)[inv]*(2*np.pi/len(ang))
        self.knots=knots;self.na=na


def temporal(t,tref,n):
    knots=np.r_[[0.]*4,np.linspace(0,1,n-2)[1:-1],[1.]*4]
    basis=BSpline(knots,np.eye(len(knots)-4),3)
    # Differences sum to zero. Drop the redundant final coefficient.
    return (basis(t)-basis(tref))[:-1]


def sparse_gram(A,weight):
    return A.T@mul(A,weight)


def sub_blocks(j,ref,basis,power):
    P=T(j[1:3].transpose(1,0,2))
    G=T(P)@P;ci=np.linalg.inv(np.linalg.cholesky(G))
    cr=T(np.linalg.inv(np.linalg.cholesky(ref)))
    F=P@cr
    e,U=np.linalg.eigh(T(F)@F)
    co=(U*(1/np.sqrt(e))[:,None,:])@T(U)
    desired=F@co-F
    # These two columns are the best pointwise orthonormal approximation.
    if not np.isfinite(desired).all():raise ValueError('nonregular inherited physical differential')
    strain=np.max(abs(e-1),axis=1)
    peak=max(.012,float(strain.max()))
    weight=basis.cell*np.sqrt(np.maximum(1e-20,np.linalg.det(ref)))*(.25+3*(strain/peak)**power)
    B,Bs,Bu,Bss,Bsu,Buu=basis.fields
    D=[mul(Bs,cr[:,0,k])+mul(Bu,cr[:,1,k]) for k in range(2)]
    first=sum(sparse_gram(A,weight) for A in D)
    force=sum(A.T@(weight[:,None]*desired[:,:,k]) for k,A in enumerate(D))
    # Christoffel terms use only the actual true immersion and its six Cartesian jets.
    Ginv=T(ci)@ci
    gamma=(Ginv@T(P))@j[3:].transpose(1,2,0)
    acc=[V-mul(Bs,gamma[:,0,k])-mul(Bu,gamma[:,1,k]) for k,V in enumerate([Bss,Bsu,Buu])]
    qi=T(ci)
    bending=sparse.csr_matrix(first.shape)
    for k,l,mult in [(0,0,1),(0,1,2),(1,1,1)]:
        H=mul(acc[0],qi[:,0,k]*qi[:,0,l])+mul(acc[1],qi[:,0,k]*qi[:,1,l]+qi[:,1,k]*qi[:,0,l])+mul(acc[2],qi[:,1,k]*qi[:,1,l])
        bending+=mult*sparse_gram(H,weight)
    mass=sparse_gram(B,weight)
    return first,bending,mass,force


def fit(blocks,tref,plan,previous_controls=None):
    nr,na,n=plan['radial'],plan['angular'],plan['temporal']
    total=None;items=[];rhs=None
    for block in blocks:
        ref=block.reference(tref);B=Basis(block.s,block.u,block.bound,nr,na)
        for t,j in zip(block.ts,block.j):
            h=temporal(t,tref,n)
            if abs(h).max()<1e-12:continue
            first,bending,mass,force=sub_blocks(j,ref,B,plan['weight_power'])
            local=first+plan['bending_length']**2*bending+plan['mass']**2*mass
            H=sparse.kron(sparse.csr_matrix(np.outer(h,h)),local,format='csr')
            f=(h[:,None,None]*force[None]).reshape(-1,3)
            total=H if total is None else total+H
            rhs=f if rhs is None else rhs+f
            items.append(float(t))
    total=total+sparse.eye(total.shape[0],format='csr')*.00016
    controls=spsolve(total.tocsc(),rhs).reshape(len(h),B.n,3)
    residual=np.linalg.norm(total@controls.reshape(-1,3)-rhs)/max(1e-20,np.linalg.norm(rhs))
    if not np.isfinite(controls).all():raise ValueError('nonfinite projection coefficients')
    return controls,dict(finite_frames=len(items),unknowns=int(controls.size),linear_residual=float(residual),
                          maximum_control=float(abs(controls).max()),fixed_reference_time=float(tref))


def increments(block,tref,plan,coef):
    B=Basis(block.s,block.u,block.bound,plan['radial'],plan['angular'])
    out=[]
    for t in block.ts:
        h=temporal(t,tref,plan['temporal'])
        c=np.einsum('k,knv->nv',h,coef)
        out.append(np.stack([a@c for a in B.fields]))
    return np.stack(out)
