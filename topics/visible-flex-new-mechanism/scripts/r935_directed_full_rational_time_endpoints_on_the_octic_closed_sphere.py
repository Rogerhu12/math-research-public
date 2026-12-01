"""Reconstruct both full endpoint numerators of the actual octic, including the three oblique donors."""
from fractions import Fraction as Q
from r935_carry_three_paid_oblique_endpoint_displacements_into_a_different_meridian import Body as Transferred
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import I,F,box,prange,add


class OcticEndpoint(Transferred):
    def __init__(self,w,A,B,transfer):
        regular=[i for i,(j,k,t) in enumerate(w.modes) if j>=0]
        special=[i for i,(j,k,t) in enumerate(w.modes) if j<0]
        ix=[0]+[1+3*i+d for i in regular for d in range(3)]+list(range(1+3*len(w.modes),w.dimension))
        def split(rows):
            native=[[row[j] for j in ix] for row in rows]
            extra=[(w.modes[i],d,sum(F(row[1+3*i+d]) for row in rows)) for i in special for d in range(3)]
            return native,[x for x in extra if x[-1]]
        modes=[w.modes[i] for i in regular]
        aa,self.left_tags=split(A);bb,self.right_tags=split(B)
        super().__init__(w.model,w.axis,modes,w.fields,aa,transfer)
        self.B=Transferred(w.model,w.axis,modes,w.fields,bb,transfer)
        self.B.rad[2,0,0]=add(self.B.rad[2,0,0],[0,-self.ax[2]])
        self.has_B=any(any(v!=0 for v in row) for row in bb)
        self.maxk=max(self.maxk,self.B.maxk)

    def radial(self,l,r):
        out=super().radial(l,r)
        z=I(l,r);S=1-z.sq();s=S.sqrt()
        d=self.bias
        U=prange([self.b,0,1-self.b+self.a-d,0,-self.a+3*d,0,-2*d],l,r)
        xy=U.sqrt()*s
        X=(xy*self.ax[0],xy*self.ax[1],z*self.ax[2])
        H=I((3+l)/4,(3+r)/4)
        if self.has_B:
            # Build only the displacement terms. The constant horizontal reference
            # radius never enters the second interval, even on a wide latitude cell.
            b=self.B;v=z.sq();R=U.sqrt();inv=I(1/R.b,1/R.a)
            Rp=z*(1-b.b+b.a-2*b.a*v+d*(-1+6*v-6*v.sq()))*inv
            Af=prange(b.A,l,r);Ap=prange(b.Ap,l,r)
            cf=(12*z*R*Af-S*(R*Ap+8*Rp*Af))*Q(1,9)
            coeff={key:prange(poly,l,r) for key,poly in b.rad.items()}
            coeff[2,3,0]=coeff.get((2,3,0),I(0))+cf*(b.h/b.ax[2])
            sp=[I(1)]
            for _ in range(b.maxk):sp.append(sp[-1]*s)
            for (i,k,tr),v in coeff.items():
                zz=H*v*sp[k];out.append((i,k,tr,box(zz.a,zz.b)))
            if any(b.weights):
                for j,row in enumerate(b.source.radial(l,r)):
                    for (i,k,tr),v in row.items():
                        for axis in range(3):
                            weight=b.weights[9*j+3*i+axis]
                            if weight:out.append((axis,k,tr,H*weight*v))
        def k_at(y):return (63-6*y-9*y*y)/64
        ulo=min(k_at(l),k_at(r));uhi=max(k_at(l),k_at(r))
        if l<=-Q(1,3)<=r:uhi=Q(1)
        k2=I(ulo,uhi)
        for factor,tags in ((I(1),self.left_tags),(H,self.right_tags)):
            for (power,h,tr),i,value in tags:
                coeff=factor*value*(k2.sqrt() if power==-1 else k2)*X[tr if h else 2]
                out.append((i,h,tr,box(coeff.a,coeff.b)))
        return out
