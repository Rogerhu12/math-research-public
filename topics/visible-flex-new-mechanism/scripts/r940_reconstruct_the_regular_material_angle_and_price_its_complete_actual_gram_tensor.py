"""Independently reconstruct the material angle from actual physical cap two-jets."""
from pathlib import Path
import numpy as np
import json,sys,hashlib
import r940_solve_the_actual_horizontal_cap_with_a_direct_material_angle_curl as driver
w=driver.w
gn=driver.gn

def partial_weights():
    weights=np.zeros((5,5))
    for j in range(5):
        poly=np.polynomial.Polynomial([1.])
        for k in range(5):
            if k!=j:poly*=np.polynomial.Polynomial([-k,1.])/(j-k)
        integral=poly.integ()
        weights[:,j]=integral(np.arange(5))-integral(0.)
    return weights
PARTIAL=partial_weights()

def integrate(y,values):
    out=np.zeros_like(values)
    assert (len(y)-1)%4==0
    for j in range(0,len(y)-1,4):
        step=(y[j+4]-y[j])/4
        assert np.max(abs(y[j:j+5]-(y[j]+step*np.arange(5))))<1.e-12
        out[j:j+5]=out[j]+step*(PARTIAL@values[j:j+5])
    return out

def metric(d,ta,tu):
    W=d["W0"];Q=d["Q"];q=Q/W;s=np.sqrt(q)
    da=ta-d["wa"];du=tu-d["wu"]
    a=np.sqrt(W/Q)*(d["q1"]*da+d["q2"]*du)
    b=np.sqrt(W/Q)*(d["zy"]*da-d["zx"]*du)/np.sqrt(d["det"])
    d11=(q-1)+a*a
    d22=(q-1)+2*s*b+b*b
    off=a*(s+b)
    radius=np.hypot(d11-d22,2*off)
    delta_hi=.5*(d11+d22+radius)
    delta_lo=.5*(d11+d22-radius)
    hi=1+delta_hi
    orientation=s*(s+b)
    product=orientation*orientation
    lo=1+delta_lo
    unstable=abs(delta_lo)>.5
    lo[unstable]=np.divide(product[unstable],hi[unstable],
        out=np.zeros_like(product[unstable]),where=hi[unstable]>0)
    delta_lo[unstable]=lo[unstable]-1
    error=np.full_like(hi,np.inf)
    positive=(lo>0)&(hi>0)
    error[positive]=np.maximum(abs(delta_lo[positive]/lo[positive]),abs(delta_hi[positive]/hi[positive]))
    return error,orientation

def analyze(cfg,seed,local,t,angles,subdiv):
    knots=np.array(cfg["knots"])
    y=np.r_[np.linspace(knots[0],knots[1],subdiv+1),
        np.concatenate([np.linspace(a,b,subdiv+1)[1:] for a,b in zip(knots[1:-1],knots[2:])])]
    data=[];primitives=[];pole=[]
    for aa in np.array_split(angles,max(1,(len(angles)+23)//24)):
        patch=w.Patch(cfg,t,y[:-1],aa,(1-t)*seed[0]+t*seed[1])
        d=gn.fields(patch,local)
        n=len(y)-1;m=len(aa)
        C,theta_b,_,rho=w.a.s.oval(cfg,t,aa)
        curl=np.vstack([d["curl"].reshape(n,m),np.zeros((1,m))])
        omega_u=np.vstack([d["wu"].reshape(n,m),np.zeros((1,m))])
        int_curl=integrate(y,curl);int_u=integrate(y,omega_u)
        waist_error=rho[0]/C-d["wa"].reshape(n,m)[0]
        delta=int_curl[:-1]+waist_error[None,:]
        theta=theta_b[None,:]+int_u
        theta0=theta[-1]
        d0=theta0-aa
        d0p=int_curl[-1]+waist_error
        ta=d["wa"].reshape(n,m)+delta
        tu=d["wu"].reshape(n,m).copy()
        raw,raw_jac=metric(d,ta.ravel(),tu.ravel())
        physical=cfg.get("cutoff_coordinate","area_radius")=="physical_radius"
        r=np.repeat((1-y[:-1])[:,None],m,axis=1) if physical else np.sqrt(2*d["delta"]).reshape(n,m)
        width=cfg["polar_cutoff"]/2
        z=np.clip((r-width)/width,0.,1.)
        tau=1-z*z*z*(10-15*z+6*z*z)
        tau_r=-30*z*z*(1-z)*(1-z)/width
        if physical:
            backward=integrate(1-y[::-1],curl[::-1])[::-1]
            ta=d["wa"].reshape(n,m)+(1-tau)*delta-tau*backward[:-1]
            tu+=tau_r*d0[None,:]
        else:
            ra=-d["zx"].reshape(n,m)/r
            ru=-d["zy"].reshape(n,m)/r
            ta-=tau*d0p[None,:]+tau_r*ra*d0[None,:]
            tu-=tau_r*ru*d0[None,:]
        corrected,jac=metric(d,ta.ravel(),tu.ravel())
        def worst(values):
            i=int(np.argmax(values))
            iy,ia=divmod(i,m)
            return [float(values[i]) if np.isfinite(values[i]) else None,float(y[iy]),float(aa[ia])]
        data.append(dict(raw=worst(raw),corrected=worst(corrected),minimum_jacobian=float(jac.min()),
            raw_minimum_jacobian=float(raw_jac.min()),relative_norm=float(np.max(abs(d["Q"]/d["W0"]-1))),
            curl=float(np.max(abs(d["curl"]))),waist_error=float(np.max(abs(waist_error))),
            pole_angle=float(np.max(abs(d0))),pole_angle_derivative=float(np.max(abs(d0p)))))
        primitives.append(np.stack([int_curl,int_u]))
        pole.append(np.stack([d0,d0p]))
        del patch,d
    def peak(key):
        rows=[r[key] for r in data]
        bad=[x for x in rows if x[0] is None]
        return bad[0] if bad else max(rows,key=lambda z:z[0])
    report=dict(subdivisions=subdiv,raw=peak("raw"),corrected=peak("corrected"),
        minimum_jacobian=min(r["minimum_jacobian"] for r in data),
        raw_minimum_jacobian=min(r["raw_minimum_jacobian"] for r in data),
        relative_norm=max(r["relative_norm"] for r in data),curl=max(r["curl"] for r in data),
        waist_error=max(r["waist_error"] for r in data),pole_angle=max(r["pole_angle"] for r in data),
        pole_angle_derivative=max(r["pole_angle_derivative"] for r in data))
    return report,y,np.concatenate(primitives,axis=2),np.concatenate(pole,axis=1)

def analytic_audit():
    u=np.linspace(.01,.99,231);a=np.linspace(0,1.7,231);l=np.pi/2
    s=l*(1-u);rr=np.sin(s);height=np.cos(s)
    n=np.column_stack([np.cos(a),np.sin(a),0*a])
    t=np.column_stack([-np.sin(a),np.cos(a),0*a])
    ez=np.array([0.,0.,1.])
    X=rr[:,None]*n+height[:,None]*ez
    Xa=rr[:,None]*t
    Xu=-l*height[:,None]*n+l*rr[:,None]*ez
    Xaa=-rr[:,None]*n
    Xau=-l*height[:,None]*t
    Xuu=-l*l*X
    class G:
        def jets(self,h):return np.stack([X,Xa,Xu,Xaa,Xau,Xuu]),None,None
    class Reverse:
        def __call__(self,r,order=0):return np.zeros((len(r),0))
    class P:
        cfg={"start_K":1.}
        K=1.
        unit_delta=-np.ones(len(u))
        pole_mask=np.zeros(len(u),dtype=bool)
        reverse_spline=Reverse()
        g=G()
        base=np.stack([height,0*u,l*rr,0*u,0*u,-l*l*height])
        z=1.
        unit=np.zeros((6,len(u)))
        ops=[np.zeros((len(u),0)) for _ in range(6)]
        def split(self,x):return np.array([1.]),np.array([]),np.array([])
        def profile(self,A,b,v,d=0):
            if d==0:return 1-v*v
            if d==1:return -2*v
            if d==2:return -2+0*v
            return 0*v
    d=gn.fields(P(),np.array([]))
    err,orientation=metric(d,np.ones(len(u)),np.zeros(len(u)))
    row=dict(relative_norm=float(np.max(abs(d["Q"]/d["W0"]-1))),
        curl=float(np.max(abs(d["curl"]))),spectrum=float(np.max(err)),
        orientation=float(np.max(abs(orientation-1))))
    assert row["relative_norm"]<1.e-9 and row["curl"]<1.e-8 and row["spectrum"]<1.e-7
    driver.w.a.s.log("ROUND_CAP_ANGLE_AUDIT",**row)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    file=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(file.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    v=np.load(file,allow_pickle=False);seed=v["seed"];x=v["X"]
    w.a.install();w.a.install_patch()
    analytic_audit()
    cfg.update(cfg["schedule"][-1])
    integrals=driver.g.Integrals(cfg);integrals.B=v["B"];integrals.axes=v["axes"].tolist()
    if "physical_times" in v or "physical_times" in cfg:
        import r940_fit_all_three_registered_gram_components_with_the_integrated_actual_angle_jacobian as reg
        cfg["physical_times"]=v["physical_times"].tolist() if "physical_times" in v else cfg.get("physical_times",[0.,1.])
        cfg["scalar_times"]=v["scalar_times"].tolist() if "scalar_times" in v else cfg.get("scalar_times",[0.,.5,1.])
        w.Family=reg.LocalFamily
    times=np.array(cfg["inspect_times"]);family=driver.Family(cfg,times,seed,integrals)
    angles=np.unique(np.r_[0.,np.pi/2,(np.arange(cfg["inspect_angles"])+.379)/cfg["inspect_angles"]*np.pi/2])
    rows=[]
    for i,t in enumerate(times):
        local,lam,J,M,err=family.physical(x,i)
        levels=[analyze(cfg,seed,local,float(t),angles,n) for n in cfg["radial_subdivisions"]]
        comparison=[]
        for j in range(len(levels)-1):
            factor=cfg["radial_subdivisions"][j+1]//cfg["radial_subdivisions"][j]
            assert np.max(abs(levels[j][1]-levels[j+1][1][::factor]))<1.e-12
            difference=np.max(abs(levels[j][2]-levels[j+1][2][:,::factor]),axis=(1,2)).tolist()
            comparison.append(difference)
        file=out/f"actual-angle-{i}.npz"
        np.savez_compressed(file,local=local,X=x,seed=seed,B=integrals.B,axes=np.array(integrals.axes),
            y=levels[-1][1],angles=angles,primitive=levels[-1][2],pole=levels[-1][3],time=t,
            cutoff=cfg["polar_cutoff"],cutoff_coordinate=cfg.get("cutoff_coordinate","area_radius"))
        row=dict(time=float(t),levels=[q[0] for q in levels],primitive_refinement=comparison,
            root=lam.tolist(),root_residual=err.tolist(),
            root_singular=float(np.linalg.svd(M,compute_uv=False)[-1]),
            sha=hashlib.sha256(file.read_bytes()).hexdigest())
        rows.append(row);driver.w.a.s.log("ACTUAL_CURL_MATERIAL_METRIC",**row)
        (out/"actual-material-angle.json").write_text(json.dumps(rows))
if __name__=="__main__":main()
