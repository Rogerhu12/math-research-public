"""Search real separator circles that price every cross material path, without prescribing how to fill them."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import minimize

Q=.8352;H=2.0048;R=.4699;HOLE=.9416;ELL=.9426
RROLL=.47005;TAU=.0001;SIDE=.0004;CENTER=.05
LO=.397;BUDGET=4.6499
def cap(p,u,t):
    p,u,t=np.broadcast_arrays(p,u,t)
    f=p*np.exp(1j*u)-p**3*np.exp(-1j*(4*t+3*u))/3
    X=np.stack((f.real,f.imag,H+p**2*np.cos(2*(t+u))),axis=-1)
    m=2*p/(1+p*p)
    N=np.stack((-m*np.cos(2*t+u),m*np.sin(2*t+u),(1-p*p)/(1+p*p)),axis=-1)
    return X,N
def norms(a):return np.linalg.norm(a,axis=-1)
def loss(s):
    a=np.minimum(1.,abs(s))
    return LO*(np.arcsin(a)-a)
def upper_labels():
    return np.r_[0,np.repeat(Q*np.array([.35,.67,1.]),24)],np.r_[0,np.tile(np.arange(24)*np.pi/12,3)]
def target(src,p,u):
    Y=src['lower']*1e-6;M=src['lower_normal']*1e-6
    M=M/norms(M)[:,None]
    high=np.zeros((len(p),len(Y)));hard=high.copy();tax=high.copy()
    for t in np.linspace(0,np.pi/2,129):
        X,N=cap(p,u,t)
        d=X[:,None,:]-Y[None,:,:]
        ds=norms(d);dirs=d/ds[:,:,None]
        chord=ds
        # Two additional rows are numerical tests. Only chord uses the global phase error.
        dvert=abs(d[:,:,2])+loss(N[:,2])[:,None]+loss(M[:,2])[None,:]
        along=ds+loss(np.sum(dirs*N[:,None,:],axis=-1))+loss(np.sum(dirs*M[None,:,:],axis=-1))
        high=np.maximum(high,chord)
        hard=np.maximum(hard,np.maximum(dvert,along))
    speed=np.hypot(4*p**3/3,2*p*p);acc=np.hypot(16*p**3/3,4*p*p)
    h=np.pi/256
    upp=np.sqrt(high**2+(2*(speed**2+5*acc)*h*h/8)[:,None])+1e-5
    return Y,M,upp,np.maximum(upp,hard),high
def diameter(rad,z):
    # Include all the physical separator balls in the oriented radial case and cover all old true hard
    # balls, using the simple entire-disk and entire-lid envelopes. The unknown connecting pieces
    # are deliberately absent from this test. Each center on the separator has radius rad-R.
    lower_xy=ELL+CENTER+(RROLL-R)+TAU
    lower_z=max(abs(z+R),abs(z+2*(RROLL+TAU)+SIDE-R))
    upper_xy=Q+Q**3/3+2*R*Q/(1+Q*Q)
    upper_z=max(abs(z-(H-Q*Q-R)),abs(z-(H+Q*Q)))
    return max(2*rad,np.hypot(rad-R+lower_xy,lower_z)+2*R,np.hypot(rad-R+upper_xy,upper_z)+2*R)
class Circle:
    def __init__(self,X,Y,needed,nt):
        self.X=X;self.Y=Y;self.needed=needed;self.nt=nt
        u=2*np.pi*np.arange(nt)/nt
        self.unit=np.stack([np.cos(u),np.sin(u)],axis=-1)
        self.U=self.unit@X[:,:2].T;self.L=self.unit@Y[:,:2].T
        self.ux=np.sum(X[:,:2]**2,axis=1);self.lx=np.sum(Y[:,:2]**2,axis=1)
        self.um=norms(X[:,:2]).max();self.lm=norms(Y[:,:2]).max()
        self.pairs=np.indices(needed.shape).reshape(2,-1).T
    def distances(self,rad,z):
        su=np.sqrt(rad*rad-2*rad*self.U+self.ux[None,:]+(z-self.X[:,2])**2)
        sl=np.sqrt(rad*rad-2*rad*self.L+self.lx[None,:]+(z-self.Y[:,2])**2)
        return su,sl
    def interp(self,rad):
        return (2*rad+rad**2*(1/(rad-self.um)+1/(rad-self.lm)))*(2*np.pi/self.nt)**2/8+2e-5
    def value(self,rad,z,rows=None):
        su,sl=self.distances(rad,z)
        ids=self.pairs if rows is None else rows
        v=np.full(len(ids),np.inf);theta=np.zeros(len(ids),int)
        # Block the outer product by stored pair indices to keep the working set small.
        for j in range(0,len(ids),1000):
            I=ids[j:j+1000];d=su[:,I[:,0]]+sl[:,I[:,1]];ix=np.argmin(d,axis=0)
            v[j:j+len(I)]=d[ix,np.arange(len(I))]
            theta[j:j+len(I)]=ix
        v-=self.needed[tuple(ids.T)]+self.interp(rad)
        return v,theta
def select(X,Y,needed):
    # Exchange active pairs on a coarse radius/height grid, then re-evaluate all 47,158.
    circ=Circle(X,Y,needed,64)
    chosen={(i,j) for i in range(73) for j in range(0,len(Y),35)}
    for r,z in ((1.9,.5),(2.,.60),(2.10,1.2),(2.25,.85),(2.18,1.50),(2.24,1.85),(2.1,2.00)):
        v,_=circ.value(r,z);ii=np.argpartition(v,100)[:100]
        chosen.update(map(tuple,circ.pairs[ii]))
    rows=np.array(sorted(chosen))
    trials=[]
    for r in np.linspace(1.88,2.32,23):
        for z in np.linspace(.45,1.95,31):
            D=diameter(r,z)
            if D>BUDGET:continue
            v,_=circ.value(r,z,rows);trials.append([v.min(),r,z,D])
    trials.sort(reverse=True)
    fine=Circle(X,Y,needed,256)
    keep=[]
    for _,r,z,D in trials[:8]:
        v,t=fine.value(r,z)
        ii=int(np.argmin(v));keep.append((float(v[ii]),r,z,D,*map(int,fine.pairs[ii]),int(t[ii])))
    return sorted(keep,reverse=True),rows
def main(inputfile,out):
    out.mkdir(exist_ok=True,parents=True)
    with np.load(inputfile) as data:
        p,u=upper_labels();X,N=cap(p,u,0);Y,M,chord,with_loss,plain=target(data,p,u)
    results={}
    for name,req in [('all-phase-chords',chord),('chords-and-sampled-tangent-gates',with_loss)]:
        best,active=select(X,Y,req)
        fine=Circle(X,Y,req,1024)
        tests=[(2.,.60),(best[0][1],best[0][2])]
        rows=[]
        for i,(r,z) in enumerate(tests):
            val,t=fine.value(r,z);ind=int(np.argmin(val))
            rec=dict(radius=r,height=z,hard_diameter_estimate=float(diameter(r,z)),gap=float(val[ind]),
                     upper=int(fine.pairs[ind,0]),lower=int(fine.pairs[ind,1]),crossing_angle_bin=int(t[ind]),
                     positive_pairs=int(np.sum(val>0)),all_pairs=int(len(val)),angle_bins=1024,
                     weak_ideal=(2*r-(Q-Q**3/3)-HOLE)**2+(H-Q*Q)**2-
                                ((HOLE-(Q-Q**3/3))**2+(H+Q*Q)**2))
            rows.append(rec);print('TRUE_HARD_PATH_SEPARATOR_DESIGN',name,rec,flush=True)
            np.savez_compressed(out/f'{name}-{i}.npz',target=req,path_surplus=val.reshape(req.shape),
                                theta_bin=t.reshape(req.shape),active_exchange=active)
        results[name]=dict(tests=rows,grid_finalists=best)
    (out/'summary.json').write_text(json.dumps(results))
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]))
