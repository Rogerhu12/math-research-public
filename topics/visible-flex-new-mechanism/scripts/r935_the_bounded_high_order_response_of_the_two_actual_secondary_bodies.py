"""The same Cartesian position, material two-jets and free shape columns after a bounded high-order response."""
import numpy as np
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import jd,unary
from r935_one_registered_quartic_time_path_and_its_finite_corrections import value
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import anchor
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical


def displacement(c,q):
    return q[0]*c.V+c.P@q[1:].reshape(-1,3)


def bend(c,p,t,cut,d,lam):
    q0=value(p[:cut],t);qo=value(p[cut:],t)*t**cut
    u=displacement(c,qo)
    if lam==0 and d==0:return c.X+displacement(c,q0)+u
    m=2 if cut==2 else 1
    v=sum(jd(y,y) for y in u.transpose(2,0,1))
    vv=lam*v
    rss=vv if m==1 else jd(vv,vv)
    rss[:,0]+=1+(d*t**cut)**(2*m)
    power=-1/(2*m);a=rss[:,0]
    fac=unary(rss,a**power,power*a**(power-1),power*(power-1)*a**(power-2))
    high=np.stack([jd(fac,y) for y in u.transpose(2,0,1)],axis=-1)
    return c.X+displacement(c,q0)+high


class Piece:
    def __init__(self,c,p,cor,spec,t,order,ix):
        self.X=bend(c,p,t,**spec)+displacement(c,value(cor,t))
        self.labels=c.labels;self.L=c.L;self.weights=c.weights
        if order is not None:
            self.V=t**order*c.V
            self.P=t**order*c.P[:,:,ix]
            self.dim=1+3*len(ix)
    def six(self,q):return self.X


def read(grid,p,cor,spec,tt,cfg,order=None,ix=None,whole=None,piece=Piece):
    C,B,R=grid
    ends=[piece(c,p,cor,spec,1.,order,ix) for c in (C,B)]
    if order is None:ax=anchor(*ends,R,None,cfg,False)
    else:
        ax,dD,rr,J=anchor(*ends,R,None,cfg,True)
        H=J.T@J;rhs=-J.T@rr
    radius=.1*ax['D'] if whole is None else np.nextafter(float(whole/10),np.inf)
    rows=[];cost=[]
    for t in tt:
        for leg,c in enumerate((C,B)):
            z=ends[leg] if t==1 else piece(c,p,cor,spec,t,order,ix)
            if order is None:r=physical(z,None,radius,cfg)
            else:
                r,rr,J,rt=physical(z,None,radius,cfg,True)
                J=J+.1*rt[:,None]*dD;H+=J.T@J;rhs-=J.T@rr
            if r['closest_distinct_sample']<1e-10:raise ValueError('two distinct material samples coincide')
            rows.append(dict(leg=leg,load=t,**r))
            cost.append(np.log1p(r['eta'])+.3*np.log1p(r['rms'])+
                cfg['curvature_weight']*np.log1p(max(0.,r['curvature_ratio']-1))+
                cfg['ball_weight']*max(0.,-r['ball_gap']))
    metrics=[max(r['eta'] for r in rows),max(r['curvature_ratio'] for r in rows),min(r['ball_gap'] for r in rows),
             ax['material_ratio_to_observed_D']]
    res=dict(anchor=ax,tau=radius,phases=rows,metrics=metrics,score=max(cost)+.22*np.mean(cost)+
        cfg['amplitude_weight']*max(0.,.3-metrics[3]))
    return res if order is None else (res,H,rhs)
