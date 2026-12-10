"""Common finite height profiles with a movable initial induced metric and a certified diameter envelope."""
from fractions import Fraction
import numpy as np
from scipy.interpolate import BSpline

from pathlib import Path
from copy import copy
from r940_release_all_signed_time_knots_of_the_physical_closed_waist_inside_the_true_macro_and_curvature_windows_of_the_attained_cap import (
    make_fields,boundary_path_envelope,reach_route_cloud,DiskWorld,DiskAudit,Extension,TIMES,TAU,bank,at,tensor,Points,restore,Paths)
from r940_install_the_equal_arclength_waist_frame_of_the_changed_initial_world_on_the_complete_registered_spatial_chord_movie import CommonLengths
from r940_reduce_every_opposite_signed_cap_and_cylinder_contact_of_the_moving_waist_to_two_continuous_planar_distances import WaistContacts
class HeightProfile:
    def __init__(self,edges,degree=3):
        self.u=np.asarray(edges,float);self.k=degree
        if self.u[0]<0. or np.any(np.diff(self.u)<=0.):raise ValueError('height knots must strictly increase on the reflected half')
        self.knots=np.r_[np.repeat(self.u[0],degree),self.u,np.repeat(self.u[-1],degree)]
        self.n=len(self.knots)-degree-1
        self.eye=BSpline(self.knots,np.eye(self.n),degree,extrapolate=False)
        self.gauss={}
    def basis(self,z):
        q=np.abs(z);inside=(q>self.u[0])&(q<self.u[-1]);a=np.clip(q,self.u[0],self.u[-1])
        B=self.eye(a);D=self.eye(a,nu=1)*np.sign(z)[:,None]
        B[~inside]=0.;D[~inside]=0.
        return B,D
    def primitive_certificate(self,c):
        # Exact binary knots and coefficients, including the values used by the physical position.
        q=Fraction.from_float;tt=list(map(lambda x:q(float(x)),self.knots));a=list(map(lambda x:q(float(x)),c));s=Fraction(0);upper=s
        if any(a[:2]) or any(a[-2:]):raise ValueError('height profile needs a C1 positive splice at its support endpoints')
        for i,v in enumerate(a):
            s+=v*(tt[i+self.k+1]-tt[i])/(self.k+1);upper=max(upper,s)
        return dict(diffeomorphism=bool(min(a)>-1),maximum_primitive_coefficient=str(upper),diameter_comparison=bool(upper<=0))
    def transform(self,z,c,order=10):
        Z=z[:,0,2];B,D=self.basis(Z);v=1.+B@c;vp=D@c
        if min(v)<=0. or min(c)<=-1.:raise ValueError('loss of positive vertical derivative')
        if order not in self.gauss:
            x,w=np.polynomial.legendre.leggauss(order);self.gauss[order]=((x+1)/2,w/2)
        x,w=self.gauss[order]
        def segment(a,b):
            p=a[:,None]+(b-a)[:,None]*x;inside=(np.sqrt(1.+self.eye(p.ravel())@c)-1.).reshape(p.shape)
            return (b-a)*(inside@w)
        tape=np.r_[0.,np.cumsum(segment(self.u[:-1],self.u[1:]))];q=np.clip(abs(Z),self.u[0],self.u[-1]);index=np.clip(np.searchsorted(self.u,q,side='right')-1,0,len(self.u)-2)
        h=Z+np.sign(Z)*(tape[index]+segment(self.u[index],q));sv=np.sqrt(v)
        dy,du=z[:,1,2],z[:,2,2];P=np.column_stack((dy*dy,dy*du,du*du));result=z.copy()
        result[:,0,2]=h;result[:,1:3,2]=sv[:,None]*z[:,1:3,2];result[:,3:,2]=sv[:,None]*z[:,3:,2]+(vp/(2*sv))[:,None]*P
        return result

def quadratic_route_minorant(horizontal2,vertical2,lower,upper):
    # Use exact positive quadrature weights only after a separate validated path integral error if certification is required.
    if not 0.<lower<upper:raise ValueError('inconsistent world height-derivative range')
    a=np.sqrt(horizontal2+lower*vertical2);b=np.sqrt(horizontal2+upper*vertical2)
    slope=vertical2/(a+b+1e-300)
    return a-lower*slope,slope

def initial_material(base,y,v):
    # The same actual initial convex combination and material spline as CommonLengths; form position and tangent from one evaluation.
    F=base.F;xyz,_,w=F.W.world(y,TAU*v)
    from r940_install_the_equal_arclength_waist_frame_of_the_changed_initial_world_on_the_complete_registered_spatial_chord_movie import raw
    X=raw(w,xyz);b=bank.basis(y,v);weight=b[0]@F.O.rows
    position=(1.-weight[:,None])*X[:,0]+b[0]@F.O.q
    tangent=(1.-weight[:,None,None])*X[:,1:3]*np.array([1.,TAU])[None,:,None]
    tangent+=np.stack([d@F.O.q for d in b[1:3]],axis=1)-np.stack([d@F.O.rows for d in b[1:3]],axis=1)[:,:,None]*X[:,0,None,:]
    J=np.broadcast_to(np.eye(2),(len(y),2,2));H=np.zeros((len(y),2,3));i,B=bank.stencil(y,v,J,H,w)
    position+=np.einsum('nk,nkj->nj',B[:,0],base.s[i])
    tangent+=np.einsum('nik,nkj->nij',B[:,1:3],base.s[i])*np.stack((w[0],TAU*w[1]),axis=1)[:,:,None]
    return position,tangent

class PhysicalHeight:
    def __init__(self,body,profile,coef):
        self.base=body;self.profile=profile;self.coef=coef
        self.F=body.F;self.c=body.c;self.s=body.s;self.cache={}
        if not hasattr(body,'shared_height_reference'):body.shared_height_reference={}
        if np.max(abs(at(0.,self.F.mc)))>1e-13:raise ValueError('this initial material clock requires explicit inversion')
    def jets(self,t,y,v,parent=None):
        cache=self.base.shared_height_reference;key=(float(t),y.tobytes(),v.tobytes())
        if key in cache:
            original,T,loc=cache[key];return copy(original),T,loc
        q=copy(self.base.point(float(t),y,v,parent));Y,V,J,_=bank.map2(y,v,at(t,self.F.mc))
        pos,raw=initial_material(self.base.base,Y,V);w=Points(self.F.W.p,y,TAU*v).w
        T=J.swapaxes(-1,-2)@raw/np.stack((w[0],TAU*w[1]),axis=1)[:,:,None]
        loc=pos[:,2]
        norm=q.inv@T
        err=float(np.max(abs(norm@norm.swapaxes(-1,-2)-np.eye(2))))
        if err>2e-7:raise ArithmeticError(('the fixed three-Gram target and its actual vertical covector disagree',err))
        if len(cache)>80:cache.clear()
        cache[key]=q,T,loc
        return copy(q),T,loc
    def point(self,t,y,v,parent=None):
        q,T,h=self.jets(t,y,v,parent);B,_=self.profile.basis(h);T=T.copy()
        T[:,:,2]*=np.sqrt(1.+B@self.coef[0])[:,None]
        q.inv=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(-1,-2)))
        q.z=self.profile.transform(q.z,at(t,self.coef));return q
    def any(self,t,xy):
        xy=np.asarray(xy);key=(float(t),xy.tobytes())
        if key not in self.cache:
            if len(self.cache)>35:self.cache.clear()
            self.cache[key]=self.point(t,xy[:,0],xy[:,1])
        return self.cache[key]

class PhysicalAudit(DiskAudit):
    def polar(self,t):
        p=self.g.ref.pole0;body=self.W.base
        def pole(s):
            z=p+bank.POLE@at(s,self.W.F.parent)+body.ext.pole(s,body.sigma)
            return self.W.profile.transform(z[None],at(s,self.W.coef))[0]
        z=pole(t);q=pole(0.)
        v=np.linalg.solve(np.linalg.cholesky(q[1:3]@q[1:3].T),z[1:3])
        return float(np.max(abs(np.linalg.eigvalsh(v@v.T)-1))),float(bank.RNEW*np.max(abs(tensor(z[None])[3])))

def regular_polar_path_quadrature(points,edges,requested):
    """Open composite Gauss nodes on each actual segment, including segments that pass through the pole."""
    for order in range(requested,requested+16):
        nodes,weights=np.polynomial.legendre.leggauss(order)
        parameters=np.concatenate([(part+(1.+nodes)/2.)/4. for part in range(4)])
        safe=True
        for start in range(0,len(edges),128):
            pair=edges[start:start+128];origin=points[pair[:,0]]
            d=points[pair[:,1]]-origin
            samples=origin[:,None,:]+parameters[None,:,None]*d[:,None,:]
            if np.any(np.sum(samples*samples,axis=2)<1e-13):
                safe=False
                break
        if safe:return parameters,np.tile(weights/8.,4),order
    raise ArithmeticError('no regular polar quadrature rule on every material segment')

class RouteTable:
    def __init__(self,body,profile,data,order,range_):
        self.profile=profile;self.bounds=range_
        ids=data['edges'];edge=ids[np.all(ids>0,axis=1)];p=data['coord']
        s,self.w,self.order=regular_polar_path_quadrature(p,edge,order)
        blocks=[]
        for j in range(0,len(edge),16):
            e=edge[j:j+16];a=p[e[:,0]];d=p[e[:,1]]-a
            x=a[:,None,:]+s[None,:,None]*d[:,None,:];r2=np.sum(x*x,axis=2)
            if np.min(r2)<1e-18:raise ArithmeticError('path quadrature reached the singular polar coordinate')
            y=np.maximum(0.,1.-r2).ravel();v=(np.arctan2(x[:,:,1],x[:,:,0])/TAU).ravel()
            dirs=np.stack((-2*np.einsum('nki,ni->nk',x,d),(x[:,:,0]*d[:,None,1]-x[:,:,1]*d[:,None,0])/(TAU*r2)),axis=2).reshape(-1,2)
            pos,tang=initial_material(body.base,y,v);speed=np.einsum('ni,nij->nj',dirs,tang)
            z=pos[:,2]
            b=profile.basis(z)[0];a2=np.sum(speed[:,:2]**2,axis=1);b2=speed[:,2]**2
            blocks.append((a2.reshape(len(e),-1),b2.reshape(len(e),-1),b.reshape(len(e),-1,profile.n)))
            body.base.cache.clear();body.base.F.jet_cache.clear();body.base.F.any_cache.clear();body.base.F.O.fixed.clear()
        self.blocks=blocks;self.e=edge-1
        lhs=[];rhs=[]
        for a2,b2,b in blocks:
            intercept,slope=quadratic_route_minorant(a2,b2,*range_)
            lhs.append((intercept+slope)@self.w);rhs.append(np.einsum('ij,ijk,j->ik',slope,b,self.w))
        self.intercepts=np.concatenate(lhs);self.coeff=np.vstack(rhs)
    def lengths(self,c):
        return np.concatenate([np.sqrt(a2+b2*(1.+B@c))@self.w for a2,b2,B in self.blocks])
    def graph(self,V,data):
        P=bank.Graph.__new__(bank.Graph);P.W=V;P.e=self.e;P.i,P.j=self.e.T;P.L=self.lengths(V.coef[0]);P.pts={}
        xy=data['coord'][1:];P.y=np.maximum(0.,1.-np.sum(xy*xy,axis=1));P.y[P.y<1e-12]=0.
        P.v=np.arctan2(xy[:,1],xy[:,0])/TAU
        Z,_=P.native(0.);P.lower=2*bank.RNEW*np.sin(np.minimum(np.pi/2,bank.mag(Z[P.i]-Z[P.j])/(2*bank.RNEW)))
        return P

def covector_witness(f,g):
    a=np.stack((-f[:,1,2],f[:,0,2]),axis=1);b=np.stack((-g[:,1,2],g[:,0,2]),axis=1)
    H=f[:,:,:2]@f[:,:,:2].swapaxes(-1,-2);G=g[:,:,:2]@g[:,:,:2].swapaxes(-1,-2)
    v=np.abs(np.einsum('ni,nij,nj->n',a,G-H,b))
    den=np.sqrt(np.maximum(0.,np.einsum('ni,nij,nj->n',a,H,a)*np.einsum('ni,nij,nj->n',b,G,b)))
    xi=np.divide(v,den,out=np.zeros_like(v),where=den>1e-17)
    return 2*xi/(np.hypot(2.,xi)+xi)

def local_two_slope_floor(T0,T1,limits):
    """Exact closed two-slope Loewner test on nonparallel height covectors, evaluated numerically."""
    w0=T0[:,:,2];w1=T1[:,:,2]
    a=np.stack((-w0[:,1],w0[:,0]),axis=1);b=np.stack((-w1[:,1],w1[:,0]),axis=1)
    m=np.linalg.norm(a,axis=1);n=np.linalg.norm(b,axis=1);a/=np.maximum(m[:,None],1e-280);b/=np.maximum(n[:,None],1e-280)
    regular=(m>0.)&(n>0.)&(abs(a[:,0]*b[:,1]-a[:,1]*b[:,0])>2e-6)
    apply=lambda v,T:np.einsum('ni,nij->nj',v,T)
    a0=apply(a,T0);b0=apply(b,T0);a1=apply(a,T1);b1=apply(b,T1)
    dot=lambda x,y:np.einsum('ni,ni->n',x,y)
    A=dot(a0[:,:2],a0[:,:2]);E=dot(b1[:,:2],b1[:,:2]);C=dot(a0[:,:2],b0[:,:2]);D=dot(a1[:,:2],b1[:,:2])
    xl=dot(a1[:,:2],a1[:,:2])+limits[0]*a1[:,2]**2;xu=xl+(limits[1]-limits[0])*a1[:,2]**2
    yl=dot(b0[:,:2],b0[:,:2])+limits[0]*b0[:,2]**2;yu=yl+(limits[1]-limits[0])*b0[:,2]**2
    def ratio(p,d):
        # Zero off-diagonal requires only nonnegative diagonal pivots.
        v=np.divide(p*p,d,out=np.full_like(d,np.inf),where=d>0.);return np.where(p==0.,0.,v)
    def feasible(e):
        low=1.-e;up=1.+e;minus=D-low*C;plus=D-up*C
        dl=xu-low*A;du=up*A-xl
        lo=np.maximum(yl,(E+ratio(plus,du))/up);hi=np.minimum(yu,(E-ratio(minus,dl))/low)
        pa=abs(minus)*np.sqrt(low);pb=abs(plus)*np.sqrt(up);den=up*pa+low*pb
        y=np.divide(E*(pa+pb),den,out=E.copy(),where=den>0.)
        y=np.maximum(lo,np.minimum(hi,y))
        return (dl>=0.)&(du>=0.)&(lo<=hi)&(ratio(minus,E-low*y)+ratio(plus,up*y-E)<=2.*e*A)
    lo=np.zeros(len(A));hi=np.full(len(A),1.-1e-12)
    with np.errstate(invalid='ignore',divide='ignore',over='ignore'):
        for k in range(32):
            e=(lo+hi)/2;ok=feasible(e);lo=np.where(ok,lo,e);hi=np.where(ok,e,hi)
    return np.where(regular,lo,0.),regular

def direction(body,profile,c,route,data,kept,eps,trust,limits):
    from scipy.optimize import linprog
    from scipy import sparse
    V=PhysicalHeight(body,profile,c);P=route.graph(V,data);p=profile.n;nt=len(TIMES);nv=p*nt
    rows=[];bounds=[];witness=[];local=[]
    def append(A,b):
        rows.append(sparse.csr_matrix(A));bounds.extend(np.broadcast_to(b,(len(A),)).tolist())
    def spread(A,t,Q):
        j=int(np.clip(np.searchsorted(TIMES,t,'right')-1,0,nt-2));u=(t-TIMES[j])/(TIMES[j+1]-TIMES[j])
        A[:,j*p:(j+1)*p]+=(1-u)*Q;A[:,(j+1)*p:(j+2)*p]+=u*Q
    yy=np.unique(np.r_[0.,.002,.009,.019,.037,.051,.08,.12,.22,.43,.69,.85,.96,.988,(np.arange(24)+.31)/24]);uu=(np.arange(51)+.19)/51
    y0,u0=np.meshgrid(yy,uu,indexing='ij');M=np.c_[y0.ravel(),u0.ravel()]
    times=np.unique(np.r_[TIMES,np.linspace(0.,1.,13)])
    l,h=limits;dirs=np.c_[np.cos(np.pi*np.arange(12)/12),np.sin(np.pi*np.arange(12)/12)]
    for t in times:
        t=float(t);extra=np.array(sorted(kept.get(t,[]))).reshape(-1,2);xy=np.vstack((M,extra[extra[:,0]<1.]))
        q,T,Z0=V.jets(t,xy[:,0],xy[:,1]);F=q.z[:,1:3];Z=q.z[:,0,2];B,D=profile.basis(Z);B0,_=profile.basis(Z0)
        floor=covector_witness(T,F);j=np.argmax(floor);witness.append([float(floor[j]),t,xy[j].tolist()])
        ef,mask=local_two_slope_floor(T,F,limits);j=np.argmax(ef);local.append([float(ef[j]),t,xy[j].tolist(),int(mask.sum())])
        G,_,N,K,principal=tensor(q.z);s0=np.einsum('ni,ni->n',N[:,:2],N[:,:2]);b=N[:,2]**2
        H0=T@T.swapaxes(-1,-2)
        for a in dirs:
            v=np.einsum('nji,j->ni',q.inv,a)
            U=np.einsum('ni,nij->nj',v,T);X=np.einsum('ni,nij->nj',v,F);g=np.sum(X*X,axis=1);g0=np.sum(U*U,axis=1)
            for sg in (-1.,1.):
                k=1.+sg*eps;Q=sg*X[:,2,None]**2*B;Q0=-sg*k*U[:,2,None]**2*B0
                val=sg*(g-k*g0)+Q@at(t,c)+Q0@c[0]
                ix=np.argsort(val)[-90:];A=np.zeros((len(ix),nv+3));A[:,:p]=Q0[ix];spread(A,t,Q[ix])
                A[:,nv]=-1.;append(A,-sg*(g[ix]-k*g0[ix]))
        R=bank.RNEW
        rays=[principal[:,:,0],principal[:,:,1]]+[np.einsum('nij,j->ni',principal,a) for a in dirs[1::2]]
        vl=np.sqrt(l*(s0*l+b));vh=np.sqrt(h*(s0*h+b));dl=(vh-vl)/(h-l);li=vl+(1.-l)*dl
        center=1.+B@at(t,c);sv=np.sqrt(center*(s0*center+b));vs=center*sv;vsd=sv+center*(2*s0*center+b)/(2*sv);vi=vs+(1.-center)*vsd
        for v in rays:
            Tt=np.einsum('ni,nij->nj',v,F);Gv=np.sum(Tt*Tt,axis=1);Pz=Tt[:,2]**2;horiz=Gv-Pz
            sq=np.c_[v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2];second=np.einsum('ni,nij,nj->n',sq,q.z[:,3:],N)
            for sg in (-1.,1.):
                base=sg*R*second-li*horiz-vi*Pz
                Q=(sg*R*second-dl*horiz-vsd*Pz)[:,None]*B+(.5*sg*R*N[:,2]*Pz)[:,None]*D
                ix=np.argsort(base+Q@at(t,c))[-65:];A=np.zeros((len(ix),nv+3));spread(A,t,Q[ix]);A[:,nv+1]=-1.;append(A,-base[ix])
        V.cache.clear();body.cache.clear()
    ids=np.isin(P.i+1,data['index'])&np.isin(P.j+1,data['index'])
    Y,_=P.native(1.);d=bank.mag(Y[P.i[ids]]-Y[P.j[ids]])
    A=np.zeros((len(d),nv+3));A[:,:p]=-route.coeff[ids];A[:,nv+2]=-route.intercepts[ids]
    append(A,route.intercepts[ids]-d)
    # All Bernstein coefficients of the primitive are nonpositive, independently of the material/time evaluation mesh.
    widths=(profile.knots[profile.k+1:]-profile.knots[:-(profile.k+1)])/(profile.k+1)
    A=np.zeros((p,nv+3));A[:,:p]=np.tril(np.ones((p,p)))*widths[None,:];append(A,0.)
    boxes=[(0.,0.) if j in (0,1,p-2,p-1) else (max(l-1.,v-trust),min(h-1.,v+trust)) for row in c for j,v in enumerate(row)]
    sol=linprog(np.r_[np.zeros(nv),1.,2.9,1.7],A_ub=sparse.vstack(rows),b_ub=bounds,bounds=boxes+[(0.,None)]*3,method='highs')
    if not sol.success:raise ArithmeticError(('joint initial-height and all-time linear guide',sol.message))
    cc=sol.x[:nv].reshape(nt,p).copy()
    # Roundoff on a tight primitive row is removed by a real reduction of one free control, followed by exact re-verification.
    for j in range(2,p-2):
        if not profile.primitive_certificate(cc[0])['diameter_comparison']:
            cc[0,j]=max(l-1.,cc[0,j]-2e-10)
    return cc,dict(rows=len(bounds),bounds=sol.x[-3:].tolist(),height_only_invariant=max(witness),all_phase_witnesses=witness,independent_positive_slope_floor=max(local),all_local_slope_tests=local)


def main(root,aux,out,recovered=None):
    import json
    from fractions import Fraction
    W,rim,old,tab,five=restore(root,aux)
    prior=json.loads(next(aux.rglob('whole_five_step_world_with_literal_disk_extension_of_its_new_waist_and_actual_three_component_corrections.json')).read_text())
    stages=list(aux.rglob('signed_waist_angle_changes_at_every_true_time_knot_on_the_complete_attained_fifth_sphere.json'))
    if len(stages)>1:raise ValueError('ambiguous attained variable waist')
    prev=json.loads(stages[0].read_text()) if stages else prior
    if 'independent' not in prior or 'independent' not in prev:raise ValueError('a genuinely restored completed whole cap is required')
    old=old+np.asarray(prior['coeff']);coef=np.array(prior['angular_controls'])
    angular=np.array(prev['controls']) if stages else np.outer(TIMES,coef)
    ext=make_fields(W,rim,angular,prior['m'])[0];body=DiskWorld(W,old,ext,prior['sigma'])
    data=np.load(next(aux.rglob('genuine-initial-material-paths-common-planar-waist-skeleton-and-integer-vector-flows.npz')))
    _,budget=bank.diameter_radius(W.s);r=bank.RNEW
    seam=body.any(0.,np.c_[np.zeros(31),np.arange(31)/31]).z;H=float(np.mean(seam[:,0,2]))
    if np.ptp(seam[:,0,2])>3e-11:raise ValueError('non-horizontal actual join')
    ty=np.linspace(.001,.997,137);tv=(np.arange(len(ty))*.21987)%1.;zref,ts=initial_material(W,ty,tv);real=body.any(0.,np.c_[ty,tv]).z
    err=max(np.max(abs(zref-real[:,0])),np.max(abs(ts-CommonLengths(W).tangents(ty,tv))))
    if err>2e-9:raise ArithmeticError(('inconsistent actual initial material position or tangent',err))
    maxz=float(Fraction(budget['diameter_upper']))/2.
    profile=HeightProfile(np.linspace(H+1e-5,maxz+.06,13));c=np.zeros((len(TIMES),profile.n));limits=(.42,1.72)
    kept={}
    for t,y,v in prev.get('kept',prior['kept']):
        if y<1:kept.setdefault(float(t),set()).add((y,v))
    out.mkdir(exist_ok=True);file=out/'one_jointly_attained_initial_vertical_metric_and_all_true_waist_cap_phases.json'
    record=dict(physical_source='signed time knots' if stages else 'literal harmonic waist field',
                source_independent=prev['independent'],angular_controls=angular.tolist(),waist_extension_order=prior['m'],
                waist_extension_sigma=prior['sigma'],world_coefficients=old.tolist(),diameter=budget,
                height_breaks=profile.u.tolist(),time=TIMES.tolist(),degree=profile.k,steps=[],trials=[],coef=c.tolist())
    stamp=lambda:file.write_text(json.dumps(record))
    zero=np.zeros_like(old)
    def audit(co,table,nt,nn,nu,energy,search):
        V=PhysicalHeight(body,profile,co);P=table.graph(V,data);fem=bank.MatrixEnergy(V,*energy);A=PhysicalAudit(V,nn,nu,.383)
        tt=np.unique(np.r_[TIMES,np.linspace(0.,1.,nt),tab['time']]);val=A.aggregate(zero,tt,P,fem,kept,True,search)
        peak=-1.;cinfo=None
        ys,us=np.meshgrid(np.unique(np.r_[.0002,.002,.01,.037,.072,.15,.4,.72,.985,(np.arange(nn//2)+.427)/(nn//2)]),(np.arange(nu)+.43)/nu,indexing='ij')
        xy=np.c_[ys.ravel(),us.ravel()]
        for t in tt:
            t=float(t);z=V.any(t,xy).z;band=WaistContacts(V,t,[],prior['sigma'],2*nu+1,tensor,r)
            hi,lo,*_=band.price(z,np.zeros((*z.shape,0)));ij=np.unravel_index(np.argmax(hi),hi.shape)
            if hi[ij]>peak:
                peak=float(hi[ij]);cinfo=(t,(-1,1)[ij[0]],xy[ij[1]].tolist(),peak,float(lo[ij]))
            V.cache.clear()
        oldcontact=val['contact'];val['contact']=max(oldcontact,peak);val['score']+=1.5*(val['contact']-oldcontact);val['cylindrical_window']=cinfo
        return val
    if recovered is None:
        stamp()
        route=RouteTable(body,profile,data,10,limits)
        cur=audit(c,route,15,33,91,(15,39),5);record['initial']=cur;stamp()
        ferr=0.
        rng=np.random.default_rng(89)
        for t in (.0,.41,1.):
            y=rng.uniform(.003,.999,57);v=rng.uniform(0.,1.,57);q=body.any(t,np.c_[y,v]).z
            cc=rng.uniform(-.37,.52,profile.n);cc[:2]=0.;cc[-2:]=0.;a=profile.transform(q,cc,12);b=profile.transform(q,cc,23)
            ferr=max(ferr,float(np.max(abs(a-b))))
            vals,_,n0,k0,_=tensor(q);vals2,_,n1,k1,_=tensor(b);B,D=profile.basis(q[:,0,2]);v0=1.+B@cc;vp=D@cc
            P=q[:,1:3,2];pg=P[:,:,None]*P[:,None,:];G=vals+(v0-1.)[:,None,None]*pg
            nz=n0[:,2];sv=np.sqrt((1.-nz**2)*v0**2+nz**2*v0);oldII=np.einsum('ni,nji->nj',n0,q[:,3:])
            ip=P[:,0];jp=P[:,1];newII=(v0[:,None]*oldII+.5*(nz*vp)[:,None]*np.c_[ip*ip,ip*jp,jp*jp])/sv[:,None]
            err=max(np.max(abs(vals2-G)),np.max(abs(np.einsum('ni,nji->nj',n1,b[:,3:])-newII)))
            if err>2e-8:raise ArithmeticError(('actual world two-jets disagree with height focal formulas',err))
        if ferr>1e-10:raise ArithmeticError(('positive height integral independent orders',ferr))
        record['position_quadrature_error']=ferr;print('SOURCE WITH THE ENTIRE TRUE INITIAL METRIC AND ITS VERTICAL COVECTOR',cur['gram'],cur['focus'],cur['network_peak'],ferr,flush=True)
        trust=.29
        for j in range(4):
            cc,model=direction(body,profile,c,route,data,kept,max(.025,cur['gram']-.09),trust,limits)
            record['latest_model']=model;stamp();good=False
            for frac in (1.,.5,.25,.125):
                trial=(1.-frac)*c+frac*cc;cert=profile.primitive_certificate(trial[0])
                if not cert['diameter_comparison'] or not cert['diffeomorphism']:continue
                val=audit(trial,route,15,33,91,(15,39),4)
                row=dict(step=j,factor=frac,coef=trial.tolist(),initial_diameter_certificate=cert,gram=val['gram'],focus=val['focus'],contacts=val['contact'],
                         network=val['network_peak'],energy=val['energy_peak'],score=val['score'],worst=val['worst_focal']);record['trials'].append(row);stamp()
                if val['score']<cur['score']-1e-5 and val['gram']<=cur['gram']+.0005 and val['focus']<=cur['focus']+.001 and val['contact']<=cur['contact']+.0006:
                    c=trial;cur=val;record['coef']=c.tolist();record['steps'].append(row);stamp();good=True
                    print('ATTAINED CHANGE OF THE INITIAL INDUCED METRIC AND THE COMPLETE PHYSICAL CAP FAMILY',j,frac,val['gram'],val['focus'],val['contact'],val['network_peak'],val['energy_peak'],flush=True);break
            trust=min(.34,1.15*trust) if good else .38*trust
            if trust<.015:break
    else:
        for key in ('world_coefficients','angular_controls','waist_extension_order','waist_extension_sigma','time','height_breaks','degree','diameter'):
            if recovered[key]!=record[key]:
                raise ValueError(('the saved height field has a different physical parent',key))
        if not recovered.get('steps') or recovered['coef']!=recovered['steps'][-1]['coef']:
            raise ValueError('the saved height coefficients are not the last accepted physical step')
        c=np.asarray(recovered['coef'],float)
        if c.shape!=(len(TIMES),profile.n) or not np.isfinite(c).all():
            raise ValueError('invalid saved height controls')
        cert=profile.primitive_certificate(c[0])
        if cert!=recovered['steps'][-1]['initial_diameter_certificate'] or not cert['diameter_comparison'] or not cert['diffeomorphism']:
            raise ArithmeticError('the attained initial height field failed its exact diameter check')
        if any(not profile.primitive_certificate(row)['diffeomorphism'] for row in c):
            raise ArithmeticError('a recovered height derivative lost positivity')
        record=recovered.copy()
        record['recovered_accepted_height_field']=True
        stamp()
        print('RESTORED THE SAVED HEIGHT COEFFICIENTS AND EXACT INITIAL DIAMETER CERTIFICATE',len(record['steps']),cert,flush=True)
    route=RouteTable(body,profile,data,20,limits);final=audit(c,route,33,62,181,(27,67),21)
    record.update(independent=final,independent_route_quadrature_order=route.order,initial_diameter_certificate=profile.primitive_certificate(c[0]),kept=[[t,*p] for t,a in kept.items() for p in sorted(a)]);stamp()
    last=PhysicalHeight(body,profile,c);envelope=boundary_path_envelope(route.graph(last,data),rim,last)
    record['terminal_rim_registration']=envelope
    if stages and 'initial_waist_speed_upper' in prev['moment_enclosures']:
        speed=prev['moment_enclosures']['initial_waist_speed_upper'];record['initial_waist_speed_upper']=speed
        record['conditional_reach_point_cloud']=(prev['conditional_reach_point_cloud'] if not np.any(c[0]) and 'conditional_reach_point_cloud' in prev else reach_route_cloud(last,speed))
        print('CONDITIONAL REACH ROUTES OF THE NEW INITIAL HEIGHT WORLD',[(r['allowed_euclidean_position_error'],r['initial_rim_distance_upper'],r['common_free_metric_epsilon_lower']) for r in record['conditional_reach_point_cloud']['point_box_cases']],flush=True)
    print('FREE INITIAL INDUCED METRIC PATH ENVELOPE FOR ALL TERMINAL WAIST CLOCKS',envelope['initial_rim_intrinsic_upper_from_quadrature_paths'],envelope['complete_arclength_registration'],flush=True)
    record.update(independent=final,initial_diameter_certificate=profile.primitive_certificate(c[0]),
                  kept=[[t,*p] for t,a in kept.items() for p in sorted(a)]);stamp()
    print('INDEPENDENT NEW INITIAL WORLD AND ALL MACRO WAIST AND TWO-SIDED CAP CONTACT PRICES',len(record['steps']),final['gram'],final['focus'],final['contact'],final['network_peak'],final['energy_peak'],final['cylindrical_window'],flush=True)
    return record
if __name__=='__main__':main(*(Path(p) for p in __import__('sys').argv[1:4]))
