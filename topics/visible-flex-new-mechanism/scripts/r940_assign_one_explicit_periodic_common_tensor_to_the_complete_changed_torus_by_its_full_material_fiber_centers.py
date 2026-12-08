"""Choose a fixed C4 target tensor on the actual composite torus; keep its binary64 coefficients as an independent mathematical input."""
from pathlib import Path
import hashlib
import json
import numpy as np
from scipy.ndimage import spline_filter
import geometry as E
import center

def spans(G,target):
    Q=np.linalg.inv(np.linalg.cholesky(target))
    z=np.linalg.eigvalsh(Q@G@Q.swapaxes(-1,-2))
    return float(max((1-z[...,0]).max(),(z[...,1]-1).max())),float(abs(np.log(z)).max())
def main():
    src=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    parent=np.load(src/'actual-diameter-torus-shape-registration-and-target.npz')
    C=parent['controls'];w=E.World(src);g=E.grid(81,73,0.)
    ts=np.unique(np.r_[np.arange(65)/64,np.arange(7)/6])
    fields=np.stack([E.Registered(w,t,E.hats(t)@C,g).G for t in ts],axis=1)
    targets=[];lower=0.;upper=0.;stats=[]
    for i in range(0,len(fields),84):
        z=fields[i:i+84]
        h,v=center.solve(z,stages=((24.,.012),(110.,.0025),(550.,.0005),(2100.,.0001)))
        rad=v['log_upper'];targets.append(h*np.cosh(rad)[:,None,None])
        lower=max(lower,float(np.max(v['unrestricted_log_lower'])));upper=max(upper,float(rad.max()))
        stats.append(float(np.max(v['grad_norm'])))
    target=np.concatenate(targets)
    z=target[:,[0,0,1],[0,1,1]].reshape(81,73,3)
    net=np.stack([spline_filter(q,order=5,mode='grid-wrap') for q in z.transpose(2,0,1)],axis=-1)
    pos=np.linalg.eigvalsh(net[:,:,[0,1,1,2]].reshape(81,73,2,2))
    if pos.min()<=0:raise ArithmeticError('control matrices lost positivity')
    file=out/'actual-single-quintic-common-metric-controls.bin';file.write_bytes(net.astype('<f8').tobytes())
    report=dict(target_sha256=hashlib.sha256(file.read_bytes()).hexdigest(),coefficient_min=float(pos.min()),coefficient_max=float(pos.max()),
                fit_times=len(ts),fit_sites=len(fields),fiber_lower_ordinary=float(np.tanh(lower)),
                fiber_upper_ordinary=float(np.tanh(upper)),max_center_gradient=max(stats))
    # Separate material cells and all additional temporal midpoints.
    h=E.grid(61,77,.391);Ta=E.Basis(h.y,81,73,0).jets(net)[:,0];Ta=Ta[:,[0,1,1,2]].reshape(-1,2,2)
    best=[0.,0.];x=None
    for t in np.sort(np.r_[ts,(ts[1:]+ts[:-1])/2]):
        V=E.Registered(w,t,E.hats(t)@C,h).G;p=spans(V,Ta)
        if p[0]>best[0]:x=float(t)
        best=np.maximum(best,p)
    report.update(held_times=2*len(ts)-1,held_material=len(h.y),max_relative=float(best[0]),max_log=float(best[1]),peak_phase=x)
    (out/'single-spline-target-numeric-verification.json').write_text(json.dumps(report,indent=1))
    print('one explicit common matrix field for the actual two-spline torus',report,flush=True)
if __name__=='__main__':main()
