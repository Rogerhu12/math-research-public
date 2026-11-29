"""Paid strict orbit witnesses and a complete rational partition of the physical free region."""
from fractions import Fraction as Q
import numpy as np
from r894_certified_mass_energy_on_registered_tangent_boxes import I,PI,interval
from r930_directed_full_orbit_gram_and_corrected_curvatures import Map,cell,minors,hull_text


def box_text(parts):return list(map(str,parts))


def witness_list(O,W,level):
    # Floating observations only select physical rational test labels.
    z=W.orbit(O.x[:,None],O.p[None,:],0.)['six']
    V=z[...,1:3,:];g=V@V.swapaxes(-1,-2)
    yy=O.x;pp=O.p/(2*np.pi);v=[]
    for a,b in ((1,0),(0,1),(1,1),(1,-1)):
        h=a*a*g[...,0,0]+2*a*b*g[...,0,1]+b*b*g[...,1,1]
        lo=np.argmin(h,axis=-1);hi=np.argmax(h,axis=-1);row=np.arange(len(yy))
        i=int(np.argmax(h[row,hi]/h[row,lo]))
        v.append(box_text((Q(float(yy[i])),Q(float(pp[lo[i]])),Q(float(pp[hi[i]])))))
    return list(dict.fromkeys(tuple(x) for x in v))


def gram_entry(book,world,key,y,t):
    token=[key,*box_text((y.lo,y.hi,t))]
    def make():
        try:return dict(gram=[hull_text(v) for v in world.orbit_gram(y,t)])
        except (ArithmeticError,ValueError) as e:return dict(unresolved=str(e))
    v=book.unit('R930_directed_single_orbit_gram_rational_labels',token,make)
    if 'gram' not in v:raise ArithmeticError(v['unresolved'])
    return tuple(I(Q(a),Q(b)) for a,b in v['gram'])


def select_witness(book,O,W,world,tag,tol):
    def select():return witness_list(O,W,O.id)
    labs=book.unit('R930_ranked_angular_pairs_of_actual_independent_Gram_directions',[tag,O.id],select)
    rows=[]
    for y,l,h in labs:
        def certify():
            try:
                A=gram_entry(book,world,tag,interval(Q(y)),Q(l))
                B=gram_entry(book,world,tag,interval(Q(y)),Q(h))
            except ArithmeticError as e:return dict(unresolved=str(e))
            v=[minors(tuple((1+tol)*x-(1-tol)*z for x,z in zip(G,H,strict=True)))
               for G,H in ((A,B),(B,A))]
            return dict(signed_minors=[[hull_text(a) for a in u] for u in v],
                        ruled_out=any(a.hi<0 for u in v for a in u))
        z=book.unit('R930_two_angles_preclude_any_common_material_matrix_at_one_radius',
                    [tag,y,l,h,str(tol)],certify)
        rows.append(dict(labels=[y,l,h],result=z))
        if z.get('ruled_out'):break
    return rows


def corrected_moments(move):
    # Absolute quantities refer to the true enclosed volume before adding
    # the common stationary height graphs. All uses require the full reach test.
    r=Q(9,100);norm=Q(155,100);D0=Q(33,40);eta=Q(1,10000);center=Q(55,100)
    b=Q(1,2**23);base_radius=center/2+Q(82,100)+eta+Q(105,1000)
    base_volume=2*Q(47,40)*PI.hi*base_radius**2
    band_volume=Q(8,10)*PI.hi*base_radius**2
    e=b*b/2;dx=Q(14,10)*e;dz=Q(14,10)*b;w1=Q(15,8)/Q(4,10)
    jac=e+(1+e)*w1*dz+w1*dx*b
    waist=Q(36,100)*PI.lo*(center*(D0-eta)**2-(D0+eta-center)*4*D0*eta)
    m0=waist-(base_radius+center/2)*(base_volume*e+band_volume*(jac-e))-base_volume*dx*(1+jac)
    area=(4*PI.hi/3)*(norm+r)**3/(2*r)
    dvolume=2*move*area+8*PI.hi*move**3/3
    mx=m0-norm*dvolume
    relief=2*PI.lo*Q(8,1000)*Q(115,1000)**2/5
    micro=4*PI.hi*Q(2,1000)**2*Q(1,10**15)
    inertia=4*(mx*(Q(15,100)*relief-micro)-32*micro)/16
    small=Q(1,10000)
    volume_rate=2*area+8*PI.hi*small**2/3
    gap=min(small,inertia/(Q(301,100)**2*volume_rate))
    if not (move<=Q(1,2000) and m0>Q(39,100) and mx>Q(22,100) and
            4*PI.hi*norm**3/3<16 and area<105 and gap>Q(5,10**11)):
        raise ArithmeticError('corrected common static relief moment bounds insufficient')
    return dict(original_moment_x_lower=str(m0),possible_volume_change=str(dvolume),
                corrected_moment_x_lower=str(mx),true_cap_volume_lower=str(relief),
                initial_and_tested_marked_surface_area_upper=str(area),union_norm=str(norm),
                corrected_endpoint_inertia_separation=str(inertia),all_rigid_hausdorff_lower=str(gap))


def initial():
    # The entire x,turn square, split exactly at the bridge/return join.
    bands=[Q(0),Q(38,39),Q(1)]
    return [box_text((a,b,Q(k,8),Q(k+1,8))) for a,b in zip(bands[:-1],bands[1:],strict=True) for k in range(8)]


def descend(box):
    a,b,c,d=map(Q,box)
    if b-a>=d-c:
        m=(a+b)/2
        return [box_text((a,m,c,d)),box_text((m,b,c,d))]
    m=(c+d)/2
    return [box_text((a,b,c,m)),box_text((a,b,m,d))]


def run(book,O,W,F,description,frozen,tol,count,cfg,paths,save,mesh_eligible):
    current=Map(description);tag=W.tag()
    target=Map(frozen) if F is not None else None
    refkey=F.tag() if F is not None else None
    key=[tag,refkey,str(tol),count]
    sc=paths
    if sc.get('input')!=key:
        sc.clear();sc.update(input=key,angular_witnesses=None,certified=[],unresolved=initial(),
                        considered=0,whole_continuous_tolerance_certified=False,exact_isometry_proved=False)
        save()
    if sc['angular_witnesses'] is None:
        sc['angular_witnesses']=select_witness(book,O,W,current,tag,tol);save()
    if any(z['result'].get('ruled_out') for z in sc['angular_witnesses']):
        sc.update(status='strict obstruction for this spatial shape and this action',remaining_required=False);save();return
    if target is None or not mesh_eligible:
        sc.update(status='no attained fixed-metric mesh candidate for the whole positive cover',
                  remaining_required=True);save();return
    move=Q(7,100)*sum(map(abs,current.params))
    base=Map(dict(description,q=[0]*len(current.params)))
    needs_geometry=bool(move)
    def read_target(y):
        gs=[gram_entry(book,target,refkey,y,Q(j,count)) for j in range(count)]
        return tuple(sum(z,interval(0))/count for z in zip(*gs,strict=True))
    def test(box):
        a,b,c,d=map(Q,box)
        try:
            return cell(current,target,I(a,b),I(c,d),count,tol,
                        base if needs_geometry else None,read_target)
        except (ValueError,ArithmeticError) as e:return dict(unresolved=str(e))
    for _ in range(cfg['cells_per_level']):
        if not sc['unresolved']:break
        box=sc['unresolved'][0]
        row=book.unit('R930_complete_real_register_whole_shell_positive_or_negative_metric_cell',
                      [key,box],lambda:test(box))
        sc['considered']+=1
        if row.get('metric_fail'):
            sc.update(counterexample=dict(box=box,row=row),status='signed frozen-metric cell violation',
                      remaining_required=False);save();return
        sc['unresolved'].pop(0)
        if row.get('metric_pass') and (not needs_geometry or row.get('length_and_curvature_pass')):
            sc['certified'].append(box)
        else:sc['unresolved'].extend(descend(box))
        save()
    dt=Q(2999,1000)+2*move;reach=Q(1801,20000)
    known=move<=Q(1,2000) and 3*dt/100<=reach and Q(9035,10000)-move>3*dt/10 and Q(61,100)>dt/5
    area=sum((Q(b)-Q(a))*(Q(d)-Q(c)) for a,b,c,d in sc['certified'])
    pending=sum((Q(b)-Q(a))*(Q(d)-Q(c)) for a,b,c,d in sc['unresolved'])
    if area+pending!=1:raise ValueError('lost full physical partition')
    moments=(book.unit('R930_original_and_corrected_enclosed_volume_and_all_rigid_registration',
                       [tag,str(move)],lambda:corrected_moments(move)) if known and area==1 and not sc['unresolved'] else None)
    sc.update(covered_area=str(area),unresolved_area=str(pending),shape_displacement=str(move),
              continuous_rigid_registration=moments,
              complete_covered=len(sc['unresolved'])==0,global_geometry_constants=known,
              whole_continuous_tolerance_certified=bool(moments is not None and known and area==1 and not sc['unresolved']),
              status='complete rational partition' if not sc['unresolved'] else 'explicit unverified covering cells',
              remaining_required=bool(sc['unresolved'] or not known))
    save()
