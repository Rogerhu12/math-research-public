"""Complete R910 finite world with the genuine enlarged hard disk, one short cone and two attached shoulders."""
from fractions import Fraction as Q
import numpy as np
from r859_material_two_jets_with_variations import Jet,lift,variable,dot
from r895_registered_shoulder_and_right_cone_world import (
    RegisteredShoulders,angular,bridge,collocation,physical_controls,rounded_controls,SIX)
from r895_rotational_outgoing_wing_and_released_material_cauchy_traces import (
    components,differences,measure,released_controls,traces,TE,CUT,RB,SIM,ZB)
from r895_exact_meridian_length_and_unit_speed_bounds import certify
from r895_unit_speed_spatial_shoulders import Shoulder,mul,sub
from r895_single_positive_length_and_complete_rounded_shoulder import RoundedShoulder
from r906_actual_R902_registered_target_cone_and_complete_shoulders import FiniteTurn
from r910_fixed_short_cone_and_complete_active_metric import T,EXTENSION,SHIFT


def radius_at(s):
    value=np.asarray(s.value,float)
    r=np.full_like(value,float(T))
    g=float(T+T**3/3)
    # Newton's positive branch is increasing in its right-hand side. The
    # starting radius is the tangent upper approximation on the short disk extension.
    r+=value/(1+float(T)**2)
    for _ in range(5):
        r-=(r+r*r*r/3-g-value)/(1+r*r)
    if np.max(abs(r+r*r*r/3-g-value))>4.e-15:
        raise ArithmeticError('Enneper arclength inversion failed')
    d=s-s.value
    v=1/(1+r*r)
    return lift(r)+v*d-r*v**3*d*d


def enneper(r,phi):
    sn,cs=phi.sincos()
    s3,c3=(3*phi).sincos()
    _,c2=(2*phi).sincos()
    return r*cs-r**3*c3/3,r*sn+r**3*s3/3,r*r*c2


def disk_rows(t,phi,clock):
    s=clock.at(variable(np.asarray(t,float)[:,None],(1,0,0)))
    # This function is also used in a smooth continuation of the warm field,
    # so allow that short extension past the exact hard interval in the numerical world.
    return enneper(radius_at(s),variable(np.asarray(phi,float)[None,:],(0,1,0)))


def hard(phi,inner):
    sn,cs=phi.sincos()
    if not inner:
        d=float(RB+SHIFT)
        return ((d*cs,d*sn,Jet(float(ZB))),(cs,sn,Jet(0.)),(Jet(0.),Jet(0.),Jet(0.)))
    q=radius_at(variable(float(EXTENSION),(1,0,0)))
    return traces(enneper(q,phi))


def exterior(t,phi):
    d=float(CUT/(1-Q.from_float(TE)))*(1-t)
    return components(float(RB+SHIFT)-float(SIM)*d,float(ZB)+float(SIM/10)*d**5,phi)


class WiderTurn(FiniteTurn):
    def evaluate(self,t,s,phi,edge,names,values,variations,hermite):
        seed=variable(TE,(1,0,0))
        cut_clock=self.clock.at(seed);m=float(cut_clock.at(1,0));mt=float(cut_clock.at(2,0))
        if m<=0:raise ArithmeticError('nonpositive common clock at the deep join')
        p,pt,ptt=traces(exterior(seed,phi))
        ps=tuple(v/m for v in pt)
        pss=tuple((a-mt*b)/(m*m) for a,b in zip(ptt,ps,strict=True))
        right=(p,ps,pss)
        left_delta=differences(edge,traces(self.base(variable(self.left,(1,0,0)),phi)))
        right_delta=differences(right,traces(self.base(variable(self.right,(1,0,0)),phi)))
        within=(s.value>=self.left)&(t.value<=TE)
        actual=s.where(within,self.left)
        y=(actual-self.left)/self.h
        v=self.base(actual,phi)
        adjust=hermite(left_delta,right_delta,self.h,y)
        tail=exterior(t,phi)
        disp=released_controls(t,(s-self.left)/self.h,phi,names,values,variations)
        body=tuple((a+b).where(t.value<=TE,c)+d for a,b,c,d in zip(v,adjust,tail,disp,strict=True))
        return body,dict(left_position_speed_bend_component_maxima=measure(left_delta),
                         right_position_speed_bend_component_maxima=measure(right_delta),
                         deep_cut_material_speed=m,deep_cut_material_acceleration=mt,
                         exact_unreleased_polynomial_tail_bound=self.record['unreleased_exact_outer_radial_Gram_relative_bound'],
                         finite_cell_and_released_material_scored_on_original_target=True)


class CompleteShoulders(RegisteredShoulders):
    def __init__(self,h,data,nr,na,method,sign,order):
        self.method,self.sign,self.order=method,sign,order
        self.book=h.book
        self.joined=data['port']
        self.law=data['target']
        self.clock=data['clock']
        self.cells,self.count=nr,na
        self.outer=WiderTurn(self,data['reference']) if method=='outgoing' else None
        self.clock_record=self.clock.record

    def material(self,t,phi,amplitude,shape=(),values=(),direction=(),da=0.,certification=None):
        # Fixed material tensors t x phi, with one true full parameter variation in every jet.
        if not (-.15<=amplitude<=.15) or len(set(map(tuple,shape)))!=len(shape):
            raise ValueError('wrong log amplitude or duplicate physical controls')
        if any(row[0] not in ('inner','outer') for row in shape):
            raise ValueError('different shoulder identity')
        tt=np.asarray(t,dtype=float);pp=np.asarray(phi,dtype=float)
        if tt.ndim!=1 or pp.ndim!=1 or not len(tt) or not len(pp):
            raise ValueError('nonempty separate radial and angular vectors required')
        c=self.clock
        tjet=variable(tt[:,None],(1,0,0))
        s=c.at(tjet)
        angle=variable(pp[None,:],(0,1,0));sn,cs=angle.sincos()
        key=[self.joined.port_id,self.cells,self.count,float(amplitude),str(c.left),str(c.right),str(c.d0),self.joined.zcut]
        rec=self.book.unit('R910_true_short_cone_on_new_radius_shared_finite_rings',key,
                lambda:collocation(self.joined,c,amplitude,self.cells,self.count))
        ajet=Jet(coefficients={(0,0,0):0.,(0,0,1):float(da)})
        ends=[];errors=[]
        for j in range(self.cells+1):
            edge,deb=angular((rec['real'][:,:,j],rec['imag'][:,:,j]),angle,ajet)
            ends.append(edge);errors.append(deb)
        left,right=float(c.left),float(c.right)
        inside=(s.value>=left)&(s.value<=right)
        disk=s.value<=float(EXTENSION)
        bounded=s.where(disk,0.)
        out=enneper(radius_at(bounded),angle)
        seals={}
        for side,start,endpoints,length,mask in (
                ('inner',float(EXTENSION),(hard(angle,True),ends[0]),left-float(EXTENSION),((~disk)&(s.value<left))),
                ('outer',right,(ends[-1],hard(angle,False)),float(c.total)-right,s.value>right)):
            if not np.any(mask):continue
            if side=='outer' and self.outer is not None:
                pos,seals[side]=self.outer.evaluate(tjet,s,angle,ends[-1],shape,values,direction,bridge)
                out=tuple(z.where(mask,w) for z,w in zip(pos,out,strict=True))
                continue
            d=sub(endpoints[1][0],endpoints[0][0])
            frac=(1-dot(d,d).sqrt()/length)/160
            unit_angle=(-sn,cs,Jet(0.))
            if self.method=='hodograph':
                fractions,bows=physical_controls(side,shape,values,direction,angle,frac)
                shoulder=Shoulder(*endpoints,length,unit_angle,turn_fractions=fractions,bows=bows)
            else:
                rates,roll=rounded_controls(side,shape,values,direction,angle)
                shoulder=RoundedShoulder(*endpoints,length,unit_angle,rate_logs=rates,roll=roll,
                                         bow_sign=self.sign,n=self.order)
            u=(s-start).where(mask,0.)
            if side=='outer':
                u=Jet(coefficients={**u.c,(0,0,0):np.where(tt[:,None]==1.,length,u.value)})
            pos,seals[side]=shoulder.at(u)
            if certification is not None and self.method in ("rounded","outgoing"):
                seals[side]["meridian_bounds"]=certify(self.book,shoulder,[side,key],**certification)
            out=tuple(z.where(mask,w) for z,w in zip(pos,out,strict=True))
        for j in range(self.cells):
            a,b=rec['radial'][j:j+2]
            mask=inside&(s.value>=a)&((s.value<b) if j+1<self.cells else (s.value<=b))
            if not np.any(mask):continue
            u=((s-a)/(b-a)).where(mask,0.)
            pos=bridge(ends[j],ends[j+1],b-a,u)
            out=tuple(z.where(mask,w) for z,w in zip(pos,out,strict=True))
        ref=np.broadcast_to(0.,(len(tt),len(pp)))
        def rows(k):
            return np.stack([np.stack([v.at(i,j,k)+ref for v in out],axis=-1) for i,j in SIX])
        return dict(six=rows(0),column=rows(1),shoulder_records=seals,shared_ring_normalization=errors,
              native_inverse_residual=rec['inverse_residual'],minimum_native_C=rec['minimum_C'],
              minimum_native_H=rec['minimum_H'],original_target_must_be_read_separately=True)

