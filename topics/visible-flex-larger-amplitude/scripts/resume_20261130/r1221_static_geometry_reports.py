#!/usr/bin/env python3
"""Original Run156 whole-surface sampled geometry and actual material meshes.
Sampled normal quotients and metric extrema are not interval certificates.
All complete arrays, fields, reports and meshes are retained on the original worker.
"""
from __future__ import annotations
import hashlib,json,math
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
import r1221_run156_seed as seed
from r1221_static_gram_model import FixedGrid,local_geometry,spectral_metric,sample_grid

def identity(path):
    path=Path(path);data=path.read_bytes()
    return {"path":str(path),"bytes":len(data),"sha256":hashlib.sha256(data).hexdigest()}

def clean(value):
    if isinstance(value,dict):return {str(k):clean(v) for k,v in value.items()}
    if isinstance(value,(list,tuple)):return [clean(v) for v in value]
    if isinstance(value,np.ndarray):return clean(value.tolist())
    if isinstance(value,(np.bool_,bool)):return bool(value)
    if isinstance(value,(np.integer,int)):return int(value)
    if isinstance(value,(np.floating,float)):return float(value) if math.isfinite(float(value)) else None
    return value

def write_json(path,value):
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    temp=path.with_suffix(path.suffix+".tmp")
    temp.write_text(json.dumps(clean(value),ensure_ascii=False,sort_keys=True,separators=(",",":"))+"\n")
    temp.replace(path)
    return identity(path)

def caps_samples(nq,nr,phase):
    q=np.arange(nq)*2*math.pi/nq
    rr=np.linspace(0,seed.CAP_R,nr+1)[1:-1]
    qq,rad=np.meshgrid(q,rr,indexing="xy")
    x=np.r_[0.,(rad*np.cos(qq)).ravel()]
    y=np.r_[0.,(rad*np.sin(qq)).ravel()]
    p=seed.cap_points(x,y,True,phase)
    _,hx,hy,hxx,hxy,hyy=seed.cap_height_jet(x,y)
    n=np.stack((-hx,-hy,np.ones_like(x)),axis=1)
    n/=np.linalg.norm(n,axis=1)[:,None]
    co,si=math.cos(phase),math.sin(phase)
    n=np.stack((co*n[:,0]-si*n[:,1],si*n[:,0]+co*n[:,1],n[:,2]),axis=1)
    det=1+hx*hx+hy*hy
    tr=((1+hy*hy)*hxx+(1+hx*hx)*hyy-2*hx*hy*hxy)/det**1.5
    kk=(hxx*hyy-hxy*hxy)/det**2
    cr=np.sqrt(np.maximum(0,tr*tr/4-kk))
    curv=float(np.max(np.maximum(abs(tr/2+cr),abs(tr/2-cr))))
    lower=seed.cap_points(x,y,False,phase)
    ln=np.tile([0.,0.,-1.],(len(x),1))
    return np.vstack((p,lower)),np.vstack((n,ln)),curv

def pair_geometry(points,normals,chunk=192):
    p,n=np.asarray(points,float),np.asarray(normals,float)
    if not (np.all(np.isfinite(p)) and np.all(np.isfinite(n))):
        return {"finite":False,"sampled_normal_radius":None,"sampled_diameter":None,
                "coincident_distinct_sample_pair":None}
    best=math.inf;diam2=0.;worst=None;collision=None
    for lo in range(0,len(p),chunk):
        hi=min(len(p),lo+chunk)
        delta=p[None,:,:]-p[lo:hi,None,:]
        d2=np.einsum("ijk,ijk->ij",delta,delta)
        diam2=max(diam2,float(np.max(d2)))
        dot=abs(np.einsum("ijk,ik->ij",delta,n[lo:hi]))
        self_mask=np.arange(lo,hi)[:,None]==np.arange(len(p))[None,:]
        bad=(d2==0)&(~self_mask)
        if np.any(bad):
            i,j=np.argwhere(bad)[0];collision=[int(lo+i),int(j)];best=0.;worst=collision
        with np.errstate(divide="ignore",invalid="ignore"):
            radius=np.divide(d2,2*dot,out=np.full_like(d2,np.inf),where=(dot>0)&(~self_mask))
        val=float(np.min(radius))
        if val<best:
            i,j=np.unravel_index(np.argmin(radius),radius.shape)
            best=val;worst=[int(lo+i),int(j)]
    return {"finite":True,"sampled_normal_radius":best,"sampled_diameter":math.sqrt(diam2),
            "normal_pair":worst,"coincident_distinct_sample_pair":collision,
            "ordered_sample_pairs":int(len(p)*(len(p)-1)),
            "continuous_reach_certificate":False,"continuous_diameter_certificate":False}

class GeometryGuard:
    def __init__(self,basis,parameters,doubled=False):
        self.parameters=parameters;self.doubled=doubled
        nq=parameters["geometry_angular_nodes"]*(2 if doubled else 1)
        nw=parameters["geometry_radial_nodes"]*(2 if doubled else 1)
        stations=[0.,seed.FLAT,seed.H,seed.H+seed.EDGE,
            seed.H+seed.LARC-seed.EDGE,seed.H+seed.LARC,seed.ACTIVE_END,seed.W]
        w=np.unique(np.r_[np.linspace(0,seed.W,nw),stations,seed.SCIENTIFIC_JOIN_STATIONS])
        q=np.arange(nq)*2*math.pi/nq
        qq,ww=np.meshgrid(q,w,indexing="xy")
        self.grid=FixedGrid(basis,qq.ravel(),ww.ravel(),True)
        self.lower_mask=self.grid.w>0
        self.nq=nq;self.nr=parameters["geometry_cap_rings"]*(2 if doubled else 1)
    def evaluate(self,coeff,phase=0.,initial_diameter=None):
        jet=self.grid.evaluate(coeff)
        normals,local=local_geometry(jet)
        upper=jet[0]
        lower=upper[self.lower_mask]*[1.,1.,-1.]
        ln=normals[self.lower_mask]*[1.,1.,-1.]
        cp,cn,cap_curv=caps_samples(self.nq,self.nr,phase)
        points=np.vstack((upper,lower,cp))
        allnormals=np.vstack((normals,ln,cn))
        pair=pair_geometry(points,allnormals)
        maxcurv=max(local["max_abs_principal_curvature"],cap_curv)
        finite=local["finite"] and pair["finite"] and math.isfinite(maxcurv)
        d0=pair["sampled_diameter"] if phase==0. and initial_diameter is None else initial_diameter
        d0_valid=d0 is not None and math.isfinite(d0) and d0>0
        required_radius=self.parameters["sampled_reach_ratio_goal"]*d0 if d0_valid else None
        measured_radius=min(pair["sampled_normal_radius"],1/maxcurv if maxcurv>0 else math.inf) if finite else None
        feasible=bool(finite and d0_valid and local["min_area"]>self.parameters["minimum_area"]
            and pair["coincident_distinct_sample_pair"] is None
            and maxcurv<=1/required_radius
            and pair["sampled_normal_radius"]>=required_radius
            and d0<=self.parameters["sampled_diameter_limit"])
        return {"feasible":feasible,"sampled_only":True,"all_pairs_sampled":True,
            "phase":float(phase),"point_count":len(points),"local":local,
            "cap_max_abs_principal_curvature":cap_curv,
            "max_abs_principal_curvature":maxcurv,
            "same_candidate_initial_sampled_diameter":d0,
            "required_sampled_radius":required_radius,
            "sampled_curvature_and_pair_radius":measured_radius,
            "sampled_radius_over_initial_diameter":measured_radius/d0 if d0_valid and measured_radius is not None else None,
            **pair}
    def __call__(self,coeff):
        first=self.evaluate(coeff,0.)
        d0=first["same_candidate_initial_sampled_diameter"]
        phases=[first if t==0 else self.evaluate(coeff,math.pi*t/2,d0)
                for t in self.parameters["geometry_report_phases"]]
        ratios=[p["sampled_radius_over_initial_diameter"] for p in phases]
        return {"feasible":all(p["feasible"] for p in phases),
                "sampled_only":True,"every_declared_phase_evaluated":True,
                "same_candidate_initial_sampled_diameter":d0,
                "minimum_sampled_radius_over_initial_diameter":min(ratios) if all(r is not None for r in ratios) else None,
                "phases":phases,"continuous_reach_certificate":False}


def target_profile_report(metric,parameters):
    """Evaluate all declared one-dimensional target conditions on their own grid.
    These floating quadratures and finite minima are diagnostics, not interval
    certificates and not an additional admission gate for the original solve.
    """
    star=seed.H+seed.LARC
    joins=np.unique(np.r_[np.linspace(0,seed.W,parameters["metric_profile_nodes"]),
        0.,seed.FLAT,metric.basis.knots,seed.H,seed.H+seed.EDGE,
        star-seed.EDGE,star,seed.ACTIVE_END,seed.W,seed.SCIENTIFIC_JOIN_STATIONS])
    gx,gw=leggauss(parameters["metric_profile_quadrature_order"])
    lo,hi=joins[:-1],joins[1:]
    nodes=(hi-lo)[:,None]*(gx[None,:]+1)/2+lo[:,None]
    _,se,_,_,_=metric.at(nodes.ravel())
    pieces=(hi-lo)/2*np.sum(gw[None,:]*se.reshape(nodes.shape),axis=1)
    sigma=np.r_[0.,np.cumsum(pieces)]
    f,_,b,_,_=metric.at(joins)
    finite=bool(np.all(np.isfinite(sigma)) and np.all(np.isfinite(f))
                and np.all(np.isfinite(b)) and np.all(f>0))
    result={"sampled_only":True,"continuous_certificate":False,"finite":finite,
        "nodes":len(joins),"every_declared_node_evaluated":True,
        "quadrature_order_per_subinterval":parameters["metric_profile_quadrature_order"],
        "sufficient_condition_reference":"R1220 invariant-target whole-waist distance theorem",
        "scalar_P_alone_implies_these_conditions":False}
    if not finite:return result
    si=float(sigma[np.flatnonzero(joins==star)[0]])
    inner=joins<=star
    ann=(joins>=seed.FLAT)&inner
    outer=joins>=star
    m=1.02
    margins={
        "inner_circumradius_above_m":(f[inner]-m,joins[inner]),
        "inner_squared_radial_versus_angular":(
            4*(sigma[ann]-seed.FLAT)**2
            -math.pi**2*np.maximum(0,seed.R0**2-f[ann]**2),joins[ann]),
        "outer_disk_comparison":(f[outer]+sigma[outer]-si-m,joins[outer])}
    result["sampled_minimum_margins"]={}
    for key,(values,locations) in margins.items():
        i=int(np.argmin(values))
        result["sampled_minimum_margins"][key]={"value":float(values[i]),"w":float(locations[i])}
    result["radial_star_above_1_98"]=si-seed.FLAT-1.98
    result["flat_pole_comparison_above_m"]=float(sigma[-1]+seed.CAP_R-si-m)
    result["quadrature_P"]=float(sigma[-1]+seed.CAP_R)
    result["reference_m"]=m
    result["all_finite_sampled_margins_nonnegative"]=bool(
        all(item["value"]>=0 for item in result["sampled_minimum_margins"].values())
        and result["radial_star_above_1_98"]>=0
        and result["flat_pole_comparison_above_m"]>=0)
    return result

def full_static_report(field,metric,parameters):
    q,w,shape=sample_grid(field.basis.order,field.basis.intervals,True)
    maximum=-math.inf;worst_q=None;worst_w=None;invalid=0;sumsq=0.;maxcurv=0.;invalid_geometry_chunks=0
    # Every declared doubled node is evaluated; chunks only bound worker memory.
    for lo in range(0,len(q),parameters["evaluation_chunk_points"]):
        hi=min(len(q),lo+parameters["evaluation_chunk_points"])
        grid=FixedGrid(field.basis,q[lo:hi],w[lo:hi],True)
        jets=grid.evaluate(field.coeff)
        part,norm=spectral_metric(jets,metric,w[lo:hi])
        invalid+=part["invalid_point_count"]
        if part["finite"]:
            sumsq+=part["frobenius_rms"]**2*(hi-lo)
            at=int(np.argmax(norm))
            if float(norm[at])>maximum:
                maximum=float(norm[at]);worst_q=float(q[lo+at]);worst_w=float(w[lo+at])
        _,local=local_geometry(jets)
        if local["finite"]:maxcurv=max(maxcurv,local["max_abs_principal_curvature"])
        else:invalid_geometry_chunks+=1
    metric_report={"maximum_relative_operator_error":maximum if invalid==0 else None,
        "invalid_point_count":invalid,"finite":invalid==0,
        "worst_q":worst_q,"worst_w":worst_w,
        "frobenius_rms":math.sqrt(sumsq/len(q)) if invalid==0 else None,
        "point_count":len(q),"every_declared_node_evaluated":True,
        "doubled_annulus_sampled_max_abs_curvature":maxcurv if invalid_geometry_chunks==0 else None,
        "invalid_geometry_chunks":invalid_geometry_chunks}
    guard=GeometryGuard(field.basis,parameters,True)
    first=guard.evaluate(field.coeff,0.)
    d0=first["same_candidate_initial_sampled_diameter"]
    geos=[first if t==0 else guard.evaluate(field.coeff,math.pi*t/2,d0)
          for t in parameters["geometry_report_phases"]]
    grouped=field.coeff.reshape(field.basis.nf,field.basis.nb,3)
    # Cubic splines are a nonnegative partition and the envelope is <=1.
    c0_bound=float(np.sum(np.max(np.linalg.norm(grouped,axis=2),axis=1)))
    path,_=metric.pathlength()
    return {"sampling":shape,"doubled_whole_annular_metric":metric_report,
        "whole_closed_sampled_geometry":geos,"fixed_metric_frozen":metric.frozen,
        "actual_quadrature_route_length":path,
        "target_profile_diagnostics":target_profile_report(metric,parameters),
        "exact_protected_material_chord_change_lower_bound":1.,
        "analytic_seed_diameter_bound":4.28,
        "coefficient_position_bound_formula_floating_value":c0_bound,
        "coefficient_bound_directed_rounding":False,
        "diameter_bound_formula_floating_value":4.28+2*c0_bound,
        "material_ratio_bound_formula_floating_value":1/(4.28+2*c0_bound),
        "actual_field_reach_certificate":False,
        "actual_field_metric_interval_certificate":False,
        "metric_whole_time_reduction":"Same angle-independent frozen g; all phases are shifts of this one static annular field, with both entire caps rigidly rotated.",
        "image_noncongruence_scope":"For each actual embedded C2 field with the protected waist and the four unchanged cap markers; no sampled embedding claim is substituted."}

def material_mesh(field,nq,nw,nr,phase_t):
    q=np.arange(nq)*2*math.pi/nq
    stations=[0.,seed.FLAT,seed.H,seed.H+seed.EDGE,
        seed.H+seed.LARC-seed.EDGE,seed.H+seed.LARC,seed.ACTIVE_END,seed.W]
    pos=np.unique(np.r_[np.linspace(0,seed.W,nw+1),stations,seed.SCIENTIFIC_JOIN_STATIONS])
    signed=np.r_[-pos[:0:-1],pos]
    qq,ww=np.meshgrid(q,signed,indexing="xy")
    phase=math.pi*phase_t/2
    grid=FixedGrid(field.basis,(qq+phase).ravel(),abs(ww).ravel(),False)
    vertices=grid.evaluate(field.coeff)[0]
    vertices[:,2]*=np.where(ww.ravel()<0,-1.,1.)
    labels=np.stack((np.zeros(qq.size),qq.ravel(),ww.ravel()),axis=1).tolist()
    vv=vertices.tolist();faces=[]
    rows=len(signed)
    for i in range(rows-1):
        for j in range(nq):
            jj=(j+1)%nq
            a=i*nq+j;b=i*nq+jj;c=(i+1)*nq+j;d=(i+1)*nq+jj
            faces.extend(((a,b,c),(b,d,c)))
    for upper in (False,True):
        boundary=[(rows-1)*nq+j if upper else j for j in range(nq)]
        center=len(vv);vv.extend(seed.cap_points(np.array([0.]),np.array([0.]),upper,phase).tolist())
        labels.append([1. if upper else -1.,0.,0.])
        rings=[]
        for r in np.linspace(0,seed.CAP_R,nr+1)[1:-1]:
            ids=list(range(len(vv),len(vv)+nq))
            x=r*np.cos(q);y=r*np.sin(q)
            vv.extend(seed.cap_points(x,y,upper,phase).tolist())
            labels.extend([[1. if upper else -1.,float(xx),float(yy)] for xx,yy in zip(x,y)])
            rings.append(ids)
        rings.append(boundary)
        def face(a,b,c):faces.append((a,b,c) if upper else (a,c,b))
        first=rings[0]
        for j in range(nq):face(center,first[j],first[(j+1)%nq])
        for inner,outer in zip(rings[:-1],rings[1:]):
            for j in range(nq):
                jj=(j+1)%nq
                face(inner[j],outer[j],outer[jj])
                face(inner[j],outer[jj],inner[jj])
    vertices=np.asarray(vv,float);faces=np.asarray(faces,np.int64);labels=np.asarray(labels,float)
    edges={}
    adjacency=[[] for _ in range(len(vertices))]
    for a,b,c in faces:
        for x,y in ((int(a),int(b)),(int(b),int(c)),(int(c),int(a))):
            key=(min(x,y),max(x,y));count,balance=edges.get(key,(0,0))
            edges[key]=(count+1,balance+(1 if x<y else -1))
            adjacency[x].append(y);adjacency[y].append(x)
    seen=set();components=0
    for i in range(len(vertices)):
        if i in seen:continue
        components+=1;todo=[i];seen.add(i)
        while todo:
            a=todo.pop()
            for b in adjacency[a]:
                if b not in seen:seen.add(b);todo.append(b)
    topology={"vertices":len(vertices),"faces":len(faces),"edges":len(edges),
        "euler_characteristic":len(vertices)-len(edges)+len(faces),
        "components":components,
        "wrong_edge_incidence":sum(count!=2 for count,_ in edges.values()),
        "wrong_edge_orientation":sum(balance!=0 for _,balance in edges.values()),
        "all_coordinates_finite":bool(np.all(np.isfinite(vertices))),
        "material_labels_sha256":hashlib.sha256(labels.astype("<f8").tobytes()).hexdigest(),
        "faces_sha256":hashlib.sha256(faces.astype("<i8").tobytes()).hexdigest(),
        "actual_material_phase":float(phase_t),
        "piecewise_linear_triangle_contacts_evaluated":False}
    return vertices,faces,labels,topology

def write_mesh(path,field,nq,nw,nr,phase_t):
    p,f,l,t=material_mesh(field,nq,nw,nr,phase_t)
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    with path.open("w") as out:
        out.write("ply\nformat ascii 1.0\ncomment Run156 actual complete material mesh\n")
        out.write(f"element vertex {len(p)}\nproperty double x\nproperty double y\nproperty double z\n")
        out.write(f"element face {len(f)}\nproperty list uchar int vertex_indices\nend_header\n")
        for v in p:out.write(" ".join(format(float(x),".17g") for x in v)+"\n")
        for a,b,c in f:out.write(f"3 {a} {b} {c}\n")
    info=identity(path)
    if info["bytes"]>=5_000_000:raise ValueError("Original complete mesh exceeds the individual deliverable limit")
    labels_path=path.with_suffix(".material.npz")
    np.savez_compressed(labels_path,material_labels=l,faces=f)
    return {**info,"topology":t,"complete_material_identity":identity(labels_path),
        "continuous_embedding_certificate":False}
