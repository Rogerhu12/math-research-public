"""Independent axial Cartesian shoulder columns tested on an intact saved reflected world."""
from pathlib import Path
import argparse,json
import numpy as np
from scipy import sparse
from scipy.interpolate import CubicSpline
from c9e73f4a_repaired_audit import WorldBank,CARRIER,META
from c9e73f4a_transport_solve import STATE,FROZEN,MATERIAL,Companion,fg
from c9e73f4a_true_core_joint import check,Shoulder,emit
from c9e73f4a_transport_parent import reopen
from c9e73f4a_shape_integrals import radial,gauss
from c9e73f4a_harmonic_guide import spectrum
from c9e73f4a_knot_joint import score

WIDE='2396da47dba8eba60c2ab6ca752fd7c8f18b5a159e8d1d80b24c203e0463334f'
BANDS=((.125,.365),(.15,.55),(.25,.75),(.46,.92))
class Axes:
    def __init__(self):self.coeff=np.zeros(2*len(BANDS))
    def columns(self,t,u,dt=0,du=0):
        t=np.atleast_1d(t);u=np.atleast_1d(u);rr=[]
        for l,r in BANDS:
            x=(2*t-l-r)/(r-l);q=np.maximum(0,1-x*x)
            if dt==0:b=q**3
            elif dt==1:b=-6*x*q*q*2/(r-l)
            elif dt==2:b=np.where(abs(x)<1,(-6+36*x*x-30*x**4)*(2/(r-l))**2,0.)
            else:raise ValueError('need at most second derivative')
            rr.append(b)
        co=np.cos(2*u+du*np.pi/2)*2**du
        p=np.stack(((int(du==0)+co)/2,(int(du==0)-co)/2),axis=1)
        return (np.array(rr).T[:,None,:,None]*p[None,:,None,:]).reshape(len(t),len(u),-1)
    def jets(self,t,u,dt,du):
        return self.columns(t,u,dt,du)@self.coeff

class AxialCarrier:
    """An independent C2 gauge lift of e_x, multiplied by the new C2 bump only."""
    def __init__(self,g,ch,c):
        t=np.unique(np.r_[np.linspace(.1,.97,149),np.unique(g.sp.t)])
        t=t[np.r_[True,np.diff(t)>1e-7]];u=np.linspace(0,np.pi/2,97);vals=[]
        for i in range(0,len(t),3):
            tt=t[i:i+3];b=WorldBank(g,ch,tt,u);_,vt,vu,_,qt,qu=b.fields(c)
            sx,ux=axial_rates(g,tt,u);e,f,h=b.I;det=e*h-f*f
            sr=(h*sx.ravel()-f*ux.ravel())/det;ur=(e*ux.ravel()-f*sx.ravel())/det
            for v,w in ((vt,vu),(qt,qu)):
                if not np.all(np.isfinite(v*sr+w*ur)):raise ArithmeticError('axial degeneracy')
            vals.append(np.stack((spectrum((vt*sr+vu*ur).reshape(len(tt),-1),False,20),spectrum((qt*sr+qu*ur).reshape(len(tt),-1),True,20)),axis=1))
        self.t=t;self.coefficients=np.concatenate(vals);self.s=CubicSpline(t,self.coefficients,axis=0);self.k=2*np.arange(21)
    def fields(self,t,u):
        k=self.k;z=self.s(t);d=self.s(t,1);co=np.cos(k[:,None]*u);si=np.sin(k[:,None]*u)
        return ((z[:,0]@co,d[:,0]@co,-(z[:,0]*k)@si),(z[:,1]@si,d[:,1]@si,(z[:,1]*k)@co))

def axial_rates(g,t,u):
    p=g.base.at(t,u)[0];f=radial(g,t,u,0,0)
    return tuple(g.base.at(t,u,*h)[0]*f+p*radial(g,t,u,*h) for h in ((1,0),(0,1)))

class Bank(WorldBank):
    def __init__(self,g,ch,t,u,ax,carry):
        super().__init__(g,ch,t,u)
        self.cols=[ax.columns(t,u,*h).reshape(len(t)*len(u),-1) for h in ((0,0),(1,0),(0,1))]
        p,dt,du=[A@ax.coeff for A in self.cols];sx,ux=[x.ravel() for x in axial_rates(g,t,u)]
        self.I+=np.array([2*sx*dt+dt*dt,sx*du+ux*dt+dt*du,2*ux*du+du*du])
        self.sx,self.ux=sx+dt,ux+du
        self.gauge=[]
        for j,(a,b,d) in enumerate(carry.fields(t,u)):
            a,b,d=[x.ravel() for x in (a,b,d)];self.gauge.extend([a[:,None]*self.cols[0],b[:,None]*self.cols[0]+a[:,None]*self.cols[1],d[:,None]*self.cols[0]+a[:,None]*self.cols[2]])
            self.base[j*3]+=a*p;self.base[j*3+1]+=b*p+a*dt;self.base[j*3+2]+=d*p+a*du
    def derivative(self,c):
        y,_,J,_=self.evaluate(c,True);v,vt,vu,_,qt,qu=self.fields(c)
        R,Rv,A,Av,*_=self.ch.reference(v,self.rW,c,False);V=(vt,vu);W=(qt,qu);d=self.gauge;out=[]
        E,F,G=self.I;h=F/E;sch=G-h*F
        v1,v2=self.cols[1:];sx=self.sx[:,None];ux=self.ux[:,None]
        dI=[2*sx*v1,sx*v2+ux*v1,2*ux*v2]
        for n,(i,j) in enumerate(((0,0),(0,1),(1,1))):
            K=(2*(A*Av*V[i]*V[j]+R*Rv*W[i]*W[j]))[:,None]*d[0]-dI[n]
            K+=(A*A*V[i])[:,None]*d[1+j]+(A*A*V[j])[:,None]*d[1+i]
            K+=(R*R*W[i])[:,None]*d[4+j]+(R*R*W[j])[:,None]*d[4+i]
            out.append(K)
        a,b,e=out
        white=[a/E[:,None],(b-h[:,None]*a)/np.sqrt(E*sch)[:,None],(e-2*h[:,None]*b+(h*h)[:,None]*a)/sch[:,None]]
        return y,white,[m[:,:self.ch.nv+self.ch.nq] for m in J]

def radial_ends(g):
    return np.unique(np.r_[0,1,g.base.ends,g.sp.t,g.conformal_breaks,[v for p in BANDS for v in p]])
def lengths(g,ch,c,ax):
    t,w=gauss(radial_ends(g),9);u=np.array([0.,np.pi/2]);L=ch.length(c);lm=np.zeros(2);J=np.zeros((2,len(ax.coeff)))
    for j in range(0,len(t),5):
        tt=t[j:j+5];ww=w[j:j+5];f=radial(g,tt,u,0,0);d=radial(g,tt,u,1,0)
        S=g.base.at(tt,u,1,0)*f+g.base.at(tt,u)*d;B=ax.columns(tt,u,1,0);S[0]+=B@ax.coeff
        rate=np.linalg.norm(S,axis=0);lm+=ww@rate;J+=np.einsum('t,tu,tuj->uj',ww,S[0]/rate,B)
    return (lm/L)**2-1,2*(lm/L**2)[:,None]*J
def restored(z):
    g,ch,c,*_=reopen(z.source,z.warm,z.collar,z.state,WIDE,z.guide,z.harmonic)
    a=json.loads(check(z.anchor,STATE));m=json.loads(check(z.carrier,CARRIER));q=json.loads(check(z.metadata,META))
    frozen=json.loads(check(z.frozen,FROZEN));fix=c[ch.nv+ch.nq:].copy()
    if (m['anchor'],m['frozen'],m['original_guide'],m['mix'])!=(STATE,FROZEN,MATERIAL,1.) or q['material_transport_sha256']!=CARRIER or fix.tolist()!=frozen['coordinates_and_fixed_metric'][-len(fix):]:raise ValueError('parent restoration')
    old=Shoulder(g.base,a['shape_modes'],np.unique(a['shape_knots']),a['shape'])
    ch.transport=Companion(old,m['t'],m['coefficients']);ch.transport_mix=1.
    return g,ch,c,Axes()
def options():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('source','warm','collar','state','anchor','frozen','guide','harmonic','carrier','metadata'):p.add_argument(k,type=Path)
    return p.parse_args()
