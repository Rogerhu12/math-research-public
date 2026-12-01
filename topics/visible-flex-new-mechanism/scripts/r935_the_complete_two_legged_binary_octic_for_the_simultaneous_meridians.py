"""Two material-conjugate physical legs for one selected double-mode octic and two independently movable Cartesian ends."""
from fractions import Fraction as Q
from math import atan2,comb,isqrt,pi
import numpy as np
from numpy.polynomial import Chebyshev
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import Chart,jd,unary,labels
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import (
    Body as FourierBody,I,F,basis,box,prange,true_diameter,ceiling_sqrt,SCALE,squared_lower)


def real_modes(model,x):
    a,b,d=(float(model[k]) for k in ('a','b','d'))
    t=Chebyshev([0.,1.]);one=Chebyshev([1.]);S=one-t*t
    U=b+(1-b)*t*t+a*t*t*S+d*t*t*S*(2*t*t-1)
    out=[[],[],[]]
    for k,weight in ((3,1.),(13,x)):
        A=Chebyshev(model['modes'][str(k)])
        H=(k-1)/(2*k)*A;L=(k+1)/(2*k)*S*A
        for i,sign in ((0,1),(1,-1)):
            out[i].append([k+1,i,(weight*H).coef.tolist()])
            out[i].append([k-1,i,(sign*weight*L).coef.tolist()])
        def height(z):
            r=np.sqrt(U(z));rp=U.deriv()(z)/(2*r)
            return weight*(k*(k+1)*z*r*A(z)-(1-z*z)*(r*A.deriv()(z)+(k*k-1)*rp*A(z)))/(k*k)
        h=Chebyshev.interpolate(height,model['radial_degree'])
        out[2].append([k,0,h.coef.tolist()])
    return out


def add_fields(receipt,x,q):
    fields=[[],[],[]]
    rows={(v['record']['tensor'],v['record']['interaction']):v['record']['spatial_polar_coefficients']
          for v in receipt['events'] if v['action']=='quartic interaction'}
    component_status={}
    for j in (0,1,2):
        # A partial second field is an allowed candidate with its true measured second-order strain.
        for name,gain in (('mean',x**j),('traceless',q*x**j)):
            if (name,j) not in rows:continue
            component_status[name+str(j)]=True
            for i,row in enumerate(rows[name,j]):
                for k,tr,p in row:fields[i].append([k,tr,(np.array(p)*gain).tolist()])
    return fields,component_status


def polar(signals,jets):
    x,y,z=jets;one=np.zeros_like(z);one[:,0]=1
    count=max((k for row in signals for k,_,_ in row),default=0)
    powers=[one+0j]
    for _ in range(count):powers.append(jd(powers[-1],x+1j*y))
    comp=[]
    for row in signals:
        val=np.zeros_like(z)
        for k,t,p in row:
            f=Chebyshev(p);z0=z[:,0]
            R=unary(z,f(z0),f.deriv()(z0),f.deriv(2)(z0))
            val+=jd(R,powers[k].imag if t else powers[k].real)
        comp.append(val)
    return np.stack(comp,axis=-1)


class Geometry:
    def __init__(self,m,signals,second,axis,modes):
        self.model=m;self.V=signals;self.W=second;self.axis=np.asarray(axis,float);self.modes=modes
    def chart(self,n,w,side):
        c=Chart(dict(b=1.,A=[1.]),n,w,self.modes)
        u=np.eye(3)[np.argmin(abs(n),axis=1)];u-=n*(u*n).sum(axis=1)[:,None]
        u/=np.linalg.norm(u,axis=1)[:,None]
        x,y,z=np.stack((n,u,np.cross(n,u),-n,np.zeros_like(n),-n),axis=1).transpose(2,0,1)
        zz=jd(z,z);one=np.zeros_like(z);one[:,0]=1
        b,d,a=(self.model[k] for k in ('b','d','a'))
        U=b*one+(1-b)*zz+jd(zz,one-zz)*a+d*jd(jd(zz,one-zz),2*zz-one)
        rv=np.sqrt(U[:,0]);root=unary(U,rv,.5/rv,-.25/rv**3)
        c.X=np.stack((jd(root,x),jd(root,y),z),axis=-1)*self.axis
        c.L=np.linalg.inv(np.linalg.cholesky(c.X[:,1:3]@c.X[:,1:3].swapaxes(1,2)))
        c.V=polar(self.V,(x,y,z))/self.axis
        W=polar(self.W,(x,y,z))/self.axis
        p=np.concatenate((c.P,W),axis=-1);zero=np.zeros_like(p)
        c.P=np.concatenate((p,zero) if side==0 else (zero,p),axis=-1)
        c.dim=1+3*c.P.shape[2]
        return c
    def grid(self,rule):
        n,w=labels(*rule);R=np.diag([-1.,-1.,1.])
        return self.chart(n,w,0),self.chart(n@R,w,1),R


def addrow(d,key,p,mult):
    if not mult:return
    p=[F(c)*mult for c in p];old=d.setdefault(key,[])
    if len(old)<len(p):old.extend([Q(0)]*(len(p)-len(old)))
    for j,c in enumerate(p):old[j]+=c


def cheb_range(coeff,l,r):
    # T_j' on [-1,1] is bounded by j². The independent sup bound is helpful near the polar cells.
    m=(l+r)/2;t0,t1=Q(1),m;val=Q(0);slope=Q(0);rad=Q(0)
    for i,c in enumerate(coeff):
        if i==0:v=t0
        elif i==1:v=t1
        else:t0,t1=t1,2*m*t1-t0;v=t1
        val+=c*v;rad+=abs(c);slope+=i*i*abs(c)
    h=(r-l)*slope/2
    return box(max(-rad,val-h),min(rad,val+h))


class End(FourierBody):
    def __init__(self,geometry,powers,side):
        self.ax=list(map(F,geometry.axis));b,d,a=(F(geometry.model[k]) for k in ('b','d','a'))
        self.U=[b,0,1-b+a-d,0,-a+3*d,0,-2*d]
        self.rad={};q=[sum(F(c) for c in col) for col in zip(*powers)]
        width=len(geometry.modes)+3;start=1+side*3*width;v=q[0]
        for i,row in enumerate(geometry.V):
            for k,t,p in row:addrow(self.rad,(i,k,t),p,v/self.ax[i])
        for j,(k,t,index) in enumerate(geometry.modes):
            # The chart uses Legendre in z, and the two polynomial bases describe one actual scalar.
            leg=basis(k+1,'L')[k]
            cheb=[Q(0)]*(k+1)
            for power,c in enumerate(leg):
                for j1 in range(power//2+1):
                    n=power-2*j1
                    cheb[n]+=c*Q(comb(power,j1)*(2 if n else 1),1<<power)
            for axis in range(3):
                key=(axis,t,index);coef=self.rad.setdefault(key,[])
                if len(coef)<len(cheb):coef.extend([Q(0)]*(len(cheb)-len(coef)))
                for h,value in enumerate(cheb):coef[h]+=q[start+3*j+axis]*value
        for comp,row in enumerate(geometry.W):
            for axis in range(3):
                gain=q[start+3*(len(geometry.modes)+comp)+axis]/self.ax[comp]
                for k,t,p in row:addrow(self.rad,(axis,k,t),p,gain)
        self.maxk=max([1]+[k for _,k,_ in self.rad])
    def radial(self,l,r):
        U=prange(self.U,l,r);R=U.sqrt();z=I(l,r);s=(1-z.sq()).sqrt()
        sp=[I(1)]
        for k in range(self.maxk):sp.append(sp[-1]*s)
        out=[(axis,k,t,cheb_range(p,l,r)*sp[k]) for (axis,k,t),p in self.rad.items()]
        out.extend([(0,1,0,R*s*self.ax[0]),(1,1,1,R*s*self.ax[1]),(2,0,0,z*self.ax[2])]);return out


def directed(geom,powers,C,reg,cfg,terminal_pair):
    A=End(geom,powers,0);B=End(geom,powers,1)
    D,ids=true_diameter(A,*cfg['diameter_cells']);out=[]
    for component in reg['components']:
        w=list(map(F,component['weights']));w=[q/sum(w) for q in w];x=[];y=[];er=Q(0);tags=[]
        for i in component['indices']:
            n=C.labels[i];z=max(Q(-1),min(Q(1),F(n[2])));p=Q(round(atan2(n[1],n[0])*2**30/(2*pi)),2**30)
            xx=A.point(z,p);yy=B.point(z,p-Q(1,2));tags.append([str(z),str(p)])
            for a,t in ((x,xx),(y,yy)):a.append([(i.a+i.b)/2 for i in t])
            er=max(er,sum(ceiling_sqrt(sum(((i.b-i.a)/2)**2 for i in t)) for t in (xx,yy)))
        vv=squared_lower(x,y,w,component['parity']);val=Q(isqrt(vv.numerator*SCALE**2//vv.denominator),SCALE)
        out.append(dict(parity=component['parity'],lower=str(max(Q(0),val-er)),error=str(er),weights=list(map(str,w)),tags=tags))
    endpoints=[]
    for i in terminal_pair:
        n=C.labels[i];z=max(Q(-1),min(Q(1),F(n[2])));p=Q(round(atan2(n[1],n[0])*2**30/(2*pi)),2**30)
        endpoints.append(B.point(z,p-Q(1,2)))
    sq=Q(0)
    for u,v in zip(*endpoints):
        delta=u-v;gap=max(Q(0),delta.a,-delta.b);sq+=gap*gap
    lower=Q(isqrt(sq.numerator*SCALE*SCALE//sq.denominator),SCALE)
    return dict(diameter_upper=str(D),active_cells=ids,two_handed_material=out,
                lower_ratio=str(min(Q(v['lower']) for v in out)/D),unlabelled_terminal_diameter_lower=str(lower),
                image_gap=str(max(Q(0),(lower-D)/2)))
