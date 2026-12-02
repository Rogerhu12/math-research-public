"""Certify the corrected finite skin's whole level range, its analytic soft minimum, and an exactly protected Frenet graft."""
import argparse
from fractions import Fraction as Q
from itertools import combinations
import json
from pathlib import Path
import time
import numpy as np
from torsion_helix_skin_exact_finite_certificate import Exact,tetrahedra,betti,raw_hash
from torsion_helix_true_continuous_support import diameter
from torsion_helix_true_local_skin_graph import Input,dy,sha,upper_sqrt,lower_sqrt,physical

def corridor(X,delta):
    A={};B={};U={};alpha=[[] for _ in range(4)];st=X.S*X.S;e=delta*st
    low=None;base=None;count=0;saved=None
    for d in range(3,-1,-1):
        for s in X.blocks[d]:
            v,b,R,w=X.ball(s)
            if d==3:A[s]=B[s]=R
            else:
                child=X.cof[s];inherit=min(A[k] for k in child)
                if R>inherit:raise ArithmeticError('Invalid inherited power minimum')
                A[s]=R if R==inherit or X.supporting(v,b,s[0]) else inherit
                B[s]=None if s in X.hull else max(B[k] for k in child if B[k] is not None)
            if A[s]<=0:alpha[d].append(s)
    for d in range(4):
        for s in X.blocks[d]:
            _,_,R,w=X.ball(s);U[s]=R if not d else max(U[f] for f in combinations(s,d))
            if min(w)>=0:U[s]=max(U[s],R)
            l=-max(X.w[k] for k in s);a=A[s];b=B[s];u=U[s]
            z0=max(Q(0),Q(a+l,4));z1=e if b is None else min(e,Q(b+u,4))
            if z0>z1:continue
            count+=1;v=min(z1,max(z0,Q(a+u,4)));h=max(a-2*v,-u+2*v)
            if low is None or h<low:low=h;saved=(s,v/st)
            if z0==0:
                h0=max(a,-u)
                if base is None or h0<base:base=h0
    if low is None or low<=0 or base is None or base<=0:raise ArithmeticError('No positive level gradient was certified')
    return low/(2*st),base/(2*st),betti(alpha)[0],dict(feasible_mixed_cells=count,critical=list(saved[0]),critical_level=str(saved[1]))

def corrected(o):
    src=json.loads(Path(o.support_return).read_text());cap=sorted(src['auxiliary_caps'],key=lambda x:x['site'])
    with np.load(o.finite_archive,allow_pickle=False) as z:
        c=z['centers'];q=z['squared_radii'].copy();ts=z['tetrahedra'];n0=int(z['original_site_count'])
    for j in range(0,12,4):
        q[n0+j:n0+j+4]=min(list(q[n0+j:n0+j+4])+[float(Q(row['certified_q2_floor'])) for row in cap[j:j+4]])
    X=Exact(c,q,ts);src='original candidate verified with corrected weights'
    try:tri=X.triangulation()
    except ArithmeticError as exc:
        # A genuinely different corrected weight dataset may have different flips.
        # The regular triangulation is independent of all subsequent common weight shifts.
        src='new corrected-weight candidate after old one failed: '+str(exc)
        ts=tetrahedra(c,q);X=Exact(c,q,ts);tri=X.triangulation()
    return X,q,ts,dict(source=src,new_weight_blob=raw_hash(q),tetrahedra_blob=raw_hash(ts),certified=tri)

def graftdiam(R,w,centdiam,radius):
    p,_,ep,_=R.frame_line(w);n,_,en,_=R.frame_line(-w);pts=np.vstack((p,n))
    d,pair,_=diameter(pts)
    ds=R.L/R.ns;Pss=R.K*upper_sqrt(1+w*w)+w;err=max(ep,en)+Pss*ds**2/8
    dg=upper_sqrt(Q(d,R.ss))+2*err
    best=0
    for j in range(0,len(pts),192):
        q=pts[j:j+192];dd=np.sum(q*q,axis=1)[:,None]+R.c2[None,:]-2*(q@R.c.T)
        best=max(best,int(dd.max()))
    cross=upper_sqrt(Q(best,R.ss))+R.ce+err
    upper=max(centdiam+2*radius,cross+radius,dg)
    return upper,dict(center_pair_with_balls=str(centdiam+2*radius),true_ribbon_to_center_ball=str(cross+radius),
        extrapolated_true_ribbon_diameter=str(dg),true_extreme_node_pair=list(map(int,pair)),all_true_P_panel_error=str(err))

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('cloud','finite-archive','core-return','support-return','local-return','material-return','output'):
        ap.add_argument('--'+k,required=True)
    ap.add_argument('--tau',default='1/100000000');ap.add_argument('--protected-width',default='3/200');ap.add_argument('--max-shoulder-width',default='3/50')
    ap.add_argument('--bits',type=int,choices=[24],default=24,help='The addressed first local certificate uses a 24-bit grid')
    ap.add_argument('--expected-local-sha');o=ap.parse_args();folder=Path(o.output);folder.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter_ns();ret=dict(stages=[])
    def save(stage,item):
        ret['stages'].append(stage);ret[stage]=item;ret['science_ns']=time.perf_counter_ns()-start
        (folder/'return.json').write_text(json.dumps(ret,sort_keys=True,allow_nan=False,separators=(',',':'))+'\n')
        print('ENTROPIC_TRUE_GRAFT_CHECKPOINT '+json.dumps(dict(stage=stage,value=item),allow_nan=False),flush=True)
    try:
        local=json.loads(Path(o.local_return).read_text());rr=json.loads(Path(o.material_return).read_text());R=Input(o)
        if R.S!=1<<24 or R.U%R.S or int(local.get('coordinate_grid_denominator',R.S))!=R.S:
            raise ArithmeticError('The local graph and the analytic graft use different coordinate grids')
        ret['coordinate_grid_denominator']=R.S;ret['true_cloud_grid_denominator']=R.U
        if o.expected_local_sha and sha(o.local_return)!=o.expected_local_sha:raise ArithmeticError('Incorrect addressed local graph return')
        if local['source']!={k:sha(getattr(o,k)) for k in ('cloud','finite_archive','core_return','support_return')}:raise ArithmeticError('The local report uses other finite or true inputs')
        if rr['cloud_sha256']!=sha(o.cloud) or rr['support_return_sha256']!=sha(o.support_return):raise ArithmeticError('The material bound belongs to different true labels')
        tau=Q(o.tau);inner=Q(o.protected_width);outer=Q(o.max_shoulder_width)
        if not 0<tau<Q(1,10000) or not 0<inner<outer:raise ValueError('Invalid entropy scale or shoulder widths')
        X,q,ts,reg=corrected(o);ret['input_addresses']=dict(local=sha(o.local_return),material=sha(o.material_return),**local['source'])
        if len(q)>=1024:raise ArithmeticError('The fixed entropy estimate requires fewer than 1024 sites')
        # log(1024)=10 log(2)<7 because exp(.7)>1+.7+.7²/2+.7³/6>2.
        delta=7*tau
        geomfile=folder/'corrected_entropy_regular_state.npz'
        np.savez_compressed(geomfile,tetrahedra=ts,squared_radii=q,finite_parent_sha256=sha(o.finite_archive))
        reg['state_sha256']=sha(geomfile);save('new_weight_regular_geometry',reg)
        corr2,R02,bt,info=corridor(X,delta);corr=lower_sqrt(corr2);rg=2*upper_sqrt(2*delta)
        rent=corr-rg/2;Dcent=upper_sqrt(X.diameter()[0]);rball=upper_sqrt(max(map(dy,q))+delta)
        topology=bt==[1,1,0,0] and rent>0
        save('whole_entropic_analytic_skin',dict(tau=str(tau),softening_value_error_upper=str(delta),
             exact_corrected_zero_reach_squared=str(R02),corrected_zero_reach_lower=physical(lower_sqrt(R02)),
             exact_min_of_one_quarter_gradient_squared_over_all_levels=str(corr2),gradient_change_upper=physical(rg),
             entire_analytic_entropy_skin_reach_lower=physical(rent),all_zero_level_D_upper=physical(Dcent+2*rball),
             entropic_analytic_closed_torus_proved=topology,body_betti_F2=bt,details=info))
        original_material=Q(rr['actual_O3_lower'])
        inset=max(Q(0),R.w-inner);mats=max(Q(0),original_material-2*inset);rows=[]
        for v in local['rows']:
            w=Q(v['width'])
            if not inner<w<=outer:continue
            z=Q(v['zcap']);E=Q(v['all_label_abs_S']['exact'])+delta
            m=Q(v['uniform_vertical_increase']['exact'])-rg
            valid=bool(topology and v['actual_local_tube_injective'] and m>0 and m*z>2*E)
            D,det=graftdiam(R,w,Dcent,rball)
            low=2*E/m if m>0 else None
            zi=(z+low)/2 if valid else None
            rows.append(dict(shoulder_width=str(w),protected_true_width=str(inner),outer_column_depth=str(z),
                analytic_height_rhs=physical(E),uniform_fiber_increase=physical(m),vertical_cutoff_plateau=physical(zi) if valid else None,
                full_interval_primal_homotopy_regular=valid,genuine_C2_closed_torus_exactly_contains_marked_ribbon=valid,
                whole_grafted_torus_D_upper=physical(D),true_ribbon_material_over_all_graft_diameters_lower=physical(mats/D),
                original_material_witness_width=str(R.w),endpoint_label_inset=str(inset),
                two_time_registration_allowance=str(2*inset),valid_interior_material_lower=str(mats),
                geometric_ratio_target_if_true_torus_slide=bool(mats>3*D/10),diameter_sources=det))
        save('exact_true_ribbon_replacement',rows)
        ret['scope']='The unchanged analytic entropy skin has a directed full reach bound. The grafted closed surface exactly contains P if the corresponding test passes. Its diameter is checked separately. The graft need not inherit the entropy skin reach or a fixed global marked metric.'
        ret['science_ns']=time.perf_counter_ns()-start
        (folder/'return.json').write_text(json.dumps(ret,sort_keys=True,allow_nan=False,separators=(',',':'))+'\n')
        print('ENTROPIC_TRUE_GRAFT_RETURN '+json.dumps(ret,allow_nan=False,sort_keys=True),flush=True)
    finally:print('ENTROPIC_TRUE_GRAFT_SCIENCE_NS',time.perf_counter_ns()-start,flush=True)

if __name__=='__main__':main()
