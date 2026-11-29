"""Continuous material cover for R934. Exact angular action transports the same three inequalities to every time."""
from fractions import Fraction as Q
from r894_certified_mass_energy_on_registered_tangent_boxes import I,hull,interval,PI
from r932_enclose_the_actual_r925_cartesian_six_on_a_material_cell import zero,one,T,END
from r932_enclose_the_extended_actual_ports_and_cartesian_shell import source
from r932_verify_the_whole_time_Lie_bound_and_actual_short_orbit import psd,curvature_form
from r934_fixed_registered_orbit_metric_and_boundary_scattering import (
    LEFT,RIGHT,breaks,target,extra_speed,exact_angular_rule,dot,norm2,physical,pack)
from r932_actual_released_waist_and_asymmetric_grips_closed_shell_search import continuous
from r885_complete_named_scientific_operands import raw,sha


def tensor(y):
    _,u,v,uu,uv,vv=y
    return ([norm2(u),dot(u,v),norm2(v)],
            [2*dot(u,uu),dot(uu,v)+dot(u,uv),2*dot(v,uv)],
            [2*dot(u,uv),dot(uv,v)+dot(u,vv),2*dot(v,vv)])


def target_radial(frozen,patch,a,b):
    E,B,C,m=target(frozen,patch,a,b)
    dr=[zero,zero,zero]
    for p,w in exact_angular_rule(frozen):
        field=physical(frozen,patch,a,b,p,p)
        _,dt,_=tensor(field)
        dr=[y+w*z for y,z in zip(dr,dt,strict=True)]
    h=extra_speed(a,b,frozen)
    if h.hi>0 or (a==b and LEFT<a<RIGHT and Q(frozen['meridian_excess'])>0):
        x=(hull(a,b)-LEFT)/(RIGHT-LEFT);z=x*(1-x)
        dh=Q(frozen['meridian_excess'])*420*z.sq()*(1-2*x)/(RIGHT-LEFT)**2
        # Re-enclose the *original* positive m; subtracting two wide copies of h is avoidable.
        raw_m=target(dict(frozen,meridian_excess='0'),patch,a,b)[3]
        ratio=B/C
        dm=(dr[0]-2*ratio*dr[1]+ratio.sq()*dr[2])/(2*raw_m)
        dr[0]+=2*(dm*h+m*dh)
    return [E,B,C],dr


def intersect(x,y):
    a=max(x.lo,y.lo);b=min(x.hi,y.hi)
    if a>b:raise ValueError('disjoint independent enclosures of one physical tensor component')
    return I(a,b)


def rays(d,g,eps):
    # A strict failure for one material vector at the actual center excludes this *candidate*.
    for a,b in ((1,0),(0,1),(1,1),(1,-1),(1,2),(1,-2)):
        q=[a*a,2*a*b,b*b]
        val=dot(q,d);ref=dot(q,g)
        if val.lo>eps*ref.hi or -val.hi>eps*ref.hi:
            return dict(direction=[a,b],signed_difference=pack(val),reference=pack(ref))
    return None


def cell(frozen,labels,q,box,eps):
    a,b,p,s=box;t=(a+b)/2;z=(p+s)/2;patch='bridge' if b<=T else 'return'
    if a<T<b:raise ValueError('spanning material interface')
    args=(labels,q,frozen['port'])
    Y=source(patch,box,*args);center=source(patch,(t,t,z,z),*args)
    g,gt,gp=tensor(Y);g0=tensor(center)[0]
    M,mt=target_radial(frozen,patch,a,b)
    ref=list(target(frozen,patch,t,t)[:3])
    dx=hull(a-t,b-t);da=2*PI*hull(p-z,s-z)
    at=[v-w for v,w in zip(g0,ref,strict=True)]
    residual=[intersect(v-w,base+(vt-wt)*dx+vp*da)
              for v,w,base,vt,wt,vp in zip(g,M,at,gt,mt,gp,strict=True)]
    bound=all(psd([eps*m+sign*h for m,h in zip(M,residual,strict=True)]) for sign in (-1,1))
    metric,second=curvature_form(Y)
    kk=Q(111,10);lam=Q(501,500)
    curvature=all(psd([v+sign*e/kk for v,e in zip(metric,second,strict=True)]) for sign in (-1,1))
    length=True
    if any(q):
        G=tensor(source(patch,box,labels,[0]*len(q),frozen['port']))[0]
        length=psd([lam**2*u-v for u,v in zip(G,metric,strict=True)])
    return dict(box=list(map(str,box)),target=[pack(y) for y in M],
                centered_residual=[pack(y) for y in residual],center_witness=rays(at,ref,eps),
                all_time_relative=bound,two_sided_curvature=curvature,metric_length_upper=length)


def children(box):
    a,b,p,s=box;t=(a+b)/2;z=(p+s)/2
    return ((a,t,p,z),(a,t,z,s),(t,b,p,z),(t,b,z,s))


def cover(book,state,frozen,labels,q,epsilon,config,receipt,save):
    eps=Q(epsilon);q=list(map(Q,q));n=int(config['sectors'])
    identity=[sha(raw(frozen)),list(map(list,labels)),list(map(str,q)),str(eps),n,int(config['depth'])]
    if n<1 or not 0<eps<1:raise ValueError('invalid coverage policy')
    if not state:
        us=breaks();ps=[Q(j,n) for j in range(n+1)]
        state.update(identity=identity,pending=[[list(map(str,(a,b,p,s))),0]
            for a,b in zip(us[:-1],us[1:],strict=True) for p,s in zip(ps[:-1],ps[1:],strict=True)],
            unresolved=[],covered=[],strict=None)
        save()
    if state['identity']!=identity:raise ValueError('changing a previously verified material or physical candidate')
    for _ in range(config['quota']):
        if not state['pending'] or state['strict']:break
        boxstr,depth=state['pending'][0];box=tuple(map(Q,boxstr))
        def work():
            try:return cell(frozen,labels,q,box,eps)
            except ArithmeticError as e:return dict(unresolved=str(e))
        val=book.unit('R934_cell_of_same_target_three_Gram_rows_both_curvatures_and_length',
                      [identity[:4],boxstr],work)
        state['pending'].pop(0)
        if val.get('center_witness'):state['strict']=dict(box=boxstr,threshold=str(eps),witness=val['center_witness'])
        if all(val.get(k) for k in ('all_time_relative','two_sided_curvature','metric_length_upper')):
            state['covered'].append(boxstr)
        elif depth>=config['depth'] or state['strict']:state['unresolved'].append(boxstr)
        else:state['pending'].extend([list(map(str,z)),depth+1] for z in children(box))
        save()
    def area(box):
        a,b,p,s=map(Q,box);return (b-a)*(s-p)
    received=sum(map(area,state['covered']),Q(0))
    remaining=sum(map(area,state['unresolved']),Q(0))+sum((area(b) for b,d in state['pending']),Q(0))
    if received+remaining!=END:raise ValueError('coverage partition lost a physical box')
    good=(not state['pending'] and not state['unresolved'] and not state['strict'] and received==END)
    state['parameter_area']=str(received)
    state['full_fixed_target_all_time_gram']=bool(good)
    # R932 continuous is a geometric estimate for these same two closed solids and a fixed-cap
    # action. Its proof only needs the curvature and length bounds, plus the actual position budget.
    result=continuous(book,dict(q=[0,0,0,*q],proof={'whole_all_time_gram_and_curvature':bool(good)}),receipt)
    state['complete_closed_geometry']=result
    save()
