"""Admissible smooth labelled paths from every tested entrance to the complete hard rim.

These are finite quadrature observations. Each path tangent, material Jacobian and
physical shape column is evaluated on the same annulus as the three form rows.
"""
import numpy as np
from r885_complete_named_scientific_operands import aid
from r888_displaced_oval_and_true_offset_cap import RIM,HALF,TOP,TWO_PI
from r888_full_displaced_cap_material_and_shape import BASE_N,ref,data


def paths(u,n):
    roots=TWO_PI*np.arange(n)/n
    phase=[];slope=[]
    for a,b in ((0.,0.),(-1.35,0.),(-.7,0.),(.7,0.),(1.35,0.),(0.,-.45),(0.,.45)):
        phase.extend(roots+a*u+b*np.sin(np.pi*u))
        slope.extend(np.full(n,a+b*np.pi*np.cos(np.pi*u)))
    return np.asarray(phase),np.asarray(slope)


def path_traces(book,labs,q,t,columns,n):
    group=list(map(list,labs));parts=[]
    for u in t:
        phi,omega=paths(u,n)
        target=book.unit("immutable_source_metric_at_exact_material_radius",[float(u),BASE_N],lambda:ref(u))
        def at():
            z=data(u,phi,labs,q,target,columns)
            tangent=z["six"][1]+omega[:,None]*z["six"][2]
            speed=np.linalg.norm(tangent,axis=-1)
            if np.min(speed)<1e-10:raise ValueError("nonregular finite material path")
            out=dict(speed=speed,positions=z["six"][0],angles=phi,angular_derivatives=omega)
            if columns:
                d=z["columns"][1]+omega[:,None,None]*z["columns"][2]
                out["dspeed"]=np.einsum("pi,pik->pk",tangent/speed[:,None],d)
            return out
        parts.append(book.unit("real_admissible_boundary_path_tangents_and_actual_columns",
                        [group,aid(q),float(u),n,columns],at))
    def collect():
        speed=np.stack([p["speed"] for p in parts]);pos=np.stack([p["positions"] for p in parts])
        I=np.trapezoid(speed,t,axis=0)
        chord=float(np.hypot(.885-RIM,TOP-HALF))
        d=np.maximum(0.,1-I/chord)
        out=dict(actual_path_labels=parts[0]["angles"],entrance_to_rim_chord=chord,
            length=I,normalized_signed_gap=1-I/chord,rows=d,
            polyline_length=np.sum(np.linalg.norm(np.diff(pos,axis=0),axis=-1),axis=0),
            minimum_path=int(np.argmin(I)))
        if columns:
            dI=np.trapezoid(np.stack([p["dspeed"] for p in parts]),t,axis=0)
            out["jacobian"]=-dI/chord*(d>0)[:,None]
        return out
    return book.unit("whole_boundary_path_integrals_against_long_point_chord",
                      [group,aid(q),aid(t),n,columns],collect)


def path_report(z):
    i=z["minimum_path"]
    return dict(count=len(z["length"]),minimum_path=i,minimum_sampled_length=float(z["length"][i]),
        corresponding_polyline_lower=float(z["polyline_length"][i]),fixed_far_chord=z["entrance_to_rim_chord"],
        deficit=float(z["rows"][i]),continuous_path_upper_certified=False)
