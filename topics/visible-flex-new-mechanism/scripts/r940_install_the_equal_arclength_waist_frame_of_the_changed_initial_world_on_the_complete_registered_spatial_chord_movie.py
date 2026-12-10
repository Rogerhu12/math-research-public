"""Move the actual retained cap position through the frame of its own changing convex waist."""
import json,sys
from pathlib import Path
import numpy as np
import r940_change_the_registered_spatial_chord_endpoints_on_the_actual_cap_with_full_spline_second_difference_bounds_and_curvature_exchange as bank
from r940_install_the_actual_initial_third_waist_jet_on_every_phase_of_the_same_frozen_metric_cap_movie import (
    geometry,ellipse,normal_jet,outer_derivatives,vector,raw,normalized)
from r940_change_the_registered_spatial_chord_endpoints_on_the_actual_cap_with_full_spline_second_difference_bounds_and_curvature_exchange import (
    N,K,M,TAU,TIMES,at,map2,tensor,Points,Field,InitialMetric,World,read_state,diameter_radius,price)
def rad(term,u):
    # Derivatives here are with respect to the outward normal angle, not the material label.
    if hasattr(term,'k'):
        ang=u[:,None]*term.k;co=np.cos(ang);si=np.sin(ang)
        q=term.mu*np.stack((1.+co@term.a,-si@(term.k*term.a),-co@(term.k**2*term.a)))
    elif hasattr(term,'kernel'):
        j=np.floor(u/(np.pi/2)).astype(int);v=u-j*np.pi/2;sg=np.where(j%2==0,1.,-1.)
        a=np.where(j%2==0,v,np.pi/2-v)
        def leaf(offset):
            x=(a-offset)/term.eta;ok=abs(x)<1
            val=term.cum(np.clip(x,-1,1))-term.cum(-1.)
            return np.stack((val,np.where(ok,term.kernel(np.clip(x,-1,1))*sg/term.eta,0.),
                             np.where(ok,term.kernel.deriv()(np.clip(x,-1,1))/term.eta**2,0.)))
        q=term.M*(leaf(term.b)-leaf(term.a));q[0]+=term.r+term.M;q*=term.mu
    else:
        v=u[:,None]-term.angles
        q=np.stack(ellipse(np.cos(v),np.sin(v),term.weights[None,:],term.delta)).sum(axis=-1)
        q[0]+=term.radius
        return q
    if term.alpha<1:q=(1-term.alpha)*rad(term.old,u)+term.alpha*q
    return q
def frames(rim,u,t):
    p=rim.p;w=p.w
    if rim.W.q!=0 or np.any(rim.x):raise ValueError('unexpected initial support transition')
    C0=rim.rim(u,0.);Ct=rim.rim(u,t)
    n,l,ld,b0,b0d,r0=geometry(w,u)
    nt=-1j*Ct[:,1]/abs(Ct[:,1]);ang=np.angle(nt)%TAU
    v=ang+p.waist.inv(ang)
    for _ in range(4):
        z,_,_,b,_,_=geometry(w,v);v-=np.angle(z/nt)/b
    z,_,_,_,_,q=geometry(w,v)
    if max(abs(z-nt))>5e-12:raise ArithmeticError('new normal-angle lift')
    rt,rt1,rt2=(1-t)*q+t*rad(rim.terminal,ang)
    bt=l/rt;btd=ld/rt-l*l*rt1/rt**3
    if np.max(abs(Ct[:,2]-p.scale[0]*nt*(1j*ld-l*bt)))>2e-8:raise ArithmeticError('true new two-jet of the waist curve')
    r,r1,r2=r0;r1u=r1*b0;r2u=r2*b0**2+r1*b0d
    s=rt/r;ds=(rt1*bt-s*r1u)/r;dds=(rt2*bt*bt+rt1*btd-s*r2u-2*ds*r1u)/r
    normal=outer_derivatives(normal_jet(nt,bt,btd),normal_jet(n,b0,b0d))
    tangent=outer_derivatives(normal_jet(1j*nt,bt,btd),normal_jet(1j*n,b0,b0d))
    S=s[:,None,None];Su=ds[:,None,None];Suu=dds[:,None,None]
    A=tangent[0]+S*normal[0];A[:,2,2]=1
    Au=tangent[1]+Su*normal[0]+S*normal[1]
    Auu=tangent[2]+Suu*normal[0]+2*Su*normal[1]+S*normal[2]
    return [np.stack([vector(c[:,i]) for i in range(3)],axis=1) for c in (C0,Ct)]+[A,Au,Auu,vector(n),vector(nt)]
def transport(W,rim,t,y,v,co):
    Y,V,J,H=map2(y,v,at(t,W.F.mc));ang,ii=np.unique(TAU*V,return_inverse=True)
    g0,gt,A,A1,A2,n0,nt=[w[ii] for w in frames(rim,ang,t)]
    fw=W.F.W.p;w=Points(fw,Y,TAU*V).w
    true0=W.any(0.,np.c_[Y,V]).eval(co[0])[0];src=raw(w,true0)
    # Both flat components in this graph have zero z. The initial vertical coordinate is copied verbatim.
    d=src[:,0]-g0[:,0];du=src[:,2]-g0[:,1]
    dot=lambda mat,q:np.einsum('nij,nj->ni',mat,q)
    target=np.stack((gt[:,0]+dot(A,d),dot(A,src[:,1]),gt[:,1]+dot(A1,d)+dot(A,du),
                     dot(A,src[:,3]),dot(A1,src[:,1])+dot(A,src[:,4]),
                     gt[:,2]+dot(A2,d)+2*dot(A1,du)+dot(A,src[:,5]-g0[:,2])),axis=1)
    def sq(z):return z[:,:,None]*z[:,None,:]
    n_src=np.einsum('nij,nj->ni',src[:,1:3],n0)
    n_new=np.einsum('nij,nj->ni',target[:,1:3],nt)
    defect=(target[:,1:3]@target[:,1:3].swapaxes(-1,-2)-src[:,1:3]@src[:,1:3].swapaxes(-1,-2)-sq(n_new)+sq(n_src))
    error=float(np.max(abs(defect)))
    if error>4e-10:raise ArithmeticError(('normal Gram factorization of the changed true registered initial surface',error))
    # J/H act on (y,v), but all true six jets above act on (y,u) where u=2*pi*v.
    dunit=np.array([1.,TAU]);L=J*dunit[None,:,None]/dunit[None,None,:]
    LH=H*dunit[None,:,None]/np.array([1.,TAU,TAU**2])[None,None,:]
    X=target.copy()
    X[:,1:3]=L.swapaxes(-1,-2)@target[:,1:3]
    for k,(i,j) in enumerate(((0,0),(0,1),(1,1))):
        a,b=L[:,:,i].T;c,d=L[:,:,j].T
        X[:,3+k]=np.einsum('ni,nij->nj',np.stack((a*c,a*d+b*c,b*d),axis=1),target[:,3:])+np.einsum('ni,nij->nj',LH[:,:,k],target[:,1:3])
    return X,error
def blend(src,target,y,w,lo,hi):
    x=np.clip((y-lo)/(hi-lo),0.,1.);p=(1-x)**3*(1+3*x+6*x*x)
    dp=-30*x*x*(1-x)**2/(hi-lo);ddp=-60*x*(1-x)*(1-2*x)/(hi-lo)**2
    d=target-raw(w,src);q=p[:,None,None]*d
    q[:,1]+=dp[:,None]*d[:,0];q[:,3]+=2*dp[:,None]*d[:,1]+ddp[:,None]*d[:,0];q[:,4]+=dp[:,None]*d[:,2]
    return src+normalized(w,q)
def restore(root,aux):
    def read(n):return json.loads(next(aux.rglob(n)).read_text())
    ini,rim,tab,phi=read_state(root,aux)
    old=read('convex-hull-physical-initial-cap-and-corotated-full-movie-on-its-own-new-tensor.json')
    maps=read('positive-relative-two-shear-disk-maps-for-the-actual-released-initial-metric.json')
    mm=read('compact_waist_cap_world_jets_with_material_path_radius_and_physical_contacts.json')
    a=read('actual_shared_bounded_initial_material_field_with_a_fixed_terminal_physical_cap.json')
    save=read('actual_global_time_dependent_spline_worlds_with_all_marked_chord_and_boundary_energy_rows.json')
    if 'independent' not in save:raise ValueError('a genuinely inspected complete source is required')
    ac=np.array(old['coeff']);rule=old['rule']
    if maps['chosen']=='original':ac*=0.;rule=([0.,0.,1.],0.)
    F=Field(ini,rim,tab,phi,ac,rule,np.array(maps['coeff']),InitialMetric(ini,ac),np.array(mm['parent_polar']),np.array(mm['centers']))
    W=World(F,np.array(a['selected_local_coefficients']),np.array(a['coeff']))
    r,meta=diameter_radius(W.s);bank.RNEW=np.nextafter(float(r),np.inf)
    co=np.array(save['coeff'])
    if np.any(co[0]) or not np.array_equal(save['time'],TIMES):raise ValueError('new actual shared initial field or time bank is incompatible')
    return W,rim,co,tab,save
class Spliced:
    def __init__(self,W,rim,coeff,lo,hi):
        self.base=W;self.F=W.F;self.s=W.s;self.c=W.c;self.rim=rim;self.coeff=coeff
        self.lo=lo;self.hi=hi;self.cache={};self.errors=[]
    def point(self,t,y,v,parent=None):
        from copy import copy
        q=copy(self.base.any(t,np.c_[y,v])) if parent is None else copy(parent)
        q.z=q.eval(at(t,self.coeff))[0]
        use=np.flatnonzero(y<self.hi)
        if t!=0. and len(use):
            w=Points(self.F.W.p,y[use],TAU*v[use]).w
            target,err=transport(self.base,self.rim,t,y[use],v[use],self.coeff)
            self.errors.append(err)
            q.z=q.z.copy();q.z[use]=blend(q.z[use],target,y[use],w,self.lo,self.hi)
        return q
    def any(self,t,xy):
        xy=np.asarray(xy);key=(float(t),xy.tobytes())
        if key not in self.cache:
            if len(self.cache)>100:self.cache.clear()
            self.cache[key]=self.point(t,xy[:,0],xy[:,1])
        return self.cache[key]
class FullAudit(bank.Audit):
    def __init__(self,W,n,m,offset):
        self.W=W;self.save={};self.parent=bank.Audit(W.base,n,m,offset);self.g=self.parent.g
    def model(self,t):
        t=float(t)
        if t not in self.save:self.save[t]=self.W.point(t,self.g.y,self.g.v,self.parent.model(t))
        return self.save[t]
def scorefield(z,inv,r):
    g,_,n,k,_=tensor(z);eig=np.linalg.eigvalsh(inv@g@inv.swapaxes(-1,-2))
    return abs(eig-1).max(axis=1),r*abs(k).max(axis=1),z[:,0,2]-r*abs(n[:,2])
class CommonLengths:
    def __init__(self,W):self.W=W.F.W;self.field=W
    def tangents(self,y,v):
        F=self.field.F;pos,w0,w=self.W.world(y,TAU*v);X=raw(w,pos)
        base=X[:,1:3]*np.array([1.,TAU])[None,:,None];B=bank.basis(y,v)
        b=B[0]@F.O.rows
        T=(1-b[:,None,None])*base+np.stack([z@F.O.q for z in B[1:3]],axis=1)-np.stack([z@F.O.rows for z in B[1:3]],axis=1)[:,:,None]*X[:,0,None,:]
        J=np.broadcast_to(np.eye(2),(len(y),2,2));H=np.zeros((len(y),2,3))
        idx,val=bank.stencil(y,v,J,H,w)
        T+=np.einsum('nik,nkj->nij',val[:,1:3],self.field.s[idx])*np.stack((w[0],TAU*w[1]),axis=1)[:,:,None]
        return T
    def actual(self,y,v):
        T=self.tangents(y,v);return T@T.swapaxes(-1,-2),None
class Paths(bank.Graph):
    def __init__(self,W,data,order=12):
        self.W=W;p=data['coord'];edges=data['edges'];e=edges[np.all(edges>0,axis=1)]
        self.e=e-1;self.i,self.j=self.e.T;self.L=bank.lengths(CommonLengths(W.base),p,e,order)
        z=p[1:];self.y=np.maximum(0.,1.-np.sum(z*z,axis=1));self.y[self.y<1e-12]=0.
        self.v=np.arctan2(z[:,1],z[:,0])/TAU;self.pts={}
        zz,_=self.native(0.);self.lower=2*bank.RNEW*np.sin(np.minimum(np.pi/2,bank.mag(zz[self.i]-zz[self.j])/(2*bank.RNEW)))
def turn_profile(W,rim,indices,theta,alpha,length_ratio,material_angles=None):
    from scipy.optimize import linprog
    from scipy.special import comb
    from scipy.integrate import simpson
    def basis_control(u):
        q=np.sin(u)**2;d=6;j=np.arange(d+1)
        B=comb(d,j)*q[:,None]**j*(1-q[:,None])**(d-j)
        z=np.arange(d);C=comb(d-1,z)*q[:,None]**z*(1-q[:,None])**(d-1-z)
        Bj=d*(np.c_[np.zeros(len(u)),C]-np.c_[C,np.zeros(len(u))])
        return np.sin(2*u)[:,None]*B,2*np.cos(2*u)[:,None]*B+np.sin(2*u)[:,None]**2*Bj
    def intervals(lim,n):
        twist=np.linspace(-np.pi,np.pi,n);k=np.hypot(lim[:,None]/2,twist);active=k<np.pi
        d=np.cos(alpha[:,None]/2+twist);y=np.cos(k);s=np.divide(y,d,out=np.zeros_like(y),where=abs(d)>1e-14)
        lo=np.maximum(-1.,np.max(np.where(active&(d>1e-14),s,-np.inf),axis=1))
        hi=np.minimum(1.,np.min(np.where(active&(d< -1e-14),s,np.inf),axis=1))
        if np.any(lo>hi) or np.any(active&(abs(d)<=1e-14)&(y>2e-13)):return None
        high=np.maximum(abs(lo),abs(hi));low=np.maximum(0.,np.maximum(lo,-hi))
        return 2*np.arccos(np.clip(high,-1.,1.)),2*np.arccos(np.clip(low,-1.,1.))
    m=1+int(indices.max());u=TAU*np.arange(m)/m if material_angles is None else np.asarray(material_angles);uz=rim.rim(u,1.);un=np.angle(-1j*uz[:,1]);phi,_=basis_control(un)
    i,j=indices.T;sign=np.where(((u[j]-u[i])%TAU)<=np.pi+2e-13,1.,-1.)
    B=(phi[j]-phi[i])*sign[:,None];grid=np.linspace(0.,TAU,2053)
    # rho_t(theta)=(1-t)*rho_0(theta)+t*rho_1(theta) at each old normal angle.
    # The exact all-time radius inequality reduces to the two endpoint inequalities in theta.
    ar=np.linspace(0.,TAU,4097);_,D=basis_control(ar);rt=rim.p.scale[0]*rim.terminal.evaluate(ar)[2]
    AA=np.vstack((D,-D));bb=np.r_[rt/bank.RNEW-1.,np.full(len(ar),.9999999)]
    def solve(q,objective=None):
        box=intervals(q*length_ratio,513)
        if box is None:return None
        low,high=box
        sol=linprog(np.ones(B.shape[1]) if objective is None else objective,A_ub=np.vstack((AA,B,-B)),b_ub=np.r_[bb,high-theta,theta-low],
                    bounds=[(0.,.035)]*B.shape[1],method='highs')
        return sol.x if sol.success else None
    lo=0.;hi=1.25;coef=solve(hi)
    while coef is None and hi<10.:
        lo=hi;hi*=2.;coef=solve(hi)
    if coef is None:return dict(feasible=False,upper=hi)
    for _ in range(20):
        mid=(lo+hi)/2;c=solve(mid)
        if c is None:lo=mid
        else:hi=mid;coef=c
    # Independently price the new tangent field and both original waist witnesses.
    fine=np.linspace(0.,np.pi/2,4097)
    z=rim.rim(fine,1.);speed=abs(z[:,1]);ang=np.unwrap(np.angle(-1j*z[:,1]/speed));P,der=basis_control(ang);best=coef.copy()
    gain=simpson((speed*np.sin(ang))[:,None]*P,x=fine,axis=0)
    # Reinvest a small amount of the best angle margin to maximize a guaranteed signed width gain.
    limit=max(hi+2e-6,min(1.,hi+.035))
    more=solve(limit,-gain)
    if more is not None and gain@more>gain@coef+1.e-10:coef=more
    new=ang+P@coef
    old_shape=[simpson(speed*np.sin(ang),x=fine),simpson(speed*np.cos(ang),x=fine)]
    new_shape=[simpson(speed*np.sin(new),x=fine),simpson(speed*np.cos(new),x=fine)]
    db=((z[:,1].conj()*z[:,2]).imag/speed**2)*(1+der@coef)
    gap=limit if np.any(coef!=best) else hi
    passed=False
    for _ in range(14):
        b=intervals(gap*length_ratio,2049)
        trial=theta+B@coef
        if b is not None and np.max(np.maximum(b[0]-trial,trial-b[1]))<4e-9:passed=True;break
        gap+=.00002
    from fractions import Fraction
    from math import factorial,prod
    deg=len(coef)-1
    I=[Fraction((2**(deg-j+1))*factorial(deg),factorial(j)*prod(2*k+3 for k in range(j,deg+1))) for j in range(deg+1)]
    if sum(I)!=Fraction(2,3):raise ArithmeticError('true angular Bernstein width integrals')
    def floor(z):
        if hasattr(z,'k') or hasattr(z,'kernel'):
            num=z.radius if hasattr(z,'k') else z.r
            return z.alpha*z.mu*num+(1-z.alpha)*floor(z.old)
        return z.radius
    cr=rim.p.scale[0]*floor(rim.terminal);unit_width=sum(v*Fraction.from_float(float(c)) for v,c in zip(I,coef))
    slope=2*np.max(coef)+deg*np.max(abs(np.diff(coef)))
    return dict(feasible=True,coefficients=coef.tolist(),angle_argument='old outward normal angle at the same time and material',
                disk_radius_floor_from_actual_floating_parameters=cr,width_gain_per_unit_certified_terminal_radius=str(unit_width),
                maximum_absolute_extra_turn_derivative_bound=float(slope),smallest_frame_budget_coefficients=best.tolist(),sampled_budget=[lo,hi],
                macro_budget_window=limit,signed_width_gain_linear_sample=float(gain@coef),additional_signed_initial_displacement_budget=float((gain@coef)/.6),
                independent_budget=gap,independent_budget_passed=passed,initial_axes=old_shape,
                new_axes=new_shape,terminal_curvature_radius_sampled_minimum=float(np.min(speed/db)),
                minimum_turn_rate_on_independent_quadrant=float(db.min()),maximum_angle_change=float(np.max(P@coef)),
                scope='different physical waist candidate only; it has not replaced the completed registered cap field')
def phase_frame_bounds(W,rim,graph,data):
    # The initial LC parallel map is ordinary sphere transport on its measured Gauss path.
    p=data['coord'];edges=graph.e+1;bd=data['index']
    ids=np.flatnonzero(np.isin(edges[:,0],bd)&np.isin(edges[:,1],bd));I=edges[ids]
    u=np.arctan2(p[bd,1],p[bd,0])%TAU;inv={int(i):k for k,i in enumerate(bd)}
    steps=CommonLengths(W)
    def evaluate(n):
        omega=[];speeds=[];components=[];nzmax=0.;jump=0.
        s=np.linspace(0.,1.,n+1)
        for j in range(0,len(I),10):
            e=I[j:j+10];x=p[e[:,0],None,:]*(1-s[None,:,None])+p[e[:,1],None,:]*s[None,:,None]
            rr=np.sum(x*x,axis=2)
            if np.min(rr)<1e-14:raise ArithmeticError('an odd subdivision must avoid the material pole')
            y=np.maximum(0.,1.-rr);v=np.arctan2(x[:,:,1],x[:,:,0])/TAU
            T=steps.tangents(y.ravel(),v.ravel());N=np.cross(T[:,0],T[:,1]);N/=bank.mag(N)[:,None]
            N=N.reshape(len(e),len(s),3)
            tangent=T.reshape(len(e),len(s),2,3);dp=p[e[:,1]]-p[e[:,0]]
            dy=-2*np.einsum('nki,ni->nk',x,dp);dv=(x[:,:,0]*dp[:,None,1]-x[:,:,1]*dp[:,None,0])/(TAU*rr)
            vel=tangent[:,:,0]*dy[:,:,None]+tangent[:,:,1]*dv[:,:,None];speed=bank.mag(vel);vel/=speed[:,:,None]
            first=steps.W.p.w.curve((np.arctan2(p[e[:,0],1],p[e[:,0],0]))%TAU,1)
            true0=-1j*first/abs(first);signed=N[:,0,0]*true0.real+N[:,0,1]*true0.imag
            if min(abs(signed))<.999999:raise ArithmeticError('initial waist normal registration')
            N*=np.sign(signed)[:,None,None]
            ez=np.array([0.,0.,1.]);V=ez[None]-N[:,0,2,None]*N[:,0];V/=bank.mag(V)[:,None]
            vertical=[V.copy()]
            nzmax=max(nzmax,np.max(abs(N[:,[0,-1],2])))
            for k in range(n):
                x0,x1=N[:,k],N[:,k+1];co=np.einsum('ni,ni->n',x0,x1);rot=np.cross(x0,x1)
                if min(co)<-.96:raise ArithmeticError('underresolved initial normal arc')
                jump=max(jump,np.max(np.arccos(np.clip(co,-1.,1.))))
                h=np.cross(rot,V);V+=h+np.cross(rot,h)/(1+co[:,None]);vertical.append(V.copy())
            Z=ez[None]-N[:,-1,2,None]*N[:,-1];Z/=bank.mag(Z)[:,None]
            angle=np.arctan2(np.einsum('ni,ni->n',N[:,-1],np.cross(Z,V)),np.einsum('ni,ni->n',Z,V))
            omega.extend(angle);vert=np.stack(vertical,axis=1);side=np.cross(N,vert)
            components.extend(np.stack((np.einsum('nki,nki->nk',vert,vel),np.einsum('nki,nki->nk',side,vel),np.zeros_like(speed)),axis=2))
            speeds.extend(speed)
        return np.array(omega),nzmax,jump,np.array(components),np.array(speeds)
    w0,_,_,_,_=evaluate(31);w,err,jump,component,speeds=evaluate(95)
    if err>2e-7:raise ArithmeticError(('the actual rim normal is not horizontal',err))
    r=bank.RNEW;lim=graph.L[ids]/r;out=[];idx=np.array([[inv[int(i)],inv[int(j)]] for i,j in I])
    from scipy.spatial.transform import Rotation
    dt=(speeds[:,1:]+speeds[:,:-1])/(2*(speeds.shape[1]-1));rawlength=dt.sum(axis=1)
    frac=dt/rawlength[:,None];tau=np.c_[np.zeros(len(I)),np.cumsum(frac,axis=1)]
    def qmul(a,b):
        va=a[...,:3];vb=b[...,:3];a0=a[...,3:];b0=b[...,3:]
        return np.concatenate((a0*vb+b0*va+np.cross(va,vb),a0*b0-np.sum(va*vb,axis=-1,keepdims=True)),axis=-1)
    def fiber(s):
        z=np.zeros(s.shape+(4,));z[...,2]=np.sin(s);z[...,3]=np.cos(s);return z
    def rotate(z,v):
        h=np.cross(z[...,:3],v);return v+2*(z[...,3:]*h+np.cross(z[...,:3],h))
    def average(v):return np.sum(frac[...,None]*(v[:,:-1]+v[:,1:])/2,axis=1)
    for t in np.unique(np.r_[TIMES,np.linspace(0.,1.,13)]):
        z=rim.rim(u,float(t));nu=-1j*z[:,1]/abs(z[:,1])
        theta=abs(np.angle(nu[idx[:,1]]/nu[idx[:,0]]));a=abs(w)
        added=np.sqrt(a*(4*np.pi-a))-theta
        phi=a/2;B=[];phase_axes=np.linspace(-np.pi,np.pi,257)[None,:]
        for delta in (phi,phi+np.pi):
            x=np.broadcast_to(phase_axes,(len(phi),phase_axes.shape[1]))
            ar=np.arccos(np.clip(np.cos(theta/2)[:,None]*np.cos(x+delta[:,None]),-1,1))
            B.append(2*np.sqrt(np.maximum(0.,np.max(ar*ar-x*x,axis=1))))
        bridge=np.minimum(B[0],B[1]);req=np.maximum.reduce((theta,added,bridge));ii=(req/lim).argmax();kk=((req-theta)/lim).argmax()
        ng=vector(nu);ni,nj=ng[idx[:,0]],ng[idx[:,1]];up=np.broadcast_to(np.array([0.,0.,1.]),ni.shape)
        fij=np.cos(w)[:,None]*up+np.sin(w)[:,None]*np.cross(nj,up)
        frame=np.stack((up,np.cross(ni,up),ni),axis=-1);final=np.stack((fij,np.cross(nj,fij),nj),axis=-1)
        qb=Rotation.from_matrix(frame.swapaxes(-1,-2)@final).as_quat()
        chord=vector(z[idx[:,1],0]-z[idx[:,0],0]);rel=np.einsum('nji,nj->ni',frame,chord)/graph.L[ids,None]
        slips=[];ib=np.arange(len(I));axis=np.broadcast_to(phase_axes,(len(I),phase_axes.shape[1]))
        for sign in (-1.,1.):
            q=sign*qb;A=np.arccos(np.clip(q[:,3,None]*np.cos(axis)-q[:,2,None]*np.sin(axis),-1.,1.))
            v=A*A-axis*axis;sl=axis[ib,np.argmax(v,axis=1)];dead=2*np.sqrt(np.maximum(0.,v.max(axis=1)))>lim+1.e-7
            loss=np.full(len(I),-2.)
            for sigma in (np.zeros_like(sl),sl,np.clip(sl-.4,-np.pi,np.pi),np.clip(sl+.4,-np.pi,np.pi)):
                endq=qmul(q,fiber(sigma));A=np.arccos(np.clip(endq[:,3],-1.,1.));use=(A>2e-5)&(A<np.pi-2e-5)
                sa=np.maximum(np.sin(A),1e-7);u0=np.sin((1.-tau)*A[:,None])/sa[:,None];u1=np.sin(tau*A[:,None])/sa[:,None]
                k=np.hypot(lim/2.,sigma)
                bd0=u0*np.cos(np.minimum(np.pi,k[:,None]*tau))+u1*np.cos(np.minimum(np.pi,k[:,None]*(1-tau)))
                cc=2*np.sqrt(np.maximum(0.,1.-np.clip(bd0,0.,1.)**2))
                target=u1[:,:,None]*endq[:,None,:];target[:,:,3]+=u0
                target=qmul(target,fiber(-sigma[:,None]*tau));direction=rotate(target,component)
                diff=bank.mag(average(direction)-rel)-average(cc[:,:,None])[:,0]
                loss=np.maximum(loss,np.where(use,diff,-2.))
            slips.append(np.where(dead,np.inf,loss))
        bend=np.minimum(slips[0],slips[1]);jj=int(np.argmax(np.where(np.isfinite(bend),bend,-3.)))
        out.append(dict(t=float(t),maximum=float(req[ii]/lim[ii]),normal_angle_alone=float(np.max(theta/lim)),
                        position_bound_excess=float(bend[jj]) if np.isfinite(bend[jj]) else None,position_pair=I[jj].tolist(),
                        both_spin_lifts_excluded_by_length=int(np.sum(~np.isfinite(bend))),closed_great_circle=float(np.max(np.maximum(theta,added)/lim)),spinor_bound=float(np.max(bridge/lim)),
                        largest_addition=float((req[kk]-theta[kk])/lim[kk]),pair=I[ii].tolist(),pair_with_largest_addition=I[kk].tolist(),
                        length=float(graph.L[ids[ii]]),alpha=float(a[ii]),theta=float(theta[ii])))
    new_waist=turn_profile(W,rim,idx,theta,a,lim,u)
    return dict(paths=len(I),material_waist_vertex_indices=idx.tolist(),initial_parallel_angles=w.tolist(),initial_path_length_over_radius=lim.tolist(),terminal_normal_angles=theta.tolist(),new_curvature_profile=new_waist,length_difference_collocation_and_independent_Gauss=float(max(abs(rawlength-graph.L[ids]))),normal_closure_vertical=err,normal_mesh_jump=jump,angle_difference_two_meshes=float(max(abs(np.angle(np.exp(1j*(w-w0)))))),
                sampled_rows=out,scope='necessary for exact fixed g; no claim of a directed numerical bound or of connection stability at one ppm')
def linecheck(W,rim,t,co):
    y=np.array([.01212,.02813,.05109,.08433]);v=np.array([.00934,.23411,.47487,.72124])
    def vals(y,v):
        X,_=transport(W,rim,t,y,v,co);return X
    h=1.5e-6;x=vals(y,v);yp,ym=vals(y+h,v),vals(y-h,v);up,um=vals(y,v+h/TAU),vals(y,v-h/TAU)
    one=np.max(abs(np.stack(((yp[:,0]-ym[:,0]),(up[:,0]-um[:,0])),axis=1)/(2*h)-x[:,1:3]))
    two=np.max(abs(np.stack(((yp[:,1]-ym[:,1]),(up[:,1]-um[:,1]),(up[:,2]-um[:,2])),axis=1)/(2*h)-x[:,3:]))
    if one>2e-5 or two>1.5e-3:raise ArithmeticError(('Cartesian six-jet of the transported new rim',one,two))
    return [float(one),float(two)]
def height_support(e,ds,vertical,direction,eps):
    # e and ds are the eigenvalues and orthonormal eigendirections of the whitened horizontal metric.
    a,b=e.T;c=1-eps;d=1+eps;U=np.maximum(0.,d-a);V=np.maximum(0.,d-b)
    ok=(b>=c-2e-13)&(b<=d+2e-13);p,s=np.einsum('nij,ni->nj',ds,direction).T
    eigheight=np.einsum('nij,ni->nj',ds,vertical)
    p=p*np.where(eigheight[:,0]>=0,1.,-1.);s=abs(s)
    up=np.hypot(np.sqrt(U)*p,np.sqrt(V)*s);sol=up.copy()
    active=ok&(a<c);P=np.maximum(0.,c-a);Q=np.maximum(0.,b-c)
    seg=active&((Q<2e-14)|(V<2e-14))
    sol[seg]=p[seg]*np.sqrt(np.where(p[seg]>=0,U[seg],P[seg]))
    i=np.flatnonzero(active&~seg)
    if len(i):
        u,vv,pp,qq,xx,ss=U[i],V[i],P[i],Q[i],p[i],s[i]
        Y=np.sqrt(np.maximum(0.,u-pp)/(pp/qq+u/vv));good=xx>=0
        y=np.minimum(Y,vv*ss/np.maximum(up[i],1e-300))
        neg=~good;rat=ss[neg]*np.sqrt(qq[neg])/(-xx[neg]*np.sqrt(pp[neg]))
        den=np.sqrt(np.maximum(1e-300,(1-np.minimum(1.,rat))*(1+np.minimum(1.,rat))))
        y[neg]=np.where(rat>=1,Y[neg],np.minimum(Y[neg],np.sqrt(qq[neg])*rat/den))
        left=np.sqrt(pp*(1+y*y/qq));right=np.sqrt(u*np.maximum(0.,1-y*y/vv))
        sol[i]=xx*np.where(good,right,left)+ss*y
    return sol,ok,active
def height_basis(y,v,hi):
    from numpy.polynomial import Polynomial
    from math import comb
    s=np.clip(y/hi,0.,1.);on=(y>0)&(y<hi);p=Polynomial([0.,1.]);q=Polynomial([1.,-1.])
    r=[64*comb(4,j)*p**(j+3)*q**(7-j) for j in range(5)]
    g=[np.stack([f.deriv(i)(s)/hi**i for f in r],axis=1)*on[:,None] for i in range(3)]
    m=np.arange(1,8);a=TAU*v[:,None]*m;cs,sn=np.cos(a),np.sin(a)
    u=[np.c_[np.ones(len(v)),cs,sn],np.c_[np.zeros(len(v)),-m*sn,m*cs],np.c_[np.zeros(len(v)),-m**2*cs,-m**2*sn]]
    return np.stack([(g[i][:,:,None]*u[j][:,None,:]).reshape(len(v),-1) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))],axis=1)
def height_network(W,t,lo,hi,n=43):
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import bellman_ford,NegativeCycleError
    rs=np.unique(np.r_[np.linspace(0.,hi,9),lo]);ii,jj=np.meshgrid(np.arange(len(rs)),np.arange(n),indexing='ij')
    node=(ii*n+jj);edges=np.vstack((np.c_[node[:-1].ravel(),node[1:].ravel()],np.c_[node.ravel(),np.roll(node,-1,axis=1).ravel()]))
    x=edges[:,0];y=edges[:,1];Y=rs[x//n];v=(x%n)/n;dY=rs[y//n]-Y;du=((y%n)-(x%n))%n/n
    s,ww=np.polynomial.legendre.leggauss(5);s=(s+1)/2;ww=ww/2
    qy=Y[:,None]+dY[:,None]*s;qv=(v[:,None]+du[:,None]*s)%1
    q=W.any(t,np.c_[qy.ravel(),qv.ravel()]);z=q.z;T=q.inv@z[:,1:3];eh,axes=np.linalg.eigh(T[:,:,:2]@T[:,:,:2].swapaxes(-1,-2));vheight=T[:,:,2]
    # Evaluate directions in the g-orthonormal material frame, with the original units of v.
    w=Points(W.F.W.p,qy.ravel(),TAU*qv.ravel()).w
    dirs=np.stack((w[0]*np.repeat(dY,len(s)),TAU*w[1]*np.repeat(du,len(s))),axis=1)
    dirs=np.linalg.solve(q.inv.swapaxes(-1,-2),dirs[:,:,None])[:,:,0]
    qinv=abs(np.linalg.eigvalsh(T@T.swapaxes(-1,-2))-1).max(axis=1)
    bd=np.r_[node[0],node[-1]];xy=np.c_[rs[bd//n],(bd%n)/n];H=W.any(t,xy).z[:,0,2].copy();H-=H[0]
    # Prescribing only the waist and the outer circle permits every height change supported between them.
    count=node.size;start=np.r_[x,y,np.full(len(bd),count),bd];end=np.r_[y,x,bd,np.full(len(bd),count)]
    rows=[];potential=None
    for eps in np.unique(np.r_[1e-6,.001,.005,.02,.05,.1,.2,.35,.55,.75,min(.995,qinv.max()+1e-6)]):
        upper,ok,active=height_support(eh,axes,vheight,dirs,eps);back,_,_=height_support(eh,axes,vheight,-dirs,eps)
        inside=qinv<=eps-5e-10;vv=np.einsum('ni,ni->n',dirs,vheight)
        if inside.any() and max(np.max(vv[inside]-upper[inside]),np.max(-vv[inside]-back[inside]))>3e-8:
            raise ArithmeticError('height which satisfies the full tensor is outside the proposed support')
        info=dict(epsilon=eps,locally_empty=int((~ok).sum()),locally_active=int(active.sum()))
        if ok.all():
            costs=np.r_[upper.reshape(-1,len(ww))@ww,back.reshape(-1,len(ww))@ww,H,-H]
            # Floating cost allowance for an entirely numerical path diagnostic. No interval enclosure is implied.
            C=coo_matrix((costs+3e-10,(start,end)),shape=(count+1,count+1)).tocsr()
            try:
                dmax=bellman_ford(C,indices=count,directed=True);info['negative_cycle']=False
                if potential is None:
                    dmin=-bellman_ford(C.T.tocsr(),indices=count,directed=True)
                    potential=(.5*(dmax+dmin))[:count]
            except NegativeCycleError:info['negative_cycle']=True
        rows.append(info)
    coords=np.c_[np.repeat(rs,n),np.tile(np.arange(n)/n,len(rs))]
    old=W.any(t,coords).z[:,0,2].copy();old-=old[0]
    correction=np.zeros(75)
    if potential is not None and t!=0.:
        d=potential-old;B=height_basis(coords[:,0],coords[:,1],hi)
        # Fit the integrated potential with spatially clamped C2 functions and curvature regularization.
        A=np.vstack((B[:,0],.0015*B[:,3],.001*B[:,4],.003*B[:,5],.06*np.eye(75)))
        correction=np.linalg.lstsq(A,np.r_[d,np.zeros(len(A)-len(d))],rcond=2e-7)[0]
    return dict(time=t,actual_height_peak=float(max(qinv)),horizontal_pointwise_floor=float(max(abs(eh[:,1]-1))),trials=rows),correction
class Higher:
    def __init__(self,W,coef,amp):
        self.base=W;self.F=W.F;self.c=W.c;self.s=W.s;self.coef=coef;self.amp=amp;self.hi=W.hi;self.cache={}
    def changed(self,t,q,y,v):
        from copy import copy
        a=copy(q);a.z=q.z.copy()
        if t:
            ids=np.flatnonzero(y<self.hi)
            if len(ids):
                B=height_basis(y[ids],v[ids],self.hi);dz=(B@at(t,self.coef))*self.amp
                D=np.zeros((len(ids),6,3));D[:,:,2]=dz
                a.z[ids]+=normalized(Points(self.F.W.p,y[ids],TAU*v[ids]).w,D)
        return a
    def any(self,t,xy):
        xy=np.asarray(xy);return self.changed(t,self.base.any(t,xy),xy[:,0],xy[:,1])
class HeightAudit(bank.Audit):
    def __init__(self,W,base):
        self.W=W;self.base=base;self.g=base.g;self.save={}
    def model(self,t):
        t=float(t)
        if t not in self.save:
            q=self.base.model(t);self.save[t]=self.W.changed(t,q,q.y,q.v)
        return self.save[t]
class SameGraph(bank.Graph):
    def __init__(self,W,base):
        self.W=W;self.e=base.e;self.i=base.i;self.j=base.j;self.L=base.L;self.lower=base.lower;self.y=base.y;self.v=base.v;self.pts={}

def main(root,aux,out):
    W,rim,co,tab,save=restore(root,aux);r=bank.RNEW
    fd=linecheck(W,rim,.57,co)
    probe=np.array([.011,.051,.319,.657,.918]);uv=np.array([.13,.041,.35,.88,.592]);fast=CommonLengths(W).actual(probe,uv)[0]
    old=bank.InitialLength(W.F,W.s).actual(probe,uv)[0]
    if np.max(abs(fast-old))>8e-10:raise ArithmeticError("independent initial tangent and the true material path metric disagree")
    options=[(a,b) for a in (.003,.008,.017,.031,.049) for b in (.085,.13,.19,.27,.36) if b>2*a]
    nr=42;m=119;ys=np.unique(np.r_[0.,.0015,.003,.006,.009,.012,.02,.032,.045,.059,.085,.13,.19,.27,.36,(np.arange(nr)+.319)*.36/nr])
    yy,vv=np.meshgrid(ys,np.arange(m)/m,indexing='ij');vv[1::2]+=.39/m;y,v=yy.ravel(),vv.ravel()
    stats=np.zeros((1+len(options),4));stats[:,3]=np.inf;worst=np.zeros((len(stats),3));fac=0.;waist_jets=0.
    for t in np.unique(np.r_[TIMES,np.linspace(0.,1.,15),tab['time']]):
        t=float(t);src=W.any(t,np.c_[y,v]);z=src.eval(at(t,co))[0]
        w=Points(W.F.W.p,y,TAU*v).w
        dest,err=transport(W,rim,t,y,v,co);fac=max(fac,err)
        line=y==0.;waist_jets=max(waist_jets,float(np.max(abs(raw(w,z)[line]-dest[line]))))
        for j,opt in enumerate([None]+options):
            cand=z if opt is None or t==0. else blend(z,dest,y,w,*opt)
            g,k,mir=scorefield(cand,src.inv,r);s=[np.max(g),np.max(k),np.max(g[y<=.003]),np.min(mir)]
            if s[1]>stats[j,1]:idx=np.argmax(k);worst[j]=[t,y[idx],v[idx]]
            stats[j,:3]=np.maximum(stats[j,:3],s[:3]);stats[j,3]=min(stats[j,3],s[3])
        W.cache.clear();W.F.jet_cache.clear();W.F.any_cache.clear();W.F.O.fixed.clear()
    if waist_jets>8e-7:raise ArithmeticError(('the actual new free field would change the cylinder seam',waist_jets))
    # Select from the true competing global quantities. Every candidate has exactly the same outer world.
    adj=(np.maximum(stats[:,0],save['independent']['gram'])+3*np.maximum(0.,stats[:,1]-.993)
         +2*np.maximum(0.,-stats[:,3])+.2*stats[:,2])
    order=1+np.argsort(adj[1:]);best=int(order[0]);lo,hi=options[best-1]
    meta=dict(construction='transport the actual registered initial position and its changed equal-speed waist frame, followed by one fixed quintic transition',
              fd=fd,r=r,windows=[[0.,0.]]+[list(q) for q in options],screen=stats.tolist(),worst=worst.tolist(),baseline=save['independent'],
              selected=[lo,hi],angle_factorization_maximum=fac,boundary_two_jet_maximum=waist_jets)
    out.mkdir(exist_ok=True);dst=out/'waist_frame_of_the_changed_initial_metric_in_one_registered_global_cap_position.json'
    dst.write_text(json.dumps(meta));print('CHANGED TRUE WAIST DERIVATIVE, GRAM FACTORIZATION AND NEW FULL SIX-JET',fd,fac,waist_jets,flush=True)
    print('PHYSICAL WIDTH SELECTION ON THE ACTUAL COEFFICIENT WORLD',options[best-1],stats[0],stats[best],worst[0],worst[best],flush=True)
    data=np.load(next(aux.rglob('genuine-initial-material-paths-common-planar-waist-skeleton-and-integer-vector-flows.npz')))
    W.cache.clear();W.F.jet_cache.clear();W.F.any_cache.clear();W.F.O.fixed.clear()
    curved=Spliced(W,rim,co,lo,hi);G=Paths(curved,data);E=bank.MatrixEnergy(curved,26,69)
    normal_routes=phase_frame_bounds(W,rim,G,data);meta['initial_parallel_frame_and_all_terminal_normal_angles']=normal_routes
    dst.write_text(json.dumps(meta));print('COMPLETE NEW REGULAR WAIST NORMAL AND THE INITIAL MATERIAL PARALLEL VECTOR',
          normal_routes['paths'],normal_routes['angle_difference_two_meshes'],max(normal_routes['sampled_rows'],key=lambda a:a['maximum']),flush=True)
    A=FullAudit(curved,63,193,.387);kept={}
    for t,y,v in save['kept']:kept.setdefault(float(t),set()).add((y,v))
    zero=np.zeros_like(co);tt=np.unique(np.r_[TIMES,tab['time'],np.linspace(0.,1.,31)])
    res=A.aggregate(zero,tt,G,E,kept,True,20)
    if W.F.O.fixed:W.F.O.fixed.clear()
    curved.cache.clear();W.cache.clear()
    meta.update(independent=res,kept=[[t,*p] for t,loc in kept.items() for p in sorted(loc)],all_factorization_maximum=max([fac]+curved.errors));dst.write_text(json.dumps(meta))
    hc=[];hh=[]
    for t in TIMES:
        desc,corr=height_network(curved,float(t),lo,hi);hh.append(desc);hc.append(corr)
    hc=np.array(hc)
    meta.update(height_proposed_coefficients=hc.tolist(),height_network=hh);dst.write_text(json.dumps(meta))
    print('ORIENTED FINITE HEIGHT EXTENSION DIAGNOSTIC ON EACH TRUE HORIZONTAL PROJECTION',hh,flush=True)
    meta.update(independent=res,height_network=hh,kept=[[t,*p] for t,loc in kept.items() for p in sorted(loc)],
                all_factorization_maximum=max([fac]+curved.errors))
    dst.write_text(json.dumps(meta))
    # Reuse the measured outer geometry and all saved rejected focal addresses for every finite spatial move.
    trials=[]
    for f in (1.,.5,.25,.125,.0625,.03125):
        V=Higher(curved,hc,f);B=HeightAudit(V,A);sg=0.;sk=0.
        for t in tt:
            t=float(t);q=B.model(t).values(zero[0]);sg=max(sg,q['gram']);sk=max(sk,q['focus'])
        for t,coords in kept.items():
            q=V.any(t,sorted(coords)).values(zero[0]);sg=max(sg,q['gram']);sk=max(sk,q['focus'])
        trials.append((sg+3*max(0.,sk-.993),f,sg,sk))
        B.save.clear()
    meta['height_trials']=trials;meta['height_accepted']=False;dst.write_text(json.dumps(meta))
    m0=res['gram']+3*max(0.,res['focus']-.993)
    for merit,f,g,k in sorted(trials):
        if merit>=m0-1e-6 or g>res['gram']+.0001 or k>res['focus']+.0001:continue
        V=Higher(curved,hc,f);B=HeightAudit(V,A);GG=SameGraph(V,G);EE=bank.MatrixEnergy(V,26,69)
        candidate=B.aggregate(zero,tt,GG,EE,kept,True,20)
        meta['tested_height']=candidate
        if candidate['score']<res['score']-2e-6 and candidate['gram']<res['gram']+.0001 and candidate['focus']<res['focus']+.0001:
            meta.update(height_accepted=True,height_fraction=f,independent=candidate)
            res=candidate
        break
    meta['kept']=[[t,*p] for t,loc in kept.items() for p in sorted(loc)];dst.write_text(json.dumps(meta))
    print('COMPLETE NEW POSITION AND FIXED MATERIAL INITIAL METRIC INCLUDING ALL CURRENT NETWORK CHORDS AND BOUNDARY ENERGIES',
          res['gram'],res['focus'],res['contact'],res['network_peak'],res['energy_peak'],res['worst_focal'],flush=True)
if __name__=='__main__':main(*(Path(p) for p in sys.argv[1:4]))
