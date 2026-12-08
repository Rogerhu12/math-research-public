"""Restore the actual Q64 plus sixteen complete layers at arbitrary points.

This is an input bridge for the new, genuine Gauss-Codazzi shoulder. It
does not optimize or revive the retired cubic-onset physical collar.
The canonical (angle, area-depth) map is the exact mathematical map;
DOP853 evaluates its scalar shear primitive numerically and is audited.
"""
import ast,hashlib,json,math,sys,time
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import expit
from disk_material_chart import C2DiskMaterialChart
from actual_radial_tensor import RadialTensor
from actual_area_metric import AreaDensity,AngularRadius
from complete_material_layers import Target,compose_layer

def sha(path):
    with Path(path).open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def emit(tag,**data):print(tag,json.dumps(data,allow_nan=False),flush=True)
def save(path,data):Path(path).write_text(json.dumps(data,indent=2,allow_nan=False)+"\n")

def material_classes():
    path=Path(__file__).with_name("finite_material_maps.py")
    tree=ast.parse(path.read_text())
    names={"CompactDiskMap","compose_six","ComposedDiskChart"}
    nodes=[x for x in tree.body if isinstance(x,(ast.ClassDef,ast.FunctionDef)) and x.name in names]
    if {x.name for x in nodes}!=names:raise ArithmeticError("Pinned complete material classes missing")
    # Restore always supplies the already certified logarithmic width and proof.
    # No proof constructor is called and no arithmetic dependency is replaced.
    env={"np":np,"math":math}
    exec(compile(ast.Module(body=nodes,type_ignores=[]),str(path),"exec"),env)
    return env["CompactDiskMap"],env["ComposedDiskChart"],env["compose_six"]

CompactDiskMap,ComposedDiskChart,compose_six=material_classes()

class CompleteMaterialChart:
    def __init__(self,data,layers):
        carrier=SimpleNamespace(sigma=2*np.pi/float(data["period"]),
                 extension=float(data["extension"]),transition=float(data["transition"]))
        model=SimpleNamespace(z=np.zeros(0,complex),carrier=carrier)
        base=C2DiskMaterialChart(model,int(data["material_chart_cells"]),
                                 np.asarray(data["material_chart_coefficients"]))
        definitions=json.loads(str(data["material_map_composition_json"]))
        self.base=ComposedDiskChart(base,[CompactDiskMap.restore(q) for q in definitions])
        self.layers=np.asarray(layers["layer_coefficients"])
        self.cells=int(layers["layer_cells"])
        self.R=float(layers["cutoff_R"]);self.e=float(layers["cutoff_extension"]);self.tr=float(layers["cutoff_transition"])
        if self.layers.shape[0]!=16:raise ArithmeticError("The actual sixteen accepted layers were not restored")
        self.original_maps=len(definitions)
    def base_six(self,z):return self.base.six(z)
    def continue_six(self,Q):
        for coeff in self.layers:
            Q=compose_layer(Q,coeff,self.cells,self.R,self.e,self.tr)
        return Q
    def six(self,z):return self.continue_six(self.base_six(z))

class CanonicalNegativeCoordinates:
    """g = W du^2 + J^-2 dz^2, u=theta+psi(s), z=(Af-A)/(2*pi*R)."""
    def __init__(self,target,R,lam=.12,max_depth=.45):
        self.target=target;self.density=target.density;self.R=R;self.lam=lam
        self.max_depth=max_depth;self.sf=target.density.sf
        self.smin=brentq(lambda s:self.depth(np.array([s]))[0]-max_depth,0.,self.sf,
                         xtol=5e-15,rtol=1e-14)
        def rhs(s,y):return np.array([self.radial(np.array([s]))["psi_s"][0]])
        self.primitive=solve_ivp(rhs,(self.sf,self.smin),[0.],method="DOP853",
                                 rtol=3e-13,atol=2e-15,dense_output=True,max_step=.004)
        if not self.primitive.success:raise ArithmeticError("Cauchy angle primitive failed")
    def depth(self,s):
        return (self.density.Af-self.density.at(np.asarray(s)))/(2*np.pi*self.R)
    def radial(self,s):
        s=np.asarray(s);d=self.density;R=self.R
        if np.min(s)<=0:raise ArithmeticError("Shoulder coordinate queried at its excluded pole")
        ell=-.5*R*np.log(s);u=np.clip((ell-d.model.e)/d.model.tr,0.,1.)
        H=u**3*(10-15*u+6*u*u)
        Hs=-15*R*u*u*(1-u)**2/(d.model.tr*s)
        flat=np.log(R*R/s);raw=d.spline(s)
        alpha=H*raw+(1-H)*flat
        alphas=Hs*(raw-flat)+H*d.spline(s,1)-(1-H)/s
        rho=np.exp(alpha);A=d.at(s);xx=np.minimum(A/d.Af,1.)
        W=self.target.wspline(xx);Ws=self.target.wspline(xx,1)*np.pi*rho/d.Af
        Ws[A>=d.Af]=0.
        cross=self.target.cspline(s);b=s*H*cross
        bs=H*cross+s*(Hs*cross+H*self.target.cspline(s,1))
        psi_s=b/(2*W);psi_ss=bs/(2*W)-b*Ws/(2*W*W)
        return dict(rho=rho,alphas=alphas,W=W,psi_s=psi_s,psi_ss=psi_ss)
    def six(self,q):
        q=np.asarray(q,float);s=np.sum(q*q,axis=1)
        if np.min(s)<self.smin-2e-12 or np.max(s)>1+2e-12:
            raise ArithmeticError("Only the specified Cauchy shoulder has canonical coordinates")
        s=np.clip(s,self.smin,1.);f=self.radial(s)
        psi=np.zeros(len(s));inside=s<self.sf
        psi[inside]=self.primitive.sol(s[inside])[0]
        x,y=q.T;angle=np.arctan2(y,x)
        out=np.zeros((len(s),6,2))
        out[:,0,0]=np.mod(angle+psi,2*np.pi)
        out[:,0,1]=self.depth(s)
        grad=np.column_stack((-y/s,x/s))
        out[:,1:3,0]=grad+2*f["psi_s"][:,None]*q
        out[:,1:3,1]=-f["rho"][:,None]*q/self.R
        htheta=np.column_stack((2*x*y,(y*y-x*x),-2*x*y))/s[:,None]**2
        for k,(a,b) in enumerate(((0,0),(0,1),(1,1))):
            delta=float(a==b)
            out[:,3+k,0]=htheta[:,k]+4*f["psi_ss"]*q[:,a]*q[:,b]+2*delta*f["psi_s"]
            out[:,3+k,1]=-f["rho"]/self.R*(delta+2*f["alphas"]*q[:,a]*q[:,b])
        return out
    def pullback_six(self,Q):
        values=self.six(Q[:,0])
        return compose_six(values,Q[:,1:3],Q[:,3:])
    def intrinsic_gram(self,C):
        depth=np.maximum(C[:,0,1],0.)
        J2=1+self.lam**2*depth**4/6
        g=np.zeros((len(C),2,2));g[:,0,0]=self.R**2*J2;g[:,1,1]=1/J2
        return C[:,1:3]@g@C[:,1:3].swapaxes(1,2)

def flat_switch_six(C,begin,end):
    """A literal smooth flat-ended switch, with all its two-jet products."""
    depth=C[:,0,1];t=(depth-begin)/(end-begin)
    h=np.where(t>=1.,1.,0.);hp=np.zeros(len(t));hpp=np.zeros(len(t))
    active=(t>0)&(t<1)
    x=t[active];z=-1/x+1/(1-x)
    H=expit(z);D=1/x**2+1/(1-x)**2
    DD=-2/x**3+2/(1-x)**3
    h[active]=H;hp[active]=H*(1-H)*D/(end-begin)
    hpp[active]=H*(1-H)*((1-2*H)*D*D+DD)/(end-begin)**2
    out=np.zeros((len(t),6));out[:,0]=h
    out[:,1:3]=hp[:,None]*C[:,1:3,1]
    for k,(a,b) in enumerate(((0,0),(0,1),(1,1))):
        out[:,3+k]=hpp*C[:,1+a,1]*C[:,1+b,1]+hp*C[:,3+k,1]
    return out

def load_target(root,cfg,data):
    with np.load(root/cfg["primitive_member"],allow_pickle=False) as f:R=float(np.mean(f["R"]))
    with np.load(root/cfg["target_member"],allow_pickle=False) as f:
        ac=f["density_coefficients"];wc=f["W_coefficients"];cross=f["cross_coefficients"]
        knots=f["W_knots"];original_Af=float(f["numerical_Af"])
    density=AreaDensity(RadialTensor(len(ac),R,float(data["extension"]),float(data["transition"])),ac)
    density.prepare_primitive();angular=AngularRadius(len(wc),density.Af,R)
    if not np.array_equal(knots,angular.knots) or abs(density.Af-original_Af)>2e-10:
        raise ArithmeticError("The full fixed negative-area target changed")
    return Target(density,angular,wc,cross),R

def normalized_error(G,H):
    inv=np.linalg.inv(np.linalg.cholesky(H));e=np.linalg.eigvalsh(inv@G@inv.swapaxes(1,2))
    return np.max(abs(e-1),axis=1)

def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgpath.read_text());out.mkdir(exist_ok=True)
    began=time.perf_counter()
    for key in ("world","complete","primitive","target","layers"):
        if sha(root/cfg[key+"_member"])!=cfg[key+"_sha256"]:
            raise ArithmeticError("An actual immutable input changed: "+key)
    with np.load(root/cfg["world_member"],allow_pickle=False) as f:data={k:np.asarray(f[k]) for k in f}
    with np.load(root/cfg["layers_member"],allow_pickle=False) as f:layers={k:np.asarray(f[k]) for k in f}
    if str(layers["frozen_world_sha256"])!=cfg["world_sha256"]:
        raise ArithmeticError("The retained layers belong to another actual world")
    if str(layers["frozen_complete_metric_sha256"])!=cfg["target_sha256"]:
        raise ArithmeticError("The retained layers belong to another full target")
    chart=CompleteMaterialChart(data,layers);target,R=load_target(root,cfg,data)
    canonical=CanonicalNegativeCoordinates(target,R,cfg["lambda"],cfg["maximum_area_depth"])
    with np.load(root/cfg["complete_member"],allow_pickle=False) as f:
        z=np.asarray(f["z"]);N=len(z)
        ids=np.unique(np.r_[np.arange(0,N,cfg["reference_stride"]),np.linspace(0,N-1,4096,dtype=int)])
        points=z[ids];reference=np.asarray(f["full_north_disk_material_chart_six"])[ids]
    restored=chart.base_six(points)
    slot_error=np.max(abs(restored-reference),axis=(0,2))
    if np.max(slot_error)>cfg["maximum_reference_six_error"]:
        raise ArithmeticError(("The restored actual Q64 differs from its saved full jets",slot_error.tolist()))
    Q=chart.continue_six(restored)
    alternate=chart.continue_six(reference)
    layer_error=float(np.max(abs(Q-alternate)))
    if layer_error>cfg["maximum_reference_six_error"]:
        raise ArithmeticError(("The complete sixteen-map chain differs",layer_error))
    area_depth=canonical.depth(np.sum(Q[:,0]**2,axis=1))
    active=(area_depth<=cfg["maximum_area_depth"]-1e-7)&(area_depth>=-float(data["extension"])-1e-10)
    if np.count_nonzero(active)<20:raise ArithmeticError("Too few original-material shoulder checks")
    C=canonical.pullback_six(Q[active])
    errors=normalized_error(canonical.intrinsic_gram(C),target.pullback(Q[active]))
    if errors.max()>cfg["maximum_canonical_Gram_error"]:
        raise ArithmeticError(("The actual Cauchy coordinates do not pull back the fixed target",float(errors.max())))
    # An independent whole annular bank in the target disk, including both
    # sides of the true flat boundary, tests the formulas away from old feet.
    radii=np.sqrt(np.linspace(canonical.smin+1e-6,1.,257))
    angles=2*np.pi*(np.arange(131)+.317)/131
    fresh=(radii[:,None]*np.exp(1j*angles)).ravel()
    JQ=np.zeros((len(fresh),6,2));JQ[:,0,0]=fresh.real;JQ[:,0,1]=fresh.imag
    JQ[:,1,0]=1;JQ[:,2,1]=1
    freshC=canonical.pullback_six(JQ)
    newerr=normalized_error(canonical.intrinsic_gram(freshC),target.pullback(JQ))
    if newerr.max()>cfg["maximum_canonical_Gram_error"]:
        raise ArithmeticError(("New annular coordinates changed the full fixed metric",float(newerr.max())))
    report=dict(original_retained_point_count=N,reference_points=len(ids),
        restored_original_compact_map_count=chart.original_maps,retained_new_layers=len(chart.layers),
        original_Q64_six_slot_max_errors=slot_error.tolist(),complete_chain_reference_error=layer_error,
        original_shoulder_points=int(active.sum()),original_full_tensor_coordinate_error=float(errors.max()),
        new_independent_annular_points=len(fresh),new_full_tensor_coordinate_error=float(newerr.max()),
        sf=canonical.sf,smin=canonical.smin,R=R,Af=target.density.Af,
        numerical_shear_at_inner_boundary=float(canonical.primitive.sol(canonical.smin)[0]),
        wall_seconds=time.perf_counter()-began,
        original_world_not_optimized=True,retired_cubic_physical_collar_not_reinstated=True,
        new_world_or_continuous_Cauchy_error_certificate=False)
    emit("ACTUAL_COMPLETE_ARBITRARY_MATERIAL_MAP_AND_CAUGHY_COORDINATES",**report)
    save(out/"actual-complete-material-map-and-cauchy-coordinate-report.json",report)
    compact={k:data[k] for k in ("period","h","extension","transition","material_chart_cells",
                 "material_chart_coefficients","material_map_composition_json","actual_base_chart_certificate_json")}
    compact.update(original_complete_sha256=np.asarray(cfg["complete_sha256"]),
                   true_world_sha256=np.asarray(cfg["world_sha256"]),fixed_target_sha256=np.asarray(cfg["target_sha256"]),
                   complete_layer_sha256=np.asarray(cfg["layers_sha256"]),reference_ids=ids,
                   reference_points=points,reference_Q64=reference,reference_complete_Q=Q,
                   original_shoulder_mask=active,reference_Cauchy_coordinates=C,
                   canonical_area_depth_interval=np.asarray([-float(data["extension"]),cfg["maximum_area_depth"]]))
    np.savez_compressed(out/"actual-compact-arbitrary-Q64-plus-sixteen-layers-coordinate-bridge.npz",**compact)
    emit("COMPLETE_MATERIAL_COORDINATE_BRIDGE_SAVED",sha256=sha(out/"actual-compact-arbitrary-Q64-plus-sixteen-layers-coordinate-bridge.npz"),
         bytes=(out/"actual-compact-arbitrary-Q64-plus-sixteen-layers-coordinate-bridge.npz").stat().st_size)

if __name__=="__main__":main()
