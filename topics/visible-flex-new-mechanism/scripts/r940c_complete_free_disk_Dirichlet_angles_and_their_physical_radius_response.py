"""Dirichlet elimination of both angular fields on one complete disk at a prescribed physical radius."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
from scipy.special import eval_jacobi
from r940c_quadratic_darboux_residual_and_consistent_spherical_direction_two_jets import dotjets,times,power
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def axes(center):
    e=np.array([0.,0.,1.24])-center;e/=np.linalg.norm(e)
    unit=np.eye(3)[np.argmin(abs(e))];a=unit-(unit@e)*e;a/=np.linalg.norm(a)
    return np.stack((a,np.cross(e,a),e))


def from_world(Y,c,E):
    Z=Y.copy();Z[:,0]-=c;R=power(dotjets(Z,Z),.5);P=times(power(R,-1.),Z)
    angle=P@E.T;den=-angle[:,:,2].copy();den[:,0]+=1.
    if np.min(den[:,0])<1e-10:raise ValueError('chosen held direction reached the free disk')
    return R,times(power(den,-1.),angle[:,:,:2])


def to_world(R,U,c,E):
    if np.min(R[:,0])<=0:raise ValueError('physical radius became nonpositive')
    r2=dotjets(U,U);div=r2.copy();div[:,0]+=1.
    ell=r2.copy();ell[:,0]-=1.
    P=times(power(div,-1.),np.concatenate((2.*U,ell[:,:,None]),axis=-1)@E)
    Y=times(R,P);Y[:,0]+=c;return Y


class DiskModes:
    """Polar forms of Cartesian polynomials, with value, gradient and Hessian zero on the held circle."""
    def __init__(self,radial,angular,windows=()):
        self.radial=radial;self.angular=angular;self.windows=tuple(windows)
        self.n=(radial+1)*(2*angular+1)+7*len(self.windows)
        self.labels=[(k,m,s) for k in range(radial+1) for m in range(angular+1) for s in range(2 if m else 1)]
    def read(self,x,p,two):
        # Use the bounded Jacobi formulas before forming products. No division by the disk radius occurs.
        x=np.asarray(x);s=2*x*x-1;a=1-x*x;mask=(x<=1)&(x>=0)
        w=a**3;d=-6*x*a*a;dd=-6*a*a+24*x*x*a
        out=[[] for _ in range(6 if two else 3)]
        for k in range(self.radial+1):
            v=eval_jacobi(k,0,0,s)
            z=.5*(k+1)*eval_jacobi(k-1,1,1,s) if k else np.zeros_like(x)
            t=.25*(k+1)*(k+2)*eval_jacobi(k-2,2,2,s) if k>1 else np.zeros_like(x)
            b=w*v;bx=d*v+w*z*4*x;bxx=dd*v+8*x*d*z+w*(16*x*x*t+4*z)
            for m in range(self.angular+1):
                h=x**m;hp=m*x**(m-1) if m else 0.;hpp=m*(m-1)*x**(m-2) if m>1 else 0.
                q=b*h;qp=bx*h+b*hp;qpp=bxx*h+2*bx*hp+b*hpp
                for trig,der in [(np.cos(m*p),-m*np.sin(m*p))]+([(np.sin(m*p),m*np.cos(m*p))] if m else []):
                    mats=(q*trig,qp*trig,q*der,qpp*trig,qp*der,-m*m*q*trig)
                    for col,values in zip(out,mats):col.append(values*mask)
        for center,halfwidth in self.windows:
            z=(x-center)/halfwidth;v=np.maximum(0.,1-z*z);w=v**3
            dw=-6*z*v*v/halfwidth;ddw=(-6*v*v+24*z*z*v)/halfwidth**2
            for m in range(4):
                for trig,der in [(np.cos(m*p),-m*np.sin(m*p))]+([(np.sin(m*p),m*np.cos(m*p))] if m else []):
                    mats=(w*trig,dw*trig,w*der,ddw*trig,dw*der,-m*m*w*trig)
                    for col,values in zip(out,mats):col.append(values)
        return [np.stack(y,axis=1) for y in out]


class PhysicalDisk:
    def __init__(self,base,mer,center,E,modes,co,preview=None):
        self.base=base;self.mer=mer;self.c=np.array(center);self.E=E;self.m=modes;self.co=co;self.preview=preview
    def six(self,k,t,p):
        y=self.base.six(k,t,p).copy()
        active=(t>1.13) if k=='upper-flat' else np.ones(len(t),dtype=bool)
        if not np.any(active):return y
        key=(k,id(t),id(p))
        if self.preview is not None and key in self.preview:
            cached=self.preview[key]
            if cached is None:
                x,dx,dxx=self.mer.chart(k,t[active]);R,U=from_world(y[active],self.c,self.E)
                v=self.m.read(x,p[active],True);v[3]=v[3]*dx[:,None]**2+v[1]*dxx[:,None]
                v[1]*=dx[:,None];v[4]*=dx[:,None];self.preview[key]=(R,U,v)
            else:R,U,v=cached
            a=np.stack([u@self.co for u in v],axis=1);y[active]=to_world(R+a[:,:,0],U+a[:,:,1:],self.c,self.E)
            return y
        x,dx,dxx=self.mer.chart(k,t[active]);out=y[active]
        R,U=from_world(out,self.c,self.E);pp=p[active];a=np.empty((len(pp),6,3))
        for lo in range(0,len(pp),1024):
            sl=slice(lo,lo+1024);v=self.m.read(x[sl],pp[sl],True)
            a[sl]=np.stack([b@self.co for b in v],axis=1)
        a[:,3]=a[:,3]*dx[:,None]**2+a[:,1]*dxx[:,None]
        a[:,1]*=dx[:,None];a[:,4]*=dx[:,None]
        y[active]=to_world(R+a[:,:,0],U+a[:,:,1:],self.c,self.E)
        return y


class Reference:
    def six(self,k,t,p):
        from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import reference
        return reference(k,t,p,True)


class Problem:
    @measured('C_conforming_disk_nodes_true_radius_metric_stereographic_hard_boundary_and_complete_triangles')
    def __init__(self,w,mer,c,modes,nr,nt):
        self.mer=mer;self.c=c;self.E=axes(c);self.modes=modes
        x=np.unique(np.r_[np.linspace(0.,1.,nr+1),mer.ends,1.]);x=x[np.r_[True,np.diff(x)>1e-9]]
        if x[-1]!=1.:x[-1]=1.
        p=2*np.pi*np.arange(nt)/nt;node_x=np.r_[0.,np.repeat(x[1:],nt)];node_p=np.r_[0.,np.tile(p,len(x)-1)]
        self.node_x,self.node_p=node_x,node_p
        xy=node_x[:,None]*np.column_stack((np.cos(node_p),np.sin(node_p)))
        tri=[];r=np.arange(nt);s=(r+1)%nt
        tri.append(np.stack((np.zeros(nt,dtype=int),1+r,1+s),axis=1))
        for i in range(1,len(x)-1):
            a=1+(i-1)*nt
            tri.extend((np.stack((a+r,a+nt+r,a+nt+s),axis=1),np.stack((a+r,a+nt+s,a+s),axis=1)))
        tri=np.concatenate(tri);K=xy[tri];cross=(K[:,1,0]-K[:,0,0])*(K[:,2,1]-K[:,0,1])-(K[:,1,1]-K[:,0,1])*(K[:,2,0]-K[:,0,0])
        if np.min(cross)<=0:raise ArithmeticError('nonpositive oriented disk triangle')
        self.area=cross/2;self.tri=tri
        self.grad=np.stack((np.roll(K[:,:,1],-1,axis=1)-np.roll(K[:,:,1],-2,axis=1),
                           np.roll(K[:,:,0],-2,axis=1)-np.roll(K[:,:,0],-1,axis=1)),axis=2)/cross[:,None,None]
        self.free=len(xy)-nt;self.n=len(xy);self.ring=nt
        z=K.mean(axis=1);xx=np.linalg.norm(z,axis=1);pp=np.arctan2(z[:,1],z[:,0]);self.x,self.p=xx,pp
        cs=np.cos(pp);sn=np.sin(pp);self.chart=np.stack((cs,sn,-sn/xx,cs/xx),axis=1).reshape(-1,2,2)
        Y,g=mer.read(w,xx,pp);R,U=from_world(Y,c,self.E);self.R=R[:,0]
        self.g=np.einsum('nik,ni,nil->nkl',self.chart,g,self.chart)
        self.v=np.einsum('ni,nij->nj',R[:,1:3],self.chart)
        M,X,P=modes.read(xx,pp,False);self.M=M
        self.D=np.einsum('nim,nij->njm',np.stack((X,P),axis=1),self.chart)
        Y,_=mer.read(w,node_x,node_p);_,U=from_world(Y,c,self.E);self.raw=U[:,0].copy()
        self.node_modes=modes.read(node_x,node_p,False)[0]
        boundary=self.raw[self.free:];loop=np.roll(boundary,-1,axis=0)
        self.boundary_signed=.5*np.sum(boundary[:,0]*loop[:,1]-boundary[:,1]*loop[:,0])
        if abs(self.boundary_signed)<1e-8:raise ValueError('degenerate held stereographic trace')
        self.total=np.sum(self.area);self.eyeR=np.linalg.inv(self.g)
        # The independently known rotational immersion realizes this same target. Its scalar distance is a
        # useful admissibility direction when the deformed radius consumes the whole available metric.
        V,_=mer.read(Reference(),xx,pp);V[:,0]-=c;rad=power(dotjets(V,V),.5)
        self.comparison_radius=rad[:,0];self.comparison_grad=np.einsum('ni,nij->nj',rad[:,1:3],self.chart)
    @measured('C_solve_both_true_radius_Dirichlet_coordinates_and_envelope_derivative_on_the_same_disk')
    def solve(self,co,derivatives=False):
        v=self.v+np.einsum('nim,m->ni',self.D,co);R=self.R+self.M@co
        den=1.-np.einsum('ni,nij,nj->n',v,self.eyeR,v)
        if den.min()<=2.e-5 or R.min()<=.01:
            return None,dict(positive=False,minimum_relative_radial_slack=float(den.min()),minimum_radius=float(R.min()))
        B=self.g-v[:,:,None]*v[:,None,:];mass=np.sqrt(np.linalg.det(B));inv=np.linalg.inv(B)
        A=inv*mass[:,None,None];X=self.grad
        stiffness=np.einsum('nit,nts,njs,n->nij',X,A,X,self.area)
        row=np.broadcast_to(self.tri[:,:,None],stiffness.shape);col=np.broadcast_to(self.tri[:,None,:],stiffness.shape)
        L=sparse.coo_matrix((stiffness.ravel(),(row.ravel(),col.ravel())),shape=(self.n,self.n)).tocsc()
        nb=self.free;W=self.raw.copy();factor=splu(L[:nb,:nb]);W[:nb]=factor.solve(-(L[:nb,nb:]@W[nb:]))
        gradw=np.einsum('nkd,nki->ndi',W[self.tri],X)
        zz=gradw@inv;e=np.sum(zz*gradw,axis=(1,2));energy=self.area@(mass*e)
        sign=np.sign(self.boundary_signed);det=sign*np.linalg.det(gradw);wmean=W[self.tri].mean(axis=1)
        need=mass/R**2;got=4.*det/(1+np.sum(wmean*wmean,axis=1))**2
        z=np.einsum('ndi,ni->nd',zz,v);vv=np.einsum('nij,nj->ni',inv,v)
        dJ=2*np.einsum('nd,ndi->ni',z,zz)-e[:,None]*vv
        cost_gradient=np.einsum('n,ni,nim->m',self.area*mass,dJ,self.D)
        # Derivative of the prescribed area density, under a radius change with the angular fields held at W.
        dlog=-np.einsum('ni,nim->nm',vv,self.D)-2*self.M/R[:,None]
        sine=1+np.sum(wmean*wmean,axis=1);metric_scale=4*R**2/sine**2
        angular=gradw.swapaxes(1,2)@gradw
        observed=v[:,:,None]*v[:,None,:]+metric_scale[:,None,None]*angular
        root=np.linalg.inv(np.linalg.cholesky(self.g))
        normalized=root@observed@root.swapaxes(1,2)-np.eye(2)
        def packed(h):
            return np.stack((h[:,0,0],np.sqrt(2.)*h[:,0,1],h[:,1,1]),axis=1)
        relative=packed(normalized);full=None;gram_columns=None
        boundary=W[nb:];tangent=.5*(np.roll(boundary,-1,axis=0)-np.roll(boundary,1,axis=0))
        quarter=sign*np.stack((-tangent[:,1],tangent[:,0]),axis=1)
        boundary_flux=L[nb:]@W;mis=boundary_flux+quarter;denom=boundary_flux-quarter
        size=np.maximum(1e-12,np.linalg.norm(tangent,axis=1))
        boundary_residual=mis/size[:,None];boundary_columns=None
        border_energy=float(np.sum(boundary*mis))
        bden=np.linalg.norm(denom,axis=1)
        boundary_dilation=float(np.max(np.linalg.norm(mis,axis=1)/bden)) if np.all(bden>1e-13) else None
        if derivatives:
            gram_columns=np.empty((len(R),3,self.modes.n))
            boundary_columns=np.empty((self.ring,2,self.modes.n))
            # Differentiate the same Dirichlet problem at its true solution. One factorization serves all columns.
            full=np.empty_like(self.M);cf=np.stack((gradw[:,1,1],-gradw[:,1,0],-gradw[:,0,1],gradw[:,0,0]),axis=1).reshape(-1,2,2)
            dr=1+np.sum(wmean*wmean,axis=1)
            for j in range(0,self.modes.n,8):
                sl=slice(j,min(j+8,self.modes.n));V=self.D[:,:,sl];width=V.shape[-1]
                dsharp=np.einsum('nij,njk->nik',inv,V)
                trace=np.einsum('ni,nik->nk',vv,V)
                along=np.einsum('ndi,nik->ndk',zz,V)
                flux=(-zz[:,:,:,None]*trace[:,None,None,:]+vv[:,None,:,None]*along[:,:,None,:]+
                      dsharp[:,None,:,:]*z[:,:,None,None])*mass[:,None,None,None]
                local=-np.einsum('nsi,ndik,n->nsdk',X,flux,self.area)
                rhs=np.zeros((self.n,2,width));np.add.at(rhs,self.tri.ravel(),local.reshape(-1,2,width))
                dW=np.zeros_like(rhs);dW[:nb]=factor.solve(rhs[:nb].reshape(nb,-1)).reshape(nb,2,width)
                # rhs is -(delta L)W, including its boundary entries. The prescribed boundary trace is fixed.
                dflux=(L[nb:]@dW.reshape(self.n,-1)).reshape(self.ring,2,width)-rhs[nb:]
                boundary_columns[:,:,sl]=dflux/size[:,None,None]
                dgrad=np.einsum('nsdk,nsi->ndik',dW[self.tri],X);dmean=dW[self.tri].mean(axis=1)
                ddet=sign*np.einsum('ndi,ndik->nk',cf,dgrad)
                dgot=4.*ddet/dr[:,None]**2-4.*got[:,None]*np.einsum('nd,ndk->nk',wmean,dmean)/dr[:,None]
                full[:,sl]=dgot/need[:,None]-(got/need)[:,None]*dlog[:,sl]
                relative_scale=2*self.M[:,sl]/R[:,None]-4*np.einsum('nd,ndk->nk',wmean,dmean)/dr[:,None]
                for col in range(width):
                    delta=dgrad[:,:,:,col];change=delta.swapaxes(1,2)@gradw+gradw.swapaxes(1,2)@delta
                    dv=V[:,:,col];variation=v[:,:,None]*dv[:,None,:]+dv[:,:,None]*v[:,None,:]
                    variation+=metric_scale[:,None,None]*(change+relative_scale[:,col,None,None]*angular)
                    gram_columns[:,:,j+col]=packed(root@variation@root.swapaxes(1,2))
        a=2*abs(self.boundary_signed);gap=energy-a
        if abs(border_energy-gap)>2e-8*max(1.,abs(energy),a):raise ArithmeticError('discrete Stokes and boundary flux fail to recover the excess')
        return (W,cost_gradient,dlog,(got-need)/need,full,relative,gram_columns,boundary_residual,boundary_columns),dict(positive=True,energy=float(energy),double_boundary_area=float(a),
            FEM_dirichlet_excess=float(gap),FEM_metric_Gram_peak=float(np.max(abs(np.linalg.eigvalsh(normalized)))),minimum_relative_radial_slack=float(den.min()),
            FEM_boundary_flux_energy=border_energy,lumped_boundary_dilation=boundary_dilation,
            FEM_normalized_boundary_Cauchy_rms=float(np.sqrt(np.mean(boundary_residual**2))),
            positive_jacobian_fraction=float(np.mean(det>0)),relative_spherical_density_rms=float(np.sqrt(np.mean(((got-need)/need)**2))),
            projected_FEM_signed_area=float(self.area@det),node_count=self.n,triangles=len(self.tri),directed_bound=False)


@measured('C_positive_radius_derivative_and_spherical_density_actual_disk_proposals')
def directions(disk):
    m=disk.modes.n;I=np.eye(m);gg=disk.eyeR;D=disk.D
    reg=np.einsum('n,nki,nkl,nlj->ij',disk.area,D,gg,D,optimize=True)
    # Each mode is a Cartesian polynomial on the entire material disk.
    ratio=np.diag(reg);reg+=np.diag(.0005+.007*ratio)
    coef=np.zeros(m);v=disk.v.copy()
    measure=disk.area/disk.total
    M=disk.M
    tangent=np.einsum('nim,nij,nj,n->m',D,gg,disk.comparison_grad-v,disk.area,optimize=True)
    tang=np.einsum('nim,nij,njk,n->mk',D,gg,D,disk.area,optimize=True)
    vmat=M.T@(measure[:,None]*M)
    comparison=np.linalg.solve(tang+vmat+.0018*reg+.00002*I,
        tangent+M.T@(measure*(disk.comparison_radius-disk.R)))
    trial_radii=[]
    for fraction in (0.,.18,.35,.55,.80,1.):
        q=fraction*comparison;t=v+np.einsum('nim,m->ni',D,q)
        norm=float(np.max(np.einsum('ni,nij,nj->n',t,gg,t)));positive=float(np.min(disk.R+M@q))>.01
        trial_radii.append(dict(fraction=fraction,maximum_squared_radius_gradient=norm,positive=positive))
    admiss=[k for k,z in enumerate(trial_radii) if z['positive'] and z['maximum_squared_radius_gradient']<.97]
    available=[k for k,z in enumerate(trial_radii) if z['positive']]
    if not available:return [],[dict(reference_radius_trials=trial_radii,reason='all six positive-radius trials failed')]
    picked=admiss[0] if admiss else min(available,key=lambda i:trial_radii[i]['maximum_squared_radius_gradient'])
    coef=trial_radii[picked]['fraction']*comparison
    # If the original R consumes too much of the fixed metric, reduce its measured gradient first.
    for i in range(7):
        d=v+np.einsum('nim,m->ni',D,coef);z=np.einsum('nij,nj->ni',gg,d)
        n=np.sqrt(np.maximum(0.,np.sum(z*d,axis=1)));idx=np.flatnonzero(n>.992)
        if not len(idx):break
        J=np.einsum('ni,nim->nm',z[idx]/n[idx,None],D[idx]);b=.986-n[idx]
        M=J.T@J+.0008*reg+.0001*I;new=np.linalg.solve(M,J.T@b-.0008*reg@coef)
        old=float(n.max());cands=[]
        for h in (1.,.65,.3,.13):
            q=coef+h*new;t=v+np.einsum('nim,m->ni',D,q);val=np.einsum('ni,nij,nj->n',t,gg,t)
            cands.append((float(val.max()),q))
        val,q=min(cands,key=lambda k:k[0])
        if val>=old*old:break
        coef=q
    item,info=disk.solve(coef,True);hist=[dict(origin=True,reference_radius_trials=trial_radii,**info)]
    if item is None:return [],hist
    W,gradient,dlog,dist,J,g0,dg,b0,db=item
    test=np.sin(np.arange(m)+.37)/np.sqrt(m);h=2e-6
    plus,rp=disk.solve(coef+h*test);minus,rm=disk.solve(coef-h*test)
    if plus is None or minus is None:return [],hist+[dict(signed_check="radius crossed the measured positivity bound")]
    fd=(plus[3]-minus[3])/(2*h);ad=J@test
    err=float(np.max(abs(fd-ad)/np.maximum(1.,abs(ad))))
    jfd=(rp["FEM_dirichlet_excess"]-rm["FEM_dirichlet_excess"])/(2*h)
    jerr=float(abs(jfd-gradient@test)/max(1.,abs(gradient@test)))
    gfd=(plus[5]-minus[5])/(2*h);ga=dg@test;gerr=float(np.max(abs(gfd-ga)/np.maximum(1.,abs(ga))))
    bfd=(plus[7]-minus[7])/(2*h);ba=db@test;berr=float(np.max(abs(bfd-ba)/np.maximum(1.,abs(ba))))
    hist.append(dict(signed_energy_derivative=jerr,signed_complete_spherical_density_derivative=err,signed_full_Gram=gerr,
                     signed_boundary_conormal_response=berr))
    if max(err,jerr,gerr,berr)>5e-4:return [],hist
    gstep=np.linalg.solve(reg+.0003*I,-gradient);stepn=max(float(np.max(abs(disk.M@gstep))),1e-9)
    gstep*=min(1.,.19/stepn)
    # Compare both terms by resolving each pair of harmonic fields at every proposed physical radius.
    weight=np.sqrt(disk.area/disk.total);C=weight[:,None]*dlog
    dstep=np.linalg.solve(C.T@C+.0007*reg+.00003*I,C.T@(weight*dist))
    stepn=max(float(np.max(abs(disk.M@dstep))),1e-9);dstep*=min(1.,.21/stepn)
    completeJ=weight[:,None]*J
    completeStep=np.linalg.solve(completeJ.T@completeJ+.001*reg+.00005*I,-completeJ.T@(weight*dist))
    move=max(float(np.max(abs(disk.M@completeStep))),1e-9);completeStep*=min(1.,.2/move)
    gf=np.linalg.norm(g0,axis=1);gw=weight*np.sqrt(.25+3*np.minimum(4.,gf/max(float(np.mean(gf)),.01))**2)
    G=(gw[:,None,None]*dg).reshape(-1,m);G0=(gw[:,None]*g0).ravel()
    gramStep=np.linalg.solve(G.T@G+.0012*reg+.00004*I,-G.T@G0)
    move=max(float(np.max(abs(disk.M@gramStep))),1e-9);gramStep*=min(1.,.26/move)
    bsize=np.linalg.norm(b0,axis=1);bw=np.sqrt((.3+np.minimum(4.,bsize/max(.02,float(np.mean(bsize))))**2)/disk.ring)
    B=(bw[:,None,None]*db).reshape(-1,m);br=(bw[:,None]*b0).ravel()
    bstep=np.linalg.solve(B.T@B+.25*(G.T@G)+.0012*reg+.00005*I,-B.T@br-.25*(G.T@G0))
    move=max(float(np.max(abs(disk.M@bstep))),1e-9);bstep*=min(1.,.27/move)
    opts=[('original admissible',coef)]
    if np.linalg.norm(comparison-coef)>1e-8:
        opts.extend(('exact-reference radius direction',coef+h*(comparison-coef)) for h in (.3,.67,1.))
    for h in (.20,.65,1.1):
        opts.extend((('energy',coef+h*gstep),('frozen angular density',coef+h*dstep),('complete spherical density',coef+h*completeStep),('complete Dirichlet three Gram',coef+h*gramStep),('hard boundary conormal',coef+h*bstep),('joint radial',coef+h*(.62*completeStep+.38*gstep))))
    fits=[]
    # The projection is a single C2 physical angular field, followed by the exact inverse stereographic chart.
    regf=.001*reg+.00001*I
    T=disk.node_modes;factor=np.linalg.cholesky(T.T@T+regf)
    for name,q in opts:
        z,rep=disk.solve(q);hist.append(dict(model=name,**rep))
        if z is None:continue
        W=z[0];delta=W-disk.raw
        rhs=T.T@delta;co=np.linalg.solve(factor.T,np.linalg.solve(factor,rhs))
        residual=T@co-delta
        degree=np.max(np.linalg.norm(residual,axis=1))
        params=np.column_stack((q,co));fits.append((params,dict(radial=name,maximum_angular_fit_error=float(degree),**rep)))
    return fits,hist
