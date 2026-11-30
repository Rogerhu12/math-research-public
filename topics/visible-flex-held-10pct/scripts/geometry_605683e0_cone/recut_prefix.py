"""True physical meridian ending on the R130 plateau and a material-angle warm field."""
import json
import math
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline, PPoly

import cauchy


def install(short):
    """Keep the archived initial turn and continue its constant slope down to the new cut."""
    import f6curve_bidirectional_bridge as bridge
    import fixed_metric_mode3_flow as flow
    short.install()
    original = bridge.DirectionalBridge

    class ConeBridge(short.ShortBridge):
        def __init__(self, cut, start):
            self.cut, self.astart, self.at = cut, float(start), float(cut["radius"])
            self.w, self.wr, self.sigma = cut["backgroundSlope"], cut["backgroundSecond"], -1.
            spec = cut["_prefix_bridge"]
            if not (.239999999999999 < self.at < .240000000000001 and self.w > 0 and self.wr == 0 and spec["curvature"] == 4):
                raise ValueError("Different new physical cut")
            self.peak = self.pt = math.atan2(1., self.w)
            self.eps = self.ps = self.L3 = 0.
            self.L1 = 1.5*self.peak/spec["curvature"]
            self.g, self.gw = np.polynomial.legendre.leggauss(64)
            turn_drop = self.L1*self.integral(np.array([1.]), 0)[0]
            self.L2 = (self.astart-self.at-turn_drop)/math.sin(self.peak)
            if self.L2 <= 0:
                raise ValueError("Plateau has no physical length")
            self.L = self.L1+self.L2
            self.breakpoints = np.array([0., self.L1, self.L])
            self.min_angle, self.max_angle, self.parameters = 0., self.peak, dict(spec)

        def angle(self, s):
            u = np.clip(np.asarray(s, float)/self.L1, 0., 1.)
            return self.peak*u*u*(3-2*u), 6*self.peak*u*(1-u)/self.L1

        def profile(self, s):
            s = np.atleast_1d(np.asarray(s, float))
            drop = self.L1*self.integral(np.clip(s/self.L1, 0., 1.), 0) + np.clip(s-self.L1, 0., self.L2)*math.sin(self.peak)
            p, dp = self.angle(s)
            return self.astart-drop, -np.sin(p), -np.cos(p)*dp

    def factory(cut, a_start=1.):
        if cut.get("_prefix_bridge", {}).get("kind") == "cone_605683e0_v1":
            return ConeBridge(cut, a_start)
        return original(cut, a_start)

    bridge.DirectionalBridge = factory
    flow.DirectionalBridge = factory


def warm(obj, archive_fixed, tensor, port_report, height, nodes):
    from curve_stable_prefix_bvp import load_checkpoint
    from fixed_metric_mode3_bvp import merge_profile_mesh
    from hashlib import file_digest
    def sha(p):
        with Path(p).open("rb") as f:
            return file_digest(f, "sha256").hexdigest()
    if sha(archive_fixed) != cauchy.FIXED or sha(tensor) != cauchy.TENSOR:
        raise ValueError("Warm source identities differ from R130")
    rec = load_checkpoint(archive_fixed)
    report = json.loads(Path(port_report).read_text())
    if report["tensor_sha256"] != cauchy.TENSOR or report["fixed_sha256"] != cauchy.FIXED:
        raise ValueError("Cut comes from another field")
    m, i = report["material"], report["index"]
    s0, old_end = report["native_s"], rec["meridian_length"]
    chart = rec["chart"]
    spline = CubicSpline(chart["knots"], chart["values"], bc_type=((1,0.),(1,chart["final_derivative"])))
    warp = 3*rec["warp_reference_q"]
    pp = PPoly.construct_fast(np.asarray(rec["pp_coefficients"]), np.asarray(rec["mesh"]), extrapolate=False, axis=1)
    par = np.asarray(rec["parameters"]).copy()
    par[0] = math.log(rec["actual_primary_amplitude"]/obj.seed_support_amplitude)
    if not np.array_equal(obj.pscale, rec["central_correction_scales"]):
        raise ValueError("New problem changed the prescribed amplitude coordinates")
    f = obj.flow(par[0])
    x = merge_profile_mesh(np.linspace(0,1,nodes), np.unique(np.r_[obj.chart_breaks, obj.inverse_chart(np.array([s0]),par[0])]))
    ss,_ = obj.chart(x,par[0])
    N = obj.nt
    B,_,_ = f.basis(N)
    y = np.empty((obj.n,len(ss)))
    modes = 2*np.arange(1,obj.M+1)
    u = 2*np.pi*np.arange(4096)/4096
    with np.load(tensor) as data:
        q,_,_,_,_,d,_,_,tjet,cjet=cauchy.section(data["jets"],np.r_[0,data["even"]],data["odd"],i,u)
    ur=tjet[0];vr=cjet[0]
    strip=math.hypot(1,m["w"]);R0=m["r0"]*strip
    th0=u-.5*m["E0"]*np.sin(2*u)
    for j,s in enumerate(ss):
        geo=f.geo(np.array([s]),N)
        target=geo["theta"][0]
        if s <= s0:
            sn=s/old_end;cut=np.clip((sn-.75)/.25,0.,1.)
            e=warp*spline(sn)*(1-cut**3*(10-15*cut+6*cut**2))
            psi=target.copy()
            for _ in range(24):
                correction=(psi-e*np.sin(2*psi)/2-target)/(1-e*np.cos(2*psi))
                psi-=correction
                if np.max(abs(correction)) < 2e-14:break
            if np.max(abs(psi-e*np.sin(2*psi)/2-target))>1e-13:
                raise ValueError("Old material-angle inversion failed")
            phase=psi[:,None]*modes;co,si=np.cos(phase),np.sin(phase)
            v=rec["gauge_amplitude"]*pp(s)
            R=v[0]+co@v[1:obj.M+1];T=si@v[obj.M+1:2*obj.M+1];Z=co@v[2*obj.M+1:]
            value=np.column_stack((R*np.cos(psi)-T*np.sin(psi),R*np.sin(psi)+T*np.cos(psi),Z))
        else:
            radius=f.profile(np.array([s]))[0][0];R=radius*strip
            v=R0*vr-np.sqrt(R**2-(R0*ur)**2)
            theta=th0+strip*np.arctan2(ur*v,R0-vr*v)
            if abs(theta[0])>1e-13 or np.min(np.diff(theta))<=0:
                raise ValueError("Cone inverse is not a physical angle chart")
            theta[0]=0.
            position=q+d*v[:,None]
            interp=CubicSpline(np.r_[theta,2*np.pi],np.vstack((position,position[0])),axis=0,bc_type="periodic")
            value=interp(np.mod(target,2*np.pi))-geo["pos"][0]
            value[:,2]-=np.mean(value[:,2])
        y[:,j]=f.project(value[None,:,:],B)[:,0]/obj.q
    correction=obj.initial(par)-y[:,0]
    cutoff=f.Tu/2
    y+=correction[:,None]*np.maximum(0,1-ss/cutoff)[None,:]**3
    H=obj.bridge.sigma*obj.q*y[obj.iz:,-1]
    discrepancy=float(np.max(abs(H-np.asarray(height))))
    if discrepancy>=1e-13:
        raise ValueError("Finite warm endpoint differs from the actual cone Cartesian height: "+str(discrepancy))
    margin=min(float(np.min(f.frame(ss[j:j+12],obj.q*y[:,j:j+12])["margin"])) for j in range(0,len(ss),12))
    return x,y,par,dict(nodes=len(x),angular=N,meridian_length=f.end,cone_start=s0,cut_radius=f.profile(np.array([f.end]))[0][0],
                        recomputed_H=H.tolist(),H_difference=discrepancy,sampled_Frenet_margin=margin,
                        source_tensor_sha256=cauchy.TENSOR,source_fixed_sha256=cauchy.FIXED)
