"""Smooth global Fourier fields from a saved marked physical torus, with a physical chord gauge."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import time
import tempfile
for name in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[name]=os.environ.get('TORUS_BLAS_THREADS','1')
import numpy as np
from scipy.spatial.distance import pdist
from torsion_helix_skin_mesh_hodge import Triangles
from torsion_helix_skin_flat_coordinates import Chart
from torsion_helix_skin_full_material_equation import Native
from torsion_helix_true_band_minimax import ScientificCheckpoint,json_safe

TAU=2*np.pi


def dot(a,b):
    return np.sum(a*b,axis=-1)


def qtile(x):
    return np.quantile(x,[0,.5,.95,.99,1.]).tolist()


def grid(n):
    x,y=np.meshgrid(np.arange(n)/n,np.arange(n)/n,indexing='ij')
    return np.stack((x,y),axis=-1)


def modes(n):
    v=np.rint(np.fft.fftfreq(n)*n).astype(int)
    return np.stack(np.meshgrid(v,v,indexing='ij'),axis=-1)


class Spec:
    def __init__(self,raw,k,filtering=False):
        n=len(raw);m=modes(n);dist=np.linalg.norm(m,axis=2)
        take=dist<=k
        self.m=m[take];self.coeff=np.fft.fft2(raw,axes=(0,1))[take]/n**2
        if filtering:
            self.coeff*=np.exp(-1.6*(dist[take]/k)**6)[:,None]
        self.k=k

    def val(self,n,i=0,j=0):
        if n<=2*self.k:raise ValueError('Evaluation grid aliases the retained physical spectrum')
        m=self.m
        w=((1j*TAU*m[:,0])**i*(1j*TAU*m[:,1])**j)[:,None]
        arr=np.zeros((n,n,self.coeff.shape[1]),complex)
        arr[m[:,0]%n,m[:,1]%n]=self.coeff*w
        return np.fft.ifft2(arr,axes=(0,1)).real*n*n

    def points(self,uv,i=0,j=0):
        fac=(1j*TAU*self.m[:,0])**i*(1j*TAU*self.m[:,1])**j
        coeff=self.coeff*fac[:,None]
        vals=[]
        for start in range(0,len(uv),256):
            vals.append((np.exp(1j*TAU*(uv[start:start+256]@self.m.T))@coeff).real)
        return np.vstack(vals)

    def bound(self,order):
        return float(np.sum(np.linalg.norm(self.coeff,axis=1)*(TAU*np.linalg.norm(self.m,axis=1))**order))


class Surface:
    def __init__(self,S,n,orient,L):
        self.spec=S;self.n=n;self.L=L
        p,x,y,xx,xy,yy=[S.val(n,*ij) for ij in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]]
        self.p=p;self.x=x;self.y=y
        cross=np.cross(x,y);J=np.linalg.norm(cross,axis=2)
        if min(J.ravel())<1.e-10:raise ArithmeticError('The smooth candidate has a singular sampled tangent plane')
        self.N=orient*cross/J[:,:,None];self.J=J;self.weight=J/J.sum()
        self.lx=np.linalg.norm(x,axis=2);self.shear=dot(x,y)/self.lx**2
        self.ly=J/self.lx;self.e1=x/self.lx[:,:,None];self.e2=(y-self.shear[:,:,None]*x)/self.ly[:,:,None]
        inv=np.linalg.inv(L)
        self.q1=x*inv[0,0]+y*inv[1,0];self.q2=x*inv[0,1]+y*inv[1,1]
        def Hess(a,b):
            return xx*inv[0,a]*inv[0,b]+xy*(inv[0,a]*inv[1,b]+inv[1,a]*inv[0,b])+yy*inv[1,a]*inv[1,b]
        b11,b12,b22=(dot(self.N,Hess(a,b)) for a,b in ((0,0),(0,1),(1,1)))
        fq1=dot(self.q1,self.q1);fq2=dot(self.q2,self.q2);crossq=dot(self.q1,self.q2)
        conf=.5*(fq1+fq2)
        self.B=(b11-b22+2j*b12)/conf
        self.conformal_deviation=np.hypot(.5*(fq1-fq2),crossq)/conf
        uu=dot(xx,self.N)/self.lx**2
        uv=(dot(xy,self.N)-self.shear*dot(xx,self.N))/(self.lx*self.ly)
        vv=(dot(yy,self.N)-2*self.shear*dot(xy,self.N)+self.shear**2*dot(xx,self.N))/self.ly**2
        self.kmax=.5*abs(uu+vv)+np.hypot(.5*(uu-vv),uv)
        self.flatk=TAU*np.einsum('ij,abj->abi',inv.T,modes(n))
        self.symbol=1j*self.flatk[:,:,0]-self.flatk[:,:,1];self.symbol[0,0]=1.
        self.center=np.einsum('ab,abc->c',self.weight,p)
        X=p-self.center
        inertia=np.eye(3)*np.sum(self.weight*dot(X,X))-np.einsum('ab,abi,abj->ij',self.weight,X,X)
        self.inv_inertia=np.linalg.inv(inertia)

    def no_rigid(self,U):
        tr=np.einsum('ab,abc->c',self.weight,U)
        X=self.p-self.center
        om=self.inv_inertia@np.einsum('ab,abc->c',self.weight,np.cross(X,U-tr))
        return U-tr-np.cross(om,X)

    def material_derivatives(self,x,y):
        return x/self.lx[:,:,None],(y-self.shear[:,:,None]*x)/self.ly[:,:,None]

    def strain(self,x,y):
        a,b=self.material_derivatives(x,y)
        return np.stack((dot(self.e1,a),dot(self.e2,b),
              (dot(self.e2,a)+dot(self.e1,b))/np.sqrt(2)),axis=-1)

    def CK(self,v,constant=0j):
        rhs=v*self.B;fh=np.fft.fft2(rhs);fh[0,0]=0.
        X=np.fft.ifft2(fh/self.symbol)+constant
        return self.q1*X.real[:,:,None]+self.q2*X.imag[:,:,None]+self.N*v[:,:,None],np.mean(rhs)


def measures(p,N,block=64):
    p=p.reshape(-1,3);n=N.reshape(-1,3);diam=0.;reach=np.inf;pair=None
    for start in range(0,len(p),block):
        d=p[None]-p[start:start+block,None]
        ds=dot(d,d);den=2*abs(np.einsum('ijk,ik->ij',d,n[start:start+block]))
        rat=np.divide(ds,den,out=np.full_like(ds,np.inf),where=(ds>1.e-16)&(den>1.e-14))
        pos=np.unravel_index(np.argmin(rat),rat.shape)
        if rat[pos]<reach:reach=float(rat[pos]);pair=[start+int(pos[0]),int(pos[1])]
        diam=max(diam,float(np.sqrt(ds.max())))
    return dict(sampled_diameter=diam,sampled_two_point_normal_radius=reach,normal_pair=pair)


def basis(k,n):
    u=grid(n)
    yield 'constant',np.ones((n,n)),0.
    for i in range(0,k+1):
        for j in range(-k,k+1):
            rad=np.hypot(i,j)
            if (i==0 and j<=0) or rad>k:continue
            ang=TAU*(u[:,:,0]*i+u[:,:,1]*j)
            yield f'cos({i},{j})',np.cos(ang),rad
            yield f'sin({i},{j})',np.sin(ang),rad


def choose_chord(S):
    p=S.p.reshape(-1,3)
    ii=np.linspace(0,len(p)-1,min(180,len(p)),dtype=int)
    pair=np.triu_indices(len(ii),1);a=ii[pair[0]];b=ii[pair[1]]
    d=p[a]-p[b];length=np.linalg.norm(d,axis=1);e=d/length[:,None]
    choices=[]
    for V in (S.x,S.y,(S.x+S.y)/np.sqrt(2),(S.x-S.y)/np.sqrt(2)):
        v=V.reshape(-1,3)
        rate=dot(e,v[a]-v[b]);idx=int(np.argmax(abs(rate)))
        choices.append((abs(rate[idx]),int(a[idx]),int(b[idx]),np.sign(rate[idx])*e[idx]))
    r,a,b,e=max(choices,key=lambda v:v[0])
    return dict(i=a,j=b,direction=e,flat_shift_chord_rate=r,original_length=np.linalg.norm(p[a]-p[b]))


def prepare_columns(S,k,limit,chord,kind):
    # Store compact spectra rather than all physical columns; the strain matrix
    # holds only three weighted tensor components per training grid point.
    cols=[];features=[];cf=[];mod=[];labels=[];freq=[]
    sw=np.sqrt(S.weight)[:,:,None]
    def add(label,W,rate,rad):
        spec=Spec(S.no_rigid(W),limit)
        X=spec.val(S.n);x=spec.val(S.n,1,0);y=spec.val(S.n,0,1)
        strain=(sw*S.strain(x,y)).ravel()
        a,b=chord['i'],chord['j']
        l=chord['direction']@(X.reshape(-1,3)[a]-X.reshape(-1,3)[b])
        if np.linalg.norm(strain)<1.e-10 and abs(l)<1.e-10 and abs(rate)<1.e-10:return
        cols.append(spec.coeff);features.append(strain);cf.append(l)
        mod.append([rate.real,rate.imag]);labels.append(label);freq.append(rad)
    if kind=='normal_CK':
        for num,one in enumerate((1+0j,1j)):
            W,rate=S.CK(np.zeros((S.n,S.n)),one)
            add(f'flat-{num}',W,rate,0.)
    for name,v,rad in basis(k,S.n):
        if kind=='normal_CK':
            W,rate=S.CK(v)
            add(name,W,rate,rad)
        else:
            if rad==0:continue
            for i in range(3):
                W=np.zeros_like(S.p);W[:,:,i]=v;add(f'{name}-axis{i}',W,0j,rad)
    return np.stack(features,axis=1),np.asarray(cols),np.asarray(cf),np.asarray(mod).T,labels,np.asarray(freq)


def from_coeff(arr,n,k):
    sp=Spec(np.zeros((n,n,3)),k);sp.coeff=arr
    return sp


def combine(S,U,W,h):
    # Use a common grid strictly above all mode cutoffs before forming the polynomial.
    k=max(S.k,U.k,W.k);n=2*k+5
    return Spec(S.val(n)+h*U.val(n)+.5*h*h*W.val(n),k)


def gram_delta(reference,X,Y):
    a,b=reference.material_derivatives(X,Y)
    e=dot(a,a)-1;f=dot(a,b);g=dot(b,b)-1
    return .5*abs(e+g)+np.hypot(.5*(e-g),f)


def mat_lower(P,Q):
    p=P.reshape(-1,3);q=Q.reshape(-1,3)
    idx=np.linspace(0,len(p)-1,min(430,len(p)),dtype=int)
    x=p[idx]-p[idx].mean(axis=0);y=q[idx]-q[idx].mean(axis=0)
    u,_,vt=np.linalg.svd(x.T@y)
    err=np.linalg.norm(x@(u@vt)-y,axis=1)
    return max(float(np.sqrt(np.mean(err**2))),float(.5*np.max(abs(pdist(x)-pdist(y)))))


def eval_geometry(S,stride):
    p=S.p[::stride,::stride];N=S.N[::stride,::stride]
    out=measures(p,N)
    local=1/np.max(S.kmax)
    out.update(sampled_max_principal=np.max(S.kmax),sampled_local_radius=local,
               sampled_radius_over_sampled_D=min(local,out['sampled_two_point_normal_radius'])/out['sampled_diameter'],
               area=float(S.J.mean()),min_jacobian=float(S.J.min()),conformal_defect=qtile(S.conformal_deviation))
    return out



def q_derivatives(spec,n,L):
    X=np.stack((spec.val(n,1,0),spec.val(n,0,1)),axis=-1)
    return X@np.linalg.inv(L)


def bilinear_tail(A,n):
    # Bilinear interpolation of a periodic matrix on one parameter square:
    # error <= (sup|A_xx|+sup|A_yy|)/(8 n^2). Fourier l1 bounds each
    # derivative in matrix Frobenius norm and hence in operator norm.
    m=modes(n);cf=np.fft.fft2(A,axes=(0,1))/n**2
    return float(np.sum(np.linalg.norm(cf,axis=(2,3))*np.sum(m*m,axis=2))*TAU**2/(8*n*n))


def path_bounds(S,U,W,L,n):
    if n<=4*max(S.k,U.k,W.k):raise ValueError('Metric polynomial coefficient grid aliases the true products')
    A,B,C=[q_derivatives(z,n,L) for z in (S,U,W)]
    def product(x,y):return x.swapaxes(-1,-2)@y
    def sym(x):return .5*(x+x.swapaxes(-1,-2))
    G=product(A,A);P=[2*sym(product(A,B)),product(B,B)+sym(product(A,C)),
                              sym(product(B,C)),.25*product(C,C)]
    T=np.linalg.inv(np.linalg.cholesky(G));scaled=[T@a@T.swapaxes(-1,-2) for a in P]
    eps=bilinear_tail(G,n);m0=float(np.min(np.linalg.eigvalsh(G)[...,0]))
    return scaled,[bilinear_tail(a,n) for a in P],m0,eps


def sandwich(data,h):
    from math import comb
    mat,tails,m,e0=data
    allmax=0.;end=None;lower=0.;all_ub=[]
    for j in range(1,5):
        weights=[comb(j,k)*h**k/comb(4,k) for k in range(1,j+1)]
        control=sum(w*a for w,a in zip(weights,mat))
        cs=float(np.max(abs(np.linalg.eigvalsh(control))))
        tail=sum(w*t for w,t in zip(weights,tails))
        upper=cs+(tail+cs*e0)/(m-e0) if m>e0 else None
        if upper is not None:allmax=max(allmax,upper)
        all_ub.append(upper)
        if j==4:end=upper;lower=cs
    return dict(whole_spatial_metric_reference_lower=m-e0,reference_bilinear_tail=e0,
         full_domain_endpoint_sample_lower=lower,whole_spatial_endpoint_upper=end,
         uniform_all_time_all_space_upper=allmax if m>e0 else None,
         Bernstein_control_spatial_upper=all_ub,
         enclosure_scope='Analytic trigonometric and time-polynomial formulas with floating coefficients and extrema.')


def union_diameter(images):
    from scipy.spatial import ConvexHull
    p=np.vstack([a.reshape(-1,3) for a in images]);h=ConvexHull(p)
    return float(pdist(p[h.vertices]).max())



def form_coeff(x,bank):
    return np.einsum('i,ijk->jk',x,bank,optimize=True)


def quadratic_solver(A,reg):
    gram=A.T@A+np.diag(reg**2)
    return (gram+gram.T)/2


def physical_fit(S,features,goal,reg):
    A,bank,c,periods,names,freq=features
    aug=np.vstack((A,periods))
    ridge=reg*(1.+freq**2)
    M=quadratic_solver(aug,ridge)
    v=np.linalg.solve(M,c)
    if c@v<1.e-15:raise ArithmeticError('No nonrigid material chord in the allowed physical fields')
    x=goal*v/(c@v)
    return x,dict(chord_target=goal,chord_rate=c@x,marked_mean_compatibility=periods@x,
            all_three_metric_rate_weighted_norm=2*np.linalg.norm(A@x),SVD_scale_condition=np.linalg.cond(M),
            normal_or_cartesian_basis_size=len(c),coefficient_norm=np.linalg.norm(x))


def second_fit(S,U,features,reg):
    A,bank,c,periods,names,freq=features
    v,w=S.material_derivatives(U.val(S.n,1,0),U.val(S.n,0,1))
    source=np.stack((dot(v,v),dot(w,w),np.sqrt(2)*dot(v,w)),axis=-1)
    target=-(np.sqrt(S.weight)[:,:,None]*source).ravel()
    M=quadratic_solver(A,reg*(1.+freq**2))
    x=np.linalg.solve(M,A.T@target)
    return x,dict(full_quadratic_term_before=np.linalg.norm(target),
                  complete_quadratic_term_after=np.linalg.norm(A@x-target),coefficient_norm=np.linalg.norm(x))


def operators(x,y,xx,xy,yy,ori):
    raw=np.cross(x,y);j=np.linalg.norm(raw,axis=1);N=ori*raw/j[:,None]
    l=np.linalg.norm(x,axis=1);h=dot(x,y)/l**2;s=j/l
    e1=x/l[:,None];e2=(y-h[:,None]*x)/s[:,None]
    a=dot(xx,N)/l**2;b=(dot(xy,N)-h*dot(xx,N))/(l*s)
    d=(dot(yy,N)-2*h*dot(xy,N)+h*h*dot(xx,N))/s**2
    O=(a[:,None,None]*e1[:,:,None]*e1[:,None,:]+d[:,None,None]*e2[:,:,None]*e2[:,None,:]+
       b[:,None,None]*(e1[:,:,None]*e2[:,None,:]+e2[:,:,None]*e1[:,None,:]))
    return N,O,j


def match_source(spec,chart,ori,actual,origin,rho):
    m=chart.m;uv=chart.phi%1.;p=m.p
    pfit=spec.points(uv);vertex_error=np.linalg.norm(pfit-p,axis=1)
    tri=chart.uv
    edge_uv=np.linalg.norm(np.roll(tri,-1,axis=1)-tri,axis=2).max(axis=1)
    Hess_bound=spec.bound(2)
    envelope=np.max(vertex_error[m.f],axis=1)+Hess_bound*edge_uv**2/6.
    sample=np.linspace(0,len(p)-1,min(1400,len(p)),dtype=int);uv=uv[sample]
    deriv=[spec.points(uv,*ex) for ex in [(1,0),(0,1),(2,0),(1,1),(0,2)]]
    nf,O,j=operators(*deriv,ori)
    out=dict(complete_vertex_error=qtile(vertex_error),sampled_smooth_jacobian=qtile(j),
         all_chart_facet_C0_interpolation_bound=float(np.max(envelope)),global_fourier_Hessian_bound=Hess_bound,
         marked_source_whole_radius=rho)
    if actual is not None:
        n0,sup,gap=actual;c,q2=origin
        nn=n0[sample];ids=sup[sample];gg=gap[sample]
        H=np.zeros_like(O)
        for k in (1,2,3,4):
            take=np.flatnonzero(np.sum(ids>=0,axis=1)==k)
            if not len(take):continue
            z=c[ids[take,:k]]
            if k>1:
                E=(z[:,1:]-z[:,:1]).transpose(0,2,1)
                proj=E@np.linalg.pinv(E,rcond=2.e-13)
            else:proj=np.zeros((len(take),3,3))
            # CGAL's native polynomial Hessian is 2[(1-t)I-projector], here t=.5.
            H[take]=np.eye(3)-2*proj
        tangent=np.eye(3)-nn[:,:,None]*nn[:,None,:]
        ref=-(tangent@H@tangent)/gg[:,None,None]
        out.update(native_true_normal_dot=qtile(dot(nn,nf)),
               supported_native_shape_operator_error=qtile(np.max(abs(np.linalg.eigvalsh(O-ref)),axis=1)),
               native_principal_abs=qtile(np.max(abs(np.linalg.eigvalsh(ref)),axis=1)),
               smooth_principal_abs_at_same_labels=qtile(np.max(abs(np.linalg.eigvalsh(O)),axis=1)),
               curvature_comparison_points=len(sample))
    return out


def run_round():
    n=48;R=1.;a=.32;v=grid(n)*TAU;t,u=v[:,:,0],v[:,:,1]
    k=np.sqrt((R+a)/(R-a))
    angle=2*np.arctan2(k*np.sin(u/2),np.cos(u/2))
    p=np.stack(((R+a*np.cos(angle))*np.cos(t),(R+a*np.cos(angle))*np.sin(t),a*np.sin(angle)),axis=-1)
    s=Spec(p,14);L=np.diag([1.,a/np.sqrt(R*R-a*a)])
    g=Surface(s,48,1,L)
    T=np.array([.43,-.21,.17]);vv=np.einsum('abc,c->ab',g.N,T)
    conf=.5*(dot(g.q1,g.q1)+dot(g.q2,g.q2))
    X=(np.einsum('abc,c->ab',g.q1,T)+1j*np.einsum('abc,c->ab',g.q2,T))/conf
    rec,mean=g.CK(vv,np.mean(X))
    rel=float(np.max(np.linalg.norm(rec-T,axis=-1)))
    W=g.no_rigid(np.cross(np.array([.18,.41,-.24]),g.p)+T)
    if max(rel,abs(mean),np.max(abs(W)),g.conformal_deviation.max())>8.e-6:
        raise ArithmeticError('Exact round-torus Cauchy-Riemann and rigid gauge oracle failed')
    return dict(translation_reconstruction=rel,conformal_period_mean=abs(mean),
                rigid_projection=np.max(abs(W)),conformal_error=g.conformal_deviation.max())


def summary_step(ref,S,U,W,orient,L,h,stride,chord,train):
    next_spec=combine(S,U,W,h)
    nxt=Surface(next_spec,ref.n,orient,L)
    g=gram_delta(ref,nxt.x,nxt.y)
    uv=np.array([np.unravel_index(chord[k],(train,train)) for k in ('i','j')])/train
    orig=S.points(uv);now=next_spec.points(uv)
    chord_lower=.5*abs(np.linalg.norm(orig[1]-orig[0])-np.linalg.norm(now[1]-now[0]))
    low=max(mat_lower(ref.p,nxt.p),float(chord_lower))
    diag=eval_geometry(nxt,stride)
    p0=ref.p[::stride,::stride].reshape(-1,3);p1=nxt.p[::stride,::stride].reshape(-1,3)
    D_union=union_diameter((p0,p1))
    midway=(S.val(ref.n)+.5*h*U.val(ref.n))[::stride,::stride]
    whole_path=union_diameter((p0,midway,p1))
    # For any point in one of the two parameter grids there is a sampled
    # parameter within sqrt(2)/(2*ncoarse) in the unit periodic square.
    # For a nondivisor stride the largest wrap gap is still <=stride/n.
    interp=(stride/ref.n)**2/8.
    D_upper=D_union+2*interp*max(S.bound(2),next_spec.bound(2))
    D_path=whole_path+2*interp*max(S.bound(2)+.5*h*U.bound(2),next_spec.bound(2))
    d0=union_diameter((p0,));d1=diag['sampled_diameter']
    unmarked=.5*max(0.,d0-d1-2*interp*next_spec.bound(2),d1-d0-2*interp*S.bound(2))
    return dict(h=h,unmarked_Hausdorff_lower_from_diameters=unmarked,whole_path_D_upper=D_path,material_over_whole_path_D_upper=low/D_path,fixed_full_Gram_pointwise=qtile(g),metric_area_RMS=np.sqrt(np.sum(ref.weight*g*g)),
            actual_optimized_sample_material_lower=low,selected_two_label_chord_lower=chord_lower,
            sampled_union_D=D_union,analytic_two_image_D_upper=D_upper,
            material_over_sampled_union_D=low/D_union,material_over_analytic_two_image_D_upper=low/D_upper,
            geometry=diag)


def go():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--initial-state',required=True);ap.add_argument('--integer-marking',required=True)
    ap.add_argument('--radius-return',required=True);ap.add_argument('--mesh-helper')
    ap.add_argument('--shape-cutoffs',type=int,nargs='+',default=[8,12])
    ap.add_argument('--field-cutoff',type=int,default=5);ap.add_argument('--training',type=int,default=42)
    ap.add_argument('--verification',type=int,default=84);ap.add_argument('--chart-sampling',type=int,default=128)
    ap.add_argument('--reach-stride',type=int,default=2);ap.add_argument('--metric-enclosure-grid',type=int,default=192)
    ap.add_argument('--physical-steps',type=float,nargs='+',default=[.005,.025,.1,.35,.65])
    ap.add_argument('--regularization',type=float,default=.00035)
    ap.add_argument('--checkpoint-file',default='global_smooth_shape_checkpoints.jsonl')
    ap.add_argument('--save-state',help='Directory to preserve actual smooth Fourier coefficients at all phases')
    o=ap.parse_args()
    if (o.training<=2*(max(o.shape_cutoffs)+1) or o.training<=2*(o.field_cutoff+1) or
        o.verification<o.training or o.chart_sampling<=2*max(o.shape_cutoffs) or o.reach_stride<1 or
        min(o.physical_steps)<=0 or o.regularization<=0):ap.error('Invalid spectral or continuation parameters')
    cp=ScientificCheckpoint(o.checkpoint_file);start=time.perf_counter_ns()
    try:
        ctrl=run_round();cp.save('round_torus_full_normal_equation_oracle',ctrl)
        with np.load(o.initial_state,allow_pickle=False) as state:
            p=state['initial_points'];f=state['triangles'];c=state['actual_centers'];q2=state['squared_radii']
            if abs(float(state['h']))>1.e-12:raise ValueError('The named source must be the archived initial geometry')
        with np.load(o.integer_marking,allow_pickle=False) as marks:
            edges=marks['edges'];co=marks['cochains']
        rec=json.loads(Path(o.radius_return).read_text())['best']
        if (len(c)<len(rec['extra_sites']) or np.max(abs(c[-len(rec['extra_sites']):]-rec['extra_sites']))>1.e-8):
            raise ArithmeticError('Physical archive differs from returned radius row')
        raw=np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]])
        n=np.zeros_like(p)
        for j in range(3):np.add.at(n,f[:,j],raw)
        n/=np.linalg.norm(n,axis=1)[:,None]
        true=None
        if o.mesh_helper:
            with tempfile.TemporaryDirectory(prefix='matchedquad_') as work:
                native=Native(o.mesh_helper,work);pts,n,sup,_=native.run('project',c,q2,.5,points=p)
                err=np.max(np.linalg.norm(pts-p,axis=1))
                if err>6.e-9:raise ArithmeticError('The saved edge roots do not match the actual quadrics')
                true=(n,sup,native.last_gradient_norm)
        mesh=Triangles(p,f,n)
        if not np.array_equal(mesh.f,f) or not np.array_equal(mesh.edges,edges):
            raise ValueError('The archived orientation or fixed cochain index changed')
        chart=Chart(mesh,co)
        if not chart.home:raise ArithmeticError('The actual full marked chart lost global orientation')
        L=np.array([[chart.P,chart.Q],[0.,1.]])
        g=grid(o.chart_sampling)
        fi,_,value,_=chart.flat_values(g.reshape(-1,2))
        raw=value.reshape(o.chart_sampling,o.chart_sampling,3)
        sources={x:hashlib.sha256(Path(x).read_bytes()).hexdigest() for x in
                 (o.initial_state,o.integer_marking,o.radius_return)}
        cp.save('restored_actual_single_marked_chart',dict(source_hashes=sources,chart=chart.stats(),
              physical_skin_D=rec['D'],physical_skin_reach=rec['whole_skin_reach'],native_curvature_checked=true is not None))
        all_rows=[]
        for cutoff in o.shape_cutoffs:
            spec=Spec(raw,cutoff,True)
            raw_n=np.cross(spec.val(o.chart_sampling,1,0),spec.val(o.chart_sampling,0,1)).reshape(-1,3)
            ori=float(np.sign(np.median(dot(raw_n,mesh.normal[fi]))))
            S=Surface(spec,o.training,ori,L);ref=Surface(spec,o.verification,ori,L)
            baseline=eval_geometry(ref,o.reach_stride)
            physical=match_source(spec,chart,ori,true,(c,q2),rec['whole_skin_reach'])
            cp.save('actual_new_smooth_immersion_against_saved_geometry',dict(cutoff=cutoff,
                    physical_C0_C1_cellwise_C2=physical,fresh_geometry=baseline))
            chord=choose_chord(S);goal=.6*rec['D']
            limit=o.training//2-2
            cart=prepare_columns(S,o.field_cutoff,limit,chord,'free_cartesian')
            modes_out=[]
            for kind in ('normal_CK','free_cartesian'):
                data=prepare_columns(S,o.field_cutoff,limit,chord,kind) if kind=='normal_CK' else cart
                x,stat=physical_fit(S,data,goal,o.regularization)
                U=from_coeff(form_coeff(x,data[1]),S.n,limit)
                w,ss=second_fit(S,U,cart,o.regularization)
                W=from_coeff(form_coeff(w,cart[1]),S.n,limit)
                du=ref.strain(U.val(ref.n,1,0),U.val(ref.n,0,1))
                vv,ww=ref.material_derivatives(U.val(ref.n,1,0),U.val(ref.n,0,1))
                second=ref.strain(W.val(ref.n,1,0),W.val(ref.n,0,1))+np.stack(
                     (dot(vv,vv),dot(ww,ww),np.sqrt(2)*dot(vv,ww)),axis=-1)
                rates=dict(quantiles_first_Gram_Frobenius=qtile(2*np.linalg.norm(du,axis=2)),
                       quantiles_second_Gram_Frobenius=qtile(np.linalg.norm(second,axis=2)),
                       actual_shape_normal_speed=qtile(abs(dot(ref.N,U.val(ref.n)))),
                       actual_new_smooth_field=kind,normal_speed_degrees=len(x))
                cp.save('new_global_physical_material_rate',dict(cutoff=cutoff,kind=kind,
                     true_chord_gauge=chord,fit=stat,second_order=ss,independent_rates=rates))
                if o.save_state:
                    where=Path(o.save_state);where.mkdir(parents=True,exist_ok=True)
                    np.savez_compressed(where/f'global_shape_{cutoff}_{kind}.npz',
                        initial_modes=spec.m,initial_coeff=spec.coeff,velocity_modes=U.m,velocity_coeff=U.coeff,
                        acceleration_modes=W.m,acceleration_coeff=W.coeff,L=L,normal_orientation=ori,
                        chord_labels=np.array([np.unravel_index(chord[i],(S.n,S.n)) for i in ('i','j')])/S.n)
                trials=[];bounds=path_bounds(spec,U,W,L,o.metric_enclosure_grid)
                for h in o.physical_steps:
                    trial=summary_step(ref,spec,U,W,ori,L,h,o.reach_stride,chord,S.n)
                    trial['fixed_full_continuous_path_metric_enclosure']=sandwich(bounds,h)
                    cp.save('true_smooth_candidate_complete_metric_and_global_radius_samples',
                            dict(cutoff=cutoff,kind=kind,finite=trial));trials.append(trial)
                modes_out.append(dict(kind=kind,linear=stat,second=ss,verified=rates,finite=trials))
            all_rows.append(dict(cutoff=cutoff,geometry=baseline,reference_comparison=physical,chord=chord,models=modes_out))
        result=dict(source_hashes=sources,options=vars(o),control=ctrl,states=all_rows,
                    science_ns=time.perf_counter_ns()-start)
        print(json.dumps(json_safe(result),sort_keys=True,allow_nan=False),flush=True)
    finally:
        cp.close();print('GLOBAL_SMOOTH_SHAPE_SCIENCE_NS',time.perf_counter_ns()-start,flush=True)


if __name__=='__main__':
    go()
