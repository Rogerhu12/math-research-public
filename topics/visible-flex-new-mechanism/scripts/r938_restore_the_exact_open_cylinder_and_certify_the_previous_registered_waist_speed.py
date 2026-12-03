"""A registered open flat cylinder and a directed check of the old long-axis germ."""
from decimal import localcontext
from math import factorial
from fractions import Fraction
import numpy as np

import r938_fit_full_nonrigid_physical_latitudes_to_the_same_fixed_sphere_metric as prior

I = prior.Enclosure
donor = prior.base.donor


def circle(s, u, waist):
    """Analytic jets of (gamma(u), s); quadrature is confined to evaluating gamma."""
    s, u = np.broadcast_arrays(s, u)
    angles, index = np.unique(u, return_inverse=True)
    _, _, values, err = donor.circle_constants(angles, waist)
    data = values[:,index].reshape(3,*u.shape,2)
    out = np.zeros((6,*u.shape,3))
    out[0,...,:2] = data[0]; out[0,...,2] = s
    out[1,...,2] = 1; out[2,...,:2] = data[1]; out[5,...,:2] = data[2]
    return out, err


def attach(old, donor_jets, start, stop):
    s,u,Y,ref = old
    left,right=stop
    h=(left-start)+(right-left)*np.sin(u)**2
    hu=(right-left)*np.sin(2*u);huu=2*(right-left)*np.cos(2*u)
    x=(s-start)/h;w=np.clip(x,0.,1.)
    f=w**3*(10-15*w+6*w*w);d=30*w*w*(1-w)**2;dd=60*w*(1-w)*(1-2*w)
    xu=-x*hu/h
    fs=d/h;fu=d*xu
    fss=dd/h**2;fsu=dd*xu/h-d*hu/h**2
    fuu=dd*xu**2+d*x*(2*(hu/h)**2-huu/h)
    dif=Y-donor_jets
    out=donor_jets+f[None,...,None]*dif
    out[1]+=fs[...,None]*dif[0];out[2]+=fu[...,None]*dif[0]
    out[3]+=2*fs[...,None]*dif[1]+fss[...,None]*dif[0]
    out[4]+=fs[...,None]*dif[2]+fu[...,None]*dif[1]+fsu[...,None]*dif[0]
    out[5]+=2*fu[...,None]*dif[2]+fuu[...,None]*dif[0]
    # Preserve the retained positions and all of their jets bit for bit.
    out=np.where((s>=start+h)[None,...,None],Y,out)
    out=np.where((s<=start)[None,...,None],donor_jets,out)
    return s,u,out,ref


def axial_cubic(nodes,values):
    """Exact natural-order tridiagonal elimination on the input binary rationals."""
    F=Fraction.from_float
    r=[F(float(v)) for v in nodes]
    y=[(F(float(row[0]))+F(float(row[len(row)//2])))/2 for row in values]
    y[-1]=Fraction(0)
    h=[b-a for a,b in zip(r[:-1],r[1:],strict=True)]
    slope=[(v-u)/d for u,v,d in zip(y[:-1],y[1:],h,strict=True)]
    if r[-1]!=1 or min(h)<=0:raise ValueError('Invalid radial nodes')
    diag=[2*h[0]];rhs=[6*slope[0]]
    for i in range(1,len(h)):
        ratio=h[i-1]/diag[-1]
        diag.append(2*(h[i-1]+h[i])-ratio*h[i-1])
        rhs.append(6*(slope[i]-slope[i-1])-ratio*rhs[-1])
    M=[Fraction(0)]*len(r);M[-1]=Fraction(1)
    for j in reversed(range(len(h))):M[j]=(rhs[j]-h[j]*M[j+1])/diag[j]
    polys=[]
    for j,width in enumerate(h):
        d=(M[j+1]-M[j])/(6*width)
        c=M[j]/2
        b=slope[j]-width*(2*M[j]+M[j+1])/6
        polys.append((d,c,b,y[j]))
    return r,polys


def true_axis_radius(parts):
    q=Fraction
    def pi_fraction(j,count):
        x=q(1,j);lower=sum((-1)**n*x**(2*n+1)/(2*n+1) for n in range(count))
        other=lower+(-1)**count*x**(2*count+1)/(2*count+1)
        return I(I.of(min(lower,other)).lo,I.of(max(lower,other)).hi)
    pi=16*pi_fraction(5,16)-4*pi_fraction(239,6)
    def one_minus_cos(t):
        x=I.of(t);xx=x*x
        return xx*(q(1,2)+xx*(q(-1,24)+xx*(q(1,720)-xx/40320)))+I(I.of(0).lo,(xx*xx*xx*xx*xx/3628800).hi)
    def weight(j):
        if j==0:return I.of(1)
        if j==parts:return I.of(0)
        y=q(j,parts)
        return 1/(1+I.of(1/(1-y)-1/y).exp())
    l=q(9,100);w=q(3,100);dl=l**3/6-l**5/120+l**7/5040-l**9/362880
    cost=I(I.of(dl).lo,I.of(dl+l**11/factorial(11)).hi)
    left,old=one_minus_cos(l),weight(0)
    for j in range(1,parts+1):
        right,new=one_minus_cos(l+w*j/parts),weight(j)
        cost+=I((new*left).lo,(old*right).hi)*I.of(w/parts)
        left,old=right,new
    return q(36,100)+q(32,100)*pi*(1-cost/q(105,1000))


def axis_bounds(S):
    q=Fraction
    a=true_axis_radius(8192)
    st=S.state;u=np.array([0.]);rf=st['r_nodes']
    ef=donor.AngularSpline(rf,st['green_regular_nodes'],u,'eta',S.mat.total)
    t=I.of(float(S.mat.total));r,pp=axial_cubic(rf,st['green_regular_nodes'])
    lookup=lambda r0:int(np.clip(np.searchsorted(rf,float(r0),side='right')-1,0,len(rf)-2))
    def world(rr,ii,coeffs):
        dx=rr-I.of(r[ii]);a,b,c,d=map(I.of,coeffs[ii])
        g=((a*dx+b)*dx+c)*dx+d
        gp=(3*a*dx+2*b)*dx+c
        return -g-rr.log(),(gp+1/rr)/t
    exact=world(I.of(1),len(r)-2,pp)[1]
    ff=[[float(x) for x in ef.columns[0][:,i,0]] for i in range(len(pp))]
    binary=world(I.of(1),len(r)-2,ff)[1]
    av=I.of(float(S.waist.A));k0=I.of(float(S.speed(u)[0].item()))
    def certify(A,v,k,coeffs):
        raw=A*v
        result=dict(long_axis_radius=A.pair(),raw_speed=raw.pair(),actual_divisor=k.pair(),
                    raw_strictly_above_one=bool(raw.lo>1),raw_strictly_below_one=bool(raw.hi<1),probes=[])
        if not (I.of(float(S.lo)).hi<raw.lo and raw.hi<I.of(float(S.hi)).lo):
            result['identity_saturation_proved']=False;return result
        result['identity_saturation_proved']=True
        K=(1-1/(k*k))/(A*I.of(q(36,100)))
        result['axial_Gauss_curvature_if_registered_true_planar_waist']=K.pair()
        for sv in (q(1,4000),q(1,2000),q(1,1000),q(1,500),q(1,250),q(3,500),q(1,125)):
            tv=I.of(sv)/k
            if tv.hi>=min(I.of(float(S.window[0])).lo,I.of(q(9,1000)).lo):continue
            rr=1-tv/t
            l,h=lookup(rr.lo),lookup(rr.hi)
            et=[];der=[]
            for j in range(l,h+1):
                left=max(rr.lo,I.of(r[j]).lo);right=min(rr.hi,I.of(r[j+1]).hi)
                if left<=right:
                    x,y=world(I(left,right),j,coeffs)
                    et.append(x);der.append(y)
            eta=I(min(x.lo for x in et),max(x.hi for x in et))
            slope=I(min(x.lo for x in der),max(x.hi for x in der))
            rad=A*A+tv*tv
            cs=(eta.exp()+(-eta).exp())/2
            err=(tv*tv/rad+rad*(slope/cs)*(slope/cs))/(k*k)-1
            result['probes'].append(dict(s=str(sv),radial_gram_minus_one=err.pair(),
                excludes_one_part_per_million=bool(err.hi<I.of(q(-1,10**6)).lo or err.lo>I.of(q(1,10**6)).hi)))
        return result
    physical=certify(av,binary,k0,ff)
    physical.pop('axial_Gauss_curvature_if_registered_true_planar_waist',None)
    return dict(mathematical_clamped_cubic=certify(a,exact,a*exact,pp),
        actual_binary_cubic_and_recorded_radius=physical,
        registered_code_speed=float(S.speed(u)[0].item()),finite_position_scope='The second row interprets the returned axial cubic and divisor as dyadic coefficients. Only the first row uses the exact smooth planar waist and exact interpolation of the archived nodal data.')
