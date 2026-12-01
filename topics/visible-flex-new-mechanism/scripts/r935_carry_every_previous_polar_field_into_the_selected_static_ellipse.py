"""Carry every H72 spatial control into a newly chosen static ellipse and add its selected polar fields."""
from fractions import Fraction as Q
import numpy as np
from numpy.polynomial.chebyshev import Chebyshev
from r935_two_distinct_first_bendings_and_their_actual_cubic_quartic_and_quintic_positions import (
    Jacobi,charts as previous,quarter_seed,append,Body as PreviousBody)
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import F,basis,combine,trim,add,mul


def recover(d):
    return {int(k):[Jacobi(v['alpha'],v['co']) if 'alpha' in v else Chebyshev(v['co']) for v in rr] for k,rr in d.items()}


def charts(model,grid,modes,axis,legacy,aligned,quarter):
    fs,oldhi,oldim,oldco=legacy;c,b,R=previous(model,grid,modes,fs,axis,oldhi,oldim,oldco)
    for C in (c,b):
        new=[append(C,v,axis) for v in aligned]
        comp=quarter_seed(model,C,modes,quarter[0],axis,quarter[1:])
        C.P=np.concatenate((C.P,*comp[1:]),axis=2);C.dim+=9*(len(comp)-1)
        C.selected_order_rows=[]
        for fields in ([C.V,*new],comp):
            T=[C.L@y[:,1:3] for y in [C.X,*fields]];rows=[]
            for j in range(1,len(T)):
                G=sum(T[k]@T[j-k].swapaxes(1,2) for k in range(j+1))
                e=np.linalg.eigvalsh(G);i=np.argmax(np.max(abs(e),axis=1))
                rows.append(dict(order=j,relative_peak=float(np.max(abs(e))),point=C.labels[i],gram=G[i],poles=G[-2:]))
            C.selected_order_rows.append(rows)
    return c,b,R


class Body(PreviousBody):
    def __init__(self,model,modes,poly,axis,legacy,aligned,quarter):
        fs,oldhi,oldim,oldco=legacy
        super().__init__(model,modes,[v[:-72] for v in poly],fs,axis,oldhi,oldim,oldco)
        def term(i,k,t,p):self.rad[i,k,t]=trim(add(self.rad.get((i,k,t),[0]),p))
        for group,fields in enumerate([*aligned,*quarter]):
            cs=[sum(F(p[len(p)-72+9*group+i]) for p in poly) for i in range(9)]
            for k,rs in fields.items():
                co=[p.polynomial() if isinstance(p,Jacobi) else combine(map(F,p.coef),basis(len(p.coef),'C')) for p in rs]
                c,d=(1,0) if group<4 else ((1,0),(0,1),(-1,0),(0,-1))[k%4]
                hplus=co[0];hminus=co[1] if k else None;vert=co[-1]
                for a in range(3):
                    x,y,z=[cs[3*j+a]/self.ax[j] for j in range(3)]
                    for f,n,sig in ((hplus,k+1,1),(hminus,k-1,-1)):
                        if f is None:continue
                        term(a,n,0,mul(f,c*x+sig*d*y));term(a,n,1,mul(f,-d*x+sig*c*y))
                    term(a,k,0,mul(vert,c*z));term(a,k,1,mul(vert,-d*z))
        self.maxk=max(k for j,k,h in self.rad)
