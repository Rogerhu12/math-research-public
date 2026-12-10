"""Price the actual full angular-mean metric as a rotational reference.

This is a new construction diagnostic on the exact retained physical image and
saved material maps. It does not replace a proven initial embedding, certify
reach, or create a common-metric time family.
"""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_trapezoid
import r940_register_the_actual_chiral_cap_in_a_positive_complete_disk_while_differentiating_the_entire_radial_mean_metric as material

LD=np.longdouble
TAU=2*np.pi

def emit(kind,value):
    print(kind+" "+json.dumps(value,allow_nan=False),flush=True)

def restore(cfg,root):
    names=[cfg["new_core_member_name"],"chiral-closed-cap-with-a-developed-periodic-negative-strip.npz",
           cfg["physical_parent_member_name"],cfg["inherited_map_member"]]
    expected=[cfg["new_core_member_sha"],cfg["parent_member"],cfg["physical_parent_member"],cfg["inherited_map_sha256"]]
    files=[next(root.rglob(n)) for n in names]
    got=[hashlib.sha256(p.read_bytes()).hexdigest() for p in files]
    if got!=expected:raise ArithmeticError(("wrong literal inputs",got))
    meta=dict(np.load(files[0],allow_pickle=False))
    meta["outward_extension_parameters"]=np.array([.55,.985,7.,1.])
    meta["outward_extension_modes"]=np.array(54)
    seed=material.parent.inherited.Evaluator(meta,np.load(files[1],allow_pickle=False),cfg)
    p=np.load(files[2],allow_pickle=False)
    directions=material.parent.Directions(seed.b,int(p["radial_basis"]),int(p["frequency"]),int(p["degree"]))
    world=material.ActualWorld(seed,directions,p["physical_coefficients"])
    maps=np.load(files[3],allow_pickle=False)
    if str(maps["actual_physical_parent"])!=got[2]:raise ArithmeticError("material map belongs to another image")
    if not np.array_equal(maps["physical_coefficients"],world.z):raise ArithmeticError("saved physical field differs")
    m=material.Material(*maps["material_basis"])
    layers=maps["composed_material_layers"]
    certificates=[m.certified_lip(row) for row in layers]
    return seed,world,m,layers,{"members":dict(zip(names,got)),"layer_bounds":certificates}

class FullPosition:
    def __init__(self,seed,outer):
        self.seed=seed;self.outer=outer;self.b=seed.b;self.width=1-self.b
    def jets(self,t,u):
        t=np.asarray(t,float);u=np.asarray(u,float);y=np.cos(t)
        ans=np.empty((6,len(t),3));outer=y>=self.b
        if np.any(~outer):ans[:,~outer]=self.seed.jets(t[~outer],u[~outer])
        if np.any(outer):
            tt=t[outer];xx=(y[outer]-self.b)/self.width
            F=self.outer.jets(xx,u[outer]);xp=-np.sin(tt)/self.width;xpp=-np.cos(tt)/self.width
            ans[:,outer]=np.stack((F[0],F[1]*xp[:,None],F[2],
                F[3]*xp[:,None]**2+F[1]*xpp[:,None],F[4]*xp[:,None],F[5]))
        return ans

def metric_moments(world,t,nu,phase):
    u=TAU*(np.arange(nu)+phase)/nu
    answer=[]
    for start in range(0,len(t),8):
        tt=t[start:start+8];F=world.jets(np.repeat(tt,nu),np.tile(u,len(tt))).astype(LD)
        dot=lambda a,b:np.sum(a*b,axis=-1,dtype=LD).reshape(len(tt),nu).mean(axis=1,dtype=LD)
        E=dot(F[1],F[1]);cross=dot(F[1],F[2]);G=dot(F[2],F[2])
        Ep=2*dot(F[1],F[3]);Fp=dot(F[3],F[2])+dot(F[1],F[4]);Gp=2*dot(F[2],F[4])
        answer.append(np.stack((E,cross,G,Ep,Fp,Gp),axis=1))
    return np.concatenate(answer)

def evaluate(world,shape,phase,out,label):
    nr,nu=shape
    # Both grids include true construction seams; the pole itself is handled only
    # by explicitly labelled one-sided diagnostics, never a fabricated 0/0 jet.
    t=np.unique(np.r_[np.linspace(2.**-13,np.pi/2,nr),np.arccos(world.b),
                         np.arccos(.985),[2.**-j for j in range(3,14)]])[::-1]
    H=metric_moments(world,t,nu,phase)
    E,F,G,Ep,Fp,Gp=H.T
    if not np.isfinite(H).all() or np.any(G<=0) or np.any(E*G-F*F<=0):
        raise ArithmeticError("the actual angular mean is not a positive metric")
    R=np.sqrt(G);Rt=Gp/(2*R);twist_t=F/G
    height_squared=E-F*F/G-Rt*Rt
    ratio=height_squared/E
    i=int(np.argmin(ratio));sample_real=bool(np.all(height_squared>=0))
    result={"shape":[len(t),nu],"minimum_height_squared_relative_to_E":float(ratio[i]),
            "minimum_at_t_y":[float(t[i]),float(np.cos(t[i]))],
            "negative_radial_nodes":int(np.count_nonzero(height_squared<0)),
            "sample_real_rotational_reference":sample_real,
            "largest_mean_mixed_coframe":float(abs(F/np.sqrt(E*G)).max()),
            "waist_radius":float(R[0]),
            "one_sided_pole_radii":np.asarray(R[-5:],float).tolist(),
            "one_sided_pole_height_squared_over_t_squared":np.asarray(height_squared[-5:]/t[-5:]**2,float).tolist(),
            "scope":"finite actual-metric diagnostic, no complete reference immersion or whole-domain bound"}
    data={"t":t,"angular_mean_metric_and_first_radial_derivative":H,
          "radius":R,"radius_t":Rt,"twist_t":twist_t,"height_squared":height_squared}
    if sample_real:
        s=np.pi/2-t
        Z=LD(".025")+cumulative_trapezoid(np.sqrt(height_squared),s,initial=0)
        alpha=-cumulative_trapezoid(twist_t,s,initial=0)
        D=2*np.sqrt(R*R+Z*Z);j=int(np.argmax(D))
        # For an actually smooth pole-completed reflected profile, central
        # symmetry would make this the sampled exact diameter formula. The
        # current run reports the sampled and truncated profile only.
        result.update(sample_reflected_profile_diameter=float(D[j]),diameter_at_y=float(np.cos(t[j])),
                      truncated_pole_height=float(Z[-1]),sample_twist_range=float(np.ptp(alpha)),
                      finite_waist_material_ratio=float(LD(".8591146804")/max(D)))
        data.update(height=Z,twist=alpha)
        reconstructed=np.stack((Rt*Rt+height_squared+G*twist_t*twist_t,G*twist_t,G),axis=1)
        result["literal_profile_metric_algebra_error"]=float(abs(reconstructed-H[:,:3]).max()/max(LD(1),abs(H[:,:3]).max()))
    path=out/(label+".npz");np.savez_compressed(path,**data)
    result["profile_member"]={"name":path.name,"bytes":path.stat().st_size,"sha256":hashlib.sha256(path.read_bytes()).hexdigest()}
    emit("ACTUAL_MEAN_REFERENCE",dict(label=label,**result))
    return result

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    began=time.monotonic();seed,plain,m,layers,identity=restore(cfg,root)
    worlds={0:plain};current=plain
    for i,row in enumerate(layers):
        current=material.RegisteredWorld(current,m,row);worlds[i+1]=current
    rows=[]
    for count in cfg["reference_layer_counts"]:
        world=FullPosition(seed,worlds[count])
        # One separate derivative comparison tests the scalar moment G_t.
        t=np.array([.09,.31,.57,.91,1.23]);h=2e-6
        exact=metric_moments(world,t,317,.371)
        fd=(metric_moments(world,t+h,317,.371)[:,2]-metric_moments(world,t-h,317,.371)[:,2])/(2*h)
        err=float(abs(fd-exact[:,5]).max()/max(LD(1),abs(exact[:,5]).max()))
        if err>2e-6:raise ArithmeticError(("actual full mean derivative",count,err))
        checks=[]
        for index,shape in enumerate(cfg["reference_shapes"]):
            checks.append(evaluate(world,shape,.271+.113*index,out,"layers-"+str(count)+"-grid-"+str(index)))
        rows.append({"layers":count,"G_derivative_relative_error":err,"checks":checks})
    result={"input":identity,"worlds":rows,"elapsed_seconds":time.monotonic()-began,
            "scope":"new initial-reference construction diagnostic; no transfer of D0, reach, fixed-g full-time family or earlier certificates"}
    (out/"actual-mean-rotational-reference.json").write_text(json.dumps(result,indent=2)+"\n")
    emit("ACTUAL_MEAN_REFERENCE_FINAL",result)

if __name__=="__main__":main()
