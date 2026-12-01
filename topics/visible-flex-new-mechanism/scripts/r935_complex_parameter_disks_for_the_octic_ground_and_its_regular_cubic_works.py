"""Holomorphic continuation of the bounded primary graph and its projected cubic work on complex parameter disks."""
from fractions import Fraction as Q
from r935_normalized_ground_defect_and_parameter_derivatives_on_the_octic_rectangle import (
    BoxFamily,Data,mids,ser)
from r935_validated_chebyshev_inverse_of_the_regular_polar_meridian_equation import global_green
from r935_the_actual_cubic_work_coefficients_across_the_returned_octic_rectangle import work


def upper(iv):
    return max(map(abs,iv))


def pair(x):
    return tuple(map(Q,x))


def cubic_values(plan,sigma,report):
    V,A=plan.ground();result={}
    for name,P in [('mean',(sigma,sigma,Q(1))),('traceless',(Q(1),Q(-1),Q(0)))]:
        W,i=plan.responses([V],1,P,2)
        result[name]=work(plan,V,A,W,i,P)
        report(name,ser(result[name]),{str(k):v.err[-1] for k,v in plan.inv.items() if v.err})
    return result


def real_family(old,cfg):
    z=old['parameter_rectangle'];B=pair(z['b']);D=pair(z['d'])
    prior={(r['harmonic'],r['stage']):r for r in old['restored_inverse_records']}
    f=BoxFamily(Q(old['profile_a']),B,D,cfg['analysis'],prior)
    return f


def disk(f,old,dilation,width_factor,checkpoint):
    B,D=f.range;center=old['selected_strip'];dc=mids(D)
    if Q(center['at'])!=dc:raise ValueError('the old cubic strip does not have the original interval midpoint')
    small=pair(center['b']);bc=mids(small)
    hd=(D[1]-D[0])/2
    db=pair(old['full_box_gradients']['0']);dd=pair(old['full_box_gradients']['1'])
    if db[0]<=0<=db[1]:raise ValueError('the established normalized primary slope is not separated')
    s=mids(db)
    if s<=0:raise ValueError('expected the positive original normalized slope')
    rd=dilation*hd
    # The old full real b interval fits inside the expanded b disk by construction.
    rb=max(abs(b-bc) for b in B)+width_factor*rd*max(Q(1),upper(dd)/min(map(abs,db)))
    BR=(bc-rb,bc+rb);DR=(dc-rd,dc+rd)
    big=BoxFamily(f.a,BR,DR,f.opts,dict(f.norms))
    pp=Data(big,BR,DR);mid=Data(big,(bc,bc),(dc,dc));diff=pp.regular-mid.regular
    rc={};good=True
    for tag,record in sorted(f.norms.items()):
        k,i=tag;g=big.sp[i];mi=Q(record['augmented_inverse_bound'])
        delta=(k*k-1)*diff.shrink(g).norm()
        defect=mi*global_green(k,g.r)*delta
        rr=dict(harmonic=k,stage=i,old_norm=str(mi),delta_potential=str(delta),transfer_defect=str(defect),proved=defect<1)
        if defect<1:
            norm=mi/(1-defect)
            rr['new_norm']=str(norm);big.norms[tag]=dict(record,augmented_inverse_bound=str(norm))
        else:good=False
        rc[str(tag)]=rr
    meta=dict(radius_multiple=str(dilation),b_radius=str(rb),d_radius=str(rd),b_center=str(bc),d_center=str(dc),
              operator_transfers=rc,all_transferred=good)
    checkpoint(meta)
    if not good:return meta,None
    _,der,data=big.ground(BR,DR,(0,1));v=der[0]
    contraction=upper((1-v[1]/s,1-v[0]/s))
    # The center need not be the exact real zero. The old true root enclosure and signed old derivative suffice.
    center_error=(small[1]-small[0])*upper(db)/2
    residual=center_error+rd*upper(der[1]);den=s*(1-contraction)*rb
    meta.update(gamma_derivative_enclosures=data,derivative_center=str(s),contraction=str(contraction),
                center_error=str(center_error),mapping_error=str(residual),available=str(den),
                analytic_ground_disk=bool(contraction<1 and residual<=den))
    checkpoint(meta)
    # A successful polydisk still bounds the holomorphic extensions even if the implicit graph test failed.
    return meta,(big,BR,DR)


def magnitudes(receipt,data,sigma,emit):
    big,BR,DR=data;plan=Data(big,BR,DR)
    result=cubic_values(plan,sigma,emit)
    return {name:str(upper(v)) for name,v in result.items()}


def isolate(f,B,d,db,max_steps,emit):
    from r935_normalized_ground_defect_and_parameter_derivatives_on_the_octic_rectangle import (
        interval_mul,outer,signed)
    J=d,d
    for i in range(max_steps):
        m=mids(B);v=f.ground((m,m),J)[0]
        scale=interval_mul(v,(1/db[1],1/db[0]))
        raw=max(B[0],m-scale[1]),min(B[1],m-scale[0])
        if raw[0]>raw[1]:raise ArithmeticError('real Newton step lost the proved primary root')
        new=outer(raw,f.sp[0].D);new=max(B[0],new[0]),min(B[1],new[1])
        emit(dict(step=i,d=str(d),old=ser(B),value=ser(v),next=ser(new),slope=ser(db)))
        if new==B:break
        B=new
        if i in (0,2):
            derivative=f.ground(B,J,(0,))[1][0]
            db=max(db[0],derivative[0]),min(db[1],derivative[1])
            if db[0]>db[1] or not signed(db):raise ArithmeticError('inconsistent real derivative enclosures')
    return B
