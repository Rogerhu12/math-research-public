"""True physical checks independent of every material map on the corrected support family."""
from pathlib import Path
import hashlib,json,sys
import numpy as np
from scipy.optimize import minimize
import r940_solve_the_common_area_potential_directly_on_the_full_horizontally_convex_moving_sphere as physical

def values(cfg,h,t,y,a):
    C,O,B=physical.support(cfg,t,y,a)
    H,U,A,V,W,D=np.stack([q@h for q in O[:6]])+B[:6]
    L=np.pi/2
    Y=np.repeat(y,len(a));Z=cfg["height"]*np.sin(L*Y)
    zu=cfg["height"]*L*np.cos(L*Y)
    speed=np.hypot(U,zu);c=zu/((H+D)*speed);b=W/speed
    tau=(-U*L**2*Z-V*zu)/speed**3
    t22=tau+c*b*b
    curvature=(.5*abs(c+t22)+np.hypot(.5*(c-t22),c*b))
    return np.stack([np.sqrt(H*H+A*A+Z*Z),curvature,abs(tau),c])

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    file=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(file.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    data=np.load(file,allow_pickle=False)
    h=data["restored"]
    y=np.unique(np.r_[0.,physical.s.hits(np.array(cfg["knots"]),np.linspace(.025,.975,11)),.99999])
    a=np.linspace(0,np.pi/2,177);rows=[]
    for j in range(33):
        t=j/32;H=(h[j//2]+h[(j+1)//2])/2
        r=np.zeros((4,3))
        for v in np.array_split(y,9):
            X=values(cfg,H,t,v,a)
            for i,x in enumerate(X):
                key=np.argmax(x);k,l=divmod(int(key),len(a))
                if x[key]>r[i,0]:r[i]=[x[key],v[k],a[l]]
        if j in [0,16,32]:
            for i in [0,1,2]:
                def fun(p):return -float(values(cfg,H,t,np.array([p[0]]),np.array([p[1]]))[i,0])
                p=minimize(fun,r[i,1:],bounds=[(0.,.999999),(0.,np.pi/2)],method="Nelder-Mead",
                    options=dict(maxiter=120,xatol=1.e-11,fatol=1.e-13))
                if -p.fun>r[i,0]:r[i]=[-p.fun,*p.x]
        rows.append(dict(t=t,radius=r[0].tolist(),curvature=r[1].tolist(),meridian=r[2].tolist(),transverse=r[3].tolist()))
    first=rows[0]["radius"][0]
    worst=max(rows,key=lambda r:r["curvature"][0])
    summary=dict(initial_diameter=2*first,axis_gap_ratio=cfg["gap"]/(2*first),
        actual_focal_lower_sample=first*worst["curvature"][0]/5,worst=worst,initial=rows[0],last=rows[-1])
    file=out/"physical-focal-size.json";file.write_text(json.dumps(dict(summary,checks=rows)))
    physical.s.log("ACTUAL_CORRECTED_FOCAL_SCALE",**summary,sha=hashlib.sha256(file.read_bytes()).hexdigest())
if __name__=="__main__":main()
