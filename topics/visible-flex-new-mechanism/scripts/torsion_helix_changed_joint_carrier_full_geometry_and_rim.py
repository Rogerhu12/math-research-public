"""Read the changed full complementary field; inspect both true shoulders and all sampled near-normal pairs on the same carrier."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path
import time

import numpy as np
from scipy.spatial import cKDTree
from flint import ctx
import torsion_helix_actual_whole_joint_convex_shape_poststate as old
import torsion_helix_true_whole_protected_complement_from_restored_mesh as whole
import torsion_helix_whole_exterior_harmonic_variance_adjoint as var

hull=old.hull
EXACT={"joint":"5e60c5db614a0a59e4e13bdf308dd37fbadc4c23adc4fdba7ee71225de82567b",
       "whole":"e514d0c105da94806255222a6e2054c4c20833aca7ede37df4b4ee5d6016e71b",
       "changed":"11ff66515f315f92009c7175ee77657491bb5d3b563c48d727d1abd46043a17b",
       "design":"e03d7d1a256990799ffc79c6c44da3c385cb725fa89ad001bcd68202b586f614",
       "mesh":"f9dc6dde32bfa5d0bfa8a327f995c15c843ef33a39769d4b44e09a1f3e166d16"}
BASEKEYS=("x","Xs","Xu","Xss","Xsu","Xuu")
DSTAR=Q(9651569049619,4398046511104)
PHASE=Q(2351055684150053,2251799813685248)

def basis(q,h):
    t=np.abs(q);a=np.maximum(2-t,0.);b=np.maximum(1-t,0.)
    return (a**3-4*b**3)/6.,np.sign(q)*(4*b*b-a*a)/(2*h),(a-4*b)/(h*h)

class ActualMap:
    def __init__(self,path,cloud,step):
        with np.load(path,allow_pickle=False) as z:
            grid=z["grid_indices"].astype(int);n=len(grid);self.h=float(Q(str(z["spacing"])))
            if (str(z["cloud_sha"])!=hull.CLOUD or str(z["old_input"])!="d3c81df87906e6de8add718a30d18b71f0ea80f0544dfcb1682e6a8507d21597"
                    or Q(str(z["true_step_limit"]))!=step or self.h!=1/32):
                raise ValueError("Different ambient geometry or original harmonic state")
            self.m=np.zeros(n+1);self.y=np.zeros((n+1,3));weights=[Q(str(a)) for a in z["mixture_weights"]]
            if min(weights)<=0 or sum(weights)>1:raise ArithmeticError("Invalid convex design weights")
            for i,v in enumerate(weights):
                loc=z["cube_"+str(i)];a=z["true_station_"+str(i)]
                if len(loc)!=len(a) or len(np.unique(loc))!=len(loc) or np.min(loc)<0 or np.max(loc)>=n or np.min(a)<0 or np.max(a)>=cloud.n:
                    raise ValueError("Invalid recorded ambient assignment")
                self.m[loc]+=float(v);self.y[loc]+=float(v)*cloud.display[a]
        self.e=float(step);self.lo=grid.min(axis=0);self.box=grid.max(axis=0)+1-self.lo
        if np.prod(self.box,dtype=np.int64)>5000000 or len(np.unique(grid,axis=0))!=n:raise ValueError("Unexpected ambient lattice")
        self.index=np.full(self.box,n,dtype=np.int32);self.index[tuple((grid-self.lo).T)]=np.arange(n)
        self.missing=n
    def jets(self,p,order):
        p=np.asarray(p);n=len(p);k=np.floor(p/self.h).astype(int);delta=p/self.h-k
        B=[basis(delta-i,self.h) for i in (-1,0,1,2)]
        v=np.zeros((n,3));I=np.eye(3);D=np.zeros((n,3,3)) if order else None
        S=np.zeros((n,3,3,3)) if order==2 else None
        for a in range(4):
            for b in range(4):
                for c in range(4):
                    off=np.array([a,b,c]);addr=k+off-1-self.lo
                    good=np.all((addr>=0)&(addr<self.box),axis=1);j=np.full(n,self.missing,np.int32)
                    j[good]=self.index[tuple(addr[good].T)]
                    if not np.any(self.m[j]):continue
                    m=self.m[j];vec=self.y[j]-m[:,None]*p
                    w=[B[off[i]][0][:,i] for i in range(3)];val=w[0]*w[1]*w[2];v+=val[:,None]*vec
                    if not order:continue
                    wp=[B[off[i]][1][:,i] for i in range(3)]
                    dw=np.column_stack([wp[i]*w[(i+1)%3]*w[(i+2)%3] for i in range(3)])
                    D+=vec[:,:,None]*dw[:,None,:]-(m*val)[:,None,None]*I
                    if order!=2:continue
                    dd=np.zeros((n,3,3))
                    for i in range(3):
                        j1=(i+1)%3;j2=(i+2)%3
                        dd[:,i,i]=B[off[i]][2][:,i]*w[j1]*w[j2]
                        dd[:,i,j1]=dd[:,j1,i]=wp[i]*wp[j1]*w[j2]
                    S+=vec[:,:,None,None]*dd[:,None,:,:]
                    S-=m[:,None,None,None]*(I[None,:,:,None]*dw[:,None,None,:]+I[None,:,None,:]*dw[:,None,:,None])
        return p+self.e*v,(I+self.e*D if order else None),(self.e*S if order==2 else None)
    def active_weights(self,p):
        # Positive controls and nonnegative cubic weights describe the affected support more robustly
        # than point displacement alone. A zero velocity at a point may still change its normal.
        pieces=[]
        for left in range(0,len(p),512):
            x=p[left:left+512];k=np.floor(x/self.h).astype(int);delta=x/self.h-k
            B=[basis(delta-i,self.h)[0] for i in (-1,0,1,2)];mass=np.zeros(len(x))
            for a in range(4):
                for b in range(4):
                    for c in range(4):
                        addr=k+np.array([a,b,c])-1-self.lo;ok=np.all((addr>=0)&(addr<self.box),axis=1)
                        if not np.any(ok):continue
                        j=self.index[tuple(addr[ok].T)]
                        mass[ok]+=self.m[j]*B[a][ok,0]*B[b][ok,1]*B[c][ok,2]
            pieces.append(mass)
        return np.concatenate(pieces)
    def carry(self,raw):
        p,J,K=self.jets(raw["x"],2)
        def mv(v):return np.einsum("nab,nb->na",J,v)
        def sym(v,w):return np.einsum("nabc,nb,nc->na",K,v,w)
        ss,uu=raw["Xs"],raw["Xu"]
        out=dict(x=p,Xs=mv(ss),Xu=mv(uu),Xss=mv(raw["Xss"])+sym(ss,ss),
                  Xsu=mv(raw["Xsu"])+sym(ss,uu),Xuu=mv(raw["Xuu"])+sym(uu,uu))
        n=np.cross(out["Xu"],out["Xs"]);area=var.length(n);n/=area[:,None]
        I=np.einsum("nik,njk->nij",np.stack([out["Xs"],out["Xu"]],axis=1),np.stack([out["Xs"],out["Xu"]],axis=1))
        II=np.empty_like(I);II[:,0,0]=var.dot(n,out["Xss"]);II[:,0,1]=II[:,1,0]=var.dot(n,out["Xsu"]);II[:,1,1]=var.dot(n,out["Xuu"])
        L=np.linalg.cholesky(I);B=np.linalg.solve(L,II);W=np.linalg.solve(L,B.transpose(0,2,1)).transpose(0,2,1)
        kval=np.linalg.eigvalsh((W+W.transpose(0,2,1))/2)
        out.update(normal=n,kvals=kval,kmax=np.max(abs(kval),axis=1),area=area)
        return out
    def transport(self,p,n):
        q=[];nn=[];jmin=np.inf
        for i in range(0,len(p),512):
            sl=slice(i,i+512);x,J,_=self.jets(p[sl],1);d=np.linalg.det(J)
            if np.min(d)<=0:raise ArithmeticError("Display ambient first derivative lost its verified orientation")
            jmin=min(jmin,float(np.min(d)));v=np.linalg.solve(J.transpose(0,2,1),n[sl,:,None])[:,:,0]
            nn.append(v/var.length(v)[:,None]);q.append(x)
        return np.vstack(q),np.vstack(nn),jmin

def records(path,**data):
    whole.exterior.atomic_npz(path,**data)
    return dict(name=path.name,sha256=hull.sha(path),bytes=path.stat().st_size)

def frame_and_graph(a):
    core=json.loads(a.core.read_bytes());gr=json.loads(a.graft.read_bytes())
    ctx.prec=152
    frame=whole.di.Frame({"hermite-spec":a.spec,"core-return":a.core,"cloud":a.cloud,"finite-archive":a.finite},core)
    jets=whole.TrueJets(frame)
    with np.load(a.finite,allow_pickle=False) as z:c=z["centers"]
    with np.load(a.regular,allow_pickle=False) as z:
        if str(z["finite_parent_sha256"])!=whole.exterior.ADDR["finite"]:raise ValueError("Unrelated entropy powers")
        q=z["squared_radii"]
    if gr["new_weight_regular_geometry"]["state_sha256"]!=whole.exterior.ADDR["regular"]:raise ValueError("Wrong analytic parent")
    whole.recovery.REPORT.clear();whole.recovery.REPORT.update(rejected_fast_batches=0,full_site_rescued_queries=0,
        nested_scalar_profile_calls=0,max_rescued_dual_residual=0.)
    graph=whole.wide.NewGraph(jets,whole.recovery.FullSiteSoft(c,q,float(Q(gr["whole_entropic_analytic_skin"]["tau"]))),.015,.11,0)
    return jets,graph

def curve_rows(a,graph,mp,L,out,report,save):
    angles=(np.arange(a.stations)+.5)*L/a.stations
    # The three additional actual rows complete the protected band in this sample.
    depth=.015+.095*np.linspace(0.,1.,a.layers+1)
    us=np.r_[-depth[::-1],[-.0075,0.,.0075],depth]
    s,u=np.meshgrid(angles,us,indexing="ij");s=s.ravel();u=u.ravel()
    batches=[];oldpeak=0.;maxzero=0.;block=576
    for start in range(0,len(s),block):
        finish=min(start+block,len(s));path=out/("true_changed_shoulder_%05d.npz"%start)
        chunk=[]
        for i in range(start,finish,96):
            sl=slice(i,min(i+96,finish));raw=graph.shape(s[sl],u[sl]);row=mp.carry(raw)
            row.update(x_before=raw["x"],normal_before=raw["normal"],k_before=raw["kmax"],zero=raw["fullzero"],s=s[sl],u=u[sl])
            chunk.append(row)
        piece={k:np.concatenate([r[k] for r in chunk]) for k in chunk[0]}
        oldpeak=max(oldpeak,float(piece["k_before"].max()));maxzero=max(maxzero,float(piece["zero"].max()))
        info=records(path,**piece,changed_sha=np.array(EXACT["changed"]),design_sha=np.array(EXACT["design"]))
        report["new_shoulder_blocks"].append(info);batches.append(piece);save()
    data={k:np.concatenate([z[k] for z in batches]) for k in batches[0]};data.update(s=s,u=u)
    return data,dict(new_angular_stations=len(angles),transverse_rows=len(us),full_ruled_and_grafted_samples=len(s),
        actual_world_before_peak=oldpeak,new_peak=float(data["kmax"].max()),maximum_original_column_residual=maxzero)

def rank_peaks(data,L,number=12):
    s,u=data["s"],data["u"];rows=[]
    for i in np.argsort(-data["kmax"]):
        if not all(((abs((s[i]-s[j]+L/2)%L-L/2)/.09)**2+((u[i]-u[j])/.009)**2)>1 for j in rows):continue
        rows.append(int(i))
        if len(rows)==number:break
    return [dict(index=i,s=float(s[i]),u=float(u[i]),before=float(data["k_before"][i]),
        new_principal=data["kvals"][i].tolist(),new_max=float(data["kmax"][i])) for i in rows]

def pair_bank(P,N,before,Nbefore,region,weight,rho):
    """All indexed node pairs in the KD radius; the bounded reports keep different physical clusters."""
    tree=cKDTree(P);changed=weight>0.;moved=var.length(P-before)>1e-11
    damage=2*rho;radius=2.2*rho;heaps={};counts={};under={};total=0;small=0;coincident=0
    def retain(name,value,i,j,ci,cj,d):
        # One best directed candidate per source and category, then cluster at both endpoints.
        heaps.setdefault(name,[]).append((float(value),int(i),int(j),float(ci),float(cj),float(d)))
    for i,xx in enumerate(P):
        js=np.asarray(tree.query_ball_point(xx,radius),int);js=js[js!=i]
        if not len(js):continue
        d=P[js]-xx;l=var.length(d);small+=int(np.sum((l>0)&(l<=1e-8)));coincident+=int(np.sum(l==0));keep=l>0
        js=js[keep];d=d[keep];l=l[keep]
        if not len(js):continue
        nproj=var.dot(N[i],d)/l;other=var.dot(N[js],d)/l;c1=abs(nproj);c2=abs(other)
        total+=len(js)
        # Approximately doubly normal unordered pairs; signed positions and true distances are retained.
        near=(np.minimum(c1,c2)>=.92)&(js>i)
        for num in range(3):
            mask=near&(changed[i].astype(int)+changed[js].astype(int)==num)
            name="near_double_"+str(num)+"_active";counts[name]=counts.get(name,0)+int(np.sum(mask))
            under[name]=under.get(name,0)+int(np.sum(mask&(l<damage)))
            if np.any(mask):
                idx=np.flatnonzero(mask);k=idx[np.argmin(l[idx])]
                retain(name,l[k]/2,i,js[k],nproj[k],other[k],l[k])
        # A smaller one-sided Federer quotient may occur without stationarity. Do not call it a bottleneck.
        r=np.divide(l,2*c1,out=np.full_like(l,np.inf),where=c1>0)
        for num in range(3):
            group=changed[i].astype(int)+changed[js].astype(int)==num
            for prefix,inci in (("ordered_all_",c1>0),("ordered_incidence_",c1>=.35)):
                mask=group&inci;name=prefix+str(num)+"_active";counts[name]=counts.get(name,0)+int(np.sum(mask))
                under[name]=under.get(name,0)+int(np.sum(mask&(r<rho)))
                if np.any(mask):
                    idx=np.flatnonzero(mask);k=idx[np.argmin(r[idx])]
                    if np.isfinite(r[k]):retain(name,r[k],i,js[k],nproj[k],other[k],l[k])
    rows={}
    def previous(i,j):
        d=before[j]-before[i];length=float(np.linalg.norm(d));q=abs(float(Nbefore[i]@d))
        return dict(previous_distance=length,previous_directed_quotient=length*length/(2*q) if q else None)
    for name,choices in heaps.items():
        chosen=[]
        for val,i,j,c1,c2,l in sorted(choices):
            if any(min(np.linalg.norm(P[i]-P[u])+np.linalg.norm(P[j]-P[v]),
                       np.linalg.norm(P[i]-P[v])+np.linalg.norm(P[j]-P[u]))<.032 for _,u,v,*_ in chosen):continue
            chosen.append((val,i,j,c1,c2,l))
            if len(chosen)==8:break
        rows[name]=[dict(value=z,i=i,j=j,source_region=int(region[i]),target_region=int(region[j]),
                         source_normal_cos=c1,target_normal_cos=c2,length=l,**previous(i,j)) for z,i,j,c1,c2,l in chosen]
    return dict(search_radius=radius,coincident_excluded_directed=coincident,nonzero_tiny_pairs_included_directed=small,directed_noncoincident_pairs_in_radius=total,
        positive_control_support_nodes=int(np.sum(changed)),display_position_changed_nodes=int(np.sum(moved)),
        display_normal_changed_nodes=int(np.sum(var.length(N-Nbefore)>1e-10)),counts=counts,below_reach_target=under,diverse_rows=rows,
        interpretation="All nonzero indexed distances in the stated search radius are included in the ordered_all readings; a finite quotient below the target necessarily lies inside twice that target. Absolute incidence .92 at both endpoints is a distinct stationarity proposal. The additional ordered_incidence table uses source incidence at least .35. Active counts refer to positive cubic controls, independent of displayed point displacement. Continuous contact equations remain open."),moved

def rim_modes(G,H,labels,period,phase,active=None,gradient=True):
    # Each protected rim is sampled on its own uniformly spaced true arclength grid.
    # The baseline H is restored. Only these distinct nonconstant Dirichlet loads need solves.
    sides=(-1,1);ks=range(1,5);num=4*len(ks)
    trace=np.zeros((len(H),num));columns=[];signs=[];spacing=[]
    for side in sides:
        ids=np.flatnonzero(G.tags==side)
        theta=2*np.pi*(labels[ids]%period)/period
        ordered=np.sort(theta);steps=np.diff(np.r_[ordered,ordered[0]+2*np.pi])
        spacing.append(float(np.max(abs(steps-2*np.pi/len(ids)))))
        for k in ks:
            j=2*len(columns)
            trace[ids,j]=np.cos(k*theta);trace[ids,j+1]=np.sin(k*theta)
            columns.append((side,k));signs.append(-side)
    if max(spacing)>1e-10:raise ValueError("The whole protected rims no longer have the returned genuine uniform stations")
    U=trace.copy();U[G.free]=G.solve(-(G.K@trace)[G.free])
    KU=G.K@U;KH=G.K@H;A=float(H@KH)
    energies=np.sum(U*KU,axis=0).reshape((-1,2)).sum(axis=1)
    if A<=0 or np.min(energies)<=0:raise ArithmeticError("Unresolved physical harmonic energies")
    b=(trace.T@KH).reshape((-1,2));size=np.linalg.norm(b,axis=1)
    phase_factor=np.array([2*np.sin(min(np.pi*abs(k)*phase,np.pi/2)) for side,k in columns])
    eta=phase_factor*size/np.sqrt(A*energies)
    rows=[dict(side=side,k=k,flux_cos=float(signs[j]*b[j,0]),flux_sin=float(signs[j]*b[j,1]),
               harmonic_energy=float(energies[j]),phase_factor=float(phase_factor[j]),
               finite_log_distortion_lower=float(np.log1p(eta[j])),
               relative_gram_lower_at_exact_initial=float(np.tanh(np.log1p(eta[j]))),
               shared_unspecified_reference_epsilon_lower=float(eta[j]/(2+eta[j]))) for j,(side,k) in enumerate(columns)]
    if active is None:
        active=[]
        for side in sides:
            ids=[j for j,(s,k) in enumerate(columns) if s==side]
            j=max(ids,key=lambda i:eta[i])
            if eta[j]>1e-5:active.append(j)
    def stiffness_force(ga,gb):
        ua=var.dot(ga[:,None,:],G.grad);ub=var.dot(gb[:,None,:],G.grad)
        force=var.dot(ga,gb)[:,None,None]*G.grad-ua[:,:,None]*gb[:,None,:]-ub[:,:,None]*ga[:,None,:]
        return G.scatter(G.area[:,None,None]*force)
    if gradient:
        gH=G.gradient(H);F_A=stiffness_force(gH,gH)
    penalties=[]
    for j in active:
        fac=phase_factor[j]**2;energy=energies[j]
        value=float(.5*eta[j]**2);F=None
        if gradient:
            gc=G.gradient(U[:,2*j]);gs=G.gradient(U[:,2*j+1])
            F_b=stiffness_force(gH,b[j,0]*gc+b[j,1]*gs)
            F_E=stiffness_force(gc,gc)+stiffness_force(gs,gs)
            F=fac*F_b/(A*energy)-value*(F_A/A+F_E/energy)
        penalties.append((value,F))
    info=dict(capacity=A,restored_free_residual=float(np.max(abs(KH[G.free]))),
        new_harmonic_rhs=num,maximum_mode_weak_residual=float(np.max(abs(KU[G.free]))),
        maximum_harmonic_flux_vs_boundary_bilinear_difference=float(np.max(abs((U.T@KH).reshape((-1,2))-b))),
        true_rim_grid_maximum_angular_increment_error=spacing,
        requested_phase_fraction=float(phase),mode_rows=rows,active_columns=active,
        finite_rim_penalties=[float(p[0]) for p in penalties],
        interpretation="Marked finite-element values of the continuum response test on the physical P1 mesh. No continuum error enclosure or common-g certificate.")
    return info,penalties,U

def regular_changed_fans(H,f,t):
    # Algebraic link test on the authenticated connected annulus with fixed oriented boundary.
    count=np.zeros(len(H),int);ties=0
    for j in range(3):
        v=f[:,j];a=H[f[:,(j+1)%3]]-H[v];b=H[f[:,(j+2)%3]]-H[v]
        np.add.at(count,v,(a*b<0).astype(int));ties+=int(np.sum((a==0)&(t[v]==0)))
    free=t==0
    return bool(ties==0 and np.all(count[free]==2) and np.all((H[free]>0)&(H[free]<1)))

def selected_exterior_jets(mp,soft,P,N,ids):
    # The supplied points are the archived exterior nodes, already projected in the parent.
    # This material read evaluates local level-set derivatives only; it never projects again.
    part=[];maxres=0.;cos=1.
    for idx in np.array_split(ids,max(1,int(np.ceil(len(ids)/96)))):
        x=P[idx];normal=N[idx];h,g,H,_=soft(x,x+.24*normal)
        size=var.length(g);ng=g/size[:,None]
        cos=min(cos,float(np.min(var.dot(normal,ng))));maxres=max(maxres,float(np.max(abs(h))))
        a=np.eye(3)[np.argmin(abs(ng),axis=1)];t=np.cross(ng,a);t/=var.length(t)[:,None];u=np.cross(t,ng)
        def q(v,w):return -np.einsum("na,nab,nb->n",v,H,w)[:,None]/size[:,None]*ng
        raw=dict(x=x,Xs=t,Xu=u,Xss=q(t,t),Xsu=q(t,u),Xuu=q(u,u))
        d=mp.carry(raw);d.update(node=idx,x_before=x,normal_before=ng,level_residual=h)
        part.append(d)
    data={k:np.concatenate([z[k] for z in part]) for k in part[0]}
    return data,maxres,cos

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ("joint","whole","changed","design","mesh","core","spec","cloud","finite","regular","graft","output"):
        ap.add_argument("--"+k,required=True,type=Path)
    ap.add_argument("--stations",type=int,default=192);ap.add_argument("--layers",type=int,default=24)
    a=ap.parse_args();out=a.output;out.mkdir(parents=True,exist_ok=True)
    if a.stations not in (96,144,192,256) or not 16<=a.layers<=40:raise ValueError("Unsupported changed shoulder resolution")
    for k,want in {**EXACT,**{k:whole.exterior.ADDR[k] for k in ("core","spec","cloud","finite","regular","graft")}}.items():
        if hull.sha(getattr(a,k))!=want:raise ValueError("Wrong changed physical state component: "+k)
    parent,initial=[json.loads(p.read_bytes()) for p in (a.joint,a.whole)]
    if parent["source_sha256"]!=hull.sha(old.__file__) or initial["source_sha256"]!=hull.sha(whole.__file__):
        raise ValueError("Source no longer denotes the observed shared geometry")
    if parent["actual_input_sha256"]["parent"]!=EXACT["whole"] or initial["whole_mesh"]["sha256"]!=EXACT["mesh"]:
        raise ValueError("Disconnected parent full complement")
    trial,=[v for v in parent["trials"] if v.get("improved_sha256")==EXACT["changed"]]
    line,=[v for v in parent["scales"] if v.get("design_sha256")==EXACT["design"]]
    e=Q(trial["step"])
    if e!=Q(17407871,8589934592) or Q(line["true_geometry"]["exact_step_cap"])!=e:
        raise ValueError("State and actual ambient step disagree")
    cloud=hull.TrueCloud(a.cloud);mp=ActualMap(a.design,cloud,e);L=float(cloud.L);phase=float(PHASE/cloud.L)
    with np.load(a.mesh,allow_pickle=False) as z:
        P0,N0,f0,t0,labels=[z[k] for k in ("p","normal","f","tags","rim_material_s")]
    with np.load(a.changed,allow_pickle=False) as z:
        P,f,t,H=[z[k] for k in ("p","f","tags","H")]
        if Q(str(z["source_step"]))!=e or not np.array_equal(f0,f) or not np.array_equal(t0,t):
            raise ValueError("Changed positions live on a different marked triangulation")
    start=time.perf_counter_ns();report=dict(source_sha256=hull.sha(Path(__file__)),inputs=EXACT,original_state_harmonic_solves=0,
        changed_state_original_harmonic_solves=0,new_shoulder_blocks=[],new_exterior_blocks=[],
        angles=a.stations,transverse_intervals_per_shoulder=a.layers)
    def save():
        report["science_ns"]=time.perf_counter_ns()-start
        tmp=out/"return.tmp";tmp.write_text(json.dumps(report,separators=(",",":"),allow_nan=False)+"\n");tmp.replace(out/"return.json")
    save()
    try:
        new,n,jmin=mp.transport(P0,N0);err=float(var.length(new-P).max())
        if err>5e-12 or not np.array_equal(P[t!=0],P0[t!=0]):raise ArithmeticError("Complete changed position/restricted rim reproduction failed")
        report["complete_original_to_new_xyz"]=dict(nodes=len(P),maximum_display_distance=err,minimum_sampled_ambient_determinant=jmin,
                  maximum_changed_protected_rim_displacement=float(var.length(P[t!=0]-P0[t!=0]).max()))
        G=var.Geometry(P,f,t);g=G.gradient(H);q=var.dot(g,g)
        # This checks the new stored H without solving for H. As required by the peak lower bound, recheck all changed PL nodal fans.
        if np.min(q)<=0 or np.max(abs((G.K@H)[G.free]))>1e-7:raise ArithmeticError("Invalid saved changed harmonic solution")
        single=regular_changed_fans(H,f,t)
        scan,hstate=var.flux_sweep(H,f,q,G.area,phase,single)
        report["changed_all_height_phase_and_variance"]=scan
        report["changed_all_height_state"]=records(out/"joint_changed_full_height_moments.npz",**hstate)
        vv,(profile,adj,FJ)=var.profile(G,H,12,4,True)
        if abs(vv["finite_energy"]-trial["new_finite_profile"]["finite_energy"])>2e-9:raise ArithmeticError("Actual nonlinear change was not reproduced")
        velocity=(P-P0)/float(e)
        report["existing_change_energy_derivative_at_new_endpoint"]=float(np.sum(velocity*FJ))
        report["new_objective"]=vv
        report["new_force_state"]=records(out/"joint_changed_complete_material_force.npz",force=FJ,adjoint=adj,profile=profile,
                   held_state=np.array(EXACT["changed"]),force_shape=np.array(FJ.shape),source_step=np.array(str(e)))
        save()
        ri,pen,U=rim_modes(G,H,labels,L,phase,gradient=True)
        ri["endpoint_derivatives_in_the_previous_exact_ambient_family"]=[float(np.sum(w*velocity)) for val,w in pen]
        report["marked_rim_loads"]=ri
        rimforces=np.stack([w for val,w in pen]) if pen else np.empty((0,len(P),3))
        report["new_rim_field_state"]=records(out/"joint_changed_rim_solutions_and_forces.npz",
            U=U,columns=np.asarray(ri["active_columns"],int),force=rimforces,period=np.array(L),phase=np.array(phase),
            geometry_sha=np.array(EXACT["changed"]))
        save()
        jets,graph=frame_and_graph(a)
        if abs(jets.L-L)>1e-13:raise ValueError("Different true period in the recovered frame")
        data,rgeom=curve_rows(a,graph,mp,L,out,report,save)
        peaks=rank_peaks(data,L)
        report["changed_whole_ribbon_samples"]=dict(**rgeom,hotspots=peaks,actual_true_frame_halfwidth=jets.maxrad,
                maximum_frame_orthogonality_error=jets.maxgram,full_site_recovery=dict(whole.recovery.REPORT))
        save()
        nextt=int(initial["physical_mesh"]["unchanged_exterior_vertices"])
        high=[];er=0.;ag=1.;normal_before_gap=0.;normal_after_gap=0.
        original_outer_normal=N0[:nextt].copy()
        for first in range(0,nextt,1024):
            ids=np.arange(first,min(first+1024,nextt))
            patch,res,cos=selected_exterior_jets(mp,graph.S,P0,N0,ids);er=max(er,res);ag=min(ag,cos)
            if np.max(var.length(patch["x"]-P[ids]))>5e-12 or cos<=0:raise ArithmeticError("Changed exterior patch mismatch")
            normal_before_gap=max(normal_before_gap,float(var.length(N0[ids]-patch["normal_before"]).max()))
            normal_after_gap=max(normal_after_gap,float(var.length(n[ids]-patch["normal"]).max()))
            original_outer_normal[ids]=patch["normal_before"];n[ids]=patch["normal"]
            fname=out/("true_changed_exterior_%05d.npz"%first)
            report["new_exterior_blocks"].append(records(fname,**patch,changed_sha=np.array(EXACT["changed"])))
            high.extend((float(patch["kmax"][k]),int(patch["node"][k])) for k in range(len(ids)));save()
        diverse=[]
        for v,i in sorted(high,reverse=True):
            if all(np.linalg.norm(P[i]-P[j])>=.045 for _,j in diverse):
                diverse.append((v,i))
                if len(diverse)==12:break
        report["changed_exterior_at_saved_analytic_sites"]=dict(known_physical_nodes=nextt,maximum_abs_original_entropy_level=er,
            minimum_stored_vs_full_analytic_normal_dot=ag,maximum_archived_vs_recomputed_normal_distance=normal_before_gap,
            maximum_transported_archived_vs_recomputed_new_normal_distance=normal_after_gap,largest_diverse=[dict(kmax=v,index=i) for v,i in diverse],
            scope="No original vertex projection or harmonic solve. Hessians at returned numerical entropy points produce finite analytic-level readings.")
        save()
        region=np.r_[np.zeros(nextt,int),np.where(abs(data["u"])<=.015,2,np.sign(data["u"]).astype(int))]
        xx=np.vstack((P[:nextt],data["x"]));nn=np.vstack((n[:nextt],data["normal"]))
        x0=np.vstack((P0[:nextt],data["x_before"]));nb=np.vstack((original_outer_normal,data["normal_before"]))
        weight=mp.active_weights(x0);pairs,moved=pair_bank(xx,nn,x0,nb,region,weight,float(DSTAR)/10)
        report["changed_all_domain_short_pairs"]=pairs
        report["full_pair_addresses"]=records(out/"joint_changed_short_chord_search_nodes.npz",p=xx,n=nn,p0=x0,n0=nb,
                region=region,moved=moved,ambient_active_weight=weight,exterior_count=np.array(nextt),ribbon_s=data["s"],ribbon_u=data["u"],
                joint_changed_sha=np.array(EXACT["changed"]))
        report["status"]="complete first new full-complement force, marked rim modes, changed shoulder and exterior jets, and sampled short pairs"
        report["scope"]="Analytic formulas at the new actual addresses; the numerical outer roots, finite curvature and incidence samples, P1 harmonic energies and forces do not bound the true all-surface reach or supply an exact common metric."
        save();print("CHANGED_WHOLE_RETURN "+json.dumps(report,separators=(",",":")),flush=True)
    except Exception as exc:
        report["status"]="partial";report["error"]=repr(exc);save();raise

if __name__=="__main__":
    main()
