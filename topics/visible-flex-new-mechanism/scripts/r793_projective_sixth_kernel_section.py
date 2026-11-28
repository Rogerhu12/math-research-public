"""Keep the R780 amplitudes correlated with their real projective lines; refine only the variable j=6 pieces."""
from fractions import Fraction as F
from flint import arb
from r689_continuous_native_field_balls_20261128 import pack_ball,unball
from r759_projective_two_valley_20261128 import state_pack,state_unpack
from r759_projective_valley_taylor import MID,PARAM_SCALE,a,cover,send_cone,transfer,align,union
from r780_true_valley_modes import dec,intersection
from r772_paid_true_ray import inter
from r734_true_dyadic_tail import I


def contract_root(cert,iterations):
    center=list(map(F,cert['actual_center']))
    B=[[unball(x) for x in row] for row in cert['fixed_preconditioner']]
    J=[[unball(x) for x in row] for row in cert['full_derivative_wrt_physical_valleys']]
    value=list(map(unball,cert['cartesian_slopes_at_center']))
    shift=[-sum((x*y for x,y in zip(row,value)),a(0)) for row in B]
    derivative=[[int(i==k)-sum((B[i][m]*J[m][k] for m in (0,1)),a(0))
                 for k in (0,1)] for i in (0,1)]
    approved=[cover(*map(F,b)) for b in cert['physical_valley_box']]
    offsets=[unball(z) for z in cert['relative_inclusion']]
    for _ in range(iterations):
        v=[intersection(x,shift[i]+sum((d*y for d,y in zip(row,offsets)),a(0)))
           for i,(x,row) in enumerate(zip(offsets,derivative))]
        offsets=v
    return [pack_ball(intersection(v,a(c)+e)) for v,c,e in zip(approved,center,offsets)]


def factor(side):
    p,q=side[-1],side[1]
    def line(d):
        axis,scale,z= d['axis'], unball(d['scale']),unball(d['slope'])
        return (a(1),scale*z) if axis==0 else (z,scale)
    x,y=line(p),line(q)
    det=x[0]*y[1]-x[1]*y[0]
    return dec(det*unball(p['amp'])*unball(q['amp'])/a(MID[1]))


def original_line(s,sections,cones):
    rec=sections[-1];state=state_unpack(cones[s,rec['l'],rec['r']])
    axis,scale,z,dz=state;end=list(map(unball,rec['end']))
    amp=end[axis]/(scale if axis==1 else a(1))
    if amp.contains(0):raise ArithmeticError('The charged dominant physical amplitude meets zero.')
    return dict(axis=axis,scale=pack_ball(scale),slope=pack_ball(z),derivative=pack_ball(dz/a(PARAM_SCALE)),
                amp=pack_ball(amp))


def variable_start(s,sections,cones):
    boundary=MID[0 if s==-1 else 2]
    for i,row in enumerate(sections):
        if F(row['r'])==boundary:
            if i+1==len(sections):break
            return i+1,cones[s,row['l'],row['r']]
    raise ValueError('Missing exact last original fixed j=6 interface.')


def updated_line(s,sections,cones,box,original,opt,book,point):
    axis=original['axis'];scale=unball(original['scale'])
    lo,hi=map(F,box);center=(lo+hi)/2
    par=a(center) if point else cover(lo,hi)
    tag=('point_'+str(center)) if point else ('subbox_'+str(lo)+'_'+str(hi))
    i,origin=variable_start(s,sections,cones);st=state_unpack(origin)
    def advance(l,r,state,depth):
        key=f'r793_taylor_{s}_{l}_{r}_{tag}'
        def operator():
            raw=transfer(l,r,6,par,opt['order'],opt['absolute_local_remainder'])
            if raw is None:return None
            sc,M,N,err,det=raw
            return [pack_ball(sc),list(map(pack_ball,M)),list(map(pack_ball,N)),pack_ball(err),pack_ball(det)]
        data=book.once(key,operator)
        if data:
            step=(unball(data[0]),tuple(map(unball,data[1])),tuple(map(unball,data[2])),
                  unball(data[3]),unball(data[4]))
            def image():
                try:return state_pack(send_cone(state,step))
                except ArithmeticError:return None
            z=book.once('r793_cone_'+key,image)
            if z is not None:return state_unpack(z)
        if depth>=opt['maximum_further_halvings']:raise ArithmeticError('Sixth-mode local cone still unresolved: '+key)
        mid=(l+r)/2
        return advance(mid,r,advance(l,mid,state,depth+1),depth+1)
    for rec in sections[i:]:
        l,r=F(rec['l']),F(rec['r'])
        st=advance(l,r,st,0)
    z,_=align(st,axis,scale)
    if point:z+=unball(original['derivative'])*cover(lo-center,hi-center)
    return dict(original,slope=pack_ball(intersection(z,unball(original['slope']))))


def true_gap(book,sections,cones,cert,old,opt,ans):
    sides=(-1,1)
    old_delta=I(*old['actual']['true_Wronskian']['6'])
    original={s:book.once('r793_original_line_'+str(s),lambda s=s:original_line(s,sections[s],cones)) for s in sides}
    value=I(*book.once('r793_separate_amp_line_factor',lambda:inter(old_delta,factor(original)).bounds()))
    ans['sixth_mode']={'charged_whole_box_factor':value.bounds(),'original_signed_scale_and_lines':original}
    if value.distance_from_zero()>0:return value
    box=book.once('r793_original_krawczyk_affine_contraction',lambda:contract_root(cert,opt['krawczyk_iterations']))
    ans['sixth_mode']['true_projective_root_box_after_original_affine_inclusion']=box
    # Adjacent restricted boxes could need different projective charts; only the physical
    # determinant is intersected globally, and every true parameter is included.
    for use_point in (True,False):
        lines={}
        for i,s in enumerate(sides):
            tag='point_with_full_old_derivative' if use_point else 'refined_box'
            lines[s]=book.once(f'r793_terminal_{tag}_{s}',lambda i=i,s=s:updated_line(s,sections[s],cones,box[i],
                                   original[s],opt,book,use_point))
        value=I(*book.once('r793_signed_factor_'+tag,lambda:inter(value,factor(lines)).bounds()))
        ans['sixth_mode'][tag]={'physical_determinant':value.bounds(),'actual_lines':lines}
        if value.distance_from_zero()>0:return value
    for count in opt['final_box_subdivisions']:
        lines={}
        for i,s in enumerate(sides):
            lo,hi=map(F,box[i]);pieces=[]
            for k in range(count):
                sub=[str(lo+(hi-lo)*k/count),str(lo+(hi-lo)*(k+1)/count)]
                key=f'r793_subrange_line_{s}_{sub[0]}_{sub[1]}'
                line=book.once(key,lambda s=s,sub=sub:updated_line(s,sections[s],cones,sub,original[s],opt,book,False))
                pieces.append(unball(line['slope']))
            lines[s]=dict(original[s],slope=pack_ball(union(pieces)))
        value=I(*book.once(f'r793_signed_after_{count}_subranges',lambda:inter(value,factor(lines)).bounds()))
        ans['sixth_mode'][f'independent_valley_subranges_{count}']=value.bounds()
        if value.distance_from_zero()>0:break
    return value
