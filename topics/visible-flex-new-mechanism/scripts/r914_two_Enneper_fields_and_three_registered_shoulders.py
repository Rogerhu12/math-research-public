"""A single Cartesian world with three registered shoulder fields and a tilted Enneper annulus."""
import numpy as np
from r859_material_two_jets_with_variations import Jet,lift,variable,dot
from r895_registered_shoulder_and_right_cone_world import (
    RegisteredShoulders,angular,bridge,collocation,physical_controls,rounded_controls,SIX)
from r895_rotational_outgoing_wing_and_released_material_cauchy_traces import traces
from r895_exact_meridian_length_and_unit_speed_bounds import certify
from r895_unit_speed_spatial_shoulders import Shoulder,sub
from r895_single_positive_length_and_complete_rounded_shoulder import RoundedShoulder
from r910_complete_short_cone_and_two_spatial_shoulders import WiderTurn,enneper,hard,radius_at
from r914_tilted_annulus_and_exact_three_connector_material import (
    RM,RP,SCALE,HEIGHT,COS,SIN,EXTENSION,RING_START,RING_END,L1,L2)


def tilted_at(s,angle):
    # A true two-sided continuation is used on a narrow window solely to attach
    # the retained warm spatial field. The actual ring endpoints use the given r.
    y=np.asarray(s.value,dtype=float)
    a=float(RM);scale=float(SCALE)
    displacement=(y-float(RING_START))/scale
    target=a+a**3/3+displacement
    r=a+displacement/(1+a*a)
    for _ in range(5):r-=(r+r**3/3-target)/(1+r*r)
    r=np.where(y==float(RING_START),a,np.where(y==float(RING_END),float(RP),r))
    if np.max(abs(r+r**3/3-target))>8.e-16:raise ArithmeticError('tilted ring inverse failed')
    variation=s-s.value;inv=1/(1+r*r)
    rjet=lift(r)+(inv/scale)*variation-(r*inv**3/scale**2)*variation*variation
    x,y,z=enneper(rjet,angle)
    cs,sn=float(COS),float(SIN)
    return scale*(cs*x+sn*z),scale*y,float(HEIGHT)+scale*(-sn*x+cs*z)


def ring_frame(s,angle):
    return traces(tilted_at(variable(float(s),(1,0,0)),angle))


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
        if not (0.<amplitude<=.15) or len(set(map(tuple,shape)))!=len(shape):
            raise ValueError('wrong log amplitude or duplicate physical controls')
        if any(row[0] not in ('inner','middle','outer') for row in shape):
            raise ValueError('different shoulder identity')
        tt=np.asarray(t,dtype=float);pp=np.asarray(phi,dtype=float)
        if tt.ndim!=1 or pp.ndim!=1 or not len(tt) or not len(pp):
            raise ValueError('nonempty separate radial and angular vectors required')
        c=self.clock
        tjet=variable(tt[:,None],(1,0,0))
        s=c.at(tjet)
        angle=variable(pp[None,:],(0,1,0));sn,cs=angle.sincos()
        key=[self.joined.port_id,self.cells,self.count,float(amplitude),str(c.left),str(c.right),str(c.d0),self.joined.zcut]
        rec=self.book.unit('R914_positive_log_cone_at_the_shared_outer_radius',key,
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
        rstart,rend=float(RING_START),float(RING_END)
        ring=(s.value>=rstart)&(s.value<=rend)
        region=tilted_at(s.where(ring,rstart),angle)
        out=tuple(z.where(ring,w) for z,w in zip(region,out,strict=True))
        begin=ring_frame(RING_START,angle);end=ring_frame(RING_END,angle)
        seals={}
        for side,start,endpoints,length,mask in (
                ('inner',float(EXTENSION),(hard(angle,True),begin),float(L1),((~disk)&(s.value<rstart))),
                ('middle',rend,(end,ends[0]),float(L2),((s.value>rend)&(s.value<left))),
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

