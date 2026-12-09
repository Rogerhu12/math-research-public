"""Propagate the stored directed physical jets through the inverse material shears and the subsequent world deformations."""
from fractions import Fraction as Q
from pathlib import Path
import sys
import r940_transport_the_two_true_torus_endpoint_position_boxes_through_every_physical_centered_world_field as endpoints
import json
import numpy as np
from flint import arb,ctx
import r940_certify_the_remaining_middle_material_two_jets_of_the_affine_torus_and_test_all_ordered_normal_chords as bank
import r940_bound_the_two_endpoint_supports_of_every_long_torus_chord_by_an_exact_incompatibility_graph as packing
import r940_relabel_the_actual_affine_torus_by_two_globally_positive_periodic_shears_fixing_both_certified_landmarks as shears
core=bank.core
A=core.A
Jet=core.Jet
OUT="directed-half-time-jets-on-the-returned-cross-time-and-released-marked-torus"
def one(folder,ext):
    files=list(Path(folder).glob("*"+ext))
    if len(files)!=1:raise RuntimeError((folder,ext,files))
    return files[0]
def metadata(folder):return json.loads(one(folder,".json").read_text())
def rat(x):return Q.from_float(float(x))
def qr(a):return np.vectorize(rat,otypes=[object])(a)
def B(x):return A(rat(x))
def axes(u,v):
    return Jet([u,1,0,0,0,0]),Jet([v,0,1,0,0,0])
def spline2(control,u,v,reverse):
    coord=(v,u) if reverse else (u,v)
    return core.spline(control,coord,9,7)[0]
def inverse_scalar(fixed,target,guess,control,dmin,reverse):
    # Match (w,y) -> (w, y+f(w,y)) in one lifted circle. At this stage the
    # unknown is the second argument; reverse only rearranges the material axes.
    q0=B(guess);u,y=axes(fixed.a[0],q0)
    d=abs(y.a[0]+spline2(control,u,y,reverse).a[0]-target.a[0])/A(dmin)
    if not d<arb(1)/24:raise ArithmeticError("inverse shear proposal is outside the certified local chart")
    y0=q0+arb(0,d.upper())
    u,y=axes(fixed.a[0],y0);val=y+spline2(control,u,y,reverse)
    _,fu,fy,fuu,fuy,fyy=val.a
    if not fy>0:raise ArithmeticError("inverse partial lost its directed lower bound")
    a=list(fixed.a);v=list(target.a)
    h=[y0,(v[1]-fu*a[1])/fy,(v[2]-fu*a[2])/fy]
    for k,(i,j) in enumerate(core.AXES,3):
        h.append((v[k]-fu*a[k]-fuu*a[i]*a[j]-fuy*(a[i]*h[j]+a[j]*h[i])-fyy*h[i]*h[j])/fy)
    return Jet(h)
def inverse_all(rows,landmarks,co):
    chart=shears.TwoAnchors(landmarks)
    full=(chart.M@qr(co)).reshape(9,7,2)
    dx=min((1+9*(np.roll(full[:,:,0],-1,axis=0)-full[:,:,0])).flat)
    dy=min((1+7*(np.roll(full[:,:,1],-1,axis=1)-full[:,:,1])).flat)
    if min(dx,dy)<=0:raise ArithmeticError("nonpositive global shear")
    m=np.asarray([[float(v.a[0].mid()) for v in row] for row in rows]);guess=m.copy()
    for dim in (1,0):
        for k in range(6):
            z=np.column_stack((m[:,0],guess[:,1])) if dim==1 else guess
            b=chart.basis(z);v=b[0]@co[:,dim]
            guess[:,dim]-=(guess[:,dim]+v-m[:,dim])/(1+b[dim+1]@co[:,dim])
    control=[full[:,:,i].reshape(-1,1).tolist() for i in range(2)]
    ans=[]
    for (u,v),(x0,y0) in zip(rows,guess,strict=True):
        y=inverse_scalar(u,v,y0,control[1],dy,False)
        x=inverse_scalar(y,u,x0,control[0],dx,True)
        mapped_u=x+core.spline(control[0],(x,y),9,7)[0]
        mapped_v=y+core.spline(control[1],(mapped_u,y),9,7)[0]
        if any(not d.contains(0) for expected,got in ((u,mapped_u),(v,mapped_v)) for d in (expected-got).a):
            raise ArithmeticError("the independently recomposed inverse shear lost an actual two-jet")
        ans.append([x,y])
    return ans,[str(dx),str(dy)]
def affine(w,coord,co):
    y=core.spline(qr(co[:135]).tolist(),coord,15,9)
    return [w[j]+sum(w[i]*B(co[135+i,j]) for i in range(3))+y[j] for j in range(3)]
def pt5(x):return core.positive_fifth(x)
def gate(w,anchor):
    q=sum((x-B(c))**2 for x,c in zip(w,anchor))/B(.72)**2
    if q.a[0]<arb(1)/8:
        return q**2*(15+q*(-40+q*(45+q*(-24+5*q))))
    return 1-(1+5*q)*pt5(1-q)
def physical_layer(w,q,co,scale,marked):
    center,lin,bb,normal,radii,trans,anchors=q
    result=[u*(1+B(scale)) for u in w]
    shared=gate(w,anchors[0])*gate(w,anchors[1]) if anchors is not None else None
    for j,val in enumerate(co):
        if val==0:continue
        raw=marked and j>=len(co)-4
        radius=B(radii[j]);c=center[j]
        if raw:
            idx=(j-(len(co)-4))//2;c=anchors[idx]
            sep=sum((B(a)-B(b))**2 for a,b in zip(*anchors)).sqrt()/4
            if sep<radius:radius=sep
            elif not sep>=radius:radius=radius.union(sep)
        d=[v-B(x) for v,x in zip(w,c)]
        qq=sum(x*x for x in d)/(radius*radius)
        if qq.a[0]>1:continue
        bump=pt5(1-qq)
        quadratic=sum(d[i]*d[k]*B(bb[j,i,k]) for i in range(3) for k in range(3))/2
        for i in range(3):
            elem=sum(d[k]*B(lin[j,i,k]) for k in range(3))+quadratic*B(normal[j,i])
            if not raw and trans is not None:elem=elem+B(trans[j,i])*(1+5*qq)
            change=elem*bump
            if shared is not None and not raw:change=change*shared
            result[i]=result[i]+change*B(val)
    return result
def stored_stage(f,prefix,k,marked=False):
    get=lambda k:f[prefix+k]
    q=tuple(get(name)[k] for name in ("centers","linear","quadratic","normal"))+(get("radius"),get("translation")[k],get("anchor_xy")[k])
    if marked:
        centers=q[0].copy()
        centers[-4:]=np.repeat(q[6],2,axis=0)
        q=(centers,*q[1:])
    return q,get("world_co")[k],get("sim")[k],marked
def collect_layers(k):
    layers=[]
    with np.load(one("supported-first",".npz")) as f:
        q=tuple(f[name][k] for name in ("centers","world_linear","world_quadratic","world_normal"))+(f["radii"],None,None)
        layers.append((q,f["positive_physical_coefficients"][k],f["similarity_increment"][k],False))
    with np.load(one("normalized-second",".npz")) as f:
        q=tuple(f[name][k] for name in ("centers","linear","quadratic","normal"))+(f["support"],f["translation"][k],None)
        layers.append((q,f["physical_coefficients"][k],f["scale_increment"][k],False))
    for folder,prefix,marked in (("full-four","stage_",False),("physical-pair-support","layer_",False),
                                ("physical-radius","stage_",False),("physical-latest","stage_",True)):
        if folder=="full-four":
            with np.load(one(folder,".npz")) as f:
                n=int(f["accepted_layer_count"]);marks=f["material"][:2]
        else:n=int(metadata(folder)["accepted"])
        if not n:continue
        with np.load(one(folder,".npz")) as f:
            for j in range(n):layers.append(stored_stage(f,prefix+str(j)+"_",k,marked))
    return layers,marks
def nonnegative_root(x):
    if x>0:return x.sqrt()
    return arb(0).union(abs(x).upper().sqrt())
def prices(rows,rmin,rmax):
    feet=[];rates=[[],[],[]]
    for i,w in enumerate(rows):
        T=list(zip(*(a.a for a in w)));N=core.cross(T[1],T[2])
        a=core.dot(N,N).sqrt()
        if not a>0:raise ArithmeticError(("unresolved physical immersion",i))
        feet.append((T[0],[v/a for v in N]))
        high,low=core.curvature(T)
        rates[0].append((i,i,arb(low).union(arb(high))))
    for i,(x,n) in enumerate(feet):
        for j in range(i):
            y,m=feet[j];d=[a-b for a,b in zip(x,y)];sq=core.dot(d,d)
            if not sq>0:raise ArithmeticError(("coincident or unresolved directed feet",i,j))
            rates[1].append((i,j,2*abs(core.dot(d,n))/sq))
            rates[1].append((j,i,2*abs(core.dot(d,m))/sq))
            a=abs(core.dot(d,[a+b for a,b in zip(n,m)]))
            b=sum((a-b)**2 for a,b in zip(n,m))
            rates[2].append((i,j,(a+nonnegative_root(a*a+sq*b))/sq))
    out={}
    for name,entries in zip(("focal","ordinary","opposite"),rates):
        records=[(bank.interval(A(rmin)*v)[0],bank.interval(A(rmax)*v)[1],i,j) for i,j,v in entries]
        low=max(records,key=lambda x:Q(x[0]));hi=max(records,key=lambda x:Q(x[1]))
        out[name]=dict(rows=len(entries),required_lower=low,working_upper=hi,
            universal_violations=sum(Q(l)>1 for l,_,i,j in records),
            working_cleared=sum(Q(h)<1 for _,h,i,j in records))
    return out
def main():
    ctx.prec=200
    base_weights=[(i,v) for i,v in shears.raw.surface.real.time_weights(Q(1,2),13) if v]
    if base_weights!=[(6,1)]:raise ArithmeticError(("incompatible physical midpoint knot",base_weights))
    raw=metadata("actual-complete-site-bank")
    if raw["phase"]!="1/2" or raw["physical_parent"]!=48229319216 or len(raw["sources"])!=123:
        raise ArithmeticError("wrong directed source")
    new=metadata("fresh-contact-bank")
    if not new["complete"] or new["field_layer_counts"]!=[2,2,2]:
        raise ValueError("incomplete physical continuation")
    rmin=Q(new["true_initial_diameter_lower"]["required_radius_lower"])
    rmax=Q(new["inherited_endpoint"]["D0_upper"])/10
    if not 0<rmin<=rmax:raise ValueError("inconsistent two diameter certificates")
    original=metadata("actually-returned-full-world")["best"]["directed_endpoints"]
    D=Q(original["global_D0_upper"]);end=D+2*Q(original["global_image_motion_lower"])
    lower_after_affine=Q(new["true_initial_diameter_lower"]["after_affine_layers"])
    graph=packing.propagate(collect_layers(0)[0],collect_layers(-1)[0],D,lower_after_affine,end)
    rmin=max(rmin,Q(graph["required_radius_lower"]));rmax=min(rmax,Q(graph["working_radius_upper"]))
    if rmin>rmax:raise ArithmeticError("conflicting exact diameter bounds")
    print("RETURNED TRUE DIAMETER AND IMAGE FROM EXCLUSIVE WORLD SUPPORTS",graph["display"],flush=True)
    Path(OUT+"-independent-endpoints.json").write_text(json.dumps(graph,separators=(",",":")))
    motion=endpoints.enclose(sys.modules[__name__],graph)
    Path(OUT+"-true-four-endpoint-positions.json").write_text(json.dumps(motion,separators=(",",":")))
    print("DIRECTED TRUE MARKED POSITIONS THROUGH ALL FROZEN WORLD CENTERS",motion["display"],motion["both_proved"],flush=True)
    layers,marks=collect_layers(6)
    if len(layers)!=12:raise ValueError(("wrong number of true supported physical layers",len(layers)))
    entries=sorted(raw["sources"],key=lambda v:v["label"])
    q=[[Jet(row) for row in bank.arr(e["registered_material_twojet"])] for e in entries]
    with np.load(one("joined-field-input",".npz")) as f:
        before=[c[6] for c in f["physical_layers"]];co=f["material_shear_coefficients"][6]
        if not np.array_equal(marks,f["material"][:2]):raise ArithmeticError("landmark coordinates differ")
    with np.load(one("released-joined-field",".npz")) as f:after=[f["physical_material_coefficients"][6]]
    if metadata("actually-returned-full-world")["best"] is not None:
        with np.load(one("actually-returned-full-world",".npz")) as f:after.append(f["physical_material_coefficients"][6])
    if len(before)!=2:raise ArithmeticError("two original world layers must be recovered")
    z,minimum=inverse_all(q,marks,co)
    array=[];orientations=[]
    partial=Path(OUT+"-partial.jsonl")
    partial.write_text("")
    for i,(source,old,reg) in enumerate(zip(entries,q,z,strict=True)):
        determinant=reg[0].a[1]*reg[1].a[2]-reg[0].a[2]*reg[1].a[1]
        if determinant.contains(0):raise ArithmeticError(("registered shear orientation is unresolved",i))
        orientations.append(1 if determinant>0 else -1)
        w=[Jet(v) for v in zip(*bank.arr(source["physical_six"]))]
        for c in before:w=affine(w,old,c)
        for c in after:w=affine(w,reg,c)
        for ctl,a,s,anchor in layers:w=physical_layer(w,ctl,a,s,anchor)
        array.append(w)
        with partial.open("a") as ck:
            ck.write(json.dumps(dict(label=source["label"],raw=source["raw"],world_jet=bank.boxes(list(zip(*(a.a for a in w)))),inverse_registered_jet=bank.boxes([a.a for a in reg])),separators=(",",":"))+"\n")
        if (i+1)%20==0:print("ENCLOSED REAL WORLD AND INVERSE REGISTRATION",i+1,flush=True)
    if len(set(orientations))!=1:raise ArithmeticError("inconsistent common material orientation")
    summary=prices(array,rmin,rmax)
    result=dict(complete=True,phase="1/2",original_sites=123,source=48232101046,
        parent_physical=48265145849,parent_expanded=48267197065,
        true_endpoint_positions=motion,registered_orientation=orientations[0],true_registered_monotonicity=minimum,endpoint_graph=graph,prior_affine_layers=len(before),post_chart_affine_layers=len(after),
        supported_world_layers=len(layers),working_radius=str(rmax),required_radius_lower=str(rmin),
        fields=[dict(label=e["label"],raw=e["raw"],world_jet_in_raw_coordinates=bank.boxes(list(zip(*(a.a for a in w)))),
            inverse_material_jet_in_raw_coordinates=bank.boxes([v.a for v in reg])) for e,w,reg in zip(entries,array,z,strict=True)],
        directed_results=summary)
    Path(OUT+".json").write_text(json.dumps(result,separators=(",",":")))
    partial.unlink();Path(OUT+"-independent-endpoints.json").unlink()
    print("DIRECTED PHYSICAL MIDDLE FOCAL AND ROLLING RETURNS",json.dumps(summary),flush=True)
if __name__=="__main__":
    main()
