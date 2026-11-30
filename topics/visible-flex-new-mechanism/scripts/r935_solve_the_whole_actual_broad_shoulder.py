"""Public all-angle and full-body search on one frozen broad-shoulder material."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from r885_complete_named_scientific_operands import aid,put
from r935_actual_broad_shoulder_and_shared_closed_material import (
    Material,Seed,A,B,R,ELEFT,ERIGHT,CENTER,CENTRAL,WAIST,ELL,turn_table)
from r935_public_all_coefficients_periodic_spatial_solve import schedule,linear_system,jac_check
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_postregistered_shell_and_clamped_spatial_jets import snapshot
from r935_solve_the_actual_radial_peak_on_the_flat_wing_material import fitted
from r935_whole_core_sparse_cartesian_spline_differential import Basis,Surface
from r935_whole_shell_search_on_the_bounded_flat_return_material import geometry_passes
from r935_disconnected_hard_grips_and_bidirectional_whole_image_separation import geometric
from r935_full_log_metric_and_ordered_contact_spline_derivatives import check_log
from r935_actual_whole_image_witness_and_signed_restoration_columns import hold_fd
from r935_wide_turn_physical_restoration_on_the_same_complete_material import improves,compact
from r935_bounded_signed_contact_rows_and_close_material_pairs import check_contacts,repair_directions

FAIL=(ArithmeticError,ValueError,np.linalg.LinAlgError)


def chord_bound():
    # Direct annular curves have L^2 >= radial_length^2 + .80^2 delta^2.
    # Each range of delta is enclosed from the two real end poses.
    floor=Q("1.77")
    margins=[]
    for i in range(128):
        l=Q(i,40);r=Q(i+1,40);x=r/2
        sin_upper=min(Q(1),x-x**3/6+x**5/120)
        upper=Q(".88")**2+(Q(".66")+Q("1.65")*sin_upper)**2
        margins.append(floor**2+Q(".8")**2*l*l-upper)
    return dict(all_direct_windings=min(margins)>0,squared_margin_lower=str(min(margins)),cells=128)


def observe(S,nets,phases):
    grids,ordinary,log=fitted(S,nets,phases)
    closed=geometric(S,nets,phases)
    return grids,dict(gram=ordinary,log=log,physical=closed)


def report(S,g):
    six=S.orbit(g.y,g.p,0.)['six'];T=six[:,1:3];H=six[:,3:];metric=T@T.swapaxes(1,2)
    normal=np.cross(T[:,0],T[:,1]);area=np.linalg.norm(normal,axis=1)
    if min(area)<=0:raise ArithmeticError('singular actual phase')
    normal/=area[:,None];ii=np.sum(H*normal[:,None],axis=2)[:,[0,1,1,2]].reshape(-1,2,2)
    inv=np.linalg.inv(np.linalg.cholesky(metric));curv=np.linalg.eigvalsh(inv@ii@inv.swapaxes(1,2))
    c=g.B@g.B.swapaxes(1,2);eig=np.linalg.eigvalsh(c)
    det=np.sqrt(np.maximum(eig[:,0]*eig[:,1],0))
    pieces={}
    for name,mask in [('entire',np.ones(len(g.y),bool)),('drifting_waist',g.y<A),
                      ('positive_shoulder',(g.y>=A)&(g.y<B)),('flat_return',g.y>=B)]:
        loc=np.flatnonzero(mask);i=loc[np.argmax(abs(eig[loc]-1).max(axis=1))]
        k=loc[np.argmax(abs(curv[loc]).max(axis=1))]
        pieces[name]=dict(y=float(g.y[i]),phi=float(g.p[i]),xyz=six[i,0].tolist(),
             actual_Gram=metric[i].tolist(),frozen_Gram=(g.L[i]@g.L[i].T).tolist(),
             eigenvalues=eig[i].tolist(),max_signed_cross=float(np.max(abs(c[loc,0,1]))),
             physical_to_target_area_range=[float(min(det[loc])),float(max(det[loc]))],
             k_location=[float(g.y[k]),float(g.p[k])],principal_curvatures=curv[k].tolist())
    return pieces


def observer(book,lev,cfg,basis,material,which):
    o=schedule(book,lev,which,cfg,basis)
    extra=np.unique(np.r_[material.cuts,B+ELEFT*np.arange(1,4)/4,1-ERIGHT*np.arange(1,4)/4])
    y=list(np.unique(np.r_[extra,o.y]))
    # Only select one representative from coincident knot roundings.
    keep=[y[0]]
    for value in y[1:]:
        if value-keep[-1]>8e-15:keep.append(value)
    keep[-1]=1.;o.y=np.asarray(keep)
    h=np.diff(o.y);o.wy=np.r_[h[0],h[:-1]+h[1:],h[-1]]/2
    o.id=['broad positive shoulder and all seam neighborhoods',which,o.id,aid(o.y),aid(o.p)]
    return o


def run(cfg):
    book=PublicRun(cfg['seconds'],cfg['cache_mb'])
    out=Path(cfg['output']);out.mkdir(parents=True,exist_ok=True)
    F=Material(book,cfg['panels'])
    dense=np.linspace(0.,1.,601);fine,r2,h2=turn_table(2*cfg['panels'])
    st=dict(fixed=F.tag(),descriptor=F.desc,observed_rim=[F.re,F.ve,F.vpe],observed_gain=F.r1-R,
        observed_shoulder_height=F.z1,flat_clock_middle=F.middle,actual_base_radius=R,
        hard_chord_arithmetic=chord_bound(),
        panel_doubling=[float(np.max(abs(F.turn(dense,k)-fine(dense,k)))) for k in (0,1,2)],
        stages=[],candidates=[],accepted=[],checks=[],qualification=False,continuous=False)
    def save():put(out/'summary.json',st)
    print('new frozen target and complete return',dict(fixed=st['fixed'],gain=st['observed_gain'],
          chord=st['hard_chord_arithmetic'],turn_table_debit=st['panel_doubling']),flush=True)
    save();S=F;feasible=None
    try:
        for level,lev in enumerate(cfg['levels']):
            knots=np.unique(np.r_[np.linspace(0.,1.,lev['radial_intervals']+1),A,B])
            basis=Basis(knots,lev['angular_modes'])
            nets=[observer(book,lev,cfg,basis,F,k) for k in range(3)]
            ph=np.linspace(0.,np.pi,lev['phases']).tolist()
            if level==0:
                offers=[]
                for power in (1,2,4):
                    candidate=Seed(F,power)
                    try:cg,cz=observe(candidate,nets[:2],ph)
                    except FAIL as ex:
                        st['candidates'].append(dict(drift=power,rejected=str(ex)));continue
                    cx=compact(cz);vv=max(cx['max_violation'])
                    feasible_now=geometry_passes(cz['physical'])
                    st['candidates'].append(dict(drift=power,seed=True,geometry_passes=feasible_now,**cx))
                    print('actual translation schedule',power,cx,flush=True)
                    offers.append(((not feasible_now,np.log1p(vv)*2+max(cx['p6'])),candidate,cg,cz))
                if not offers:raise ValueError('no regular whole input')
                _,S,gr,score=min(offers,key=lambda x:x[0])
                st['chosen_center_translation_power']=S.power
            else:gr,score=observe(S,nets[:2],ph)
            if geometry_passes(score['physical']):feasible=S
            print('full physical seed',level,compact(score),flush=True)
            for it in range(lev['iterations']):
                deriv=linear_system(gr,S,basis)
                cf=check_contacts(S,gr,basis,lev['pairs_per_sign'],lev['contact_band'],cfg['directions'][0],cfg['signed_step'])
                check=dict(level=level,it=it,Gram=jac_check(gr,deriv,S,basis,cfg['directions'][:1],cfg['signed_step']),
                    log=check_log(gr,deriv,basis,S,cfg['directions'][:1],cfg['signed_step']),
                    hold=hold_fd(S,gr,basis,score['physical'],cfg['directions'][1],cfg['signed_step']),contact=cf)
                st['checks'].append(check);save()
                errors=[*check['Gram'],*check['log'],check['hold'],cf['relative']]
                if not np.isfinite(errors).all() or max(errors)>cfg['jac_tol']:
                    st['candidates'].append(dict(level=level,it=it,rejected='signed check',errors=errors));break
                span,detail=repair_directions(S,gr,deriv,score['physical'],basis,lev)
                check['operators']=detail;changed=False
                for fraction in cfg['fractions']:
                    for index,direction in enumerate(span):
                        coeff=fraction*direction
                        candidate=Surface(S,basis,coeff)
                        try:g1,z=observe(candidate,nets[:2],ph)
                        except FAIL as ex:
                            st['candidates'].append(dict(level=level,it=it,rejected=str(ex),direction=index,fraction=fraction));continue
                        ok=improves(z,score)
                        row=dict(level=level,it=it,direction=index,fraction=fraction,accepted=bool(ok),
                                 geometry_passes=bool(geometry_passes(z['physical'])),**compact(z))
                        st['candidates'].append(row)
                        if ok:
                            S,gr,score=candidate,g1,z;changed=True
                            st['accepted'].append(dict(level=level,it=it,knots=knots.tolist(),angular=lev['angular_modes'],
                                coefficients=coeff.tolist(),geometry_passes=row['geometry_passes']))
                            if row['geometry_passes']:feasible=S
                            print('measured full-space step',level,it,row,flush=True);break
                    if changed:break
                save()
                if not changed:break
            stage=dict(level=level,three_grids=[],has_observed_feasible=feasible is not None)
            for k,net in enumerate(nets):
                phases=ph if k<2 else np.linspace(0.,np.pi,2*lev['phases']+1).tolist()
                gg,z=observe(S,[net],phases)
                detail=report(S,gg[0]);row=dict(**compact(z),sections=detail,phase_metric=z['gram'][0],physics=z['physical'][0])
                stage['three_grids'].append(row)
                print('true broad-shoulder result',level,k,compact(z),detail['entire'],flush=True)
                geom=gg[0]
                np.savez_compressed(out/('core-%d-%d.npz'%(level,k)),y=geom.y,phi=geom.p,tangents=geom.actual,target_cholesky=geom.L)
            st['stages'].append(stage);save()
            st['mesh_exports']=write_meshes(S,nets[-1],[0.,np.pi/2,np.pi],out,snapshot);save()
        st['status']='finite complete fixed-material schedule'
    except Budget as ex:st['status']='time budget at '+str(ex)
    except FAIL as ex:st['status']='unresolved finite physical evaluation: '+str(ex)
    finally:
        st['costs']=dict(book.work);st['calls']=dict(book.calls);save()
        print(st.get('status','unexpected'),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--config',type=Path,required=True)
    run(json.loads(parser.parse_args().config.read_bytes()))
