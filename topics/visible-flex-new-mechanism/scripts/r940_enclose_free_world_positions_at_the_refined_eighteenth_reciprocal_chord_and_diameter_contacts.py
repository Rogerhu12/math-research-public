"""Directed positions of actual free-side chord witnesses on the eighteenth frozen sphere; no world Hessians enter the conclusion."""
import itertools
import json
import math
import sys
from pathlib import Path
import numpy as np
from flint import arb,acb,ctx
from complete_frozen_world import read
from joined_material import member
from all_soft_release import FREQ,MODES
from open_orbit_green import OrbitFields

ctx.prec=160
Z=arb(0);O=arb(1);I=acb(0,1)
def exact(v):
    if isinstance(v,(arb,acb)):return v
    if isinstance(v,(int,np.integer)):return arb(int(v))
    a,b=float(v).as_integer_ratio();return arb(a)/b

def hull(a,b):return a.union(b)
def pad(x,err):return x+hull(-abs(err).upper(),abs(err).upper())
def positive(x):
    if x>=0:return x
    if x<=0:return Z
    return hull(Z,x.upper())
def clip(x):
    if x>=1:return O
    if x<=0:return Z
    return hull(max(Z,x.lower()),min(O,x.upper()))
def sign(x):
    if x>0:return 1
    if x<0:return -1
    if x==0:return 0
    raise ValueError('undetermined sign of a sampled component')

def natpow(x,n):
    result=O
    for j in range(n):result*=x
    return result

def finite(x,where):
    if not x.is_finite():raise ArithmeticError((where,str(x)))
    return x

def exp_series(b):
    y=[b[0].exp()]
    for j in range(1,len(b)):
        y.append(sum((k*b[k]*y[j-k] for k in range(1,j+1)),0*y[0])/j)
    return y

def quotient(a,b):
    out=[]
    for j in range(len(a)):
        out.append((a[j]-sum((b[k]*out[j-k] for k in range(1,j+1)),Z))/b[0])
    return out

def integral_coeff(a,h):
    return sum((q*h**(j+1)/(j+1) for j,q in enumerate(a)),0*a[0])

class Nominal:
    def __init__(self):
        self.P=2*(arb.pi()-arb(31)/5/300-arb(3)/25*(1+O/300)+arb(31)/5+arb(6)/25)
        self.quarter=self.P/4
        self.half=self.quarter-arb(161)/50
        self.poly=[Z for _ in range(14)];self.poly[1]=O
        for j in range(7):
            self.poly[2*j+1]+=-arb(2)/25*math.comb(6,j)*(-1)**j/self.half**(2*j)
        self.N=128;self.m=10;self.pref=[acb(0)]
        for i in range(self.N):
            a=self.half*i/self.N;b=self.half*(i+1)/self.N
            self.pref.append(finite(self.pref[-1]+self.strong_integral(a,b),('strong Taylor',i)))
        print('ENCLOSED_STRONG_ARC',self.pref[-1],flush=True)
        xi,th=self.transition(self.pref[-1],self.half)
        finite(xi,'final transition position');finite(th,'final transition angle')
        length=self.quarter-self.half-arb(3)/25
        xi+=300*((I*(th+length/300)).exp()-(I*th).exp())
        self.A=-xi.real

    def theta_coeff(self,a,L):
        return [sum((self.poly[k]*math.comb(k,j)*natpow(a,k-j) for k in range(j,len(self.poly))),Z) for j in range(L+1)]
    def strong_integral(self,a,b):
        h=b-a;B=hull(a.lower(),b.upper());m=self.m
        c=exp_series([I*x for x in self.theta_coeff(a,m-1)])
        R=exp_series([I*x for x in self.theta_coeff(B,m)])[m]
        return I*(integral_coeff(c,h)+h**(m+1)*R/(m+1))

    def logistic(self,x,m,mirror):
        if mirror:
            coeff=self.logistic(1-x,m,False)
            return [1-coeff[0]]+[(-1)**(j+1)*c for j,c in enumerate(coeff[1:],1)]
        left=1/x;right=1/(1-x)
        b=[natpow(right,j+1)-(-1)**j*natpow(left,j+1) for j in range(m+1)]
        z=exp_series(b)
        return quotient(z,[1+z[0]]+z[1:])

    def transition(self,pos,th):
        delta=arb(3)/25;low=O/64;hi=1-low
        cutoff=(1/(1-low)-1/low).exp()
        def tail(pos,theta,length,k):
            dz=((I*(theta+k*length)).exp()-(I*theta).exp())/k
            er=length*cutoff
            zz=pos+dz
            return acb(pad(zz.real,length*er),pad(zz.imag,length*er)),pad(theta+k*length,er)
        pos,th=tail(pos,th,delta*low,O)
        pieces=256;m=self.m
        for i in range(pieces):
            a=low+(hi-low)*i/pieces;b=low+(hi-low)*(i+1)/pieces;h=b-a;box=hull(a.lower(),b.upper())
            def K(x):
                z=self.logistic(x,m,i>=pieces//2)
                return [delta*(1-(1-O/300)*z[0])]+[-delta*(1-O/300)*c for c in z[1:]]
            ka=K(a);kb=K(box)
            def phase(theta,kk):
                return [I*theta]+[I*kk[j-1]/j for j in range(1,m+1)]
            e=exp_series(phase(th,ka))[:m]
            bound=finite(exp_series(phase(hull(th.lower(),(th+h*delta).upper()),kb))[m],("transition exp remainder",i,th,kb[m],box))
            pos+=delta*I*(integral_coeff(e,h)+h**(m+1)*bound/(m+1))
            th+=integral_coeff(ka[:m],h)+h**(m+1)*kb[m]/(m+1)
            finite(th,("transition angle",i,ka[0],kb[0],kb[m]));finite(pos,("transition position",i,bound))
        return tail(pos,th,delta*low,O/300)

    def curve(self,s):
        n=int(math.floor(float(s)/float(self.quarter)))%4
        local=s-n*self.quarter
        if n%2:local=self.quarter-local
        if not local>=0 or not local<self.half:raise ValueError('this witness requests only strong-sector material')
        i=min(self.N-1,int(float(local/self.half)*self.N))
        if not local>=self.half*i/self.N or not local<=self.half*(i+1)/self.N:raise ArithmeticError('strong integration reference cell')
        zz=self.pref[i]+self.strong_integral(self.half*i/self.N,local)
        theta=self.theta_coeff(local,0)[0]
        sx=1 if n in (0,3) else -1;sz=1 if n<2 else -1
        return acb(sx*(self.A+zz.real),sz*zz.imag),acb(sx*theta.cos(),sz*theta.sin())

def bern(c,x):
    n=len(c)-1
    return sum((math.comb(n,j)*z*x**j*(1-x)**(n-j) for j,z in enumerate(c)),Z)

def support(n,k,polys):
    x,z=n.real,n.imag;eta=exact(.35)
    def ellipse(v):
        h=((v*x)**2+z*z).sqrt();return h,acb(v*v*x,z)/h
    if k<=3:
        h,e=ellipse(eta);t=[exact(.85),exact(-.85),Z,-O][k]
        if t>=0:
            hh,ee=ellipse(exact(.03));q=(eta-exact(.03))/exact(.97)
            hh=q+(1-q)*hh;ee=q*n+(1-q)*ee
        else:
            hh=((eta*x)**4+z**4).sqrt().sqrt();ee=acb(eta**4*x**3,z**3)/hh**3
        return h*(1-abs(t))+abs(t)*hh,e*(1-abs(t))+abs(t)*ee
    if k>=7:
        c=polys[k-7];u=z*z;h=bern(c,u);hp=bern([(len(c)-1)*(b-a) for a,b in zip(c,c[1:])],u)
        return h,n*(h+I*2*x*z*hp)
    power=(3,8,20)[k-4];gamma=(1-eta**2)/eta**(2*power);a,b=abs(x),abs(z)
    if not (a>0 and b>0):raise ValueError('implicit sample must be off both mirror axes')
    lo=Z;hi=eta
    for _ in range(110):
        mid=(lo+hi)/2;Q=mid+power*gamma*mid**(2*power-1)
        test=a*a*(1-mid*mid-gamma*mid**(2*power))-b*b*Q*Q
        if test>0:lo=mid
        elif test<0:hi=mid
        else:break
    hX=hull(lo.lower(),hi.upper());hZ=b*(hX+power*gamma*hX**(2*power-1))/a
    ee=acb(sign(x)*hX,sign(z)*hZ);return ee.real*x+ee.imag*z,ee

def smooth(x):
    z=clip(x);return z**3*(10-15*z+6*z*z)
def pint(x):
    u=clip(x);return exact(2.5)*u**4-3*u**5+u**6+positive(x-1)
def expan(q):
    window=exact(.04);B=exact(.530);d=positive(q);u=clip(d/window);tail=positive(d-window)
    return B*(window**2*(u**5/2-u**6/2+u**7/7)+window*tail/2+tail**2/2),B*window*pint(d/window)
def coefficient_law(q,j):
    a,b=exact(.18),exact(1.96)
    if q<a or q>b:return Z,Z
    if not q>a or not q<b:raise ValueError('signed-law boundary interval requires explicit splitting')
    t=(q-a)/(b-a);k=j+4;l=9-j;factor=256*math.comb(5,j)
    return factor*t**k*(1-t)**l,factor*(k*t**(k-1)*(1-t)**l-l*t**k*(1-t)**(l-1))/(b-a)

class World:
    def __init__(self,base,maps,spec):
        self.g=Nominal();self.L=exact(float(base['L']));self.mix=base['mixture'];self.C=base['previous_C']
        self.delta=base['axis_change'];self.polys=[[exact(v) for v in row] for row in base['polynomial_supports']]
        self.fourier=[[(int(ax),i,j,k,exact(c)) for (ax,i,j,k),c in zip(MODES,spec[f'fourier_{p:02d}']) if c] for p in range(7)]
        self.orbits=[]
        for bank,coef in maps:
            rr=[]
            for radius,ax,cc,orbit in zip(bank.radii,bank.components,coef,bank.orbits):
                if cc:
                    rr.extend(([exact(v) for v in center],exact(radius),int(ax),exact(cc)*exact(sg)) for center,sg in orbit)
            self.orbits.append(rr)

    def point(self,ss,tt):
        s,t=exact(ss),exact(tt)
        z,n=self.g.curve(s);H=exact(1.081);R=exact(.940);D=exact(.98);b=exact(.04);L=self.L
        a=1-b*pint(t/b)/D;ad=-smooth(t/b)/D
        aa=1-(1-a)**3;ap=3*(1-a)**2*ad
        q=L*b*(pint(1/b)-pint((1-t)/b))/D;yp=L*smooth((1-t)/b)/D
        y=H+q;core=z-R*n;hc=(core*n.conjugate()).real
        center=aa*core;slope=Z
        bas=[expan(q-exact(h)*L) for h in (0.,.13,.26,.42,.54,.68,.82,.93)]+[(Z,Z)]
        for k in range(self.mix.shape[1]):
            col=self.mix[:,k]
            if not np.any(col>0):continue
            h,e=support(n,k,self.polys)
            w=sum((exact(v)*(bas[j][0]-bas[j+1][0]) for j,v in enumerate(col) if v>0),Z)
            wp=sum((exact(v)*(bas[j][1]-bas[j+1][1]) for j,v in enumerate(col) if v>0),Z)
            center+=w*e;slope+=wp*h
        hE,eE=support(n,2,self.polys);ex=positive(q-exact(.04))
        center+=ex**4/50*eE;slope+=4*ex**3/50*hE
        if q>exact(.18) and q<exact(1.96):
            bs=[coefficient_law(q,j) for j in range(6)]
            u=n.imag*n.imag;y0=1-2*u
            T=[O,y0];Tp=[Z,-2*O]
            for j in range(2,4):
                T.append(2*y0*T[-1]-T[-2]);Tp.append(-4*T[-2]+2*y0*Tp[-1]-Tp[-2])
            items=[]
            for j in range(4):
                h=4*u*(1-u)*T[j];hp=4*((1-2*u)*T[j]+u*(1-u)*Tp[j])
                items.append((self.C[:,j],h,n*(h+I*2*n.real*n.imag*hp)))
            items.extend([(self.delta[0],hc,core),(self.delta[1],hE,eE)])
            for coef,h,e in items:
                center+=sum((v*exact(c) for (v,w),c in zip(bs,coef)),Z)*e
                slope+=sum((w*exact(c) for (v,w),c in zip(bs,coef)),Z)*h
        elif not(q<exact(.18) or q>exact(1.96)):
            raise ValueError('undecided signed-law branch')
        nh=yp*n;nv=-ap*hc-yp*slope;size=(nh.real**2+nh.imag**2+nv**2).sqrt()
        zz=center+R*nh/size
        X=[zz.real,y+R*nv/size+exact(.03),zz.imag]
        def unit_gate():
            if not abs(X[1])>H+exact(.6) or not X[0]*X[0]+X[2]*X[2]>exact(.8)**2:
                raise ValueError('witness leaves the certified unit ambient gate')
        for f in self.fourier:
            unit_gate()
            cs=[];sn=[]
            for x in X:
                cs.append([(exact(FREQ)*j*x).cos() for j in range(8)])
                sn.append([(exact(FREQ)*j*x).sin() for j in range(8)])
            Dv=[Z,Z,Z]
            for ax,i,j,k,c in f:
                Dv[ax]+=c*(sn if ax==0 else cs)[0][i]*(sn if ax==1 else cs)[1][j]*(sn if ax==2 else cs)[2][k]
            X=[x+y for x,y in zip(X,Dv)]
        for step in self.orbits:
            unit_gate();dv=[Z,Z,Z]
            for center,rad,axis,c in step:
                v=positive(1-sum(((x-z)**2 for x,z in zip(X,center)),Z)/rad**2)
                dv[axis]+=c*v**6
            X=[x+y for x,y in zip(X,dv)]
        return X

def sub(p,q):return [x-y for x,y in zip(p,q)]
def dot(p,q):return sum((x*y for x,y in zip(p,q)),Z)
def cross(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def decimal_endpoint(x,upper,n=12):
    den=10**n
    k=math.ceil(float(x.upper())*den)+1 if upper else math.floor(float(x.lower())*den)-1
    z=arb(k)/den
    if upper and not z>=x:raise ArithmeticError('upper decimal export')
    if not upper and not z<=x:raise ArithmeticError('lower decimal export')
    return int(k)
def box(P):return [[decimal_endpoint(x,False,15),decimal_endpoint(x,True,15)] for x in P]
def radius(P,feet):
    a=[]
    for Q in feet:
        b=sub(Q,P);lensq=dot(b,b)
        if not lensq>0:raise ArithmeticError('coincident or unresolved witness')
        a.append([v/lensq for v in b])
    m0=[(v+w)/2 for v,w in zip(a[0],a[1])]
    m1=[(v-w)/2 for v,w in zip(a[0],a[1])]
    m2=[(v-w)/2 for v,w in zip(a[2],a[3])]
    inv=[cross(m1,m2),cross(m2,m0),cross(m0,m1)];det=dot(m0,inv[0])
    if not (det>0 or det<0):raise ArithmeticError('unresolved reciprocal chord determinant')
    bounds=[]
    for e in itertools.product((-1,1),repeat=3):
        x=[sum((e[j]*inv[j][i] for j in range(3)),Z)/det for i in range(3)]
        bounds.append(decimal_endpoint(dot(x,x).sqrt()/2,True))
    return max(bounds)

def choose_feet(center,W,h):
    from scipy.linalg import eigh
    E=W[1:3];g=E@E.T;n=np.cross(*E);n/=np.linalg.norm(n);l,m,k=W[3:]@n
    ev,vec=eigh([[l,m],[m,k]],g);feet=[]
    for j in np.argsort(-abs(ev)):
        v=vec[:,j];acc=v[0]**2*W[3]+2*v[0]*v[1]*W[4]+v[1]**2*W[5]
        correction=.5*h*h*np.linalg.solve(g,E@acc)
        feet.extend((center+h*v-correction,center-h*v-correction))
    return np.asarray(feet)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    with np.load(member(root,cfg['parent_member'])) as f:base={key:f[key] for key in f.files}
    maps=[]
    for i in range(7,15):
        k='orbit_%02d_'%i
        maps.append((OrbitFields(base[k+'centers'],base[k+'radii'],base[k+'components']),base[k+'c']))
    for j in range(1,5):
        q=read(root,cfg['end_archive'],f'accepted-single-model-three-screen-step-{j:02d}.npz')
        maps.append((OrbitFields(q['centers'],q['radii'],q['components']),q['c']))
    ws=World(base,maps,base)
    print('DIRECTED_NOMINAL_STRONG_X_HALF_AXIS',box([ws.g.A]),float(ws.g.P),len(maps),flush=True)
    foci=read(root,cfg['extrema_archive'],'refined-interior-side-world-and-normal-contacts-of-the-current-physical-sphere.npz')
    orig=json.loads(member(root/str(cfg['stress_archive']),'eighteenth-position-only-reciprocal-chord-foot-windows.json').read_text())
    report=dict(position_coordinate_scale=10**15,decimal_bound_scale=10**12,
                input_d=float(foci['d']),control_orbit_count=len(maps),radius_upper_witness=[],diameter_lower_witness=[])
    fname=out/'eighteenth-directed-position-only-four-neighbour-and-antipode-witnesses.json'
    def save():fname.write_text(json.dumps(report,indent=2))
    def save_d(st,p,label):
        X=ws.point(*st);diff=max(abs(float(xx)-yy) for xx,yy in zip(X,p))
        if diff>3e-9:raise ArithmeticError(('world comparison at diameter foot',diff,st,box(X),p))
        D=decimal_endpoint(2*dot(X,X).sqrt(),False)
        report['diameter_lower_witness'].append(dict(label=label,material=list(map(float,st)),X=box(X),D_lower=D,
                                                       comparison_only=diff));save()
        print('TRUE_EIGHTEENTH_ANTIPODAL_DIAMETER_LOWER',label,D,st,diff,flush=True)
    def save_r(st,p,ft,label,ref=None):
        X=ws.point(*st);diff=max(abs(float(xx)-yy) for xx,yy in zip(X,p))
        Y=[ws.point(*t) for t in ft]
        if ref is not None:diff=max(diff,max(abs(float(xx)-yy) for y,yy0 in zip(Y,ref) for xx,yy in zip(y,yy0)))
        if diff>3e-9:raise ArithmeticError(('physical position comparison',diff,st,box(X),p))
        R=radius(X,Y)
        rec=dict(label=label,center=list(map(float,st)),feet=np.asarray(ft).tolist(),world=box(X),world_feet=list(map(box,Y)),
                 reach_upper=R,comparison_only=diff)
        report['radius_upper_witness'].append(rec);save()
        print('TRUE_EIGHTEENTH_FOUR_CHORD_REACH_UPPER',label,R,st,diff,flush=True)
    def strong(st):
        s=exact(st[0]);q=ws.g.quarter;n=math.floor(float(s/q));u=s-n*q
        if n%2:u=q-u
        return bool(u>exact(.01) and u<ws.g.half-exact(.01))
    def chosen(kind,n):
        ids=np.flatnonzero(foci['kind']==kind)
        candidates=sorted(ids,key=lambda i:-foci['attained'][i])
        return [i for i in candidates if strong(foci['st'][i])][:n]
    for i in chosen(1,3):save_d(foci['st'][i],foci['W6'][i,0],f'diameter-{i}')
    if not report['diameter_lower_witness']:
        # This printed candidate originally used a material angle in radians, as distinct from s.
        st=[float(ws.g.P)*.1558312224677324/(2*np.pi),.6607142857142856]
        save_d(st,[3.19979410366,3.24305288059,.89418917217],'archived diameter')
    for j,z in enumerate(sorted((z for z in orig if z['kind']=='side' and strong(z['center'])),
                                  key=lambda zz:zz['approx_shape_radius'])[:2]):
        for rr in z['four']:
            if rr['h'] in (.002,.001):
                save_r(z['center'],z['P'],rr['material'],f'original-{j}-{rr["h"]}',rr['positions'])
    for i in chosen(0,3):
        st=foci['st'][i];W=foci['W6'][i]
        for h in (.004,.002,.001):
            save_r(st,W[0],choose_feet(st,W,h),f'offgrid-{i}-{h}')
    if not report['radius_upper_witness']:raise ArithmeticError('no registered independent reach bound')
    r=min(k['reach_upper'] for k in report['radius_upper_witness'])
    d=max(k['D_lower'] for k in report['diameter_lower_witness'])
    report.update(D_lower_times_1e12=d,r_upper_times_1e12=r,necessary_window_times_1e12=[d,10*r],
                  strictly_empty=bool(d>10*r),sufficient_tube_established=False)
    save();print('DIRECTED_FOUR_POSITION_REACH_AND_TWO_POSITION_DIAMETER',d,r,10*r-d,flush=True)

if __name__=='__main__':main()
