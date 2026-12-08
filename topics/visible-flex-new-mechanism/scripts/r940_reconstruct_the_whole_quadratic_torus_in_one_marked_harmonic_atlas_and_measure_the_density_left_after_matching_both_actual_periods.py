"""Use one harmonic torus atlas for the actual area-normalized moving physical surfaces and price its remaining scalar density."""
from pathlib import Path
import json
import numpy as np
from scipy.ndimage import spline_filter
from scipy.optimize import least_squares
import geometry as E
from affine_prior import D,baseworld
import quadratic_physical as qp
from joint_all import signed_witness
from newton_shapes import eval_period

def wrapcoef(a,n,m):
    a=a.reshape(n,m,-1);return np.stack([spline_filter(a[:,:,i],order=5,mode='grid-wrap') for i in range(a.shape[-1])],axis=-1)
def grid(n,m,s=0.):
    return np.stack(np.meshgrid((np.arange(n)+s)/n,(np.arange(m)+s)/m,indexing='ij'),axis=-1)
def norm(x):return np.linalg.norm(x,axis=-1)
def transpose(x):return x.swapaxes(-1,-2)
def blend(t,ts,co):
    j=np.clip(np.searchsorted(ts,t,side='right')-1,0,len(ts)-2);a=(t-ts[j])/(ts[j+1]-ts[j]);return (1-a)*co[j]+a*co[j+1]
def pull(chart,z):
    n,m=chart.shape[:2];x=z.copy()
    for i in range(30):
        field=E.Basis(x,n,m,1).jets(chart);K=np.eye(2)+transpose(field[:,1:3]);res=x+field[:,0]-z
        cost=abs(res).max(1)
        if cost.max()<8e-12:return x,K
        dx=np.linalg.solve(K,res[...,None])[...,0];left=cost>2e-12
        for alpha in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
            ids=np.flatnonzero(left)
            if not len(ids):break
            u=x[ids]-alpha*dx[ids];rr=u+E.Basis(u,n,m,0).jets(chart)[:,0]-z[ids]
            take=abs(rr).max(1)<cost[ids];x[ids[take]]=u[take];left[ids[take]]=False
        if left.any():raise ArithmeticError('harmonic atlas inverse did not separate '+str(cost.max()))
    raise ArithmeticError('material inversion limit')

class Master:
    def __init__(self,p):
        self.w=E.World(p);self.C=np.load(p/'actual-diameter-torus-shape-registration-and-target.npz')['controls']
        self.first=np.load(p/'complete-shape-first-offset-affinities.npz')
        self.q=np.load(p/'ambient-quadratic-physical-torus-and-periods.npz')
    def physical(self,t,x,need):
        b=blend(t,self.first['times'],self.first['coeff']);c=blend(t,self.q['times'],self.q['coeff'])
        W=E.Basis(x,81,73,2).jets(self.w.controls(t)[0])+E.Basis(x,8,10,2).jets((E.hats(t)@self.C)[:240].reshape(8,10,3))
        return qp.warped(c,qp.prepare(W,b),need)
    def phase(self,t,z):
        n,m=99,109;raw=grid(n,m).reshape(-1,2)
        X,T=self.physical(t,raw,False);L=np.eye(3)
        for _ in range(7):
            H,J,U=eval_period(T,L,(n,m));v=H[0,:2]
            if t==0:self.H=v.copy()
            if max(abs(v-self.H))<1.5e-12:break
            dx=np.linalg.lstsq(J,self.H-v,rcond=1e-12)[0];L=(np.eye(3)+np.tensordot(dx,D,axes=1))@L
        if t==0:self.A0=U.density.mean()
        scale=np.sqrt(self.A0/U.density.mean())
        chart=wrapcoef(U.U.reshape(-1,2)-raw,n,m)
        x,K=pull(chart,z)
        P,T,N,II,_,_,_=self.physical(t,x,True)
        normal=N@np.linalg.inv(L);den=norm(normal);II=scale*II/den[:,None,None]
        X=P@L.T*scale;T=T@L.T*scale;Ki=np.linalg.inv(K)
        Tz=transpose(Ki)@T;G=Tz@transpose(Tz);rho=np.sqrt(np.linalg.det(G))
        # A period-one harmonic chart has conductivity H, so G/rho approaches H^{-1}.
        Q=np.linalg.cholesky(H);con=transpose(Q)@G@Q/rho[:,None,None]
        cur=np.linalg.inv(np.linalg.cholesky(T@transpose(T)));kap=np.linalg.eigvalsh(cur@II@transpose(cur))
        return X,G,rho,[float(abs(np.linalg.eigvalsh(con)-1).max()),float(np.linalg.det(K).min()),float(abs(kap).max()),float(max(abs(v-self.H)))],L,chart
def sample(c,z,d=0):return E.Basis(z,*c.shape[:2],d).jets(c)
def covlower(X,Y):
    a=X-X.mean(0);b=Y-Y.mean(0);V=(b.T@a)/len(a);U,s,W=np.linalg.svd(V);sg=np.linalg.det(U@W)
    tot=np.mean((a*a+b*b).sum(1))
    return [float(np.sqrt(max(0.,tot-2*(s[0]+s[1]+sig*sg*s[2])))) for sig in (1,-1)]
def normalize_density(z):
    e=np.exp(z-z.max());return np.log(e/e.mean())
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);obj=Master(p)
    n,m=81,89;source=grid(n,m).reshape(-1,2)
    ts=np.unique(np.r_[np.arange(65)/64,np.arange(7)/6,obj.q['times']]);allx=[];allrho=[];other=[];Ls=[];charts=[]
    for i,t in enumerate(ts):
        x,G,r,diag,L,k=obj.phase(t,source)
        allx.append(wrapcoef(x,n,m));allrho.append(wrapcoef(np.log(r),n,m));other.append(diag);Ls.append(L);charts.append(k)
        if i%16==0:print('actual harmonic world atlas',i,t,diag,flush=True)
    xs=np.array(allx);rs=np.array(allrho);z=grid(39,43,.293).reshape(-1,2);x0=sample(xs[0],z)[:,0]
    l0=normalize_density(sample(rs[0],z)[:,0,0])
    # Select a single continuous lift of the material-translation gauge for the whole trajectory.
    candidates=[]
    for a in np.arange(-8,9)/17:
        for b in np.arange(-8,9)/17:
            h=np.array([a,b]);xe=sample(xs[-1],z+h)[:,0];l=normalize_density(sample(rs[-1],z+h)[:,0,0])
            m0=covlower(x0,xe);candidates.append((np.sqrt(np.mean((l-l0)**2)),min(m0),a,b))
    chosen=[]
    for price,low,a,b in sorted(candidates,key=lambda x:(-x[1],x[0]))[:12]+sorted(candidates)[:25]+sorted([q for q in candidates if q[1]>.30*2.665])[:10]:
        delta=np.array([a,b]);fin=sample(xs[-1],z+delta)[:,0]
        witnesses=[signed_witness(x0,fin,s)['lower']/2.66478 for s in (1,-1)]
        chosen.append([min(witnesses)<.302,price,min(witnesses),a,b,witnesses])
    best=min(chosen,key=lambda a:(a[0],a[1] if not a[0] else -a[2]));shift=np.array(best[3:5]);rows=[];densities=[]
    for t,c in zip(ts,rs):
        f=normalize_density(sample(c,z+t*shift)[:,0,0]);densities.append(f)
        rows.append([t,float(np.max(abs(f-l0))),float(np.sqrt(np.mean((f-l0)**2)))])
    d=np.array(densities);span=np.ptp(d,axis=0)
    out=dict(physical_times=len(ts),maximum_chart_conductivity_error=float(max(np.array(other)[:,0])),
             minimum_forward_chart_det=float(min(np.array(other)[:,1])),maximum_physical_kappa=float(max(np.array(other)[:,2])),
             maximum_numerical_actual_period_residual=float(max(np.array(other)[:,3])),
             selected_end_translation=shift.tolist(),two_signed_witnesses=best[5],sampled_logdensity_span=float(span.max()),
             density_only_free_center_ordinary=float(np.tanh(.5*span.max())),density_rms_span=float(np.sqrt(np.mean(span*span))),all=rows)
    np.savez_compressed(o/'quadratic-harmonic-world-and-log-density-charts.npz',times=ts,world=xs,logdensity=rs,linear=Ls,shift=shift)
    # Every raw material phase uses the same count and periodic gauge here.
    np.array(charts).astype('<f8').tofile(o/'quadratic-harmonic-forward-material-controls.bin')
    print('complete checked moving harmonic material and remaining scalar density', {k:v for k,v in out.items() if k!='all'},flush=True)
    (o/'complete-harmonic-world-and-density-audit.json').write_text(json.dumps(out,default=lambda v:v.item()))
if __name__=='__main__':main()
