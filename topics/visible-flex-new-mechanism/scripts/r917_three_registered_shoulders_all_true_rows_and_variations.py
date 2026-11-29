"""Attach one retained warm field to both true Enneper pieces and differentiate all new rows."""
import numpy as np
from r851_native_paid_book import aid
from r859_material_two_jets_with_variations import Jet,variable
from r884_two_full_shoulders_one_registered_position import material_gram
from r884_whole_changed_shell_and_all_mixed_observations import local_gram_qualifier
from r884_inherited_and_new_material_rows import new_rows as original_R893_rows
from r895_two_registered_worlds_and_all_shape_columns import phase_weight
from r895_rotational_outgoing_wing_and_released_material_cauchy_traces import smooth
from r910_complete_short_cone_and_two_spatial_shoulders import enneper,radius_at,SIX
from r917_tilted_annulus_and_exact_three_connector_material import EXTENSION,SHIFT,RING_START,RING_END
from r917_two_Enneper_fields_and_three_registered_shoulders import tilted_at


def radial_product(base,gate):
    """All six t,phi jets, with any trailing directions preserved."""
    channels=[]
    for i in range(3):
        v=np.asarray(gate.at(i,0),dtype=float)
        channels.append(v.reshape(v.shape+(1,)*(base.ndim-1-v.ndim)))
    h,ht,htt=channels
    return np.stack([h*base[0],h*base[1]+ht*base[0],h*base[2],
        h*base[3]+2*ht*base[1]+htt*base[0],h*base[4]+ht*base[2],h*base[5]])


def warm_transport(clock,t,p,body,columns):
    x=variable(t[:,None],(1,0,0))
    ang=variable(p[None,:],(0,1,0))
    s=clock.at(x)
    inner=smooth((s-float(EXTENSION))/.055)
    outer=smooth((s-.1)/.6)
    r=radius_at(s.where(s.value<float(EXTENSION)+.056,0.))
    core=enneper(r,ang)
    si,co=ang.sincos()
    er=(co,si,Jet(0.))
    fixed=[(1-inner)*a+float(SHIFT)*outer*b for a,b in zip(core,er,strict=True)]
    shape=(len(t),len(p))
    six=np.stack([np.stack([np.broadcast_to(a.at(i,j),shape) for a in fixed],axis=-1) for i,j in SIX])
    base=six+radial_product(body,inner)
    old_columns=radial_product(columns,inner)
    a,b=float(RING_START),float(RING_END);h=.05
    blend=smooth((s-(a-h))/h)*smooth(((b+h)-s)/h)
    annulus=tilted_at(s.where((s.value>=a-h)&(s.value<=b+h),a),ang)
    ring=np.stack([np.stack([np.broadcast_to(v.at(i,j),shape) for v in annulus],axis=-1) for i,j in SIX])
    return radial_product(base,1-blend)+radial_product(ring,blend),radial_product(old_columns,1-blend)


def rows(book,model,joined,q,a,b,k,sc,t,p,cols,level,phase):
    old,old_a,old_b,values=joined.split(q);free=len(q)-10;factor=phase_weight(phase)
    if any(i<0 or i>free+1 for i in cols) or not 0<=b<=1:raise ValueError('invalid independent coordinates')
    oldcols=[i for i in cols if i<338]
    # Exactly the original R893 field key, including the original amplitude at this actual phase.
    key=[level,joined.original.port_id,aid(old),float(old_a*factor),float(old_b),k,sc,aid(t),aid(p),list(oldcols)]
    parent=book.unit('R884_registered_parent_and_cone_all_literal_six_and_requested_columns',key,
                     lambda:original_R893_rows(model,joined.original,old,old_a*factor,old_b,k,sc,t,p,oldcols))
    base,dc=warm_transport(joined.clock,np.asarray(t),np.asarray(p),parent['body'],parent['direction'])
    old_target=parent['source']
    target=np.asarray([joined.world.law.point(book,v,z) for v,z in zip(t,old_target,strict=True)])
    need_world=b!=0 or free+1 in cols
    native=joined.meridians(t,p,a,values) if need_world else None
    delta=native['six']-base if need_world else None
    body=base if b==0 else native['six'] if b==1 else base+b*delta
    directions=[]
    for i in cols:
        if i<338:directions.append(dc[...,oldcols.index(i)]*((1.-b)*(factor if i==336 else 1.)))
        elif i==free+1:directions.append(delta)
        elif b==0:directions.append(np.zeros_like(base))
        elif joined.two_phase and i==joined.endpoint_column:
            directions.append((1-factor)*b*joined.meridians(t,p,a,values,'amplitude')['column'])
        else:
            parameter='amplitude' if i==free else i-338
            directions.append(b*joined.meridians(t,p,a,values,parameter)['column'])
    d=np.stack(directions,axis=-1) if cols else np.empty(base.shape+(0,))
    g,j=material_gram(body,d,target[:,0].mean(axis=1),target[:,1].mean(axis=1))
    return dict(original_parent_source=old_target,original_parent_gram=parent['rows'],body=body,direction=d,rows=g,columns=j,
                qualifier=local_gram_qualifier(body,target[:,0],target[:,1]),source=target,
                parent_inverse_proofs=parent['old_inverse_proofs'])


def field(book,model,joined,q,a,b,k,sc,t,p,cols,level_key,phase):
    key=[level_key,joined.port_id,aid(q),float(a),float(b),k,sc,aid(t),aid(p),list(cols),float(phase)]
    return book.unit('R917_new_material_three_bridges_tilted_ring_and_all_physical_columns',key,
                lambda:rows(book,model,joined,q,a,b,k,sc,t,p,cols,level_key,phase))
