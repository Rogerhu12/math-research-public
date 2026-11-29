"""A single C2 transverse fillet displacement and its two literal finite factors."""
import numpy as np
from numpy.polynomial import Polynomial
from scipy.interpolate import BPoly
import r842_returned_physical_meridian_and_parallel_material as source
import r846_exact_source_fillet_stress_and_material_waves as wave


def primitive(s):
    """Exact polynomial integral of chi_s squared on the two disjoint shoulders."""
    s=np.asarray(s,float)
    # Expand on [0,1] around each end or center to avoid cancellation on short tails.
    t=Polynomial([0.,1.])
    half=((64/wave.W)*t**2*(1-t**2)**6).integ()
    total=2*half(1.0)
    result=np.zeros_like(s)
    for center in wave.CENTRES:
        v=(s-center)/wave.W
        result+=np.where(v<=-1,0.,np.where(v>=1,total,half(np.clip(v,-1.,1.))+half(1.0)))
    return result


def data(build,ref,alpha):
    if ref not in (1,2):raise ValueError('Unknown material representation.')
    ring=build.ring;P=ring.length
    e=np.unique(np.r_[wave.FOOT,wave.END,np.linspace(wave.FOOT,wave.END,33 if ref==1 else 65),
                   wave.START+wave.L*np.array([.001,.0015,.25,.5,.75,.95,.98,.99,.995,.9985,.999])])
    actual=build.profile.read(build.radius_at(e))[1]
    c,p,kap=wave.angle(e)
    radial=BPoly.from_derivatives(e,np.column_stack((actual,p,kap*c)))
    guard=1+wave.KSTAR*np.min(radial.c)
    if not guard>0.:raise ArithmeticError('Positive material parallel-ring factor unresolved.')
    upper=np.r_[1-ring.line.knots,1+ring.line.knots];U=ring.LU*ring.split
    cuts=np.r_[0.,P,upper,2+U,2+ring.LU+upper,4+ring.LU+U,
             *(a+wave.W*np.linspace(-1.,1.,17 if ref==1 else 33) for a in wave.CENTRES)]
    s=np.unique(np.clip(np.r_[cuts,np.linspace(0.,P,301 if ref==1 else 601)],0.,P))
    _,T,N,k,K=source.ring_geometry(ring,s)
    ks=ring.jets(s/P)[4]
    I=primitive(s)
    y=alpha**2*I[-1]/(2*wave.KT)
    w=y*K-.5*alpha**2*I
    _,chs,chss=wave.angular(s,P);d=-.5*alpha**2*chs**2
    ds=-alpha**2*chs*chss;ws=y*k+d
    H=np.stack([w[:,None]*T+y*N,d[:,None]*T+(k*w)[:,None]*N,
                 (ds-k*k*w)[:,None]*T+(ks*w+k*ws+k*d)[:,None]*N],axis=1)
    gap=H[-1]-H[0];H[-1]=H[0]
    periodic=BPoly.from_derivatives(s,H)
    return dict(e=e,s=s,Q=radial.c,H=periodic.c,period=P,alpha=alpha,y=y,
                source_seam_before_periodization=gap,source_full_chi_s_squared=I[-1],
                Q_data=actual,Q_spline_minimum_factor=guard)


def chart(rings,ref):
    key=[rings.level,ref]
    kind='r849_literal_complete_reference_longitudinal_and_periodic_factors'
    if rings.p.filename(kind,key).is_file():return rings.p.get(kind,key,None)
    alpha=wave.both(rings)['alpha'][ref-1]
    return rings.p.get(kind,key,lambda:data(rings.build,ref,alpha))


def factors(rings,ref,e,s):
    rec=chart(rings,ref)
    radial=BPoly(rec['Q'],rec['e'],extrapolate=False)
    angular=BPoly(rec['H'],rec['s'],extrapolate=False)
    Q,Qu,Quu=(radial(e,nu=i) for i in (0,1,2))
    h=1+wave.KSTAR*Q;hu=wave.KSTAR*Qu;huu=wave.KSTAR*Quu
    g=1/h;gu=-hu/h**2;guu=2*hu**2/h**3-huu/h**2
    f,fu,fuu=wave.radial(e)
    R=np.stack([f**2*g,2*f*fu*g+f**2*gu,
                2*(fu**2+f*fuu)*g+4*f*fu*gu+f**2*guu])
    label=np.mod(s,rec['period'])
    H=np.stack([angular(label,nu=i) for i in (0,1,2)])
    return R,H
