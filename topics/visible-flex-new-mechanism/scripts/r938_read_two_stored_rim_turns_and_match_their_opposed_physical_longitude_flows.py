"""Hold the measured hard turns, change the whole middle, and read the two full crossed-angle fields."""
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.interpolate import BPoly, CubicSpline

from r938_fit_a_physical_longitude_annulus_to_orthogonal_latitude_speed_expansion_and_curvature import FlowBridge, LongitudeSurface
from r938_measure_full_two_ended_spatial_turns_and_the_horizontally_ruled_bridge_on_the_single_smyth_carrier import ShiftedCap
from r938_release_the_size_and_terminal_turn_of_the_flat_rolled_southern_polar_receiver import ReleasedReceiver
from r938_measure_whole_spheres_after_the_true_curvature_diameter_and_normal_ball_tests_on_both_released_polar_meridians import actual, clean, cross_chords, frozen, layout, mag, PER, sc, sparse, with_hard
from r938_turn_the_complete_smyth_and_rolled_polar_rims_toward_vertical_rulings_and_join_the_two_space_curves import evaluate_columns

class StoredTurn:
    def __init__(self,z,key):
        self.curve=BPoly(z[key+'_c'],z[key+'_x'])
        self.length=z[key+'_length']
        self.terminal=self.curve(1.)
    def at(self,t):
        return tuple(evaluate_columns(self.curve,t,j) for j in range(3))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes())
    out=Path(sys.argv[2]);beg=time.perf_counter_ns()
    src=Path('restored-fine.npz')
    assert hashlib.sha256(src.read_bytes()).hexdigest()==cfg['fine_sha256']
    z=np.load(src)
    X,u=z['X'],z['u']
    T,E,N=[z['F'][:,:,k] for k in range(3)]
    P,v=float(z['P']),float(z['v'])
    donor=(X,T,P*E,-sc(z['n'],N),v*E-P*sc(z['m'],N),-P*v*T-P**2*sc(z['ell'],N))
    xh=z['cloud_X'].reshape(-1,3);nh=z['cloud_N'].reshape(-1,3)
    xh,nh=sparse(xh,nh/mag(nh)[:,None],1200)
    r=cfg['radius']
    rec=dict(parents=[],previous_midfield_evaluations=0)
    def save():
        rec['elapsed_ns']=time.perf_counter_ns()-beg
        f=out/'summary.tmp';f.write_text(json.dumps(rec,default=clean,indent=2)+'\n');f.replace(out/'summary.json')
    save()
    for j in cfg['parents']:
        path=Path('two-ended-spatial-turn-'+str(j)+'-registered-definition.npz')
        state=np.load(path)
        north,south=StoredTurn(state,'north'),StoredTurn(state,'south')
        assert np.max(abs(north.terminal-state['terminal_upper']))<1e-12
        assert np.max(abs(south.terminal-state['terminal_lower']))<1e-12
        uu=state['angles']
        assert len(uu)%2==0 and np.max(abs(uu-PER*np.arange(len(uu))/len(uu)))<1e-12
        cut,bend,pole,axis,phase,*_=state['parameters']
        cap=ReleasedReceiver(cut,bend,pole,axis,start=.17)
        shift=ShiftedCap(cap,phase);right=shift.jet(cut,u)
        cx,cn=cap.cloud(25,107)
        cloud=(np.vstack((xh,cx)),np.vstack((nh,cn)))
        surface=LongitudeSurface(north,south)
        parent=dict(parent=j,source_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),worlds=[])
        rec['parents'].append(parent)
        for stage in range(2):
            if stage:
                parent['optimization']=surface.fit(cfg['steps'],cfg['curvature_goal'])
                print('PHYSICAL_FIT',json.dumps(dict(parent=j,history=parent['optimization']),default=clean),flush=True);save()
                if not any(a.get('accepted',0)>0 for a in parent['optimization']):
                    parent['kept_initial_surface']=True;continue
            q=np.unique(np.r_[0.,1.,np.linspace(.002,.998,62)])[:,None]
            phi=layout(193,.69)[None,:]
            A,B,C,zq,_,_,_=surface.diagnostics(q,phi)
            certificate=dict(physical_log_speed_range=float(np.max(np.ptp(A,axis=1))),
                physical_expansion_range=float(np.max(np.ptp(B,axis=1))),maximum_sampled_curvature=float(np.max(abs(C))),
                largest_height_derivative=float(np.max(zq)))
            if np.max(zq)>-.02:
                parent.setdefault('discarded',[]).append(dict(stage=stage,diagnostic=certificate))
                continue
            # The geometry is common to the two distinct material correspondences.
            for flow in [False,True]:
                row=dict(stage=stage,opposed_flow=flow,latitude_diagnostics=certificate,observations=[])
                parent['worlds'].append(row)
                try:
                    obj=FlowBridge(north,south,surface,uu,flow)
                    row.update(common_L=obj.L,length_range=[float(obj.total.min()),float(obj.total.max())],
                               original_lift_derivative_min=obj.minimum_angle_speed,
                               one_sided_final_phase_error=obj.flow_mismatch,
                               rim_six=[obj.edge_error(donor,u,0),obj.edge_error(right,u,1)])
                    fx=np.unique(np.r_[0.,1.,np.linspace(.004,.996,73),.0007,.002,.008,.014,.032,.976,.990,.995,.999])
                    _,fd=actual(obj,fx,layout(207,.8),obj.L)
                    spl=[CubicSpline(fx,np.log(fd[k])) for k in ['P','lapse']]
                    name='physical-longitude-'+str(j)+'-'+str(stage)+'-'+str(int(flow))
                    np.savez_compressed(out/(name+'-definition.npz'),shape_coefficients=surface.coefficients,
                        upper_angle=surface.upper.start,lower_angle=surface.lower.start,angles=uu,material_angle_x=obj.angle.x,
                        material_angle_c=obj.angle.c,mid_x=obj.mid_knots,mid_arc=obj.mid_arc,common_L=obj.L,total=obj.total,
                        frozen_x=fx,frozen_p=fd['P'],frozen_lapse=fd['lapse'])
                    for nr,nu,offset in cfg['held']:
                        xx=np.unique(np.r_[0.,1.,(np.arange(nr)+offset)/nr,.0004,.0011,.0037,.006,.016,.031,.954,.978,.993,.9993])
                        stats,field=actual(obj,xx,layout(nu,1+offset),obj.L)
                        stats['frozen_gram']=frozen(field,spl)
                        stats['signed_world']=with_hard(field,cloud,r)
                        stats['quarter']=cross_chords(field,r,shift,X,u)
                        row['observations'].append(stats)
                        np.savez_compressed(out/(name+'-'+str(nu)+'.npz'),**field)
                        save()
                except (ValueError,ArithmeticError) as err:
                    row['error']=str(err)
                print('PHYSICAL_LONGITUDE_WORLD',json.dumps(dict(parent=j,**row),default=clean),flush=True);save()
    rec['complete']=True;save()
    print('PHYSICAL_LONGITUDE_TOTAL',json.dumps(dict(parents=len(rec['parents']),elapsed_ns=rec['elapsed_ns'])),flush=True)

if __name__=='__main__':
    main()
