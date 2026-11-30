"""R1190 closed expanding level in its explicit pre-area-gauge marking.

Five charts are belt(s,z), lower_shoulder(s,z), upper_shoulder(s,z) and
bottom(X,Y), top(X,Y). Signed z is always ORIGINAL material height.
evaluate returns F, Fa, Fu, Faa, Fau, Fuu of the same finite position.
area_root selects the finite integral root for the whole closed body.
This entry does not identify uncorrected marked area with the Moser gauge.
"""
import numpy as np

import r1190_closed_level_and_area as geometry

base = geometry.base
jet = base.jet
H = 3.92


def apply_primitive(v,edge,coefficient,terms):
    return v.chain(*geometry.horizontal_primitive(v.v,edge,coefficient,terms))


def ease5(x):
    t = np.clip(x,0.,1.)
    q = t**5*(126.+t*(-420.+t*(540.+t*(-315.+70.*t))))
    q1 = 630.*t**4*(1.-t)**4
    q2 = 2520.*t**3*(1.-t)**3*(1.-2.*t)
    return q,q1,q2


def ease5_integral(x):
    t=np.clip(x,0.,1.)
    value = t**6*(21.+t*(-60.+t*(67.5+t*(-35.+7.*t))))
    return value+np.maximum(x-1.,0.)


def label_height(x,y,z,phase):
    tau,lam,_,_,_,_=geometry.constants(phase)
    sg=np.sign(z.v)
    az=np.abs(z.v)
    local=(az-2.30)/.50
    zeta_measure=np.where(az<=2.30,az,
                         az-.50*ease5_integral(local))
    zeta_measure=np.minimum(zeta_measure,2.55)
    q,q1,_=ease5(local)
    # zeta+d/2 = z - (d/5.10) * signed cumulative mass from zero.
    height=z.chain(z.v-(1.92*tau/5.10)*sg*zeta_measure,
                   1.-(1.92*tau/5.10)*(1.-q),
                   (1.92*tau/5.10)*sg*q1/.50)
    t=(z.v+1.)/2.
    q,q1,q2=ease5(t)
    sigma=z.chain(2.*q-1.,q1,.5*q2)
    g=base.potential(x,base.A)[0]
    j=base.potential(y,base.B)[0]
    return height-sigma*((lam-1.)*g+(1./lam-1.)*j)


def original(chart,a,u):
    if chart in ('top','bottom'):
        return base.fixed_labels(chart,a,u,0.)
    valid = {'belt':(-3.55,3.55),'upper_shoulder':(2.80,3.93),
             'lower_shoulder':(-3.93,-2.80),'periodic_belt':(-H,H)}
    if chart not in valid:
        raise ValueError('unknown R1190 chart')
    low,high=valid[chart]
    if np.any((u.v<low-1.e-12)|(u.v>high+1.e-12)):
        raise ValueError('outside original chart domain')
    hh,hp,hpp=geometry.height(u.v,0.,0.)
    level=.98-u.chain(hh,hp,hpp)
    sn,cs=base.sine(a),base.cosine(a)
    radius=jet.Jet(geometry.ray(a.v,level.v,1.))
    for _ in range(3):
        g,gx=base.potential(radius*cs,base.A)
        j,jy=base.potential(radius*sn,base.B)
        radius=radius-(g+j-level)/(gx*cs+jy*sn)
    return radius*cs,radius*sn,u


def slice_jet(v,mask):
    return jet.Jet(*(np.broadcast_to(x,mask.shape)[mask] for x in v.parts()))


def compose_polar(x,y,z,phase,blend,terms):
    """Implicit physical ray of R1190 sec. 5, including its mixed jets."""
    tau,lam,_,_,_,_=geometry.constants(phase)
    ca,cb=1.-lam**2,1.-lam**-2
    origin_x=apply_primitive(x,base.A,ca,terms)
    origin_y=apply_primitive(y,base.B,cb,terms)
    radius0=jet.root(origin_x*origin_x+origin_y*origin_y)
    dx,dy=origin_x/radius0,origin_y/radius0
    height=label_height(x,y,z,phase)
    level=.98-height.chain(*geometry.height(height.v,phase,blend))
    # Scalar solve in material preimage Cartesian coordinates. The second
    # equation enforces exactly the specified physical ray; solving only a
    # material-coordinate ray would change the paper's marking.
    a=np.arctan2(y.v,x.v)
    radius=geometry.ray(a,level.v,lam)
    X=radius*np.cos(a);Y=radius*np.sin(a)
    for _ in range(12):
        g,gx=base.horizontal(X,base.A)[:2]
        j,jy=base.horizontal(Y,base.B)[:2]
        px,aa,_=geometry.horizontal_primitive(X,base.A,ca,terms)
        py,bb,_=geometry.horizontal_primitive(Y,base.B,cb,terms)
        h=lam*g+j/lam-level.v
        l=dx.v*py-dy.v*px
        p,r=lam*gx,jy/lam
        det=p*dx.v*bb+r*dy.v*aa
        if np.any(det<=0.):
            raise ArithmeticError('physical horizontal ray loses rank')
        X,Y=X-(dx.v*bb*h-r*l)/det,Y-(dy.v*aa*h+p*l)/det
    X,Y=jet.Jet(X),jet.Jet(Y)
    for _ in range(3):
        g,gx=base.potential(X,base.A)
        j,jy=base.potential(Y,base.B)
        f0,aa,aaa=geometry.horizontal_primitive(X.v,base.A,ca,terms)
        f1,bb,bbb=geometry.horizontal_primitive(Y.v,base.B,cb,terms)
        px=X.chain(f0,aa,aaa);py=Y.chain(f1,bb,bbb)
        h=lam*g+j/lam-level
        l=dx*py-dy*px
        p,r=lam*gx.v,jy.v/lam
        det=p*dx.v*bb+r*dy.v*aa
        # A frozen scalar Jacobian removes the residual of each successive
        # derivative order at the converged position root.
        X,Y=X-(dx.v*bb*h-r*l)/det,Y-(dy.v*aa*h+p*l)/det
    px=apply_primitive(X,base.A,ca,terms)
    py=apply_primitive(Y,base.B,cb,terms)
    mismatch=lam*base.horizontal(X.v,base.A)[0]+base.horizontal(Y.v,base.B)[0]/lam-level.v
    if (np.any(np.abs(mismatch)>2.e-11)
            or np.any(np.abs(dx.v*py.v-dy.v*px.v)>2.e-11)):
        raise ArithmeticError('finite spatial level or marked ray did not return')
    return px,py,height-.96*tau


def evaluate(chart,a,u,phase,*,resolution=1,order=8,terms=12,blend=None):
    av,uv=np.broadcast_arrays(np.asarray(a,dtype=float),np.asarray(u,dtype=float))
    shape=av.shape
    x,y,z=original(chart,jet.Jet(av.ravel(),a=1.),jet.Jet(uv.ravel(),u=1.))
    tau,lam,_,_,_,_=geometry.constants(phase)
    if blend is None:
        blend=0. if phase==0. else geometry.area_root(float(phase),resolution,order,terms)[0]
    if not 0. <= blend <= 1.:
        raise ValueError('invalid physical area blend')
    if phase==0. and blend==0.:
        return {key:np.stack([np.broadcast_to(v.parts()[i],z.v.shape).reshape(shape)
                             for v in (x,y,z)],axis=-1)
                for i,key in enumerate(base.KEYS)}
    out={k:np.empty((av.size,3)) for k in base.KEYS}
    cap=np.abs(z.v)>=3.91
    for is_cap,mask in ((True,cap),(False,~cap)):
        if not np.any(mask):
            continue
        X,Y,Z=(slice_jet(v,mask) for v in (x,y,z))
        if is_cap:
            sg=np.sign(Z.v)
            g=base.potential(X,base.A)[0]
            j=base.potential(Y,base.B)[0]
            fields=(apply_primitive(X,base.A,1.-lam**2,terms),
                    apply_primitive(Y,base.B,1.-lam**-2,terms),
                    sg*(4.385-lam*g-j/lam)-np.where(sg>0.,1.92*tau,0.))
        else:
            fields=compose_polar(X,Y,Z,phase,blend,terms)
        for i,key in enumerate(base.KEYS):
            for d,value in enumerate(fields):
                out[key][mask,d]=value.parts()[i]
    return {key:value.reshape(shape+(3,)) for key,value in out.items()}


def initial_metric(chart,a,u):
    state=evaluate(chart,a,u,0.,blend=0.)
    da,du=state['Fa'],state['Fu']
    return np.stack(((da*da).sum(axis=-1),(da*du).sum(axis=-1),
                     (du*du).sum(axis=-1)),axis=-1)
