"""Signed shooting rows of the R861 normal-geodesic problem with recoverable RK steps."""
import numpy as np
from r851_native_paid_book import aid
from r859_material_two_jets_with_variations import Jet,lift,variable
from r859_two_ended_periodic_angular_transport import outer_angle
from r861_true_spatial_normal_geodesic_connection import operands,physical_sections
from r861_fixed_arclength_reference_and_error import chart_radius


def signed_angle(eta,band):
    """Exact angle for direct shooting, or a C8 saturating auxiliary coordinate.

    Its full geodesic-curvature defect remains an equation at every observation.
    A continuous zero starting at zero cannot leave the identity subinterval.
    """
    if band is None:return eta,lift(1.)
    onset,width=band
    if onset<=0 or width<=0 or onset+width>=np.pi/2:
        raise ValueError('invalid bounded-angle corridor')
    sign=np.where(eta.value>=0.,1.,-1.);outside=abs(eta.value)>onset
    y=(sign*eta-onset).where(outside,0.)
    g=(1+(y/width)**8).log()
    angle=(sign*(onset+y*(-g/8).exp())).where(outside,eta)
    return angle,(-9*g/8).exp()


def stage(book,world,q,v,state,cols,side,band,min_cos,observe):
    s,eta,length,jacobi,jacobi_l=state
    angle,dslope=signed_angle(eta,band)
    sn,cs=angle.sincos()
    if np.any(~np.isfinite(cs.value)) or np.min(cs.value)<=min_cos:
        i=int(np.argmin(cs.value))
        raise ValueError('actual geodesic raw-radius cosine guard v=%r ray=%d theta=%r cos=%r'%
                         (v,i,float(angle.value.reshape(-1)[i]),float(cs.value.reshape(-1)[i])))
    k,slope,H,A,B,rootG,K=operands(book,world,q,v,s,cols,side)
    sv=k+slope*sn/cs;ev=A+B*sv;lv=H/cs
    if np.min(lv.value)<=0:raise ValueError('nonpositive actual forward arclength')
    observables=None
    if observe:
        observables=physical_sections((s,angle,length),(rootG,cs,sn,H))
        observables.update(geodesic_curvature=(dslope-1)*ev/lv,original_tangent_angle=eta,
                           signed_spatial_gaussian=K,jacobi_by_curvature=jacobi,
                           independent_Jacobi_difference=jacobi-observables['signed_circumferential_Jacobi'])
    return (sv,ev,lv,lv*jacobi_l,-lv*K*jacobi),observables


def plus(state,derivative,scale):
    return tuple(x+scale*d for x,d in zip(state,derivative,strict=True))


def encode(field,n,width):
    base=np.zeros((len(field),3,n));columns=np.zeros((len(field),3,n,width))
    for i,z in enumerate(field):
        for j in range(3):
            base[i,j]=np.broadcast_to(z.at(0,j),(n,1))[:,0]
            columns[i,j]=np.broadcast_to(z.at(0,j,1),(n,width))
    return dict(base=base,columns=columns)


def decode(data):
    width=data['columns'].shape[-1];field=[]
    for values,der in zip(data['base'],data['columns'],strict=True):
        c={}
        for j in range(3):
            c[0,j,0]=values[j,:,None]/(2 if j==2 else 1)
            if width:c[0,j,1]=der[j]/(2 if j==2 else 1)
        field.append(Jet(coefficients=c))
    return tuple(field)


def step(book,world,q,a,b,state,cols,band,min_cos):
    mid=a+(b-a)/2;h=b-a
    f=lambda t,y,side:stage(book,world,q,t,y,cols,side,band,min_cos,False)[0]
    k1=f(a,state,'right');k2=f(mid,plus(state,k1,h/2),'right')
    k3=f(mid,plus(state,k2,h/2),'right');k4=f(b,plus(state,k3,h),'left')
    return tuple(y+h*(ka+2*kb+2*kc+kd)/6 for y,ka,kb,kc,kd in zip(state,k1,k2,k3,k4,strict=True))


def shooting(book,world,q,cols,knots,angles,table,band,min_cos):
    """All angular modes on a complete physical launch grid, including constant endpoint terms."""
    n=len(angles);w=len(cols);qtag=aid(q)
    if n<3 or knots[0]!=0 or knots[-1]!=1 or np.any(np.diff(knots)<=0):
        raise ValueError('incomplete full material shooting interval')
    phi=variable(np.asarray(angles)[:,None],(0,1,0))
    T=.75
    init=encode((phi,Jet(0.),Jet(0.),Jet(T*(1+T*T)),Jet((1+3*T*T)/(1+T*T))),n,w)
    current=init;lin=[];colsout=[];witness=[];path=[];end=None
    tok=[qtag,aid(np.asarray(angles)),list(cols),band,float(min_cos)]
    for i,v0 in enumerate(knots):
        v=float(v0);state=decode(current);side='left' if i==len(knots)-1 else 'right'
        ident=[*tok,v,aid(current['base']),aid(current['columns'])]
        path.append(dict(values=current['base'][:,0].copy(),columns=current['columns'][:,0].copy(),
                         angle_base=current['base'][[0,2],1:].copy(),
                         angle_columns=current['columns'][[0,2],1:].copy()))
        def read():
            _,z=stage(book,world,q,v,state,cols,side,band,min_cos,True)
            tar=chart_radius(table,z['length'])
            sec=z['signed_circumferential_Jacobi']
            raw=[(sec-tar)/tar,z['geodesic_first_variation_error']/tar,
                 z['geodesic_curvature']*tar]
            if i==len(knots)-1:
                L=table['arclength_knots'][-1]
                raw.extend((z['length']/L-1,outer_angle(z['raw_angle'])-phi,z['angle']))
            rr=np.array([np.broadcast_to(u.value,(n,1))[:,0] for u in raw])
            dd=np.array([np.broadcast_to(u.at(0,0,1),(n,w)) for u in raw])
            hi=int(np.argmax(abs(rr[0])))
            geo={}
            for name in ('signed_circumferential_Jacobi','geodesic_first_variation_error',
                         'upward_raw_graph_cosine','raw_transverse_height','launch_angular_derivative',
                         'jacobi_by_curvature','independent_Jacobi_difference','signed_spatial_gaussian'):
                arr=np.broadcast_to(z[name].value,(n,1))[:,0]
                geo[name]=[float(np.min(arr)),float(np.max(arr))]
            return dict(R=rr,J=dd,range=geo,worst_radius_index=hi,worst_signed_radius=float(rr[0,hi]),
                        at_outer=(i==len(knots)-1),reference_radius=np.broadcast_to(tar.value,(n,1))[:,0])
        try:
            record=book.unit('R861_all_signed_actual_geodesic_circle_rows',ident+[side],read)
            # The finite least-squares sum uses the same composite trapezoid in the
            # raw radial coordinate on every launch. All endpoint terms are unscaled.
            vol=((knots[1]-v)/2 if i==0 else (v-knots[-2])/2 if i==len(knots)-1
                 else (knots[i+1]-knots[i-1])/2)
            weights=np.ones(len(record['R']))/np.sqrt(n);weights[:3]*=np.sqrt(vol)
            lin.append((weights[:,None]*record['R']).reshape(-1))
            colsout.append((weights[:,None,None]*record['J']).reshape(record['R'].size,w))
            witness.append(dict(v=v,**record['range'],peak=record['worst_signed_radius'],ray=record['worst_radius_index']))
            if record['at_outer']:
                end=record['R'][3:].copy()
                break
            b=float(knots[i+1])
            current=book.unit('R861_complete_normal_ray_RK_state_on_one_actual_strip',
                        ident+[b],lambda:encode(step(book,world,q,v,b,state,cols,band,min_cos),n,w))
        except (ArithmeticError,ValueError,FloatingPointError) as error:
            return dict(complete=False,q=qtag,band=band,last_stored_raw_v=v,
                        reason=repr(error),partial_rows=lin,partial_columns=colsout,circles=witness,
                        last_stored_state=current)
    R=np.concatenate(lin);J=np.concatenate(colsout,axis=0)
    if not np.isfinite(R).all() or not np.isfinite(J).all():
        raise ArithmeticError('nonfinite full shooting rows')
    return dict(complete=True,q=qtag,band=band,R=R,J=J,circles=witness,
                raw_path=path,all_outer_length_lift_and_angle=end,reference_error=table['uniform_reference_error'],
                final_state=current)
