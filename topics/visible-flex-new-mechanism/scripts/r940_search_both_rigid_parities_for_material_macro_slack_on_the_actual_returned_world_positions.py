"""Identify both parity-specific endpoint landmark groups using the existing whole-rotation certificates."""
import ast
from fractions import Fraction as Q
from hashlib import sha1
from math import isqrt
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from r935_displacement_for_two_cartesian_endpoint_arrays_and_the_davenport_pencils import exact_finite_certificate

def optimizer():
    # These two portable functions do not require the specific helical surface classes in their parent module.
    raw=Path(__file__).with_name("torsion_helix_native_closed_phase_registration.py").read_bytes()
    if sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()!="d15159faa0d60641405960074081ea4a149524a8":
        raise ValueError("different marked rotation optimizer")
    functions=[node for node in ast.parse(raw).body if isinstance(node,ast.FunctionDef) and node.name in ("optimized","procrustes")]
    if len(functions)!=2:raise ArithmeticError("incomplete parity optimizer")
    env=dict(np=np,minimize=minimize)
    exec(compile(ast.Module(body=functions,type_ignores=[]),str(Path(__file__)),"exec"),env)
    return env["optimized"]

def price(w,z,ep):
    X=w[0,:,0];Y=w[-1,:,0];calc=optimizer();sets=[]
    for sign in (-1,1):
        ids,wt,history=calc(X,Y,sign,24)
        sets.append(dict(parity=sign,vertices=list(map(int,ids)),weights=list(map(int,wt)),
                         material=z[ids].tolist(),search_squared_trace=history))
    tree=exact_finite_certificate(X,Y,dict(components=sets),branches=600,bits=54)
    sq=min(Q(entry[1]) for entry in tree["both_weighted_squared_minima"])
    bits=2**48;low=Q(isqrt(sq.numerator*bits*bits//sq.denominator),bits)
    return dict(table=tree,components=sets,binary_endpoint_motion_lower=str(low),display=float(low),
                old_continuous_two_mark_lower=ep["material_lower"],
                extra_tolerance_for_the_combined_endpoint_position_errors=str(low-Q(ep["material_lower"])),
                actual_continuum_for_these_new_materials=False)
