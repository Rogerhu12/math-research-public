"""Bound the second form in a material plane without dividing the physical residual by its normal support."""
import numpy as np
from r935_gauss_principal_pairs_and_joint_cartesian_jet_recovery import curvature_pair
from r940c_fit_two_integrable_material_hessians_to_the_gauss_equation_of_moving_spatial_planes import (
    normalized,scalar_basis,PAIRS,ANGLES,FOURIER,half_angle_roots)
from r940c_sweep_native_material_rectangles_in_the_moving_planes_through_three_physical_surfaces import (
    Frame,SingularPatch)


def best_eigenpair(values,b,K,cap):
    # Work in a unit curvature box. No coefficients are inflated by division by b.
    m=np.asarray(values,float);k=K/cap**2;c=b*cap
    best=None
    for i,j in ((0,1),(1,0)):
        def put(x,y):
            nonlocal best
            v=np.empty(2);v[i]=x;v[j]=y
            err=np.linalg.norm(m-c*v)
            if best is None or err<best[0]:best=err,v
        if k==0.:
            if abs(m[i])>=abs(c):
                x=np.sign(m[i])*np.sign(c)
            else:x=m[i]/c
            put(x,0.);continue
        floor=abs(k)
        for x in (floor,-floor,1.,-1.):put(x,k/x)
        pol=np.array((c,-m[i],0.,k*m[j],-c*k*k))
        mag=np.max(abs(pol))
        if mag==0.:continue
        for r in np.roots(pol/mag):
            if abs(r.imag)>2.e-8*(1.+abs(r.real)):continue
            x=r.real
            if x==0. or abs(x)<floor-1.e-10 or abs(x)>1.+1.e-10:continue
            x=np.copysign(np.clip(abs(x),floor,1.),x);put(x,k/x)
    return cap*best[1]


def attain(a,D,w,radius):
    old=a+D@w;out=[]
    _,_,vt=np.linalg.svd(D)
    for step in (vt[0],vt[1],np.array([1.,1.])/np.sqrt(2.)):
        z=D@step;aa=z@z
        if aa<1.e-14:continue
        u=old@z;v=old@old-radius**2;disc=u*u-aa*v
        if disc<0.:continue
        for s in ((-u-np.sqrt(disc))/aa,(-u+np.sqrt(disc))/aa):
            p=w+s*step
            if np.max(abs(p))<2.1:out.append(p)
    return min(out,key=lambda q:np.linalg.norm(q-w)) if out else None


def solve_site(y,v1,v2,ref,columns,cap,priority):
    try:fr=Frame(y,np.stack((v1,v2),axis=-1),ref)
    except (SingularPatch,np.linalg.LinAlgError):return None
    if cap<=0. or abs(fr.K)>cap**2:return None
    a0=fr.L@y[1:3]@fr.e;D=fr.L@np.einsum('icj,c->ij',fr.V[1:3],fr.e)
    results=[]
    for radius in (1.,.987):
        w=attain(a0,D,priority,radius)
        if w is None:continue
        B=y[1:3]+fr.V[1:3]@w
        a=fr.L@B@fr.e;actual=np.linalg.norm(a)
        if abs(actual-radius)>2.e-10:continue
        v=a/actual;t=np.array([-v[1],v[0]])
        for parity in ((1,) if radius==1. else (1,-1)):
            b=parity*np.sqrt((1-radius)*(1+radius))
            def tensors(angle):
                d=fr.U@np.array((np.cos(angle),np.sin(angle)))
                # In the material frame (v,Jv), T(v)=radius*e-b*(e x d) and T(Jv)=d.
                Z=np.outer(v,radius*fr.e-b*np.cross(fr.e,d))+np.outer(t,d)
                T=fr.C@Z
                N=np.cross(*Z)
                dw=(T-B)@fr.pinv.T
                R=y[3:]+fr.V[3:]@w
                for k,(i,j) in enumerate(PAIRS):
                    R[k]+=fr.V[i+1]@dw[j]+fr.V[j+1]@dw[i]
                material=R-fr.Gamma@T
                M=material@fr.e
                white=fr.L@M[[0,1,1,2]].reshape(2,2)@fr.L.T
                return T,N,dw,material,white
            angles=list(ANGLES)+[np.pi]
            if b==0.:
                tab=np.array([np.sum(tensors(p)[4]**2) for p in ANGLES])
                q=FOURIER@tab
                angles.extend(half_angle_roots([0.,q[2],-q[1],2*q[4],-2*q[3]]))
            for angle in angles:
                T,N,dw,Z,M=tensors(angle)
                if b==0.:
                    guess=Z@N;S=fr.L@guess[[0,1,1,2]].reshape(2,2)@fr.L.T
                    m,U=np.linalg.eigh(S)
                    ev=curvature_pair(m[None,:],np.array([fr.K]),cap)[0]
                else:
                    m,U=np.linalg.eigh(M)
                    ev=best_eigenpair(m,b,fr.K,cap)
                H=(U*ev)@U.T
                hh=fr.C@H@fr.C.T;h=hh[[0,0,1],[0,1,1]]
                d2=(h[:,None]*N-Z)@fr.pinv.T
                err=float(np.linalg.norm(M-b*H)/cap)
                tan=float(np.linalg.norm(fr.L@(T-y[1:3])))
                target=np.vstack((w,dw,d2))
                size=np.linalg.norm(normalized(target,fr.L,fr.Gamma)[3:])/cap
                score=err+.05*tan+.01*min(size,20.)
                results.append((score,target,err,float(b),float(actual),float(np.max(abs(ev)))/cap))
    if not results:return None
    _,q,gap,b,a,ratio=min(results,key=lambda v:v[0])
    return normalized(scalar_basis(v1,columns),fr.L,fr.Gamma),normalized(q,fr.L,fr.Gamma),(gap,b,a,ratio)


def near_tangency_offers(family,c,data,D,first):
    ids=[j for j,(i,op) in enumerate(family.variants) if i==first]
    if not ids:return [],[]
    other=1-first;one=family.inherited(other)-family.inherited(first);j=ids[0]
    col=len(family.sources)+j;two=np.zeros_like(c);two[:family.cut].reshape(family.count,30)[col,:10]=1.
    cases=np.unique(np.linspace(0,len(data)-1,min(13,len(data)),dtype=int))
    A0=np.eye(30)*.00015;B0=np.zeros((30,2));stats=[]
    for k in cases:
        y,J,ref,g,ij=data[k];v1=J@one;v2=J@two
        cols=J[:,:,:,30*other:30*(1+other)]-J[:,:,:,30*first:30*(1+first)]
        ii=np.unique(np.r_[np.linspace(0,len(y)-1,min(8,len(y)),dtype=int),ij.ravel()[:6]])
        for i in ii:
            a=solve_site(y[i],v1[i],v2[i],ref[i],cols[i],10./D,np.array([.35,.43]))
            if a is None:continue
            M,target,z=a;wt=np.array((1.,.17*D,.17*D,.019*D*D,.019*D*D,.019*D*D))
            wt/=np.maximum(1.,wt*np.linalg.norm(target,axis=1)/3.)
            wt/=np.sqrt(1.+z[0]+len(ii))
            M=M*wt[:,None];A0+=M.T@M;B0+=M.T@(wt[:,None]*target);stats.append(z)
    if not stats:return [],dict(fitted=0,source_records=cases)
    coeff=np.linalg.solve(A0,B0);coeff/=max(1.,np.max(abs(coeff))/2.)
    delta=c*0.;p=delta[:family.cut].reshape(family.count,30)
    p[other]+=coeff[:,0];p[first]-=coeff[:,0];p[col]+=coeff[:,1]
    return [('tangential_or_transverse_bounded_Gauss_fit',delta)],dict(fitted=len(stats),source_records=cases,
        projected_residual_signed_support_normal_slope_and_peak_curvature_quantiles=np.quantile(stats,[0.,.5,1.],axis=0),
        actual_scalar_coefficients=coeff,observers_are_floating=True)
