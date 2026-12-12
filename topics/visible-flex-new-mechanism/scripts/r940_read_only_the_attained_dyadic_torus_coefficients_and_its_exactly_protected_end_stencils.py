"""Read the two attained dyadic physical arrays without reconstructing an older optimization history."""
import ast
import json
import math
import subprocess
from fractions import Fraction
from pathlib import Path
from types import SimpleNamespace,ModuleType
import numpy as np
from flint import arb
from scipy.interpolate import BSpline
from scipy.optimize import minimize
from scipy.sparse import csr_matrix,hstack,vstack
from scipy.sparse.linalg import cg,LinearOperator
from scipy.spatial import cKDTree,ConvexHull,distance

SH=(97,101)
DEN=2**32
C4=48911034280
C4ZIP='ff7ccf9f9c5cfda6904c601168f22bb888e651fbc6329c026ac55ba90441f5bd'
C4PAR='attained_exact_dyadic_world_coefficients_after_coupled_contact_projection.npz'
C5PAR='the_selected_biquintic_world_after_releasing_its_initial_and_final_shapes.npz'
C5OUT='two_free_endpoint_shapes_and_an_interior_field_on_the_explicit_focal_repair_torus.json'
C5FIELDS='common_and_two_independent_time_fields_in_actual_biquintic_control_coordinates.npz'


def select(name,names,extra=None):
    # These pinned scientific modules also have unneeded historical constructors. Compile only the specified definitions.
    code=Path(name+'.py').read_text();module=ast.parse(code)
    def selected(node):
        if isinstance(node,(ast.FunctionDef,ast.ClassDef)):return node.name in names
        if isinstance(node,ast.Assign):return any(isinstance(t,ast.Name) and t.id in names for t in node.targets)
        return False
    sub=ast.Module(body=[n for n in module.body if selected(n)],type_ignores=[])
    env=ModuleType(name);env.__dict__.update(dict(np=np,Path=Path,Fraction=Fraction,F=Fraction,math=math,subprocess=subprocess,
       arb=arb,BSpline=BSpline,csr_matrix=csr_matrix,hstack=hstack,vstack=vstack,LinearOperator=LinearOperator,cg=cg,
       cKDTree=cKDTree,ConvexHull=ConvexHull,distance=distance,minimize=minimize,DEN=DEN,SH=SH))
    env.__dict__.update(extra or {})
    exec(compile(sub,name+'.py','exec'),env.__dict__)
    if set(names)-set(env.__dict__):raise RuntimeError(('missing scientific definition',name,set(names)-set(env.__dict__)))
    return env


geom=select('geometry',['ORD','_b','axis','Basis'])
spline=select('spline',['CPP'])
marks=select('marks',['cardinal','exact_at'],dict(N=SH[0],M=SH[1]))
cert=select('exact_knots_diameter',['CPP','prepare','diameter','aq','exact_point','diameter_lower','certify_overload'],dict(
    spline=spline,marks=marks,SH=SH,Basis=geom.Basis))
methods=select('parent_quintic',['points','least_eigenvalue','whole_edge_lower'])
parent=SimpleNamespace(geom=geom,cert=cert,points=methods.points,whole_edge_lower=methods.whole_edge_lower)
harm=select('harmonic_rows',['geometry','PeriodicForms'])
raw_stresses=select('released_world_source',['raw_stresses'],{'harmonic':harm}).raw_stresses
repair=select('contact_rows',['at','packet','cuts','focal_state','load_rows','top','finite_geometry','exact_failure','actual_prices'],
              dict(parent=parent,np=np))
previous=SimpleNamespace(ID=C4,OUT=C5OUT)


def load_world(p,run_id,zip_hash):
    bound=json.loads((p/'bound_complete_physical_parent.json').read_text())
    rec=json.loads((p/C5OUT).read_text())
    if (bound['run'],bound['sha256'])!=(run_id,zip_hash) or rec['source']!=C4 or rec['source_zip']!=C4ZIP or not rec['finished']:
        raise ValueError('wrong released world')
    pick=rec['selected'];old=pick is None;h=0 if old else pick;ep=rec['trials'][h]['endpoint']
    with np.load(p/(C4PAR if old else C5PAR),allow_pickle=False) as z:
        if int(z['denominator'])!=DEN or str(z['ref'])!=rec['reference']:raise ValueError('wrong control scale or metric')
        if old:
            if int(z['source'])!=48905054328 or z['choice'].tolist()!=[0,0,4] or rec['parent']!=[0,0,4]:raise ValueError('wrong attained C4 array')
        elif int(z['source'])!=C4 or int(z['choice'])!=pick:raise ValueError('wrong attained C5 array')
        K=z['controls'].astype(np.int64);tk=z['times'].copy()
    with np.load(p/C5FIELDS,allow_pickle=False) as z:
        if int(z['source'])!=C4 or int(z['denominator'])!=DEN or not np.array_equal(z['knots'],tk):raise ValueError('wrong protected control masks')
        stored=z['fields']
    if stored.shape!=(3,3,*SH,3) or K.shape!=(382,*SH,3) or len(tk)!=382 or not np.all(np.diff(tk)>0):raise ValueError('unexpected true world dimensions')
    # Every preceding field was zero on every protected stencil before saving. Any nonzero entry witnesses an allowed control.
    mask=np.any(stored!=0,axis=(0,1,4))
    if int((~mask).sum())<rec['protected_control_count'] or not ep['valid']:raise ValueError('unprotected endpoint data')
    pair=np.asarray(ep['terminal_pair']);B=geom.Basis(pair,*SH,0)
    mask.ravel()[np.unique(B.b[0].indices)]=False
    if not mask.any():raise ValueError('empty released endpoint space')
    return K,tk,ep,mask,pick,rec['reference']


def inherited_ends(ep,K):
    cap=cert.diameter(K[0]);old=Fraction(*ep['D_rational']);C,O=cert.aq(cap),cert.aq(old)
    delta=(arb(ep['image'])+(O-C)/2).lower()
    signs=[(arb(x)*O/C).lower() for x in ep['signed']]
    lo,q=cert.diameter_lower(K[0])
    return dict(valid=bool(delta>0 and min(signs)>arb(3)/10),D=str(C),D_rational=[cap.numerator,cap.denominator],
                D_lower_rational=[lo.numerator,lo.denominator],D_lower_witness=q,signed=list(map(str,signs)),
                image=str(delta),terminal_pair=ep['terminal_pair'])
