"""Directed complete endpoint values for the two independent physical H89 numerators."""
from fractions import Fraction as Q
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import I,box,prange
from r935_ambient_projective_polar_jets_and_whole_endpoint_supports import Body,F


class Displacement(Body):
    def radial(self,l,r):
        z=I(l,r)
        v=z.sq()
        S=1-v
        s=S.sqrt()
        R=(self.b+(1-self.b)*v).sqrt()
        ir=I(1/R.b,1/R.a)
        den=1-self.alpha*z
        ind=I(1/den.b,1/den.a)
        j=self.c*ind
        kr=-self.alpha*ind*s*R
        factors=(I(1),j,kr)
        sp=[I(1)]
        for _ in range(self.maxe):sp.append(sp[-1]*s)
        vals={}
        def addto(key,value):vals[key]=vals.get(key,I(0))+value
        for (d,k,t,e,kind),p in self.tab.items():
            addto((d,k,t),factors[kind]*sp[e]*prange(p,l,r))
        A=prange(self.A,l,r);Ap=prange(self.Ap,l,r)
        Rp=(1-self.b)*z*ir
        C=(12*z*R*A-S*(R*Ap+8*Rp*A))*Q(1,9)
        addto((2,3,0),C*sp[3]*(self.load/self.ax[2]))
        return [(d,k,t,box(x.a,x.b)) for (d,k,t),x in vals.items()]



class FullEndpoint(Body):
    def __init__(self,world,A,B):
        # Isolate the six kX_j and k²X_j modes before feeding the ordinary
        # Legendre/Fourier and original projective columns to their exact kernel.
        regular=[i for i,(j,k,t) in enumerate(world.modes) if j>=0]
        tagged=[i for i,(j,k,t) in enumerate(world.modes) if j<0]
        modes=[world.modes[i] for i in regular]
        ix=[0]+[1+3*i+d for i in regular for d in range(3)]+list(range(1+3*len(world.modes),world.dimension))
        def split(power):
            kept=[[row[i] for i in ix] for row in power]
            tags=[(world.modes[i],d,sum(F(row[1+3*i+d]) for row in power)) for i in tagged for d in range(3)]
            return kept,[(m,d,q) for m,d,q in tags if q]
        AA,self.left_modes=split(A);BB,self.right_modes=split(B)
        super().__init__(world.model,world.axis,modes,world.fields,AA)
        self.second=Displacement(world.model,world.axis,modes,world.fields,BB)
        self.maxk=max(self.maxk,self.second.maxk)

    def radial(self,l,r):
        first=super().radial(l,r)
        H=I((3+l)/4,(3+r)/4)
        out=first+[(d,k,t,H*v) for d,k,t,v in self.second.radial(l,r)]
        z=I(l,r);S=1-z.sq();R=(self.b+(1-self.b)*z.sq()).sqrt()
        inv=1-self.alpha*z;inv=I(1/inv.b,1/inv.a)
        xy= self.c*inv*S.sqrt()*R
        base=(xy*self.ax[0],xy*self.ax[1],self.ax[2]*(z-self.alpha)*inv)
        # The concave squared k has its minimum at an interval endpoint,
        # and possible interior maximum at z=-1/3, where it is exactly one.
        def kv(w):return (63-6*w-9*w*w)/64
        lo=min(kv(l),kv(r));hi=max(kv(l),kv(r))
        if l<=-Q(1,3)<=r:hi=Q(1)
        k2=I(lo,hi)
        for weight,tags in ((I(1),self.left_modes),(H,self.right_modes)):
            for (power,k,t),d,q in tags:
                value=weight*q*(k2.sqrt() if power==-1 else k2)*base[t if k else 2]
                out.append((d,k,t,box(value.a,value.b)))
        return out
