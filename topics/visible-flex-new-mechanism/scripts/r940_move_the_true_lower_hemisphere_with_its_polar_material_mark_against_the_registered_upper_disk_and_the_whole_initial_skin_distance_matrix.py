"""Move a real spherical hard piece. Keep the initial surface and both material label sets fixed."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree
from scipy.spatial.distance import cdist
from scipy.spatial.transform import Rotation
from scipy.stats import qmc
from scipy.optimize import minimize
import plate,whole,tube
S=1.22;H=6.42;R=.98;O=np.array([0.,.62,0.]);ez=np.array([0.,0.,1.])
def norm(x):return np.linalg.norm(x,axis=-1)
def lower(nu,nl):
    q,v=plate.lower(nu,nl);return q-v*0.,v
def sphere_min(X,center,axis,radius):
    d=X-center;z=d@axis;sq=np.einsum('ij,ij->i',d,d);rad=np.sqrt(np.maximum(0.,sq-z*z))
    return np.where(z<0.,abs(np.sqrt(sq)-radius),np.hypot(z,rad-radius))
def upper(path,ns,nu,nt):
    tube.H=H;tube.S=S
    p,n,_=tube.upper(path,ns,nu,nt,0.)
    return p,n
def price_path(P,Q,V,g,tree):
    dp,ip=tree.query(P);dq,iq=tree.query(Q)
    dist=dijkstra(g,directed=False,indices=ip)
    return dist[:,iq]+(dp[:,None]+dq[None,:])*1.1
def mark_price(f0,f1,w):
    p=w@f0;q=w@f1
    C=np.einsum('wi,ij,ik->wjk',w,f0,f1)-p[:,:,None]*q[:,None,:]
    energy=w@(np.sum(f0*f0+f1*f1,axis=1))-np.sum(p*p+q*q,axis=1)
    return np.sqrt(np.maximum(0.,energy-2*np.linalg.svd(C,compute_uv=False).sum(axis=1)))
def hardmarks(P,Q,nu,nq):
    ids=[len(P)-nu+j*nu//4 for j in range(4)]
    lower_ids=[0]+[len(Q)-nq+j*nq//4 for j in range(4)]
    return np.vstack((P[ids],Q[lower_ids]))
def weights(n):
    a=[np.ones(n)/n]
    for low in (.025,.06,.12,.20,.32,.45):
        for f in (.35,.5,.65):
            w=np.zeros(n);w[:4]=np.array([f,1-f,f,1-f])*(1-low)/2;w[4]=low;a.append(w)
            w=w.copy();w[4]*=.2;w[5:]=.2*low;a.append(w)
    return np.stack(a)
def vertical_bound(m0,m1):
    high=np.argmax(m0[:4,2]);low=(high+1)%4
    z0=m0[low,2];A=m0[high,2]-z0
    b=min(norm(m0[0,:2]),norm(m0[1,:2]))
    # Both pairs have switched their heights at the last frame.
    if abs(m1[high,2]-z0)>1.e-8:return 0.
    gain=m1[4,2]-m0[4,2]
    def cut(d):
        right=A*(1+d)+b*np.sqrt(np.maximum(0.,1.-d*d))
        left=A+(1-d)*(z0+S)-gain
        return .5*np.minimum(left,np.minimum(right,2*A))
    return max(0.,float(np.max(cut(np.linspace(-1.,1.,96)))))
class Body:
    def __init__(self,path,mesh,ns,nu,nq,nl,nt):
        self.p,self.n=upper(path,ns,nu,nt);self.q,self.v=lower(nq,nl);self.nq=nq;self.nu=nu
        self.ts=np.linspace(0.,1.,nt)
        V=mesh['X'];G,_=whole.graph(V,mesh['faces']);self.U=price_path(self.p[0],self.q,V,G,cKDTree(V))
        self.ids=np.arange(len(self.q));self.m0=hardmarks(self.p[0],self.q,nu,nq);self.W=weights(len(self.m0))
    def display(self,k,pose,active=None,track=False):
        A=Rotation.from_rotvec(pose[3:]).as_matrix();C=O+pose[:3];q=C+S*self.v@A.T
        p=self.p[k];n=self.n[k];orient=A@ez
        if active is None:res=cdist(p,q)-self.U
        else:
            i,j=active.T;res=norm(p[i]-q[j])-self.U[i,j]
        price=float(np.max(res))
        specs=[(0,0,2*R)]+[(i,j,m*R) for i,j,m in tube.pairs]
        gaps=[float(np.min(sphere_min(p+i*R*n,C,orient,S+j*R)))-req for i,j,req in specs]
        if k==len(self.ts)-1:
            m1=hardmarks(p,q,self.nu,self.nq);lb=max(vertical_bound(self.m0,m1),float(mark_price(self.m0,m1,self.W).max()))
        else:lb=10.
        if not track:return np.r_[price,-np.array(gaps),2.999-lb]
        lowercent=C+(S-R)*self.v@A.T
        dmax=float(np.max(cdist(p-R*n,lowercent)))+2*R
        rows=np.dstack(np.unravel_index(np.argsort(res.ravel())[-20:],res.shape))[0] if active is None else active[np.argsort(res)[-20:]]
        return dict(ts=float(self.ts[k]),pose=pose.tolist(),path_deficit=price,signed_sphere=gaps,
                    marked_lower=lb,end_inner_diameter_lower=dmax,critical_rows=rows.tolist())
def objective(v):return float(np.max(v)+.08*np.max(v[:1])+.014*np.sum(np.maximum(v,0.)))
def run(path,src,part,out):
    m=np.load(src);B=Body(path,m,7,24,20,6,5);out=Path(out);out.mkdir(parents=True,exist_ok=True)
    lo=np.array([-3.6,-3.6,-.6,-2.8,-2.8,-3.2]);hi=np.array([3.6,3.6,4.6,2.8,2.8,3.2])
    pool=qmc.Sobol(6,scramble=True,seed=60406+part).random_base2(8);pool=np.vstack((np.zeros(6),lo+(hi-lo)*pool))
    k=4;records=[];active=set()
    for x in pool:
        val=B.display(k,x);records.append((objective(val),x.copy()));a=B.display(k,x,track=True)['critical_rows'];active.update(map(tuple,a[-4:]))
    raw0=B.display(k,np.zeros(6),track=True)
    selected=[];best=None
    for obj,x in sorted(records,key=lambda v:v[0]):
        if not selected or min(norm(x-y) for y in selected)>.7:selected.append(x)
        if len(selected)==5:break
    for it in range(3):
        work=np.array(sorted(active));candidates=[]
        for x in selected:
            def score(z):return objective(B.display(k,z,work))
            ans=minimize(score,x,method='Powell',bounds=list(zip(lo,hi)),
                     options={'maxiter':26,'maxfev':1000,'xtol':.0015,'ftol':.0006})
            z=ans.x;rr=B.display(k,z,track=True);active.update(map(tuple,rr['critical_rows']))
            candidates.append((objective(B.display(k,z)),z.copy(),rr))
        candidates.sort(key=lambda v:v[0]);selected=[v[1] for v in candidates[:3]];best=candidates[0]
        (out/f'working-{it}.json').write_text(json.dumps([v[2] for v in candidates],separators=(',',':')))
    # Distinct radial and angular grids use the saved actual embedding once for a new material path matrix.
    V=Body(path,m,14,48,40,11,9);z=best[1];held=[V.display(k,t*z,track=True) for k,t in enumerate(V.ts)]
    m1=hardmarks(V.p[-1],O+z[:3]+S*V.v@Rotation.from_rotvec(z[3:]).as_matrix().T,V.nu,V.nq)
    # Optimize the valid full-O(3) squared residual lower bound over a single common nonnegative weight simplex.
    w=V.W[np.argmax(mark_price(V.m0,m1,V.W))]
    fit=minimize(lambda w:-mark_price(V.m0,m1,w[None,:])[0],w,method='SLSQP',
                 constraints=[{'type':'eq','fun':lambda w:w.sum()-1}],bounds=[(0.,1.)]*len(w),
                 options={'maxiter':100,'ftol':1.e-12})
    ww=np.maximum(fit.x,0.);ww/=ww.sum();held[-1]['optimized_all_orthogonal_marked_lower']=float(mark_price(V.m0,m1,ww[None,:])[0])
    np.savez_compressed(out/'held-actual-lower-poses-and-initial-material-distances.npz',
      initial_P=V.p[0],P=V.p,N=V.n,v=V.v,U=V.U,source_marks=V.m0,
      end_marks=m1,weights=ww,final_pose=z,active=np.array(sorted(active)))
    summary=dict(part=part,coarse_baseline=raw0,chosen=best[2],held=held)
    (out/'whole-moving-lower-sphere.json').write_text(json.dumps(summary,separators=(',',':')))
    print('MOVING_LOWER_COMPARISON',json.dumps(dict(part=part,initial=raw0['path_deficit'],
        path=[q['path_deficit'] for q in held],sphere=[min(q['signed_sphere']) for q in held],
        final_marked=held[-1]['optimized_all_orthogonal_marked_lower'],axis_bound=held[-1]['marked_lower'],
        pose=z.tolist(),diam=held[-1]['end_inner_diameter_lower']),separators=(',',':')),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3]),Path(sys.argv[4]))
