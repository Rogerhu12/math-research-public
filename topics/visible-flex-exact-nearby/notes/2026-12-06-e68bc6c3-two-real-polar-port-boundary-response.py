"""Export full reflected numerical angular traces and the two-boundary nonlinear Jacobian.
No radial metric parameter is varied. The large derived JSON is local solver input.
"""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.sparse.linalg import splu

p=Path(__file__).with_name(Path(__file__).name.replace("boundary-response","positive-dirichlet"))
sp=importlib.util.spec_from_file_location("two_port_full_response",p)
middle=importlib.util.module_from_spec(sp);sp.loader.exec_module(middle)


def export_response(obj,angles=1024):
    run=obj.solve()
    if run["achieved"]<1:raise ValueError(("partial continuation",run["achieved"]))
    x=obj.x;n=obj.n;m=obj.m;e=obj.width
    if obj.full:raise ValueError("the fast exported transform uses aligned reflection axes")
    _,jac=obj.residual(x,1.,True)
    rhs=np.zeros((len(x),2*n));rhs[m*e:m*e+2*n]=np.eye(2*n)
    dx=splu(jac).solve(rhs)
    dphys=dx[:-1].reshape(m+1,e,2*n)
    G=np.vstack([dphys[0,n:],dphys[-1,n:],dx[-1:]])
    v=x[:-1].reshape(m+1,e)
    js=np.arange(1,n)
    output_angles=np.arange(angles)*2*np.pi/angles
    dst=np.sin(np.pi*js[:,None]*js[None,:]/n)*(2/n)
    lift=np.sin(output_angles[:,None]*js[None,:])@dst
    Pleft=lift@v[0,n:];Pright=lift@v[-1,n:]
    # Q and P on the right use the common increasing middle orientation.
    # For the aligned orientation the original upper outward P is its negative.
    shift=np.pi if getattr(obj,'export_swap',False) else 0.
    ql=middle.periodic(obj.lower["q"],output_angles)
    qr=middle.periodic(obj.upper["q"],output_angles+shift)+x[-1]
    return dict(summary=run,phiConvention="phi=4*theta; full 1024 sampled phi over [0,2*pi)",
                m=m,n=n,phiQ=((np.arange(n)+.5)*np.pi/n).tolist(),
                phiP=(np.arange(1,n)*np.pi/n).tolist(),
                qL=ql.tolist(),pL=Pleft.tolist(),qR=qr.tolist(),pR=Pright.tolist(),
                G=G.tolist(),smallMean=x[-1],
                matrixDescription="Input concatenates both physical Q profiles at phiQ; right input includes the known angular phase and no meridian sign. Output concatenates delta pL,delta pR at phiP and delta upper mean correction. The upper outward predicted P is -pR with phase undone. Use a sine series to extend output to the full period.")


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("lower");ap.add_argument("upper");ap.add_argument("output")
    ap.add_argument("--n",type=int,default=96);ap.add_argument("--m",type=int,default=80)
    for key,val in (("peak",5.),("power",12.),("left",.025),("right",.04),("skew",0.)):
        ap.add_argument("--"+key,type=float,default=val)
    ap.add_argument("--swap",action="store_true")
    ap.add_argument("--metric-log-controls",default=None,help="JSON list of coefficients or a path to that list on Chebyshev nodes excluding the two endpoints")
    a=ap.parse_args()
    obj=middle.Band(middle.helper.read_port(a.lower),middle.helper.read_port(a.upper),a.peak,a.power,a.left,a.right,
                    a.n,a.m,a.swap,a.skew)
    if a.metric_log_controls is not None:
        from scipy.interpolate import CubicSpline
        v=a.metric_log_controls
        pars=np.array(json.loads(v if v.strip().startswith('[') else Path(v).read_text()))
        x=(1-np.cos(np.linspace(0,np.pi,len(pars)+2)))/2
        b=CubicSpline(x,np.r_[0,pars,0.],bc_type='natural')((np.arange(obj.m)+.5)/obj.m)
        k=obj.rad['k']*np.exp(np.clip(b,-7.,7.))
        mp=Path(__file__).with_name(Path(__file__).name.replace("boundary-response","metric-response"))
        msp=importlib.util.spec_from_file_location("polar_metric_response",mp)
        met=importlib.util.module_from_spec(msp);msp.loader.exec_module(met)
        met.metric_from_cells(obj,k)
        obj.qrot=np.sqrt(1-obj.rad['uNodes']**2)
    obj.export_swap=a.swap
    result=export_response(obj)
    Path(a.output).write_text(json.dumps(result,separators=(',',':')))
    summary=result['summary']
    print(json.dumps({k:summary[k] for k in ['n','m','rmsP','meanQError','peakOnRadialCells','codazziDiscreteResidual','wMax','scaleUpper']}))

