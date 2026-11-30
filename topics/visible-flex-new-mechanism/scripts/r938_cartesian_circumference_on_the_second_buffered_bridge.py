"""Actual three-dimensional angular profiles on the second buffered connector, including its full held open collar."""
from math import comb
from functools import lru_cache
import numpy as np
from r859_material_two_jets_with_variations import Jet,variable
from r917_two_Enneper_fields_and_three_registered_shoulders import tilted_at
from r938_two_buffered_spaces_without_the_retired_R924_reference import (
    World as BufferedWorld,Candidate as BufferedCandidate,EXTENSION,RING_END,L2,DEN,E)
from r938_cartesian_raw_circles_and_a_single_positive_arclength_map import (
    LABELS,VERSION,N,YGRID,ZERO,PHI,DEG,columns,series,eval_coeff,basis,compose,
    projected_clock,solve_angle,field)
from r938_balanced_angular_rings_on_the_whole_three_shoulder_geometry import Atlas as FormerAtlas

MID=[('middle_cartesian_raw_ring',j,mode,k) for _,j,mode,k in LABELS]
SIX=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def clip(x):
    return x.where(x.value>0.,0.).where(x.value<1.,1.)


def seam(x):
    u=clip(x)
    return u**4*(35+u*(-84+u*(70-20*u)))


def mix(body,other,w):
    h=np.asarray(w.value)[:,:,None]
    a=np.broadcast_to(w.at(1,0),w.value.shape)[:,:,None]
    b=np.broadcast_to(w.at(2,0),w.value.shape)[:,:,None]
    v=other-body
    out=body+h[None,...]*v
    out[1]+=a*v[0]
    out[3]+=2*a*v[1]+b*v[0]
    out[4]+=a*v[2]
    return out


def radius_jet(bridge,arc):
    from fractions import Fraction as Q
    s=np.asarray(arc.value).ravel()
    boxes=[bridge.jet(min(L2,max(Q(0),Q.from_float(float(x))))) for x in s]
    rr,uu,aa=np.array([[(b.lo+b.hi)/(2*DEN) for b in row] for row in boxes]).T
    m=np.broadcast_to(arc.at(1,0),arc.value.shape)
    mt=np.broadcast_to(arc.at(2,0),arc.value.shape)
    return Jet(coefficients={ZERO:rr[:,None],(1,0,0):uu[:,None]*m,
                             (2,0,0):.5*(aa[:,None]*m*m+uu[:,None]*mt)})


def represented(radial,variation):
    return [Jet(coefficients={**{(d,0,0):radial[i,:,:,k]*f for d,i,f in ((0,0,1.),(1,1,1.),(2,3,.5))},
                              **{(d,0,1):variation[i,:,:,k]*f for d,i,f in ((0,0,1.),(1,1,1.),(2,3,.5))}})
            for k in range(3)]


def derivative_on_grid(coeff,angular_grid):
    e=basis(angular_grid,coeff[ZERO].shape[1]-1)
    return Jet(coefficients={k:eval_coeff(v,angular_grid,e,1) for k,v in coeff.items()})


class Atlas(FormerAtlas):
    def __init__(self,q):
        self.q=np.asarray(q,float).copy()
        self.info=dict(family=VERSION,full_circle=True,registered_cartesian_raw_modes=36,
              R921_angle_inverse=True,ideal_angular_gram=True,finite_angular_gram_must_be_measured=True,
              source_axis_is_spatial_seed=True,continuous_full_shell_qualification=False)
    def six(self,s,p):return field(s,p,self.q)
    def derivative(self,d):
        class Change:
            def six(_,s,p):return field(s,p,self.q,d)
        return Change()


class World(BufferedWorld):
    def unregistered(self,t,p,a,shape,values,direction,da,certification):
        old=super().material(t,p,a,shape,values,direction,da,certification)
        return self.hard_extension(t,p,old['six'],old['column'])

    def hard_extension(self,t,p,body,column):
        arc=self.clock.at(variable(t[:,None],(1,0,0)))
        local=arc-float(RING_END)
        # The authentic tilted continuation occupies an open interval; the ordinary
        # physical second shoulder enters over the following 0.04 length units.
        w=seam((local-float(E))/.04)
        angle=variable(p[None,:],(0,1,0))
        held=tilted_at(arc,angle)
        shp=(len(t),len(p))
        exact=np.stack([np.stack([np.broadcast_to(x.at(i,j),shp) for x in held],axis=-1) for i,j in SIX])
        return mix(exact,body,w),mix(np.zeros_like(exact),column,w)

    @lru_cache(maxsize=18)
    def middle_bank(self,tkey,a,shape,valuekey,dirkey,da):
        t=np.frombuffer(tkey,'<f8');values=np.frombuffer(valuekey,'<f8');d=np.frombuffer(dirkey,'<f8')
        p=np.mod(PHI+YGRID,2*np.pi);n=len(t);N0=len(MID)
        raw,d_raw=self.unregistered(t,p,a,list(shape[:-N0]),values[:-N0],d[:-N0],da,None)
        arc=self.clock.at(variable(t[:,None],(1,0,0)))-float(RING_END)
        D=radius_jet(self.law.law.bridges[1],arc)
        u=clip((arc-float(E))/float(L2-E));gate=64*u**3*(1-u)**3
        vals=values[-N0:].reshape(3,4,3);dirs=d[-N0:].reshape(3,4,3)
        angular=(np.cos(YGRID)-1,np.sin(YGRID),np.cos(2*YGRID)-1,np.sin(2*YGRID))
        pos=represented(raw,d_raw)
        for j in range(3):
            b=gate*comb(2,j)*u**j*(1-u)**(2-j)
            for m,angle in enumerate(angular):
                for k in range(3):
                    if vals[j,m,k] or dirs[j,m,k]:
                        pos[k]+=b*Jet(coefficients={ZERO:vals[j,m,k],(0,0,1):dirs[j,m,k]})*angle
        # A single raw Fourier position supplies Z, Z_t, Z_tt and every angular derivative.
        coeff=[series(v,n,DEG) for v in pos];y=np.broadcast_to(YGRID,(n,N))
        P=[derivative_on_grid(c,y)/D for c in coeff]
        rh,pr,rec=projected_clock(P,y)
        zero=np.zeros((n,1));e=basis(zero,DEG)
        anchor=[Jet(coefficients={k:eval_coeff(v,zero,e,0) for k,v in c.items()}) for c in coeff]
        rec.update(left_confirmed_hard_open_length='1/2048',unmodified_cone_side_two_jets=True)
        return D,rh,pr,anchor,rec

    def material(self,t,p,a,shape=(),values=(),direction=(),da=0.,certification=None):
        n=len(MID)
        if list(shape[-n:])!=MID:raise ValueError('missing 36 true middle-ring Cartesian controls')
        t=np.asarray(t,float);p=np.asarray(p,float)
        base=super().material(t,p,a,shape[:-n],values[:-n],direction[:-n],da,certification)
        arc=self.clock.at(variable(t[:,None],(1,0,0)))-float(RING_END)
        take=(arc.value[:,0]>=0.)&(arc.value[:,0]<=float(L2))
        if not np.any(take):return base
        ids=np.flatnonzero(take);tt=t[ids]
        raw,draw=self.hard_extension(tt,p,base['six'][:,ids],base['column'][:,ids])
        base['six'][:,ids]=raw;base['column'][:,ids]=draw
        local=self.clock.at(variable(tt[:,None],(1,0,0)))-float(RING_END)
        positive=(local.value[:,0]>float(E))&(local.value[:,0]<float(L2))
        if not np.any(positive):return base
        ids=ids[positive];tt=t[ids];raw=raw[:,positive];draw=draw[:,positive]
        local=self.clock.at(variable(tt[:,None],(1,0,0)))-float(RING_END)
        D,rho,P,anchor,record=self.middle_bank(columns(tt),float(a),tuple(map(tuple,shape)),
                                               columns(values),columns(direction),float(da))
        yy,error=solve_angle(rho,p);e=basis(yy,DEG);theta=Jet(yy)
        directional=bool(da or np.any(direction));order=3 if directional else 2
        for _ in range(2):
            c=compose(rho,yy,e,theta,-1,order)
            theta-=Jet(coefficients={k:v for k,v in c.c.items() if k!=ZERO})/compose(rho,yy,e,theta,0,order)
        f=compose(rho,yy,e,theta,0,order);fp=compose(rho,yy,e,theta,1,order)
        pos=[g+D*compose(c,yy,e,theta,-1,order) for g,c in zip(anchor,P,strict=True)]
        B=[D*compose(c,yy,e,theta,0,order)/f for c in P]
        Bp=[(D*compose(c,yy,e,theta,1,order)-v*fp)/(f*f) for c,v in zip(P,B,strict=True)]
        def six(k):
            return np.array([np.stack([np.broadcast_to(c.at(i,0,k),yy.shape) for c in v],axis=-1)
                             for v,i in ((pos,0),(pos,1),(B,0),(pos,2),(B,1),(Bp,0))])
        # Keep the truly held inner collar and join the finite normalized chart to the
        # authentic outgoing cone section with zero value, first and second blending jets.
        w=seam((local-float(E))/.04)*seam((float(L2)-local)/.05)
        base['six'][:,ids]=mix(raw,six(0),w)
        base['column'][:,ids]=mix(draw,six(1),w) if directional else np.zeros_like(draw)
        base['shoulder_records']['middle_registered_Cartesian_angular_map']=dict(record,
                inverse_residual=error,core_local_s=[float(E)+.04,float(L2)-.05],
                whole_second_angular_gram_measured=True)
        return base


class Candidate(BufferedCandidate):
    def __init__(self,*args):
        super().__init__(*args)
        old=self.world;self.world=World.__new__(World);self.world.__dict__.update(vars(old))
        self.names=self.names+MID;self.endpoint_column=338+len(self.names)
        self.port_id=[VERSION,self.port_id,MID]
    def exact_known_pairs(self,q,insertion):
        values=self.split(q)[-1]
        return dict(family=VERSION,insertion=float(insertion),
                    actual_first_ring_controls=values[:36].tolist(),
                    actual_middle_ring_controls=values[-len(MID):].tolist(),
                    continuous_whole_shell_qualified=False)
