"""New complete complex physical ray tube at the R590 P46 rotation root."""
import sys,math,json,importlib.util
from decimal import Decimal,localcontext
from pathlib import Path
import numpy as np
notes=Path(__file__).resolve().parent
sys.path.insert(0,str(notes/'r508_physical_material_integral'))
sp=importlib.util.spec_from_file_location('angles',notes/'2026-12-07-e68bc6c3-amplitude-negative-band-density-jets.py')
md=importlib.util.module_from_spec(sp);sp.loader.exec_module(md)
B=md.Ball
class C:
    def __init__(self,r,i=0.):
        self.r=r if isinstance(r,B) else B(r)
        self.i=i if isinstance(i,B) else B(i)
    @staticmethod
    def make(x):return x if isinstance(x,C) else C(x)
    def __add__(u,v):
        v=C.make(v);return C(u.r+v.r,u.i+v.i)
    __radd__=__add__
    def __neg__(u):return C(-u.r,-u.i)
    def __sub__(u,v):return u+-C.make(v)
    def __rsub__(u,v):return -u+v
    def __mul__(u,v):
        v=C.make(v);return C(u.r*v.r-u.i*v.i,u.r*v.i+u.i*v.r)
    __rmul__=__mul__
    def conj(u):return C(u.r,-u.i)
def low(a):return float(np.min(a.c-a.r))-1e-13
def high(a):return float(np.max(a.c+a.r))+1e-13
def mag(a):return np.sqrt(a.r.mag()**2+a.i.mag()**2)*(1+1e-13)+1e-15
def adddisc(a,v):return C(a.r+B(0.,v),a.i+B(0.,v))
def re_over(a,b,cm):
    dr=b.r*b.r+b.i*b.i
    # Square the rectangle on its real axes with exact lower zero when needed.
    x=np.maximum(abs(b.r.c)-b.r.r,cm);y=np.maximum(abs(b.i.c)-b.i.r,0.)
    dr=B.endpoints((x*x+y*y)*(1-3e-14),mag(b)**2*(1+3e-14))
    return (a.r*b.r+a.i*b.i)/dr
def tab(n,e,radius):
    rootc,roots=md.root_table(n);kk=np.arange(e,dtype=np.int64)
    ids=(kk[:,None]*np.arange(n//2+1))%n
    tr=[B(z.c[ids],z.r[ids]) for z in (rootc,roots)]
    r=radius
    with localcontext() as dc:
        dc.prec=70
        epos=[(Decimal(int(j))*Decimal.from_float(r)).exp() for j in kk]
        eneg=[(-Decimal(int(j))*Decimal.from_float(r)).exp() for j in kk]
        sv=np.array([float((a-b)/2) for a,b in zip(epos,eneg)])
        cv=np.array([float((a+b)/2) for a,b in zip(epos,eneg)])
    sh=B(sv,abs(sv)*2e-14+1e-18);ch=B(cv,abs(cv)*2e-14+1e-18)
    k=B(kk.astype(float));a=B(.43);dt=6.283185307179588/n
    # Real and imaginary parts have their extremal strip values on its
    # boundary. Certify all angles there by linear interpolation with the
    # Fourier second-derivative remainder, retaining signed nodal cancellation.
    def segment(z,m):
        l=z.c-z.r;h=z.c+z.r;fee=dt*dt*m*.125*(1+2e-13)+1e-15
        return B.endpoints(np.minimum(l[:-1],l[1:])-fee,np.maximum(h[:-1],h[1:])+fee)
    tr1=[segment(t.at(1),1.) for t in tr];co,si=tr1
    ct=C(co*ch.at(1),-si*sh.at(1));st=C(si*ch.at(1),co*sh.at(1))
    j=(C(1+a*a)+C(2*a)*ct)*C((1-a*a).recip());jy=C(-2*a/(1-a*a))*st
    def apply(w,g,trig):
        v=w*g;bound=(B(v.mag())*k*k).sum().mag()
        return segment(md.dot_matrix(v,tr[trig]),bound)
    def ang(v,m):
        cy=lambda w:C(apply(w,ch,0),-apply(w,sh,1))
        sy=lambda w:C(apply(w,ch,1),apply(w,sh,0))
        t=[cy(v)];dy=None
        if m>=1:
            dy=-sy(v*k);t.append(3*j*dy)
        if m>=2:t.append(9*(j*j*(-cy(v*k*k))+j*jy*dy))
        return t
    return ang,j
def one(Z,rows,r,n,directory=None):
    an,jac=tab(n,Z.jets.shape[1],r);jd=mag(jac)
    # The total unknown is degree three in x. The original and interpolated
    # media are both enclosed. Degree-96 base terms stay in their actual y chart.
    # |Im x| <= 2.57*|Im y| throughout the stated tube.
    if r>.12:raise ValueError("Mobius material interval exceeds the priced chart")
    with localcontext() as dc:
        dc.prec=70
        rr=Decimal.from_float(r)
        base=json.loads((notes/'2026-12-06-e68bc6c3-R487-continuous-physical-residual-receipt.json').read_text())['parts']['residual']['coefficientwiseWholeRadialBounds']
        baseF=float(sum(Decimal.from_float(v)*((rr*j).exp()+(-rr*j).exp())/2 for j,v in enumerate(base)))*(1+1e-13)+1e-25
    grow=1.0
    gz=math.exp(46*2.57*r)*(1+2e-13)
    ge=math.exp(3*2.57*r)*(1+2e-13)
    xi=2.307967047e-7
    z=[3.672288e-10,1.216776e-8,2.150871e-9,3.833449e-6,9.742321e-7,2.127839e-7]
    v,ps,pa,ss,sa,aa=z
    raw=[v,1.724*ps,1.724*pa,1.724**2*ss+.4*1.724*ps,
         1.724**2*sa+.4*1.724*pa,1.724**2*aa+.4*1.724*ps]
    pulse=[.00342**2*2.32,.00342*2.32,.00342**2*.789,
           2.32,.00342*.789,.00342**2*3.14]
    extra=[9.285e-11,3.54e-11,2.565e-11,3.07e-9,3.186e-10,2.3085e-10]
    dz=[(p*gz+(xi*q+t)*ge)*(1+2e-13)+1e-18 for p,q,t in zip(raw,pulse,extra)]
    out=[]
    for row in rows:
        i,l,h=row['i'],row['l'],row['r']; f0,p0,t0=md.field(Z,i,l,h)
        v,a,aa=an(f0,2);p,pa=an(p0,1);q=an(t0,0)[0]
        w0=B.endpoints(*row['w']);u0=B.endpoints(*row['u']);k0=B.endpoints(*row['k'])
        eta=1.869e-12
        du=eta*max(map(abs,row['c']))+2.307967047e-7*.00342
        dk=eta*max(map(abs,row['dc']))+2.307967047e-7
        w=w0*(1+B(0.,1e-11));u=u0+B(0.,du)
        w2=w*w;iw=C(w2.recip())
        b0=(aa+C(u0)*p)*C((w0*w0).recip())-1
        m0=(pa-C(u0)*a)*C((w0*w0).recip());s0=(q-C(u0)*p)*C((w0*w0).recip())-1
        wold=2*v-(p*p+a*a)*C((w0*w0).recip())
        v,p,a,q,pa,aa=[adddisc(vv,d*grow*(1+1e-12)+1e-18) for vv,d in zip((v,p,a,q,pa,aa),dz)]
        W=2*v-(p*p+a*a)*iw
        b=(aa+C(u)*p)*iw-1;s=(q-C(u)*p)*iw-1
        cm=-(b.r.c+b.r.r);Wmin=W.r.c-W.r.r
        B0,M0,S0=mag(b0),mag(m0),mag(s0)
        # The base is a finite y Laurent polynomial of degree <=196.
        dm=(du*mag(a)+grow*(dz[4]+.40*dz[2]))/(row['w'][0]*(1-4e-10))**2+1e-9*M0
        db=(du*mag(p)+grow*(dz[5]+.40*dz[1]))/(row['w'][0]*(1-4e-10))**2+1e-9*(B0+1)
        ds=(du*mag(p)+grow*(dz[3]+.40*dz[1]))/(row['w'][0]*(1-4e-10))**2+1e-9*(S0+1)
        dw=(2*grow*dz[0]+2*grow*(mag(p)*dz[1]+mag(a)*dz[2])/(row['w'][0]*(1-4e-10))**2+
           1e-9*(mag(p)**2+mag(a)**2)/row['w'][0]**2)
        if r<=.045:
            cm=np.maximum(cm,.243255-db);Wmin=np.maximum(Wmin,.568908-dw)
        if np.min(cm)<.02 or np.min(Wmin)<.1:raise ValueError("material square-root/coercivity")
        # The expanded straight segments include the absolute metric change.
        FF=baseF+ds*B0+db*S0+ds*db+dm*(2*M0+dm)+((dk+1e-8)*mag(W)+
            (np.max(k0.mag())+1e-8)*dw)/row['w'][0]**2
        rate=C(u)*s
        H=re_over(rate,b,cm)
        rest=mag(p)*FF/(Wmin*cm)
        up=high(H+B(0.,rest))+1e-9
        dn=low(H+B(0.,rest))-1e-9
        jq=float(max(jd*np.sqrt(mag(W))/(row['w'][0]*(1-4e-10)*cm)))*(1+1e-12)+1e-11
        Q=float(max(mag(b)*(row['w'][1]*(1+4e-10))/np.sqrt(Wmin)))*(1+1e-12)+1e-11
        out.append((h-l,dn,up,jq,Q,float(min(cm)),float(min(Wmin))))
    if directory is not None:
        np.save(Path(directory)/("tube-"+str(r)+".npy"),np.array(out))
    # Backward from the north on one branch, then forward on the other.
    # The bound is independent of the sign of the acoustic branch.
    h0=0.;K1=0.
    for dt,dn,up,jq,*_ in reversed(out):
        h0+=dt*max(0.,-dn);K1=max(K1,math.exp(h0)*jq)
    h1=h0;K2=0.
    for dt,dn,up,jq,*_ in out:
        h1+=dt*max(0.,up);K2=max(K2,math.exp(h1)*jq)
    qN=max(z[4] for z,t in zip(out,rows) if t['r']>=6.230920331077978-4.52e-10);cut=min(z[5] for z in out);ws=min(z[6] for z in out)
    return dict(materialStrip=r,n=len(out),northQ=qN,Bfloor=cut,Wfloor=ws,oneJac=K1*qN*(1+1e-8),twoJac=max(K1,K2)*qN*(1+1e-8),negativeH=h0,positiveH=h1-h0)
if __name__=='__main__':
    path=Path(sys.argv[1]);Z=md.Scalar(path/'meta.json',path/'jets.bin');rows=json.loads(Path(sys.argv[2]).read_text())
    for R in map(float,sys.argv[3:]):
        print('MATERIAL_COMPLEX_RAYS '+json.dumps(one(Z,rows,R,512,path if len(sys.argv)<4 else Path(sys.argv[2]).parent)),flush=True)
