"""Search physically different annular metrics on the same registered world surface and true hard rims."""
from fractions import Fraction as F
import numpy as np
from scipy.optimize import brentq
from flint import arb
import r938_test_tilted_material_geodesics_between_the_two_registered_spindle_rims_at_exact_angular_offsets as ray
import r938_charge_the_two_end_tangents_against_each_paid_tilted_spindle_geodesic_chord as bend
mer=ray.mer
ar=mer.ar
def rat(s):return ar(F(s))


def shoulder_boundary(n):
    # q is monotone on the entire smooth transition. Constant-q fundamental matrices
    # have nonnegative entries and bound the two components of the positive solution.
    R=rat('2.56')/arb.pi()
    a,b=F('.005'),F('.03');p=R*(1+(ar(a)/R)**4/64);v=(ar(a)/R)**3/16
    def q(s):
        t=ar(s);old=(rat('.1875')).sqrt()*t/(R*R*(1+(t/R)**4/64).sqrt())
        if s<=a:return old
        if s>=b:return rat('.46')
        z=ar((s-a)/(b-a));g=1/(1+(1/z-1/(1-z)).exp())
        return (1-g)*old+g*rat('.46')
    def move(P,V,h,Q):
        a=h*Q;co=a.cosh();si=a.sinh()
        return co*P+si/Q*V,Q*si*P+co*V
    pl,vl,ph,vh=p,v,p,v
    h=(b-a)/n;ql=q(a)
    for i in range(1,n+1):
        qr=q(a+i*h);pl,vl=move(pl,vl,ar(h),ql);ph,vh=move(ph,vh,ar(h),qr);ql=qr
    pl,vl=move(pl,vl,rat('.21'),rat('.46'));ph,vh=move(ph,vh,rat('.21'),rat('.46'))
    P=pl.union(ph);V=vl.union(vh)
    return P,V,rat('.46')**2*P


def RiemannP(ref):
    p,v=F(ref['p0']),F(ref['v0']);edges=list(map(F,ref['physical_knots']))
    coeff=[];W=[list(map(F,row)) for row in [ref['weight'],*ref['curvature_carriers'],ref['a']]]
    for j,(l,r) in enumerate(zip(edges[:-1],edges[1:],strict=True)):
        acc=[F(1)]
        for w in W:
            new=[F(0)]*(len(acc)+1)
            for i,q in enumerate(acc):new[i]+=w[j]*q;new[i+1]+=(w[j+1]-w[j])*q
            acc=new
        width=r-l;P=[p,width*v,*[width**2*a/((i+1)*(i+2)) for i,a in enumerate(acc)]]
        coeff.append(P);p=sum(P);v+=width*sum(a/(i+1) for i,a in enumerate(acc))
    if (p,v)!=(F(ref['p1']),F(ref['v1'])):raise ValueError('Different fixed radius moments')
    return edges,coeff


def smooth(x):
    return x**3*(10+x*(-15+6*x)),30*x*x*(1-x)**2,60*x*(1-x)*(1-2*x)


class Material:
    def __init__(self,ref,left,rightV,operator):
        self.edges,self.coeff=RiemannP(ref);self.t=np.array(self.edges,dtype=float);self.L=self.t[-1]
        self.a=np.array(self.coeff,dtype=float);self.operator=operator
        self.shape=np.array([float(F(k)) for k in operator['clock_knots']])
        self.width=self.L*float(F(operator['endpoint_fraction']))
        negative=lambda z:ar(z)
        oldL=list(map(ar,(F(ref['p0']),F(ref['v0']),2*self.coeff[0][2]/(self.edges[1]-self.edges[0])**2)))
        h=self.edges[-1]-self.edges[-2]
        acc=sum(F(i*(i-1))*z for i,z in enumerate(self.coeff[-1]) if i>=2)/h**2
        oldR=list(map(ar,(F(ref['p1']),F(ref['v1']),acc)))
        realR=[ar(F(ref['p1'])),rightV,ar(0)]
        self.delta=[[x-y for x,y in zip(row,orig,strict=True)] for row,orig in ((left,oldL),(realR,oldR))]
        self.center=np.array([[float(z.mid()) for z in row] for row in self.delta])
    def values(self,t):
        t=np.asarray(t);i=np.searchsorted(self.t[1:],t,side='right').clip(0,len(self.a)-1)
        h=self.t[i+1]-self.t[i];x=(t-self.t[i])/h;F=self.a.copy();out=[]
        for d in range(3):
            v=np.zeros_like(t,dtype=float)
            for coef in F.T[::-1]:v=v*x+coef[i]
            out.append(v/h**d);F=F[:,1:]*np.arange(1,F.shape[1])
        for k,side in enumerate((1,-1)):
            d=t-(0 if k==0 else self.L);z=d*side/self.width
            S,S1,S2=smooth(z.clip(0.,1.))
            C=1-S;C1=-S1*side/self.width;C2=-S2/self.width**2
            a,b,c=self.center[k];val=a+b*d+c*d**2/2;vel=b+c*d
            out[0]+=C*val;out[1]+=C*vel+C1*val;out[2]+=C*c+2*C1*vel+C2*val
        return out
    def speed(self,t,knobs):
        q=np.array([0,0,*knobs,0,0],dtype=float);t=np.asarray(t)
        edges=self.L*self.shape
        if len(q)!=len(edges):raise ValueError('Clock coefficients do not cover all fixed breaks')
        i=np.searchsorted(edges[1:],t,side='right').clip(0,len(q)-2);d=edges[i+1]-edges[i]
        S,S1,_=smooth((t-edges[i])/d);a=q[i];b=q[i+1]
        return 1+a+(b-a)*S,(b-a)*S1/d
    def original_metric(self,knobs):
        return dict(clock_knots=self.operator['clock_knots'],free_knobs=[str(F(str(x))) for x in knobs],
            collar_fraction=self.operator['endpoint_fraction'],left_fields='true positive IVP p,v,.46^2*p at .24',
            right_fields='fixed P, true tangent slope of the h=.94 spindle after its 2^-38 taper, zero acceleration',
            radial_definition='old rational power pieces plus the two endpoint quadratic Taylor differences times 1−S(distance/width); S=10x^3−15x^4+6x^5 clamped at 0,1',
            metric='lambda(t)^2 dt^2 + P(t)^2 du^2 in the same original material chart')


def tangent_values(ports,offset,c,pv,L,B):
    first,last=ports
    t0=np.sqrt(1-(c/pv[0])**2)*first[1]+(c/pv[0])*first[2]
    n=len(t0);ix=(np.arange(n)+offset)%n
    t1=np.sqrt(1-(c/pv[1])**2)*last[1][ix]+(c/pv[1])*last[2][ix]
    D=last[0][ix]-first[0];dist=np.linalg.norm(D,axis=1);w=D/dist[:,None]
    top=-np.inf;best=None
    for step in range(8):
        ang=np.arccos(np.clip(np.stack((np.sum(w*t0,axis=1),np.sum(w*t1,axis=1))),-1,1))
        split=np.clip(.5+(ang[0]-ang[1])/(2*B*L),0,1);times=L*np.stack((split,1-split))
        rem=np.maximum(0.,ang-B*times)
        charge=np.sum((ang-np.sin(ang)-rem+np.sin(rem))/B,axis=0)
        gaps=np.sum(w*D,axis=1)-L+charge;j=int(np.argmax(gaps))
        if gaps[j]>top:top=float(gaps[j]);best=dict(index=j,ray=w[j].tolist(),split=float(split[j]))
        fac=(np.cos(rem)-np.cos(ang))/(B*np.maximum(1e-10,np.sin(ang)))
        grad=D-fac[0,:,None]*t0-fac[1,:,None]*t1
        w=grad/np.maximum(1e-12,np.linalg.norm(grad,axis=1))[:,None]
    return dict(maximum=top,witness=best,bare_maximum=float(np.max(dist)-L))


def float_ports(packed):
    ans=[]
    for x,t,u in packed:
        A,_=mer.gate.orthoframes(t,u);ans.append((x,A[:,:,1],A[:,:,0]))
    return ans


def select(material,ports,fields,op,B):
    edges=np.unique(np.r_[material.t,material.L*material.shape,material.width,material.L-material.width])
    x,w=mer.gate.leggauss(op['selection_order']);t=(edges[:-1,None]+np.diff(edges)[:,None]*(x+1)/2).ravel()
    wt=(np.diff(edges)[:,None]*w/2).ravel();p,v,acc=material.values(t)
    pv=material.values(np.array([0.,material.L]))[0]
    chosen=[]
    for knobs in op['clock_candidates']:
        lam,dlam=material.speed(t,knobs);K=-(acc*lam-v*dlam)/(p*lam**3)
        if min(lam)<=0:continue
        shape=[]
        for S,U,MW in fields:
            P=material.values(S)[0];ls=material.speed(S,knobs)[0]
            t0=MW[1]/ls[...,None];u0=MW[2]/P[...,None]
            E=np.sum(t0**2,axis=-1);F0=np.sum(t0*u0,axis=-1);G=np.sum(u0**2,axis=-1)
            d=np.hypot(E-G,2*F0);up=(E+G+d)/2-1;lo=1-(E+G-d)/2
            shape.append(dict(Gram=float(max(up.max(),lo.max())),E=float(abs(E-1).max()),F=float(abs(F0).max()),G=float(abs(G-1).max())))
        data=[];clear=-np.inf
        for k in op['offsets']:
            target=2*np.pi*abs(k)/len(ports[0][0])
            A=lambda c:np.sum(wt*lam*c/(p*np.sqrt(p**2-c**2)))
            hi=.999*min(p)
            if A(hi)<=target:continue
            c=np.sign(k)*brentq(lambda c:A(c)-target,0.,hi,xtol=5e-15) if k else 0.
            length=np.sum(wt*lam/np.sqrt(1-(c/p)**2));row=tangent_values(ports,k,c,pv,length,B)
            data.append(dict(offset=k,slope=float(c),length=float(length),**row));clear=max(clear,row['maximum'])
        ok=bool(len(data)==len(op['offsets']) and clear<=-op['selection_clearance'] and max(abs(K))<B**2-op['curvature_room'])
        score=max(s['Gram'] for s in shape)
        chosen.append(dict(knobs=knobs,length=float(wt@lam),shape=shape,curvature=float(max(abs(K))),end_turn_maximum=clear,
            offsets=data,eligible=ok,score=score))
    return sorted(chosen,key=lambda r:(not r['eligible'],r['score'] if r['eligible'] else r['end_turn_maximum']))
