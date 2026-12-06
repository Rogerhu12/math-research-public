"""One complete physical bridge from the verified saddle disk to the new horizontal lid.

The outer field is the true reversed quarter roll, continued into a vertical
neck. Both endpoint two-jets are exact. All three unknown radial metric entries,
curvature, eighteen true ball orders, a real axial inner-ball path, initial
inner-ball diameter, and the new radial length are fitted together.
A finite angular solve is a coarse physical seed, never an exact-band existence
claim or a substitute for subsequent refinement with one frozen metric.
"""
import argparse,functools,hashlib,json,math,time
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial import cKDTree,ConvexHull,QhullError
import r940_solve_a_complete_nonanalytic_Enneper_cap_to_a_true_vertical_circular_waist as base

GL,GW=np.polynomial.legendre.leggauss(32)

def turn(s,rs,tau):
    s=np.asarray(s,dtype=float);end=np.pi*rs/2+tau
    v=np.clip(s/tau,0,1);w=np.clip((end-s)/tau,0,1)
    first=tau/rs*(v**3-v**4/2)
    last=np.pi/2-tau/rs*(w**3-w**4/2)
    angle=np.where(s<tau,first,np.where(s>end-tau,last,(s-tau/2)/rs))
    rate=np.where(s<tau,(3*v*v-2*v**3)/rs,
                  np.where(s>end-tau,(3*w*w-2*w**3)/rs,1/rs))
    return angle,rate

def quarter(s,rs,tau):
    s=np.asarray(s,dtype=float);end=np.pi*rs/2+tau
    ss=np.clip(s,0,end);ww=np.zeros_like(ss);depth=ww.copy()
    for lo,hi in ((0.,tau),(tau,end-tau),(end-tau,end)):
        length=np.clip(ss-lo,0,hi-lo)
        nodes=lo+length[...,None]*(GL+1)/2
        angle,_=turn(nodes,rs,tau)
        ww+=length*np.sum(GW*np.cos(angle),axis=-1)/2
        depth+=length*np.sum(GW*np.sin(angle),axis=-1)/2
    angle,rate=turn(ss,rs,tau)
    return ww,depth,angle,rate

@functools.lru_cache(maxsize=16)
def outer_profile(parameters,x_values):
    a,rs,tau,speed=parameters;x=np.asarray(x_values)
    ell=speed*(1-x);end=np.pi*rs/2+tau
    w,depth,angle,rate=quarter(ell,rs,tau)
    g=float(quarter(np.array([end]),rs,tau)[0][0])
    past=ell>end
    depth=np.where(past,g+ell-end,depth)
    angle=np.where(past,np.pi/2,angle);rate=np.where(past,0.,rate)
    R=a-w
    return R,depth,speed*np.cos(angle),-speed*np.sin(angle),speed*speed*rate*np.sin(angle),speed*speed*rate*np.cos(angle)

def actual_horizontal_end(x,u,alpha,cfg,phase_derivative=False):
    lo=cfg["lower"]
    R,Z,Rx,Zx,Rxx,Zxx=outer_profile((lo["hole"],lo["roll"],lo["ramp"],cfg["waist_seam_speed"]),tuple(x))
    t=u+alpha+(np.pi/2 if phase_derivative else 0.)
    er=np.column_stack((np.cos(t),np.sin(t),np.zeros_like(t)))
    eu=np.column_stack((-np.sin(t),np.cos(t),np.zeros_like(t)))
    out=[R[:,None,None]*er[None],Rx[:,None,None]*er[None],R[:,None,None]*eu[None],
         Rxx[:,None,None]*er[None],Rx[:,None,None]*eu[None],-R[:,None,None]*er[None]]
    if not phase_derivative:
        out[0][:,:,2]+=Z[:,None];out[1][:,:,2]+=Zx[:,None];out[3][:,:,2]+=Zxx[:,None]
    return out

base.waist=actual_horizontal_end

def meridians(lo,n):
    rs,tau,e=lo["roll"],lo["ramp"],lo["cylinder"]
    end=np.pi*rs/2+tau
    s=np.unique(np.r_[np.linspace(0,end,n+1),np.linspace(0,tau,9),end-np.linspace(0,tau,9)])
    w,d,ang,kap=quarter(s,rs,tau);g=float(w[-1])
    if abs(g-d[-1])>2e-13:raise AssertionError("Actual symmetric quarter integrals disagree")
    z=-d
    W=np.r_[w,np.full(9,g),w[::-1]]
    Z=np.r_[z,-g-np.linspace(0,e,9),-2*g-e-z[::-1]]
    A=np.r_[ang,np.full(9,np.pi/2),np.pi-ang[::-1]]
    tables={}
    for j in (-1,0,1):
        shift=j*lo["target_reach"]
        rlo=lo["top_radius"]+W+shift*np.sin(A)
        rhi=rlo+lo["eccentricity"]
        zz=Z+shift*np.cos(A)
        tables[j]=np.column_stack((np.r_[rlo,lo["hole"],0.],
             np.r_[rhi,lo["top_radius"]+lo["eccentricity"],lo["top_radius"]+lo["eccentricity"]],
             np.r_[zz,shift,-2*g-e-shift]))
    return tables,g

def static_near(P,table):
    rho=np.linalg.norm(P[:,:2],axis=1);dist=np.empty(len(P));ids=np.empty(len(P),dtype=int)
    grad=np.empty_like(P);branch=np.empty(len(P),dtype=int)
    for start in range(0,len(P),512):
        sl=slice(start,min(start+512,len(P)));rr=rho[sl,None]
        clipped=np.minimum(np.maximum(rr,table[None,:,0]),table[None,:,1])
        dr=rr-clipped;dz=P[sl,2,None]-table[None,:,2]
        ds=dr*dr+dz*dz;j=np.argmin(ds,axis=1);ar=np.arange(len(j))
        d=np.sqrt(ds[ar,j]);safe=np.maximum(d,1e-100)
        dist[sl]=d;ids[sl]=j
        grad[sl,:2]=(dr[ar,j]/safe/np.maximum(rho[sl],1e-100))[:,None]*P[sl,:2]
        grad[sl,2]=dz[ar,j]/safe
        branch[sl]=np.sign(dr[ar,j]).astype(int)
    return dist,ids,grad,branch

def hard_disk(cfg):
    p=np.r_[0.,cfg["rho"]*np.linspace(0,1,cfg["hard_radii"]+1)[1:]]
    u=2*np.pi*(np.arange(cfg["hard_angles"])+.173)/cfg["hard_angles"]
    P,U=np.meshgrid(p,u,indexing="ij");z=P*np.exp(1j*U)
    h=cfg["C"]*(z-np.conj(z)**3/3)
    X=np.stack((h.real,h.imag,cfg["C"]*(z*z).real),axis=-1).reshape(-1,3)
    N=np.stack((-2*z.real,2*z.imag,1-P*P),axis=-1)/(1+P*P)[...,None]
    Q=np.asarray(cfg["Q"]);X=X@Q.T+np.asarray(cfg["center"]);N=N.reshape(-1,3)@Q.T
    return X,N

def farthest(P,Q):
    dist=np.empty(len(P));ids=np.empty(len(P),dtype=int);grad=np.empty_like(P)
    for a in range(0,len(P),512):
        sl=slice(a,min(a+512,len(P)));d2=np.sum(P[sl]*P[sl],axis=1)[:,None]+np.sum(Q*Q,axis=1)[None]-2*P[sl]@Q.T
        j=np.argmax(d2,axis=1);D=P[sl]-Q[j];d=np.linalg.norm(D,axis=1)
        dist[sl]=d;ids[sl]=j;grad[sl]=D/np.maximum(d,1e-100)[:,None]
    return dist,ids,grad

def static_far_bound(P,lo):
    c=lo["eccentricity"];rs=lo["roll"];tau=lo["ramp"];e=lo["cylinder"]
    displaced=P[:,:2]-np.array([0.,c])
    n0=np.linalg.norm(P[:,:2],axis=1);n1=np.linalg.norm(displaced,axis=1)
    pick=n1>n0;hh=np.where(pick,n1,n0);vec=np.where(pick[:,None],displaced,P[:,:2])
    radial=lo["top_radius"]+tau+lo["smoothing"]+hh
    b0=P[:,2]+rs;b1=P[:,2]+rs+e+2*tau
    down=np.abs(b1)>np.abs(b0);zz=np.where(down,b1,b0)
    nn=np.hypot(radial,zz)
    grad=np.column_stack((radial[:,None]*vec/np.maximum(hh*nn,1e-100)[:,None],zz/np.maximum(nn,1e-100)))
    # Bound to the entire lower inward parallel body, then add the two inner radii.
    value=rs+lo["target_reach"]+nn
    return value,grad,pick.astype(int)+2*down.astype(int)

class Model(base.Model):
    def __init__(self,cfg,x,u,weights,qw):
        super().__init__(cfg,"enneper-to-horizontal-characteristic-mouth",x,u,weights)
        self.qweight=np.repeat(qw/self.na,self.na)
        self.tables,self.g=meridians(cfg["lower"],cfg["lower_meridians"])
        self.r=cfg["target_reach"]
        hx,hn=hard_disk(cfg);self.hard={j:hx+j*self.r*hn for j in (-1,0,1)}
        self.hard_trees={j:cKDTree(v) for j,v in self.hard.items()}
        try:self.hard_far=self.hard[-1][ConvexHull(self.hard[-1]).vertices]
        except QhullError:self.hard_far=self.hard[-1]
        self.orders=((1,0,1),(-1,0,1),(0,1,1),(0,-1,1),(1,-1,2),(-1,1,2))

    def evaluate(self,z):
        d=super().evaluate(z)
        if d.get("new_physical_constraints"):return d
        X,N=d["j"][0],d["N"];r=self.r
        centers={i:X+i*r*N for i in (-1,0,1)}
        trees={i:cKDTree(p) for i,p in centers.items()}
        items=[]
        for category in ("lower","upper","self"):
            for i,j,k in self.orders:
                if category=="lower":
                    distance,idx,grad,branch=static_near(centers[i],self.tables[j])
                else:
                    target=self.hard[j] if category=="upper" else centers[j]
                    tree=self.hard_trees[j] if category=="upper" else trees[j]
                    distance,idx=tree.query(centers[i],k=1)
                    grad=(centers[i]-target[idx])/np.maximum(distance,1e-100)[:,None];branch=np.zeros(len(X),dtype=int)
                items.append(dict(category=category,shift=i*r,other=j*r,indices=idx,branch=branch,
                                  gradient=grad,gap=distance-k*r))
        axis=centers[1];axis_z=np.clip(axis[:,2],-2*self.g-cfg_value(self.cfg,"lower","cylinder")+r,self.cfg["center"][2]-r)
        av=axis-np.column_stack((np.zeros(len(X)),np.zeros(len(X)),axis_z));ad=np.linalg.norm(av,axis=1)
        items.append(dict(category="axis",shift=r,other=0.,indices=np.zeros(len(X),dtype=int),
                          branch=(axis[:,2]!=axis_z).astype(int),gradient=av/np.maximum(ad,1e-100)[:,None],gap=ad-2*r))
        inside=centers[-1];diam=[]
        value,grad,branch=static_far_bound(inside,self.cfg["lower"])
        diam.append(dict(kind="lower_enclosure",gap=value-self.cfg["diameter_ceiling"],gradient=grad,indices=np.zeros(len(X),dtype=int),branch=branch))
        value,idx,grad=farthest(inside,self.hard_far)
        diam.append(dict(kind="upper",gap=value+2*r-self.cfg["diameter_ceiling"],gradient=grad,indices=idx,branch=np.zeros(len(X),dtype=int)))
        try:vertices=ConvexHull(inside).vertices
        except QhullError:vertices=np.arange(len(inside))
        value,ix,grad=farthest(inside,inside[vertices]);idx=vertices[ix]
        diam.append(dict(kind="self",gap=value+2*r-self.cfg["diameter_ceiling"],gradient=grad,indices=idx,branch=np.zeros(len(X),dtype=int)))
        speed=np.sqrt(np.maximum(d["me"]-d["mf"]**2/d["mg"],1e-100))
        length=float(np.dot(self.qweight,speed));ld=max(0.,self.cfg["required_radial_length"]-length)
        chunks=[self.cfg["ball_weight"]*self.weight*np.maximum(0,-v["gap"])/r for v in items]
        chunks += [self.cfg["diameter_weight"]*self.weight*np.maximum(0,v["gap"])/r for v in diam]
        d["base_residual"]=d["res"];d["res"]=np.r_[d["res"],*chunks,self.cfg["length_weight"]*ld]
        d.update(new_physical_constraints=True,balls=items,diameters=diam,radial_speed=speed,length=length,length_gap=ld)
        d["report"].update(weighted_cost=float(np.dot(d["res"],d["res"])/2),true_gauss_radial_length=length,length_deficit=ld,
            lower_ball_gaps=[float(v["gap"].min()) for v in items if v["category"]=="lower"],
            upper_ball_gaps=[float(v["gap"].min()) for v in items if v["category"]=="upper"],
            self_ball_gaps=[float(v["gap"].min()) for v in items if v["category"]=="self"],
            axis_inner_path_gap=float(items[-1]["gap"].min()),diameter_excesses=[float(max(0.,v["gap"].max())) for v in diam])
        return d

    def center_derivative(self,d,gradient,shift,indices=None):
        ii=np.arange(self.rows) if indices is None else indices
        U,V,N=d["j"][1][ii],d["j"][2][ii],d["N"][ii]
        nd=(gradient-N*np.einsum("ni,ni->n",gradient,N)[:,None])/d["area"][ii,None]
        ux=np.cross(V,nd);uv=np.cross(nd,U)
        cols=[gradient[:,c,None]*self.B[0][ii]+shift*(ux[:,c,None]*self.B[1][ii]+uv[:,c,None]*self.B[2][ii]) for c in range(3)]
        cross=np.cross(d["phase"][1][ii],V)+np.cross(U,d["phase"][2][ii])
        dn=(cross-N*np.einsum("ni,ni->n",cross,N)[:,None])/d["area"][ii,None]
        phase=np.einsum("ni,ni->n",gradient,d["phase"][0][ii]+shift*dn)
        return np.column_stack((*cols,phase))

    def length_derivative(self,d):
        U,V=d["j"][1:3];f=d["mf"]/d["mg"];T=U-f[:,None]*V
        weight=self.qweight/d["radial_speed"]
        cols=[(weight*T[:,c])@(self.B[1]-f[:,None]*self.B[2]) for c in range(3)]
        phase=np.sum(weight*np.einsum("ni,ni->n",T,d["phase"][1]-f[:,None]*d["phase"][2]))
        return np.r_[*cols,phase]

    def jac(self,z):
        old=super().jac(z);d=self.evaluate(z);blocks=[]
        for v in d["balls"]:
            block=self.center_derivative(d,v["gradient"],v["shift"])
            if v["category"]=="self":block-=self.center_derivative(d,v["gradient"],v["other"],v["indices"])
            factor=-self.cfg["ball_weight"]*self.weight*(v["gap"]<0)/self.r
            blocks.append(factor[:,None]*block)
        for v in d["diameters"]:
            block=self.center_derivative(d,v["gradient"],-self.r)
            if v["kind"]=="self":block-=self.center_derivative(d,v["gradient"],-self.r,v["indices"])
            factor=self.cfg["diameter_weight"]*self.weight*(v["gap"]>0)/self.r
            blocks.append(factor[:,None]*block)
        blocks.append((-self.cfg["length_weight"]*self.length_derivative(d) if d["length_gap"]>0 else np.zeros(len(z)))[None])
        return np.vstack((old,*blocks))

    def save(self,z,path):
        super().save(z,path);data=dict(np.load(path));d=self.evaluate(z)
        data.update(radial_gauss_weights=self.qweight.reshape(self.nr,self.na).sum(axis=1),
                    actual_ball_gaps=np.array([v["gap"] for v in d["balls"]]),
                    actual_diameter_excess=np.array([v["gap"] for v in d["diameters"]]),
                    lower_true_quarter_increment=self.g,
                    horizontal_endpoint_two_jets=np.array(actual_horizontal_end(np.array([1.]),self.u,z[-1],self.cfg))[:,0],
                    lower_signed_radial_interval_tables=np.array([self.tables[j] for j in (-1,0,1)]),
                    ball_nearest_indices=np.array([v["indices"] for v in d["balls"]]),
                    ball_source_sign=np.array([v["shift"]/self.r for v in d["balls"]]),
                    ball_target_sign=np.array([v["other"]/self.r for v in d["balls"]]),
                    ball_category=np.array([v["category"] for v in d["balls"]]),
                    diameter_farthest_indices=np.array([v["indices"] for v in d["diameters"]]))
        np.savez_compressed(path,**data)

def cfg_value(cfg,*keys):
    for key in keys:cfg=cfg[key]
    return cfg

def layout(panels,order,extra):
    g,w=np.polynomial.legendre.leggauss(order)
    gx=np.concatenate([(j+(g+1)/2)/panels for j in range(panels)])
    gw=np.tile(w/(2*panels),panels)
    x=np.unique(np.r_[gx,extra,0.,1.]);qw=np.zeros_like(x);qw[np.searchsorted(x,gx)]=gw
    edge=np.r_[0.,(x[:-1]+x[1:])/2,1.]
    return x,np.diff(edge),qw

def main(cfg,out):
    global GL,GW
    out.mkdir(parents=True,exist_ok=True);start=time.perf_counter()
    r=cfg["target_reach"];q=cfg["rho"];H=cfg["center"][2]
    alpha=math.acos(-2*q/(1+q*q))
    bound=H+q*q+r*(alpha-math.sin(alpha)+math.pi/2-1)
    if cfg["required_radial_length"]<=bound:raise AssertionError("Declared search length must exceed the true necessary lower bound")
    lo=cfg["lower"];end=np.pi*lo["roll"]/2+lo["ramp"]
    test_s=np.unique(np.r_[np.linspace(0,end,47),lo["ramp"]*np.array([.17,.51,.83]),end-lo["ramp"]*np.array([.17,.51,.83])])
    w32,z32,_,_=quarter(test_s,lo["roll"],lo["ramp"])
    old_gl,old_gw=GL,GW;GL,GW=np.polynomial.legendre.leggauss(64)
    w64,z64,_,_=quarter(test_s,lo["roll"],lo["ramp"])
    GL,GW=old_gl,old_gw
    integration_error=float(max(np.max(np.abs(w32-w64)),np.max(np.abs(z32-z64))))
    if integration_error>2e-13:raise AssertionError(("Actual quarter integration mismatch",integration_error))
    print("ACTUAL_QUARTER_GEOMETRY",json.dumps(dict(order32_to64_error=integration_error,g=float(w32[-1]),endpoint_depth=float(z32[-1]),curve_length=float(end))),flush=True)
    extra=np.r_[np.linspace(.01,.12,9),1-np.array([.0002,.0005,.001,.002,.004,.008,.016,.032,.064]),1-end/cfg["waist_seam_speed"]]
    x,w,qw=layout(cfg["panels"],cfg["radial_order"],extra)
    u=2*np.pi*(np.arange(cfg["angles"])+.137)/cfg["angles"]
    model=Model(cfg,x,u,w,qw);z=np.r_[np.zeros(3*model.nc),0.]
    d0=model.evaluate(z);model.save(z,out/"horizontal-bridge-initial-complete-field.npz")
    # The exact endpoint field is part of the physical definition, not a penalty.
    a=lo["hole"];speed=cfg["waist_seam_speed"]
    endj=actual_horizontal_end(np.array([1.]),u,0.,cfg)
    expected=[a*np.column_stack((np.cos(u),np.sin(u),np.zeros_like(u))),
              speed*np.column_stack((np.cos(u),np.sin(u),np.zeros_like(u))),
              a*np.column_stack((-np.sin(u),np.cos(u),np.zeros_like(u))),
              np.zeros((len(u),3)),speed*np.column_stack((-np.sin(u),np.cos(u),np.zeros_like(u))),
              -a*np.column_stack((np.cos(u),np.sin(u),np.zeros_like(u)))]
    seam=max(float(np.max(np.abs(v[0]-e))) for v,e in zip(endj,expected))
    if seam>1e-12:raise AssertionError(("True flat two-jet mismatch",seam))
    print("NEW_HORIZONTAL_BRIDGE_INITIAL",json.dumps(dict(**d0["report"],necessary_length_lower=bound,horizontal_two_jet_error=seam)),flush=True)
    rng=np.random.default_rng(940904);direction=rng.normal(size=len(z));direction/=np.linalg.norm(direction)
    step=2e-7;J=model.jac(z);plus=model.evaluate(z+step*direction);minus=model.evaluate(z-step*direction)
    nbase=len(d0["base_residual"]);ad=(J@direction)[nbase:];fd=(plus["res"][nbase:]-minus["res"][nbase:])/(2*step)
    stable=[]
    for v,p,m in zip(d0["balls"],plus["balls"],minus["balls"]):
        stable.append(((v["gap"]<0)==(p["gap"]<0))&((v["gap"]<0)==(m["gap"]<0))&
          (v["indices"]==p["indices"])&(v["indices"]==m["indices"])&(v["branch"]==p["branch"])&(v["branch"]==m["branch"]))
    for v,p,m in zip(d0["diameters"],plus["diameters"],minus["diameters"]):
        stable.append(((v["gap"]>0)==(p["gap"]>0))&((v["gap"]>0)==(m["gap"]>0))&
          (v["indices"]==p["indices"])&(v["indices"]==m["indices"])&(v["branch"]==p["branch"])&(v["branch"]==m["branch"]))
    stable=np.r_[*stable,True]
    error=float(np.linalg.norm((ad-fd)[stable])/max(1.,np.linalg.norm(ad[stable])))
    lerror=abs(float(model.length_derivative(d0)@direction)-(plus["length"]-minus["length"])/(2*step))
    derivative=dict(step=step,stable_rows=int(stable.sum()),excluded_active_switch_rows=int((~stable).sum()),new_constraint_error=error,length_error=float(lerror))
    print("HORIZONTAL_PHYSICAL_DERIVATIVES",json.dumps(derivative),flush=True)
    if error>2e-5 or lerror>2e-7:raise AssertionError(derivative)
    del J
    trace=[];history=[]
    def callback(v):
        row=dict(step=len(history)+1,**model.evaluate(v)["report"])
        history.append(v.copy());trace.append(row)
        model.save(v,out/"horizontal-bridge-latest-complete-field.npz")
        np.savez_compressed(out/"all-accepted-complete-parameters.npz",parameters=np.array(history),knots=model.knots,harmonics=model.harmonics)
        base.write_json(out/"actual-trace.json",trace)
        print("HORIZONTAL_COMPLETE_PHYSICAL_STEP",json.dumps(row),flush=True)
    limit=np.tile(np.repeat(np.array([cfg["coefficient_bound"]/(1+k/2) for k in model.harmonics])[None,:],model.ns,axis=0).reshape(-1),3)
    sol=least_squares(model.fun,z,jac=model.jac,bounds=(np.r_[-limit,-2*np.pi],np.r_[limit,2*np.pi]),
        method="trf",tr_solver="lsmr",tr_options=dict(atol=2e-5,btol=2e-5,maxiter=180),
        x_scale=1.,max_nfev=cfg["max_evaluations"],ftol=2e-9,xtol=2e-9,gtol=2e-9,callback=callback)
    model.save(sol.x,out/"horizontal-bridge-accepted-complete-field.npz")
    accepted=model.evaluate(sol.x)["report"]
    fx,fw,fq=layout(cfg["panels"],2*cfg["radial_order"],np.r_[np.linspace(0,1,cfg["held_radial"]+1),extra])
    fu=2*np.pi*(np.arange(cfg["held_angles"])+.371)/cfg["held_angles"]
    heldcfg=dict(cfg,lower_meridians=2*cfg["lower_meridians"],hard_radii=2*cfg["hard_radii"],hard_angles=2*cfg["hard_angles"]+1)
    held=Model(heldcfg,fx,fu,fw,fq);fine=held.evaluate(sol.x)["report"]
    held.save(sol.x,out/"horizontal-bridge-independent-complete-field.npz")
    files=[]
    for p in sorted(out.iterdir()):
        if p.is_file():
            raw=p.read_bytes();files.append(dict(name=p.name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest()))
    result=dict(scientific_seconds=time.perf_counter()-start,initial=d0["report"],accepted=accepted,independent=fine,
                derivative=derivative,necessary_radial_lower=bound,nfev=sol.nfev,njev=sol.njev,accepted_parameters=len(history),
                status=int(sol.status),message=str(sol.message),files=files,
                scope="One true complete spatial bridge for the new horizontal lid, all endpoint two-jets retained. Finite hard and self constraints are construction gates, not continuous reach. A finite angular band is only a coarse seed; no exact-band existence or fixed-g refinement is claimed.")
    base.write_json(out/"summary.json",result)
    print("ACTUAL_HORIZONTAL_COMPLETE_BRIDGE_RETURN",json.dumps(result),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--config",required=True);p.add_argument("--out",required=True)
    args=p.parse_args();main(json.loads(Path(args.config).read_text()),Path(args.out))
