"""Physical bending at immutable world azimuths and simultaneous change of both material labels."""
import numpy as np
from scipy.linalg import lstsq
import r938_separate_true_cylindrical_shape_from_its_two_material_labels_with_clamped_curvature_controls as space
import r938_relax_the_two_wide_rim_collars_and_fit_the_pointwise_eliminated_horizontal_radius as collar
import r938_recover_both_cylindrical_curvature_jets_from_the_registered_azimuth_and_height as second

cyl=space.cyl
dot=collar.dot


def angles(f,a,b):
    return space.compose(f,a[...,None],b[...,None])


def first_product(x,y):
    return np.stack((x[0]*y[0],x[1]*y[0]+x[0]*y[1],x[2]*y[0]+x[0]*y[2]))


def first_axes(f,a,b,j):
    ids=(1,3,4) if j==0 else (2,4,5)
    v,s,u=f[list(ids)]
    return np.stack((v,s*a[1]+u*b[1],s*a[2]+u*b[2]))


def variations(surface,x,u,z,W,V,world):
    # Shape columns have the full six actual physical variations. For material
    # label columns only value and both first derivatives are used; no third
    # derivatives of the original surface are assumed.
    a,b=V['a'],V['phi'];S=surface.F[0].basis(a[0]/surface.L,b[0])
    val=np.empty((*W.shape,surface.n));val.fill(0.)
    for j in range(3):
        outer=cyl.multiply(V['shape_multiplier'][...,j,None],S)
        val[...,j,surface.parts[0]]=angles(outer,a,b)
    dlog=angles(cyl.multiply(V['log_multiplier'][...,None],S),a,b)
    de=np.zeros((*a[:3].shape,surface.n));dp=np.zeros_like(de)
    if world:return val,dlog,de,dp
    s0,u0=space.identity(x,u,surface.L)
    dz=surface.F[1].basis(s0[0]/surface.L,b[0])
    db=surface.F[2].basis(s0[0]/surface.L,u0[0])
    d=surface.F[1].field(s0[0]/surface.L,b[0],z[surface.parts[1]])
    da1=surface.L*angles(dz,s0,b)[:3]
    da2=surface.L*first_product(first_axes(d,s0,b,1)[...,None],db[:3])
    for j in range(4):
        f=V['outer'][...,j] if j<3 else V['original_height']
        fa=first_axes(f,a,b,0)[...,None];fb=first_axes(f,a,b,1)[...,None]
        one=first_product(fa,da1);two=first_product(fa,da2)+first_product(fb,db[:3])
        D=val[:3,...,j,:] if j<3 else de
        D[...,surface.parts[1]]=one;D[...,surface.parts[2]]=two
    dp[...,surface.parts[2]]=db[:3]
    return val,dlog,de,dp


def root_rows(root,V,de,dp,eps,radius,lam):
    G=root['reference_in_physical_coordinates'];K=root['inverse_register']
    q=root['window_lower'];E=V['eta'][0];a,b=collar.roots.base(q,E,lam)
    M=(1-eps)*G.copy();M[...,0,0]-=a;M[...,1,1]-=b
    eigen,vec=np.linalg.eigh(M);w=vec[...,0];Gw=np.einsum('...ij,...j->...i',G,w)
    Kw=np.einsum('...ij,...j->...i',K,w)
    dJw=np.stack((dp[1]*Kw[...,0,None]+dp[2]*Kw[...,1,None],
                  de[1]*Kw[...,0,None]+de[2]*Kw[...,1,None]),axis=-2)
    dG=-2*(1-eps)*np.einsum('...i,...in->...n',Gw,dJw)
    t=lam**2*E**2*q**(2*lam-2);Heta=-2*b*lam**2*E*q**(2*lam-2)/(1+t)
    den=2*q*w[...,0]**2+w[...,1]**2*b*(2*lam+(2-2*lam)*t/(1+t))/q
    dr=(dG-(Heta*w[...,1]**2)[...,None]*de[0])/den[...,None]
    M,dM,_=cyl.ceiling(E,radius,lam)
    v=q-np.exp(M);der=dr-(np.exp(M)*dM)[...,None]*de[0]
    valid=eigen[...,1]>1e-8*np.maximum(1.,np.abs(G).max(axis=(-2,-1)))
    return v,der,valid


def winning_branch(W,V,p,ps,pss,lam,root):
    B=second.branches(W,p,ps,pss,lam,root)
    scores=np.stack([r['slope_mismatch'] for r in B]);valid=np.isfinite(scores).all(axis=0)
    right=np.nan_to_num(scores[1])<np.nan_to_num(scores[0])
    def sel(key):
        l=B[0][key];r=B[1][key];mask=right.reshape(right.shape+(1,)*(l.ndim-right.ndim))
        return np.where(mask,r,l)
    h=sel('required_material_log_radius_hessian')
    err=sel('tangential_compatibility');gauss=sel('gauss_difference')
    rr=V['radius'];v=rr[0];lr=cyl.chain(rr,np.log(v),1/v,-1/v**2)
    return valid,sel('slope_mismatch'),err,gauss,h-lr[3:].transpose(1,2,0)


class Layout(collar.old.Layout):
    def __init__(self,surface,axes,hard,op,nx,nu,shift):
        super().__init__(surface.base,axes,hard,op,nx,nu,shift);self.s=surface
        self.x=np.unique(np.r_[self.x,op['physical_stations']])
        self.u=np.unique(np.r_[self.u,op['physical_angles']])
        rad=axes.at(self.x)[1];self.p=rad[0,:,None];self.ps=rad[1];self.pss=rad[2]
        self.n=len(self.x)*len(self.u)
    def read(self,z):
        W,V=self.s.fields(self.x,self.u,z);sample=self.values(W,self.choose(W))[1]
        root=collar.roots.read(W,self.p[:,0],self.ps,self.s.lam,self.s.radius,self.op['root_eps'])
        Y,P=self.s.fields(self.x,self.u,z,True);physical=self.values(Y,self.choose(Y))[1]
        valid,slope,err,gauss,dh=winning_branch(W,V,self.p[:,0],self.ps,self.pss,self.s.lam,root)
        def q(a):
            a=np.asarray(a);v=a[np.isfinite(a)]
            return [float(np.median(v)),float(v.max())] if v.size else None
        def site(a):
            ix=np.unravel_index(np.nanargmax(a),a.shape)
            return [float(self.x[ix[0]]),float(self.u[ix[1]])]
        Wk=np.max(abs(self.spectra(Y)[-2]),axis=0)
        return dict(material=sample,world=dict(kappa=physical['kappa'],balls=physical['balls'],support=physical['support'],
            min_area=physical['min_area'],max_norm=physical['max_norm'],peak=site(Wk)),
            radius=collar.root_summary(root),formal_simple=int(valid.sum()),formal_slope=q(slope),formal_orthogonal=q(abs(err)),
            formal_gauss=q(abs(gauss)),formal_required_minus_actual_logRss=q(abs(dh[...,0])),root_ball_site=site(root['center_ball_incompatible']))


class LeastSquares:
    def __init__(self,n):self.n=n;self.rows=[];self.rhs=[];self.groups={}
    def add(self,name,values,jac,target_weight,positive=False,mask=None):
        y=values.ravel();A=jac.reshape(-1,self.n)
        keep=np.isfinite(y)&np.all(np.isfinite(A),axis=1)
        if positive:keep&=y>0
        if mask is not None:keep&=mask.ravel()
        if not np.any(keep):return
        y=y[keep];A=A[keep]
        wt=np.broadcast_to(target_weight,values.shape).ravel()[keep]
        # Retain an RMS term and explicitly charge high residuals without replicating the mesh.
        mag=abs(y);am=mag.max()
        weight=wt*np.sqrt(1./len(y)+(mag/max(am,1e-12))**8/max(1.,np.sum((mag/max(am,1e-12))**8)))
        self.rows.append(A*weight[:,None]);self.rhs.append(-y*weight)
        self.groups[name]=dict(rows=int(len(y)),peak=float(am))


def proposal(work,z,stage):
    s=work.s;op=work.op;B=work.B;sys=LeastSquares(s.n)
    W,V=s.fields(work.x,work.u,z);dw,dh,de,dp=variations(s,work.x,work.u,z,W,V,False)
    cut=work.choose(W);rows=collar.signed_rows(work,W,np.moveaxis(dw,-1,0),cut)
    for idx,(key,val,J) in enumerate(rows):
        if key not in ('gram','phase'):continue
        norm=op['metric_weight'] if key=='gram' else op['phase_weight']
        sys.add(key+str(idx),val,np.moveaxis(J,0,-1),norm,True)
    rt=collar.roots.read(W,work.p[:,0],work.ps,s.lam,s.radius,op['root_eps'])
    wv,wj,wok=root_rows(rt,V,de,dp,op['root_eps'],s.radius,s.lam)
    sys.add('radius_above_ball',wv,wj,op['radius_weight'],True,wok)
    valid,mis,trans,gd,target=winning_branch(W,V,work.p[:,0],work.ps,work.pss,s.lam,rt)
    stability=1/(1+np.nan_to_num(mis)+np.max(np.abs(np.nan_to_num(trans)),axis=-1)+np.sqrt(np.abs(np.nan_to_num(gd))))
    for k in range(3):
        # This auxiliary fit freezes the register, uses only shape columns and
        # bounds the suggested second derivative when the formal branch is incompatible.
        shape=np.zeros((*valid.shape,s.n));shape[...,s.parts[0]]=dh[k+3]
        suggestion=np.clip(target[...,k],-op['formal_step'],op['formal_step'])
        sys.add('formal_log_radius_'+str(k),-suggestion,shape,op['formal_weight']*stability,False,valid)
    del rows,dw,dh
    Y,P=s.fields(work.x,work.u,z,True);dy,_,_,_=variations(s,work.x,work.u,z,Y,P,True)
    cuts=work.choose(Y);ys=collar.signed_rows(work,Y,np.moveaxis(dy,-1,0),cuts)
    for idx,(key,val,J) in enumerate(ys):
        if key=='curvature':weight=op['bending_weight'][stage%len(op['bending_weight'])]
        elif 'ball' in key:weight=op['ball_weight']
        else:continue
        sys.add(key+str(idx),val,np.moveaxis(J,0,-1),weight,True)
    A=np.vstack(sys.rows);b=np.concatenate(sys.rhs)
    # Physical second-jet cost controls weakly observed mixed directions,
    # especially the angular peaks between two close meridian knots.
    penalty=[]
    for k,sigma in enumerate(op['physical_damping']):
        J=dy[k].reshape(-1,s.n)
        penalty.append(J*(sigma/np.sqrt(len(J))))
    A=np.vstack((A,*penalty));b=np.pad(b,(0,sum(map(len,penalty))))
    col=np.maximum(np.linalg.norm(A,axis=0),op['minimum_column_norm'])
    J=A/col
    sol,_,rank,sv=lstsq(np.vstack((J,np.sqrt(op['damping'])*np.eye(s.n))),np.r_[b,np.zeros(s.n)],lapack_driver='gelsd')
    D=sol/col
    return D,dict(rows=len(A),columns=s.n,rank=int(rank),singular_extremes=[float(sv[-1]),float(sv[0])],groups=sys.groups,
        delta_quadratic_before=float(b@b),delta_quadratic_after=float(np.sum((A@D-b)**2)),world_shape_columns=s.F[0].n,
        material_latitude_columns=s.F[1].n,material_azimuth_columns=s.F[2].n,
        root_surface_differential_sites=int(wok.sum()),formal_sites=int(valid.sum()))
