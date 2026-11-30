"""Compare both sides of the four edges against the original height field, including one-sided second derivatives."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson

def diff(v,x,count):
    # All grid points receive an independent local interpolation derivative.
    # On the two end traces the same stencil goes one-sided into the relevant field.
    h=x[1]-x[0];n=len(x);out=np.empty_like(v)
    for j in range(n):
        start=max(0,min(j-count//2,n-count));ix=np.arange(start,start+count)
        vander=np.array([(ix-j).astype(float)**k for k in range(count)])
        weights=np.linalg.solve(vander,np.eye(count)[1])/h
        out[...,j]=v[...,ix]@weights
    return out

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--work',type=Path,required=True)
    d=ap.parse_args().work;o=json.loads((d/'angular-pull.json').read_text());source=o['seq']
    with np.load(d/'angular-state.npz') as f:
        r,theta,u,p,v=(f[k] for k in ('r','theta','u','p','u_theta'))
    P=np.array([a['pcoef'] for a in source]);Q=np.array([a['qcoef'] for a in source]);m=np.arange(2,49,2)
    E,Ep,Kg=[np.asarray([a[k] for a in source]) for k in ('E','Ep','K')]
    cs=np.cos(theta[:,None]*m);sn=np.sin(theta[:,None]*m)
    oldp=cs@P[:,1:].T+P[:,0];oldv=sn@Q.T
    mid=len(r)//2;mean=cumulative_simpson(P[:,0],x=r,initial=0)
    oscill=(cs*(-1/m))@Q.T
    mean+=u[0,mid]-mean[mid]-oscill[0,mid]
    u0=mean[None,:]+oscill
    rt=lambda z:diff(z,r,7);th=lambda z:diff(z.T,theta,5).T
    fresh=dict(u=u,p=p,v=v,rr=rt(p),rt=rt(v),tr=th(p),tt=th(v))
    old=dict(u=u0,p=oldp,v=oldv,rr=rt(oldp),rt=rt(oldv),tr=(-sn*m)@P[:,1:].T,tt=(cs*m)@Q.T)
    selected={'theta_start':(0,slice(None)),'theta_end':(-1,slice(None)),
              'r_low':(slice(None),0),'r_high':(slice(None),-1),
              'r_low_first_free':(slice(None),2),'r_high_first_free':(slice(None),-3),
              'heldout':(slice(None),abs(r-o['center'])<=.00023)}
    def gap(a,b,idx):return float(np.max(np.abs((a-b)[idx])))
    gaps={edge:{k:gap(fresh[k],old[k],idx) for k in old} for edge,idx in selected.items()}
    def determinant(z):
        B=z['tt']+r*z['p']/E;A=z['rr']-Ep*z['p']/(2*E);C=z['rt']-z['v']/r
        D=E*(1-z['v']**2/r**2)-z['p']**2
        return (A*B-C*C-Kg*r*r*D)/(r*r*E*E)
    physics={edge:{key:float(np.max(abs(determinant(z)[idx]))) for key,z in [('original',old),('angular',fresh)]}
             for edge,idx in selected.items()}
    receipt=dict(scope='Four edges of the local physical height window. The radial boundaries and points two nodes inwards are recorded separately. These are height Cauchy and second-derivative data.',edge_height_jet_sup_gaps=gaps,edge_unprojected_darboux=physics)
    (d/'four-edges.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps(receipt))
if __name__=='__main__':main()
