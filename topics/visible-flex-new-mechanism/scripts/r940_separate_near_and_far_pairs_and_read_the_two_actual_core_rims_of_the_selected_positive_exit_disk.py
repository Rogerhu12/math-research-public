"""Locate near/far ball and chord margins from the retained physical positive-exit disk."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.spatial.distance import cdist
from scipy.spatial import cKDTree

def minimum_by_separation(P, X, N, r, thresholds):
    rows=[dict(lower=thresholds[i],upper=thresholds[i+1],chord=np.inf,opposite=np.inf) for i in range(len(thresholds)-1)]
    for l in range(0,len(P),160):
        i=slice(l,l+160)
        delta=cdist(P[i],P)
        idx=np.searchsorted(thresholds,delta,side='right')-1
        ch=cdist(X[i],X);op=cdist(X[i]+r*N[i],X-r*N)
        for j,z in enumerate(rows):
            mask=idx==j
            if np.any(mask):
                for k,v in [('chord',ch),('opposite',op)]:
                    w=np.argmin(np.where(mask,v,np.inf))
                    a,b=np.unravel_index(w,mask.shape)
                    if v[a,b]<z[k]:
                        z[k]=float(v[a,b]);z[k+'_ids']=[l+int(a),int(b)]
    return [z for z in rows if np.isfinite(z['chord'])]

def rims(geo,ix,scale,H,rr):
    # sigma=-1 reverses vertical height while keeping the pole normal upward.
    s,u=geo['s'][ix],geo['u']
    A=np.diag([1.,1.,-1.]);X=scale*geo['six'][ix,0]@A;X[:,2]+=H
    N=-geo['frame'][ix,...,2]@A
    C=X-rr*N
    Cu=scale*geo['six'][ix,2]@A+rr*geo['Nu'][ix]@A
    Cuu=scale*geo['six'][ix,5]@A+rr*geo['Nuu'][ix]@A
    Cuuu=scale*geo['Fu3'][ix]@A+rr*geo['Nuuu'][ix]@A
    def cross(a,b):return a[:,0]*b[:,1]-a[:,1]*b[:,0]
    w=cross(C,Cu);v=np.linalg.norm(Cu[:,:2],axis=1)
    a=np.arange(len(u));sg=np.sign(w);origin=np.linalg.norm(C[:,:2],axis=1)
    # Opposite edge pairs, with nonlocal minima grouped by material separation.
    d=np.linalg.norm(C[:,None,:2]-C[None,:,:2],axis=-1)
    du=abs(a[:,None]-a[None]);du=np.minimum(du,len(a)-du)*2*np.pi/len(a)
    cuts=[.04,.1,.25,.5,1.,2.]
    return dict(s=float(s),scale=scale,R=rr,minimum_Nz=float(N[:,2].min()),minimum_rho=float(origin.min()),
                radial_winding=float(np.unwrap(np.arctan2(C[:,1],C[:,0])).ptp()/(2*np.pi)) if np.__version__.startswith('1.') else float(np.ptp(np.unwrap(np.arctan2(C[:,1],C[:,0])))/(2*np.pi)),
                polar_derivative=[float(w.min()),float(w.max())],horizontal_speed=[float(v.min()),float(v.max())],
                height=[float(C[:,2].min()),float(C[:,2].max())],nonlocal_projected_chords=[float(d[du>=t].min()) for t in cuts],
                projected_inflection_range=[float(cross(Cu,Cuu).min()),float(cross(Cu,Cuu).max())],
                third_norm_max=float(np.linalg.norm(Cuuu,axis=1).max()))

def main(root,dest):
    p=Path(root);out=Path(dest);out.mkdir(exist_ok=True,parents=True)
    g=np.load(p/'d025-c040-disk-and-jets.npz');cuts=g['selected_circles']
    all_report=[]
    for which,sl,H in [(2,2.5151701,4.6157441),(3,2.5198036,4.60295096)]:
        ix=cuts[which];rr=1/sl
        rgs=[rims(g,ix,sl,H,R) for R in (1.,1.001)]
        uu=g['u'][::2];rs=np.unique(np.r_[np.round(np.linspace(0,ix,39)).astype(int),ix])
        radii=g['P'][rs];Z=np.stack([radii[:,None]*np.cos(uu),radii[:,None]*np.sin(uu)],axis=-1)
        keep=np.ones(Z.shape[:2],dtype=bool);keep[0,1:]=False
        X=g['six'][rs,0,::2][keep];N=g['frame'][rs,::2,...,2][keep]
        thresholds=[.0000001,.01,.04,.08,.12,.20,.32,.55,.85,1.15,1.35,1.48,1.51,1.53,1.6,1.72,1.9,2.2,4.]
        spans=minimum_by_separation(Z[keep],X,N,rr,thresholds)
        for z in spans:
            z['chord_gap']=z['chord']-2*rr;z['opposite_gap']=z['opposite']-2*rr
        result=dict(which=which,physical_radius=rr,rim=rgs,separation_groups=spans);all_report.append(result)
        print('TRUE_RIM_AND_PAIR_RANGES',json.dumps(result,allow_nan=False),flush=True)
    (out/'d025-rim-and-physical-chord-split.json').write_text(json.dumps(all_report,indent=2,allow_nan=False))
if __name__=='__main__':main(*sys.argv[1:])
