"""Outward labelled chords and branch-and-bound directional slabs on the complete helical position image."""
from fractions import Fraction
import time
import numpy as np
from r938_outward_binary_intervals_for_the_actual_registered_strip import Box,up,down
from r938_outward_endpoint_images_and_moving_material_chords_of_the_complete_helical_time_field import (
    R,L,SIGMA,material_label,cartesian,norm,dot,packed,cylindrical,unit_directions)


class EndProof:
    def __init__(self,model,old,frames,radius,receipt):
        self.model=model;self.old=old;self.frames=frames;self.radius=radius
        self.d0=Fraction(receipt['initial_diameter_upper'])
        self.l0=Fraction(receipt['initial_diameter_lower'])
        self.d1=Fraction(receipt['terminal_diameter_upper'])
        self.pair=receipt['material_pair']
        self.points=[self.values(material_label(k)) for k in self.pair]

    def values(self,material):
        a,b=self.model.positions(material,self.old)
        return a,b,cartesian(material,self.frames,self.radius)

    def amplitudes(self,c):
        positions=[]
        for f,g,b in self.points:
            positions.append((f,[z+dot(b,c[:,i]) for i,z in enumerate(g)]))
        d0,d1=[norm([x-y for x,y in zip(positions[0][j],positions[1][j],strict=True)]) for j in (0,1)]
        lower=max(Fraction(0),(Fraction(float(d0.lo))-Fraction(float(d1.hi)))/2,
                              (Fraction(float(d1.lo))-Fraction(float(d0.hi)))/2)
        return dict(material_pair=self.pair,registered_material_lower=str(lower),
                    initial_upper=str(self.d0),material_proved=10*lower>=3*self.d0)

    def endpoint_cover(self,c,sample,target,maxcells,seconds):
        # Any chosen slab centers are legal. Their binary values are kept fixed.
        # The dyadic dominant-face directions give all unit directions up to
        # cosine 1-1/16^2. The finite point cloud only selects the slab centers.
        d,dl,cos=unit_directions(16)
        projections=sample@d.T
        center=(projections.min(axis=0)+projections.max(axis=0))/2.
        exact=Fraction(target)
        if exact<=0 or exact>=self.l0:raise ValueError('expected strictly positive diameter separation')
        half=(Box(float(exact)) if Fraction(float(exact))==exact else Box(down(float(exact))))*Box(dl)*float(cos)/2
        inner_lo=up(center-half.lo);inner_hi=down(center+half.lo)
        low=np.minimum(d,0.);high=np.maximum(d,0.)
        lim=up(up(L/2.+R)+SIGMA)
        U=np.linspace(-lim,lim,65);P=np.linspace(-4.,4.,49)
        queue=[(float(l),float(r),float(a),float(b),0) for l,r in zip(U,U[1:]) for a,b in zip(P,P[1:])]
        visited=passed=depth=0;start=time.monotonic()
        while queue and visited<maxcells and time.monotonic()-start<seconds:
            n=min(len(queue),96,maxcells-visited);batch=queue[:n];del queue[:n]
            data=np.asarray(batch)
            M=cylindrical(Box(data[:,0],data[:,1]),Box(data[:,2],data[:,3]))
            _,end,b=self.values(M)
            X=packed([z+dot(b,c[:,i]) for i,z in enumerate(end)])
            radius=np.maximum(abs(X.lo),abs(X.hi)).sum(axis=1)
            pad=up(32*np.finfo(float).eps*radius+1.e-280)
            pmax=up(X.hi@high.T+X.lo@low.T+pad[:,None])
            pmin=down(X.lo@high.T+X.hi@low.T-pad[:,None])
            inside=np.all((pmax<=inner_hi)&(pmin>=inner_lo),axis=1)
            for ok,(l,r,a,b,k) in zip(inside,batch,strict=True):
                depth=max(depth,k)
                if ok:passed+=1;continue
                if r-l>=R*(b-a):
                    m=(l+r)/2;children=((l,m,a,b,k+1),(m,r,a,b,k+1))
                    if m==l or m==r:raise ArithmeticError('axial bisection reached input precision')
                else:
                    m=(a+b)/2;children=((l,r,a,m,k+1),(l,r,m,b,k+1))
                    if m==a or m==b:raise ArithmeticError('angular bisection reached input precision')
                queue.extend(children)
            visited+=len(batch)
        upper=exact if not queue else None
        delta=max(Fraction(0),(self.l0-upper)/2) if upper is not None else Fraction(0)
        return dict(target=str(exact),visited=visited,contained=passed,pending=len(queue),depth=depth,
                    terminal_upper=None if upper is None else str(upper),initial_lower=str(self.l0),
                    image_lower=str(delta),image_proved=delta>0,slab_centers=center.tolist(),
                    frontier=queue,scope='complete closed terminal material at the retained coefficients')
