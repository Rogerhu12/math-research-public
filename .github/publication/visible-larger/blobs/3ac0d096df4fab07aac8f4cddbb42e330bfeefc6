"""One finite readout for the actual R945 reports, keyed by their original t.

The original JSON and PLY files are read only on their own public job.  The
return contains whole-file identities and finite extrema with phase addresses.
"""
import hashlib
import json
import math
from functools import lru_cache
from pathlib import Path

MODES=("standard-forward","standard-reverse","enriched-forward","enriched-reverse")
KINDS=("ports","routes","transfer","stage","meshes")
RADII=("0.899","0.987","1.0")
NPH=(19,35,69)


@lru_cache(maxsize=1024)
def digest(path,size,stamp):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        while True:
            block=f.read(1<<19)
            if not block:break
            h.update(block)
    return h.hexdigest()


def identity(file):
    st=file.stat()
    return st.st_size,digest(str(file),st.st_size,st.st_mtime_ns)


def observations(kind,d):
    # name, signed source value, reduction mode, observed material address
    def v(key,val,how="max",address=None):return key,val,how,address
    if kind=="ports":
        for r in RADII:
            q=d[r]
            yield v("turn_excess_"+r,q["value"],address={k:q[k] for k in
                    ("axial_sign","s","abscissa","section_block","actual_spatial_chord","world_direction")})
            yield v("positive_cone_length_"+r,q["min_L_minus_2pi_r"],"min")
            for i,side in enumerate(("-","+")):
                for j,arm in enumerate(("upper","lower")):
                    yield v("waist_"+side+arm+"_"+r,q["waist"][i][j])
        f=d["island_frontier_turn"]
        for name in ("value","all_direction_upper","minimum_angular_budget","all_material_marks","direction_samples"):
            yield v("island_frontier_"+name,f[name],"min" if name in ("minimum_angular_budget","all_material_marks","direction_samples") else "max", {k:f[k] for k in ("axial_sign","s","u","world_direction","actual_spatial_chord","start_tangent","end_tangent") } if name=="value" else None)
        for name in ("actual_physical_chord_minus_original_length","maximum_absolute_meridian_arclength_error"):
            q=d[name];yield v(name,q["value"],address={key:q[key] for key in ("axial_sign","s","abscissa","section_block")})
        z=d["independent_physical_fibers"]
        for key in ("angular_marks","radial_marks","true_cap_probes"):yield v(key,z[key],"min")
        for key in ("true_original_relative_gram","max_relative_gram","max_abs_principal","min_relative_area"):
            yield v("independent_"+key,z["separate_grid"][key],"min" if key=="min_relative_area" else "max")
        for i,n in enumerate(("position","TX","BZ")):
            yield v("true_cap_"+n,z["cap_raw_position_columns_error"][i],address=z["raw_error_addresses"].get(str(i)))
        yield v("true_cap_axial_excursion",z["actual_cap_axial_excursion"])
        yield v("true_foot_abs_k",z["max_abs_foot_k"])
    elif kind=="routes":
        yield v("diagonal_excess",d["maximum_diagonal_chord_excess"],address=d["worst_actual_pair"])
        f=d["paid_frontier_to_any_rim"]
        yield v("island_diagonal_excess",f["maximum_diagonal_chord_excess"],address=f["worst_actual_pair"])
        yield v("island_route_pairs",f["all_directed_angular_cap_pairs"],"min")
        yield v("all_route_pairs",d["all_directed_angular_cap_pairs"],"min")
        yield v("true_path_quadrature",d["radial_quadrature_evaluations"],"min")
    elif kind=="transfer":
        for i,q in enumerate(d["angular"]):
            for k in ("rotation","translation","actual_position_closure"):
                yield v("angle_"+str(i)+"_"+k,q[k])
        for k in ("rotation","translation","actual_position_closure"):
            yield v("transverse_"+k,d["transverse"][k])
        for sign,q in d["both_actual_seam_six_jets"].items():
            for j,boundary in enumerate(("mouth","cap")):
                for i,z in enumerate(q[j]):
                    yield v(sign+boundary+"_jet"+str(i),z)
        for name in ("actual_cap_end_translation","waist_translation"):
            for i,z in enumerate(d[name]):yield v(name+"_"+str(i),z,"abs")
        for sign,q in d["actual_middle_corrections"].items():
            for i,z in enumerate(q):yield v("actual_control_"+sign+"_"+str(i),z,"abs")
        yield v("true_half_endpoint_2D_residual",d["half_moment_residual_max"])
    elif kind=="stage":
        for h in d["true_hyperbolic_wave"]:
            ident="wave_"+str(h["arm"])+"_"+str(h["component"])+"_"
            for key in ("angular_cells","radial_steps","max_cfl","min_characteristic_gap",
                        "max_invariant_change","cartesian_displacement","held_material_marks","core_gram","core_max_abs_principal"):
                yield v(ident+key,h[key],"min" if key in ("angular_cells","radial_steps","min_characteristic_gap","held_material_marks") else "max")
        f=d["actual_exposed_support"]
        yield v("island_support_overshoot",f["maximum_whole_over_paid"],address=f["worst_direction_and_points"])
        yield v("island_directions",f["directions"],"min")
        yield v("island_gram",d["positive_island_max_represented_gram"])
        for k in ("global_true_or_represented_gram","global_max_relative_gram","global_max_abs_principal",
                  "true_original_relative_gram","max_relative_gram","max_abs_principal","min_relative_area",
                  "held","old_to_new","new_to_old","old_extreme_to_whole","support_shift","signed_mesh_volume",
                  "grip_lower","D0_lower","D0_upper","chart_count","vertices","faces"):
            adr={"true_original_relative_gram":"true_gram_material_address","max_relative_gram":"gram_material_address",
                 "max_abs_principal":"curvature_material_address","old_extreme_to_whole":"old_extreme_nearest_chart"}.get(k)
            how="min" if k in ("min_relative_area","grip_lower","chart_count","D0_lower") else "max"
            yield v(k,d[k],how,d[adr] if adr else None)
        for a,nam in ((0,"ss"),(1,"su"),(2,"uu")):
            h,i=((0,0),(0,1),(1,1))[a]
            yield v("absolute_relative_"+nam,d["normalized_gram_component_max"][h][i])
        for chart,q in d["charts"].items():
            for i,measure in enumerate(("gram","curvature","area")):
                yield v(chart+"_"+measure,q[i],"min" if i==2 else "max")
        for r,q in d["whole_normal_pairs"].items():
            for k,adr in (("tangent_intrusion","tangent_site"),("opposite_overlap","opposite_site")):
                yield v(r+"_"+k,q[k],address=q[adr])
            yield v(r+"_intruding_centers",q["signed_centers_with_intrusion"])


@lru_cache(maxsize=256)
def read_report(path,size,stamp,kind):
    a=json.loads(Path(path).read_bytes())
    rows=a["rows"]
    phases=[row["t"] for row in rows]
    if any(isinstance(t,bool) or not isinstance(t,(float,int)) or not math.isfinite(t) for t in phases):
        raise ValueError("R945 original unrecognized t")
    if kind=="meshes":return phases,None,[{k:r[k] for k in ("t","file","sha256","bytes","vertices","faces")} for r in rows]
    result={}
    for ind,row in enumerate(rows):
        for grid in ("native","doubled"):
            for name,value,which,addr in observations(kind,row[grid]):
                if not math.isfinite(value):raise ValueError("R945 source emitted nonfinite "+name)
                key=(grid,name,which)
                score=abs(value) if which=="abs" else -value if which=="min" else value
                if key not in result or score>result[key][0]:
                    result[key]=(score,value,ind,addr)
    return phases,{k:v[1:] for k,v in result.items()},None


def summarize(out_dir,terminal=False):
    root=Path(out_dir)
    docs=[];meshes=[];problems=[];parts=[];names={};col=[];phase_lists=[];phase_index={}
    mode_counts=[0]*4
    for im,mode in enumerate(MODES):
        for lv in range(3):
            for ik,kind in enumerate(KINDS):
                file=root/mode/f"{kind}-{lv}.json"
                if not file.is_file():continue
                try:
                    st=file.stat()
                    phases,obs,files=read_report(str(file),st.st_size,st.st_mtime_ns,kind)
                    b,sha=identity(file)
                except (OSError,ValueError,KeyError,IndexError,TypeError) as exc:
                    if terminal:problems.append([im,lv,ik,type(exc).__name__,str(exc)[:220]])
                    continue
                ident=tuple(phases)
                if ident not in phase_index:
                    phase_index[ident]=len(phase_lists);phase_lists.append(phases)
                pi=phase_index[ident]
                docs.append([im,lv,ik,b,sha,pi]);mode_counts[im]+=1
                if len(phases)!=(7 if kind=="meshes" else NPH[lv]):
                    problems.append([im,lv,ik,"observed_phase_count",len(phases)])
                if files is not None:
                    for iz,q in enumerate(files):
                        fn=q["file"];f=file.parent/fn
                        if Path(fn).name!=fn or not f.is_file():
                            problems.append([im,lv,ik,"missing_original_mesh",fn]);continue
                        b0,h0=identity(f)
                        if b0!=q["bytes"] or h0!=q["sha256"]:
                            problems.append([im,lv,ik,"different_original_mesh",fn])
                        meshes.append([im,lv,iz,pi,fn,b0,h0,q["vertices"],q["faces"]])
                    continue
                for igr,grid in enumerate(("native","doubled")):
                    vals=[];ind=[];adr={};ids=[]
                    for (_,label,how),(val,index,where) in sorted((k,v) for k,v in obs.items() if k[0]==grid):
                        name=(kind,label,how)
                        if name not in names:names[name]=len(col);col.append(list(name))
                        i=names[name];ids.append(i);vals.append(val);ind.append(index)
                        if where is not None:adr[str(i)]=where
                    parts.append([im,lv,ik,igr,pi,ids,vals,ind,adr])
    return {"kind":"R945-run118-finite-v1","terminal":bool(terminal),"modes":list(MODES),
           "kinds":list(KINDS),"grids":["native","doubled"],"phase_lists":phase_lists,
           "report_columns":["mode","level","kind","bytes","sha256","phase_list"],
           "reports":docs,"reports_per_mode":mode_counts,
           "mesh_columns":["mode","level","index_on_phase_list","phase_list","file","bytes","sha256","vertices","faces"],
           "meshes":meshes,"finite_columns":col,
           "level_columns":["mode","level","kind","grid","phase_list","column_ids","signed_values","phase_indices","addresses_by_column"],
           "levels":parts,"problems":problems,"returned_reports":len(docs),"verified_mesh_objects":len(meshes),
           "complete_expected_return":bool(len(docs)==60 and len(meshes)==84 and not problems)}
