"""The fixed metric's vector Laplacian and the finite-tolerance integral rows on actual jets."""
import numpy as np

from r935_actual_broad_shoulder_and_shared_closed_material import A,B,CENTRAL,WAIST,step,step1
from r935_long_shoulder_and_shallow_cap_material_for_reach_one_tenth import Z0
from r935_actual_long_shoulder_cartesian_curvature_contacts_and_image import Mesh,Report,dot,evaluate as geometric_evaluate


RSTAR=37/125


def coefficients(F,y):
    if hasattr(F,'radial_data'):
        r,ry,ryy,m,my=F.radial_data(np.asarray(y,float))
        K=-(ryy*m-ry*my)/(r*m**3);K[np.asarray(y)>=B]=0.
        G=F.reference(np.asarray(y,float))['M']
        if np.max(abs(G[:,0,0]-m*m))+np.max(abs(G[:,1,1]-r*r))+np.max(abs(G[:,0,1]))>1e-9:
            raise ArithmeticError('different arclength-radius target in the vector Laplacian')
        return np.stack([1/m**2,ry/(r*m**2)-my/m**3,1/r**2,K,r,m],axis=1)
    y=np.asarray(y,float);r=np.empty_like(y);ry=r.copy();ryy=r.copy();m=r.copy();my=r.copy()
    a=y<=A;b=(y>A)&(y<B);c=y>=B
    x=y[a];z=F.height(x);zy=F.height(x,1);zyy=F.height(x,2);t=(z-Z0)/F.dz
    gy=step1(t)*zy/F.dz
    gyy=60*t*(1-t)*(1-2*t)*(zy/F.dz)**2+step1(t)*zyy/F.dz
    r[a]=WAIST+(F.r1-WAIST)*step(t);ry[a]=(F.r1-WAIST)*gy;ryy[a]=(F.r1-WAIST)*gyy
    m[a]=np.hypot(zy,CENTRAL*gy);my[a]=(zy*zyy+CENTRAL**2*gy*gyy)/m[a]
    u=(B-y[b])/(B-A);du=-1/(B-A)
    pos=F.turn(u);first=du*F.turn(u,1);second=du**2*F.turn(u,2)
    r[b]=pos[:,0];ry[b]=first[:,0];ryy[b]=second[:,0]
    m[b]=np.linalg.norm(first,axis=1);my[b]=dot(first,second)/m[b]
    r[c],ry[c],ryy[c]=F.flat(y[c]);m[c]=-ry[c];my[c]=-ryy[c]
    if np.min(m)<=0 or np.min(r)<=0:raise ValueError('nonpositive fixed target')
    K=-(ryy*m-ry*my)/(r*m**3);K[c]=0.
    M=F.reference(y)['M']
    if max(np.max(abs(M[:,0,0]-m*m)),np.max(abs(M[:,1,1]-r*r)),np.max(abs(M[:,0,1])))>1e-9:
        raise ArithmeticError('different frozen metric used in the Laplacian')
    return np.stack([1/m**2,ry/(r*m**2)-my/m**3,1/r**2,K,r,m],axis=1)


def window(x):
    a=np.maximum(0.,1-x*x)
    return a**3,-6*x*a**2


def extend(R,C,F,D,tests,eta):
    y=C.grid.y;p=C.grid.p;ids=C.upper;Y=C.Y[ids]
    YY,PP=np.meshgrid(y,p,indexing='ij')
    c1,c2,c3,K,r,m=np.repeat(coefficients(F,y),len(p),axis=0).T
    scale=1/RSTAR+RSTAR*K
    if np.any(scale<=0):raise ValueError('nonpositive required mean-curvature radius on the sampled fixed material')
    L=c1[:,None]*Y[:,3]+c2[:,None]*Y[:,1]+c3[:,None]*Y[:,5]
    norm=np.linalg.norm(L,axis=1);U=L/np.maximum(norm[:,None],np.finfo(float).tiny)
    dL=None
    if R.gradient:
        J=C.columns(ids)
        dL=c1[:,None,None]*J[:,:,3]+c2[:,None,None]*J[:,:,1]+c3[:,None,None]*J[:,:,5]
    def location(vertex,i):
        return dict(C.labels(vertex),K_g=float(K[i]),mean_vector=L[i].tolist(),norm=float(norm[i]),
                    fixed_radius=RSTAR,bound=float(scale[i]),bound_at_sampled_radius=float(10/D+.1*D*K[i]))
    probe_axis=getattr(R,'probe_axis',None)
    if probe_axis is None:
        tested=norm;direction=U
    else:
        tested=L@probe_axis;direction=np.broadcast_to(probe_axis,L.shape)
    R.add('laplace',tested/scale-1,ids,lambda i:dot(dL[i],direction[i,None])/scale[i,None],location)
    # Actual derivative of both the projection and the Laplacian at the fixed registration.
    for col in (1,2):
        T=Y[:,col];length=np.linalg.norm(T,axis=1);t=T/length[:,None]
        signed=dot(L,t);unit=np.maximum(scale,1.)
        def tg(i):
            dt=J[i,:,col]-t[i,None]*dot(J[i,:,col],t[i,None])[...,None]
            grad=(dot(t[i,None],dL[i])+dot(L[i,None],dt)/length[i,None])/unit[i,None]
            return grad if probe_axis is not None else np.sign(signed[i,None])*grad
        R.add('tangent',(signed if probe_axis is not None else abs(signed))/unit,ids,tg,
              lambda vertex,i:dict(location(vertex,i),tangent=col,component=float(signed[i])))
    # Nonconstant, nonnegative compact tests in the original material coordinates.
    h=np.diff(y);wy=np.r_[h[0],h[:-1]+h[1:],h[-1]]/2
    weight=(2*np.pi/len(p))*np.repeat(wy,len(p))
    Yy,Yp=Y[:,1],Y[:,2];W=np.cross(Yy,Yp);area=np.linalg.norm(W,axis=1)
    H=dot(Y[:,3:],W[:,None]);det=H[:,0]*H[:,2]-H[:,1]**2
    density=det/area**3
    if R.gradient:
        dW=np.cross(J[:,:,1],Yp[:,None])+np.cross(Yy[:,None],J[:,:,2])
        wdw=dot(W[:,None],dW);darea=wdw/area[:,None]
        dH=dot(dW[:,:,None],Y[:,None,3:])+dot(W[:,None,None],J[:,:,3:])
        ddet=(H[:,2,None]*dH[:,:,0]-2*H[:,1,None]*dH[:,:,1]+H[:,0,None]*dH[:,:,2])
        ddensity=ddet/area[:,None]**3-3*det[:,None]*wdw/area[:,None]**5
    # Stable expression for sqrt((1+eta)/(1-eta))-1 at small positive eta.
    kh=np.sqrt((1+eta)/(1-eta));error_factor=(2*eta/(1-eta))/(1+kh)*np.sqrt(1+eta)
    for test in tests:
        yc,width,ang,aw=test
        if not (0<yc-width<yc+width<1 and 0<aw<np.pi):raise ValueError('test touches a hard boundary or angular branch cut')
        f,df=window((YY.ravel()-yc)/width)
        a,da=window(((PP.ravel()-ang+np.pi)%(2*np.pi)-np.pi)/aw)
        psi=f*a;dy=df*a/width;dp=f*da/aw
        l=weight*(r/m)*dy;e=weight*(m/r)*dp;g=weight*psi
        v=l@Yy+e@Yp;length=float(np.linalg.norm(v))
        physical=float(g@(area/RSTAR+RSTAR*density))
        tolerance=float(error_factor*(weight*m*r)@np.sqrt((dy/m)**2+(dp/r)**2))
        unit=float(g@(m*r))/RSTAR
        if unit<=0:continue
        value=((float(v@probe_axis) if probe_axis is not None else length)-physical-tolerance)/unit
        def weak(_):
            dv=np.einsum('n,nka->ka',l,J[:,:,1])+np.einsum('n,nka->ka',e,J[:,:,2])
            av=probe_axis if probe_axis is not None else (np.zeros(3) if length==0 else v/length)
            return ((dv@av-g@(darea/RSTAR+RSTAR*ddensity))/unit)[None]
        R.add('weak',[value],[0],weak,lambda *_:dict(grid=C.grid.id,phase=C.beta,test=test,
              dirichlet=length,curvature_and_area=physical,finite_metric_allowance=tolerance,normalization=unit,
              actual_gauss_density_integral=float(g@density),positive_weighted_area=float(g@area)))


def evaluate(S,grid,phases,screen,*,derivatives):
    out,rows=geometric_evaluate(S,grid,phases,screen,derivatives=derivatives)
    R=Report(screen['active_per_group'],derivatives)
    for beta in phases:
        C=Mesh(S,grid,beta)
        extend(R,C,S.base,out['D'],screen['compact_tests'],screen['eta_for_weak_necessary_rows'])
    out['peak'].update(R.peak)
    return out,rows+R.rows


def verify_rows(S,cfg,grid,*,rebuild=None):
    """Two independent centered controls at fixed labels; all weak patches use their own actual curvature."""
    from r935_spatial_splines_across_the_long_shoulder_and_free_waist import SpatialSurface
    if rebuild is None:rebuild=lambda q:SpatialSurface(S.parent,S.basis,q)
    rules=cfg['extra_rows'];ph=.71
    class Probe:
        def __init__(self,deriv,direction):
            self.gradient=deriv;self.direction=direction;self.value=[];self.diff=[];self.labels=[]
            self.probe_axis=np.array([1.,2.,-3.])/np.sqrt(14.)
        def add(self,kind,values,indices,gradient,location):
            n=len(values)
            fixed=np.unique(np.linspace(0,n-1,min(21,n),dtype=int))
            self.value.extend(np.asarray(values)[fixed].tolist())
            self.labels.extend([kind]*len(fixed))
            if self.gradient:self.diff.extend((np.asarray(gradient(fixed))@self.direction).tolist())
    def probe(Y,d,deriv):
        from r935_ordered_ball_and_reference_diameter_convex_cuts import diameter_pair
        P=Probe(deriv,d);C=Mesh(Y,grid,ph)
        true_D,_=diameter_pair(Mesh(Y,grid,0.).Y[:,0])
        extend(P,C,S.base,true_D,rules['compact_tests'],rules['eta_for_weak_necessary_rows'])
        return P
    result=[]
    for seed in (3.,11.):
        d=np.cos(seed+np.arange(len(S.q))*np.sqrt(2.))+np.sin(seed*np.arange(len(S.q)))
        d/=np.linalg.norm(d);eps=cfg['jacobian_step']
        p=probe(S,d,True)
        hi=probe(rebuild(S.q+eps*d),d,False)
        lo=probe(rebuild(S.q-eps*d),d,False)
        fd=(np.asarray(hi.value)-np.asarray(lo.value))/(2*eps)
        analytic=np.asarray(p.diff);error=abs(fd-analytic)/np.maximum(1.,np.maximum(abs(fd),abs(analytic)))
        groups={}
        for family in ('laplace','tangent','weak'):
            ids=np.flatnonzero(np.asarray(p.labels)==family);i=ids[np.argmax(error[ids])]
            groups[family]=dict(rows=len(ids),maximum=float(error[i]),worst=int(i),
                                analytic=float(analytic[i]),signed_difference=float(fd[i]))
        result.append(dict(seed=seed,step=eps,groups=groups))
    return result
