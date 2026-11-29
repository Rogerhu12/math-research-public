"""Retain a signed impossibility witness or a complete spatial/metric/normal-ball certificate for this actual input."""
from fractions import Fraction as Q
import numpy as np
from r894_certified_mass_energy_on_registered_tangent_boxes import I,interval
from r930_directed_full_orbit_gram_and_corrected_curvatures import cell,minors,hull_text,ZERO
from r930_certify_full_time_material_family_and_corrected_shape import descend
from r935_directed_common_r937_core_density_and_fixed_metric import ExactChart
from r935_directed_area_on_the_shared_r937_core import whole,original,initial
from r935_hard_collar_coverage_and_corrected_closed_solids import hard_cover,closed


def witness(O,W):
    z=W.orbit(O.y[:,None],O.p[None,:],0.)['six']
    v=z[...,1:3,:];G=v@v.swapaxes(-1,-2);rows=np.arange(len(O.y))
    choices=[]
    for a,b in ((1,0),(0,1),(1,1),(1,-1)):
        f=a*a*G[...,0,0]+2*a*b*G[...,0,1]+b*b*G[...,1,1]
        lower=np.argmin(f,axis=-1);upper=np.argmax(f,axis=-1)
        i=int(np.argmax(f[rows,upper]/f[rows,lower]))
        choices.append([str(Q(float(O.y[i]))),str(Q(float(O.p[lower[i]]/(2*np.pi)))),
                       str(Q(float(O.p[upper[i]]/(2*np.pi))))])
    return [list(x) for x in dict.fromkeys(tuple(v) for v in choices)]


def integral_certificate(book,W,state,save,budget,settings):
    cfg=settings
    # The floating representative suggests an interval. Each accepted endpoint
    # and the complete interpolation between the endpoints is checked afresh.
    b=Q(1,25000);x=Q(float(W.amplitude()));width=Q(str(cfg['amplitude_width']))
    lo=max(-b,x-width);hi=min(b,x+width)
    if not any(W.q):lo=hi=Q(0)
    amps=[[str(lo),str(lo)],[str(hi),str(hi)],[str(lo),str(hi)]]
    tag=W.spatial.tag()
    current=state.setdefault('integrals',{})
    whole(book,current,W.labels,[Q(float(v)) for v in W.q],amps,tag,save,budget,
          cfg['max_depth'],Q(str(cfg['difference_width'])),
          Q(str(cfg['reference_width'])),Q(str(cfg['derivative_width'])))
    native=current.get('total')
    if not native:return None
    ref=I(*map(Q,native['reference']));v=native['at']
    if not any(W.q):
        # No density subtraction is used for the identity at q=lambda=0.
        return dict(reference=ref,amplitude=interval(0),applies=True)
    passed=Q(v[0][0][1])<0 and Q(v[1][0][0])>0 and Q(v[0][1][0])>0
    return dict(reference=ref,amplitude=I(lo,hi),applies=passed)


def run(book,O,W,tol,state,save,budget,eligible):
    F=W.frozen;key=[W.tag(),None if F is None else F.tag(),str(tol)]
    if state.get('input')!=key:
        state.clear();state.update(input=key,pending=initial(),accepted=[],witnesses=[],counterexample=None);save()
    if state.get('counterexample') or state.get('whole_continuous_tolerance'):return
    def attempt():
        cfg=W.rule['strict_physical']
        projected=integral_certificate(book,W,state.setdefault('projected',{}),save,budget,cfg)
        if not projected or not projected['applies']:
            return dict(reason='the true physical integral or the signed area bracket remains unresolved')
        ref=projected['reference'];a=projected['amplitude']
        fixed=None
        if F is not None:
            base=integral_certificate(book,F,state.setdefault('target_area',{}),save,budget,cfg)
            if not base or not base['applies']:return dict(reason='reference surface projection remains unresolved')
            ref=I(max(ref.lo,base['reference'].lo),min(ref.hi,base['reference'].hi))
            if ref.lo>ref.hi:raise ValueError('two original physical reference enclosures disagree')
            fixed=ExactChart(F,ref,base['amplitude'])
        source=ExactChart(W,ref,a,fixed);zero=None
        move=Q(7,100)*sum(abs(q) for q in source.params)+max(abs(a.lo),abs(a.hi))
        def trace(A,id,t,p):
            tag=[id,str(t.lo),str(t.hi),str(p)]
            def calc():
                try:return dict(g=[hull_text(z) for z in A.orbit_gram(t,p)])
                except (ValueError,ArithmeticError) as e:return dict(unresolved=str(e))
            val=book.unit('R935_directed_Gram_at_a_literal_registered_angular_label',tag,calc)
            if 'g' not in val:raise ArithmeticError(val['unresolved'])
            return [I(Q(lo),Q(hi)) for lo,hi in val['g']]
        positions=book.unit('R935_actual_spatial_angular_pairs_selected_for_strict_reconstruction',
                            [W.tag(),O.id],lambda:witness(O,W))
        for t,p,q in positions:
            tag=[key,t,p,q]
            def compute():
                try:
                    A=trace(source,W.tag(),interval(Q(t)),Q(p));B=trace(source,W.tag(),interval(Q(t)),Q(q))
                    v=[minors(tuple((1+tol)*a-(1-tol)*b for a,b in zip(G,H,strict=True)))
                        for G,H in ((A,B),(B,A))]
                    return dict(minors=[[hull_text(x) for x in z] for z in v],
                                strict=any(x.hi<0 for z in v for x in z))
                except (ValueError,ArithmeticError) as e:return dict(unresolved=str(e))
            result=book.unit('R935_directed_fixed_radius_two_azimuth_necessary_metric_test',tag,compute)
            row=dict(tag=tag,result=result)
            if row not in state['witnesses']:state['witnesses'].append(row);save()
            if result.get('strict'):
                state['counterexample']=row;save();return dict(reason='strict for this actual shape and area registration')
        if fixed is None or not eligible:return dict(reason='no eligible whole fixed-metric physical mesh yet')
        count=F.rule['target_angles']
        def target(t):
            angle=[trace(fixed,F.tag(),t,Q(i,count)) for i in range(count)]
            ff=sum((v[1] for v in angle),ZERO)/count;gg=sum((v[2] for v in angle),ZERO)/count
            mf=fixed.m.at(t,ZERO)
            from r935_directed_common_material_disk_interpolant import target as tensor
            return tensor(F,t,ff,gg,mf)
        class PriorR932:
            @staticmethod
            def six(x,p):return original(x,p,parent=True)
        zero=PriorR932();move+=Q(1,65536)
        for _ in range(budget):
            if not state['pending']:break
            src=state['pending'][0];a,b,p,q=map(Q,src)
            def cover():
                try:return cell(source,fixed,I(a,b),I(p,q),count,tol,zero,target)
                except (ValueError,ArithmeticError) as e:return dict(unresolved=str(e))
            rec=book.unit('R935_complete_whole_time_frozen_area_metric_and_both_curvatures',[key,src],cover)
            if rec.get('metric_fail'):
                state['counterexample']=dict(box=src,result=rec);save();break
            state['pending'].pop(0)
            if rec.get('metric_pass') and (not move or rec.get('length_and_curvature_pass')):state['accepted'].append(src)
            else:state['pending'].extend(descend(src))
            save()
        def area(cells):return sum((Q(b)-Q(a))*(Q(d)-Q(c)) for a,b,c,d in cells)
        verified=area(state['accepted']);remaining=area(state['pending'])
        if verified+remaining!=1:raise ValueError('lost registered whole-area partition')
        hard=hard_cover(book,state.setdefault('known_wings',{}),save,budget) if verified==1 else False
        covered=(verified==1 and not state['pending'] and not state['counterexample'] and hard)
        geometry=closed(book,move) if covered else None
        return dict(covered_core_area=str(verified),remaining_core_area=str(remaining),
                    both_true_collars_exact_metric=True,known_wings_length_and_curvature=hard,
                    whole_continuous_tolerance=bool(geometry and geometry['proved']),entire_shape=geometry)
    # Exact polynomial reconstruction, preprocessing and all partial work are charged.
    # Progress mutations are persisted as each unambiguous addressed cell is completed.
    istate=[state.get(name,{}).get('integrals',{}).get('visits',0) for name in ('projected','target_area')]
    step=[key,len(state['accepted']),len(state['pending']),state['pending'][:1],istate,state.get('known_wings',{}).get('tested',0),eligible,budget]
    try:state.update(book.unit('R935_whole_exact_two_area_maps_and_current_partition_pass',step,attempt))
    except (ValueError,ArithmeticError) as e:state['unresolved_reconstruction']=str(e)
    save()
