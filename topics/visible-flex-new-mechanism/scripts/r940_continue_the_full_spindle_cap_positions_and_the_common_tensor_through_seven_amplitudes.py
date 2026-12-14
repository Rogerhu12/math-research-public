"""Continue a free initial and seven finite amplitudes on the full material disk.

Each stage fits five physical positions and checks nine on a finer independent
mesh. The angular and polar Cartesian regularity comes from the imported full
sphere. The original equatorial witness is retained at the final amplitude.
"""
import argparse
import hashlib
import json
import numpy as np
import torch
from scipy.interpolate import BSpline
import r940_free_actual_spindle_return_positions_in_both_latitudes_and_on_the_complete_polar_cap as base
from r940_free_actual_spindle_return_positions_in_both_latitudes_and_on_the_complete_polar_cap import MovingCap,Sphere,array,cap

def extent(pts):
    p=pts.detach().reshape(-1,3)
    x=p[:,0];other=p[:,1:].square().sum(-1)
    left=float(x.min());right=float(x.max())
    for it in range(22):
        q=(left+right)/2
        index=int(((x-q).square()+other).argmax())
        if x[index]>q:left=q
        else:right=q
    return (left+right)/2

def remake(args,k,amp,ang,pr):
    times=np.linspace(0,amp,4*k+1)
    actual=np.unique(np.r_[times,.5])
    m=MovingCap((args.ns-1)*k+1,(args.nv-1)*k+1,actual,args.m,args.n)
    ids=[int(np.argmin(abs(actual-t))) for t in times]
    return Sphere(m,ang,pr,args.radial,args.angle,ids)

def transport(c,ratio):
    knots=np.r_[[0.]*3,[0,.5,1],[1.]*3]
    spl=BSpline(knots,c.detach().numpy(),3)
    t=np.linspace(0,1,5)
    z=spl(np.minimum(1,ratio*t))
    z+=np.minimum(np.maximum(ratio*t-1,0),.55)[:,None,None]*spl(1.,nu=1)[None]
    return array(np.linalg.solve(BSpline.design_matrix(t,knots,3).toarray(),z.reshape(5,-1)).reshape(c.shape))

def main(args):
    base.HARD=args.hard
    cap.COMMON_RADIUS=args.radius;cap.SHARED_SHAPE=args.shape;cap.FLAT=args.flat;cap.LOGSPAN=5.
    torch.set_num_threads(2);data=np.load(args.start);ang=array(data["angular"]);pr=array(data["parameters"])
    control=torch.zeros(5,3,args.radial*args.angle)
    reports=[];old=0.
    for amp in [.04,.10,.22,.40,.65,.82,1.]:
        mods=[remake(args,k,amp,ang,pr) for k in (1,2)]
        control=torch.nn.Parameter(transport(control,amp/old) if old else control)
        opt=torch.optim.Adam([control],lr=.00065)
        for it in range(args.steps+1):
            if it in (0,args.steps):
                tests=mods[1].audit(control)
                with torch.no_grad():p=mods[1].position(control)[0][0]
                cx=extent(p)
                rad=float(torch.linalg.vector_norm(p-array([cx,0,0]),dim=-1).max())
                report=dict(amp=amp,step=it,rows=tests,initial_enclosing_radius=rad)
                print("CAP_CONTINUATION",json.dumps(report),flush=True);reports.append(report)
            if it==args.steps:break
            if it in (args.steps//2,3*args.steps//4):opt.param_groups[0]["lr"]*=.5
            opt.zero_grad();cost=mods[0].loss(control,it%12==0,.40)
            cost.backward();torch.nn.utils.clip_grad_norm_([control],20);opt.step()
        old=amp
    fn="free-spindle-cap.npz";np.savez_compressed(fn,control=control.detach().numpy())
    open("free-spindle-cap.json","w").write(json.dumps(dict(source_sha=hashlib.sha256(open(args.start,"rb").read()).hexdigest(),
          control_sha=hashlib.sha256(open(fn,"rb").read()).hexdigest(),args=vars(args),reports=reports),indent=2))
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ["m","n","ns","nv","steps","radial","angle"]:p.add_argument("--"+k,type=int,required=True)
    for k in ["radius","shape","flat","hard"]:p.add_argument("--"+k,type=float,required=True)
    p.add_argument("--start",required=True)
    main(p.parse_args())
