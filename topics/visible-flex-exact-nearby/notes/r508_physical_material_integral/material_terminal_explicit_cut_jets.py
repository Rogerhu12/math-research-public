"""Read the actual two endpoint jets of the explicit meridian candidate."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from r596_full_physical_trial_load import design,actual_slopes_guard

def run(root):
    head=json.loads(next(root.rglob("directional-head.json")).read_text())
    grid=np.asarray(head["grid"])
    assert head["state"]=="27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203"
    y,p,q,par=design(root,grid,head["anchor"]);ep,eq=actual_slopes_guard(grid,y,head["anchor"])
    trace=next(root.rglob("values.npy")).parent;trial=next(root.rglob("selected-first.npy")).parent
    meta=json.loads((trial/"summary.json").read_text());s=float("2.171e-7")
    dg=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
    assert dg(trace/"values.npy")==meta["traceSHA"]
    for key in ("selected-first.npy","selected-second.npy"):assert dg(trial/key)==meta["files"][key]
    target=[np.load(k,mmap_mode="r")[[0,-1]] for k in (trace/"values.npy",trial/"selected-first.npy",trial/"selected-second.npy")]
    params=np.array(meta["parameter"])
    if params.shape!=(2,3):raise ValueError("scaled trial columns")
    W=np.array([[1,1,1],[-s,0,s],[1,-.5,0],[0,2,0],[0,-.5,1]])
    c=np.zeros((2,3,355,3));e=np.zeros_like(c)
    param=par.T@W-params
    for side,i,k in ((0,0,0),(1,-1,1)):
        for j,(v,r) in enumerate(((y[i],0.),(p[i,k],ep[i,k]),(q[i,k],eq[i,k]))):
            c[side,j,:47]=v@W;e[side,j,:47]=r@abs(W) if np.ndim(r) else 0.
            e[side,j,:47]+=3e-14*(abs(v)@abs(W))+1e-170
            e[side,j]+=2e-14*(abs(c[side,j])+abs(target[j][side]))+1e-165
            c[side,j]-=target[j][side]
    # Restrict the quadratic Bernstein family to the actual control interval.
    a=(1-float("1.715474e-7")/s)/2-2e-12;b=1-a
    T=np.array([[(1-x)*(1-y),x*(1-y)+y*(1-x),x*y] for x,y in ((a,a),(a,b),(b,b))]).T
    rr=(e@abs(T)+3e-14*(abs(c)@abs(T)))*(1+1e-9)+1e-165;c=c@T
    pmax=(abs(param)@T).max(axis=1)*(1+1e-9)+1e-26
    n=3*np.arange(355)
    def bounds(R,s,o,d):
        return np.max(np.sum((R**(n/3)*n**d)[:,None]*(abs(c[s,o])+rr[s,o]),axis=0))*(1+2e-9)
    summaries=[]
    for side in (0,1):
        w=(.01831563,.00973327)[side];D=(.000712,.000128)[side];dm=(.000698,.0001255)[side]
        g=1.235*pmax[0]/16 if side else 0.
        U=bounds(1.01,side,0,2)/dm
        mean=np.max(abs(c[side,0,0])+rr[side,0,0])/2.09**2
        # R597 (15),(16), with E-1<2.00001*g. Charts at the original
        # regular traces satisfy the same .003 normalized input hypotheses.
        u1=1.00001*U+2.00001*g*.001182
        m1=1.00001*mean+2.00001*g*.500802
        ps=1.00001*(.529*u1+1.002*m1)+2.00001*g*2.01+46*max(U,mean,g)**2
        old=(2e-16,2e-18)[side]
        gap=old+bounds(1.01,side,1,0)+D*ps
        summaries.append(dict(raw=[[bounds(R,side,i,j) for i,j in ((0,0),(0,1),(0,2),(1,0),(1,1),(2,0))] for R in (1.,1.01,1.04)],U=U,mean=mean,gamma=g,slopeGap=gap,normalized=gap/w**2))
    np.savez_compressed(root/"explicit-cut-jets.npz",center=c,radius=rr,controlRange=np.array([a,b]),scaledParameterUpper=pmax)
    print(json.dumps(dict(state="two physical cut jets of explicit t - C2 response",cuts=summaries,scaledParameter=pmax.tolist(),
        data=dg(root/"explicit-cut-jets.npz"))),flush=True)
if __name__=="__main__":run(Path(sys.argv[1]))
