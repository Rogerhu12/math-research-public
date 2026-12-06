"""Bound the complete initial diameter through ruled generators and exact integer support directions."""
import json
import sys
from pathlib import Path
from fractions import Fraction as F
from math import isqrt,ceil
import numpy as np
from flint import arb,ctx
import r940_develop_the_explicit_helical_return_of_both_true_translation_rims_and_certify_the_fixed_material_domain_over_the_whole_bending_parameter as helix

Q=helix.aq
box=helix.ball
SCALE=10**7
PI=None

def vec(x=0,y=0,z=0):
    return [a if isinstance(a,arb) else Q(a) for a in (x,y,z)]
def add(x,y):return [a+b for a,b in zip(x,y)]
def sub(x,y):return [a-b for a,b in zip(x,y)]
def mul(s,v):return [s*a for a in v]
def triple(a,x,b,y,c,z):return [a*i+b*j+c*k for i,j,k in zip(x,y,z)]

class Cover:
    def __init__(self):
        self.X=[];self.kind=[];self.real=[];self.e=0
    def point(self,z,kind,real):
        coords=[int(round(float(x.mid())*SCALE)) for x in z]
        rr=[abs(x-Q(F(n,SCALE))) for x,n in zip(z,coords)]
        e=ceil(sum(float(q.upper()) for q in rr)*SCALE)+3
        assert sum(rr)<Q(F(e,SCALE))
        self.X.append(coords);self.kind.append(kind);self.real.append(real);self.e=max(self.e,e)
    def mirrored(self,z,real=True):
        x,y,h=z
        for sign in [1,-1]:
            self.point([x,sign*y,h],0,real)
            self.point([x,sign*y,Q(-2.03)-h],0,real)

def initial_constants():
    rate=Q(.99);P=(rate*Q(3.2)).tanh();M=1/(rate*Q(3.2)).cosh()
    Pmax=(rate*Q(3.21)).tanh();Mmin=1/(rate*Q(3.21)).cosh()
    ax=(rate*Q(3.2)).sinh().atan()/rate;az=(rate*Q(3.2)).cosh().log()/rate
    slope_x=box(Mmin,M);slope_z=box(P,Pmax)
    center=vec(ax+Q(.05)*M+Q(.02)*slope_x,0,az+Q(.05)*P+Q(.02)*slope_z)
    qs=Q(.004)/Q(.3)*(Q(.3)*Q(.85)).tanh();qm=Q(.004)/Q(.3)*(Q(.3)*Q(.86)).tanh()
    def f(y):return Q(.004)/(Q(.3)**2)*(Q(.3)*Q(.85)).cosh().log()+Q(.02)*box(qs,qm)+(y-Q(.87))*qs
    yl=Q(.9973);yh=Q(.9974)
    fun=lambda y:((Q(3.27)-P*f(y))/Q(3.30))**128+y**128-1
    assert fun(yl)<0 and fun(yh)>0
    y=box(yl,yh);fy=f(y);by=y*box((1-qm**2).sqrt(),Q(1))
    n0=vec(-P,0,M);L=vec(M,0,P);ey=vec(0,1,0)
    start=add(center,add(mul(by,ey),mul(M*fy,n0)))
    ar=(1-(P*qs)**2).sqrt();sn=M*qs/ar;c=(1-qs**2).sqrt()/ar
    T=add(mul(c,ey),mul(sn,n0));D=sub(mul(sn,ey),mul(c,n0));J=mul(-1,L)
    return locals()

def native(C,cs):
    rate,ax,az,sx,sz=[cs[n] for n in ['rate','ax','az','slope_x','slope_z']]
    for j in range(331):
        x=F(33,10)*F(j-165,165);d=Q(abs(x))
        if abs(x)<=F(16,5):
            a=(rate*d).sinh().atan()/rate; b=(rate*d).cosh().log()/rate
        else:a=ax+(d-Q(3.2))*sx;b=az+(d-Q(3.2))*sz
        if x<0:a=-a
        for y in [-1,1]:
            for h in [0,.0021]:
                C.point(vec(a,y,b+Q(h)),1,False)
                C.point(vec(a,y,Q(-2.03)-b-Q(h)),1,False)
    # Original B displacement stays in [-1,1] e_y plus [0,.0021] e_z at lambda=1,
    # since ||B_y'||<=1 and 0<=f(y)<=.004/2 for |y|<=1 off the .02 truncated window.
    assert cs['qm']*Q(.15)+Q(.004)/(Q(.3)**2)*(Q(.3)*Q(.85)).cosh().log()<Q(.0021)

def receiver(C):
    for j in range(640):
        th=2*PI*j/640
        for z in [-.815,-1.215]:C.point(vec(Q(1.15)*th.cos(),Q(4.4)-Q(1.15)*th.sin(),z),2,True)

def band(C,cs,W,H):
    start,T,D,J,L,n0,orig=[cs[n] for n in ['start','T','D','J','L','n0','center']]
    U=-J[2]/(1+T[2]);om=(1+U**2).sqrt();cos=-(1+U**2)*T[2]-U**2;sin=-om*D[2]
    angle=PI/2+(-cos/sin).atan();rate=Q(.985);extra=Q(.03)
    length=om*angle/rate+extra
    Cint=om/rate*angle.sin()+extra*(angle/2).cos()*helix.jzero(angle/2)
    Sint=om/rate*(1-angle.cos())+extra*(angle/2).sin()*helix.jzero(angle/2)
    C0=mul(1/om**2,add(mul(U**2,T),mul(U,J)))
    C1=mul(1/om**2,sub(T,mul(U,J)))
    C2=mul(1/om,D)
    total=triple(length,C0,Cint,C1,Sint,C2)
    d0=(Q(H)-length-(start[2]+Q(1.015))-total[2])/(1+T[2]);d1=Q(H)-d0-length
    assert d0>Q(W)*U and d1>0
    startcurve=add(start,mul(d0,T))
    # These four planar-box vertices enclose the entire true hard sleeve curve.
    for s in [0,W]:
        for y in [-1,1]:
            for f in [0,.0021]:
                C.mirrored(add(add(orig,mul(Q(s),L)),add(vec(0,y,0),mul(cs['M']*Q(f),n0))),False)
        C.mirrored(add(start,mul(Q(s),L)))
    sinint=Q(0);cosint=Q(0);N=512
    for j in range(N+1):
        v=Q(F(j,N));t=angle*(1-(PI*v).cos())/2
        li=om*t/rate+extra*v
        ci=om/rate*t.sin()+extra*cosint
        si=om/rate*(1-t.cos())+extra*sinint
        X=add(startcurve,triple(li,C0,ci,C1,si,C2))
        tangent=triple(1,C0,t.cos(),C1,t.sin(),C2)
        B=mul(-1,add(J,mul(U,sub(T,tangent))))
        for s in [0,W]:
            C.mirrored(add(X,mul(Q(s),sub(B,mul(U,tangent)))))
            if j==N:C.mirrored(add(add(X,vec(0,0,-d1)),mul(Q(s),B)))
        if j<N:
            tcell=angle*(1-(PI*box(v,Q(F(j+1,N)))).cos())/2
            cosint+=tcell.cos()/N;sinint+=tcell.sin()/N
    assert (om*angle/rate*PI/2+extra)/(2*N)<Q(.01)
    assert Q(1.15)*PI/640<Q(.01)

def width(C,keep,M):
    X=np.asarray(C.X,dtype='int64')[keep]
    real=np.asarray(C.real)[keep];points=X[real]
    upper=0;lower=0;axismax=None;realpair=None
    for axis in range(3):
        for i in range(-M,M+1,4):
            dirs=np.array([[M,I,j] for I in range(i,min(i+4,M+1)) for j in range(-M,M+1)],dtype='int64')
            dirs=np.roll(dirs,axis,axis=1)
            v=X@dirs.T;spread=v.max(axis=0)-v.min(axis=0);norm=(dirs*dirs).sum(axis=1)
            # int64 is used only for exact dot products; squares and comparison use arbitrary integers.
            for s,d,n in zip(spread,dirs,norm):
                num=int(s)**2*(2*M*M);den=int(n)*(2*M*M-1)
                u=isqrt((num+den-1)//den)+1
                if u>upper:upper=u;axismax=d.tolist()
            vals=points@dirs.T;w=vals.max(axis=0)-vals.min(axis=0)
            for j in range(len(w)):
                lo=isqrt(int(w[j])**2//int(norm[j]))
                if lo>lower:
                    lower=lo
                    realpair=points[[vals[:,j].argmin(),vals[:,j].argmax()]].tolist()
    # Every unit direction lies within sine 1/(sqrt(2) M) of one enumerated unoriented ray.
    # The actual material fills use the nearest curve node and world norm <=.01.
    e=C.e
    return dict(diameter_upper_scaled=upper+2*e+2*(SCALE//100),diameter_lower_scaled=lower-2*e,
                center_diameter_upper_scaled=upper,round_enclosure_L1_scaled=e,scale=SCALE,most_expensive_axis=axismax,
                true_lower_pair_nominal=realpair,points=int(len(X)))

def main(c,out):
    global PI
    out.mkdir(exist_ok=True);ctx.prec=112;PI=arb.pi();cs=initial_constants()
    res=[]
    for W,H in c['designs']:
        cover=Cover();native(cover,cs);receiver(cover);band(cover,cs,W,H)
        kind=np.array(cover.kind)
        assert np.max(abs(np.array(cover.X)))<10*SCALE
        allparts=width(cover,np.ones(len(kind),dtype=bool),c['direction_denominator'])
        bare=width(cover,kind!=2,c['direction_denominator'])
        row=dict(width=W,half_length=H,allparts=allparts,without_receiver=bare)
        res.append(row);(out/'summary.json').write_text(json.dumps(res)+'\n')
        np.savez_compressed(out/f'bounded-initial-support-nodes-{W}.npz',centers=np.asarray(cover.X),kind=kind,
                            true_point=np.array(cover.real),scale=SCALE,common_L1_radius=cover.e)
        print('TRUE_INITIAL_DIAMETER',json.dumps(row),flush=True)

if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
