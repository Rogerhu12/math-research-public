"""The R905 physical position with the R922 coefficient map in both lips."""
import numpy as np
from continuous_dwell_cartesian_position import Model as PhysicalModel, components, vec, norm
from continuous_dwell_material_jets import sqrt, add, scale
from continuous_dwell_positive_fibre import allocate
from continuous_dwell_arc_primitives import Arc
from prescribed_exit_half_surplus import geometry


class Model(PhysicalModel):
    def __init__(self,w,side,collar,q,raw):
        self.w=w;self.side=side;self.q=q
        C,T=collar.edge_data(q);self.C=components(C);T=components(T);z=T[2]
        p=self.horizontal=sqrt(1-z*z)
        if np.any(p.v.real<.2):raise ArithmeticError("actual endpoint frame reached vertical")
        e=1-2*side;zero=0*z
        self.axes=[T,[(z*t-d)/p for t,d in zip(T,(0,0,1))],
                     [-e*T[1]/p,e*T[0]/p,zero]]
        G=[-.5*z,.5*p,zero];self.goal=G
        self.theta,self.V,data,rhs,self.base,self.after,self.retention=geometry(raw,w,G)
        self.arcs=[Arc(i,f,raw[5:]) for i,f in enumerate(data)]
        self.reserved=w.central-rhs[0]
        total=sum((arc.free_length for arc in self.arcs),zero)
        if np.any(total.v.real<=0):raise ArithmeticError("nonpositive continuous free arclength")
        rate=rhs[0]/total
        if np.any(rate.v.real<=0):raise ArithmeticError("allocated spherical rotations exhaust actual central length")
        free=[rhs[0],*[rate*sum(arc.free_position[i] for arc in self.arcs) for i in range(3)]]
        self.dwell,self.alpha,self.chi=allocate(self.theta,self.V,rhs,self.after,free)
        self.sc=rate*self.alpha
        s=zero;x=[zero]*3;self.segments=[]
        for i,(mass,V) in enumerate(zip(self.dwell,self.V)):
            self.segments.append((s,x,mass,None,V))
            s=s+mass;x=add(x,scale(mass,V))
            if i==5:break
            arc=self.arcs[i];m,y=arc.full(self.sc)
            self.segments.append((s,x,m,arc,None))
            s=s+m;x=add(x,y)
        self.end_length=s;self.end_position=x
        self.closure=np.maximum(abs(s.v.real-w.central),norm(vec(x)-vec(G)))
        self.inverse_error=0.;self.curvature_seen=0.;self.tangent_error=0.
        self._statistics={}
        self.rhs=rhs

    def stats(self,count):
        stats=super().stats(count)
        stats.update(self.retention)
        return stats
