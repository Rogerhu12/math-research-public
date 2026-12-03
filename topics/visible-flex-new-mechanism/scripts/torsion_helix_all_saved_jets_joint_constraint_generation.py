"""Choose the next protected ambient map from all saved second jets, the two marked rim forces and the current whole energy force."""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
import time
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import torsion_helix_changed_joint_carrier_full_geometry_and_rim as post

old=post.old
hull=old.hull
var=post.var
PARENT="bce21ea0fd7b89f54f9f0828f31b55470f7498d4d63c3a7ddfaecccb040eb266"
CHANGED=post.EXACT["changed"]
RHO=float(post.DSTAR)/10

def load_blocks(folder,listing,which):
    pieces=[]
    for info in listing:
        path=folder/info["name"]
        if hull.sha(path)!=info["sha256"] or path.stat().st_size!=info["bytes"]:raise ValueError("Mismatched saved jet block")
        with np.load(path,allow_pickle=False) as z:
            if str(z["changed_sha"])!=CHANGED:raise ValueError("Wrong block geometry")
            row={k:z[k] for k in (*post.BASEKEYS,"normal","kmax","kvals")}
            if which=="exterior":
                if not np.array_equal(z["node"],np.arange(sum(len(r["x"]) for r in pieces),sum(len(r["x"]) for r in pieces)+len(row["x"]))):
                    raise ValueError("Discontinuous stored exterior addresses")
            pieces.append(row)
    return {k:np.concatenate([r[k] for r in pieces]) for k in pieces[0]}

def load_actual(a):
    parent=json.loads(a.parent.read_bytes())
    if hull.sha(a.parent)!=PARENT or parent["source_sha256"]!=hull.sha(post.__file__):raise ValueError("Wrong full changed-state source or return")
    if any(hull.sha(getattr(a,k))!=v for k,v in (("changed",CHANGED),("cloud",hull.CLOUD),("mesh",post.EXACT["mesh"]))):
        raise ValueError("Unaddressed physical constituent")
    def path(key):
        r=parent[key];p=a.parts/r["name"]
        if hull.sha(p)!=r["sha256"] or p.stat().st_size!=r["bytes"]:raise ValueError("Different output inside the official poststate archive")
        return p
    with np.load(a.changed,allow_pickle=False) as z:P,f,t,H=[z[k] for k in ("p","f","tags","H")]
    with np.load(a.mesh,allow_pickle=False) as z:
        labels=z["rim_material_s"]
        if not np.array_equal(z["f"],f) or not np.array_equal(z["tags"],t):raise ValueError("Wrong fixed topology")
    with np.load(path("new_force_state"),allow_pickle=False) as z:
        if str(z["held_state"])!=CHANGED:raise ValueError("Wrong physical energy derivative")
        g=z["force"]
    with np.load(path("new_rim_field_state"),allow_pickle=False) as z:
        if str(z["geometry_sha"])!=CHANGED or z["columns"].tolist()!=[1,5]:raise ValueError("Wrong actual marked second-mode response")
        rim=z["force"]
    with np.load(path("full_pair_addresses"),allow_pickle=False) as z:
        if str(z["joint_changed_sha"])!=CHANGED:raise ValueError("Wrong physical short-pair atlas")
        pts=z["p"];normal=z["n"];region=z["region"];nouter=int(z["exterior_count"])
    blocks=[load_blocks(a.parts,parent["new_exterior_blocks"],"exterior"),load_blocks(a.parts,parent["new_shoulder_blocks"],"shoulder")]
    data={k:np.concatenate([piece[k] for piece in blocks]) for k in blocks[0]}
    if len(blocks[0]["x"])!=nouter or not np.array_equal(data["x"][nouter:],pts[nouter:]) or np.max(var.length(data["x"]-pts))>5e-12 or np.max(var.length(data["normal"]-normal))>2e-10:
        raise ValueError("The true complete jet and short-pair addresses disagree")
    data["x"]=pts;data["normal"]=normal
    if g.shape!=P.shape or rim.shape!=(2,len(P),3):raise ValueError("Unexpected addressed nodal forces")
    return parent,P,f,t,H,labels,data,nouter,region,[g,*rim]

def planar_force_matrix(B,positions,force,norm):
    if not np.isfinite(norm) or norm<=0:raise ArithmeticError("A positive material or rim normalization is required")
    return -np.asarray(B.T@force)/norm,np.asarray(B.T@var.dot(positions,force))/norm

class TrialMap(post.ActualMap):
    def __init__(self,grid,mass,weighted,spacing,step):
        self.h=float(spacing);self.e=float(step);n=len(grid);self.lo=grid.min(axis=0);self.box=grid.max(axis=0)+1-self.lo
        if np.prod(self.box,dtype=np.int64)>5000000:raise ArithmeticError("Unsupported physical control grid")
        self.m=np.r_[mass,0.];self.y=np.vstack((weighted,np.zeros(3)));self.missing=n
        self.index=np.full(self.box,n,dtype=np.int32);self.index[tuple((grid-self.lo).T)]=np.arange(n,dtype=np.int32)
    def carry_blocks(self,data):
        output=[]
        for i in range(0,len(data["x"]),512):
            output.append(self.carry({k:data[k][i:i+512] for k in post.BASEKEYS}))
        return {k:np.concatenate([v[k] for v in output]) for k in output[0]}

def matrix_rows(grid,h,data,material,geom_rows):
    U=[x[1] for x in material];C=[x[2] for x in material]
    x=data["x"];kind=[x[0] for x in material];st={}
    def jet(i):
        if i not in st:st[i]=old.jet(x[i],grid,float(h))
        return st[i]
    for k in geom_rows:
        if k["type"]=="curvature":
            i=k["i"];idx=k["eigen"]
            if "rayleigh_material_direction" in k:
                v,t,n=rayleigh(data,i,np.asarray(k["rayleigh_material_direction"]))
            else:
                kl,t,n=old.principal(data,i);v=float(kl[idx]);t=t[:,idx]
            b,g,K=jet(i);bt=g@t;bn=g@n;btt=np.einsum("i,nij,j->n",t,K,t)
            R=(btt+v*bn)[:,None]*n-2*v*bt[:,None]*t
            if "bound_sign" in k:
                scale=k["bound_sign"]/k["envelope_scale"]
                U.append(-scale*R);C.append(scale*(R@x[i]-v*b))
            else:
                if not abs(v)>1e-12:raise ArithmeticError("Zero base principal cannot use a relative derivative")
                U.append(-R/v);C.append(R@x[i]/v-b)
        elif k["type"]=="half_distance":
            i,j=k["i"],k["j"];d=x[j]-x[i];l2=d@d
            bi,_,_=jet(i);bj,_,_=jet(j);w=d/l2;vy=bj[:,None]*w;vx=-bi[:,None]*w
            U.append(vx+vy);C.append(-vx@x[i]-vy@x[j])
        else:
            i,j=k["i"],k["j"];d=x[j]-x[i];n=data["normal"][i];l2=d@d;q=n@d
            if abs(q)<1e-15 or l2<=0:raise ArithmeticError("Selected finite chord has undefined slope")
            b,g,_=jet(i);bj,_,_=jet(j);w=2*d/l2-n/q;dt=d-q*n
            vz=bj[:,None]*w;vx=-b[:,None]*w+(g@dt/q)[:,None]*n
            U.append(vx+vz);C.append(-vx@x[i]-vz@x[j])
        kind.append(k)
    return np.array(U),np.array(C),kind

def solve_offsets(U,C,anchors,offset,budget):
    # The additive margins enter the restricted master only. Each cube still chooses one of the indexed actual anchors or zero.
    m,n=C.shape;actions=[np.full(n,-1,int)];gains=[np.zeros(m)];seen={actions[0].tobytes()}
    upper=float("inf");trace=[];dual=None
    for it in range(budget+1):
        A=np.stack(gains,axis=1);k=A.shape[1]
        lp=linprog(np.r_[np.zeros(k),-1.],A_ub=np.c_[-A,np.ones(m)],b_ub=offset,
            A_eq=np.r_[np.ones(k),0.][None,:],b_eq=[1.],bounds=[(0,1)]*k+[(None,None)],method="highs")
        if not lp.success:raise ArithmeticError("Target-slack restricted master failed: "+str(lp.message))
        alpha=np.maximum(0.,lp.x[:-1]);alpha/=alpha.sum()
        lower=float(np.min(A@alpha+offset));lam=np.maximum(-lp.ineqlin.marginals,0.)
        if not lam.sum():raise ArithmeticError("Missing supporting row multipliers")
        lam/=lam.sum()
        vec=np.tensordot(lam,U,axes=(0,0));c=lam@C;act=np.full(n,-1,int)
        for left in range(0,n,512):
            sl=slice(left,left+512);score=vec[sl]@anchors.T+c[sl,None];idx=np.argmax(score,axis=1)
            act[sl]=np.where(score[np.arange(len(idx)),idx]>0,idx,-1)
        take=act>=0;v=np.sum(C[:,take]+np.einsum("kni,ni->kn",U[:,take],anchors[act[take]]),axis=1)
        bound=float(lam@(offset+v))
        if bound<upper:upper=bound;dual=dict(weights=lam.tolist(),weighted_support=bound,iteration=it)
        trace.append(dict(iteration=it,restricted=lower,support=bound,best_support=upper))
        key=act.tobytes()
        if it==budget or key in seen or bound-lower<=2e-7*max(1.,abs(bound)):break
        seen.add(key);actions.append(act);gains.append(v)
    pos=[(i,Q.from_float(float(v))) for i,v in enumerate(alpha) if v>0]
    total=sum(v for _,v in pos)
    return actions,[(i,v/total) for i,v in pos],A@alpha,trace,dual,A,alpha.copy()


def measurements(x,n,curv,nouter,pairs):
    r={}
    for i,j in pairs:
        d=x[j]-x[i];l=float(np.linalg.norm(d));q=abs(float(n[i]@d))
        r[(i,j)]=(l*l/(2*q) if q else np.inf,l/2)
    return (float(curv[:nouter].max()),float(curv[nouter:].max())),r

def all_chord_separation(P,N,rho):
    # For each ordered source the minimizing target in the search ball is enough to identify each global minimum.
    tree=cKDTree(P);best={"all":(np.inf,-1,-1),"incidence":(np.inf,-1,-1),"near_double":(np.inf,-1,-1)}
    count=[0,0,0];tiny=0
    for left in range(0,len(P),40):
        groups=tree.query_ball_point(P[left:left+40],2.2*rho)
        lens=np.array([len(x) for x in groups],int);src=np.repeat(np.arange(left,left+len(groups)),lens)
        dst=np.concatenate(groups).astype(int);take=src!=dst;src,dst=src[take],dst[take]
        d=P[dst]-P[src];l=var.length(d);tiny+=int(np.sum(l==0));keep=l>0
        src,dst,d,l=src[keep],dst[keep],d[keep],l[keep]
        if not len(l):continue
        a=abs(var.dot(N[src],d))/l;b=abs(var.dot(N[dst],d))/l
        q=np.divide(l,2*a,out=np.full_like(a,np.inf),where=(a>0))
        for ri,(name,mask,value) in enumerate((("all",a>0,q),("incidence",a>=.35,q),("near_double",(a>=.92)&(b>=.92)&(src<dst),l/2))):
            ids=np.flatnonzero(mask);count[ri]+=len(ids)
            if not len(ids):continue
            k=ids[np.argmin(value[ids])]
            if value[k]<best[name][0]:best[name]=(float(value[k]),int(src[k]),int(dst[k]))
    return dict(rows={k:dict(value=(v if np.isfinite(v) else None),i=i,j=j) for k,(v,i,j) in best.items()},
                indexed_candidates=count,zero_distance_excluding_self=tiny,
                scope="Complete indexed ordered quotients below the target; .35 source-incidence and .92 both-incidence subsets separately.")

def source_pairs(parent):
    rows=parent["changed_all_domain_short_pairs"]["diverse_rows"]
    allrows={};small={}
    for cat in ("all","incidence"):
        out=sorted(((float(v["value"]),int(v["i"]),int(v["j"])) for k,rr in rows.items() if k.startswith("ordered_"+cat+"_") for v in rr))
        allrows[cat]=out;small[cat]=out[0][0]
    doubl=sorted(((float(v["value"]),int(v["i"]),int(v["j"])) for k,rr in rows.items() if k.startswith("near_double_") for v in rr))
    allrows["near_double"]=doubl;small["near_double"]=doubl[0][0] if doubl else np.inf
    return allrows,small

def indexed_row(data,i,j,category):
    d=data["x"][j]-data["x"][i];l=float(np.linalg.norm(d));q=abs(float(data["normal"][i]@d))
    if l<=0 or (category!="near_double" and not q):raise ArithmeticError("Unavailable genuine contact address")
    return dict(type="half_distance" if category=="near_double" else "ordered_quotient",i=int(i),j=int(j),
                read=l/2 if category=="near_double" else l*l/(2*q),group=category)

def rayleigh(data,i,q):
    t=q[0]*data["Xs"][i]+q[1]*data["Xu"][i];n=data["normal"][i];norm2=float(t@t)
    second=q[0]**2*data["Xss"][i]+2*q[0]*q[1]*data["Xsu"][i]+q[1]**2*data["Xuu"][i]
    return float(n@second/norm2),t/np.sqrt(norm2),n

def violating_parameter_direction(data,i,eig):
    ds=np.stack([data["Xs"][i],data["Xu"][i]]);n=data["normal"][i]
    W=np.array([[n@data["Xss"][i],n@data["Xsu"][i]],[n@data["Xsu"][i],n@data["Xuu"][i]]])
    _,vec=old.eigh(W,ds@ds.T);q=vec[:,eig].copy();q/=np.linalg.norm(q)
    return np.copysign(1.,q[np.argmax(abs(q))])*q

def curvature_row(data,i,nouter,eigen=None,target_value=None,envelope=None,direction=None):
    kval=data["kvals"][i];j=int(np.argmax(abs(kval))) if eigen is None else int(eigen)
    v=float(kval[j]) if direction is None else rayleigh(data,i,direction)[0]
    k=dict(type="curvature",i=int(i),eigen=j,read=v,group="exterior" if i<nouter else "ribbon")
    if direction is not None:k["rayleigh_material_direction"]=direction.tolist()
    if target_value is not None and (abs(v)<=1e-8*envelope or v*target_value<=0):
        k.update(bound_sign=1. if target_value>0 else -1.,envelope_scale=float(envelope))
    return k

def signature(k):
    q=tuple(round(x,7) for x in k.get("rayleigh_material_direction",[]))
    return (k["group"],k["i"],k.get("j",-1),k.get("eigen",-1),k.get("bound_sign",0),q)

def add_rows(existing,extra):
    keys={signature(k) for k in existing};added=0
    for k in extra:
        key=signature(k)
        if key not in keys:existing.append(k);keys.add(key);added+=1
    return added

def trust_margins(rows,ceil,floor,step):
    # At this declared step the transformed log-violation of any addressed row may reach its own group's current worst.
    # The .92 group is already safe on the baseline, so it has only a target guard.
    off=[]
    for r in rows:
        group=r["group"]
        if "bound_sign" in r:
            margin=(ceil[group]-r["bound_sign"]*r["read"])/r["envelope_scale"]
        elif r["type"]=="curvature":margin=np.log(ceil[group]/abs(r["read"]))
        else:margin=np.log(r["read"]/floor[group])
        off.append(float(margin)/float(step))
    return np.asarray(off)

def keep_design(terms,grid,h,e,path):
    arr=dict(grid_indices=grid,mixture_weights=np.array([str(w) for w,_,_ in terms]),spacing=np.array(str(h)),
             true_step=np.array(str(e)),previous_ambient_step=np.array(CHANGED),cloud_sha=np.array(hull.CLOUD))
    for j,(w,loc,idx) in enumerate(terms):arr["cube_"+str(j)]=loc;arr["true_station_"+str(j)]=idx
    return post.records(path,**arr)

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ("parent","changed","mesh","parts","cloud","output"):ap.add_argument("--"+k,required=True,type=Path)
    ap.add_argument("--rounds",type=int,default=4);ap.add_argument("--oracle",type=int,default=18)
    a=ap.parse_args();out=a.output;out.mkdir(parents=True,exist_ok=True)
    if not 1<=a.rounds<=6 or not 8<=a.oracle<=32:raise ValueError("Unsupported constraint-generation budget")
    start=time.perf_counter_ns();parent,P,faces,t,H,labels,data,nouter,region,force=load_actual(a);cloud=hull.TrueCloud(a.cloud)
    read=parent["marked_rim_loads"];J=parent["new_objective"]["finite_energy"];base_pen=read["finite_rim_penalties"]
    if read["active_columns"]!=[1,5] or min(base_pen)<.1:raise ValueError("Different measured boundary response")
    allpairs,minpair=source_pairs(parent)
    caps,_=measurements(data["x"],data["normal"],data["kmax"],nouter,[])
    ceil=dict(exterior=caps[0],ribbon=caps[1]);floors=dict(all=minpair["all"],incidence=minpair["incidence"],near_double=RHO)
    if not (floors["all"]<floors["incidence"]<RHO<minpair["near_double"]):raise ValueError("The saved physical violation ordering changed")
    report=dict(source_sha256=hull.sha(Path(__file__)),parent=PARENT,returned_change=CHANGED,original_harmonic_solves=0,
        restored_current_harmonic_solves=0,true_entropy_and_Frenet_reevaluations=0,physical_jet_points=len(data["x"]),
        threshold=RHO,original_group_curvature_ceilings=ceil,original_group_chord_minima=minpair,original_rim_penalties=base_pen,
        original_energy=J,scales=[],new_geometry_harmonic_solves=0,new_rim_rhs=0,
        spectral_scope="Finite generated Rayleigh rows guide the search, including at near-multiple roots. Nonlinear acceptance separately diagonalizes and verifies the full two-by-two forms at every saved point.")
    def save():
        report["science_ns"]=time.perf_counter_ns()-start;tmp=out/"return.tmp"
        tmp.write_text(json.dumps(report,separators=(",",":"),allow_nan=False)+"\n");tmp.replace(out/"return.json")
    def emit():
        compact=dict(status=report["status"],science_ns=report["science_ns"],scales=[])
        for stage in report["scales"]:
            rounds=[]
            for r in stage["rounds"]:
                rounds.append(dict(index=r["index"],tests=len(r["tests"]),lower=r["restricted_lower"],
                    dual=r["supporting_dual"],new_separators=r.get("new_distinct_separators"),
                    trials=[dict(step=q["step"],status=q.get("status"),all_curvatures=q["new_all_point_curvatures"],
                                 separators=q["separators"],complete_short_pairs=q.get("all_indexed_short_pairs",{}).get("rows"),
                                 new_energy=q.get("changed_energy",{}).get("finite_energy"),
                                 new_rim_penalty=q.get("changed_rim_readings",{}).get("finite_rim_penalties"),
                                 changed_state=q.get("changed_harmonic_geometry")) for q in r["trials"]]))
            compact["scales"].append(dict(h=stage["h"],rounds=rounds))
        print("ALL_POINT_JOINT_COMPACT "+json.dumps(compact,separators=(",",":")),flush=True)
        print("ALL_POINT_JOINT_RETURN "+json.dumps(report,separators=(",",":")),flush=True)
    save()
    try:
        old_normal=np.cross(P[faces[:,1]]-P[faces[:,0]],P[faces[:,2]]-P[faces[:,0]])
        old_normal/=var.length(old_normal)[:,None]
        for h in (Q(1,32),Q(1,64)):
            B,grid=hull.design_matrix(np.vstack([P,data["x"]]),h);cut=int(h*cloud.scale)
            if Q(cut,cloud.scale)!=h:raise ArithmeticError("Unaddressed physical lattice spacing")
            allow=np.array([not cloud.removed(tuple(int(v)*cut for v in row),2*cut) for row in grid])
            B=B[:len(P),allow];grid=grid[allow];idx=np.arange(0,cloud.n,32)
            mat=[]
            for title,fr,vv in zip(("whole_energy","negative_rim_second_mode","positive_rim_second_mode"),force,[J,*base_pen],strict=True):
                U,C=planar_force_matrix(B,P,fr,vv);mat.append((dict(type=title,baseline=vv),U,C))
            trust=h/(12*post.DSTAR)
            constraints=[]
            for ind in (np.arange(nouter),np.arange(nouter,len(data["x"]))):
                used=[]
                for i in ind[np.argsort(-data["kmax"][ind])]:
                    if all(np.linalg.norm(data["x"][i]-data["x"][j])>.055 for j in used):
                        used.append(i);add_rows(constraints,[curvature_row(data,i,nouter)])
                        if len(used)>=4:break
            for cat,nchoose in (("all",4),("incidence",4),("near_double",1)):
                add_rows(constraints,[indexed_row(data,i,j,cat) for v,i,j in allpairs[cat][:nchoose]])
            stage=dict(h=str(h),active_cubes=len(grid),declared_step=str(trust),rounds=[]);report["scales"].append(stage);save()
            for iteration in range(a.rounds):
                U,C,kind=matrix_rows(grid,h,data,mat,constraints)
                off=np.r_[np.zeros(len(mat)),trust_margins(constraints,ceil,floors,trust)]
                actions,mix,gain,history,dual,master,alpha=solve_offsets(U,C,cloud.display[idx],off,a.oracle)
                chosen=old.mixed_design(P,B,grid,cloud,idx,actions,mix,h);left=float(np.min(gain+off))
                rr=dict(index=iteration,tests=kind,margins=off.tolist(),relative_gains=gain.tolist(),restricted_lower=left,
                        master=history,supporting_dual=dual,trials=[]);stage["rounds"].append(rr)
                irow,icube=np.nonzero(np.any(U!=0,axis=2)|(C!=0));rational=np.array([str(v) for _,v in mix])
                rr["recoverable_linear_state"]=post.records(out/("support_%d_round_%d.npz"%(h.denominator,iteration)),
                    grid_indices=grid,row_index=irow.astype(np.int16),cube_index=icube.astype(np.int32),
                    U=U[irow,icube],C=C[irow,icube],offset=off,restricted_actions=np.asarray(actions,np.int16),
                    restricted_gain=master,restricted_coefficients=alpha,rational_ids=np.array([i for i,_ in mix]),
                    rational_weights=rational,coefficients_sha=np.array(PARENT),true_anchor_station=idx,
                    row_defs=np.array(json.dumps(kind,separators=(",",":"))),support_weights=np.array(dual["weights"]))
                save()
                if chosen is None or left<=1e-8:rr["status"]="finite cone yielded no positive returned design";save();break
                V,mass,weighted,terms,cap,diam=chosen;e=min(cap,trust)
                rr["true_field"]=diam;rr["working_design"]=keep_design(terms,grid,h,e,out/("active_candidate_%d_round_%d.npz"%(h.denominator,iteration)));save()
                add=[];relevant={(k["i"],k["j"]) for k in constraints if k["type"]!="curvature"}
                for factor in (Q(1),Q(1,2),Q(1,4)):
                    step=e*factor;mapping=TrialMap(grid,mass,weighted,h,step);new=mapping.carry_blocks(data)
                    high,R=measurements(new["x"],new["normal"],new["kmax"],nouter,relevant)
                    row=dict(step=str(step),new_all_point_curvatures=high,separators=[]);rr["trials"].append(row)
                    for group,sl,cur,base in (("exterior",slice(0,nouter),high[0],ceil["exterior"]),("ribbon",slice(nouter,None),high[1],ceil["ribbon"])):
                        if cur>=base-1e-8:
                            ind=np.arange(len(new["x"]))[sl];ids=ind[np.argsort(-new["kmax"][sl])[:4]]
                            for i in ids:
                                if new["kmax"][i]>=base-1e-8:
                                    vals=new["kvals"][i];viol=np.flatnonzero(abs(vals)>=base-1e-8)
                                    if abs(vals[1]-vals[0])<=1e-7*max(1.,base):viol=np.array([0,1])
                                    for eig in viol:
                                        qbad=violating_parameter_direction(new,i,int(eig))
                                        k=curvature_row(data,i,nouter,int(eig),float(vals[eig]),base,qbad)
                                        add.append(k);row["separators"].append([group,int(i),int(eig)])
                    for k in constraints:
                        if k["type"]=="curvature":continue
                        x,y=R[(k["i"],k["j"])]
                        d=new["x"][k["j"]]-new["x"][k["i"]];l=np.linalg.norm(d)
                        if not l:row["separators"].append(["coincident",k["i"],k["j"]]);continue
                        a1=abs(new["normal"][k["i"]]@d)/l;a2=abs(new["normal"][k["j"]]@d)/l
                        if k["group"]=="incidence" and a1<.35:continue
                        if k["group"]=="near_double" and min(a1,a2)<.92:continue
                        val=y if k["type"]=="half_distance" else x
                        if val<=floors[k["group"]]+1e-9:row["separators"].append([k["group"],k["i"],k["j"]])
                    if row["separators"]:row["status"]="blocked on all restored curvatures or selected physical chord";save();continue
                    sep=all_chord_separation(new["x"],new["normal"],RHO);row["all_indexed_short_pairs"]=sep
                    for cat,edge in sep["rows"].items():
                        if edge["value"] is not None and edge["value"]<=floors[cat]+1e-9:
                            k=indexed_row(data,edge["i"],edge["j"],cat);add.append(k);row["separators"].append([cat,k["i"],k["j"]])
                    if row["separators"] or sep["zero_distance_excluding_self"]:
                        row["status"]="blocked by complete changed indexed short-pair separation";save();continue
                    pos=P+float(step)*V;G=var.Geometry(pos,faces,t)
                    row["minimum_chord_face_normal_agreement"]=float(np.min(var.dot(G.normal,old_normal)))
                    if row["minimum_chord_face_normal_agreement"]<=0:row["status"]="changed triangle orientation failed";save();continue
                    newH=G.harmonic();report["new_geometry_harmonic_solves"]+=1
                    vv,coef=var.profile(G,newH,12,4);row["changed_energy"]=vv
                    row["new_trial_field"]=post.records(out/("trial_changed_%d_%d_%d.npz"%(h.denominator,iteration,factor.denominator)),
                        p=pos,f=faces,tags=t,H=newH,profile=coef,rim_material_s=labels,source_step=np.array(str(step)))
                    save()
                    if vv["finite_energy"]>=J:row["status"]="new material energy did not descend";save();continue
                    rims,pens,modes=post.rim_modes(G,newH,labels,float(cloud.L),float(post.PHASE/cloud.L),active=[1,5],gradient=False)
                    report["new_rim_rhs"]+=16;row["changed_rim_readings"]=rims
                    row["new_trial_rim_state"]=post.records(out/("trial_modes_%d_%d_%d.npz"%(h.denominator,iteration,factor.denominator)),
                        U=modes,columns=np.array([1,5]));save()
                    if any(v>=prev for (v,_),prev in zip(pens,base_pen,strict=True)):
                        row["status"]="one new protected-rim response did not descend";save();continue
                    row["exact_composed_design"]=keep_design(terms,grid,h,step,out/"new_full_point_ambient_design.npz")
                    row["changed_harmonic_geometry"]=row["new_trial_field"]
                    row["changed_all_jets"]=post.records(out/"new_full_point_all_second_jets.npz",**new,region=region,nouter=np.array(nouter))
                    row["changed_modes"]=row["new_trial_rim_state"]
                    row["status"]="accepted one genuine composed ambient map on all fixed measurements"
                    report["status"]=row["status"];save();emit();return
                newrows=add_rows(constraints,add);rr["new_distinct_separators"]=newrows
                rr["status"]="new full-point worst addresses added" if newrows else "no distinct separator; scale held"
                save()
                if not newrows:break
        report["status"]="held; no candidate completed all measured geometric and material gates";save()
        emit()
    except Exception as exc:
        report["status"]="partial";report["error"]=repr(exc);save();raise

if __name__=="__main__":
    main()
