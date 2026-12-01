"""True signed contact rows and a containing diameter for a path with two crossed material clocks."""
from fractions import Fraction as Q
import numpy as np
from r935_two_crossed_material_clocks_and_their_actual_cartesian_position_jets import Shape,full_numerator
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import anchor
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import Body,I,F,box


def read(grid,times,base,controls,spec,cfg,role=None,order=0,ix=None,whole=None):
    C,B,R=grid;charts=(C,B)
    polys=[full_numerator(c,base,controls,spec) for c in charts]
    def position(i,t):
        return Shape(charts[i],t,base,controls,spec,role,order,ix,polys[i])
    ends=[position(i,1.) for i in (0,1)]
    linear=role is not None
    if linear:
        ax,dD,rr,J=anchor(*ends,R,None,cfg,True)
        K=len(ix);H=np.zeros((K,K));rhs=np.zeros(K)
        dD=ends[0].bind(dD)
        if len(rr):
            J=ends[0].bind(J);H+=J.T@J;rhs-=J.T@rr
    else:ax=anchor(*ends,R,None,cfg,False)
    radius=.1*ax['D'] if whole is None else float(np.nextafter(float(whole/10),np.inf))
    observations=[];scores=[]
    for t in times:
        for i in (0,1):
            c=position(i,t)
            if linear:
                row,rr,J,rad=physical(c,None,radius,cfg,True)
                G=c.bind(J)+.1*rad[:,None]*dD
                H+=G.T@G;rhs-=G.T@rr
            else:row=physical(c,None,radius,cfg)
            if row['closest_distinct_sample']<1e-10:raise ValueError('a pair of distinct material samples coincides')
            row.update(physical_leg=i,meridian_load=t);observations.append(row)
            scores.append(np.log1p(row['eta'])+.36*np.log1p(row['rms'])+cfg['curvature_weight']*max(0.,row['curvature_ratio']-1.)
                          +cfg['ball_weight']*max(0.,-row['ball_gap']))
    obs=dict(anchor=ax,radius=radius,phases=observations,score=max(scores)+.22*np.mean(scores)
             +cfg['amplitude_weight']*max(0,cfg['goal_fraction']-ax['material_ratio_to_observed_D']))
    return (obs,H,rhs) if linear else obs


class Endpoint(Body):
    def __init__(self,world,endpoint_type,base,controls,spec):
        A,B,C,D,M=controls;self.spec=spec
        zero=[np.zeros(world.dimension)]
        self.first=endpoint_type(world,list(base)+list(A),B)
        self.second=endpoint_type(world,zero,list(C)+list(M))
        self.mixed=endpoint_type(world,zero,D)
        self.has_c=bool(np.any(C) or np.any(M));self.has_d=bool(np.any(D))
        self.maxk=max(1,self.first.maxk,self.second.maxk,self.mixed.maxk)
    def radial(self,l,r):
        # Both pinned endpoint implementations append the right numerator H*Z after the native
        # left body and its empty left-tag list. Extract just those coefficient rows on this cell.
        def right_part(body,active):
            if not active:return []
            native=super(type(body),body).radial(l,r)
            full=body.radial(l,r)
            if len(full)<len(native):raise ValueError('right numerator has no native prefix')
            H=I((3+l)/4,(3+r)/4);inv=I(1/H.b,1/H.a)
            return [(i,k,tr,inv*v) for i,k,tr,v in full[len(native):]]
        return (self.first.radial(l,r),right_part(self.second,self.has_c),right_part(self.mixed,self.has_d)),(1-I(l,r).sq()).sqrt()
    def position(self,rad,trig):
        table,s=rad
        root=super()
        y=root.position(table[0],trig)
        c=root.position(table[1],trig) if self.has_c else [Q(0)]*3
        d=root.position(table[2],trig) if self.has_d else [Q(0)]*3
        w=1+F(self.spec['slope'])*s*trig[1][0];w2=w.sq();den=1+w2
        inv=I(1/den.b,1/den.a);beta=F(self.spec['mix'])
        j=self.spec['axis'];a=(j+1)%3;b=(j+2)%3
        cross=[I(0),I(0),I(0)];cross[a]=-y[b];cross[b]=y[a]
        twice=[I(0),I(0),I(0)];twice[a]=-y[a];twice[b]=-y[b]
        out=[]
        for i,x in enumerate(y):
            # Only the independent mixed field M has h1 at nonterminal loads. Both h1 and t^r equal one here.
            v=x+inv*(2*beta*(w*cross[i]+w2*twice[i])+c[i]+w*d[i])
            out.append(box(v.a,v.b))
        return out
