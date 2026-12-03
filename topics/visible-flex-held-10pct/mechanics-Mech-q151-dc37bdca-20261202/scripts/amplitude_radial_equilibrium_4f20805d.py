"""Re-equilibrate a signed K17 field on source-aligned quadrature in its original material frame."""
import argparse
from copy import copy
import hashlib
import inspect
import json
from pathlib import Path
from types import SimpleNamespace
import tempfile

import numpy as np
from scipy.linalg import cho_factor, cho_solve

from amplitude_grid_correct_4f20805d import DEFAULT_SOURCE, archive_source, save, sha
from amplitude_paths_4f20805d import PathSolver, provenance
from amplitude_source_section_4f20805d import OriginalSpans, native_tangent, write_array
from free_paths_readback_4f20805d import choose_root, verified_rows
from free_shell_4f20805d import FreeShell
from q151_geometry import Q151Geometry
from q151_ritz import L, R


SELECTIONS = {
    'full90': ('amplitude', 200, 'from-full', 90., '57df18c098ee30b2013e31bc0860f21a3babd7bcecd58ae25cec353a4da1ef8c'),
    'zero90': ('amplitude', 224, 'from-full', 90., '8f706d84bafc02694f222b264a0c79c9fdae97519cc586468b1ecff359a0a1cf'),
    'well30': ('cycle', 6, 'forward', 30., 'ef701c1f5a5648ce74c660afa4d5a875518341cd24029dd44514567c4bb71012'),
}
REVISION = 'fa0a95e4e175de96e00964c071820d20b799863f'
GATE = 2.e-5
RULES = ((3, 128, 16), (5, 128, 32))


def digest(array):
    return hashlib.sha256(np.ascontiguousarray(array, dtype='<f8').tobytes()).hexdigest()


def signed_source(a, scratch):
    kind, ordinal, branch, degree, known_x = SELECTIONS[a.case]
    req = SimpleNamespace(base=a.base, archive=a.archive, source=DEFAULT_SOURCE, kind=kind)
    path, receipt_path, receipt = archive_source(req, scratch)
    doc = json.loads(path.read_bytes())
    p = doc['provenance']
    identity = [p[k] for k in ('input_sha256', 'script_sha256', 'parameter_sha256', 'settings', 'numpy')]
    sig = hashlib.sha256(json.dumps(identity, sort_keys=True).encode()).hexdigest()
    if sig != doc['checkpoint_signature'] or p['source_revision'] != REVISION:
        raise ValueError('Original source signature differs')
    root = choose_root(path.parent/'states', path, doc)
    entry = verified_rows(path, root, doc, receipt)[ordinal]
    if (entry['group'], entry['degree'], entry['x_sha256']) != (branch, degree, known_x):
        raise ValueError('Unexpected signed parent')
    row = entry['row']
    if (doc['stationarity_gate'] != GATE or doc['kind'] != kind
        or [doc[k] for k in ('nr','nt','K','M','n_coeff','h_mm','scale')] != [48,128,17,5,576,.6,1.]):
        raise ValueError('Source model differs from the frozen H150 h0.6 K17 request')
    target = row['target_mm']
    expected = {'zero90':0., 'full90':doc['C0_mm'], 'well30':None}[a.case]
    if target != expected or (a.case=='well30' and not 0.48 < row['C_over_C0'] < 0.50):
        raise ValueError('Unexpected signed amplitude or phase constraint')
    with np.load(entry['path'],allow_pickle=False) as z:
        x = z['x']
    src = provenance(a.cache, ('amplitude_paths_4f20805d.py','amplitude_grid_correct_4f20805d.py',
                              'free_paths_readback_4f20805d.py','amplitude_source_section_4f20805d.py',
                              'amplitude_native_quadrature.py','phase_mechanics.py'))
    src['script_sha256'][Path(__file__).name] = sha(Path(__file__))
    # The producer's argv/checkpoint runner was extended later. The PathSolver class,
    # including all of control() and its body-frame whitener, is byte-for-byte unchanged.
    solver_sha=hashlib.sha256(inspect.getsource(PathSolver).encode()).hexdigest()
    if (solver_sha!='de57468c38ed227ee65b177529e53046560c577f1d01ab583d7ba65bc2a9f18a'
        or p['script_sha256']['amplitude_paths_4f20805d.py']!='3ab419cf85328fa552002e8fb0aeb0ccbb15071d04de297b036dbd0548875eef'
        or src['input_sha256'] != p['input_sha256'] or any(src['script_sha256'][k] != p['script_sha256'][k]
        for k in ('free_shell_4f20805d.py','ritz_tangent.py','q151_ritz.py','q151_geometry.py'))):
        raise ValueError('Physical geometry, affine coordinates or constraint solver changed')
    source = dict(run=DEFAULT_SOURCE[0], archive_id=DEFAULT_SOURCE[2], archive_sha256=DEFAULT_SOURCE[3],
                  source_revision=REVISION, original_PathSolver_class_sha256=solver_sha, checkpoint_signature=sig, kind=kind, ordinal=ordinal, branch=branch,
                  document_sha256=sha(path), receipt_sha256=sha(receipt_path), previous_parent=entry['parent'],
                  npz_sha256=entry['npz_sha256'], x_sha256=known_x, C_mm=row['C_mm'], S_mm=row['S_mm'],
                  angle_deg=degree, fixed_target_C_mm=target, original_total_J=row['total_J'])
    return doc, row, x, source, src


def gauss(edges, order):
    t, w = np.polynomial.legendre.leggauss(order)
    widths = np.diff(edges)
    if np.any(widths <= 0):
        raise ValueError('Non-positive material span')
    q = (edges[:-1,None]+widths[:,None]*(1+t)/2).ravel()
    weights = (widths[:,None]*w/2).ravel()
    return q, weights


class RadialRule:
    """Keep the 855 original polynomial spans and the full cap; vary order and cap panel count."""
    def __init__(self, geom, order, nt, cap_panels, uniform_shoulder_panels=None):
        self.u = np.arange(nt)*2*np.pi/nt
        self.wu = np.full(nt, 2*np.pi/nt)
        knots = geom.data['knots']
        if len(knots)!=856 or knots[0]!=0 or knots[-1]!=L:
            raise ValueError('Unexpected material shoulder knots')
        shoulder = list(knots)
        # Avoid creating a near-zero panel when two descriptions of the same join differ by one ULP.
        for x in (float(geom.data['lift_width']), .75*L):
            if np.min(abs(knots-x))>16*np.finfo(float).eps*max(1.,abs(x)):
                shoulder.append(x)
        shoulder_edges=np.sort(shoulder) if uniform_shoulder_panels is None else np.linspace(0.,L,uniform_shoulder_panels+1)
        edges = {'shoulder': shoulder_edges, 'cap': np.linspace(0.,R,cap_panels+1)}
        self.axes = {}
        axes = {}
        for chart, edge in edges.items():
            q, w = gauss(edge, order)
            # The cap is integrated all the way to its polar endpoint by an open Gauss rule.
            if not np.all(w>0) or not np.allclose([w.sum(),w@q,w@(q*q)],
                    [edge[-1],edge[-1]**2/2,edge[-1]**3/3], rtol=5.e-14, atol=1.e-15):
                raise ValueError('Quadrature does not integrate the constant, linear and quadratic moments')
            self.axes[chart] = q,w
            axes[chart] = dict(panels=len(edge)-1, nodes=len(q), edges_sha256=digest(edge),
                               q_sha256=digest(q), weights_sha256=digest(w), q_first=q[0], q_last=q[-1])
        self.meta = dict(order=order, nt=nt, source_aligned=uniform_shoulder_panels is None, original_shoulder_knots=len(knots),
                         original_shoulder_knots_sha256=digest(knots), cap_panels=cap_panels,
                         axes=axes, u_sha256=digest(self.u), angular_weights_sha256=digest(self.wu))

    def integration(self, chart, side):
        q,w = self.axes[chart]
        return q,w,self.u,self.wu


class SplitQuadrature(OriginalSpans):
    def __init__(self,shell,rule,cache):
        self.shell,self.rule = shell,rule
        self.cached = list(super().blocks()) if cache else None

    def blocks(self):
        if self.cached is None:
            yield from super().blocks()
        else:
            for block,j,sign in self.cached:
                # OriginalSpans.evaluate temporarily replaces block.jets with the current field.
                # A shallow private receiver keeps that override out of the next iteration.
                yield copy(block),j,sign

    def energy_gradient(self,x):
        E=0.
        g=np.zeros_like(x)
        for block,_,_ in self.blocks():
            e,f=block.energy_gradient(x)
            E+=e
            g+=f
        return E,g


def transfer(shell,x,row):
    """Check all six original jets at native nodes of both physical charts and hemispheres."""
    peaks=np.zeros(6)
    ref=np.zeros(6)
    # Evaluate the original in-memory producer once, then take the exact same points from its sampler.
    y=shell.jets(x)
    jj=np.array([0,3,13,31,55,79,108,127])
    for side in (1,-1):
        for chart in ('shoulder','cap'):
            ix=np.flatnonzero((shell.grid.side==side)&((shell.grid.dq<0)==(chart=='shoulder')))
            ii=ix[np.linspace(0,len(ix)-1,5,dtype=int)]
            sampled=shell.sample(chart,shell.grid.q[ii],shell.grid.u[jj],side).jets(x)
            native=y[:,ii][:,:,jj]
            peaks=np.maximum(peaks,np.max(abs(sampled-native),axis=(1,2,3)))
            ref=np.maximum(ref,np.max(abs(native),axis=(1,2,3)))
    off,A=shell.projected_equator(np.deg2rad(row['degree']))
    C,S=off+A@x
    E,_=shell.energy_gradient(x)
    scaled=peaks/np.maximum(1.,ref)
    if (max(scaled)>1.e-9 or abs(E/1000-row['total_J'])>max(1.e-12,abs(row['total_J'])*1.e-9)
        or max(abs(C-row['C_mm']),abs(S-row['S_mm']),np.max(abs(shell.gauge@x)))>1.e-8):
        raise ValueError('Signed parent lost its source jets, energy, material ring or gauge')
    return dict(native_nodes=160, absolute_by_jet=peaks.tolist(),relative_by_jet=scaled.tolist(),
                native_total_J=E/1000,native_ring_C_S_mm=[C,S],native_pose_inf=float(np.max(abs(shell.gauge@x))),
                original_ring_q=shell.grid.q[shell.rings].tolist(),orbital_FFT_length=shell.grid.nt*shell.grid.ss)


def assess(shell, solver, row, x, force):
    fixed=row['target_mm'] is not None
    offset,A,*_,D,norm=solver.control(row['degree'],fixed)
    C,S=offset+A@x
    p=D.T@force
    active=not fixed and C<=1.e-7
    reaction=float(p[0]/norm) if active else None
    if active:
        p[0]=min(0.,p[0])
    J=A if fixed or active else A[1:2]
    JW=J@solver.W
    lag=-np.linalg.solve(JW@JW.T,JW@(solver.W.T@force))
    err=float(max(abs(S),abs(C-row['target_mm']) if fixed else max(-C,0.)))
    pose=float(np.max(abs(shell.gauge@x)))
    return dict(projected_inf=float(max(abs(p))), projected_l2=float(np.linalg.norm(p)), stationarity_gate=GATE,
                stationarity_pass=bool(max(abs(p))<=GATE), C_mm=C,S_mm=S,C_over_C0=C/shell.natural_C,
                active_C_nonnegative=active, boundary_reaction_N=reaction,
                constraint_error_mm=err, pose_error=pose, constraint_pose_pass=bool(max(err,pose)<=1.e-8),
                C_reaction_N=float(-lag[0]) if len(lag)==2 else None,
                torque_Nm=float(((2*S*lag[0] if len(lag)==2 else 0)-2*C*lag[-1])/1000))


def corrected(a,shell,solver,rule,row,parent,result):
    x=parent.copy()
    fixed=row['target_mm'] is not None
    offset,A,*_,D,_=solver.control(row['degree'],fixed)
    E,g=rule.energy_gradient(x)
    eigen=None
    checkpoint=a.out/'states'/'radial_equilibrium.npz'
    checkpoint.parent.mkdir(exist_ok=True)
    signature=result['contract_sha256']
    counter=0
    if a.resume:
        with np.load(a.resume,allow_pickle=False) as z:
            if str(z['contract'])!=signature or z['x'].shape!=x.shape or not np.isfinite(z['x']).all():
                raise ValueError('Invalid resumed radial equilibrium coordinates')
            x=z['x'].copy()
            counter=int(z['iteration'])
            E,g=rule.energy_gradient(x)
        result['resume']=dict(state_sha256=sha(a.resume),x_sha256=digest(x),iteration=counter)
    for i in range(counter,counter+a.max_steps+1):
        check=assess(shell,solver,row,x,g)
        h=dict(iteration=i,total_J=E/1000,x_sha256=digest(x),**check)
        result['iteration_history'].append(h)
        write_array(checkpoint,x,signature,i)
        save(a.out/'radial_equilibrium.json',result)
        if not check['constraint_pose_pass'] or shell.strains(x)['registration_min_eigen_mm2']<=0:
            raise ValueError('Correction left the source tangent or rigid registration')
        if check['stationarity_pass'] or i==counter+a.max_steps:
            break
        p=D.T@g
        if eigen is None:
            vals,V=native_tangent(shell,parent,D)
            result['original_compact_preconditioner_eigenvalue_range']=[float(vals[0]),float(vals[-1])]
            if vals[0]<=0:
                raise ValueError('Signed minimum has an indefinite native preconditioner')
            eigen=(vals,V)
        vals,V=eigen
        if not fixed and check['active_C_nonnegative'] and p[0]>0:
            # Enforce zero outward motion on a strictly active lower amplitude bound.
            Hzz=(V[1:]*vals)@V[1:].T
            dz=np.r_[0.,-cho_solve(cho_factor(Hzz),p[1:])]
        else:
            dz=-(V@((V.T@p)/vals))
        dx=D@dz
        slope=float(p@dz)
        if not np.isfinite(slope) or slope>=0:
            raise ValueError('Native tangent did not supply a descent direction')
        C=float(offset[0]+A[0]@x)
        dC=float(A[0]@dx)
        limit=min(1.,max(0.,C)/-dC) if not fixed and dC<0 else 1.
        if limit==0:
            result['stop_reason']='phase bound requires a new one-sided direction'
            break
        if i==counter:
            # Two central energy differences along the actual constrained direction, in original whitened units.
            length=np.linalg.norm(dz)
            u=dx/length
            eps=1.e-4
            line,_=rule.line(x,u,np.array([eps,-eps,.5*eps,-.5*eps]))
            a1,a2=(line[0]-line[1])/(2*eps),(line[2]-line[3])/eps
            analytic=slope/length
            err=abs((4*a2-a1)/3-analytic)
            h['directional_derivative']=dict(step=eps, two_central=[a1,a2], analytic=analytic, richardson_abs_error=err)
            if err>2.e-8+2.e-5*abs(analytic):
                raise ValueError('Coarse quadrature first variation failed the energy check')
        for step in limit*(.5**np.arange(14)):
            y=x+step*dx
            new_E,new_g=rule.energy_gradient(y)
            if np.isfinite(new_E) and new_E<E and new_E<=E+1.e-4*step*slope:
                h['accepted_step']=float(step)
                x,E,g=y,new_E,new_g
                break
        else:
            result['stop_reason']='coarse energy Armijo search exhausted'
            break
    return x,checkpoint


def run(a,tmp):
    doc,row,parent,source,src=signed_source(a,tmp)
    a.out.mkdir(parents=True,exist_ok=True)
    result=dict(schema='q151-source-aligned-radial-equilibrium-4f20805d-v1', case=a.case,
                source=source, provenance=src, original_C0_mm=doc['C0_mm'],rules=[],
                original_mode_counts=[doc[k] for k in ('nr','nt','K','M')], phase_carriers_deg=doc['raw_angles_deg'])
    geom=Q151Geometry.from_cache(a.cache)
    specs=((4,128,15,96),(4,128,30,192)) if a.uniform_pilot else RULES
    rules=[RadialRule(geom,*spec) for spec in specs]
    result['rules']=[r.meta for r in rules]
    contract=dict(source=source, original_shell=doc['provenance']['script_sha256'],implementation=src['script_sha256'],
                  rules=result['rules'],gate=GATE,stored_angles=doc['raw_angles_deg'])
    result['contract_sha256']=hashlib.sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
    if a.mode=='source':
        result['status']='signed_parent_and_positive_axis_moments_verified'
        save(a.out/'source_check.json',result)
        return
    shell=FreeShell(a.cache,doc['nr'],doc['nt'],doc['K'],doc['M'],doc['h_mm'],
                    angles=doc['raw_angles_deg'],scale=doc['scale'],grid_dir=a.grid_dir)
    shell._geom=geom
    result['transfer']=transfer(shell,parent,row)
    if a.mode=='transfer':
        result['status']='sampled_six_jet_transfer_verified'
        save(a.out/'transfer_check.json',result)
        return
    solver=PathSolver(shell,SimpleNamespace(maxiter=0,stationarity=GATE))
    result['old_native_parent']=assess(shell,solver,row,parent,shell.energy_gradient(parent)[1])
    if not result['old_native_parent']['stationarity_pass']:
        raise ValueError('Old native parent cannot reproduce the original gate')
    result.update(status='working',iteration_history=[],complete=False)
    save(a.out/'radial_equilibrium.json',result)
    coarse=SplitQuadrature(shell,rules[0],True)
    x,checkpoint=corrected(a,shell,solver,coarse,row,parent,result)
    result['corrected_x_sha256']=digest(x)
    result['checkpoint_sha256']=sha(checkpoint)
    result['coefficient_step_l2']=float(np.linalg.norm(x-parent))
    obs,g,_=coarse.evaluate(x)
    del coarse
    result['coarse']=dict(**obs,**assess(shell,solver,row,x,g))
    save(a.out/'radial_equilibrium.json',result)
    fine=SplitQuadrature(shell,rules[1],False)
    obs,g,_=fine.evaluate(x)
    result['fine']=dict(**obs,**assess(shell,solver,row,x,g))
    comparisons={}
    for k in ('membrane_J','bending_J','total_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs'):
        lo,hi=result['coarse'][k],result['fine'][k]
        scale=max(abs(lo),abs(hi))
        rel=abs(hi-lo)/scale if scale else 0.
        comparisons[k]=dict(coarse=lo,fine=hi,relative_difference=rel,passes=bool(rel<=.02))
    result['adjacent_2pct']=comparisons
    result['old_native_corrected']=assess(shell,solver,row,x,shell.energy_gradient(x)[1])
    levels=[result['coarse'],result['fine']]
    result['two_radial_stationarity_pass']=all(r['stationarity_pass'] and r['constraint_pose_pass']
                                               and r['min_area_ratio']>0 for r in levels)
    result['all_six_quadrature_metrics_2pct']=all(m['passes'] for m in comparisons.values())
    result['changed_parent']=result['corrected_x_sha256']!=source['x_sha256']
    result['complete']=True
    result['accepted_radial_correction']=bool(result['two_radial_stationarity_pass'] and
                 result['all_six_quadrature_metrics_2pct'] and result['changed_parent'])
    result['status']='radial_correction_passed' if result['accepted_radial_correction'] else 'radial_correction_unresolved'
    result['scope']='Adjacent radial first variations on the same original field space and native ring. Peak entries are integration-node extrema. Displacement-space convergence, complete corrected Hessian inertia, dedicated hotspot searches and continuation are outside this three-control diagnostic.'
    save(a.out/'radial_equilibrium.json',result)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--case',choices=SELECTIONS,required=True)
    parser.add_argument('--uniform-pilot',action='store_true',
                        help='Correct at uniform 96 x 128, then check 192 x 128. The default uses the original shoulder spans.')
    parser.add_argument('--mode',choices=('source','transfer','correct'),default='correct')
    parser.add_argument('--cache',type=Path,required=True)
    parser.add_argument('--grid-dir',type=Path)
    parser.add_argument('--archive',type=Path)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--resume',type=Path)
    parser.add_argument('--max-steps',type=int,default=14)
    args=parser.parse_args()
    if args.max_steps<1:
        parser.error('--max-steps must be positive')
    with tempfile.TemporaryDirectory(prefix='radial-input-',dir=args.grid_dir if args.grid_dir and args.grid_dir.is_dir() else None) as scratch:
        run(args,Path(scratch))


if __name__=='__main__':
    main()
