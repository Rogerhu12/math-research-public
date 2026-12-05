"""Off-grid scalar shape, meridian turning and positional checks for midpoint trials."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_trapezoid, solve_ivp

path=Path(__file__).with_name("2026-12-06-e68bc6c3-amplitude-two-cap-matching.py")
spec=importlib.util.spec_from_file_location("matching",path)
matching=importlib.util.module_from_spec(spec)
spec.loader.exec_module(matching)


def rim(radius, height, slope, radial, E):
    theta=np.linspace(0,np.pi/2,4001)
    c, s=np.cos(2*theta),np.sin(2*theta)
    p=radial+slope*c
    t=-2*height*s
    tt=-4*height*c
    nz=np.sqrt(1-p*p/E-t*t/radius**2)
    speed=np.sqrt(radius**2-t*t)
    yaw=(1+radius*p*tt/(radius**2-t*t))/(np.sqrt(E)*nz)
    angle=cumulative_trapezoid(yaw,theta,initial=0)
    xhalf=np.trapezoid(speed*np.sin(angle),theta)
    yhalf=np.trapezoid(speed*np.cos(angle),theta)
    alpha=np.arcsin((radial+slope*np.array([1,-1]))/np.sqrt(E))
    return np.array([xhalf,yhalf]),alpha,float(angle[-1])


def check(z,cut=.36,start=.83,slope_clock=False):
    seed=solve_ivp(matching.seed_field,(.7,cut),[.12,1.057829067375143,.25,2.],
                   atol=2e-14,rtol=2e-12,method="DOP853").y[:,-1]
    f,a,b,E=seed
    left,alpha0,_=rim(cut,f,b,a,E)
    distance=np.sqrt(E)*(start-cut)
    left+=distance*np.cos(alpha0)
    height0=np.array([f,-f])+distance*np.sin(alpha0)
    state=np.asarray(z["x"])
    controls=np.asarray(z["u"])
    L=z["T"]
    m=(len(state)-3)//2
    nodes=np.linspace(0,L,len(controls))
    ticks=np.linspace(0,L,60*(len(controls)-1)+1)
    r,c=np.vstack([np.interp(ticks,nodes,row) for row in state[:2]])
    flow=np.interp(ticks,nodes,controls)
    kval=-flow/r if slope_clock else flow*np.sin(c)/r
    mlog=np.vstack([np.interp(ticks,nodes,row) for row in state[2:3+m]])
    mflow=np.vstack([np.interp(ticks,nodes,row) for row in state[3+m:]])
    alpha=[]
    for cos2 in (1,-1):
        C=np.exp(sum(v*cos2**i for i,v in enumerate(mlog)))
        alpha.append(alpha0[len(alpha)]+cumulative_trapezoid(kval/C,ticks,initial=0))
    alpha=np.array(alpha)
    half=left[:,None]+cumulative_trapezoid(np.cos(alpha),ticks,initial=0,axis=1)
    height=height0[:,None]+cumulative_trapezoid(np.sin(alpha),ticks,initial=0,axis=1)
    br=np.arccos(-c[-1]) if slope_clock else np.pi-c[-1]
    hu=z["h"]; ratio=z["hr"]; rr=r[-1]
    W=np.tan(br); hf=hu*(3-2/ratio); hb=-2*hu/(ratio*rr)
    right,ar,hu_yaw=rim(rr,hf,hb,W,1+W**2)
    angle_error=alpha[:,-1]-(np.pi-ar)
    axial_error=half[:,-1]-right
    height_error=(height[0,-1]-height[1,-1])+2*hf
    peak=0.;cmin=np.inf;at=None
    theta=np.linspace(0,np.pi/2,401)
    for j in range(0,len(ticks),40):
        sl=slice(j,j+40)
        phase=2*np.arange(1,m+1)[:,None]*theta
        C=np.exp(mlog[0,sl,None]+mlog[1:,sl].T@np.cos(phase))
        M=mflow[:,sl].T@np.sin(phase)
        A=(M*M+kval[sl,None])/C
        cur=(abs(A+C)+np.sqrt((A-C)**2+4*M*M))/2
        if peak<cur.max():
            k,i=np.unravel_index(np.argmax(cur),cur.shape)
            peak=float(cur[k,i]);at=[float(ticks[j+k]/L),float(theta[i])]
        cmin=min(cmin,float(C.min()))
    return dict(curvature_peak=peak,at=at,minC=cmin,
                angle_defects=angle_error.tolist(),half_width_defects=axial_error.tolist(),
                height_difference_defect=float(height_error),hu_quadrant_yaw_error=hu_yaw-np.pi/2,
                sampled_axis_maxima=half.max(axis=1).tolist(),
                sampled_height_range=[float(height.min()),float(height.max())])


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("input",type=Path)
    p.add_argument("--key")
    p.add_argument("--cut",type=float,default=.36)
    p.add_argument("--start",type=float,default=.83)
    p.add_argument("--slope-clock",action="store_true")
    a=p.parse_args()
    d=json.loads(a.input.read_text())
    print(json.dumps(check(d[a.key] if a.key else d,a.cut,a.start,a.slope_clock),sort_keys=True))
