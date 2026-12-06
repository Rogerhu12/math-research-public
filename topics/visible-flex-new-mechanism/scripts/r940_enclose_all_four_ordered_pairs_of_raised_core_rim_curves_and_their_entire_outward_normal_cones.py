"""All four ordered source/target edge curves, every source cone direction.

A direct directed test of each nonlocal chord is combined with a nonsingular
divided first/second difference for same-edge diagonals. Failed leaves, their
coordinates, field labels and bounds are retained for refinement.
"""
import json
import math
import sys
import time
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
from flint import arb, ctx
from r940_enclose_every_angle_and_both_complete_normal_fans_of_the_actual_raised_radial_core import (
    Wide, ar, finite, root, step, quarter_start, dot, scale, cross, unit, lower, upper,
)


def sqr(x):
    return x**2


def length_sq(v):
    return sum(sqr(x) for x in v)


def bounded(x, a, b):
    return x.max(arb(a)).min(arb(b))


def tri_hull(x, y):
    return x.union(y)


class Edges:
    def __init__(self, config):
        self.cfg = config
        self.q, self.R, r, self.H, self.a, self.rs, self.tau = (
            ar(config[k]) for k in ("q","R","r","H","hole","roll","ramp"))
        self.S = self.R + r
        self.T0 = self.rs + self.R
        self.pi = arb.pi()
        self.j = 2*self.R*self.q/(1+self.q**2)
        self.b = self.q**3/3
        self.ax, self.ay = self.q+self.j, self.q-self.j
        self.nz = (1-self.q**2)/(1+self.q**2)
        self.w0, self.y_start = quarter_start(config)
        self.cos0 = (self.tau/(2*self.rs)).cos()
        self.d0 = arb(0).union((self.tau*self.y_start).upper())
        self.g = self.w0+self.d0+self.rs*(self.cos0-self.y_start)
        self.a_eff = self.a-self.w0+self.rs*self.y_start
        self.outer = self.a-self.w0-self.R*self.y_start
        self.start, self.width, self.height = ar(".55"), ar(".6"), ar(".16")
        self.cells = config["integral_cells"]
        self.step_size = ar(Q(3,5*self.cells))
        self.prefix = [arb(0)]
        for i in range(self.cells):
            l = self.start+i*self.step_size
            rr = l.union(l+self.step_size)
            self.prefix.append(self.prefix[-1]+self.step_size*self.increment(rr))
        self.flat_slope = self.height/root(1-self.height**2)

    def sine(self, rho):
        if rho.upper() <= self.outer.lower():
            return (self.a_eff-rho)/self.T0, -1/self.T0
        if rho.lower() >= self.a.upper():
            return arb(0), arb(0)
        if rho.upper() <= self.a.lower() and rho.lower() >= self.outer.upper():
            return arb(0).union(self.y_start.upper()), (-1/self.T0).union(arb(0))
        y = max(arb(0), self.y_start.upper(), ((self.a_eff-rho.lower())/self.T0).upper())
        return arb(0).union(y), (-1/self.T0).union(arb(0))

    def raised(self, rho):
        y0, dp = self.sine(rho)
        s, ds = step((rho-self.start)/self.width)
        y = y0+self.height*s
        cc2 = 1-sqr(y)
        if not cc2 > 0:
            raise Wide("raised cosine")
        cc = root(cc2)
        fprime = y/cc
        fsecond = (dp+self.height*ds/self.width)/(cc*cc2)
        return y, cc, fprime, fsecond

    def increment(self, x):
        y0, _ = self.sine(x)
        st, _ = step((x-self.start)/self.width)
        d = self.height * st
        y = y0+d
        c0, c1 = root(1-sqr(y0)), root(1-sqr(y))
        # Rationalization of y/sqrt(1-y^2)-y0/sqrt(1-y0^2);
        # positive for the entire integrated range. Avoid subtracting near equals.
        return d*(1 + y0*(y+y0)/(c0*(c0+c1)))/c1

    def primitive_endpoint(self, x):
        if x <= self.start:
            return arb(0)
        end = self.start+self.width
        if x >= end:
            return self.prefix[-1]+(x-end)*self.flat_slope
        z = (x-self.start)/self.step_size
        i = max(0,min(self.cells-1,int(float(z.mid()))))
        l = self.start+i*self.step_size
        # x is an Arb endpoint and l is an interval around an exact rational;
        # a signed residual integral is valid on either side of l.
        rem = (x-l)*self.increment(l.union(x))
        return self.prefix[i]+rem

    def old_height(self, rho):
        if rho.upper() <= self.outer.lower():
            c = root(1-sqr((self.a_eff-rho)/self.T0))
            return 2*self.g-self.d0-self.rs*self.cos0+self.T0*c
        if rho.lower() >= self.a.upper():
            return 2*self.g+self.R
        y = ((self.a_eff-rho.lower())/self.T0).max(self.y_start)
        c = root(1-sqr(y))
        lo = 2*self.g-self.d0-self.rs*self.cos0+self.T0*c
        return lo.union(2*self.g+self.R)

    def floor_z(self, rho):
        # The complete true height is monotone. Evaluate both endpoints.
        def at(x):
            return self.old_height(x)+self.primitive_endpoint(x)
        return at(rho.lower()).union(at(rho.upper()))

    def formula(self, U):
        c, s = U.cos(), U.sin()
        c3,s3=(3*U).cos(),(3*U).sin()
        c2,s2=(2*U).cos(),(2*U).sin()
        P=[self.ax*c-self.b*c3,self.ay*s+self.b*s3]
        V=[-self.ax*s+3*self.b*s3,self.ay*c+3*self.b*c3]
        A=[-self.ax*c+9*self.b*c3,-self.ay*s-9*self.b*s3]
        rho = root(length_sq(P))
        if not rho>ar(".14"):
            raise Wide("radius")
        wall = unit([V[1],-V[0],arb(0)])
        yh,cc,fp,fpp=self.raised(rho)
        rp=dot(P,V)/rho
        fz=self.floor_z(rho)
        hz=self.H+self.q**2*c2-self.R*self.nz
        hd=-2*self.q**2*s2
        nf=[yh*P[0]/rho,yh*P[1]/rho,-cc]
        nt=[-2*self.q*c/(1+self.q**2),2*self.q*s/(1+self.q**2),self.nz]
        frames=[]
        for dz,n0,n1 in ((hd,nt,wall),(fp*rp,wall,nf)):
            tangent=unit(V+[dz])
            ortho=cross(tangent,n0)
            end_sin, end_cos = dot(ortho,n1),dot(n0,n1)
            if not end_sin>0:
                raise Wide("normal wedge")
            frames.append((n0,ortho,n1,end_sin,end_cos))
        return P,V,rho,fp,rp,(hz,fz),frames,(c,s,c2,s2,c3,s3)

    @lru_cache(maxsize=32000)
    def source(self, ix, d):
        l,r=angles(ix,d)
        return self.formula(self.pi/2*ar(l).union(ar(r)))

    def target(self,U):
        c,s=U.cos(),U.sin()
        P=[self.ax*c-self.b*(3*U).cos(),self.ay*s+self.b*(3*U).sin()]
        rho=root(length_sq(P))
        if not rho>ar(".14"):
            raise Wide("target radius")
        return rho,(self.H+self.q**2*(2*U).cos()-self.R*self.nz,self.floor_z(rho))

    @staticmethod
    def sinc(x):
        if max(abs(float(x.lower())),abs(float(x.upper()))) <= .7:
            # Uniform Taylor remainder bound, including x=0.
            val=arb(0)
            for k in range(6,-1,-1):
                val=val*x*x+ar(Q((-1)**k,math.factorial(2*k+1)))
            rad=abs(x)**14/math.factorial(15)
            return val+(-rad).union(rad)
        if x>0 or x<0:
            return x.sin()/x
        return ar(-1).union(ar(1))

    def diff_modes(self,k,h):
        a=k*h
        dcos=-k*k*self.sinc(a/2)**2/2
        if max(abs(float(a.lower())),abs(float(a.upper()))) <= 1.2:
            v=arb(0)
            for j in range(6,-1,-1):
                v=v*a*a+ar(Q((-1)**(j+1),math.factorial(2*j+3)))
            v=a*v
            err=abs(a)**15/math.factorial(17)
            dsin=k*k*(v+(-err).union(err))
        elif (a>0 or a<0):
            dsin=k*k*(a.sin()-a)/(a*a)
        else:
            # Integral second derivative remainder of sin(a) at the origin.
            dsin=ar(Q(-k*k,2)).union(ar(Q(k*k,2)))
        return k*self.sinc(a), dcos, dsin

    @lru_cache(maxsize=20000)
    def differences(self,j,e):
        lo,hi=angles(j,e)
        h=self.pi*(2*ar(lo).union(ar(hi))-1)
        return h,[self.diff_modes(k,h) for k in (1,2,3)]

    @staticmethod
    def delta(c,s,k,h,m):
        v,cc,ss=m
        # Return first and centered-second divided differences of cos, sin.
        return h*cc*c-v*s,h*cc*s+v*c,cc*c-ss*s,cc*s+ss*c

    @staticmethod
    def max_projection(W,frame):
        n0,ortho,n1,sine,cosine=frame
        a,b=dot(W,n0),dot(W,ortho)
        end=dot(W,n1)
        de=-a*sine+b*cosine
        if b<=0 or de>=0:
            return a.max(end)
        return root(sqr(a)+sqr(b))

    def witness(self,k,ix,d,jy,e):
        lu,ru=angles(ix,d);lh,rh=angles(jy,e)
        u=self.pi*ar((lu+ru)/4)
        h=self.pi*(ar(lh+rh)-1)
        t1,t2=divmod(k,2)
        if t1==t2 and lh+rh==1:
            return None
        P,_,_,_,_,Z,fr,_=self.formula(u)
        Qp,_,_,_,_,z2,_,_=self.formula(u+h)
        W=[q-p for p,q in zip(P,Qp)]+[z2[t2]-Z[t1]]
        n0,_,n1,_,_=fr[t1]
        for step_id in range(17):
            lam=ar(Q(step_id,16))
            n=unit([(1-lam)*x+lam*y for x,y in zip(n0,n1)])
            defect=length_sq(W)-2*self.S*dot(W,n)
            if finite(defect) and defect<0:
                return dict(k=k,normalized_source=str((lu+ru)/2),normalized_shift=str((lh+rh)/2),
                            normal_weight=str(Q(step_id,16)),rigorous_defect_upper=upper(defect))
        return None

    def compute(self,k, ix,d, jy,e):
        t1,t2=divmod(k,2)
        lo,hi=angles(ix,d)
        U=self.pi/2*ar(lo).union(ar(hi))
        P,V,rho,fp,rp,Z,frames,trig=self.source(ix,d)
        h,modes=self.differences(jy,e)
        c,s,c2,s2,c3,s3=trig
        V1=self.delta(c,s,1,h,modes[0])
        V2=self.delta(c2,s2,2,h,modes[1])
        V3=self.delta(c3,s3,3,h,modes[2])
        DP=[self.ax*V1[0]-self.b*V3[0],self.ay*V1[1]+self.b*V3[1]]
        EP=[self.ax*V1[2]-self.b*V3[2],self.ay*V1[3]+self.b*V3[3]]
        r2,z2=self.target(U+h)
        plane_squared=length_sq(DP)
        if t1==t2:
            # At same height, avoid a fictitious 0/0. For f(rho), use
            # |P2|^2-|P1|^2 = 2P1.dP+|dP|^2 before differentiating twice.
            if t1==0:
                vz=self.q**2*V2[0]
                ez=self.q**2*V2[2]
            else:
                dv=(2*dot(P,DP)+h*plane_squared)/(rho+r2)
                er=(2*dot(P,EP)+plane_squared-rp*dv)/(rho+r2)
                span=rho.union(r2)
                _,_,df,ddf=self.raised(span)
                vz=df*dv
                ez=fp*er+ddf*sqr(dv)/2
            bound=plane_squared+sqr(vz)-2*self.S*self.max_projection(EP+[ez],frames[t1])
            # Bound strict inequalities on the same-edge diagonal by their
            # continuous divided extensions.
            if not finite(bound):
                raise Wide("divided bound")
            if bound>0:
                return lower(bound),"divided"
        W=[h*x for x in DP]+[z2[t2]-Z[t1]]
        raw=length_sq(W)-2*self.S*self.max_projection(W,frames[t1])
        if not finite(raw):
            raise Wide("raw bound")
        return lower(raw),"ordinary"


def angles(i,k):
    den=1<<k
    return Q(i,den),Q(i+1,den)


def main(cfg,out):
    ctx.prec=cfg["precision"]
    obj=Edges(cfg)
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    start=time.monotonic()
    d0=cfg["initial_depth"]
    queues=[[(k,i,d0,j,d0) for i in range(1<<d0) for j in range(1<<d0)] for k in range(4)]
    accepted=[];unresolved=[];tested=0;witnesses=[];probes=[0]*4;turn=0
    def save():
        stack=[row for group in queues for row in group]
        area=lambda rows:sum((Q(1,1<<(r[2]+r[4])) for r in rows),Q(0))
        res={"tested":tested,"accepted":len(accepted),"unresolved":len(unresolved),
             "pending":len(stack),"proved_by_pair":[str(area(r for r in accepted if r[0]==k)) for k in range(4)],"point_witnesses":witnesses,"proved_normalized_area":str(area(accepted)),
             "unresolved_normalized_area":str(area(unresolved)+area(stack)),
             "elapsed_seconds":time.monotonic()-start,"complete":not (unresolved or stack)}
        if area(accepted)+area(unresolved)+area(stack)!=4:
            raise ArithmeticError("partition lost")
        (out/"cover.json").write_text(json.dumps({"summary":res,"accepted":accepted,
            "unresolved":unresolved,"pending":stack},separators=(",",":"),allow_nan=False))
        print("EDGE_RIM_COVER",json.dumps(res),flush=True)
    while any(queues) and not witnesses and tested<cfg["box_budget"] and time.monotonic()-start<cfg["seconds"]:
        turn=(turn+1)%4
        if not queues[turn]:
            continue
        stack=queues[turn]
        k,i,d,j,e=stack.pop()
        try:
            bound,mode=obj.compute(k,i,d,j,e)
        except Wide:
            bound,mode=None,"wide"
        tested+=1
        if d>=8 and e>=9 and bound is not None and bound < -.001 and probes[k]<256:
            probes[k]+=1
            try:
                hit=obj.witness(k,i,d,j,e)
            except Wide:
                hit=None
            if hit is not None:
                witnesses.append(hit)
        if bound is not None and bound>0:
            accepted.append([k,i,d,j,e,bound,mode])
        elif max(d,e)>=cfg["depth_stop"] and min(d,e)>=cfg["depth_stop"]-1:
            unresolved.append([k,i,d,j,e,bound,mode])
        elif e<=d+1:
            stack.extend([(k,i,d,2*j,e+1),(k,i,d,2*j+1,e+1)])
        else:
            stack.extend([(k,2*i,d+1,j,e),(k,2*i+1,d+1,j,e)])
        if tested%25000==0:
            save()
    save()
    members=[]
    for p in sorted(out.glob("*.json")):
        import hashlib
        members.append((p.name,p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest()))
    print("RIM_MEMBERS",json.dumps(members))


if __name__=="__main__":
    cfg=json.loads(Path(sys.argv[1]).read_text())
    main(cfg,sys.argv[2])
