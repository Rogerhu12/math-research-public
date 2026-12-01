"""Complete infinite physical nonlocal first row on the actual selected root collar."""
from copy import copy
from dataclasses import dataclass
from fractions import Fraction as Q
from hashlib import sha256
from importlib.metadata import version
from pathlib import Path
from types import SimpleNamespace
import json
import sys

TOPIC=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(TOPIC/'scripts'))
from flint import acb,arb,ctx
import fourfold_codazzi_collar_genuine_nonlocal_owner as owner
import fourfold_codazzi_collar_genuine_nonlocal_columns as columns
from fourfold_codazzi_collar_signed_laurent_enclosure import Field
from fourfold_codazzi_signed_density_transport_arithmetic import exact

N=4*(2**20+1)
RATIO=Q(5,4)
CONES=(Q(9,10),Q(4,5))
DIGITS=24


@dataclass
class Bound:
    # power p records p exact physical primitives in the retained high-frequency word
    high: dict
    broad: arb
    steps: int


class ConeBackend:
    def __init__(self,prototype):
        self.prototype=prototype

    def __getattr__(self,attr):
        return getattr(self.prototype,attr)

    def add(self,*xs):
        if not isinstance(xs[0],Bound):
            return self.prototype.add(*xs)
        out={}
        for x in xs:
            for p,a in x.high.items():
                out[p]=(out.get(p,0)+a).upper()
        return Bound(out,sum(x.broad for x in xs).upper(),max(x.steps for x in xs))

    def scale(self,a,x):
        if not isinstance(x,Bound):
            return self.prototype.scale(a,x)
        v=abs(acb(a)).upper()
        return Bound({p:(v*z).upper() for p,z in x.high.items()},(v*x.broad).upper(),x.steps)

    def P(self,x):
        return Bound(x.high,x.broad,x.steps+1)

    def Pi(self,x):
        return Bound({},x.broad,x.steps+1)

    def I(self,x):
        return Bound({p+1:z for p,z in x.high.items()},(x.broad/4).upper(),x.steps+1)

    def mul(self,f,x):
        # The remainder is strip-sup on 1/512. At 1/1024 its Fourier l1 costs <513.
        high=f.cap()
        broad=(f.size+513*f.error).upper()
        return Bound({p:(high*z).upper() for p,z in x.high.items()},
                     (broad*x.broad).upper(),x.steps+1)

    def T(self,f,x):
        return self.P(self.mul(f,self.P(x)))

    def R(self,f,g,x):
        return self.P(self.mul(f,self.Pi(self.mul(g,self.P(x)))))

    def rank_vector(self,f,v):
        return self.mul(f,v)


def field_error(x):
    return Field(0,[],arb(x))


def frequency_disk_fields(g,bg):
    # A rectangle containing the GIC frequency disk. V and the full average
    # use independently proved strip/disk caps, including differentiation.
    gamma=exact(Q(1,2**17))
    xi=acb(arb(0,gamma),arb(0,gamma))
    pot=(field_error(276),field_error(26431))
    avg=(field_error(276).scale(xi),field_error(26431).scale(xi))
    for key in ('w1a','w1b'):
        g[key]=g[key].scale(xi)
        g['D'][key]=g['D'][key].scale(xi)
    x,y,T=g['Xp'].value,g['y'].value,g['T'].value
    z=pot[0].scale(xi*xi)
    det=(x*x+(T-z)*y*y).reciprocal()
    diagonal,upper,lower=(f.cap() for f in (x*det,y*(T-z)*det,y*det))
    matrix=max((diagonal+lower/128).upper(),(diagonal+128*upper).upper())
    assert matrix<exact(Q(101,100))
    fields={}
    for eps in (1,-1):
        actual=columns.amplitudes(g,1,xi*xi,eps,bg['v'],bg['v_phi'],bg['eta'],pot,avg)
        for key,(a,b) in actual.items():
            m=(a.cap()+b.cap()/128).upper()
            fields[key]=max(fields.get(key,arb(0)),m)
    return matrix,fields


def slab_bound(w,j,m):
    backend=ConeBackend(w.b)
    words=copy(w);words.b=backend
    inverse=copy(j);inverse.b=backend;inverse.words=words
    data=words.known_rhs(local=Bound({},arb(0),0),
                         **{key:Bound({0:val},val,0) for key,val in m.items()})
    first=inverse._signed_formula(data['e'])
    rhs=backend.add(data['Kw'],backend.scale(-1,words.RQ(first)))
    final=inverse._signed_formula(rhs)
    assert final.high and min(final.high)>=2
    n=arb(N);gamma=exact(Q(1,2**17));a,c=map(exact,CONES);r=exact(RATIO)
    profile=exact(Q(18,25))*exact(Q(9,5))*arb(2).sqrt()/(1-1/(n*gamma))
    star=(1+1/(n*n))**exact(Q(2,3));powr=r**exact(Q(5,2))
    leading=sum(v/(c*n)**(p-2) for p,v in final.high.items())
    initial=profile*star*powr*n**exact(Q(-1,6))*c**exact(Q(-8,3))*leading
    high=initial/(1-r**exact(Q(-1,3))).sqrt()
    # On m<=n<5m/4, fewer than m original signed labels and m low physical
    # Fourier coefficients. The row norm across both reference columns is <=512 m(a).
    low=512*star*powr*n**exact(Q(7,2))*(exact(Q(12*64*512))/n)**64
    cross=2*(final.steps+1)*profile*star*powr*n**exact(Q(5,2))*(-(a-c)*n/1024).exp()
    error=(low+cross)*final.broad/(1-1/(r*r)).sqrt()
    assert low.is_finite() and high.is_finite() and final.broad.is_finite()
    return high,error,final


def ceil_decimal(a):
    return int((a.upper()*10**DIGITS).upper().ceil().unique_fmpz())


if __name__=='__main__':
    assert version('python-flint')=='0.9.0' and owner.ORIGINAL=='8c7e3995ea38d81af07a664866d9e6fd34735f29e1cb3a04ee5c9b9d59e71763'
    ctx.prec,ctx.cap=320,9
    c,arr,major,bounds,outer,ids=owner.original_inputs(SimpleNamespace(repo=TOPIC.parents[1]))
    assert len(ids)==112 and sha256(owner.canonical(ids)).hexdigest()==owner.ORIGINAL
    lo,hi=map(Q,owner.ROOT);sums=0
    for i in range(16):
        rho=exact((lo-owner.CUT)*Q(i,16)).union(exact((hi-owner.CUT)*Q(i+1,16)))
        bg=owner.physical_background(c,bounds,rho);b=owner.Backend(97,97,1)
        w=owner.Words(b,**bg,m=b.real_ball(b.coeff_Pi(bg['v'])))
        circle=dict(slab=i,original_sha=owner.ORIGINAL,root=list(owner.ROOT),cut=str(owner.CUT),JCR=owner.JCR)
        j=owner.SameCircleJCR(b,w,circle)
        matrix,m=frequency_disk_fields(columns.geometry(arr,major,rho),bg)
        high,error,final=slab_bound(w,j,m)
        value=ceil_decimal(high+error);sums+=value
        assert error.is_finite() and max(m.values())<54
        print('slab',i,'ceiling',value,'min_primitive',min(final.high),'depth',final.steps,'error_ceiling',ceil_decimal(error),flush=True)
    source=(hi-owner.CUT)*Q(sums,16*10**DIGITS)
    natural=exact(source)*exact(Q(571,1000))*exact(Q(783,100))
    raw=natural*exact(Q(62,5))
    right=natural*exact(Q(10611,1000))*exact(Q(1061,1000))*(exact(Q(97,1000))**2+exact(Q(22,1000))**2).sqrt()/exact(Q(11,10))
    print(json.dumps(dict(input_sha=owner.ORIGINAL,source_sha=sha256(Path(__file__).read_bytes()).hexdigest(),
          kind='whole_infinite_nonlocal_first_row_on_selected_collar',slabs=16,first_physical_input=N,
          complete_L1_Hminus2over3=str(source),digits=DIGITS,natural=ceil_decimal(natural),raw=ceil_decimal(raw),
          right=ceil_decimal(right)),sort_keys=True),flush=True)
