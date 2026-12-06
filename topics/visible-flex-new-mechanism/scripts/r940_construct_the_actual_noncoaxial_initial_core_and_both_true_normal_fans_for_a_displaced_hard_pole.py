"""New noncoaxial initial cores: displaced hard pole, fixed circular lower opening.
The reflected radial floor is unchanged as a surface; its actual domain and both
edge data are new. This computes each new free body, not just hard point gates.
No common radial metric, continuous reach or marked motion is asserted.
"""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
import core_first_yaw as previous
base,raised=previous.base,previous.raised

def layout(c,d,nr,nu,nv,shift):
    ps=c["core_neck"]+.001
    s=np.unique(np.r_[np.linspace(0,1,nr),.00025,.0005,.001,.002,.004])
    u=2*np.pi*(np.arange(nu)+shift)/nu;v=np.linspace(0,1,nv)
    ss,uu=np.meshgrid(s,u,indexing="ij");sj,uj=base.J.var(ss.ravel(),1),base.J.var(uu.ravel(),2)
    P,_=base.rim_j(uj,c);X,Y=P[0]+d[0],P[1]+d[1]
    length=base.sqrt(X*X+Y*Y);rho=ps+sj*(length-ps)
    fc=base.true_derivatives([rho*X/length,rho*Y/length,raised.raised_j(rho,c)])
    fl=np.c_[ss.ravel(),uu.ravel()]
    vv,wu=np.meshgrid(v,u,indexing="ij");vj,uj=base.J.var(vv.ravel(),1),base.J.var(wu.ravel(),2)
    P,_=base.rim_j(uj,c);X,Y=P[0]+d[0],P[1]+d[1]
    f=raised.raised_j(base.sqrt(X*X+Y*Y),c)
    wc=base.true_derivatives([X,Y,(1-vj)*P[2]+vj*f]);wl=np.c_[vv.ravel(),wu.ravel()]
    uj=base.J.var(u,2);P,N=base.rim_j(uj,c);P[0]=P[0]+d[0];P[1]=P[1]+d[1]
    edge=base.true_derivatives(P);hn=base.true_derivatives(N)[:6]
    polar=(edge[0,:,0]*edge[2,:,1]-edge[0,:,1]*edge[2,:,0])/np.sum(edge[0,:,:2]**2,axis=1)
    return dict(s=s,u=u,v=v,floor=fc,floor_labels=fl,wall=wc,wall_labels=wl,
        topedge=edge,hardnormal=hn,rim=(len(s)-1)*len(u)+np.arange(len(u)),
        polar_speed=polar)

def body(c,l,quarter,ql):
    nu=len(l["u"]);v=l["v"]
    floor=previous.parallel(l["floor"],c,-1);wall=previous.parallel(l["wall"],c,1)
    first=np.arange(nu);last=(len(v)-1)*nu+np.arange(nu)
    top=raised.fan(l["topedge"],l["hardnormal"],wall["nj"][:,first],v,c)
    edge=previous.edge_from_grid(l["wall"],last)
    low=raised.fan(edge,wall["nj"][:,last],floor["nj"][:,l["rim"]],v,c)
    items=[("upper_fan",top,l["wall_labels"]),("actual_vertical_wall",wall,l["wall_labels"]),
        ("new_lower_fan",low,l["wall_labels"]),("actual_radial_floor",floor,l["floor_labels"]),
        ("unchanged_quarter_image",quarter,ql)]
    j=np.concatenate([d["j"] for _,d,_ in items],axis=1);N=np.concatenate([d["N"] for _,d,_ in items])
    k=np.concatenate([d["k"] for _,d,_ in items])
    lab=np.concatenate([np.c_[np.full(len(z),i+1),z] for i,(_,_,z) in enumerate(items)])
    seam=max(float(abs(top["j"][[0,2,5],-nu:]-wall["j"][[0,2,5],:nu]).max()),
        float(abs(wall["j"][[0,2,5],-nu:]-low["j"][[0,2,5],:nu]).max()),
        float(abs(low["j"][[0,2,5],-nu:]-floor["j"][[0,2,5]][:,l["rim"]]).max()))
    return items,j,N,k,lab,seam

def field(c,d,layout_spec,quarter,ql,out,tag,hard,tabs):
    l=layout(c,d,*layout_spec)
    low_gap=float((l["wall"][0,:len(l["u"]),2]-l["wall"][0,-len(l["u"]):,2]).min())
    row=dict(displacement=d.tolist(),layout=tag,outer_core_height_gap=low_gap,
        star_polar_speed_minimum=float(l["polar_speed"].min()))
    if row["star_polar_speed_minimum"]<=0 or low_gap<=0:
        row["passed_finite"]=False;row["failure"]="Actual core domain or vertical wall gap";
        np.savez_compressed(out/(tag+"-failed-core.npz"),floor=l["floor"],wall=l["wall"],polar_speed=l["polar_speed"])
        return row
    top,err=base.invert_hard_core(l["floor"][0,:,:2]-d[:2],dict(c,angular_shift=float(l["u"][0])),len(l["s"]),len(l["u"]))
    row["actual_all_sampled_core_height_gap"]=float((top-l["floor"][0,:,2]).min())
    row["actual_core_inverse_residual"]=err
    items,j,N,k,lab,seam=body(c,l,quarter,ql)
    pieces=[previous.summarize_piece(name,f,labels) for name,f,labels in items]
    row.update(points=j.shape[1],curvature=float(abs(k).max()),pieces=pieces,seam=seam)
    good=row["actual_all_sampled_core_height_gap"]>0 and row["curvature"]<1/c["target_reach"] and seam<2e-7
    good=good and all(x["normal_factor_minimum"]>0 and x["normal_identity_error"]<2e-5
        and x.get("offset_identity_error",0)<2e-5 and x.get("fan_angle_range",[0,0])[1]<np.pi for x in pieces)
    if good:
        hx,hn=hard;hx=hx+d;rr=c["target_reach"]
        fixed=(hx,hn,{s:cKDTree(hx+s*rr*hn) for s in (-1,0,1)},tabs)
        row["geometry"]=previous.gates(c,j,N,fixed)
        values=[p[key] for p in row["geometry"]["orders"] for key in ("self","upper","lower")]
        good=min(values)>=-1e-9 and row["geometry"]["finite_inside_ball_diameter_expression"]<c["diameter_limit"]
    row["passed_finite"]=bool(good)
    arrays=dict(actual=j,normal=N,curvature=k,labels=lab,original_core_floor_third=l["floor"],
        original_core_wall_third=l["wall"],floor_labels=l["floor_labels"],wall_labels=l["wall_labels"],
        polar_speed=l["polar_speed"],actual_upper_core_height=top)
    for name,f,_ in items:
        for key in ("nj","core_k","normal_factor","edge_core_k","psi"):
            if key in f:arrays[name+"_"+key]=f[key]
    np.savez_compressed(out/(tag+".npz"),**arrays)
    return row

def main(config,out):
    started=time.perf_counter();cfg=json.loads(config.read_text());out.mkdir(parents=True,exist_ok=True)
    rec=previous.restore(cfg["parent"],out/"retained");previous.write(out/"restore-receipt.json",rec)
    c=json.loads((out/"retained"/"smaller-geometry.json").read_text())
    end=np.pi*c["roll"]/2+c["ramp"];c["g"]=float(base.quarter(np.array([end]),c["roll"],c["ramp"])[0][0])
    c["core_neck"]=c["hole"]-c["g"]-c["offset_radius"];c["target_reach"]=cfg["radius"];c["diameter_limit"]=cfg["diameter_limit"]
    previous.write(out/"actual-new-configuration.json",c)
    quarter,ql=previous.quarter_from_retained(out/"retained")
    hard=base.hard(c,65,311);tabs=base.meridians(c,769)
    np.savez_compressed(out/"common-hard-source-and-static-meridians.npz",hard_position=hard[0],hard_normal=hard[1],
        **{"lower_meridians_"+str(s):v for s,v in tabs.items()})
    rows=[]
    for i,delta in enumerate(cfg["new_displacements"]):
        d=np.array([delta[0],delta[1],0.])
        row=field(c,d,[35,151,27,.319],quarter,ql,out,f"new-pole-{i:02d}-work",hard,tabs)
        rows.append(row);previous.write(out/f"new-pole-{i:02d}-work.json",row);print("NEW_NONCOAXIAL_CORE",json.dumps(row),flush=True)
        if row["passed_finite"]:
            row=field(c,d,[71,317,53,.439],quarter,ql,out,f"new-pole-{i:02d}-held",hard,tabs)
            rows.append(row);previous.write(out/f"new-pole-{i:02d}-held.json",row);print("NEW_NONCOAXIAL_HELD",json.dumps(row),flush=True)
    result=dict(source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),seconds=time.perf_counter()-started,
        results=rows,scope="Actual noncoaxial new initial pieces; C1 image interfaces only. No common radial metric, continuous tube or marked quotient certificate.")
    previous.write(out/"summary.json",result);print("NEW_NONCOAXIAL_RESULT",json.dumps(result),flush=True)

if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--config",type=Path,required=True);ap.add_argument("--out",type=Path,required=True)
    a=ap.parse_args();main(a.config,a.out)
