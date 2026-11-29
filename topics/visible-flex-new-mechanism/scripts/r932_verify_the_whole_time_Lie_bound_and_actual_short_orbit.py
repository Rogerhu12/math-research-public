"""Exact all-time sufficient estimates and short-orbit Gram counterexamples for one fixed R925/R932 flow."""
from fractions import Fraction as Q
from r894_certified_mass_energy_on_registered_tangent_boxes import I,PI,hull,interval
from r932_enclose_the_actual_r925_cartesian_six_on_a_material_cell import source as original,Jet,one,zero,smooth,T,END
from r932_enclose_the_extended_actual_ports_and_cartesian_shell import source as extended
from r932_verified_retained_tensor_velocity_between_material_nodes import bound_abs,query


def dot(a,b):
    return sum((x*y for x,y in zip(a,b,strict=True)),zero)


def norm2(a):
    return sum((x.sq() for x in a),zero)


def cross(a,b):
    return [a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3)]


def lin(a,b,x,y):
    return [x[i]*a+y[i]*b for i in range(len(x))]


def physical(box,labels,q,port):
    patch='bridge' if box[1]<=T else 'return'
    if box[0]<T<box[1]:raise ArithmeticError('material box straddles two regular charts')
    if port is None:return original(patch,box,labels,q)
    return extended(patch,box,labels,q,port)


def spatial_velocity(cube,cell,box):
    w=query(cube,cell,box)
    x=Jet((hull(box[0],box[1]),one,zero,zero,zero,zero))
    delta=Q(1,100)
    cut=(smooth((x-Q(1,25))/delta)*smooth((END-x)/delta)).d
    return [[cut[0]*f+int(i==1),cut[0]*fx+cut[1]*f,cut[0]*fp]
            for i,(f,fx,fp) in enumerate(w)]


def material_data(field,velocity):
    _,X,P,A,B,C=field
    (v,vu,vp),(w,wu,wp)=velocity
    Z=[a+b for a,b in zip(lin(v,w,A,B),lin(vu,wu,X,P),strict=True)]
    H=[a+b for a,b in zip(lin(v,w,B,C),lin(vp,wp,X,P),strict=True)]
    return (X,P,Z,H)


def vector_form(data,a,b):
    X,P,Z,H=data
    F=lin(a,b,X,P);dF=lin(a,b,Z,H)
    return norm2(F),2*dot(F,dF)


def norm_bound(field,data):
    X,P,Z,H=data;g=norm2(X);mu=norm2(cross(X,P)).sqrt()
    if min(g.lo,mu.lo)<=0:raise ArithmeticError('need a smaller cell to enclose its metric inverse')
    t=dot(X,P)/g
    E=2*dot(X,Z);M=dot(Z,P)+dot(X,H);G=2*dot(P,H)
    a=E/g;b=(M-t*E)/mu;c=g*(G-2*t*M+t.sq()*E)/mu.sq()
    return max(bound_abs(a)+bound_abs(b),bound_abs(c)+bound_abs(b))


def psd(matrix):
    a,b,c=matrix
    return min(a.lo,c.lo)>=0 and (a*c-b.sq()).lo>=0


def curvature_form(field):
    _,U,P,A,B,C=field
    c=cross(U,P);area=norm2(c).sqrt()
    if area.lo<=0:raise ArithmeticError('regularity not yet enclosed on this box')
    g=[norm2(U),dot(U,P),norm2(P)]
    b=[dot(v,c)/area for v in (A,B,C)]
    return g,b


def full_cell(cube,cell,box,labels,q,port,eta=Q(1,10**6),curvature=Q(111,10),lam=Q(501,500)):
    y=physical(box,labels,q,port)
    data=material_data(y,spatial_velocity(cube,cell,box))
    e=norm_bound(y,data)
    g,b=curvature_form(y)
    radius_form=all(psd([a+sgn*z/curvature for a,z in zip(g,b,strict=True)]) for sgn in (-1,1))
    if any(q):
        base=physical(box,labels,[0]*len(q),port)
        U,P=base[1:3];g0=(norm2(U),dot(U,P),norm2(P))
        length=psd([lam*lam*a-b for a,b in zip(g0,g,strict=True)])
    else:length=True
    # exp(x)<=1/(1-x) for x<1. This covers all beta in [0,pi] for every orbit.
    return dict(box=[str(v) for v in box],lie_operator_upper=str(e),
                relative_gram_for_all_times=e*PI.hi<=eta/(1+eta),
                curvature_certificate=radius_form,length_comparison_certificate=length,
                signed_rolling_and_whole_image_requires_separate_global_check=True)


def ray_test(cube,cell,point,ray,beta,labels,q,port,eta=Q(1,10**6)):
    u,p=point;aa,bb=ray
    if beta<=0 or beta>PI.lo or aa==bb==0:raise ValueError('invalid directed orbit')
    l,h,r,s=cell
    # Begin inside one elementary cell. The actual spacetime bounds use both velocity components.
    hu=min((h-l)/3,u-l,h-u,Q(16)*beta)
    hp=min((s-r)/3,p-r,s-p,Q(4)*beta)
    if min(hu,hp)<=0:return dict(status='source_on_cell_boundary')
    small=(u,u,p,p)
    base=physical(small,labels,q,port);H0=norm2(lin(aa,bb,base[1],base[2]))
    if H0.lo<=0:return dict(status='initial_regular_direction_not_resolved')
    tube=(u-hu,u+hu,p-hp,p+hp);angle=Q(1,16)*max(abs(aa),abs(bb))
    a0=hull(aa-angle,aa+angle);b0=hull(bb-angle,bb+angle)
    # Prove a strict invariant time tube before contracting it. Variables in radians
    # for tangent components, and in turns for the spatial angular coordinate.
    def change(v):
        ((vt,vt_u,vt_p),(vp,vp_u,vp_p))=v
        return [vt,vp/(2*PI),vt_u*a0+vt_p*b0,vp_u*a0+vp_p*b0]
    def ranged(z,B):return hull(z+min(0,beta*B.lo),z+max(0,beta*B.hi))
    dv=change(spatial_velocity(cube,cell,tube))
    if not all(beta*bound_abs(v)<b for v,b in zip(dv,(hu,hp,angle,angle),strict=True)):
        return dict(status='smaller_time_or_inner_source_needed')
    for _ in range(3):
        xx,yy,a0,b0=[ranged(z,v) for z,v in zip((u,p,aa,bb),dv,strict=True)]
        tube=(xx.lo,xx.hi,yy.lo,yy.hi)
        dv=change(spatial_velocity(cube,cell,tube))
    field=physical(tube,labels,q,port)
    _,D=vector_form(material_data(field,spatial_velocity(cube,cell,tube)),a0,b0)
    change_ratio=(interval(beta)*D)/H0
    plus=change_ratio.lo;minus=-change_ratio.hi
    # A varying common g, if allowed, still bounds the ratio g_beta/g0 by both sharp quotients.
    return dict(status='finite_time_witness_checked',initial=[str(v) for v in point],
                tangent=[str(v) for v in ray],beta=str(beta),tube=[str(v) for v in tube],
                tangent_tube=[[str(z.lo),str(z.hi)] for z in (a0,b0)],
                signed_relative_gain_lower=str(plus),signed_relative_loss_lower=str(minus),
                phase_zero_target_strict_failure=max(plus,minus)>eta,
                any_one_fixed_target_strict_failure=(plus>2*eta/(1-eta) or minus>2*eta/(1+eta)),
                applies_only_to_this_identified_flow_and_world=True)
