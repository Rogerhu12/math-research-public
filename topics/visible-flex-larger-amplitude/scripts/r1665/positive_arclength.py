"""Global uniformization fixed-point test on the frozen R1600 sphere; all material rings are free."""
import os,json
from pathlib import Path
import importlib.util as _formula_loader
_formula_spec = _formula_loader.spec_from_file_location("_arclength_formulas", Path(__file__).with_name("arclength_formulas.py"))
_shared = _formula_loader.module_from_spec(_formula_spec)
_formula_spec.loader.exec_module(_shared)
import numpy as np
from numpy.polynomial import Chebyshev
import d4 as phys

B=phys.B
e=phys.e

def angular(rows,q,odd):
    return _shared.angular(np, rows, q, odd)

def green_rows(y,ng,mg):
    from scipy.interpolate import BSpline
    cuts=np.array([.05,.12,.25,.5,.9,1.4,2.,2.6,3.5,5.]) if ng==16 else np.array([.045,.085,.14,.23,.36,.55,.8,1.05,1.35,1.7,2.05,2.5,3.2,3.9,4.8,6.5])
    knot=np.r_[np.zeros(6),np.tanh(B*cuts)**2,np.ones(6)]
    assert len(knot)-6==ng
    u=2*y/(1+y*y);z=(1-y*y)/(1+y*y);t=z*z
    sp=BSpline(knot,np.eye(ng),5)
    f=sp(t);df=sp(t,1)
    rows=[]
    for j in range(mg+1):
        k=2*j
        v=(z*u**k)[:,None]*f
        vx=(B*u**k)[:,None]*((u*u-k*z*z)[:,None]*f+(2*z*z*u*u)[:,None]*df)
        rows.extend((k,v[:,i],vx[:,i],0) for i in range(ng))
    return rows

def green_endpoint(x,q,eps):
    return _shared.green_endpoint(np, phys, x, q, eps)
def differentiation(y,q,order):
    return _shared.differentiation(B, np, y, q, order)


waist_modes=np.repeat([2,3,4,6],2)
waist_cos=np.arange(len(waist_modes))%2==1
width={'first':.075,'second':.12}[os.environ['UNIFORM_WORD']]
def physical_cuff(z,beta,qs):
    n=384;freq=np.fft.fftfreq(n,1/n)
    q=2*np.pi*np.arange(n)/n;s=np.sin(2*q);c=np.cos(2*q)
    A=(1.5*e)**2;p3=B*1.4375;v=np.sqrt(1+A*s*s)
    phase=.5*np.arccos(np.clip(z,-1,1))
    an=q[:,None]*(2*waist_modes)
    sine=np.where(waist_cos[None,:],np.cos(an),np.sin(an))
    ds=(2*waist_modes)*np.where(waist_cos[None,:],-np.sin(an),np.cos(an))
    from scipy.interpolate import CubicSpline
    from scipy.integrate import cumulative_trapezoid
    uq=np.linspace(0,2*np.pi,4097)
    av=np.sqrt(1+A*np.sin(2*uq)**2)
    sf=cumulative_trapezoid(av,uq,initial=0.)
    cv=CubicSpline(uq,sf)
    s0=np.mod(cv(q)-phase*sf[-1]/(2*np.pi),sf[-1])
    q0=CubicSpline(sf,uq)(s0)
    sn=np.sin(2*q0);cn=np.cos(2*q0);vt=np.sqrt(1+A*sn**2)
    angle=q0+phase+np.pi/2+np.arctan(1.5*e*sn)+sine@beta
    omega=(1+3*e*cn/(1+A*sn**2))*v/vt+ds@beta
    curvature=omega/v
    if curvature.min()<.001 or curvature.max()>3.03:raise ValueError('waist curvature outside its physical range')
    t=np.stack([np.cos(angle),np.sin(angle)],axis=1);normal=np.stack([t[:,1],-t[:,0]],axis=1)
    dvel=-v[:,None,None]*normal[:,:,None]*sine[:,None,:]
    vel=np.concatenate(((v[:,None]*t)[:,:,None],dvel),axis=2)
    vf=np.fft.fft(vel,axis=0);vf[0]=0
    freq[0]=1;allgamma=np.fft.ifft(vf/(1j*freq)[:,None,None],axis=0).real;freq[0]=0
    gamma=allgamma[:,:,0];dg=allgamma[:,:,1:]
    tang=6*A*p3*s*c/v;force=3*p3*(1-4*A+6*A*s*s+A**2*s**4)/v**3
    C=tang[:,None]*t+(force/omega)[:,None]*normal
    dC=-tang[:,None,None]*normal[:,:,None]*sine[:,None,:]+(force/omega)[:,None,None]*t[:,:,None]*sine[:,None,:]-(force/omega**2)[:,None,None]*normal[:,:,None]*ds[:,None,:]
    p0=.5*np.sum(gamma*gamma,axis=1);p4=np.sum(gamma*C,axis=1)
    def endpoints(sign):
        r=1+sign*e*c;u=-sign*e*s/2
        return .5*(r*r+u*u),r*(3*p3-9*sign*e*p3*c)+u*(4.5*sign*e*p3*s)
    lp,vp=endpoints(1);lm,vm=endpoints(-1);l=(1-z)/2
    a=p0;b=p4
    da=np.sum(gamma[:,:,None]*dg,axis=1)
    db=np.sum(C[:,:,None]*dg+gamma[:,:,None]*dC,axis=1)
    wave=np.exp(1j*qs[:,None]*freq);v=np.fft.fft(np.column_stack([a,b,da,db]),axis=0)/n
    # Terminal symmetries are imposed before all numerical evaluations.
    return (wave@v).real,((wave*(1j*freq))@v).real

def radialgrid(n):
    s,w=np.polynomial.legendre.leggauss(n)
    edges=np.sort(np.r_[0.,np.exp(-B*np.array([.04,.08,.14,.23,.4,.85,1.3,1.8,2.3,3.,4.,5.5,8.])),1.])
    y=np.concatenate([((b-a)*s+b+a)/2 for a,b in zip(edges[:-1],edges[1:])])
    dy=np.concatenate([(b-a)*w/2 for a,b in zip(edges[:-1],edges[1:])])
    return y,dy

class Chart:
    def __init__(self,y,q,ns,ms,ng,mg,dy=None):
        self.y,self.q=y,q
        x=-np.log(y)/B;self.x=np.broadcast_to(x[:,None],(len(x),len(q))).ravel()
        self.g0=green_endpoint(x,q,e);self.g1=green_endpoint(x,q,-e)
        K,ch,(p,m),(u,v,w)=phys.geometry(x,q)
        self.r0,self.rx0,self.rq0=self.endpoint(p,u,v,w)
        self.r1,self.rx1,self.rq1=self.endpoint(m,u,v,w)
        self.u,self.v,self.w=u.ravel(),v.ravel(),w.ravel()
        axis,axis_x,*_=phys.world(x,q,0.)
        self.axisr=axis[...,0].ravel();self.axisrx=axis_x[...,0].ravel()
        self.gamma=ch.reshape(3,2,-1);self.eform=(p[3].reshape(3,-1),m[3].reshape(3,-1))
        self.G=1/self.w**2;self.F=-self.v*self.G/self.u
        self.E=1/self.u**2+self.F*self.F/self.G
        self.dA=1/(self.u*self.w)
        o,xx,qq=angular(phys.basis(y,ns,ms),q,False)
        tt=np.tanh(B*self.x);ss=1-tt*tt
        k=tt**6;kx=6*B*tt**5*ss
        self.I,self.J,self.K=k[:,None]*o,k[:,None]*xx+kx[:,None]*o,k[:,None]*qq
        self.nginner=self.I.shape[1]
        safe=np.minimum(self.x/width,6);self.k=np.exp(-safe**6)
        self.kx=-6*safe**5*self.k/width
        self.l=self.x**4*self.k/24;self.lx=self.x**3*self.k/6+self.x**4*self.kx/24
        self.H,self.X,self.Q=angular(green_rows(y,ng,mg),q,True)
        if dy is not None:
            self.Dx,self.Dq=differentiation(y,q,len(y)//14)
            self.quad=np.repeat(dy/(B*y),len(q))*np.pi/(2*len(q))
            self.gweight=self.quad*self.dA;self.gweight/=self.gweight.sum()
    @staticmethod
    def endpoint(d,u,v,w):
        r=np.sqrt(2*d[0]);rq=d[1][1]/(r*w);rx=(d[1][0]/r-v*rq)/u
        return r.ravel(),rx.ravel(),rq.ravel()
    def metric(self,c,z):
        l=(1-z)/2
        co=c[:self.nginner];beta=c[self.nginner:];nb=len(beta);n=len(self.y)
        h,hq=physical_cuff(z,beta,self.q);h=np.tile(h,(n,1));hq=np.tile(hq,(n,1))
        a,b,aq,bq=h[:,0],h[:,1],hq[:,0],hq[:,1]
        p0=.5*((1-l)*self.r0**2+l*self.r1**2)
        px0=(1-l)*self.r0*self.rx0+l*self.r1*self.rx1
        pq0=(1-l)*self.r0*self.rq0+l*self.r1*self.rq1
        from scipy.special import betainc,beta as beta_fn
        raxis=self.axisr;srad=np.clip(4*raxis,0.,1.)
        cutoff=betainc(6,6,srad)
        dc=4*srad**5*(1-srad)**5/beta_fn(6,6)
        p=2*raxis**2/(1+raxis**2)*cutoff
        pxrad=(4*raxis/(1+raxis**2)**2*cutoff+2*raxis**2/(1+raxis**2)*dc)*self.axisrx
        f=np.sqrt(2*a);fq=aq/f;fb=h[:,2:2+nb]/f[:,None];fbq=(hq[:,2:2+nb]-fq[:,None]*fb)/f[:,None]
        four=3*B*1.4375
        t=b-four*f*(f-1);tq=bq-four*(2*f-1)*fq
        tb=h[:,2+nb:]-four*(2*f-1)[:,None]*fb
        tbq=hq[:,2+nb:]-four*((2*f-1)[:,None]*fbq+2*fb*fq[:,None])
        uu=1+p*(f-1);ux=pxrad*(f-1);uq=p*fq
        k2=np.exp(-np.minimum(self.x/.18,6.)**6);k2x=-6*np.minimum(self.x/.18,6.)**5*k2/.18
        l2=.5*.2415**2*self.x**2*k2
        l2x=.2415**2*(self.x*k2+.5*self.x**2*k2x)
        phi=.5*uu**2+l2+self.l*t+self.I@co
        px=uu*ux+l2x+self.lx*t+self.J@co
        pq=uu*uq+self.l*tq+self.K@co
        d0=np.column_stack([self.I,(uu*p)[:,None]*fb+self.l[:,None]*tb])
        d1=np.column_stack([self.J,(ux*p+uu*pxrad)[:,None]*fb+self.lx[:,None]*tb])
        d2=np.column_stack([self.K,(p*uq)[:,None]*fb+(uu*p)[:,None]*fbq+self.l[:,None]*tbq])
        if z==1. and not np.any(c):
            phi=p0;px=px0;pq=pq0
        if phi.min()<=1e-5:raise ValueError('positive radius')
        r=np.sqrt(2*phi);rx=px/r;rq=pq/r
        self.O=d0/r[:,None]
        self.U=(d1-rx[:,None]*self.O)/r[:,None]
        self.V=(d2-rq[:,None]*self.O)/r[:,None]
        self.shape_aux=(px-px0,pq-pq0,d0,d1,d2)
        gx=self.u*rx+self.v*rq;gq=self.w*rq
        pos=1-gx*gx-gq*gq
        if min(pos)<=.002:raise ValueError('radial gradient reached the metric boundary')
        D=self.dA*np.sqrt(pos)
        A=(self.G-rq*rq)/D;C=(rx*rq-self.F)/D;E=(self.E-rx*rx)/D
        green=(1-l)*self.g0+l*self.g1
        return r,rx,rq,gx,gq,pos,D,A,C,E,green
    def solve(self,c,z,jac=False):
        return _shared.solve(np, self, c, z, jac)
    def focal(self,z,data,jac):
        return _shared.focal(np, self, z, data, jac)
    def signal(self,a):
        return _shared.signal(np, self, a)
    def conformal(self,w,data):
        return _shared.conformal(np, self, w, data)
    def world(self,c,z,w,twist):
        return _shared.world(B, np, self, c, z, w, twist)
def twist_map(c,z,w,ns,m,ng,mg,nn):
    return _shared.twist_map(B, Chart, np, c, z, w, ns, m, ng, mg, nn)

def audit(c,z,w,ns,m,ng,mg,ny,nq):
    return _shared.audit(B, Chart, np, phys, twist_map, c, z, w, ns, m, ng, mg, ny, nq)
def fit(chart,z,co,active,limit):
    return _shared.fit(np, chart, z, co, active, limit)
def main():
    ns,m,ng,mg,order,budget={'first':(8,4,16,7,7,24),'second':(11,6,22,9,8,32)}[os.environ['UNIFORM_WORD']]
    y,dy=radialgrid(order);q=(np.arange(4*mg+9)+.5)*np.pi/(4*mg+9)
    ch=Chart(y,q,ns,m,ng,mg,dy)
    tag=[(j,cs) for j in range(m+1) for k in range(ns) for cs in ([0,1] if j else [0])]
    ninner=len(tag);prev=np.zeros(ninner+len(waist_modes));doc=[];saved={}
    for step in [0,1,2,3,4,5,6]:
        phase=step*np.pi/24;z=0. if step==6 else np.cos(2*phase);alpha=e*z
        allowed=[(j%2)==cs for j,cs in tag]
        allowed+=list((waist_modes%2)==waist_cos.astype(int))
        active=[i for i in range(len(prev)) if step!=6 or allowed[i]]
        co=prev.copy();co[~np.isin(np.arange(len(co)),active)]=0
        if alpha==e:
            co[:]=0;f,w,p=ch.solve(co,z);info=dict(evaluations=0,last=float(np.linalg.norm(f)),positive_metric=p)
        else:
            # Start at the actual parity-restricted phase with the better fixed-point residual.
            candidates=[];attempts=[]
            for initial in [co,np.zeros_like(co)]:
                try:
                    residual=ch.solve(initial,z)[0]
                    candidates.append((float(np.linalg.norm(residual)),initial))
                except (ValueError,np.linalg.LinAlgError) as error:
                    attempts.append(str(error))
            if not candidates:
                record=dict(material_phase=phase,alpha=alpha,order=[ns,m,ng,mg],width=width,guard=attempts)
                print('POSITIVE_ARCLENGTH_WAIST',json.dumps(record,allow_nan=False),flush=True)
                doc.append(record);Path('star_arclength.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
                continue
            co=min(candidates,key=lambda v:v[0])[1]
            co,w,info=fit(ch,z,co,active,budget)
            info['invalid_initializations']=attempts
        prev=co;record=dict(material_phase=phase,alpha=alpha,order=[ns,m,ng,mg],width=width,waist_control=co[ninner:].tolist(),fit=info,world=[])
        for ny,nq in [(40,72),(74,112)]:
            try:rr=audit(co,z,w,ns,m,ng,mg,ny,nq)
            except (ValueError,np.linalg.LinAlgError) as ex:rr={'guard':str(ex)}
            record['world'].append(rr)
        saved['field_'+str(alpha)]=co;saved['green_'+str(alpha)]=w
        print('POSITIVE_ARCLENGTH_WAIST',json.dumps(record,allow_nan=False),flush=True)
        doc.append(record);Path('star_arclength.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
        np.savez_compressed('star_arclength.npz',**saved)
if __name__=='__main__':main()
