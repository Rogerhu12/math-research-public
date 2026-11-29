"""Exact completed R791 material trajectory import, including rigid left transport to other hard outer poses."""
import json
from pathlib import Path

import numpy as np

import r775_two_metric_solver as original
import r791_gauss_darboux_terminal_field as darboux
import r791_true_spatial_meridian as trace
import r796_darboux_position_lift as lift


engine=original.engine


class Archive:
    def __init__(self,root,identity):
        self.root=Path(root)
        def load(name):return json.loads((self.root/(name+'.json')).read_text())
        input_data=load('input-identity');self.identity=engine.digest(engine.plain(input_data).encode())
        self.terminal=load('terminal');self.state=load('continuation')
        if self.identity!=identity or self.terminal['identity']!=identity:
            raise ValueError('different completed R791 trajectory provider')
        for name in ('r791_complete_meridian_continuation.py','r791_gauss_darboux_terminal_field.py',
                     'r791_true_spatial_meridian.py'):
            if input_data['sha256'][name]!=original.hash_file(Path(__file__).parent/name):
                raise ValueError('R791 transferred field interpretation differs: '+name)
        self.material=original.Original(self.root)
        self.build=self.material.read('source_build',[])
        self.rows=[]
        for row in self.state['records']:
            q=np.asarray(row['q_values'],float)
            if engine.array_id(q)!=row['q']:raise ValueError('different original phase coefficients')
            self.rows.append(dict(phase=row['phase'],degree=row['degree'],q=q,fit=row['finite_endpoint_fit'],
                                  completed=True))
        i=self.state['index']
        if i<len(input_data['phases']):
            phase=input_data['phases'][i];degree=self.state['degree'];q=np.asarray(self.state['q'],float)
            ident=engine.array_id(q)
            exact=[self.member('full_hard_endpoint',[phase,degree,ref,ident],optional=True) for ref in (0,1)]
            if all(item is not None for item in exact):
                self.rows.append(dict(phase=phase,degree=degree,q=q,fit=False,completed=False))
        if not self.rows:raise ValueError('no originally measured R791 meridian available')

    def member(self,kind,key,optional=False):
        semantic=[self.identity,kind,key]
        path=self.root/'paid'/(kind+'-'+engine.digest(engine.plain(semantic).encode())+'.npz')
        if optional and not path.exists():return None
        with np.load(path,allow_pickle=False) as z:
            header=json.loads(z['meta'].tobytes())
            if header['semantic']!=semantic:raise ValueError('different paid R791 member labels')
            return engine.Pack.decode(header['tree'],z)

    def phase(self,t):
        if t and t not in self.build.rings:self.build.rings[t]=self.material.read('phase_ring',[t])
        if t and t not in self.build.pulse_cache:self.build.pulse_cache[t]=self.material.read('phase_pulses',[t])
        if self.build.target(t).phase!=t:raise ValueError('R796 actual material phase mismatch')

    def select(self,phase):
        return min(self.rows,key=lambda r:(abs(r['phase']-phase),not r['fit'],not r['completed']))

    def lift(self,paid,phase,ref):
        row=self.select(phase)
        native=row['phase'];degree=row['degree'];q=row['q'];qid=engine.array_id(q)
        self.phase(native);self.phase(phase)
        src=self.member('original_hard_position_and_frame',[native])
        base=([2,3] if row['fit'] else [0,1])[ref-1];k=[native,degree,base,qid]
        traj=self.member('actual_meridian_frame',k,optional=True)
        status='original complete immutable meridian'
        if traj is None:
            # Last incomplete phase may have only its terminal matrix and no complete radial path.
            # The new distinct quadrature is paid for a new entire path rather than repeating any old endpoint grid.
            spacing=(.00191,.00094)[ref-1]
            rule=paid.get('r796_new_complete_material_rule',[degree,spacing],
                          lambda:darboux.rule(self.build,degree,spacing))
            traj=paid.get('r796_missing_complete_path_at_a_new_resolution',[native,degree,spacing,qid],
                          lambda:darboux.evaluate(rule,src,q,trajectory=True))
            status='new complete path on distinct resolution for unavailable donor path'
        dest=paid.get('r796_true_outer_and_inner_frames',[phase],lambda:trace.boundary(self.build,phase))
        key=[native,phase,degree,qid,base,ref,status]
        def move():
            H=traj['all_endpoint_frames'].copy()
            R=dest['frame0']@src['frame0'].T
            if phase!=native:
                H[:,:3,:3]=R[None]@H[:,:3,:3]
                H[:,:3,3]=(H[:,:3,3]-src['point0'])@R.T+dest['point0']
            return dict(actual_grid=traj['actual_grid'],all_endpoint_frames=H,
                        source_grid=engine.array_id(traj['actual_grid']),original_frames=engine.array_id(traj['all_endpoint_frames']),
                        actual_R=R,donor_ends=src,target_ends=dest,transport=status)
        transformed=paid.get('r796_rigid_transport_of_full_meridian',key,move)
        return paid.get('r796_actual_three_angular_jet_splines',key,
                        lambda:lift.from_trajectory(self.build,phase,degree,q,transformed,ref))
