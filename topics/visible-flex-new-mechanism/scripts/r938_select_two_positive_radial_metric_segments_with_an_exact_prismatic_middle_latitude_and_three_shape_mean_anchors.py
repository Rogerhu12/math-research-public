"""Two actual radial clocks connect exact hard meridians to a nonround isometric cylindrical band."""
from fractions import Fraction as F
from math import comb
import numpy as np
from scipy.optimize import linprog
from flint import arb
import r938_move_the_intrinsic_pole_before_immersing_the_complete_nonround_spherical_cap_and_transport_its_true_two_jets as hard

a=hard.a


def primitive(s,l,h):
    t=np.clip((s-l)/(h-l),0.,1.)
    return (h-l)*t**4*(2.5-3*t+t*t)+np.maximum(s-h,0.)


def chi(s,l,h):
    t=np.clip((s-l)/(h-l),0.,1.)
    return t**3*(10+t*(-15+6*t))


def elevated_second(n):
    A=np.diff(np.eye(n+1),n=2,axis=0)*n*(n-1)
    E=np.zeros((n+1,n-1))
    for i in range(n+1):
        for j in range(max(0,i-2),min(n-2,i)+1):
            E[i,j]=comb(n-2,j)*comb(2,i-j)/comb(n,i)
    return E@A


def end_controls(v,n,d,reverse):
    p,g,h=v
    g=-g if reverse else g
    return [p,p+d*g/n,p+2*d*g/n+d*d*h/(n*(n-1))]


def values(x,n):
    return np.stack([comb(n,k)*x**k*(1-x)**(n-k) for k in range(n+1)],axis=-1)


class PortMetric:
    def __init__(self,edges,c,L,recipe):
        self.edges=edges;self.c=c;self.L=L
        self.l=recipe['left_open']*L;self.h=recipe['right_open']*L
        self.xl=recipe['hard_left'];self.xr=recipe['hard_right']
        self.left=float(self.xl)*L;self.right=float(self.xr)*L
        if not self.left<self.l<c.s0<c.s1<self.h<self.right:raise ValueError('A true open material neighborhood was lost')
        self.a=self.length(self.left);self.b=self.length(c.s0)
        self.d=self.length(c.s1);self.e=self.length(self.right)
        # Exact real integration limits are specified by the dyadic coordinates in this material clock.
        self.ef=[F(float(x)) for x in (self.l,c.s0,c.s1,self.h,c.v)]
        l,s0,s1,h,v=self.ef
        x0,x1=F(float(self.xl))*F(float(L)),F(float(self.xr))*F(float(L))
        self.ends=[x0,s0+(v-1)*(s0-l)/2,
                   s1+(v-1)*((s0-l)/2+s1-s0),
                   x1+(v-1)*((s0-l)/2+s1-s0+(h-s1)/2)]
        self.segments=[]

    def length(self,s):
        c=self.c
        return s+(c.v-1)*(primitive(s,self.l,c.s0)-primitive(s,c.s1,self.h))

    def lapse(self,s):
        return 1+(self.c.v-1)*(chi(s,self.l,self.c.s0)-chi(s,self.c.s1,self.h))

    def fit(self,s,measured,n,Kmax,depth):
        L=self.L
        left=[v/a(float(L))**i for i,v in enumerate(self.edges.jets(self.xl,0)[1])]
        right=[v/a(float(L))**i for i,v in enumerate(self.edges.jets(self.xr,1)[1])]
        middle=[a(float(self.c.P)),arb(0),arb(0)]
        E=elevated_second(n);I=np.eye(n+1)
        self.cells=[]
        S=self.length(s)
        for k,(v,w,beg,end) in enumerate(((left,middle,self.a,self.b),(middle,right,self.d,self.e))):
            dur=self.ends[2*k+1]-self.ends[2*k]
            dt=a(dur)
            first=end_controls(v,n,dt,False);last=end_controls(w,n,dt,True)[::-1]
            fixed=first+last
            B=np.zeros(n+1);indices=np.r_[0:3,n-2:n+1]
            B[indices]=[float(x.mid()) for x in fixed]
            free=np.arange(3,n-2)
            # Every curved leg has its own frozen positive controls. Endpoint controls stay at their true hard values.
            Gauss=E/float(dur)**2
            X=np.vstack((Gauss-Kmax*I,-Gauss-Kmax*I))
            mask=(S>=beg)&(S<=end)
            xp=np.r_[0.,np.clip((S[mask]-beg)/(end-beg),0,1),1.]
            desired=np.r_[float(v[0].mid()),measured[mask],float(w[0].mid())]
            G=values(xp,n)
            mat=np.vstack((np.c_[X[:,free],np.zeros(len(X))],
                           np.c_[G[:,free],-np.ones(len(G))],
                           np.c_[-G[:,free],-np.ones(len(G))]))
            rhs=np.r_[-X@B-.0001,desired-G@B,-desired+G@B]
            sol=linprog(np.r_[np.zeros(len(free)),1.],A_ub=mat,b_ub=rhs,
                        bounds=[(.21,1.70)]*len(free)+[(0.,None)],method='highs')
            if not sol.success:return dict(gauss=False,stage=k,issue=sol.message)
            B[free]=sol.x[:-1]
            controls=first+[a(float(z)) for z in sol.x[:-1]]+last
            p1=[n*(y-x)/dt for x,y in zip(controls,controls[1:])]
            p2=[(n-1)*(y-x)/dt for x,y in zip(p1,p1[1:])]
            elev=[]
            for i in range(n+1):
                elev.append(sum((a(F(comb(n-2,j)*comb(2,i-j),comb(n,i)))*p2[j]
                    for j in range(max(0,i-2),min(n-2,i)+1)),arb(0)))
            margin=min((a(float(Kmax))*p-abs(q)).lower() for p,q in zip(controls,elev))
            if not margin>0 or not all(p>0 for p in controls):return dict(gauss=False,stage=k,margin=str(margin))
            def halve(z):
                rows=[z]
                while len(rows[-1])>1:
                    h=rows[-1];rows.append([(x+y)/2 for x,y in zip(h,h[1:])])
                return [h[0] for h in rows],[h[-1] for h in rows[::-1]]
            def pieces(p,p1,p2,h,d):
                if d:
                    pp,qq,rr=map(halve,(p,p1,p2))
                    return sum((pieces(pp[j],qq[j],rr[j],h/2,d-1) for j in (0,1)),[])
                rg=lambda t:min(v.lower() for v in t).union(max(v.upper() for v in t))
                pp,qq,rr=map(rg,(p,p1,p2))
                return [(h,pp,qq,-rr/pp)]
            self.cells.append(pieces(controls,p1,p2,dt,depth))
            self.segments.append(dict(coeff=B,free=sol.x[:-1].tolist(),margin=str(margin),residual=float(sol.x[-1])))
        outer=self.edges.outside(self.xl,self.xr,Kmax)
        return dict(gauss=bool(outer[0][1] and outer[1]),outside=outer,degree=n,
                    physical_total=str(F(float(self.L))+self.ends[-1]-F(float(self.xr))*F(float(self.L))),
                    controls=[dict(free=x['free'],gauss_margin=x['margin'],fit=x['residual']) for x in self.segments])

    def radius(self,s):
        S=self.length(s);out=np.full_like(s,self.c.P,dtype=float)
        for k,(l,h) in enumerate(((self.a,self.b),(self.d,self.e))):
            mask=(S>=l)&(S<=h)
            out[mask]=values(np.clip((S[mask]-l)/(h-l),0,1),len(self.segments[k]['coeff'])-1)@self.segments[k]['coeff']
        for side,mask in ((0,S<self.a),(1,S>self.e)):
            if np.any(mask):
                out[mask]=np.array([float(self.edges.jets(float(v/self.L),side)[1][0].mid()) for v in s[mask]])
        return out


def meet(x,y):
    l=max(x.lower(),y.lower());h=min(x.upper(),y.upper())
    return None if l>h else l.union(h)


def flux(cells,zl,zr,B):
    n=len(cells);far=max(p.upper() for _,p,_,_ in cells)*B+2
    z=[(-far).union(far) for i in range(n+1)]
    z[0]=zl;z[-1]=zr
    for epoch in range(6):
        for reverse in (False,True):
            for i in (range(n-1,-1,-1) if reverse else range(n)):
                ds,p,ps,K=cells[i];d=(ds*abs(ps)*B).upper()
                Z=meet(z[i]+(-d).union(d),z[i+1]+(-d).union(d))
                if Z is None:return dict(excluded=True,cell=i,pass_number=epoch)
                ell=Z/p;tp=(B+K.upper()/B).upper();dev=(B-K.lower()/B).upper()
                nr=meet((-B).union(B),(-tp).union(tp)-ell) if tp>=0 and dev>=0 else None
                if nr is not None:nr=meet(nr,ell+(-dev).union(dev))
                if nr is not None and K>0 and ell<0:nr=meet(nr,(-B).union((K.lower()/ell.lower()).upper()))
                if nr is not None and K>0 and ell>0:nr=meet(nr,(K.lower()/ell.upper()).lower().union(B))
                if nr is None:return dict(excluded=True,cell=i,pass_number=epoch)
                idx=i if reverse else i+1;src=i+1 if reverse else i
                diff=ds*ps*nr
                Z=meet(z[idx],z[src]-diff if reverse else z[src]+diff)
                if Z is None:return dict(excluded=True,cell=i,pass_number=epoch)
                z[idx]=Z
    return dict(excluded=False,radial_cells=n,middle_box=str(z[n//2]))


def mean_budget(metric,paid,r):
    B=(1/a(float(r))).upper()
    pL=metric.edges.jets(metric.xl,0)[1][0];pR=metric.edges.jets(metric.xr,1)[1][0]
    cut=pR*0+a(float(metric.edges.S))*a(float(metric.edges.cut)).sin()
    left=(B*abs(pL-1)).upper();right=(B*abs(pR-cut)).upper()
    zl=-1+(-left).union(left);zr=arb(paid['end_shape_mean'])+(-right).union(right)
    return [flux(metric.cells[0],zl,arb(-1),B),flux(metric.cells[1],arb(-1),zr,B)]
