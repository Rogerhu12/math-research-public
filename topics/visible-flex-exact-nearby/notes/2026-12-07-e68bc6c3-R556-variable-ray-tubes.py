"""Continue every incident complex ray with latitude-dependent tube widths."""
import sys,json,math
from pathlib import Path
import numpy as np
def main(p):
    rows=json.loads((p/'metric.json').read_text())
    grids=sorted((float(f.stem.removeprefix('tube-')),np.load(f)) for f in p.glob('tube-*.npy'))
    rr=[v for v,_ in grids];T=np.array([x for _,x in grids])
    if not len(rr) or not np.all(np.isfinite(T)) or np.min(T[:,:,5:])<=0:raise ValueError("incomplete root-to-root radial tubes")
    nr=[i for i,a in enumerate(rows) if a['r']>=6.230920331077978-4.52e-10]
    def gate(inc,save=False):
        # For |Im x_N|<=inc the exact Mobius transform at launch has
        # |Im y_N|<=2 atanh((1+a)/(1-a) tanh(inc/2)) < 2.512*inc in this range.
        r0=next((i for i,r in enumerate(rr) if 2.512*inc<r),None)
        if r0 is None:return None
        q=max(T[r0,nr,4]);gain=0.;smax=0.;wmax=0.;qmax=0.
        for reverse in (True,False):
            walk=range(len(rows)-1,-1,-1) if reverse else range(len(rows))
            for t in walk:
                h=T[0,t,0];sgn=-1 if reverse else 1
                for level,r in enumerate(rr):
                    i,dt=T[level,t],h*(1+2e-13)+2e-15
                    loggain=gain+dt*max(0.,sgn*i[1 if reverse else 2])*(1+1e-13)+2e-15
                    predicted=inc*q*math.exp(loggain)*i[3]*(1+2e-12)+2e-15
                    if predicted<r-2e-13:
                        gain=loggain;smax=max(smax,predicted);wmax=max(wmax,r)
                        if not reverse and t==len(rows)-1:qmax=predicted
                        break
                else:return None
        return dict(input=inc,supMaterialImag=smax,widestTube=wmax,northEndImag=qmax,logGain=gain)
    lo,hi=0.,.035
    for _ in range(32):
        m=(lo+hi)/2
        if gate(m) is None:hi=m
        else:lo=m
    if lo<=0:raise ValueError("no complete material tube")
    print("R556_VARIABLE_RAY_DOMAIN "+json.dumps(gate(lo*(1-1e-10))),flush=True)
if __name__=='__main__':main(Path(sys.argv[1]))
