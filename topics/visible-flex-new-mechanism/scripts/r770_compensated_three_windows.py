"""R770 on three equal true arclength windows: real rotations, three curl components and analytic position jets."""
import numpy as np
import r765_circular_radial_hessian as original
import r765_true_paired_hessian as paired

model=original.model
pair=original.pair
START,END=.060,.080
OFFSET=.040
REFLECT=.811


def constant(x):
    x=np.asarray(x);z=np.zeros_like(x)
    return x,z,z,z


def plus(x,y):return tuple(a+b for a,b in zip(x,y,strict=True))
def minus(x,y):return tuple(a-b for a,b in zip(x,y,strict=True))


def bilinear(x,y,op):
    a,b,c,d=x;h,i,j,k=y
    return op(a,h),op(b,h)+op(a,i),op(c,h)+op(a,j),op(d,h)+2*op(c,j)+op(a,k)


def times(x,y):return bilinear(x,y,np.multiply)
def cross(x,y):return bilinear(x,y,np.cross)
def dot(x,y):return bilinear(x,y,lambda a,b:np.sum(a*b,axis=1,keepdims=True))


def chain(x,f,df,ddf):
    a,b,c,d=x;v=f(a);w=df(a)
    return v,w*b,w*c,w*d+ddf(a)*c**2


def inv(x):return chain(x,lambda z:1/z,lambda z:-1/z**2,lambda z:2/z**3)
def sqrt(x):return chain(x,np.sqrt,lambda z:.5/np.sqrt(z),lambda z:-.25/z**1.5)
def sin(x):return chain(x,np.sin,np.cos,lambda z:-np.sin(z))


def unit(x):
    norm=dot(x,x)
    if np.any(norm[0]<=0):raise ArithmeticError('R770 requires a nondegenerate active angular chart')
    return times(inv(sqrt(norm)),x)


def shortest(e,h,n):
    # Hn-n, kept as a difference to protect zero-amplitude donors exactly.
    v=cross(e,h);vx=cross(v,n)
    return plus(vx,times(inv(plus(constant(1.),dot(e,h))),cross(v,vx)))


def physical_amplitude(build,phase,use_three_moments):
    if bool(use_three_moments)!=bool(build.r760_three_periods and phase<=.08):
        raise ValueError('declared R770 amplitude branch differs from the actual R760 base field')
    if use_three_moments:
        if phase>.08:raise ValueError('R760 three-period input is outside its proved inverse range')
        d=.0094
    else:
        state=build.r760_states[phase][False]
        mu=float(state['parameter'])
        if not 0<=mu<=1:raise ValueError('invalid high-profile meridian fraction')
        gap=.040*((1-mu)*.16/.138+10*mu)/.998
        d=min(.198,np.sin(gap/2))
    return .00013*phase**.25*(d/.198)**2


def differential(frame,build,phase,q,pss,orientation):
    L,Ls,Lss=original.radial_jets(build,phase,frame,q,pss)
    old=pair.twist.original_from_local(frame,*pair.physical_parts(frame,q))
    ell,er,err=model.space.ell_data(frame.r)
    _,Lell,_=pair.unit_radial(old,er,err)
    return (L,orientation*Lell,Ls,Lss),old


def changes(l1,l2,l3,a):
    live=np.any(np.column_stack([v[:,0] for v in a])!=0,axis=1)
    if not np.all(live):
        sources=(l1,l2,l3)
        increments=[tuple(np.zeros_like(v) for v in src) for src in sources]
        result=[tuple(v.copy() for v in src) for src in sources]
        residual=0.
        if np.any(live):
            sliced=[tuple(v[live] for v in src) for src in (*sources,a)]
            dd,rr,residual=changes(*sliced)
            for i in range(3):
                for j in range(4):
                    increments[i][j][live]=dd[i][j];result[i][j][live]=rr[i][j]
        return tuple(increments),tuple(result),residual
    S=plus(l1,l2);difference=minus(l1,l2)
    d=times(constant(.5),sqrt(dot(difference,difference)))
    if np.any(d[0]<.0001):raise ValueError('R770 nonzero test lost the two early material directions')
    n=times(inv(times(constant(2.),d)),difference)
    ex=np.zeros_like(l3[0]);ex[:,0]=1.
    ax=unit(cross(l3,constant(ex)))
    # Rodrigues about ax perpendicular to L3. -2 sin(a/2)^2 = cos(a)-1.
    half=sin(times(constant(.5),a))
    D=plus(times(times(constant(-2.),times(half,half)),l3),times(sin(a),cross(ax,l3)))
    W=minus(S,D)
    if np.any(dot(W,W)[0]>=4.) or np.any(dot(W,W)[0]<=1.e-8):
        raise ValueError('R770 requested control exceeds its actual unit-vector triangle chart')
    direction,newdir=unit(S),unit(W)
    if np.min(dot(direction,newdir)[0])<.5:raise ValueError('R770 early rotation left its close chart')
    eta=times(constant(.25),minus(times(constant(2.),dot(S,D)),dot(D,D)))
    newd=sqrt(plus(times(d,d),eta))
    gain=times(eta,inv(plus(newd,d)))
    correction=plus(times(gain,n),times(newd,shortest(direction,newdir,n)))
    D1=plus(times(constant(-.5),D),correction)
    D2=minus(times(constant(-1.),D),D1)
    new=tuple(plus(x,y) for x,y in zip((l1,l2,l3),(D1,D2,D),strict=True))
    one=constant(np.ones_like(a[0]))
    residue=max(np.max(abs(v)) for x in new for v in minus(dot(x,x),one))
    scale=1.+max(np.max(abs(x[3])) for x in new)
    if not np.isfinite(residue) or residue>4.e-9*scale:
        raise ArithmeticError('R770 actual length or its two material derivatives disagree')
    return (D1,D2,D),new,float(residue)


def fields(build,phase,degree,q,p,s,frames,pss,side_amplitudes):
    """Arrays use the same canonical u and original normalized s, in the same order on all three windows."""
    p,s=np.broadcast_arrays(p,s);p=p.ravel();s=s.ravel()
    source_gl=(p,p+OFFSET,REFLECT-p)
    if len(frames)!=3 or not all(np.array_equal(f.s,s) and
            np.max(abs(model.space.ell_data(f.r)[0]-ell))<5.e-14 for f,ell in zip(frames,source_gl,strict=True)):
        raise ValueError('the three physical windows do not recover the same arclength partner or label')
    orientations=(1.,1.,-1.)
    data=[differential(f,build,phase,q,pss,side) for f,side in zip(frames,orientations,strict=True)]
    vectors=[g[0] for g in data]
    y=pair.initial(1.,degree,side_amplitudes,factor=1.)
    bases=pair.new_basis(build,degree,p,s)
    val,du,ds=(b@y for b in bases)
    dss=paired.scalar_second(build,degree,p,s,y)
    arg=tuple(x[:,None] for x in (val,du,ds,dss))
    deltas,new,residue=changes(*vectors,arg)
    coframes=[]
    for f,(L,old),Lnew,add,orientation in zip(frames,data,new,deltas,orientations,strict=True):
        # Explicit matrix H, H_u, H_s and H_ss assembled from the same actual L and Lnew.
        columns=[]
        for k in range(3):
            e=np.zeros_like(L[0]);e[:,k]=1.
            columns.append(plus(constant(e),shortest(L,Lnew,constant(e))))
        H,Hu,Hs,Hss=tuple(np.stack([x[k] for x in columns],axis=2) for k in range(4))
        _,er,err=model.space.ell_data(f.r)
        Hr=(orientation*er)[:,None,None]*Hu
        K,br,bs,brs,brr,bss=old
        app=original.apply
        coframes.append((app(H,K)+app(Hr,bs)-app(Hs,br),app(H,br),app(H,bs),
                         app(Hs,br)+app(H,brs),app(Hr,br)+app(H,brr),app(Hs,bs)+app(H,bss)))
    return dict(canonical_increment=deltas,actual_unit_jets=new,coframes=coframes,
                normalized_three_curls=[j[0]/f.det[:,None] for j,f in zip(coframes,frames,strict=True)],
                maximum_unit_jet_error=residue)
