"""One complete R1005 sphere continuation. Each invocation owns its original trajectory."""
import argparse
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
import multiprocessing
import os
from pathlib import Path

import numpy as np

from r945_run118_joint_island_four_true_shoulders import (
    LEVELS, MODES, Grid, Layout, enlarged, form, independent_fibers, meshfile,
    scan, six, true_original, write
)
from r1005_fixed_analytic_tangents_and_cartesian_primitives import Geometry
from r1005_full_periodic_cartesian_shoulder_atlas import Finite
from r1005_full_shoulder_fit_directions import fit
import r945_true_island_frontier_turns_and_material_routes as material_routes
import r1005_material_route_quadrature as fast_paths
import r945_signed_return_and_moving_island_geometry as src


AUDIT = None
CATEGORIES = ("ports", "routes", "transfer", "stage", "meshes")


def atomic(path, document):
    tmp = path.with_suffix(".pending")
    write(tmp, document)
    tmp.replace(path)


def phase_key(t):
    return round(float(t), 13)


def cores():
    return min(4, len(os.sched_getaffinity(0)))


def fixed_primitive_receipt(g):
    from hashlib import sha256
    import json

    def maxabs(x):
        return float(np.max(abs(x)))

    result={}
    for name,h in (("upper_arm",g.fixed_arms[1]),("lower_arm",g.fixed_arms[-1]),
                   ("rounded_end",g.fixed_end),("radial",g.fixed_radial)):
        # Reconstruct the canonical stream using the table below. Leading UTF-8
        # descriptor plus LF precedes the raw little-endian C-order array bytes.
        pack=(("knots",h.grid,"<f8"),("spans",h.h,"<f8"),("velocity",h.c,"<c16"),
              ("position_prefix",h.base,"<c16"),("correction",[h.adjust],"<c16"),
              ("support",h.window,"<f8"),("end",[h.end],"<f8"))
        arrays=[np.ascontiguousarray(x,dtype=kind) for _,x,kind in pack]
        schema=[[label,kind,list(a.shape),int(a.nbytes)] for (label,_,kind),a in zip(pack,arrays)]
        header=(json.dumps(schema,separators=(",",":"),allow_nan=False)+"\n").encode()
        blob=sha256(header)
        for a in arrays:blob.update(a.tobytes(order="C"))
        c=h.c;dt=h.h
        angle,rate,acc=np.array([h.angle(float(u)) for u in h.grid]).T
        v=np.exp(1j*angle);dv=1j*rate*v;ddv=(1j*acc-rate*rate)*v
        degree=np.arange(6)
        right_c=np.sum(c,axis=1)
        right_dc=c@degree
        right_ddc=c@(degree*(degree-1))
        left_v=c[:,0];left_dc=c[:,1];left_ddc=2*c[:,2]
        right_pos=h.base[:-1]+dt*(c@(1/(degree+1)))
        result[name]=dict(correction_real_imag=[h.adjust.real,h.adjust.imag],
            correction_norm=float(abs(h.adjust)),window=list(h.window),cell_count=len(dt),
            encoding="UTF-8 compact JSON of array_layout plus LF, then each complete raw C-order array",
            array_layout=schema,whole_stream_bytes=len(header)+sum(a.nbytes for a in arrays),
            whole_stream_sha256=blob.hexdigest(),
            max_interior_position_velocity_acceleration_jump=[maxabs(right_pos[:-1]-h.base[1:-1]),
                maxabs(right_c[:-1]-left_v[1:]),maxabs(right_dc[:-1]/dt[:-1]-left_dc[1:]/dt[1:])],
            max_endpoint_velocity_scaled_first_scaled_second_discrepancy=[
                max(maxabs(left_v-v[:-1]),maxabs(right_c-v[1:])),
                max(maxabs(left_dc-dt*dv[:-1]),maxabs(right_dc-dt*dv[1:])),
                max(maxabs(left_ddc-dt**2*ddv[:-1]),maxabs(right_ddc-dt**2*ddv[1:]))])
    D=max(x["correction_norm"] for x in result.values())
    E=3e-13
    angular=E+1.875*D/.35+8*E+D
    radial=E+1.875*D/4.75
    a=np.hypot(228*angular,radial)
    return dict(primitives=result,maximum_norm=D,
        evaluated_real_model_gram_bound=float(2*a+a*a),threshold_condition_D_at_most_1e_minus_10=D<=1e-10,
        scope="Floating observation of the R1005 real-model sufficient condition on the marked phase-zero field. No outward arithmetic, endpoint integration, knot placement or floating coefficient error bound is claimed.")


def marked_zero(finite, layout, grid, coefficient, stage):
    s0 = finite.cuts[2]
    length = 2 * finite.sideheight
    index = layout.right[-2]
    j = len(grid.u) - 1
    refs = grid.reference[:, index, j]
    value = grid.actual(coefficient)[:, index, j]
    target = true_original(grid)[:, index, j]
    witness = []
    for i, sign in enumerate((-1, 1)):
        gram, curvatures, normal, area = six(value[i])
        witness.append(dict(sign=sign, signed_s=float(grid.s[index]), u=float(grid.u[j]),
            independent_target_ss_su_uu=target[i].tolist(), actual_ss_su_uu=form(value[i,1:3]).tolist(),
            finite_reference_ss_su_uu=form(refs[i,1:3]).tolist(), principal=curvatures.tolist(),
            normal=normal.tolist(), area=float(area),
            six_jet_displacement=np.linalg.norm(value[i]-refs[i],axis=-1).tolist()))
    # The real material address is chosen from the current audit layout. The
    # original Run118 interpolation interval is recorded for a direct comparison.
    old_intervals=max(5,finite.nz//12)
    y=(float(grid.s[index])-s0)*old_intervals/length
    return dict(vertical_section_start=float(s0),vertical_length=float(length),
        fixed_reference_parameters=fixed_primitive_receipt(finite.g),
        old_normal_intervals=old_intervals,actual_vertical_intervals=len(layout.vert)-1,
        old_normal_cell_local_coordinate=y-np.floor(y),witness=witness,
        original_target_gram=stage["true_original_relative_gram"],
        original_target_address=stage["true_gram_material_address"],
        represented_gram=stage["global_max_relative_gram"],
        all_chart_principal=stage["global_max_abs_principal"],
        shoulder_principal_address=stage["curvature_material_address"],
        charts=stage["charts"], min_relative_area=stage["min_relative_area"],
        balls=stage["whole_normal_pairs"])


def audit_one(task):
    it,factor=task
    a=AUDIT
    t=float(a["full"][it]);qu,ns,nr,nsoft,af,rf,_,_,_,_,_,nx,nu,nj=a["row"]
    if a["enriched"]:
        af+=a["row"][6];rf+=a["row"][7]
    key=phase_key(t)
    if key in a["native"]:
        geom,fn=a["native"][key]
        sf=fn if factor==1 else Finite(geom,(ns+nx+nj)*factor)
    else:
        geom=Geometry(t,tol=2e-11/2**a["level"])
        sf=Finite(geom,(ns+nx+nj)*factor)
    layout=Layout(sf,ns*factor,nr*factor,nsoft*factor)
    grid=Grid(sf,layout.s,layout.u,af,rf)
    if it==0:
        c=np.zeros(grid.shape)
    elif key in a["states"]:
        c=a["states"][key]
    else:
        i=it//2
        c=.5*(a["ordered"][i]+a["ordered"][i+1])
    # The route cache stores only lengths on the fixed original surface. Its key
    # contains the actual angular grid and radial quadrature partition. Verify
    # the exact same key before reusing the phase-zero matrix in another process.
    from hashlib import sha256
    path_cache=[]
    for start in (0.,src.U1):
        ua=sf.rad.x[sf.rad.x>=start-2e-11]
        route_key=(qu*factor,sf.nz,grid.s.tobytes(),ua.tobytes(),float(start))
        digest=sha256()
        digest.update(np.asarray([qu*factor,sf.nz,len(grid.s),len(ua)],dtype="<i8").tobytes())
        digest.update(np.asarray([start],dtype="<f8").tobytes())
        digest.update(route_key[2]);digest.update(route_key[3])
        route_file=a["out"]/(f"route-length-{a['level']}-{factor}-"+digest.hexdigest()+".npy")
        if it and route_key not in material_routes._route_cache and route_file.is_file():
            material_routes._route_cache[route_key]=np.load(route_file,mmap_mode="r",allow_pickle=False)
        if route_key not in material_routes._route_cache:
            material_routes._route_cache[route_key]=fast_paths.compute(a["library"],sf,grid,start,qu*factor,max(1,cores()//2))
        path_cache.append((route_key,route_file))
    st,route,ports,tr,mesh=scan(sf,layout,grid,c,qu*factor)
    for start,target in ((0.,route),(src.U1,route["paid_frontier_to_any_rim"])):
        target["independent_same_node_cartesian_integral"]=fast_paths.audit_winning(sf,grid,target,qu*factor,start)
    if it==0:
        for route_key,route_file in path_cache:
            np.save(route_file,material_routes._route_cache[route_key],allow_pickle=False)
    ports["independent_physical_fibers"]=independent_fibers(sf,c,nx*factor,nu*factor,nj*factor)
    obj=None
    if factor==1 and it in a["targets"]:
        obj=dict(t=t,**meshfile(a["out"]/f"whole-{a['level']}-{it}.ply.gz",*mesh))
    zero=marked_zero(sf,layout,grid,c,st) if it==0 else None
    return it, factor, dict(stage=st,routes=route,ports=ports,transfer=tr), obj, zero


def replay(tasks,workers):
    # All workers are spawned when the deterministic GN thread pool is closed.
    # The immutable fitted states are inherited using Linux copy-on-write.
    with ProcessPoolExecutor(max_workers=workers,mp_context=multiprocessing.get_context("fork")) as pool:
        yield from pool.map(audit_one,tasks,chunksize=1)


def run(mode,folder):
    global AUDIT
    out=Path(folder);out.mkdir(parents=True,exist_ok=True)
    reverse=mode.endswith("reverse");enriched=mode.startswith("enriched")
    library=fast_paths.build()
    oldtimes=None;oldstates=None
    for level,row in enumerate(LEVELS):
        qu,ns,nr,nsoft,af,rf,ea,er,rounds,ndir,nphase,nx,nu,nj=row
        if enriched:af+=ea;rf+=er
        times=np.linspace(0,.9,nphase+1);full=np.linspace(0,.9,2*nphase+1)
        targets=set(np.rint(np.linspace(0,len(full)-1,7)).astype(int))
        states={};logs={};native={}
        g0=Geometry(0.,tol=2e-11/2**level)
        native[0.]=(g0,Finite(g0,ns+nx+nj))
        AUDIT=dict(level=level,row=row,full=full,states=states,ordered=None,native=native,
                   enriched=enriched,targets=targets,out=out,library=library)
        # Zero is prescribed by the original forward and reverse continuations.
        # Measure this full, known state immediately, once per spatial grid.
        by_time=[{kind:{"t":float(t)} for kind in CATEGORIES[:-1]} for t in full]
        meshes=[]
        def save_one(rec):
            it,factor,reports,mesh,zero=rec
            label="native" if factor==1 else "doubled"
            for kind,result in reports.items():by_time[it][kind][label]=result
            if mesh is not None:meshes.append(mesh)
            if zero is not None:
                atomic(out/f"zero-{level}-{label}.json",dict(mode=mode,level=level,space=label,t=0.,
                    initial_rules_commit=os.environ["R1005_RULES_COMMIT"],**zero))
        for rec in replay([(0,1),(0,2)],min(2,cores())):save_one(rec)
        last=None
        with ThreadPoolExecutor(max_workers=cores()) as pool:
            for t0 in (times[::-1] if reverse else times):
                t=float(t0);key=phase_key(t)
                if key not in native:
                    geom=Geometry(t,tol=2e-11/2**level)
                    native[key]=geom,Finite(geom,ns+nx+nj)
                geom,sf=native[key]
                lt=Layout(sf,ns,nr,nsoft)
                grid=Grid(sf,lt.s,lt.u,af,rf)
                prev=None
                if oldstates is not None:
                    prev=enlarged(oldstates[int(np.argmin(abs(oldtimes-t)))],grid.shape)
                if last is None:c=enlarged(prev,grid.shape)
                else:c=last if prev is None else .65*last+.35*prev
                if t==0:
                    c=np.zeros(grid.shape);hist=[]
                else:
                    seed=1945+int(2e6*t)+41*level+197*int(enriched)+5*int(reverse)
                    c,hist=fit(grid,lt,c,rounds,ndir,seed,pool)
                states[key]=c.copy();logs[key]=hist;last=c.copy()
                # The complete coefficient arrays remain local to this process.
                atomic(out/"progress.json",dict(mode=mode,level=level,solved_phases=len(states),
                     requested_solved_phases=len(times),last_solved=t,nonlinear_rounds=len(hist)))
                # Only the small physical field and coefficients are reused.
                # Grid.correction allocates full tensor arrays for this solve.
                sf.sec.cache.clear();sf.move.cache.clear()
                del grid,lt
        oldtimes=times.copy()
        oldstates=[states[phase_key(t)] for t in times]
        AUDIT["ordered"]=oldstates
        tasks=[(it,factor) for it in range(1,len(full)) for factor in (1,2)]
        for n,rec in enumerate(replay(tasks,min(2,cores())),1):
            save_one(rec)
            atomic(out/"progress.json",dict(mode=mode,level=level,solved_phases=len(states),
                requested_solved_phases=len(times),replayed_spatial_phase_evaluations=n+2,
                requested_spatial_phase_evaluations=2*len(full)))
        for t,sets in zip(full,by_time):
            sets["stage"]["GN_history"]=logs.get(phase_key(t),[])
        rows={kind:[sets[kind] for sets in by_time] for kind in CATEGORIES[:-1]}
        rows["meshes"]=sorted(meshes,key=lambda q:q["t"])
        for kind,values in rows.items():
            atomic(out/f"{kind}-{level}.json",dict(mode=mode,level=level,rows=values,
                true_phase_count=len(full),actual_solved_count=len(times),actual_budget=row,
                from_rules_commit=os.environ["R1005_RULES_COMMIT"]))
        print(f"{mode} level {level}: {len(times)} fitted phases, {len(full)} reviewed, {len(meshes)} meshes",flush=True)
        AUDIT=None


if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--mode",required=True,choices=MODES)
    cli.add_argument("--out",required=True)
    args=cli.parse_args()
    run(args.mode,args.out)
