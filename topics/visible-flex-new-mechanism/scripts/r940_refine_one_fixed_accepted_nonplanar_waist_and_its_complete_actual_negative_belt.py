"""Refine one fixed retained nonplanar waist and its entire actual negative belt.

The raw base tangent, 16 control fields and six correction fields are fixed
trigonometric functions from the retained2048 samples. The accepted theta,
quarter-chord targets, center, phase, material clock and belt width stay fixed.
Only quadrature/Fourier resolution and RK4 steps change. No prior optimizer
or prior coarse belt march is repeated.
"""
from pathlib import Path
import argparse,hashlib,json,time
import numpy as np
from scipy.signal import resample
import waist as wa
import belt

def derivative(n):
    omega=2j*np.pi*np.fft.fftfreq(n,d=belt.PERIOD/n)
    def ds(x):
        return np.fft.ifft(np.fft.fft(x,axis=0)*omega.reshape((-1,)+(1,)*(x.ndim-1)),axis=0).real
    return ds

def primitive(x):
    n=len(x);w=2j*np.pi*np.fft.fftfreq(n,d=belt.PERIOD/n)
    w[n//2]=0;ok=abs(w)>0
    z=np.fft.fft(x,axis=0);out=np.zeros_like(z)
    out[ok]=z[ok]/w[ok,None]
    return np.fft.ifft(out,axis=0).real

class FixedRetainedRawCurve:
    def __init__(self,original,saved):
        self.base=original["initial_state"].copy()
        self.s=original["s"].copy();self.n=len(self.s)
        self.eta=float(saved["material_shift"]);self.theta=saved["waist_coefficients"].copy()
        self.controls=saved["raw_tangent_controls"].copy()
        self.maker=wa.FourMarks(self.base,self.s,self.eta,derivative(self.n))
        self.Q=self.maker.Q.copy();self.target=self.maker.target.copy()
        self.anchor=-.5*np.sum(self.target,axis=0)

    def evaluate(self,n):
        ds=derivative(n);s=np.arange(n)*belt.PERIOD/n
        base=resample(self.base,n,axis=0)
        rawT=resample(self.base[:,5:8],n,axis=0)
        C=primitive(rawT);C+=self.anchor-wa.shift(C,self.eta)[0]
        base[:,2:5]=C;base[:,5:8]=rawT
        maker=wa.FourMarks(base,s,self.eta,ds)
        maker.Q=resample(self.Q,n,axis=1)
        maker.target=self.target.copy()
        variation=np.zeros_like(base)
        variation[:,5:8]=np.einsum("nim,m->ni",resample(self.controls,n,axis=0),self.theta)
        initial,check=maker.make(variation,1.)
        markers=wa.shift(initial[:,2:5],self.eta)[::n//4]
        expected=np.vstack((self.anchor,self.anchor+self.target[0],-self.anchor,-self.anchor-self.target[0]))
        check["actual_fixed_mark_error"]=float(np.max(np.linalg.norm(markers-expected,axis=1)))
        check["fixed_targets"]=self.target.tolist()
        return initial,ds,s,check

    def save(self):
        np.savez_compressed("out/fixed-retained-raw-curve-functions.npz",
            base_tangent_samples=self.base[:,5:8],raw_controls=self.controls,
            correction_functions=self.Q,waist_coefficients=self.theta,
            quarter_chord_targets=self.target,anchor=self.anchor,material_shift=self.eta,
            s=self.s,period=belt.PERIOD,phase=.025,width=wa.WIDTH)

def main(cfg):
    started=time.perf_counter();Path("out").mkdir(exist_ok=True)
    belt.D=wa.D;belt.WIDTH=wa.WIDTH
    original=np.load("actual-hard.npz")
    saved=np.load("joint_previous/actual-joint-waist-cap-state.npz")
    fixed=FixedRetainedRawCurve(original,saved)
    fixed.save()
    coarse,_,_,coarse_curve=fixed.evaluate(fixed.n)
    restored=float(np.max(abs(coarse-saved["initial_state"])))
    if restored>float(cfg["retained_initial_gate"]):
        raise ArithmeticError(("The fixed raw functions do not reproduce the retained actual curve",restored))
    restoration=dict(coarse_initial_state_difference=restored,old_belt_march_repeated=False,
        four_mark_error=coarse_curve["actual_fixed_mark_error"],
        fixed_theta_norm=float(np.linalg.norm(fixed.theta)),raw_grid=fixed.n)
    print("ACTUAL_FIXED_RAW_CURVE_RESTORED",json.dumps(restoration),flush=True)
    rows=[];previous=None
    for setting in cfg["refinements"]:
        n=int(setting["nodes"]);steps=int(setting["steps"])
        initial,ds,s,curve=fixed.evaluate(n)
        terminal,_,snap=wa.march(initial,steps,ds,monitor=True)
        metrics=[x["summary"] for x in snap]
        jets=np.asarray([x["jets"] for x in snap])
        actual=np.asarray([x["actual_six"] for x in snap])
        state=np.asarray([x["state"] for x in snap])
        row=dict(nodes=n,steps=steps,curve=curve,
            maximum_actual_gram=max(x["gram"] for x in metrics),
            maximum_actual_curvature=max(x["peak"] for x in metrics),
            minimum_actual_support=min(x["support"] for x in metrics),
            maximum_frame_and_jet_residual=np.max([x["frame_and_jet_residual"] for x in metrics],axis=0).tolist(),
            retained_coarse_terminal_difference=float(np.max(abs(terminal[::n//fixed.n]-saved["state"]))),
            diagnostics=metrics)
        if previous is not None:
            ratio=n//previous["nodes"]
            if ratio*previous["nodes"]!=n:raise ValueError("Refinement nodes are not nested")
            difference=actual[:,::ratio]-previous["actual"]
            row["successive_actual_six_difference"]=np.max(np.linalg.norm(difference,axis=3),axis=(0,1)).tolist()
            row["successive_initial_state_difference"]=float(np.max(abs(initial[::ratio]-previous["initial"])))
            row["successive_terminal_state_difference"]=float(np.max(abs(terminal[::ratio]-previous["terminal"])))
        np.savez_compressed(Path("out")/("actual-retained-joint-waist-"+str(n)+".npz"),
            s=s,v=np.asarray([x["v"] for x in snap]),phase=.025,material_shift=fixed.eta,
            initial_state=initial,state=terminal,jets=jets,actual_six=actual,
            N=np.asarray([x["normal"] for x in snap]),states=state,
            waist_coefficients=fixed.theta,quarter_correction=np.asarray(curve["correction"]),
            raw_base_samples=fixed.base[:,5:8],raw_control_samples=fixed.controls,
            raw_correction_samples=fixed.Q,quarter_chord_targets=fixed.target,
            full_raw_function_definition="Fixed real trigonometric interpolants through the retained2048 raw samples; unit normalization and six exact quarter-integral constraints.")
        rows.append(row)
        previous=dict(nodes=n,actual=actual,initial=initial,terminal=terminal)
        Path("out/actual-fixed-waist-refinement-progress.json").write_text(
            json.dumps(dict(restoration=restoration,rows=rows),indent=2)+"\n")
        print("ACTUAL_FIXED_WAIST_REFINED",json.dumps(row),flush=True)
    summary=dict(restoration=restoration,rows=rows,seconds=time.perf_counter()-started,
        prior_optimization_steps_repeated=0,prior_2048_belt_marches_repeated=0,
        fixed_material_metric="dv^2+cosh(.18v)^2 ds^2",width=wa.WIDTH,phase=.025,
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        scope="One explicitly fixed continuous raw-curve ansatz and accepted parameters, refined through the entire actual belt. The six correction roots solve the same fixed quarter-integral equations. This is not an entire-cap or all-phase completion.")
    Path("out/actual-fixed-waist-refinement-summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    print("ACTUAL_FIXED_WAIST_REFINEMENT_FINAL",json.dumps(summary),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--config",type=Path,required=True)
    args=p.parse_args();main(json.loads(args.config.read_text()))
