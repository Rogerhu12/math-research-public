"""Two-jet radius compatibility, actual angular branch transport and a clamped scalar radius fit."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import lstsq
from r935_gauss_principal_pairs_and_joint_cartesian_jet_recovery import curvature_pair
from r935_cylindrical_radius_and_two_periodic_closure_equations import Table


def covariant(f,material,y):
    D,Dy,Dyy,m,my=material.radial_data(y)
    r,ry,rp,ryy,ryp,rpp=f
    h11=(ryy-ry*my/m)/m**2
    h12=(ryp-rp*Dy/D)/(m*D)
    h22=(rpp+ry*D*Dy/m**2)/D**2
    H=np.stack((h11,h12,h12,h22),axis=-1).reshape(-1,2,2)
    v=np.stack((ry/m,rp/D),axis=-1);d=1-np.sum(v*v,axis=1)
    if min(d)<=0 or min(r)<=0:raise ArithmeticError('nonpositive physical reduced metric at a sampled point')
    k=np.eye(2)[None]-v[:,:,None]*v[:,None,:];L=np.linalg.cholesky(k);invL=np.linalg.inv(L)
    K=-(Dyy*m-Dy*my)/(D*m**3)
    Hk=invL@H@invL.transpose(0,2,1)
    defect=Hk+(r*(K-np.linalg.det(Hk)))[:,None,None]*np.eye(2)
    return H,L,K,d,defect,np.stack((m,D),axis=1)


def scalar_six(table,y,p):
    return [table.values(y,p,i,j) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]


class RadiusSpace:
    def __init__(self,C,stride,mode):
        inds=np.unique(np.r_[np.arange(0,len(C.y)-1,stride),len(C.y)-1]);x=C.y[inds]
        knots=np.r_[[x[0]]*3,x,[x[-1]]*3]
        n=len(knots)-4
        if n<=6 or 2*mode+1>len(C.p):raise ValueError('clamped radial basis too small or unresolved Fourier modes')
        self.spline=BSpline(knots,np.eye(n)[:,3:-3],3,extrapolate=False)
        self.j=np.arange(1,mode+1);self.count=(n-6)*(2*mode+1)
    def values(self,y,p,dy,dp):
        y,p=np.broadcast_arrays(y,p);shape=y.shape
        f=p.ravel()[:,None]*self.j+dp*np.pi/2
        h=np.concatenate((np.full((y.size,1),float(dp==0)),np.cos(f)*self.j**dp,np.sin(f)*self.j**dp),axis=1)
        z=self.spline(y.ravel(),dy)
        return (z[:,:,None]*h[:,None,:]).reshape(*shape,self.count)
    def table(self,C,q):
        y,p=np.meshgrid(C.y,C.p,indexing='ij')
        jets=np.stack([self.values(y,p,i,0)@q for i in range(3)],axis=1)
        return Table.from_grid(C.y,jets)


def radius_data(C,tab,yy,pp):
    y=yy.ravel();p=pp.ravel();f=scalar_six(tab,y,p)
    return f,covariant(f,C.F,y)


def unit(v):
    return v/np.maximum(1.e-15,np.linalg.norm(v,axis=-1,keepdims=True))


def null_choices(M):
    l,E=np.linalg.eigh(M);gap=l[:,1]-l[:,0]
    adm=(l[:,0]<=0)&(l[:,1]>=0)
    root=np.zeros((len(l),2));other=gap>0
    root[other,0]=np.sqrt(np.clip(l[other,1]/gap[other],0,1))
    root[other,1]=np.sqrt(np.clip(-l[other,0]/gap[other],0,1))
    fixed=np.argmin(abs(l),axis=1)
    use=(~adm)|(~other);root[use]=np.eye(2)[fixed[use]]
    aa=root[:,0,None]*E[:,:,0];bb=root[:,1,None]*E[:,:,1]
    return l,adm,np.stack((aa+bb,aa-bb,-aa-bb,-aa+bb),axis=1)


def old_coframes(S,C,yy,pp,L,scale):
    y=yy.ravel();p=pp.ravel()
    X=S.orbit(y,p,0.)['six'];h=X[:,0,:2]-C.o
    if np.min(np.linalg.norm(h,axis=1))<=0:raise ArithmeticError('physical seed touches the chosen cylindrical axis')
    T=X[:,1:3]/scale[:,:,None];t=unit(np.stack((-h[:,1],h[:,0]),axis=1))
    dz=T[:,:,2];angle=np.einsum('nki,ni->nk',T[:,:,:2],t)
    A=unit(np.linalg.solve(L,dz[...,None])[...,0])
    B=unit(np.linalg.solve(L,angle[...,None])[...,0])
    return A,B


def quarter(a):
    return np.stack((-a[...,1],a[...,0]),axis=-1)


def circulation(S,C,tab,ys,ps,return_fields=False):
    yy,pp=np.meshgrid(ys,ps,indexing='ij');f,(H,L,K,d,M,scale)=radius_data(C,tab,yy,pp)
    l,adm,allU=null_choices(M);old,_=old_coframes(S,C,yy,pp,L,scale)
    zero=np.max(abs(l),axis=1)==0
    if np.any(zero):
        u=old[zero].copy()
        u[np.linalg.norm(u,axis=1)<.5]=[1.,0.]
        allU[zero]=np.stack((u,quarter(u),-u,-quarter(u)),axis=1)
    # A four-state periodic dynamic program fixes the whole loop, including its seam.
    # A preceding radial loop supplies an orientation tether. Degenerate or missing lines stay explicitly flagged.
    nr,na=yy.shape;choices=allU.reshape(nr,na,4,2);old=old.reshape(nr,na,2)
    selected=np.empty((nr,na,2));ar=np.arange(4)
    for i in range(nr):
        u=choices[i];bias=.1*np.sum((u-old[i,:,None])**2,axis=-1)
        if i:bias+=np.sum((u-selected[i-1,:,None])**2,axis=-1)
        best=np.inf;path=None
        for first in range(4):
            cost=np.full(4,np.inf);cost[first]=bias[0,first];parents=[]
            for j in range(1,na):
                c=cost[:,None]+np.sum((u[j-1,:,None,:]-u[j,None,:,:])**2,axis=-1)
                route=np.argmin(c,axis=0);cost=c[route,ar]+bias[j];parents.append(route)
            c=cost+np.sum((u[-1]-u[0,first])**2,axis=-1);last=int(np.argmin(c))
            if c[last]<best:
                best=c[last];rev=[last]
                for parent in reversed(parents):rev.append(int(parent[rev[-1]]))
                path=rev[::-1]
        selected[i]=u[np.arange(na),path]
    u=selected.reshape(-1,2);a=np.einsum('nij,nj->ni',L,u)*scale
    b=np.einsum('nij,nj->ni',L,quarter(u))*scale/f[0][:,None]
    def sums(v):
        v=v.reshape(nr,na,2);dr=np.diff(ys)[:,None]
        radial=dr*(v[:-1,:,0]+v[1:,:,0])/2
        angular=(2*np.pi/na)*(v[:,:,1]+np.roll(v[:,:,1],-1,axis=1))/2
        circ=radial+angular[1:]-np.roll(radial,-1,axis=1)-angular[:-1]
        return angular.sum(axis=1),circ
    A,a0=sums(a);B,b0=sums(b)
    lower=L@quarter(u)[...,None];qq=lower@lower.transpose(0,2,1)
    II=(H-qq/f[0][:,None,None])/np.sqrt(d)[:,None,None]
    eig=np.linalg.eigvalsh(II);m=np.where(adm,0,np.min(abs(l),axis=1))
    j=int(np.argmax(m))
    record=dict(samples=int(yy.size),strictly_definite_points=int(np.sum(~adm)),
        numerically_zero_form=int(np.sum(np.max(abs(l),axis=1)==0)),minimum_reduced_margin=float(min(d)),
        sampled_null_clearance_peak=float(m[j]),worst_material=[float(yy.ravel()[j]),float(pp.ravel()[j])],
        max_selected_abs_principal=float(np.max(abs(eig))),height_period_range=[float(A.min()),float(A.max())],
        angle_period_minus_turn_range=[float(B.min()-2*np.pi),float(B.max()-2*np.pi)],
        peak_cell_integrals=[float(np.max(abs(a0))),float(np.max(abs(b0)))],
        adjacent_direction_jumps=[float(np.max(np.linalg.norm(np.diff(selected,axis=0),axis=-1))),
            float(np.max(np.linalg.norm(selected-np.roll(selected,1,axis=1),axis=-1)))],
        tested_orientation=1,includes_fallback_directions=bool(np.any(~adm)),
        certifies_continuum=False)
    if return_fields:return record,a,b
    return record


def correction(S,C,tab,space,ys,ps,cap,cfg):
    yy,pp=np.meshgrid(ys,ps,indexing='ij');y=yy.ravel();p=pp.ravel()
    f,(H,L,K,d,M,scale)=radius_data(C,tab,yy,pp);l,adm,uu=null_choices(M)
    n=len(y);root=np.sqrt(d)[:,None,None];r=f[0][:,None,None]
    _,t=old_coframes(S,C,yy,pp,L,scale)
    old=t.copy();old[np.linalg.norm(old,axis=1)<.5]=[0.,1.]
    requested=cap;cap=max(cap,float(np.nextafter(np.sqrt(np.max(abs(K))),np.inf)))
    choices=[old,quarter(uu[:,0]),quarter(uu[:,1])]
    for theta in np.pi*np.arange(cfg['directions'])/cfg['directions']:
        choices.append(np.broadcast_to([np.cos(theta),np.sin(theta)],(n,2)))
    best=np.full(n,np.inf);target=np.empty_like(H)
    for z in choices:
        q=np.einsum('nij,nj->ni',L,z);A=q[:,:,None]*q[:,None,:]/r
        eig,V=np.linalg.eigh((H-A)/root)
        fixed=curvature_pair(eig,K,cap);recon=root*((V*fixed[:,None,:])@V.transpose(0,2,1))+A
        err=np.sum((recon-H)**2,axis=(1,2))
        score=err+cfg['orientation_tether']*np.maximum(0,1-np.sum(z*old,axis=1)**2)
        k=score<best;target[k]=recon[k];best[k]=score[k]
    R=target-H;D,Dy,_,m,my=C.F.radial_data(y)
    ay=space.values(y,p,1,0);ap=space.values(y,p,0,1)
    h11=(space.values(y,p,2,0)-ay*(my/m)[:,None])/m[:,None]**2
    h12=(space.values(y,p,1,1)-ap*(Dy/D)[:,None])/(m*D)[:,None]
    h22=(space.values(y,p,0,2)+ay*(D*Dy/m**2)[:,None])/D[:,None]**2
    w=np.repeat(np.gradient(ys),len(ps))*D*m;w/=w.sum()
    w*=1+np.minimum(7,best/max(1.e-14,float(w@best)));w=np.sqrt(w/w.sum())
    A=np.vstack([w[:,None]*h11,np.sqrt(2)*w[:,None]*h12,w[:,None]*h22,
                 cfg['slope_penalty']*w[:,None]*ay/m[:,None],cfg['slope_penalty']*w[:,None]*ap/D[:,None],
                 np.eye(space.count)*cfg['damping']])
    b=np.r_[w*R[:,0,0],np.sqrt(2)*w*R[:,0,1],w*R[:,1,1],np.zeros(2*n+space.count)]
    dx,_,rank,singular=lstsq(A,b,lapack_driver='gelsd')
    clip=min(1.,cfg['trust']/max(np.max(abs(dx)),1.e-14));dx*=clip
    return space.table(C,dx),dict(control_count=space.count,fit_rank=int(rank),singular_range=[float(singular[-1]),float(singular[0])],
                                 requested_principal_cap=float(requested),used_principal_cap=float(cap),
                                 relaxed_for_intrinsic_curvature=bool(cap>requested),trust_factor=float(clip),current_fit=float(b@b),predicted_fit=float(np.sum((A@dx-b)**2)),
                                 strict_definite_points=int(np.sum(~adm)),radius_controls=dx.tolist())

def matched(C,S,params):
    xy=C.old[:,:,0,:2]-C.o;xyy=C.old[:,:,1,:2]
    rr=np.linalg.norm(xy,axis=2)
    if min(rr.ravel())<=0:raise ArithmeticError('physical radius vanishes before matching its two ports')
    e=xy/rr[:,:,None];ry=np.sum(e*xyy,axis=2)
    ryy=np.sum(e*C.old[:,:,3,:2],axis=2)+(np.sum(xyy**2,axis=2)-ry**2)/rr
    true=np.stack((rr,ry,ryy),axis=1)
    y,p=np.meshgrid(C.y,C.p,indexing='ij');base=np.stack([C.r.values(y,p,i) for i in range(3)],axis=1)
    frac=params['port_width'];length=C.y[-1]
    if not 0<frac<.25:raise ValueError('incompatible two collar widths')
    def rim(t,sign):
        u=np.clip((t-frac/3)/(2*frac/3),0,1);a=1/(length*2*frac/3)
        return 1-u**3*(10-15*u+6*u*u),-sign*a*30*(u*(1-u))**2,-a*a*60*u*(1-u)*(1-2*u)
    left=rim(C.y/length,1);right=rim(1-C.y/length,-1)
    w,wy,wyy=(np.asarray(a+b)[:,None] for a,b in zip(left,right,strict=True))
    d=true-base
    base[:,0]+=w*d[:,0];base[:,1]+=wy*d[:,0]+w*d[:,1]
    base[:,2]+=wyy*d[:,0]+2*wy*d[:,1]+w*d[:,2]
    # Keep each exact binary physical nodal triple instead of adding it back through cancellation.
    on=(C.y/length<=frac/3)|(1-C.y/length<=frac/3)
    base[on]=true[on]
    return Table.from_grid(C.y,base)


def repaired_routes(S,params,profiles,limits,cap):
    from r935_genuine_free_cap_flux_and_two_rim_harmonic_reconstruction import build_radius
    from r935_shared_radius_nodal_jets_and_exact_quarter_turn_definiteness import certificates
    from r935_integrate_radius_null_directions_in_the_two_actual_boundary_potentials import all_routes
    C=build_radius(S,params);C.r=matched(C,S,params)
    def exact(t):
        return S.book.unit('two real polynomial material definitions and exact two-jet radius elimination at quarter turns',
              [C.F.tag(),table_id(t)],lambda:certificates(t,C.F))
    base=C.r;space=RadiusSpace(C,params['stride'],params['fourier_modes'])
    grids=[]
    for nr,na,yo,po in params['repair_meshes']:
        # Both boundary circles and all angular sectors participate in the loop and period reads.
        ys=(np.r_[0.,(np.arange(nr-1)+yo)/(nr-1),1.]*C.y[-1])
        ps=(np.arange(na)+po)*2*np.pi/na;grids.append((ys,ps))
    py,p0=grids[0];seq=[];requested=[]
    def observe(tab):
        return [circulation(S,C,tab,y,p) for y,p in grids]
    def merit(data):
        def value(v):
            peak=v['sampled_null_clearance_peak']
            excess=max(0,v['max_selected_abs_principal']/cap-1)
            cells=sum(v['peak_cell_integrals'])
            cp=max(abs(x) for x in v['angle_period_minus_turn_range'])
            hp=max(abs(x) for x in v['height_period_range'])
            return peak+params['curvature_weight']*excess+params['loop_weight']*(cells+cp+hp)
        return max(value(v) for v in data)
    try:baseline=observe(base)
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
        return [],dict(no_regular_two_port_radius=repr(e),end=float(C.y[-1]))
    seq.append(dict(stage='physical two-rim radius before repair',reads=baseline,exact=exact(base)))
    old=base;oldscore=merit(baseline);best_physical=None
    for it in range(params['repair_rounds']):
        direction,fit=correction(S,C,old,space,py,p0,cap,params);best=None
        for f in params['repair_fractions']:
            tab=Table(C.y,old.c+f*direction.c)
            try:v=observe(tab)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
                seq.append(dict(it=it,fraction=f,error=repr(e)));continue
            score=merit(v);seq.append(dict(it=it,fraction=f,reads=v,score=score,
                                           radius_table_identity=table_id(tab)))
            if best is None or score<best[0]:best=(score,tab)
            if best_physical is None or score<best_physical[0]:best_physical=(score,tab)
        seq.append(dict(it=it,fit=fit))
        if best is None or best[0]>=oldscore:break
        oldscore,old=best
    # Replay the best changed table even when its surrogate merit loses. Physical acceptance is independent.
    if best_physical is not None:requested.append(('changed shared scalar Hessian',best_physical[1]))
    if params.get('include_matched_initial',False) or not requested:requested.append(('matched input radii',base))
    out=[]
    for name,tab in requested:
        C.r=tab
        try:
            options=all_routes(S,C,params,profiles,limits)
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            seq.append(dict(reconstruction=name,error=repr(e)));continue
        for T,d,info in options:
            info.update(radius_reconstruction=name,radius_table_identity=table_id(tab),radius_curve_bound=cap,exact_nodal_test=exact(tab))
            out.append((T,d,info))
    return out,dict(original_table=table_id(base),samples=seq,selected=[(n,table_id(t)) for n,t in requested],
                    scalar_controls=space.count,curvature_cap=cap)


def table_id(tab):
    from r885_complete_named_scientific_operands import aid
    return [aid(tab.y),aid(tab.c.real),aid(tab.c.imag)]
