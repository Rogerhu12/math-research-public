"""Search the actual opening by simultaneous coverage of a whole physical ball.

The numerical search proposes integer centers only. The recursive integer cover
is sufficient for a counterexample, and records its exact leaf counts separately.
"""
from pathlib import Path
from itertools import product
import json,gzip
import numpy as np
from scipy.spatial import cKDTree
from scipy.ndimage import binary_erosion
from scipy.optimize import differential_evolution,minimize
Q=100000; R=48200; L=97200
M=np.array([-672071,-15809357,13798040],np.int64)
O=np.array([800000,-19650000,5250000],np.int64)
path=Path('intake')
def read(name):
    f=path/name
    return np.loadtxt(f,dtype=np.int64,ndmin=2) if f.stat().st_size else np.empty((0,4),np.int64)
def rounded(z,d):
    return np.sign(z)*((np.abs(z)+d//2)//d)
def ballrows(xx,rr):
    return np.column_stack([xx,np.broadcast_to(rr,len(xx))])
def lattice(a):
    surf=a&~binary_erosion(a)
    inner=np.zeros_like(a);inner[::4,::4,::4]=a[::4,::4,::4]
    return (np.argwhere(surf|inner)-np.array(a.shape)//2)*2000
def normals(n):
    j=np.arange(n)+.5;z=2*j/n-1;t=j*np.pi*(3-np.sqrt(5));h=np.sqrt(1-z*z)
    return np.vstack([np.column_stack((h*np.cos(t),h*np.sin(t),z)),np.eye(3),-np.eye(3)])
class Sites:
    def __init__(self,banks,base):
        self.bank=[]; self.base=base
        for a in banks:
            for r in np.unique(a[:,3]):
                pts=np.unique(a[a[:,3]==r,:3],axis=0)
                if not len(pts):continue
                self.bank.append((pts,cKDTree(pts,balanced_tree=True),int(r)))
    def deficit(self,x):
        shape=x.shape[:-1];xx=x.reshape(-1,3);out=np.full(len(xx),1e20)
        for points,tr,r in self.bank:
            d,_=tr.query(xx);out=np.minimum(out,d-r)
        return out.reshape(shape)
    def witness(self,x,h):
        # Guesses may use floating KD. Every accepted squared-distance predicate
        # uses exact integer coordinates and the exact maximum over the cube.
        for pts,tr,r in self.bank:
            _,ids=tr.query(x,k=min(4,len(pts)))
            for i in np.atleast_1d(ids):
                delta=np.abs(pts[i]-x)+h
                if int(delta@delta)<r*r:return True
        return False
def group(x,err,base):
    # Retain the per-site outer position budget as a conservative radius bucket.
    e=1+(err+99)//100
    buckets=np.where(e<=2,2,np.where(e<=6,6,np.where(e<=20,20,np.where(e<=64,64,256))))
    if np.any(e>buckets):raise ValueError('site uncertainty exceeds assigned group')
    return ballrows(rounded(x-M,100),base-buckets)
def setup():
    a=np.fromfile(path/'cell.bin',np.uint8).reshape(195,195,195)
    if (a==3).sum()!=1297196:raise ValueError('core mask')
    mask=np.fromfile(next(path.glob('*.mask')) if any(path.glob('*.mask')) else path/'levels.bin',np.uint8).reshape(301,301,301)
    hard=read('hard-inner.txt');wing=read('registered-wing.txt');seam=read('true-seam.txt')
    x=np.row_stack([hard,wing,seam]);xyz=[];err=[]
    for j in range(21):
        xyz.append(rounded((20-j)*O+j*x[:,:3],20))
        err.append((j*x[:,3]+19)//20+1)
    core=Sites([ballrows(lattice(a==3),L),group(np.row_stack(xyz),np.concatenate(err),L)],L)
    b=read('hard-outer-samples.txt');s=read('true-outer-edges.txt');g=read('true-gamma.txt')
    z=rounded(243*b[:,:3]+2*hard[:len(b),:3],245)
    ez=(243*b[:,3]+2*hard[:len(b),3]+244)//245+2
    gamma=Sites([ballrows(lattice((mask&16)>0),2*R),group(np.row_stack([b[:,:3],s[:,:3]]),np.r_[b[:,3],s[:,3]],2*R+800),group(np.row_stack([z,g[:,:3]]),np.r_[ez,g[:,3]],2*R)],2*R)
    if np.any(np.array([r for _,_,r in core.bank])<=0):raise ValueError('negative containment radius')
    print('actual_sites_and_ball_radii',[(len(p),r) for p,t,r in core.bank],[(len(p),r) for p,t,r in gamma.bank],flush=True)
    return core,gamma
def samples(n=64):
    return np.row_stack([np.zeros(3),R*normals(n),R*.55*normals(max(8,n//3))])
def score(a,c,g,s):
    xx=a[:,None,:]+s[None,:,:]
    return np.column_stack([np.max(b.deficit(xx),1) for b in [c,g]])
def initial(c,g):
    raw=np.row_stack([np.fromfile(f,'<i4').reshape(-1,11) for f in sorted(path.glob('actual-boundary-*.bin'))])
    assert len(raw)==54660
    allpts=np.row_stack([a for a,tr,r in c.bank])
    tt=cKDTree(allpts)
    yl=np.floor_divide(raw[:,:3],1200)
    u,ind=np.unique(yl,axis=0,return_index=True);rows=raw[ind];rng=np.random.default_rng(375)
    if len(rows)>800:rows=rows[rng.choice(len(rows),800,False)]
    xx=[]
    for row in rows:
        y=row[:3];d,idx=tt.query(y,k=100);near=allpts[idx];w0=row[7:10]/32768.
        # Include distinct azimuthal portions of the physical nearest station cloud.
        d0=df=near[0]-y;uu=[w0,d0/np.linalg.norm(d0)]
        candidates=np.asarray(tt.query_ball_point(y,d[0]+1800),int)
        if len(candidates):
            cloud=allpts[candidates]-y
            vv=cloud[np.argmax(cloud@normals(14).T,axis=0)]
            for vec in [vv.mean(axis=0),.5*(vv[np.argmax(np.linalg.norm(vv-vv[0],axis=1))]+vv[0])]:
                uu.append(vec/np.linalg.norm(vec))
        for w in uu:
            for j in [-2000,0,2000,4500]:xx.append(y+(R+j)*w)
    xx=np.unique(rounded(np.rint(xx).astype(np.int64),500)*500,axis=0)
    ranks=[]
    for chunk in np.array_split(xx,max(1,int(np.ceil(len(xx)/140)))):
        vals=score(chunk,c,g,samples(24));ranks.append(vals)
    vals=np.row_stack(ranks);order=np.argsort(vals.max(1));best=[]
    for i in order:
        if all(np.linalg.norm(xx[i]-q)>1400 for q in best):best.append(xx[i])
        if len(best)>=32:break
    print('explored_distinct_centers',len(xx),'input_basins',len(rows),'best_low_resolution_deficits',xx[order[0]].tolist(),vals[order[0]].tolist(),flush=True)
    return best
def covers(x,sites,hmin=90):
    counts=[0,0,0,0];pending=[];stack=[(x,65536)]
    while stack:
        q,h=stack.pop();counts[0]+=1
        d=np.maximum(np.abs(q-x)-h,0)
        if int(d@d)>R*R:counts[1]+=1;continue
        if sites.witness(q,h):counts[2]+=1;continue
        if h<=hmin:
            counts[3]+=1;pending.append(q.tolist())
            if len(pending)>=12:return False,counts,pending
            continue
        t=h//2
        for shifts in product([-t,t],repeat=3):stack.append((q+shifts,t))
    return not pending,counts,pending
def main():
    result=Path('result');result.mkdir(exist_ok=True);c,g=setup();best=initial(c,g);cache=[]
    for n in [84,320]:
        s=samples(n);pack=[]
        for x in best:
            def obj(xx):
                ss=score(np.array([xx]),c,g,s)[0]
                return float(max(ss))
            f=minimize(obj,x.astype(float),method='Nelder-Mead',options={'initial_simplex':np.row_stack([x,x+np.eye(3)*430]),'maxiter':62,'xatol':3.5,'fatol':3.5})
            v=np.rint(f.x).astype(int);sc=score(v[None,:],c,g,s)[0]
            pack.append((max(sc),v,sc))
        pack.sort(key=lambda z:z[0]);cache.append([(v.tolist(),sc.tolist()) for _,v,sc in pack]);best=[]
        for _,v,sc in pack:
            if all(np.linalg.norm(v-w)>320 for w in best):best.append(v)
            if len(best)>=6:break
        print('refined_actual_centers',n,'top_two_physical_deficits',cache[-1][:3],flush=True)
    audits=[]
    for v in best:
        sc=score(v[None,:],c,g,samples(4096))[0];audit={'x':v.tolist(),'max_finite_direction_deficits':sc.tolist()}
        if np.max(sc)<0:
            cr=covers(v,c);gr=covers(v,g);audit.update(core_integer_cover=cr,gamma_integer_cover=gr,certified=cr[0] and gr[0])
        else:audit['certified']=False
        audits.append(audit)
    print('complete_integer_opening_checks',json.dumps(audits,separators=(',',':')),flush=True)
    (result/'physical-opening-candidates-and-the-integer-cover.json').write_text(json.dumps({'integer_scale':Q,'origin_M_1e7':M.tolist(),'target_r':R,'core_cover_radius':L,'gamma_cover_radius':2*R,'coarse_to_fine_sites':cache,'final':audits},indent=1)+'\n')
if __name__=='__main__':main()
