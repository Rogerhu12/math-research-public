"""Fit real rigid copies of an initial material patch inside a closed moving cap.

The same proper spatial rotation acts on both hemispheres after the original
southern jets have been reflected. Every new tangent and every chord is A+R B.
"""
import numpy as np
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation


I4=np.eye(4)
MIRROR=np.array([1.,1.,-1.])


def rotation_form(M):
    """Quaternion quadratic equal to trace(M.T @ R), scalar quaternion entry first."""
    trace=np.trace(M,axis1=-2,axis2=-1)
    K=np.empty((*M.shape[:-2],4,4))
    K[...,0,0]=trace
    skew=np.stack((M[...,2,1]-M[...,1,2],M[...,0,2]-M[...,2,0],M[...,1,0]-M[...,0,1]),axis=-1)
    K[...,1:,0]=skew;K[...,0,1:]=skew
    K[...,1:,1:]=M+M.swapaxes(-1,-2)-trace[...,None,None]*np.eye(3)
    return K


def outer(x,y):
    return x[...,None]*y[...,None,:]


def squared_length(a,b):
    return (np.sum(a*a+b*b,axis=-1)[...,None,None]*I4+2*rotation_form(outer(a,b)))


def determinant(a,b,c,d,e,f):
    """Coefficient form of det(a+Rb,c+Rd,e+Rf), using R in SO(3)."""
    k=np.sum(a*np.cross(c,e)+b*np.cross(d,f),axis=-1)
    m=(outer(np.cross(c,e),b)+outer(np.cross(e,a),d)+outer(np.cross(a,c),f)
       +outer(a,np.cross(d,f))+outer(c,np.cross(f,b))+outer(e,np.cross(b,d)))
    return k[...,None,None]*I4+rotation_form(m)


def scalar_product_jet(w,z):
    out=w[:,0,None,None]*z
    out[:,1:]+=w[:,1:,None]*z[:,0,None,:]
    for k,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):
        out[:,k]+=w[:,i,None]*z[:,j]+w[:,j,None]*z[:,i]
    return out


def material_cutoff(xy,disk):
    y,u=xy.T;cy,cu,dy,du=disk
    if cy==1.:
        s=(1.-y)/dy;ds=np.tile([-1./dy,0.],(len(y),1));d2=np.zeros((len(y),3))
    else:
        angle=2*np.pi*(u-cu);scale=1.-np.cos(2*np.pi*du)
        s=((y-cy)/dy)**2+(1.-np.cos(angle))/scale
        ds=np.c_[2*(y-cy)/dy**2,2*np.pi*np.sin(angle)/scale]
        d2=np.c_[np.full(len(y),2./dy**2),np.zeros(len(y)),(2*np.pi)**2*np.cos(angle)/scale]
    t=np.clip((s-.25)/.75,0.,1.)
    v=1.-t**3*(10.-15.*t+6.*t*t)
    first=-30.*t*t*(1.-t)**2/.75
    second=-60.*t*(1.-t)*(1.-2.*t)/.75**2
    return np.c_[v,first[:,None]*ds,first[:,None]*d2+second[:,None]*ds[:,[0,0,1]]*ds[:,[0,1,1]]]


def choose_disks(sites,initial,sections,r):
    iv0=np.linalg.inv(np.linalg.cholesky(initial[:,1:3]@initial[:,1:3].swapaxes(1,2)))
    pools=[[],[]]
    for t,z in sections:
        T=z[:,1:3];cross=np.cross(T[:,0],T[:,1]);n=cross/np.linalg.norm(cross,axis=1)[:,None]
        E=iv0@T;error=abs(np.linalg.eigvalsh(E@E.swapaxes(1,2))-1.).max(axis=1)
        ii=(z[:,3:]@n[:,:,None])[:,:,0][:,[0,1,1,2]].reshape(-1,2,2)
        h=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
        curvature=r*abs(np.linalg.eigvalsh(h@ii@h.swapaxes(1,2))).max(axis=1)
        for pool,price in zip(pools,(error,curvature)):
            ids=np.flatnonzero(sites[:,0]>.002)
            for i in ids[np.argsort(price[ids])[-20:]]:pool.append((float(price[i]),float(t),sites[i].tolist()))
    disks=[];witness=[]
    for label,pool in zip(('metric','curvature'),pools):
        for price,t,p in sorted(pool,key=lambda v:-v[0]):
            y,u=p
            if y>.93:d=(1.,0.,min(.18,max(.075,2*(1-y))),.5)
            else:d=(y,u,min(.16,.46*y,.46*(1-y)),.135)
            def separate(a):
                return (abs(d[0]-a[0])>d[2]+a[2] or
                        (d[0]<1. and a[0]<1. and abs((d[1]-a[1]+.5)%1.-.5)>d[3]+a[3]))
            if all(separate(a) for a in disks):
                disks.append(d);witness.append(dict(kind=label,time=t,material=p,value=price));break
    return disks,witness


def patch_sites(disks):
    points=[]
    for y,u,dy,du in disks:
        for s in (.08,.24,.33,.49,.68,.87,1.02):
            for v in (np.arange(17)+.133)/17:
                if y==1.:points.append((1.-dy*s,v))
                else:points.append((y+dy*np.sqrt(s)*np.cos(2*np.pi*v),(u+du*np.sqrt(s)*np.sin(2*np.pi*v))%1.))
    return np.asarray(points).reshape(-1,2)


def template_balls(center_jets,limit,r,sigma):
    from fractions import Fraction
    from math import isqrt
    exact=lambda v:Fraction.from_float(float(v))
    result=[]
    for z in center_jets:
        p=z[0];squared=sum(exact(x)**2 for x in p);den=1<<65
        root=isqrt((squared.numerator*den*den)//squared.denominator)
        rad_upper=Fraction(root+int(root*root*squared.denominator<squared.numerator*den*den),den)
        budget=exact(limit)-rad_upper
        radius=float(min(exact(r)*Fraction(3,5),budget/2)) if budget>0 else 0.
        if radius<.02*r:
            result.append(None);continue
        n=np.cross(z[1],z[2]);n/=np.linalg.norm(n)
        if rad_upper+exact(radius)>exact(limit) or not 0.<exact(sigma)*sum(exact(x)**2 for x in n)<2:
            raise ArithmeticError('the literal initial flattening does not preserve its spatial ball')
        result.append(dict(center=p.tolist(),radius=radius,normal=n.tolist(),sigma=sigma))
    return result


def template_increment(z,ball):
    if ball is None:return np.zeros_like(z)
    d=z.copy();d[:,0]-=np.asarray(ball['center']);n=np.asarray(ball['normal'])
    rr=ball['radius']**2;s=np.sum(d[:,0]**2,axis=1)/rr
    ds=2*np.einsum('na,nia->ni',d[:,0],d[:,1:3])/rr
    d2=2*(np.einsum('na,nia->ni',d[:,0],d[:,3:])+np.sum(d[:,[1,1,2]]*d[:,[1,2,2]],axis=2))/rr
    t=np.clip((s-.25)/.75,0.,1.);first=-30*t*t*(1-t)**2/.75
    second=-60*t*(1-t)*(1-2*t)/.75**2
    eta=np.c_[1-t**3*(10-15*t+6*t*t),first[:,None]*ds,
              first[:,None]*d2+second[:,None]*ds[:,[0,0,1]]*ds[:,[0,1,1]]]
    return -ball['sigma']*scalar_product_jet(eta,(d@n)[:,:,None]*n)


def affine_jets(z0,zt,centers0,centerst,weights,templates=None):
    a=zt.copy();b=np.zeros_like(a)
    for i,w in enumerate(weights):
        old=z0.copy();old[:,0]-=centers0[i]
        if templates is not None:old+=template_increment(z0,templates[i])
        current=zt.copy();current[:,0]-=centerst[i]
        a-=scalar_product_jet(w,current);b+=scalar_product_jet(w,old)
    return np.concatenate((a,a*MIRROR)),np.concatenate((b,b*MIRROR))


def matrix(q):
    q=np.asarray(q);return Rotation.from_quat(np.r_[q[1:],q[0]]).as_matrix()


def commuting_rotation(K,index):
    """Minimize the finite peak on one full circle commuting with the mirror."""
    i,j=index
    c=(K[:,i,i]+K[:,j,j])*.5
    a=(K[:,i,i]-K[:,j,j])*.5;b=K[:,i,j]
    length=np.hypot(a,b);phase=np.arctan2(b,a);tau=2*np.pi
    def candidate(bound):
        if np.any(c-length>bound+2.e-12):return None
        active=(length>1.e-14)&(c+length>bound)
        if not np.any(active):return 0.
        angle=np.arccos(np.clip((bound-c[active])/length[active],-1.,1.))
        start=(phase[active]-angle)%tau;end=(phase[active]+angle)%tau
        wraps=start>end
        l=np.r_[start,np.zeros(wraps.sum())];h=np.r_[np.where(wraps,tau,end),end[wraps]]
        order=np.argsort(l);l=l[order];h=np.maximum.accumulate(h[order])
        left=np.r_[0.,h];right=np.r_[l,tau];gaps=right-left
        k=int(np.argmax(gaps))
        return float((left[k]+right[k])*.5) if gaps[k]>1.e-13 else None
    grid=np.arange(48)*tau/48
    values=np.array([np.max(c+a*np.cos(x)+b*np.sin(x)) for x in grid])
    k=int(np.argmin(values));best=float(grid[k]);upper=float(values[k]);lower=float(np.max(c-length))
    for _ in range(34):
        mid=(lower+upper)*.5
        if upper-lower<1.e-10:break
        x=candidate(mid)
        if x is None:lower=mid;continue
        val=float(np.max(c+a*np.cos(x)+b*np.sin(x)))
        if val<upper:best=x;upper=val
        else:break
    q=np.zeros(4);q[i]=np.cos(best/2);q[j]=np.sin(best/2)
    return q,upper



def multiply(a,b):
    return np.r_[a[0]*b[0]-a[1:]@b[1:],a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:],b[1:])]


def conjugate(a):
    return a*np.array([1.,-1.,-1.,-1.])


def moment_tables():
    unit=np.eye(4);d=np.empty((3,4,4));back=d.copy();moment=np.empty((3,3,4,4))
    for i,q in enumerate(unit):
        for j,p in enumerate(unit):
            d[:,i,j]=2.*multiply(p,conjugate(q))[1:]
            back[:,i,j]=2.*multiply(conjugate(q),p)[1:]
            for k,e in enumerate(unit[1:]):
                x=multiply(multiply(p,e),conjugate(q))
                y=multiply(multiply(q,e),conjugate(p))
                moment[:,k,i,j]=(x+y)[1:]
    return d,back,moment


D,BACK,MOMENT=moment_tables()
UNIT=np.diag([1.,1.,1.,1.,0.,0.,0.,0.])
EYE=np.eye(4)


def blocks(top,cross,bottom=None):
    K=np.zeros((*top.shape[:-2],8,8))
    K[...,:4,:4]=top;K[...,:4,4:]=cross;K[...,4:,:4]=cross.swapaxes(-1,-2)
    if bottom is not None:K[...,4:,4:]=bottom
    return K


def pose_squared(form,a,b,w):
    cross=np.einsum('...i,ijk->...jk',a,D)+np.einsum('...i,ijk->...jk',b,BACK)
    return blocks(form(a,b),w[...,None,None]*cross,(4*w*w)[...,None,None]*EYE)


def pose_triple(form,a,b,w):
    """Three rows a[i]+Rb[i]+w[i]d. Each cross-hemisphere weight may be different."""
    k=np.zeros((*a[0].shape[:-1],4,4))
    for i in range(3):
        j=(i+1)%3;l=(i+2)%3
        dz=np.einsum('...i,ijk->...jk',np.cross(a[j],a[l]),D)
        dz+=np.einsum('...i,ijk->...jk',np.cross(b[j],b[l]),BACK)
        mix=a[l][...,None]*b[j][...,None,:]-a[j][...,None]*b[l][...,None,:]
        dz+=np.einsum('...ij,ijmn->...mn',mix,MOMENT)
        k+=w[i][...,None,None]*dz
    return blocks(form(a[0],b[0],a[1],b[1],a[2],b[2]),k/2.)


def physical_parameters(raw,scale):
    length=np.linalg.norm(raw[:4])
    if length<1.e-10:raise ValueError('zero physical rotation')
    q=raw[:4]/length;shift=scale*raw[4:];dq=(EYE-np.outer(q,q))/length
    v=np.r_[0.,shift]
    p=.5*multiply(v,q)
    tangent=np.zeros((8,7));tangent[:4,:4]=dq
    tangent[4:,:4]=.5*np.column_stack([multiply(v,e) for e in EYE])@dq
    tangent[4:,4:]=.5*scale*np.column_stack([multiply(e,q) for e in EYE[1:]])
    return np.r_[q,p],tangent


def improve_pose(K,seeds,r):
    """Finite construction minimax. All prices of a proposed shift use its actual rigid pose."""
    if r<=0. or not len(seeds):raise ValueError('invalid physical pose search')
    scale=float(r)
    def value(a):
        x,_=physical_parameters(a,scale)
        return float(np.max((K@x)@x))
    def objective(a):
        try:x,jac=physical_parameters(a,scale)
        except ValueError:return 1.e15,np.zeros(7)
        d=K@x;v=d@x;peak=max(v);w=np.exp(34.*(v-peak));s=sum(w)
        return float(peak+np.log(s)/34.),2.*(w@d)@jac/s
    opts=[]
    for q,shift in seeds:
        a=np.r_[q,np.clip(np.asarray(shift)/scale,-1.,1.)]
        opts.append((value(a),a))
    for _,start in sorted(opts,key=lambda v:v[0])[:2]:
        result=minimize(objective,start,jac=True,method='L-BFGS-B',
                        bounds=[(None,None)]*4+[(-1.,1.)]*3,
                        options={'maxiter':40,'ftol':2.e-12,'maxls':25})
        if np.all(np.isfinite(result.x)) and np.linalg.norm(result.x[:4])>.1:
            opts.append((value(result.x),result.x))
    peak,x=min(opts,key=lambda a:a[0])
    y,_=physical_parameters(x,scale);scores=(K@y)@y;w=np.exp(34.*(scores-peak));w/=w.sum()
    H=np.einsum('n,nij->ij',w,K);A=H[:4,:4];B=H[:4,4:];C=H[4:,4:]
    m=3.*scale*scale/4.;bound=-np.inf
    units=max(1.e-12,float(np.linalg.norm(H,ord=2)));edge=max(0.,-float(np.linalg.eigvalsh(C)[0]))
    for multiplier in (.004,.03,.2,1.,8.):
        tau=edge+multiplier*units
        for eta in (0.,-float(np.trace(B))/4.):
            cross=B+eta*EYE
            S=A-cross@np.linalg.solve(C+tau*EYE,cross.T)
            bound=max(bound,float(np.linalg.eigvalsh((S+S.T)/2.)[0])-tau*m)
    if bound>peak+2.e-8*(1.+abs(peak)):
        raise ArithmeticError(('bounded rigid pose dual exceeds its real pose',bound,peak))
    q=x[:4]/np.linalg.norm(x[:4])
    return q,scale*x[4:],float(peak),bound


def fit_quaternion(a,b,z0,zt,r,anchor,weights,previous=None,previous_shift=None):
    T0=z0[:,1:3];T=zt[:,1:3]
    inv0=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(1,2)))
    inv=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    cross=np.cross(T[:,0],T[:,1]);size=np.linalg.norm(cross,axis=1)
    normal=cross/size[:,None];lower=.85*size
    a1,a2=a[:,1],a[:,2];b1,b2=b[:,1],b[:,2]
    w1,w2=weights[:,1],weights[:,2];zero=np.zeros(len(a1))
    orient=pose_triple(determinant,(a1,a2,normal),(b1,b2,np.zeros_like(normal)),(w1,w2,zero))
    pieces=[1.4*(UNIT-orient/lower[:,None,None])]
    for angle in np.pi*(np.arange(12)+.19)/12:
        e=np.array([np.cos(angle),np.sin(angle)])
        v=e@inv0;gv=np.einsum('ni,ni->n',v,weights[:,1:3])
        g=pose_squared(squared_length,np.einsum('ni,nia->na',v,a[:,1:3]),np.einsum('ni,nia->na',v,b[:,1:3]),gv)
        pieces.extend((g-UNIT,UNIT-g))
        v=e@inv;vv=v[:,[0,0,1]]*v[:,[0,1,1]]*np.array([1.,2.,1.])
        av=np.einsum('ni,nia->na',v,a[:,1:3]);bv=np.einsum('ni,nia->na',v,b[:,1:3])
        ah=np.einsum('ni,nia->na',vv,a[:,3:]);bh=np.einsum('ni,nia->na',vv,b[:,3:])
        wv=np.einsum('ni,ni->n',v,weights[:,1:3]);wh=np.einsum('ni,ni->n',vv,weights[:,3:])
        k=pose_triple(determinant,(a1,a2,ah),(b1,b2,bh),(w1,w2,wh))*(r/lower[:,None,None]);l=pose_squared(squared_length,av,bv,wv)
        pieces.extend((1.4*(k-l),1.4*(-k-l)))
    # In each of the four symmetric two-dimensional pencils the directional
    # value is mean + a*cos(2u) + b*sin(2u). The nearest of twelve angles
    # loses no more than cos(pi/12) of its anisotropic amplitude.
    for kind in range(4):
        ids=list(range(1+kind,49,4));average=sum(pieces[i] for i in ids)/12.
        for i in ids:pieces[i]+=.0353*(pieces[i]-average)
    # The upper and lower hemispheres share the same rotation. Select old
    # signed contact pairs involving a movable endpoint before fitting it.
    dots=[];n=len(zt);active=(np.max(abs(b),axis=(1,2))>0.)|(np.max(abs(weights),axis=1)>0.)
    for i in range(0,n,80):
        ds=zt[None,:,0]-zt[i:i+80,None,0];sq=np.sum(ds*ds,axis=2)
        signed=np.divide(2*r*np.einsum('ijk,ik->ij',ds,normal[i:i+80]),sq,out=np.zeros_like(sq),where=sq>1.e-11)
        mask=(active[None,:]|active[i:i+80,None])&(sq>1.e-11)
        for side in (-1.,1.):
            vals=np.where(mask,side*signed,-np.inf).ravel();ids=np.argsort(vals)[-4:]
            for k in ids[np.isfinite(vals[ids])]:
                p,q=divmod(int(k),n);dots.append((p+i,q))
    if dots:
        p,q=np.asarray(sorted(set(dots))).T
        da=a[q,0]-a[p,0];db=b[q,0]-b[p,0]
        oldsq=np.sum((zt[q,0]-zt[p,0])**2,axis=1)
        dw=weights[q,0]-weights[p,0]
        f=pose_triple(determinant,(a1[p],a2[p],da),(b1[p],b2[p],db),(w1[p],w2[p],dw))*(2*r/lower[p,None,None]);l=pose_squared(squared_length,da,db,dw)
        pieces.extend((1.5*(f-l)/oldsq[:,None,None],1.5*(-f-l)/oldsq[:,None,None]))
    K8=np.concatenate(pieces);del pieces
    K=K8[:,:4,:4]
    traces=np.trace(K,axis1=1,axis2=2)/4
    active=np.max(abs(K-traces[:,None,None]*I4),axis=(1,2))>2.e-12
    constant=float(traces[~active].max()) if np.any(~active) else None
    K=K[active]
    if not len(K):K=np.zeros((1,4,4))
    # Contract the quadratic forms with a nonzero real shift on this physical section.
    testq=np.array([.67,-.23,.52,.26]);testq/=np.linalg.norm(testq)
    shift0=r*np.array([.23,-.19,.31]);testx=np.r_[testq,.5*multiply(np.r_[0.,shift0],testq)];R=matrix(testq)
    ids=np.unique(np.r_[0,len(a)//3,len(a)-1,np.flatnonzero(np.max(abs(weights),axis=1)>0.)[::17]])
    A=[a[ids,k] for k in (1,2,4)];B=[b[ids,k] for k in (1,2,4)];w=[weights[ids,k] for k in (1,2,4)]
    raw=[av+bv@R.T+wv[:,None]*shift0 for av,bv,wv in zip(A,B,w)]
    expect=np.sum(raw[0]*np.cross(raw[1],raw[2]),axis=1)
    actual=(pose_triple(determinant,A,B,w)@testx)@testx
    s2=np.sum(raw[1]*raw[1],axis=1);sq=(pose_squared(squared_length,A[1],B[1],w[1])@testx)@testx
    err=float(max(np.max(abs(expect-actual)/(1.+abs(expect))),np.max(abs(sq-s2)/(1.+s2))))
    if not np.isfinite(err) or err>3.e-7:raise ArithmeticError(('rigid pose contraction on the true physical cap',err))
    def objective(x):
        n=np.linalg.norm(x)
        if n<1.e-12:return 1.e10,np.ones(4)
        q=x/n;d=K@q;v=d@q;k=float(v.max());w=np.exp(26.*(v-k));total=w.sum()
        g=(2./total)*(w@d)
        return k+np.log(total)/26.,(g-q*(q@g))/n
    z_axis,z_score=commuting_rotation(K,(0,3))
    halfturn,h_score=commuting_rotation(K,(1,2))
    choices=[(z_score,z_axis),(h_score,halfturn)]
    starts=[[1.,0.,0.,0.],anchor,z_axis,halfturn]
    if previous is not None:starts.append(previous)
    for start in starts:
        sol=minimize(objective,start,jac=True,method='L-BFGS-B',options={'maxiter':55,'ftol':1.e-12})
        if np.all(np.isfinite(sol.x)) and np.linalg.norm(sol.x)>.1:
            q=sol.x/np.linalg.norm(sol.x);choices.append((float(np.max((K@q)@q)),q))
    if not choices:raise ArithmeticError('no unit rotation recovered')
    value,q=min(choices,key=lambda x:x[0])
    values=(K@q)@q;w=np.exp(26.*(values-values.max()));w/=sum(w)
    lower=float(np.linalg.eigvalsh(np.einsum('n,nij->ij',w,K))[0])
    all_pose_dynamic=np.max(abs(K8-traces[:,None,None]*UNIT),axis=(1,2))>2.e-12
    pure_q=q.copy();d=np.zeros(3);rigid=value;pure=value;pose_lower=None
    if np.any(all_pose_dynamic):
        forms=K8[all_pose_dynamic];seeds=[(q,d)]
        if previous is not None:seeds.append((previous,np.zeros(3) if previous_shift is None else previous_shift))
        pure=float(np.max((forms[:,:4,:4]@q)@q));q,d,rigid,pose_lower=improve_pose(forms,seeds,r)
    return q,dict(zero_translation_quaternion=pure_q.tolist(),physical_pose_contraction_relative_error=err,world_translation=d.tolist(),pure_rotation_on_pose_forms=pure,actual_pose_construction_peak=rigid,
                  varying_forms=len(K),finite_signed_rotation_peak=value,all_material_direction_amplifier=1.0353,largest_fixed_form=constant,
                  commuting_vertical_peak=z_score,commuting_horizontal_halfturn_peak=h_score,
                  numeric_zero_translation_lower_estimate=lower,numeric_bounded_pose_lower_estimate=pose_lower,selected_parent_chords=len(dots))

def proper_pose(initial,later,selected):
    x=initial[selected,1:3].reshape(-1,3);y=later[selected,1:3].reshape(-1,3)
    covariance=y.T@x
    left,_,right=np.linalg.svd(covariance)
    sign=np.linalg.det(left@right);R=(left*np.array([1.,1.,sign]))@right
    q=Rotation.from_matrix(R).as_quat()
    return np.r_[q[-1],q[:3]]


def quantities(z0,z,r,cylinder,address,material=None):
    T0=z0[:,1:3];T=z[:,1:3];n=np.cross(T[:,0],T[:,1])
    area=np.linalg.norm(n,axis=1)
    lengths=np.linalg.norm(T[:,0],axis=1)*np.linalg.norm(T[:,1],axis=1)
    if np.any(area<=1.e-12*np.maximum(lengths,1.e-30)):
        raise ArithmeticError('unresolved tangent orientation at held foot '+str(int(np.argmin(area/np.maximum(lengths,1.e-30)))))
    n/=area[:,None]
    inv=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    inv0=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(1,2)))
    E=inv0@T;gvalues=np.linalg.eigvalsh(E@E.swapaxes(1,2))-1.
    gsite,geig=np.unravel_index(np.argmax(abs(gvalues)),gvalues.shape);g=abs(gvalues[gsite,geig])
    ii=np.einsum('nki,ni->nk',z[:,3:],n)[:,[0,1,1,2]].reshape(-1,2,2)
    kvalues=np.linalg.eigvalsh(inv@ii@inv.swapaxes(1,2));ksite,keig=np.unravel_index(np.argmax(abs(kvalues)),kvalues.shape)
    focal=r*abs(kvalues[ksite,keig]);far=0.;far_pair=None
    for i in range(0,len(z),96):
        d=z[None,:,0]-z[i:i+96,None,0];s=np.sum(d*d,axis=2)
        ii,jj=np.where(s<1.e-11);ii+=i
        if len(ii):
            separated=np.linalg.norm(address[ii]-address[jj],axis=1)>.015
            if np.any(separated):
                k=int(np.flatnonzero(separated)[0]);p,q=int(ii[k]),int(jj[k])
                raise ArithmeticError('unresolved near coincidence of separated held feet '+str((p,q,float(np.linalg.norm(z[p,0]-z[q,0])))))
        p=np.divide(2*r*np.einsum('ijk,ik->ij',d,n[i:i+96]),s,out=np.zeros_like(s),where=s>1.e-11)
        row,col=np.unravel_index(np.argmax(abs(p)),p.shape);value=float(p[row,col])
        if abs(value)>far:far=abs(value);far_pair=(i+int(row),int(col),value)
    result=cylinder(z);cyl_value,cyl_foot=result if isinstance(result,tuple) else (result,None)
    out=np.array([float(g),float(focal),far,cyl_value])
    if not np.all(np.isfinite(out)):raise ArithmeticError('nonfinite held geometric measurement')
    if material is None:return out
    size=len(material)
    def foot(i):
        return dict(hemisphere='north' if i<size else 'south',material=material[i%size].tolist(),
                    relative_metric_eigenvalues=(1.+gvalues[i]).tolist(),gaussian_curvature=float(np.prod(kvalues[i])))
    worst=dict(metric=dict(foot=foot(gsite),signed_relative_error=float(gvalues[gsite,geig])),
               focal=dict(foot=foot(ksite),principal_curvature_in_material_orientation=float(kvalues[ksite,keig])),
               cylinder=cyl_foot)
    if far_pair is not None:
        i,j,ratio=far_pair;worst['ordinary_contact']=dict(normal_foot=foot(i),other_foot=foot(j),signed_ratio=ratio)
    return out,worst


def quadrature_addresses(sites,Y,U):
    """Use the existing complete angular grid and its unequal material rings."""
    lookup={tuple(row):i for i,row in enumerate(sites)}
    y=Y[:,0];order=np.argsort(y);ys=y[order]
    ends=np.r_[0.,.5*(ys[1:]+ys[:-1]),1.]
    weights=np.empty(len(y));weights[order]=np.diff(ends)
    ids=np.array([lookup[(a,b)] for a,b in zip(Y.ravel(),U.ravel())])
    return ids,np.repeat(weights/Y.shape[1],Y.shape[1]),ids.reshape(Y.shape)[np.argmin(abs(y))]


def complete_integrals(z,quadrature):
    """Area, outward total mean curvature and Gaussian curvature on both caps and the waist."""
    ids,weight,rim=quadrature
    n=len(z)//2;upper=z[rim];lower=z[n+rim]
    edge=upper[:,0,:2];area=np.sum(edge[:,0]*np.roll(edge[:,1],-1)-edge[:,1]*np.roll(edge[:,0],-1))
    if not area:raise ArithmeticError('the sampled waist has zero oriented planar area')
    outward=np.sign(area)*upper[:,2,1::-1]*np.array([1.,-1.])
    height=float(np.mean(upper[:,0,2]-lower[:,0,2]))
    if height<0.:raise ArithmeticError('the closed waist has reversed height')
    perimeter=float(np.mean(np.linalg.norm(upper[:,2,:2],axis=1)))
    total=np.array([height*perimeter,np.pi*height,0.,0.])
    for offset,border in ((0,upper),(n,lower)):
        side=np.sum(np.cross(border[:,1],border[:,2])[:,:2]*outward,axis=1)
        if np.min(side)*np.max(side)<=0.:raise ArithmeticError('the global cap normal has no fixed orientation on the rim')
        points=z[offset+ids];T=points[:,1:3]
        raw=np.cross(T[:,0],T[:,1]);jac=np.linalg.norm(raw,axis=1)
        if min(jac)<=0.:raise ArithmeticError('singular cap area in the integral')
        second=np.einsum('nki,ni->nk',points[:,3:],raw)[:,[0,1,1,2]].reshape(-1,2,2)
        mean_density=-.5*np.sign(side[0])*np.trace(np.linalg.solve(T@T.swapaxes(1,2),second),axis1=1,axis2=2)
        gauss_density=np.linalg.det(second)/jac**3
        total+=np.array([weight@jac,weight@mean_density,weight@gauss_density,weight@np.maximum(gauss_density,0.)])
    if not np.all(np.isfinite(total)):raise ArithmeticError('nonfinite closed-surface quadrature')
    return total.tolist()


def evaluate_on_returned_cap(sample,cylinder_factory,times,r,extra,write,previous=None,held_parent=None,initial_radius=None,sigma=0.):
    times=np.asarray(times);discovery_y=np.r_[.001,.007,.025,.07,.15,.65,.93,.985,.998,(np.arange(10)+.374)/10]
    Y,U=np.meshgrid(discovery_y,(np.arange(29)+.237)/29,indexing='ij')
    sites=np.vstack((np.c_[Y.ravel(),U.ravel()],[1.,0.],np.asarray(extra).reshape(-1,2)))
    sites=np.unique(sites,axis=0)
    retained=previous if previous and previous.get('material_disks') is not None else held_parent
    if retained and retained.get('material_disks') is not None:
        disks=retained['material_disks'];peaks=retained['actual_foot_selection']
    else:
        z0=sample(0.,sites)
        sections=[(float(t),sample(float(t),sites)) for t in times[1:]]
        disks,peaks=choose_disks(sites,z0,sections,r)
    report=dict(material_disks=disks,actual_foot_selection=peaks,
                controls='one proper spatial rotation and translation per retained time, normalized quaternion and affine translation interpolation on both hemispheres',
                initial_and_protected_waist_fixed=not bool(sigma),protected_waist_fixed=True,
                initial_template_compression=sigma,phase_fits=[],trials=[])
    if previous:report.update(previous)
    if report.get('completed'):return report
    write(report)
    if not disks:
        report.update(completed=True);write(report);return report
    center=np.asarray([d[:2] for d in disks]);centerjets=sample(0.,center);centers0=centerjets[:,0]
    templates=report.get('initial_template_balls')
    if sigma and templates is None:templates=template_balls(centerjets,initial_radius,r,sigma)
    if sigma:
        report['initial_template_balls']=templates
        if not any(templates):
            report.update(completed=True,unresolved='none of the attained patch centers lies in the protected initial ball')
            write(report);return report
    old_gain=float(held_parent.get('attained_gain',0.)) if held_parent else 0.
    old_quat=np.asarray(held_parent['quaternions_scalar_first']) if old_gain else None
    old_d=np.asarray(held_parent.get('world_translations',np.zeros((len(times),3)))) if old_gain else None
    if held_parent:
        report['retained_baseline_world_translations']=old_d.tolist() if old_gain else []
        report['retained_baseline_gain']=old_gain
        report['retained_baseline_quaternions_scalar_first']=old_quat.tolist() if old_gain else []
    padding=patch_sites(disks)
    sites=np.unique(np.vstack((sites,padding)),axis=0)
    w=[material_cutoff(sites,d) for d in disks]
    z0=sample(0.,sites);init=np.concatenate((z0,z0*MIRROR))
    if sigma:
        ia,ib=affine_jets(z0,z0,centers0,centers0,w,templates);init=ia+ib
    quat=[np.array([1.,0.,0.,0.])];fixed_rot=[quat[0]];translations=[np.zeros(3)]
    fit_weights=np.tile(sum(w),(2,1))
    phase_fit={float(q['time']):q for q in report['phase_fits']}
    for t in times[1:]:
        if float(t) in phase_fit:
            q=np.asarray(phase_fit[float(t)]['quaternion'])
            if abs(q@q-1.)>1.e-12 or q@quat[-1]<-1.e-14:raise ArithmeticError('changed saved unit quaternion')
            qq=np.asarray(phase_fit[float(t)].get('zero_translation_quaternion',q));fixed_rot.append(qq if qq@fixed_rot[-1]>=0. else -qq)
            quat.append(q);translations.append(np.asarray(phase_fit[float(t)].get('world_translation',[0.,0.,0.])));continue
        zt=sample(float(t),sites);all_t=np.concatenate((zt,zt*MIRROR))
        a,b=affine_jets(z0,zt,centers0,sample(float(t),center)[:,0],w,templates)
        core=np.tile(sum(g[:,0] for g in w)>.6,2)
        try:
            q,diag=fit_quaternion(a,b,init,all_t,r,proper_pose(init,all_t,core),fit_weights,
                                  old_quat[len(quat)] if old_gain else None,old_d[len(quat)] if old_gain else None)
        except (ArithmeticError,np.linalg.LinAlgError,ValueError) as exc:
            report.update(completed=True,unresolved_rotation=dict(time=float(t),reason=str(exc)))
            write(report);return report
        if q@quat[-1]<0.:q=-q
        qq=np.asarray(diag['zero_translation_quaternion']);fixed_rot.append(qq if qq@fixed_rot[-1]>=0. else -qq)
        quat.append(q);translations.append(np.asarray(diag['world_translation']));report['phase_fits'].append(dict(time=float(t),quaternion=q.tolist(),**diag));write(report)
    from fractions import Fraction
    quat=np.asarray(quat);fixed_rot=np.asarray(fixed_rot)
    literal=[[Fraction.from_float(float(x)) for x in row] for row in quat]
    low=Fraction(49,50)
    fixed_lit=[[Fraction.from_float(float(x)) for x in row] for row in fixed_rot]
    if any(sum(x*x for x in row)<low for row in literal+fixed_lit):raise ArithmeticError('a stored quaternion is too small')
    if any(sum(x*y for x,y in zip(a,b))<Fraction(-1,32) for table in (literal,fixed_lit) for a,b in zip(table,table[1:])):
        raise ArithmeticError('two adjacent stored quaternion lifts have no certified interpolation')
    translations=np.asarray(translations)
    report.update(clock=times.tolist(),quaternions_scalar_first=quat.tolist(),world_translations=translations.tolist(),
                  squared_interpolant_norm_lower=str((low-Fraction(1,32))/2));write(report)
    def pose(t,table,shifts):
        j=min(len(times)-2,max(0,np.searchsorted(times,t,side='right')-1))
        s=(t-times[j])/(times[j+1]-times[j]);q=(1-s)*table[j]+s*table[j+1]
        if np.linalg.norm(q)<.68:raise ArithmeticError('the time lift of a patch rotation vanishes')
        return matrix(q),(1-s)*shifts[j]+s*shifts[j+1]
    Y,U=np.meshgrid(np.r_[0.,.0008,.009,.037,.11,.79,.947,.993,.999,(np.arange(13)+.713)/13],
                    (np.arange(39)+.671)/39,indexing='ij')
    fine=[]
    for cy,cu,dy,du in disks:
        for s in (.04,.255,.31,.41,.53,.66,.78,.91,.975):
            for h in (np.arange(23)+.623)/23:
                if cy==1.:fine.append([1-dy*s,h])
                else:fine.append([cy+dy*np.sqrt(s)*np.cos(2*np.pi*h),(cu+du*np.sqrt(s)*np.sin(2*np.pi*h))%1.])
    sites=np.unique(np.vstack((np.c_[Y.ravel(),U.ravel()],np.asarray(fine),[1.,0.],np.asarray(extra).reshape(-1,2))),axis=0)
    z0=sample(0.,sites);init=np.concatenate((z0,z0*MIRROR))
    weights=[material_cutoff(sites,d) for d in disks]
    all_weights=np.tile(sum(weights),(2,1))[:,:,None]
    quadrature=quadrature_addresses(sites,Y,U)
    report['quadrature_quantities']=['closed area','outward total mean curvature','total Gaussian curvature','total positive Gaussian curvature']
    distinct=(np.max(abs(translations))>1.e-14 or np.max(1.-abs(np.sum(fixed_rot*quat,axis=1)))>1.e-14)
    gains=np.asarray([0.,1.,.5,.25,.125,.0625]+([1.,.5,.25,.125,.0625] if distinct else []))
    modes=['retained']+['rotation with translation']*5+(['zero translation']*5 if distinct else [])
    report['candidate_pose_modes']=modes
    ia,ib=affine_jets(z0,z0,centers0,centers0,weights,templates)
    full_initial=ia+ib if sigma else init
    initial_at_gain=[init if g==0. else init+g*(full_initial-init) for g in gains]
    if 'initial_quadrature_at_each_gain' not in report:
        integrals=[]
        for initial in initial_at_gain:
            try:integrals.append(complete_integrals(initial,quadrature))
            except (ArithmeticError,np.linalg.LinAlgError):integrals.append(None)
        report['initial_quadrature_at_each_gain']=integrals
    history=list(report.get('held_phases',[]))
    observed={float(z['t']) for z in history}
    peak=np.full((len(gains),4),-np.inf)
    invalid={int(i):v for i,v in report.get('unresolved_gains',{}).items()}
    for state in history:
        for i,value in enumerate(state['prices']):
            if value is not None:peak[i]=np.maximum(peak[i],value)
    radial=np.sqrt(np.maximum(0.,1.-sites[:,0]));angle=2*np.pi*sites[:,1]
    uv=np.c_[radial*np.cos(angle),radial*np.sin(angle),np.ones(len(sites))]
    address=np.vstack((uv,uv*np.array([1.,1.,-1.])))
    full_core_error=float(report.get('held_full_core_relative_gram_roundoff',0.))
    for t in np.unique(np.r_[times,(times[:-1]+times[1:])/2]):
        if float(t) in observed:continue
        t=float(t);zt=sample(t,sites);base=np.concatenate((zt,zt*MIRROR))
        centerst=sample(t,center)[:,0]
        a,b=affine_jets(z0,zt,centers0,centerst,weights,templates)
        rot,delta=pose(t,quat,translations)
        fully=a+b@rot.T+all_weights*delta if t or sigma else base
        r0,_=pose(t,fixed_rot,np.zeros_like(translations));pure_world=a+b@r0.T if t or sigma else base
        previous_body=base
        if old_gain and t:
            old_a,old_b=affine_jets(z0,zt,centers0,centerst,weights)
            old_R,old_shift=pose(t,old_quat,old_d)
            previous_body=base+old_gain*(old_a+old_b@old_R.T+all_weights*old_shift-base)
        core=np.tile(sum(g[:,0] for g in weights)==1.,2)
        if np.any(core):
            T=fully[core,1:3];S=full_initial[core,1:3]
            try:
                E=np.linalg.solve(np.linalg.cholesky(S@S.swapaxes(1,2)),T)
                full_core_error=max(full_core_error,float(abs(np.linalg.eigvalsh(E@E.swapaxes(1,2))-1.).max()))
            except np.linalg.LinAlgError:
                invalid[1]=dict(t=t,reason='singular initial first form in the full-gain core check')
        cylinder=cylinder_factory(t,sites)
        values=[];totals=[];footprints=[]
        for gidx,gain in enumerate(gains):
            proposal=pure_world if modes[gidx]=='zero translation' else fully
            z=base+gain*(proposal-base) if gain else previous_body
            price=None;witness=None
            if gidx not in invalid:
                try:
                    measured,witness=quantities(initial_at_gain[gidx],z,r,cylinder,address,sites);price=measured.tolist()
                    peak[gidx]=np.maximum(peak[gidx],price)
                except (np.linalg.LinAlgError,ArithmeticError) as exc:
                    invalid[gidx]=dict(t=t,reason=str(exc))
            values.append(price);footprints.append(witness)
            if price is None:totals.append(None)
            else:
                try:totals.append(complete_integrals(z,quadrature))
                except (ArithmeticError,np.linalg.LinAlgError):totals.append(None)
        history.append(dict(t=t,prices=values,actual_material_worst_feet=footprints,sampled_closed_integrals=totals))
        report.update(held_site_count_per_hemisphere=len(sites),held_full_core_relative_gram_roundoff=full_core_error,
                      gains=gains.tolist(),held_phases=history,unresolved_gains=invalid,
                      peak=[None if i in invalid else a.tolist() for i,a in enumerate(peak)]);write(report)
    before=None if 0 in invalid else np.r_[peak[0,0],np.maximum(0.,peak[0,1:3]-1.),max(0.,peak[0,3])]
    norm=np.array([1.,1.4,1.5,1.5]);accepted=[]
    for i in range(1,len(gains)):
        if i in invalid:continue
        after=np.r_[peak[i,0],np.maximum(0.,peak[i,1:3]-1.),max(0.,peak[i,3])]
        if before is None or (np.all(after[before==0.]<2.e-7) and (after-before)@norm < -1.e-6):
            accepted.append((float(after@norm),i))
    if accepted:
        _,index=min(accepted);report['attained_gain']=float(gains[index]);report['attained_trial_index']=index
        report['attained_pose_mode']=modes[index]
        if modes[index]=='zero translation':
            report['quaternions_scalar_first']=fixed_rot.tolist();report['world_translations']=np.zeros_like(translations).tolist()
    report['completed']=True;write(report)
    return report
