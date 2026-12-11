"""Full terminal phase and signed weighted landmark lower bounds on the returned finite Hu worlds."""
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar


def module(name,path):
    from importlib.util import spec_from_file_location,module_from_spec
    s=spec_from_file_location(name,path);m=module_from_spec(s);s.loader.exec_module(m);return m


def fixed_anchors(depth,na):
    theta=np.arange(na)*2*np.pi/na;e=np.c_[np.cos(theta),np.sin(theta)]
    return np.r_[np.c_[1.06*e,np.zeros(na)],np.c_[1.06*e,-(depth+.58)*np.ones(na)],
                 np.c_[.5*e,-(depth+.58)*np.ones(na)]]


class PhaseData:
    def __init__(self,F,rad,c,depth,nangles=36):
        self.nr=20;self.na=nangles
        rings=np.unique(np.r_[.016,.04,np.linspace(.055,1.02,self.nr),.29,.38,.47,.55])
        self.rings=rings;self.nr=len(rings)
        self.theta=np.arange(nangles)*2*np.pi/nangles
        # Only actual positions are needed; construct the basis in batches to bound memory.
        y=[]
        for r in np.array_split(rings,4):
            P=F.Fields(rad,r,self.theta,15,6)
            y.append(P.world(c,False)[0].reshape(len(r),nangles,3))
        y=np.concatenate(y)
        self.fc=np.fft.fft(y,axis=1)/nangles;self.ks=np.fft.fftfreq(nangles)*nangles
        high=np.abs(self.ks)>7.5
        self.spectral_tail=float(np.max(np.abs(self.fc[:,high,:])))
        self.fc[:,high,:]=0
        self.fixed=fixed_anchors(depth,12)
        self.P=np.r_[y.reshape(-1,3),self.fixed]
    def points(self,phi):
        a=self.theta+phi
        y=np.einsum('nkd,ku->nud',self.fc,np.exp(1j*self.ks[:,None]*a[None,:])).real
        s,c=np.sin(phi),np.cos(phi)
        y=y@np.array([[c,-s,0],[s,c,0],[0,0,1]])
        return np.r_[y.reshape(-1,3),self.fixed]


def base_moments(x,y):
    return np.c_[x,y,np.sum(x*x+y*y,axis=1),(y[:,:,None]*x[:,None,:]).reshape(-1,9)]


def pose(z,sg):
    x,y=z[:3],z[3:6];v=z[6]-x@x-y@y
    C=z[7:].reshape(3,3)-np.outer(y,x)
    u,s,vh=np.linalg.svd(C)
    sgn=sg*np.linalg.det(u@vh)
    R=(u*np.array([1.,1.,sgn]))@vh
    return max(0.,v-2*(s[0]+s[1]+sgn*s[2])),R,x-y@R


def optimal_bound(X,Y,sg,niter,initial=None):
    M=base_moments(X,Y)
    if initial is None:
        w=np.full(len(X),1/len(X))
    else:w=initial.copy()/np.sum(initial)
    z=w@M;bst=-1.;best=w.copy();upper=math.inf
    for it in range(niter):
        val,R,b=pose(z,sg)
        d=np.sum((Y@R+b-X)**2,axis=1)
        upper=min(upper,float(d.max()))
        if val>bst:bst=val;best=w.copy()
        if d.max()-val<2e-9:break
        j=int(np.argmax(d));active=np.where(w>1e-11)[0];i=active[np.argmin(d[active])]
        # Pair exchanges preserve feasibility. A full Frank-Wolfe step can recruit another support.
        d1=M[j]-z;d2=M[j]-M[i]
        candidates=[]
        for col,dz,limit in [(0,d1,1.),(1,d2,w[i])]:
            if limit<=1e-12:continue
            def objective(t):return -pose(z+t*dz,sg)[0]
            res=minimize_scalar(objective,bounds=(0,limit),method='bounded',
                                options={'xatol':max(1e-12,limit*1e-8),'maxiter':32})
            t=float(res.x)
            if objective(limit)<objective(t):t=limit
            candidates.append((-objective(t),col,t,dz))
        value,col,t,dz=max(candidates,key=lambda a:a[0])
        if value<val-1e-12:break
        z+=t*dz
        if col==0:w*=1-t;w[j]+=t
        else:w[i]-=t;w[j]+=t
        if it%20==19:z=w@M
    val,R,b=pose(best@M,sg)
    upper=min(upper,float(np.max(np.sum((Y@R+b-X)**2,axis=1))))
    return math.sqrt(max(0,val)),math.sqrt(max(0,upper)),best


def phase_price(field,phi,niter,start=None):
    X,Y=field.P,field.points(phi)
    ans=[optimal_bound(X,Y,s,niter,None if start is None else start[i]) for i,s in enumerate([1,-1])]
    return min(v[0] for v in ans),[v[0] for v in ans],[v[1] for v in ans],[v[2] for v in ans]


def search(field):
    # Reuse actual weights along the same phase circle and refine several distinct starting angles.
    data=[];warm=None;M=48
    for phi in np.arange(M)*2*np.pi/M:
        lo,sg,up,w=phase_price(field,phi,25,warm)
        data.append([lo,phi,sg,up,w]);warm=w
    best=max(data,key=lambda x:x[0])
    seeds=[r for r in data if r[0]>0 and r[0]>=max(q[0] for q in data
            if abs((q[1]-r[1]+np.pi)%(2*np.pi)-np.pi)<=2*np.pi/M*1.01)-1e-12]
    for seed in sorted(seeds,key=lambda x:-x[0])[:5]:
        _,p,_,_,w=seed
        for _ in range(3):
            def objective(s):
                Y=field.points(s);T=base_moments(field.P,Y)
                return -min(pose(x@T,sg)[0] for x,sg in zip(w,[1,-1]))
            sol=minimize_scalar(objective,bounds=(p-3*np.pi/M,p+3*np.pi/M),
                                method='bounded',options={'xatol':1e-6})
            p=float(sol.x);v,sg,up,w=phase_price(field,p,120,w)
            if v>best[0]:best=[v,p,sg,up,w]
    return best


def main(api,source,art,out):
    F=module('physical_finite',api);P=module('height_ports',source);rad=F.Radial(P)
    stages=[]
    if (path:=next(art.rglob('hard-feasible-physical-hu-worlds.json'),None)) is not None:
        rr=json.loads(path.read_text())
        for ix in set([0,len(rr)//3,len(rr)*2//3,len(rr)-1]):
            row=rr[ix];c=np.load(path.parent/row['archive'])['coefficient']
            stages.append(('hard-%03d'%ix,c,.78))
    if (path:=next(art.rglob('finite-physical-hu-disks.json'),None)) is not None:
        rr=json.loads(path.read_text())
        for row in rr[:3]:stages.append(('finite-%02d'%row['stage'],np.array(row['coefficient']),.42))
    if not stages:raise ValueError('Original world not available')
    saved=[]
    for key,c,H in stages:
        field=PhaseData(F,rad,c,H)
        lo,phi,sg,up,w=search(field)
        d=dict(key=key,phi=phi,signed_lower=sg,signed_marker_bank_upper=up,full_material_lower=lo,
               discarded_mode_absolute_peak=field.spectral_tail,physical_marks=len(field.P),
               positive_support=np.where(w[0]>1e-8)[0].tolist(),negative_support=np.where(w[1]>1e-8)[0].tolist())
        np.savez_compressed(out/(key+'-physical-marked-witness.npz'),theta=field.theta,rings=field.rings,phi=phi,
                            first=field.P,terminal=field.points(phi),positive_weights=w[0],negative_weights=w[1],
                            coefficient=c)
        saved.append(d);(out/'returned-true-phase-landmark-bounds.json').write_text(json.dumps(saved,indent=2))
        print('TRUE FREE PHASE MARKED WORLD',json.dumps({k:v for k,v in d.items() if 'support' not in k}),flush=True)


if __name__=='__main__':
    api,src,art,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True,parents=True);main(api,src,art,out)
