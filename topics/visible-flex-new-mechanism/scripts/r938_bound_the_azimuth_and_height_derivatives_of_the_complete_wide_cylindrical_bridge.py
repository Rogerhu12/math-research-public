"""Arb bounds for the exact Fourier-port control functions and inner dyadic Fourier rows."""
import math
from fractions import Fraction as F
import numpy as np
from flint import arb, ctx


def q(x):
    f=x if isinstance(x,F) else F.from_float(float(x))
    return arb(int(f.numerator))/int(f.denominator)


def band(a,b):
    # The endpoints are arbitrary Arb balls. union takes their convex hull.
    return a.union(b)


def below(x):return math.nextafter(float(x.lower()),-math.inf)
def above(x):return math.nextafter(float(x.upper()),math.inf)


class Angular:
    def __init__(self,n,keep):
        self.n=n;self.keep=keep;self.step=arb.pi()/(2*n)
        self.cos=[(i*self.step).cos() for i in range(4*n)]
    def intervals(self,c,j):
        real=np.iscomplexobj(c)
        co=[(q(v.real),q(v.imag)) if real else (q(v),arb(0)) for v in c]
        power=[(arb(0),k**j) if j%4==1 else (-k**j,arb(0)) if j%4==2 else
               (arb(0),-k**j) if j%4==3 else (k**j,arb(0)) for k in range(len(c))]
        vals=[];tail=arb(0);curv=arb(0)
        for k,((a,b),(x,y)) in enumerate(zip(co,power,strict=True)):
            if not c[k]:continue
            rr=a*x-b*y;ii=a*y+b*x
            if k>self.keep:tail+=abs(rr)+abs(ii)
            else:vals.append((k,rr,ii))
            curv+=(abs(rr)+abs(ii))*k*k
        error=tail+curv*self.step**2/8
        fixed=[]
        for i in range(self.n+1):
            z=arb(0)
            for k,rr,ii in vals:
                t=(i*k)%(4*self.n)
                if rr!=0:z+=rr*self.cos[t]
                if ii!=0:z-=ii*self.cos[(self.n-t)%(4*self.n)]
            fixed.append(z)
        rem=band(-error,error)
        return [band(a,b)+rem for a,b in zip(fixed[:-1],fixed[1:],strict=True)]


def product(z,y):return (z[0]*y[0]-z[1]*y[1],z[0]*y[1]+z[1]*y[0])
def div(z,y):
    h=y[0]**2+y[1]**2
    if not h>0:raise ValueError('Hard horizontal radius unresolved')
    return ((z[0]*y[0]+z[1]*y[1])/h,(z[1]*y[0]-z[0]*y[1])/h)
def sub(z,y):return (z[0]-y[0],z[1]-y[1])


def hard_boxes(port,A,R,lam):
    ids=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2),(2,1))
    arr=[[A.intervals(port.spec[i,:,axis],j) for axis in range(3)] for i,j in ids]
    out=[]
    for ix in range(A.n):
        w=[[k[ix] for k in block] for block in arr]
        x,t,u,tt,tu,uu,ttu=w
        h=x[0]**2+x[1]**2
        if not h>0:raise ValueError('A hard orbit reaches zero radius in an interval cell')
        if not R**2-h-x[2]**2>0:raise ValueError('Increase the hard angular enclosure resolution at the ball boundary')
        s,v=div(t,x),div(u,x)
        a=sub(div(tt,x),product(s,s));b=sub(div(tu,x),product(s,v));c=sub(div(uu,x),product(v,v))
        e=sub(sub(div(ttu,x),product(div(tt,x),v)),product((2*s[0],2*s[1]),b))
        p_s,p_u,p_ss,p_su,p_uu=s[1],v[1],a[1],b[1],c[1]
        if not p_u>0:raise ValueError('A hard azimuth derivative is not enclosed above zero')
        d=-p_s/p_u;d2=-(p_ss+2*p_su*d+p_uu*d*d)/p_u
        power=(-lam*h.log()/2).exp();ds=s[0]+v[0]*d
        dss=a[0]+2*b[0]*d+c[0]*d*d+v[0]*d2
        z=x[2];zs=t[2]+u[2]*d;zss=tt[2]+2*tu[2]*d+uu[2]*d*d+u[2]*d2
        eta=z*power
        es=power*(zs-lam*z*ds);ess=power*(zss-2*lam*zs*ds+z*(lam**2*ds**2-lam*dss))
        # The exact graph never uses a logarithm of a nonpositive gap. A lower
        # bound on the distance from log R to the implicit ball wall follows by
        # bounding the derivative of the ball function between these two points.
        gaplow=(R**2-h-z*z)/(2*R**2*max(1.,above(lam)))
        phi=2*(x[1]/(h.sqrt()+x[0])).atan()
        rho=h.log()/2
        gl=below(gaplow)
        if gl<=0:raise ValueError('The hard log-radius gap lower bound is nonpositive')
        dlow=lam*R**2
        M1=abs(eta)*R**(2*lam)/dlow
        M2=((2*R**2+2*lam**2*R**2)*M1*M1+4*lam*abs(eta)*R**(2*lam)*M1+R**(2*lam))/dlow
        k0=(R.log()-rho).log()
        k1=(M1*abs(es)+abs(ds))/q(gl)
        k2=(M2*es**2+M1*abs(ess)+abs(dss))/q(gl)
        out.append((p_u,p_su,e[1],eta,es,ess,phi,gaplow,k0,k1,k2))
    return out


def embedded(c,odd):
    z=np.zeros(2*len(c)-1,complex)
    z[::2]=(-1j if odd else 1.)*c
    return z


def certificate(graph,C,n,keep,cache=None):
    ctx.prec=128;A=Angular(n,keep);m=C.shape[1];L=q(graph.L);R=q(graph.radius);lam=q(graph.lam)
    if cache is None:cache={}
    key=(n,keep)
    if key not in cache:
        try:cache[key]=[hard_boxes(P,A,R,lam) for P in graph.ports]
        except (ValueError,OverflowError) as err:cache[key]=str(err)
    if isinstance(cache[key],str):raise ValueError(cache[key])
    hard=cache[key];angle=[];speed=[];min_hard_gap=math.inf
    t=[q(v) for v in graph.t];eta_rows={};gap_top=-math.inf;height_abs=0.
    for row in range(3,m-3):
        vals=A.intervals(embedded(C[0,row],True),1)
        angle.append(min(below(1+y) for y in vals))
        eta_rows[row]=A.intervals(embedded(C[1,row],False),0)
        gap_top=max(gap_top,max(above(z) for z in A.intervals(embedded(C[2,row],False),0)))
    for i in range(3,m-4):
        # Subtract the two stored dyadic coefficients before rounding. A nodal
        # floating-point subtraction outside Arb would certify a different field.
        pooled=embedded(C[1,i+1]-C[1,i],False)
        error=sum((abs(q(b)-q(a)-q(v)) for a,b,v in zip(C[1,i],C[1,i+1],pooled.real[::2],strict=True)),arb(0))
        den=5/((t[i+6]-t[i+1])*L)
        speed.append(min(below(den*(v-error)) for v in A.intervals(pooled,0)))
    for side,rows in enumerate(hard):
        br=[q(v) for v in graph.br];b=br if side==0 else [1-v for v in br[::-1]]
        a,b=b[1]*L,b[2]*L;sg=1-2*side;extrow=3 if side==0 else m-4
        for phu,psu,pssu,eta,es,ess,phi,hg,k0,k1,k2 in rows:
            height_abs=max(height_abs,above(abs(eta)))
            gap_top=max(gap_top,above(k0+(a+b)*k1/5+a*b*k2/20))
            min_hard_gap=min(min_hard_gap,below(hg))
            phi1=phu+sg*a*psu/5;phi2=phi1+sg*b*psu/5+a*b*pssu/20
            angle.extend([below(phu),below(phi1),below(phi2)])
            speed.extend([below(es),below(es+sg*a*ess/4)])
            E2=eta+sg*(a+b)*es/5+a*b*ess/20
            scaled=phi/A.step
            lo=max(0,min(n-1,math.floor(below(scaled))))
            hi=max(lo,min(n-1,math.floor(above(scaled))))
            v=eta_rows[extrow][lo]
            for z in eta_rows[extrow][lo+1:hi+1]:v=band(v,z)
            i=2 if side==0 else m-4
            speed.append(below(sg*(v-E2)*5/((t[i+6]-t[i+1])*L)))
    return dict(samples_per_quarter=n,retained_modes_for_point_enclosures=keep,
                directed_azimuth_derivative_lower=min(angle),directed_height_speed_lower=min(speed),
                hard_log_radius_gap_lower=min_hard_gap,hard_abs_orbit_height_upper=height_abs,loggap_upper=gap_top,
                passed=bool(min(angle)>0 and min(speed)>0 and min_hard_gap>0))


def perturbation_certificate(graph,C,base,cert):
    """Exact allowances for the change of an interior dyadic control net from one globally checked net."""
    L=F.from_float(graph.L);t=list(map(F.from_float,map(float,graph.t)))
    delta=[[[F.from_float(float(y))-F.from_float(float(x)) for x,y in zip(a,b,strict=True)]
            for a,b in zip(aa,bb,strict=True)] for aa,bb in zip(base,C,strict=True)]
    if any(x for v in delta for row in (v[:3]+v[-3:]) for x in row):
        raise ValueError('Changed a hard control')
    az=max(sum(2*k*abs(z) for k,z in enumerate(row)) for row in delta[0])
    es=max(5*sum(abs(x-y) for x,y in zip(delta[1][i],delta[1][i+1],strict=True))/((t[i+6]-t[i+1])*L)
           for i in range(len(t)-7))
    dz=max(sum(map(abs,row)) for row in delta[2])
    ph=q(cert['directed_azimuth_derivative_lower'])-q(az)
    sp=q(cert['directed_height_speed_lower'])-q(es)
    out=dict(azimuth=below(ph),height_speed=below(sp),passed=bool(ph>0 and sp>0))
    if out['passed']:
        R=q(graph.radius);lam=q(graph.lam);H=q(cert['hard_abs_orbit_height_upper'])
        # r* satisfies r*²+H² r*^(2 lambda) <= R².
        low=min(arb(1).lower(),(R/arb(2).sqrt()).lower(),((R**2/(2*(1+H**2)))**(1/(2*lam))).lower())
        lr=arb(low).log()-(q(cert['loggap_upper'])+q(dz)).exp()
        # Use logs throughout, including when a coarse ceiling makes r_min tiny.
        # sqrt(1+lambda² z²/R_h²) <= (Rball/R_h)*sqrt(1+lambda²).
        area=ph.log()+sp.log()+(2+lam)*lr-R.log()-(1+lam**2).log()/2
        out.update(log_horizontal_radius_lower=str(lr.lower()),log_area_density_lower=str(area.lower()),
                   physical_ball_radius_exact=str(F.from_float(graph.radius)))
    return out
