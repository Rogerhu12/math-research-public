"""Price C2 rotational initial candidates from actual second jets, then whole-profile pairs.

The angular mean second derivative uses periodic integration by parts. All
reference profiles are new fixed construction inputs. Finite profile prices do
not certify their continuous reach or a common-metric time family.
"""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_trapezoid
import r940_price_the_actual_complete_angular_mean_as_a_new_rotational_initial_reference as prior
LD=np.longdouble

def actual_moments(world,t,nu,phase,points=False):
    u=2*np.pi*(np.arange(nu)+phase)/nu;moments=[];grams=[]
    for start in range(0,len(t),8):
        tt=t[start:start+8];F=world.jets(np.repeat(tt,nu),np.tile(u,len(tt))).astype(LD)
        dot=lambda a,b:np.sum(a*b,axis=-1,dtype=LD).reshape(len(tt),nu)
        a=dot(F[1],F[1]);b=dot(F[1],F[2]);c=dot(F[2],F[2])
        average=lambda v:v.mean(axis=1,dtype=LD)
        E,C,G=map(average,(a,b,c))
        Ep=average(2*dot(F[1],F[3]))
        Cp=average(dot(F[3],F[2]))
        Gp=average(2*dot(F[2],F[4]))
        Gpp=average(2*(dot(F[4],F[4])-dot(F[5],F[3])))
        moments.append(np.stack((E,C,G,Ep,Cp,Gp,Gpp),axis=1))
        if points:grams.append(np.stack((a,b,c),axis=-1))
    return np.concatenate(moments),np.concatenate(grams) if points else None

def metric_price(actual,E,F,G):
    w00=1/np.sqrt(E);w11=1/np.sqrt(G-F*F/E);w10=-F/E*w11
    a,b,c=np.moveaxis(actual,-1,0)
    A=w00[:,None]**2*a
    B=w00[:,None]*(w10[:,None]*a+w11[:,None]*b)
    C=w10[:,None]**2*a+2*w10[:,None]*w11[:,None]*b+w11[:,None]**2*c
    mid=(A+C)/2;rad=np.sqrt((A-C)**2/4+B*B)
    lower=mid-rad;upper=mid+rad;err=np.maximum(abs(lower-1),abs(upper-1))
    i=np.unravel_index(err.argmax(),err.shape)
    return {"peak":float(err[i]),"spectrum":[float(lower.min()),float(upper.max())],
            "worst_radial_angular_indices":[int(i[0]),int(i[1])],
            "rms":float(np.sqrt(np.mean((lower-1)**2+(upper-1)**2)/2))}

def profile_pairs(R,Z,NR,NZ,rho):
    # This is the complete sampled meridian section, including both radial
    # signs and both caps. The tiny final pole integral is explicitly approximate.
    upper=np.column_stack((R,Z));normal=np.column_stack((NR,NZ))
    points=[];normals=[]
    for sx,sz in ((1,1),(-1,1),(-1,-1),(1,-1)):
        points.append(upper*np.array([sx,sz]));normals.append(normal*np.array([sx,sz]))
    for sx in (-1,1):
        z=np.linspace(-.025,.025,65)[1:-1]
        points.append(np.column_stack((sx*np.ones(len(z)),z)))
        normals.append(np.column_stack((sx*np.ones(len(z)),np.zeros(len(z)))))
    points=np.asarray(np.vstack(points),float);normals=np.asarray(np.vstack(normals),float)
    # Remove exact duplicates (the reflected poles).
    _,unique=np.unique(points,axis=0,return_index=True);points=points[unique];normals=normals[unique]
    worst=0.;where=None
    for start in range(0,len(points),128):
        d=points[None,:,:]-points[start:start+128,None,:]
        d2=np.sum(d*d,axis=-1);numerator=2*rho*abs(np.sum(d*normals[start:start+128,None,:],axis=-1))
        val=np.divide(numerator,d2,out=np.zeros_like(d2),where=d2>1e-24)
        idx=np.unravel_index(val.argmax(),val.shape)
        if val[idx]>worst:worst=float(val[idx]);where=[int(start+idx[0]),int(idx[1])]
    return {"points":len(points),"radius":rho,"maximum_sample_normal_chord_ratio":worst,
            "worst_indices":where,"scope":"finite complete-section pairs only; no continuous reach assertion"}

def candidates(world,shape,phase,amplitudes,cfg,out,label):
    nr,nu=shape
    t=np.unique(np.r_[np.linspace(2.**-13,np.pi/2,nr),np.arccos(world.b),np.arccos(.985),
                         [2.**-j for j in range(3,14)]])[::-1]
    H,point=actual_moments(world,t,nu,phase,True)
    E,F,G,Ep,Fp,Gp,Gpp=H.T
    if np.any(G<=0) or np.any(E*G<=F*F):raise ArithmeticError("nonpositive actual mean metric")
    R=np.sqrt(G);Rt=Gp/(2*R);Rtt=Gpp/(2*R)-Gp*Gp/(4*R**3)
    q=E-F*F/G-Rt*Rt
    qp=Ep-2*F*Fp/G+F*F*Gp/G**2-Gp*Gpp/(2*G)+Gp**3/(4*G**2)
    if np.any(q<=0):raise ArithmeticError(("actual reference has no positive sampled height root",float(q.min())))
    x=np.clip((np.cos(t)-world.b)/(1-world.b),0,1)
    chi=x**3*(10-15*x+6*x*x)
    chit=30*x*x*(1-x)**2*(-np.sin(t)/(1-world.b))
    s=np.pi/2-t;results=[]
    for amplitude in amplitudes:
        a=LD(str(amplitude));c=1-a*chi;ct=-a*chit
        Zt=-c*np.sqrt(q);Ztt=-ct*np.sqrt(q)-c*qp/(2*np.sqrt(q))
        speed=np.sqrt(Rt*Rt+Zt*Zt);Km=(Rt*Ztt-Zt*Rtt)/speed**3;Kp=Zt/(R*speed)
        Z=LD(".025")+cumulative_trapezoid(-Zt,s,initial=0)
        # The exact profile is defined by its integral; these polar additions are
        # recorded only as a finite asymptotic diagnostic.
        Zpole=Z[-1]-.5*Zt[-1]*LD(str(t[-1]))
        Rp=np.r_[R,LD(0)];Zp=np.r_[Z,Zpole]
        NR=np.r_[-Zt/speed,LD(0)];NZ=np.r_[Rt/speed,LD(1)]
        D=2*np.sqrt(Rp*Rp+Zp*Zp);Dmax=float(D.max())
        Hnew=Rt*Rt+Zt*Zt+F*F/G
        field=metric_price(point,Hnew,F,G)
        focal=float(cfg["reference_radius"]*max(abs(Km).max(),abs(Kp).max()))
        pair=profile_pairs(Rp,Zp,NR,NZ,cfg["reference_radius"])
        price={"amplitude":amplitude,"grid":[len(t),nu],"sample_diameter":Dmax,
               "sample_radius_times_maximum_absolute_curvature":focal,
               "sample_curvature_ranges":[[float(Km.min()),float(Km.max())],[float(Kp.min()),float(Kp.max())]],
               "normal_pairs":pair,"actual_physical_relative_to_new_reference":field,
               "finite_waist_ratio":float(LD(".8591146804")/max(D)),
               "sample_geometric_gate":bool(Dmax<=cfg["reference_diameter"] and max(focal,pair["maximum_sample_normal_chord_ratio"])<1),
               "scope":"fixed new C2 rotational candidate on the punctured chart; pole and whole-continuous geometry still require proof"}
        f=out/(label+"-compression-"+str(amplitude).replace(".","p")+".npz")
        np.savez_compressed(f,t=t,original_mean_and_derivatives=H,
            new_radial_metric=Hnew,radius=R,height=Z,radial_height_derivative=Zt,
            meridian_curvature=Km,parallel_curvature=Kp,normal_radial=NR[:-1],normal_vertical=NZ[:-1],
            compression=float(amplitude),physical_parent=cfg["physical_parent_member"])
        price["member"]={"name":f.name,"bytes":f.stat().st_size,"sha256":hashlib.sha256(f.read_bytes()).hexdigest()}
        results.append(price);prior.emit("ACTUAL_C2_REFERENCE",price)
    return results

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    began=time.monotonic();seed,plain,m,layers,identity=prior.restore(cfg,root)
    world=plain
    for row in layers:world=prior.material.RegisteredWorld(world,m,row)
    world=prior.FullPosition(seed,world)
    # The first 511-angle integration-by-parts check failed. Distinguish an
    # inconsistent actual two-jet from periodic quadrature aliasing before
    # pricing any candidate or changing the reference budget.
    t=np.array([.091,.319,.573,.917,1.237])
    tq=np.repeat(t,7);uq=np.mod(.317+.719*np.arange(len(tq)),2*np.pi);hh=1e-6
    F=world.jets(tq,uq)
    pt=world.jets(tq+hh,uq);mt=world.jets(tq-hh,uq)
    pu=world.jets(tq,uq+hh);mu=world.jets(tq,uq-hh)
    measures=[(pt[0]-mt[0])/(2*hh),(pu[0]-mu[0])/(2*hh),
        (pt[1]-mt[1])/(2*hh),(pt[2]-mt[2])/(2*hh),
        (pu[1]-mu[1])/(2*hh),(pu[2]-mu[2])/(2*hh)]
    exact=[F[1],F[2],F[3],F[4],F[4],F[5]]
    jet_errors=[float(abs(a-b).max()/max(1.,abs(b).max())) for a,b in zip(measures,exact)]
    prior.emit("ACTUAL_REFERENCE_JET_DIAGNOSIS",{"errors":jet_errors,"points":len(tq),"step":hh})
    if max(jet_errors)>2e-5:raise ArithmeticError(("literal full two-jet inconsistency",jet_errors))
    angular_checks=[];passed=None
    for nu in cfg["second_jet_identity_angular_refinements"]:
        H,_=actual_moments(world,t,nu,.371);row={"angles":nu,"radial_steps":[]}
        for h in (3e-6,1e-6):
            plus,_=actual_moments(world,t+h,nu,.371);minus,_=actual_moments(world,t-h,nu,.371)
            difference=(plus[:,5]-minus[:,5])/(2*h)-H[:,6]
            error=float(abs(difference).max()/max(LD(1),abs(H[:,6]).max()))
            row["radial_steps"].append({"step":h,"relative_error":error,"difference":np.asarray(difference,float).tolist()})
        angular_checks.append(row);prior.emit("ACTUAL_REFERENCE_ANGULAR_IDENTITY",row)
        (out/"actual-second-jet-identity-diagnosis.json").write_text(json.dumps({"jet_errors":jet_errors,"angular_checks":angular_checks},indent=2)+"\n")
        if max(q["relative_error"] for q in row["radial_steps"])<=2e-5:
            passed=nu;break
    if passed is None:raise ArithmeticError(("periodic second-jet identity still unresolved",angular_checks))
    error=max(q["relative_error"] for q in angular_checks[-1]["radial_steps"])
    results=[]
    for i,shape in enumerate(cfg["curvature_reference_shapes"]):
        actual_shape=[shape[0],max(shape[1],passed*(i+1))]
        results.append(candidates(world,actual_shape,.319+.193*i,cfg["height_compressions"],cfg,out,"grid-"+str(i)))
    result={"input":identity,"second_jet_Gtt_identity_relative_fd_error":error,"jet_errors":jet_errors,"angular_checks":angular_checks,"grids":results,
        "elapsed_seconds":time.monotonic()-began,
        "scope":"new reference metric candidates jointly priced against the actual cap; no earlier tube or D0 transferred, no same-g time family"}
    (out/"actual-c2-reference-candidates.json").write_text(json.dumps(result,indent=2)+"\n")
    prior.emit("ACTUAL_C2_REFERENCE_FINAL",result)

if __name__=="__main__":main()
