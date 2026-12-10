"""Accepted radial changes of the actual fifth waist movie, with one induced initial metric."""
from fractions import Fraction
from itertools import combinations, product
from math import isqrt
from pathlib import Path
import json
import sys
import numpy as np
from scipy.optimize import linprog, lsq_linear
from r940_move_the_shared_initial_metric_and_true_moving_caps_by_horizontal_contractions_toward_multiple_actual_reflected_vertical_fibers import (
    restore, make_fields, DiskWorld, DiskAudit, PhysicalHeight, HeightProfile, bank, at, TIMES, TAU, Points, tensor,
    WaistContacts, boundary_path_envelope, reach_route_cloud, AnchorField, FiberWorld, FiberRoutes, ReturnedPaths, joint_direction)
from r940_install_the_equal_arclength_waist_frame_of_the_changed_initial_world_on_the_complete_registered_spatial_chord_movie import raw
from r940_enclose_the_winning_off_axis_waist_pair_and_each_short_initial_world_chord_in_the_actual_fifth_cap import InitialPosition

Q=Fraction.from_float
PAIRS=((0,0,3),(0,1,4),(1,1,5))

def dot(a,b):
    return np.sum(a*b,axis=-1)

def upper_norm(row):
    v=sum(Q(float(x))**2 for x in row)
    unit=1<<42
    m=isqrt((v.numerator*unit**2)//v.denominator)
    return Fraction(m+int(m*m*v.denominator<v.numerator*unit**2),unit)

def initial_bound(root,initial,anchors):
    from flint import ctx
    ctx.prec=192
    arc=np.load(next(root.rglob('true-015-material-waist-angular-brackets.npz')))
    body=InitialPosition(root,arc);obj=body.obj
    if not body.scale<1.000001:raise ArithmeticError('waist scale')
    modes=np.asarray(body.w.k)[np.asarray(body.w.H[0,0])!=0.]
    if not np.all(modes==modes.astype(int)) or np.any(modes.astype(int)%2!=1):
        raise ArithmeticError('the Fourier waist no longer supplies four antipodal hull witnesses')
    old=Fraction('2.0567148667')*Fraction('1.000001')/2
    block=obj.d.co[0].reshape(-1,len(obj.d.b.mod),3)
    spectral=max(sum(upper_norm(v) for v in row) for row in block)
    local=sum(upper_norm(v) for v in obj.dc[0]);lattice=max(upper_norm(v) for v in obj.c[0])
    radius=old+spectral+local+lattice
    bounds=[radius]
    for weights,row,q in zip(initial.F.O.c,initial.F.O.rows,initial.F.O.q):
        w=[Q(float(x)) for x in weights];r=Q(float(row))
        bounds.append(max(abs(1-sum(w)),abs(1-r))*radius+max(radius*sum(map(abs,w)),upper_norm(q)))
    shared=max(upper_norm(v) for v in initial.s)
    outer=max(max(bounds)+shared,max(upper_norm(v) for v in anchors.points))
    from flint import arb
    from r940_enclose_the_winning_off_axis_waist_pair_and_each_short_initial_world_chord_in_the_actual_fifth_cap import ar
    def controls_upper(table,i,n):
        def xy(z):return ar(float(np.real(z))),ar(float(np.imag(z)))
        p,dp,dd,q,dq,ee=np.array([[xy(z) for z in table[j,d].ravel()] for j,d in
                     ((i,0),(i,1),(i,2),(i+1,0),(i+1,1),(i+1,2))],dtype=object)
        nodes=(p,p+dp/(5*n),p+2*dp/(5*n)+dd/(20*n*n),q-2*dq/(5*n)+ee/(20*n*n),q-dq/(5*n),q)
        return max(sum((abs(x)+abs(y) for x,y in row),arb(0)).upper() for row in nodes)
    def safe_floor(a):
        unit=1<<38;q=Fraction(int(float(a.lower())*unit)-2,unit)
        while not ar(q)<a:q-=Fraction(1,unit)
        return q
    cert=[json.loads(k.read_text()).get('complete_mass_absolute_error') for k in root.rglob('certified-frozen-mass.json')]
    cert=[max(Fraction(str(k)),Q(float(k))) for k in cert if k is not None];err=max(cert,default=Fraction())
    low=arb(100);n=body.P
    for i in range(n):
        y=ar(Fraction(i+1,n));hh=controls_upper(body.w.H,i,n);zz=controls_upper(body.w.Z,i,n)
        radial=body.scale**2*(1-y**4)*max(arb(0),(1-hh).lower())**2
        m=2*sum((abs(ar(float(x))) for x in body.w.mcoef[i]),arb(0))
        axial=max(arb(0),(ar(Fraction(1,40))+body.mint[i]-m/n-2*ar(err)-y**7*zz).lower())
        low=min(low,(radial+axial**2).sqrt().lower())
    cyl=(body.scale*(1-controls_upper(body.w.H,0,n))).lower()
    move=max(max(abs(sum(map(Q,weights.tolist()))),abs(Q(float(row))))*radius+
             max(upper_norm(q),radius*sum(abs(Q(float(k))) for k in weights))
             for weights,row,q in zip(initial.F.O.c,initial.F.O.rows,initial.F.O.q))
    inner=max(Fraction(),min(safe_floor(low),safe_floor(cyl))-spectral-local-lattice-move-shared) if cert else Fraction()
    return outer,dict(original=str(old),spectral=str(spectral),local=str(local),lattice=str(lattice),convex=str(max(bounds)),
                      shared=str(shared),including_actual_fibers=str(outer),before_height_initial_radius_lower=str(inner),origin_in_initial_hull_by_opposite_waist_marks=True)

def lower_sqrt(x):
    if x<=0:return Fraction()
    unit=1<<42
    return Fraction(isqrt((x.numerator*unit**2)//x.denominator),unit)

def transferred_radius(details,outer,hc,anchors,fc):
    first=Fraction(details['before_height_initial_radius_lower'])*lower_sqrt(1+min(Fraction(),min(map(Q,hc[0].tolist()))))
    H=[Q(float(x)) for x in anchors.points[:,2]];h0=Q(anchors.collar)
    mass=[Q(float(a))+abs(Q(float(b)))+abs(Q(float(c))) for a,b,c in fc[0].reshape(-1,3)]
    if any(h<=h0 for h in H) or min(mass)<0:raise ArithmeticError('unidentified fiber weights')
    radii=[upper_norm(v[:2]) for v in anchors.points]
    def gate(u):return 64*(u*(1-u))**3 if 0<u<1 else Fraction()
    ans=outer;grid=sorted({outer*i/96 for i in range(97)}|{v for h in H for v in (h,h0,(h+h0)/2) if 0<=v<=outer})
    for lo,hi in zip(grid,grid[1:]):
        weights=[]
        for h,m in zip(H,mass):
            l=(lo-h0)/(h-h0);r=(hi-h0)/(h-h0);b=Fraction(1) if 2*l<=1<=2*r else max(gate(l),gate(r));weights.append(m*b)
        side=lower_sqrt(max(0,first**2-hi**2))
        side=max(Fraction(),(1-min(Fraction(1),sum(weights)))*side-sum(w*r for w,r in zip(weights,radii)))
        ans=min(ans,lower_sqrt(lo**2+side**2))
    return ans

def Jmul(a,b):
    out=np.empty(np.broadcast_shapes(a.shape,b.shape));out[:,0]=a[:,0]*b[:,0]
    for i in (1,2):out[:,i]=a[:,i]*b[:,0]+a[:,0]*b[:,i]
    for i,j,k in PAIRS:out[:,k]=a[:,k]*b[:,0]+a[:,1+i]*b[:,1+j]+a[:,1+j]*b[:,1+i]+a[:,0]*b[:,k]
    return out

def Jfun(a,f,fp,fpp):
    z=np.empty_like(a);z[:,0]=f
    for i in (1,2):z[:,i]=fp*a[:,i]
    for i,j,k in PAIRS:z[:,k]=fp*a[:,k]+fpp*a[:,1+i]*a[:,1+j]
    return z

def Jinv(a):
    t=1/a[:,0];return Jfun(a,t,-t*t,2*t**3)

def certify_literal_fiber_centers(root,source,height,anchors,coeff):
    from flint import ctx,arb
    from r940_enclose_every_initial_waist_pair_through_one_common_actual_cap_point_and_compare_the_true_terminal_diameter import (
        CurrentInitial,ar,hull,out,exact_height_primitive,signed_height_coordinate)
    ctx.prec=512
    rows=np.asarray(coeff[0]).reshape(-1,3)
    if not np.any(rows):return Fraction(),[]
    arc=np.load(next(root.rglob('true-015-material-waist-angular-brackets.npz')))
    X=CurrentInitial(root,source,arc);primitive=exact_height_primitive(height['height_breaks'],height['coef'][0],height['degree'])
    coordinate=signed_height_coordinate(height,primitive);extra=Fraction();details=[]
    for i,((y,v),point,control) in enumerate(zip(anchors.material,anchors.points,rows)):
        w=Q(float(control[0]))+abs(Q(float(control[1])))+abs(Q(float(control[2])))
        if w==0:continue
        if w<0:raise ArithmeticError('negative upper convex coefficient')
        p=list(X.point(float(y),Q(float(v))));l,h=map(Q,out(p[2]))
        p[2]=hull(coordinate(l).lower(),coordinate(h).upper())
        dist=sum((abs(a-ar(z)).upper()**2 for a,z in zip(p,point)),arb(0)).sqrt().upper()
        e=Q(out(dist)[1]);extra+=w*e
        details.append(dict(anchor=i,material=[float(y),float(v)],endpoint_error_upper=str(e),weight_upper=str(w)))
    return extra,details

def select_waist_focal_height(world,collar):
    low=float(collar)-.001875
    y,v=np.meshgrid(np.unique(np.r_[.0005,np.geomspace(.001,.19,27)]),(np.arange(53)+.37)/53,indexing='ij')
    xy=np.column_stack((y.ravel(),v.ravel()));best=None
    for t in np.unique(np.r_[TIMES,np.linspace(0.,1.,13)]):
        z=world.any(float(t),xy).z
        height=np.abs(z[:,0,2])-low;focal=bank.RNEW*np.max(np.abs(tensor(z)[3]),axis=1)
        eligible=np.flatnonzero((height>.00035)&(height<.155))
        if len(eligible):
            i=int(eligible[np.argmax(focal[eligible])])
            if best is None or focal[i]>best['focal']:
                best=dict(t=float(t),material=xy[i].tolist(),height_gap=float(height[i]),focal=float(focal[i]))
        world.cache.clear();world.parent.cache.clear()
    width=.055 if best is None else float(np.clip(2*best['height_gap'],.0075,.14))
    return low,width,best

class RadialFields:
    def __init__(self,L,h,outer,cap,near_characteristics):
        near,width,self.near_witness=near_characteristics
        self.L=(float(L),1.82,1.82);self.H=float(h);self.H1=self.H+.21;self.outer=outer;self.cap=cap
        self.windows=((self.H,self.H1),(self.H,self.H1),(near,near+width))
        if any(lo<=0. or hi<=lo for lo,hi in self.windows):raise ValueError('invalid protected waist interval')
        self.amplitude=(1.,1.,min(1.,(width/.21)**2));self.angular_rate=(4.,4.,12.)
        phi=TAU*np.arange(8)/8
        e=np.vstack((np.c_[np.cos(phi),np.sin(phi),np.zeros(8)],
                     np.c_[.74*np.cos(phi+np.pi/8),.74*np.sin(phi+np.pi/8),np.ones(8)],[[0,0,1]]))
        self.e=e/np.linalg.norm(e,axis=1)[:,None];self.m=len(e);self.n=len(self.L)*self.m
    def proof(self,c):
        penalties=[]
        for lo,hi in self.windows:
            a,h=Q(lo),Q(hi);penalties.append(1+Fraction(15,4)*h*h/(h*h-a*a))
        def loss(row,j):
            w=[Q(float(z))*Q(self.amplitude[j]) for z in row]
            return max(Fraction(),-min(w)*penalties[j],max(w)*Fraction(32,49))
        gap=min(1-sum(loss(v,j) for j,v in enumerate(row.reshape(-1,self.m))) for row in c)
        L=Q(self.L[0]);contracting=bool(np.all(c[0,self.m:]<=0.))
        return dict(admissible=bool(gap>0 and contracting and 2*L<=self.cap and L+self.outer<=self.cap),
                    radial_derivative_lower=str(gap),initial_outer_layers_nonpositive=contracting,
                    initial_radius_upper=str(self.outer),diameter_upper=str(self.cap),inner_support_radius=str(L))
    def scalar_columns(self,Z):
        X=Z[:,:,0:1];Y=Z[:,:,1:2];z=Z[:,:,2:3]
        zz=Jmul(z,z);r2=Jmul(X,X)+Jmul(Y,Y)+zz
        ids=np.flatnonzero((r2[:,0,0]<max(self.L)**2)&(zz[:,0,0]>min(a for a,b in self.windows)**2))
        table=np.zeros((len(Z),6,self.n))
        if len(ids):
            rr=r2[ids];f=rr[:,0]**-.5
            rinv=Jfun(rr,f,-.5*f**3,.75*f**5)
            position=Z[ids].copy();position[:,:,2]*=np.sign(position[:,0:1,2])
            angle=Jmul(position@self.e.T,rinv);weights={}
            for k,(L,(low,high),rate,amplitude) in enumerate(zip(self.L,self.windows,self.angular_rate,self.amplitude)):
                if rate not in weights:
                    a=rate*angle;ev=np.exp(a[:,0]);w=Jfun(a,ev,ev,ev)
                    weights[rate]=Jmul(w,Jinv(w.sum(axis=2,keepdims=True)))
                u=zz[ids].copy();u[:,0]-=low**2;u/=high**2-low**2;t=u[:,0].clip(0.,1.)
                window=Jfun(u,t**3*(10-15*t+6*t*t),30*t*t*(1-t)**2,60*t*(1-t)*(1-2*t))
                v=rr/L**2;t=np.maximum(0.,1-v[:,0]);g=Jfun(v,t**3,-3*t*t,6*t)
                table[ids,:,k*self.m:(k+1)*self.m]=amplitude*Jmul(Jmul(weights[rate],window),g)
        return table
    def columns(self,Z):
        table=self.scalar_columns(Z)
        return np.stack([Jmul(Z[:,:,k:k+1],table) for k in range(3)],axis=2)
    def transform(self,Z,c):
        return Z+np.einsum('bijk,k->bij',self.columns(Z),c)

class RadialAudit(DiskAudit):
    def pole_jet(self,t):
        V=self.W;fibers=V.parent;H=fibers.parent
        z=self.g.ref.pole0+bank.POLE@at(t,H.F.parent)+V.ext.pole(t,V.sigma)
        z=H.profile.transform(z[None],at(t,H.coef));z=fibers.field.transform(z,at(t,fibers.coef))
        return V.field.transform(z,at(t,V.coef))[0]
    def polar(self,t):
        z=self.pole_jet(float(t));q=self.pole_jet(0.)
        T=np.linalg.solve(np.linalg.cholesky(q[1:3]@q[1:3].T),z[1:3])
        return float(np.max(abs(np.linalg.eigvalsh(T@T.T)-1))),float(bank.RNEW*np.max(abs(tensor(z[None])[3])))

def support_center(V,A,t,Z,xy,nu):
    rim=V.any(t,np.c_[np.zeros(nu),np.arange(nu)/nu]).z;nr=tensor(rim)[2]
    h0=dot(nr[:,:2],rim[:,0,:2]);orient=1 if np.mean(h0)>0 else -1
    if min(orient*h0)<=0:return dict(valid=False,reason='waist support orientation')
    pole=A.pole_jet(t);normal=tensor(pole[None])[2][0];near=V.any(t,np.array([[1-2.**-18,.137]])).z
    alignment=np.dot(normal,orient*tensor(near)[2][0])
    if abs(alignment)<.91:return dict(valid=False,reason='pole frame orientation')
    N=np.vstack((orient*tensor(Z)[2],orient*nr,np.sign(alignment)*normal[None]))
    x=np.vstack((Z[:,0],rim[:,0],pole[0]));h=dot(x,N)
    sol=linprog([0,0,-1],A_ub=np.c_[N[:,:2],np.ones(len(h))],b_ub=h,bounds=[(-2,2),(-2,2),(None,None)],method='highs')
    if not sol.success:return dict(valid=False,reason=sol.message)
    v=h-N[:,:2]@sol.x[:2];i=int(np.argmin(v))
    return dict(valid=True,outward_orientation=orient,center_xy=sol.x[:2].tolist(),minimum=float(v[i]),origin_support=float(min(h)),
                worst_cap_material=xy[i].tolist() if i<len(xy) else None)

def common(world,t,y,v):
    c=at(t,world.F.mc);a,b=bank.inverse(y,v,c);Y,V,J,H=bank.map2(a,b,c)
    if np.max(abs(Y-y))+np.max(abs((V-v+.5)%1-.5))>3e-9:raise ArithmeticError('material inverse')
    w=Points(world.F.W.p,a,TAU*b).w
    z=raw(w,world.any(t,np.c_[a,b]).z)*np.array([1,1,TAU,1,TAU,TAU**2])[None,:,None]
    C=np.linalg.inv(J);T=C.swapaxes(1,2)@z[:,1:3];S=np.empty((len(y),2,2,3))
    for i,j,k in PAIRS:S[:,i,j]=S[:,j,i]=z[:,k]-np.einsum('bi,bia->ba',H[:,:,k-3],T)
    h=np.einsum('bki,bkla,blj->bija',C,S,C)
    return np.stack((z[:,0],T[:,0],T[:,1],h[:,0,0],h[:,0,1],h[:,1,1]),axis=1),np.c_[a,b]

def rays(z):
    rr=Jmul(z,z).sum(axis=2,keepdims=True);r=np.sqrt(rr[:,0]);ri=1/r
    radii=Jfun(rr,r,.5*ri,-.25*ri**3)[:,:,0];n=Jmul(z,Jinv(radii[:,:,None]))
    d=n[:,1:3];dd=n[:,[3,4,4,5]].reshape(-1,2,2,3);B=d@d.swapaxes(1,2)
    g=np.einsum('bkia,bja->bkij',dd,d)
    return radii,B,g+g.swapaxes(2,3)

def finite_minimum(g,B):
    C=np.linalg.inv(np.linalg.cholesky(g));v,U=np.linalg.eigh(C@B@C.swapaxes(1,2));hi=v[:,1]
    if min(hi)<=1e-13:raise ArithmeticError('rank-zero direction')
    return 1/hi,np.einsum('nji,nj->ni',C,U[:,:,1])/np.sqrt(hi)[:,None]

def route_gaps(world,t,y,v,base,B,dB):
    T=base[:,1:3];dd=base[:,[3,4,4,5]].reshape(-1,2,2,3);g=T@T.swapaxes(1,2)
    dg=np.einsum('bkia,bja->bkij',dd,T);dg=dg+dg.swapaxes(2,3)
    ell,e=finite_minimum(g,B)
    slope=abs(np.einsum('bkij,bi,bj,bk->b',dg-ell[:,None,None,None]*dB,e,e,e))/(2*np.sqrt(ell)*np.linalg.norm(e,axis=1))
    ix=np.argsort(slope)[-6:];cent=np.c_[y[ix],v[ix]];dirs=e[ix]/np.linalg.norm(e[ix],axis=1)[:,None]
    nodes,w=np.polynomial.legendre.leggauss(9);s=np.r_[-1.,nodes,1.];records=[]
    for width in (.002,.008,.025):
        pts=cent[:,None,:]+width*dirs[:,None,:]*s[None,:,None];xy=pts.reshape(-1,2)
        z0,_=common(world,0.,xy[:,0],xy[:,1]%1.);zt,_=common(world,t,xy[:,0],xy[:,1]%1.)
        g=z0[:,1:3]@z0[:,1:3].swapaxes(1,2);bb=rays(zt)[1];lam,_=finite_minimum(g,bb)
        u=np.repeat(dirs,len(s),axis=0)
        G=np.einsum('bi,bij,bj->b',u,g,u).reshape(-1,len(s));L=(lam*np.einsum('bi,bij,bj->b',u,bb,u)).reshape(G.shape)
        l=lam.reshape(G.shape);rlo=np.sqrt(np.minimum(l[:,0],l[:,-1]));rhi=np.sqrt(np.maximum(l[:,0],l[:,-1]))
        def gap(eps):
            need=np.sqrt(1-eps)*rhi-np.sqrt(1+eps)*rlo
            cost=width*(np.sqrt(np.maximum(0.,(1+eps)*G[:,1:-1]-(1-eps)*L[:,1:-1]))@w)
            return need-cost
        i=int(np.argmax(gap(1e-6)));lo=0.;hi=1.
        for _ in range(39):
            m=(lo+hi)/2
            if gap(m)[i]>0:lo=m
            else:hi=m
        records.append(dict(endpoints=pts[i,[0,-1]].tolist(),sampled_excess_at_one_ppm=float(gap(1e-6)[i]),sampled_epsilon_threshold=lo))
    return records

def angular_check(world,kept,field=None):
    mesh=np.meshgrid(np.linspace(.12,.88,9),(np.arange(17)+.283)/17,indexing='ij');y,v=[x.ravel() for x in mesh]
    base,_=common(world,0.,y,v);g=base[:,1:3]@base[:,1:3].swapaxes(1,2);R0,B0,dB0=rays(base)
    p=R0[:,1:3]/R0[:,0,None];A=B0+p[:,:,None]*p[:,None,:]
    H0=R0[:,[3,4,4,5]].reshape(-1,2,2)/R0[:,0,None,None]-p[:,:,None]*p[:,None,:]
    forms=[B0];angles=[];Hess=[];registered=[];solid_angle=[];jet_error=0.;guide=[np.zeros(field.n)] if field else None
    for ti in range(1,len(TIMES)):
        t=float(TIMES[ti]);z,xy=common(world,t,y,v);R,B,dB=rays(z);ell,_=finite_minimum(g,B)
        regular=(np.linalg.det(B0)>1e-14)&(np.linalg.det(B)>1e-14)
        if np.any(regular):
            jac=np.sqrt(np.linalg.det(B[regular])/np.linalg.det(B0[regular]))
            ratio=R[regular,0]/R0[regular,0]
            eps=1e-6;kappa=(1+eps)/(1-eps)
            solid_angle.append(dict(time=t,interior_material_sites=int(np.sum(regular)),
                                    sampled_solid_angle_jacobian_range=[float(min(jac)),float(max(jac))],
                                    attained_positive_radius_ratio_range=[float(min(ratio)),float(max(ratio))],
                                    j_min_required_if_peak_retained=float(kappa/max(ratio)**2) if max(ratio)**2>kappa else None,
                                    j_max_required_if_valley_retained=float(1/(kappa*min(ratio)**2)) if min(ratio)**2<1/kappa else None))
        if field:
            want=np.sqrt(ell)/R[:,0]-1;dv=field.columns(z)[:,0]
            cols=np.einsum('bik,bi->bk',dv,z[:,0])/R[:,0,None]**2;weight=(.18+np.minimum(1,abs(want)/.08))**.5
            fit=lsq_linear(np.vstack((weight[:,None]*cols,.18*np.eye(field.n))),np.r_[weight*want.clip(-.55,.55),np.zeros(field.n)],
                           bounds=(-.1,1.05),method='bvls',tol=2e-10)
            if not fit.success:raise ArithmeticError(fit.message)
            guide.append(fit.x)
        if ti not in (2,4,6):continue
        idx0=np.array([43,76,113]);w=.0000019
        for a,b in ((1.,0.),(0.,1.),(.46,-.82)):
            zp,_=common(world,t,y[idx0]+a*w,v[idx0]+b*w);zm,_=common(world,t,y[idx0]-a*w,v[idx0]-b*w)
            d=a*z[idx0,1]+b*z[idx0,2];dd=a*a*z[idx0,3]+2*a*b*z[idx0,4]+b*b*z[idx0,5]
            jet_error=max(jet_error,float(np.max(abs((zp[:,0]-zm[:,0])/(2*w)-d)/(1+abs(d)))),
                          float(np.max(abs((a*(zp[:,1]-zm[:,1])+b*(zp[:,2]-zm[:,2]))/(2*w)-dd)/(1+abs(dd)))))
        if jet_error>2.e-4 or not np.isfinite(jet_error):raise ArithmeticError(('common material two-jet difference',jet_error))
        ratio=g[:,1,1]/ell;den=ratio+B[:,1,1]
        E=((ratio-B[:,1,1])/np.maximum(1.e-30,den)).reshape(9,17);i=int(np.argmax(np.min(E,axis=1)))
        angles.append(dict(time=t,closed_latitude=float(y[17*i]),weakest_sample_epsilon=float(np.min(E[i])),
                           nine_point_paths=route_gaps(world,t,y,v,base,B,dB)))
        forms.append(B);Hess.append(dB);registered.append(xy)
    mask=np.logical_and.reduce([np.linalg.eigvalsh(B)[:,0]>1.e-7 for B in forms]);idx=np.flatnonzero(mask)
    eq=[];best=[];shell=[]
    for j,k in combinations(range(len(forms)),2):
        if not len(idx):break
        D=np.linalg.inv(np.linalg.cholesky(forms[j][idx]));vals=np.linalg.eigvalsh(D@forms[k][idx]@D.swapaxes(1,2));ratio=vals[:,1]/vals[:,0];m=int(np.argmax(ratio))
        shell.append(dict(time_indices=[j,k],site=[float(y[idx[m]]),float(v[idx[m]])],condition_number=float(ratio[m]),
                          equal_support_cosine_ceiling=float(min(1.,np.sqrt((1+1e-6)/(1-1e-6))/ratio[m]**.25))))
    circle=None
    if len(idx):
        table=np.stack([q[idx] for q in forms],axis=1);xx=table[:,:,0,0];yy=table[:,:,1,1]
        X=np.stack(((xx+yy)/2,(xx-yy)/2,table[:,:,0,1]),axis=2)/np.sqrt(np.linalg.det(table))[:,:,None]
        eta=np.array([1,-1,-1]);best_r=np.full(len(idx),np.inf)
        def consider(u):
            m=np.sum(eta*u*u,axis=1);good=m>1e-11
            if not good.any():return
            z=u[good]/np.sqrt(m[good])[:,None];z=np.where(z[:,:1]<0,-z,z)
            radii=np.arccosh(np.maximum(1.,np.max(np.einsum('bij,bj->bi',X[good],eta*z),axis=1)))
            best_r[good]=np.minimum(best_r[good],radii)
        for i in range(len(forms)):
            consider(X[:,i])
            for j in range(i+1,len(forms)):
                consider(X[:,i]+X[:,j])
                for k in range(j+1,len(forms)):
                    consider(np.cross(eta*(X[:,i]-X[:,j]),eta*(X[:,i]-X[:,k])))
        im=int(np.argmax(best_r));d=float(best_r[im]);i=idx[im]
        circle=dict(site=[float(y[i]),float(v[i])],measured_four_phase_hyperbolic_radius=d,
                    equal_support_cosine_ceiling=float(min(1.,np.exp(np.arctanh(1e-6)-d))))
    for B,dB in zip(forms[1:],Hess):
        D=np.linalg.cholesky(B[idx]);C=np.linalg.inv(D);val,U=np.linalg.eigh(C@A[idx]@C.swapaxes(1,2));lo,hi=val.T
        e=np.einsum('bji,bj->bi',C,U[:,:,0]);k=np.einsum('bij,bj->bi',D,U[:,:,1])*np.sqrt(np.maximum(0,hi/lo-1))[:,None]
        d=.5*np.einsum('bkij,bi,bj->bk',dB0[idx]-lo[:,None,None,None]*dB[idx],e,e)
        eq.append((e,dot(p[idx],e),np.stack([lo[:,None]*(s*k-p[idx])-d for s in (-1,1)],axis=1),hi-lo))
    for m,site in enumerate(idx):
        if any(q[3][m]<1e-6 or abs(q[1][m])<1e-4 for q in eq):continue
        rows=[];true=[]
        for e,w,_,_ in eq:
            a,b=e[m];rows.extend(([w[m]*a,w[m]*b,0],[0,w[m]*a,w[m]*b]));true.extend(w[m]*H0[site]@e[m])
        rows=np.array(rows);sv=np.linalg.svd(rows,compute_uv=False)
        if sv[-1]<=1e-8*sv[0]:continue
        score=np.inf;fixed=np.inf
        for signs in product((0,1),repeat=len(eq)):
            rhs=np.concatenate([q[2][m,s] for q,s in zip(eq,signs)]);sol=np.linalg.lstsq(rows,rhs,rcond=None)[0];den=1+np.linalg.norm(rhs)
            score=min(score,float(np.linalg.norm(rows@sol-rhs)/den));fixed=min(fixed,float(np.linalg.norm(true-rhs)/den))
        best.append(dict(point=[float(y[site]),float(v[site])],site=int(site),relative_residual=score,actual_initial_hessian_residual=fixed))
    best.sort(key=lambda z:-z['relative_residual'])
    for q in best[:10]:
        for ti,x in zip((2,4,6),registered):kept.setdefault(float(TIMES[ti]),set()).add(tuple(x[q['site']]))
    return dict(full_sites=len(y),jet_fd_error=jet_error,regular_test_sites=len(best),angular_shell=shell,
                symmetric_hessian=best[:10],four_phase_ball=circle,fixed_initial_metric=angles,solid_angle_extremum_samples=solid_angle,quadrature_is_directed=False),np.array(guide) if field else None

def sphere_angle_integrals(world,nr=17,nu=59):
    """Finite quadrature on both caps and the cylindrical waist, in fixed material coordinates."""
    roots,w=np.polynomial.legendre.leggauss(nr);y,v=np.meshgrid((roots+1)/2.,(np.arange(nu)+.317)/nu,indexing='ij')
    nodes,wc=np.polynomial.legendre.leggauss(9);v0=(np.arange(nu)+.317)/nu
    def sample(t):
        z,_=common(world,t,y.ravel(),v.ravel());rim,_=common(world,t,np.zeros(nu),v0)
        C=np.zeros((len(nodes),nu,6,3))
        for j,s in enumerate(nodes):
            for out,old in ((0,0),(2,2),(5,5)):
                C[j,:,out]=rim[:,old];C[j,:,out,2]*=s
            C[j,:,1,2]=rim[:,0,2];C[j,:,4,2]=rim[:,2,2]
        return np.vstack((z,C.reshape(-1,6,3)))
    weight=np.r_[np.repeat(w/nu,nu),np.repeat(wc/nu,nu)]
    Z=sample(0.);R,B,dB=rays(Z);rho=R[:,0];dr=R[:,1:3]
    if np.min(np.linalg.eigvalsh(B)[:,0])<=0.:raise ArithmeticError('singular sampled initial spherical projection')
    inv=np.linalg.inv(B);mass=weight*np.sqrt(np.linalg.det(B));degree0=float(sum(mass)/(4*np.pi))
    gradient=np.einsum('ni,nij,nj->n',dr,inv,dr)
    second=R[:,[3,4,4,5]].reshape(-1,2,2).copy()
    vel=np.einsum('nij,nj->ni',inv,dr)
    for i in (0,1):
        for j in (0,1):
            dc=.5*(dB[:,i,j,:]+dB[:,j,i,:]-dB[:,:,i,j])
            second[:,i,j]-=np.sum(dc*vel,axis=1)
    lap=np.einsum('nij,nij->n',inv,second)
    wavg=lambda f:float(mass@f/(4*np.pi))
    m=float(min(rho));M=float(max(rho));D=float(max(np.sqrt(rho*rho+gradient)))
    A=wavg(rho*rho);E0=2*A+wavg(gradient);V=wavg(abs(lap))
    rows=[];k=(1+1e-6)/(1-1e-6)
    for t in TIMES[1:]:
        W=sample(float(t));rt,bt,_=rays(W)
        if np.min(np.linalg.eigvalsh(bt)[:,0])<=0.:rows.append(dict(time=float(t),singular=True));continue
        J=np.sqrt(np.linalg.det(bt)/np.linalg.det(B));eta=wavg(abs(J-1.))
        low=1./(k*max(1.,max(J)));high=k/min(1.,min(J))
        delta=M*max(1.-np.sqrt(low),np.sqrt(high)-1.)
        energy=((k-1)*E0+2*(1-low)*A+high*M*M*eta+2*delta*V)/(low*m*m)
        energy=max(0.,energy);W2=(energy+2*eta*eta)/4;D2=min(3.,9*(eta+eta*eta+W2)**2)
        avg=eta*eta+W2+D2/3;grad=1.5*(energy+2*eta*eta)+2*D2/3
        L=np.sqrt(k)*D/(np.sqrt(low)*m);scales=np.geomspace(1e-6,.82,48)
        nerr=min(2.,float(np.min((L+1)*scales+np.sqrt(2*avg)+np.sqrt(2*grad*np.log(np.sqrt(3)/np.tan(scales/2.))))))
        test=wavg(np.einsum('nij,nji->n',inv,bt)-2*J)
        signed=np.sum(W[:,0]*np.cross(W[:,1],W[:,2]),axis=1)*np.sum(Z[:,0]*np.cross(Z[:,1],Z[:,2]),axis=1)
        rows.append(dict(time=float(t),preserved_ray_orientation_at_all_sampled_points=bool(np.all(signed>0)),sampled_angular_area=wavg(J),solid_angle_ratio=[float(min(J)),float(max(J))],
                         mean_absolute_jacobian_deviation=eta,actual_angular_conformal_excess=test,
                         conditional_one_ppm_angular_energy_bound=energy,conditional_marked_displacement_scale=delta+M*nerr,
                         actual_radius_ratio=[float(min(rt[:,0]/rho)),float(max(rt[:,0]/rho))]))
        world.cache.clear();world.parent.cache.clear()
    return dict(cubature_only=True,cap_nodes=nr*nu,cylinder_nodes=len(nodes)*nu,initial_solid_angle_area=degree0,
                angular_initial_radius=[m,M],initial_radial_slope_scale=D,initial_rho_squared_mean=A,
                initial_angular_dirichlet_energy=E0,initial_absolute_radial_laplacian_mean=V,times=rows)

def main(root,aux,out):
    initial,rim,_,tab,_=restore(root,aux)
    def read(path):return json.loads(next(aux.rglob(path)).read_text())
    h=read('one_jointly_attained_initial_vertical_metric_and_all_true_waist_cap_phases.json')
    f=read('initial_convex_fibers_and_true_two_sided_control_of_every_relative_gram.json')
    if 'independent' not in h or 'independent' not in f:raise ValueError('missing independent inherited body')
    co=np.array(h['world_coefficients']);ext=make_fields(initial,rim,np.array(h['angular_controls']),h['waist_extension_order'])[0]
    core=DiskWorld(initial,co,ext,h['waist_extension_sigma']);profile=HeightProfile(np.array(h['height_breaks']),h['degree'])
    hc=np.array(h['coef'])
    if not profile.primitive_certificate(hc[0])['diameter_comparison']:raise ArithmeticError('unverified height profile')
    physical=PhysicalHeight(core,profile,hc);anchors=AnchorField(lambda xy:physical.any(0.,xy).z,f['collar_height'],np.array(f['anchor_material']))
    fc=np.array(f['coef'])
    if not anchors.proof(fc)['admissible'] or np.max(abs(anchors.points-np.asarray(f['anchor_points'])))>1e-9:raise ValueError('different actual initial fibers')
    parent=FiberWorld(physical,anchors,fc);outer,details=initial_bound(root,initial,anchors)
    oldcap=Fraction(h['diameter']['diameter_upper'])
    center_error,anchor_bounds=certify_literal_fiber_centers(root,initial,h,anchors,fc)
    cap=oldcap+2*center_error
    details.update(original_diameter_budget=str(oldcap),literal_fiber_hull_error_upper=str(center_error),
                   actual_anchor_errors=anchor_bounds,diameter_budget_with_literal_anchors=str(cap),
                   retained_marked_margin_lower=str(Fraction('0.0025229')-Fraction(3,5)*center_error),
                   retained_unmarked_margin_lower=str(Fraction('0.3094449')-2*center_error))
    bank.RNEW=max(bank.RNEW,np.nextafter(float(cap/10),np.inf))
    inner=transferred_radius(details,outer,hc,anchors,fc);details['after_fibers_initial_radius_lower']=str(inner)
    L=min(Fraction('.97'),cap-outer-Fraction('.00001'),cap/2-Fraction('.00001'))
    if L<=0:raise ArithmeticError(('no protected initial ball',str(outer),str(cap)))
    near=select_waist_focal_height(parent,anchors.collar)
    field=RadialFields(np.nextafter(float(L),0.),anchors.collar,outer,cap,near)
    c=np.zeros((len(TIMES),field.n));zero=np.zeros_like(co)
    kept={}
    for t,y,u in f['kept']:
        if y<1:kept.setdefault(float(t),set()).add((y,u))
    data=np.load(next(aux.rglob('genuine-initial-material-paths-common-planar-waist-skeleton-and-integer-vector-flows.npz')))
    out.mkdir(exist_ok=True);path=out/'angular_radial_actual_fifth_waist_world_and_its_induced_initial_metric.json'
    record=dict(parent=f['independent'],angular_directions=field.e.tolist(),support_radii=list(field.L),protected_height=field.H,
                angular_rates=field.angular_rate,amplitudes=field.amplitude,physical_height_windows=field.windows,near_waist_focal_witness=field.near_witness,
                outer_radius_bounds=details,coef=c.tolist(),proof=field.proof(c),steps=[],trials=[])
    def save():
        record['kept']=[[t,*q] for t,v in kept.items() for q in sorted(v)];path.write_text(json.dumps(record))
    if not field.proof(c)['admissible']:raise ArithmeticError('origin violates the radial window')
    save()
    def test_rays(V,guide_field):
        try:return angular_check(V,kept,guide_field)
        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
            import traceback
            return dict(valid=False,error=str(exc),trace=traceback.format_exc()),None
    record['initial_ray_test'],guide=test_rays(parent,field);save()
    rng=np.random.default_rng(319843);xy=np.c_[rng.uniform(.006,.976,47),rng.uniform(0,1,47)];err=0.;moved=0
    coef=rng.uniform(-.09,.17,field.n)
    for t in (0.,.593,1.):
        Z=parent.any(t,xy).z;full=field.transform(Z,coef);moved+=int(np.sum(np.max(abs(full[:,0]-Z[:,0]),axis=1)>1e-12))
        for v in ([1.,0.],[0.,1.],[.37,-.89]):
            a,b=v;q=np.array([a*a,2*a*b,b*b]);T=np.einsum('i,bij->bj',v,Z[:,1:3]);H=np.einsum('i,bij->bj',q,Z[:,3:])
            def vals(s):
                z=np.zeros_like(Z);z[:,0]=Z[:,0]+s*T+s*s*H/2;z[:,1]=T+s*H;p=field.transform(z,coef);return p[:,0],p[:,1]
            d=2.e-7;xp,tp=vals(d);xm,tm=vals(-d);z1=np.einsum('i,bij->bj',v,full[:,1:3]);z2=np.einsum('i,bij->bj',q,full[:,3:])
            err=max(err,float(np.max(abs((xp-xm)/(2*d)-z1)/(1+abs(z1)))),float(np.max(abs((tp-tm)/(2*d)-z2)/(1+abs(z2)))))
    if not moved or not np.isfinite(err) or err>7e-6:raise ArithmeticError(('physical angular radial second derivatives',err,moved))
    record['actual_world_jet_error']=err;record['actual_changed_sites']=moved;save()
    def audit(coeff,route,ns,nn,nu,es,hs):
        V=FiberWorld(parent,field,coeff);P=route.graph(V,data);A=RadialAudit(V,nn,nu,.441);E=bank.MatrixEnergy(V,*es)
        times=np.unique(np.r_[TIMES,np.linspace(0,1,ns),tab['time']]);val=A.aggregate(zero,times,P,E,kept,True,hs)
        y,u=np.meshgrid(np.unique(np.r_[.0005,.007,.017,.053,.119,.179,.31,.47,.699,.89,.979,.997,(np.arange(nn)+.39)/nn]),(np.arange(nu)+.273)/nu,indexing='ij')
        grid=np.c_[y.ravel(),u.ravel()];peak=-np.inf;worst=None;centers=[]
        for time in times:
            t=float(time);extra=np.array(sorted(kept.get(t,[]))).reshape(-1,2);xy=np.vstack((grid,extra[extra[:,0]<1.]))
            Z=V.any(t,xy).z;S=WaistContacts(V,t,[],V.sigma,2*nu+1,tensor,bank.RNEW);prices,lower,*_=S.price(Z,np.zeros((*Z.shape,0)))
            idx=np.unravel_index(np.argmax(prices),prices.shape)
            if prices[idx]>peak:peak=float(prices[idx]);worst=[t,(-1,1)[idx[0]],xy[idx[1]].tolist(),peak,float(lower[idx])]
            center=support_center(V,A,t,Z,xy,nu);center['time']=t;centers.append(center);sites=kept.setdefault(t,set())
            if center.get('worst_cap_material') is not None:sites.add(tuple(center['worst_cap_material']))
            for j in np.argsort(prices.max(axis=0))[-3:]:sites.add(tuple(xy[j]))
            for w in (V,parent,physical,core):w.cache.clear()
        old=val['contact'];val['contact']=max(old,peak);val['score']+=1.5*(val['contact']-old)
        val['all_cylinder']=worst;val['sampled_support_centers']=centers
        route.returned_paths.record(val,coeff[0])
        return V,P,val
    parent.returned_paths=ReturnedPaths(parent,field,aux)
    route=FiberRoutes(parent,field,data,10);V,P,cur=audit(c,route,15,31,93,(16,39),7);record['first']=cur;save()
    print('REAL ANGULAR RADIUS PARENT AND SIGNED GEOMETRY',err,cur['gram'],cur['focus'],cur['contact'],flush=True)
    def search(candidate,it):
        nonlocal c,cur,V,P
        for factor in (1.,.5,.25,.125,.0625):
            x=(1-factor)*c+factor*candidate;proof=field.proof(x)
            if not proof['admissible']:continue
            Y,G,q=audit(x,route,15,31,93,(16,39),7)
            row=dict(iteration=it,factor=factor,coef=x.tolist(),gram=q['gram'],focus=q['focus'],contact=q['contact'],
                     network=q['network_peak'],energy=q['energy_peak'],worst_focal=q['worst_focal'],score=q['score'],proof=proof)
            record['trials'].append(row);save()
            if q['score']<cur['score']-2e-6 and q['gram']<=cur['gram']+.00012 and q['focus']<=cur['focus']+.0003 and q['contact']<=cur['contact']+.0003:
                c=x;cur=q;V=Y;P=G;record['coef']=c.tolist();record['steps'].append(row);save()
                print('ACCEPTED ACTUAL ANGULAR RADIAL WORLD',it,factor,q['gram'],q['focus'],q['contact'],flush=True)
                return True
        return False
    if guide is not None:search(guide,'induced metric radius eigenvalue')
    trust=.14;lo=np.full_like(c,-.1);hi=np.full_like(c,1.05);hi[0,field.m:]=0.
    for j in range(5):
        z,model=joint_direction(parent,field,c,route,data,kept,max(.008,.84*cur['gram']),trust,(lo,hi),cur['sampled_support_centers'])
        record['last_model']=model;save()
        if z is None:break
        trust=min(.26,1.23*trust) if search(z,j) else .46*trust
        if trust<.003:break
    route=FiberRoutes(parent,field,data,18);V,P,end=audit(c,route,35,63,195,(27,71),21)
    record.update(independent=end,coef=c.tolist(),proof=field.proof(c),all_waist_paths=boundary_path_envelope(P,rim,V))
    minimum_factor=1+sum(Q(float(a))*min(Fraction(),min(map(Q,row.tolist()))) for a,row in zip(field.amplitude,c[0].reshape(-1,field.m)))
    record['actual_initial_radius_lower']=str(inner*max(Fraction(),minimum_factor))
    record['final_ray_test'],_=test_rays(V,None);save()
    try:record['entire_two_caps_and_cylinder_angular_integrals']=sphere_angle_integrals(V)
    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:record['entire_two_caps_and_cylinder_angular_integrals']={'unresolved':str(exc)}
    save()
    if 'initial_waist_speed_upper' in h:
        record['conditional_reach_point_cloud']=(f['conditional_reach_point_cloud'] if not np.any(c[0]) and 'conditional_reach_point_cloud' in f else reach_route_cloud(V,h['initial_waist_speed_upper']));save()
    from r940_enclose_every_initial_waist_pair_through_one_common_actual_cap_point_and_compare_the_true_terminal_diameter import fixed_waist_phase_tests
    record['protected_height_top']=field.H1
    inherited=dict(f,anchor_points=anchors.points.tolist(),spatial_normalization_radius=anchors.R)
    try:
        table=out/'actual_signed_terminal_waist_phase_projection_intervals.npz'
        record['directed_waist_phase_paths']=fixed_waist_phase_tests(root,aux,rim,h,inherited,record,table_output=table)
        from hashlib import sha256
        record['terminal_projection_table_sha256']=sha256(table.read_bytes()).hexdigest()
        print('DIRECTIONALLY EXCLUDED WAIST PHASE CELLS FOR EACH ACTUAL INITIAL WORLD',[(x['initial'],x['orientation'],x.get('excluded_cells'),x.get('total_cells')) for x in record['directed_waist_phase_paths']['data']],flush=True)
    except (ArithmeticError,ValueError) as exc:
        record['directed_waist_phase_paths']={'unresolved':str(exc)}
    save()
    print('INDEPENDENT ACTUAL BALL RADIUS AND COMPLETE METRIC',len(record['steps']),end['gram'],end['focus'],end['contact'],end['network_peak'],end['energy_peak'],flush=True)

if __name__=='__main__':main(*(Path(v) for v in sys.argv[1:4]))
