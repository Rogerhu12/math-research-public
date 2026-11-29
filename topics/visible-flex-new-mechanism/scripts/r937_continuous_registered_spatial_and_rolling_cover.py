"""Directed coverage of the same R937 target, original-to-new lengths and signed reach for the full family."""
from fractions import Fraction as Q
from r894_certified_mass_energy_on_registered_tangent_boxes import I,PI,hull
from r932_enclose_the_extended_actual_ports_and_cartesian_shell import source as old_source
from r932_verify_the_whole_time_Lie_bound_and_actual_short_orbit import psd,curvature_form
from r934_continuous_same_target_and_closed_geometry import tensor,intersect,rays,children
from r934_fixed_registered_orbit_metric_and_boundary_scattering import breaks as original_cuts
from r937_directed_two_open_collars_and_frozen_target import (
    source,tensor_data,START,SPAN,END,T,A,norm2)


def cuts():
    return sorted(set(original_cuts()+[START+SPAN*A,START+2*SPAN*A,
          END-A*(END-T),END-2*A*(END-T),END-3*A*(END-T)]))


def closed_geometry(whole,delta,receipt):
    s=receipt['selected'];d=delta
    Rc=Q(94,1000);lam=Q(501,500);k=Q(111,10)
    D=Q(s['diameter_upper'])+2*d
    r=3*D/100
    a=Q(145,100)
    setup=(Q(s['reference_normal_radius'])>Rc and k*r<1 and
        r+d<Q(99,100)*Rc and 2*a*Rc*lam*k<PI.lo and
        a-a**3/6+a**5/120-a**7/5040>Q(99,100))
    area=(4*PI.hi*Q(164,100)**3/3)/(2*Q(9,100))
    change=2*d*area+8*PI.hi*d**3/3;mx=Q(s['unmarked_mx_lower'])-Q(155,100)*change
    micro=4*PI.hi*Q(2,1000)**2*Q(1,10**15)
    I0=4*(mx*Q(s['added_cap_horizontal_x_moment_lower'])-(32+Q(155,100)*change)*micro)/(16+change)
    rigid=min(Q(1,10000),I0/(9*(2*area+8*PI.hi*Q(1,10000)**2/3)))
    held=Q(s['opposing_waist_lower'])-d
    rolling=whole and setup
    return dict(continuous_two_sided_reach=bool(rolling),radius=str(r),diameter=str(D),
        displacement_from_public_R932=str(d),held_lower=str(held),grip=s['grip'],
        rigid_lower=str(rigid) if rolling and d<=Q(1,2000) and area<105 and rigid>0 else None,
        geometry_pass=bool(rolling and held>3*D/10 and Q(s['grip'])>D/5),
        zero_shape_automatically_qualified=False)


def cell(frozen,labs,values,box,eps):
    a,b,p,q=box;t=(a+b)/2;z=(p+q)/2;patch='bridge' if b<=T else 'return'
    center=(t,t,z,z);ports=frozen['port']
    Y=source(patch,box,labs,values,ports);Y0=source(patch,center,labs,values,ports)
    old=old_source(patch,box,[],[],ports);old0=old_source(patch,center,[],[],ports)
    g,gt,gp=tensor(Y);g0=tensor(Y0)[0];oldg=tensor(old)[0]
    M,Mt,_=tensor_data(frozen,patch,a,b);M0=tensor_data(frozen,patch,t,t)[0]
    dt=hull(a-t,b-t);dp=2*PI*hull(p-z,q-z)
    c=[v-u for v,u in zip(g0,M0,strict=True)]
    v=[intersect(u-w,h+dt*(j-k)+dp*l) for u,w,h,j,k,l in zip(g,M,c,gt,Mt,gp,strict=True)]
    reg,second=curvature_form(Y);K=Q(111,10);lam=Q(501,500)
    roll=(all(psd([a+sign*b/K for a,b in zip(reg,second,strict=True)]) for sign in (-1,1)) and
          psd([lam**2*a-b for a,b in zip(oldg,reg,strict=True)]))
    metric=all(psd([eps*a+sign*b for a,b in zip(M,v,strict=True)]) for sign in (-1,1))
    deviation=[]
    for i in range(3):
        h=Y0[0][i]-old0[0][i]+dt*(Y[1][i]-old[1][i])+dp*(Y[2][i]-old[2][i])
        deviation.append(intersect(h,Y[0][i]-old[0][i]))
    return dict(metric=metric,roll=roll,delta=str(norm2(deviation).sqrt().hi),
                witness=rays(c,M0,eps),box=list(map(str,box)))


def cover(frozen,labs,q,eps,rule,reference,state,save):
    eps=Q(eps);q=list(map(Q,q));n=rule['sectors']
    if not state:
        p=[Q(i,n) for i in range(n+1)];t=cuts()
        state.update(pending=[[list(map(str,(a,b,s,r))),0] for a,b in zip(t[:-1],t[1:],strict=True)
            for s,r in zip(p[:-1],p[1:],strict=True)],covered=[],inconclusive=[],witness=None)
        save()
    for _ in range(rule['quota']):
        if not state['pending'] or state['witness']:break
        key,k=state['pending'][0];box=tuple(map(Q,key))
        try:r=cell(frozen,labs,q,box,eps)
        except ArithmeticError as e:r={'failure':str(e)}
        state['pending'].pop(0)
        if r.get('witness'):state['witness']=r
        if r.get('metric') and r.get('roll'):state['covered'].append(r)
        elif state['witness'] or k>=rule['depth']:state['inconclusive'].append(dict(box=key,result=r))
        else:state['pending'].extend([list(map(str,y)),k+1] for y in children(box))
        save()
    def area(key):
        a,b,p,q=map(Q,key);return (b-a)*(q-p)
    true=sum((area(h['box']) for h in state['covered']),Q(0))
    total=true+sum((area(h['box']) for h in state['inconclusive']),Q(0))+sum((area(key) for key,n in state['pending']),Q(0))
    if total!=END:raise ValueError('incomplete parameter partition')
    good=true==END and not state['inconclusive'] and not state['pending'] and not state['witness']
    # Old-to-new seed displacement in the two short collars is proved in the R937 source note.
    d0=Q(1,65536)+Q(7,100)*sum(map(abs,q))
    d=min(d0,max(Q(h['delta']) for h in state['covered'])) if good else d0
    state.update(covered_parameter_area=str(true),whole_fixed_metric_and_shape=good,
                 closed_shell=closed_geometry(good,d,reference))
    save()
