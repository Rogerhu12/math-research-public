"""Construct a periodic intrinsic distance subsolution on both terminal torus images.

The optimized scalar is a function on the entire material torus. A separate
subcell sweep tests the actual inverse metric, and a value-level rescaling
can reduce a local gradient overshoot without lowering unrelated levels.
The reported lower prices become rigorous only after interval certification
of the gradient and the two registered mark evaluations.
"""
from fractions import Fraction as F
from pathlib import Path
import json,time
import numpy as np
from scipy import sparse
import clarabel
from flint import ctx
import r940_repair_the_actual_coupled_torus_proposal_on_its_sharp_principal_contacts_with_joint_adjacent_time_curvature_loads as repair
ray=repair.ray;joint=ray.joint;ph=ray.ph;chart=ray.chart

class Endpoint:
    def __init__(self,m,co,correction=None,t=F(1)):
        self.m=m;self.co=co;self.f=t;self.correction=correction
        self.scale=ray.scales(m,t,co,np.zeros_like(co))[0.]
        self.end_scale=1.
        if correction is not None:
            layout=chart.grid(99,57,(.339,.163))
            w=np.concatenate([ph.areas(self.world(q)) for q in np.array_split(layout,6)])
            self.end_scale=np.sqrt(m.s.area/w.mean())
    def world(self,p):
        w=self.m.geo(self.f,p);y=w.copy()
        for j,f in ph.neighboring(self.f):
            if f and np.any(self.co[j]):y+=f*(ph.columns(w,self.m.anchor[j],self.m.direction[j])@self.co[j])
        y*=self.scale
        if self.correction is not None:
            C,a=self.correction
            if np.any(a):y+=repair.columns(y,C)@a
        return self.end_scale*y
    def inverse(self,p):
        all_=[]
        for q in np.array_split(p,max(1,(len(p)+1023)//1024)):
            T=self.world(q)[:,1:3];all_.append(np.linalg.inv(T@T.swapaxes(1,2)))
        return np.vstack(all_)

def points(n,m,i,j):
    a,b=np.meshgrid((np.arange(n)+i)/n,(np.arange(m)+j)/m,indexing='ij')
    return np.column_stack((a.ravel(),b.ravel()))%1

def operators(n,m):
    p=np.arange(n*m).reshape(n,m);v=p.ravel();u=np.roll(p,-1,axis=0).ravel()
    w=np.roll(p,-1,axis=1).ravel();uw=np.roll(np.roll(p,-1,axis=0),-1,axis=1).ravel()
    tri=np.stack((np.stack((v,u,uw),1),np.stack((v,uw,w),1))).reshape(-1,3)
    def D(i,j,factor):
        row=np.tile(np.arange(2*n*m),2);col=np.r_[i,j];x=np.r_[np.full(len(i),-factor),np.full(len(i),factor)]
        return sparse.csr_matrix((x,(row,col)),shape=(2*n*m,n*m))
    return tri,D(np.r_[v,w],np.r_[u,uw],n),D(np.r_[u,v],np.r_[uw,w],m)

def bary(p,n,m):
    a,b=(p%1)*[n,m];i=int(a);j=int(b);u=a-i;v=b-j
    v0=(i*m+j);v1=((i+1)%n*m+j);v2=(i*m+(j+1)%m);v3=((i+1)%n*m+(j+1)%m)
    if u>=v:return [v0,v1,v3],np.array([1-u,u-v,v])
    return [v0,v3,v2],np.array([1-v,u,v-u])

def tensor_bound(ob,n,m):
    cent=np.concatenate([ob.inverse(points(n,m,i,j)) for i,j in ((2/3,1/3),(1/3,2/3))]);N=n*m
    W=np.linalg.inv(np.linalg.cholesky(cent));scale=np.ones(2*N)
    for i,j in ((0.,0.),(1.,0.),(1.,1.),(0.,1.),(.5,.5)):
        P=ob.inverse(points(n,m,i,j))
        for a in range(2):
            if (a==0 and i<j) or (a==1 and i>j):continue
            U=W[a*N:(a+1)*N];v=np.linalg.eigvalsh(U@P@U.swapaxes(1,2))[:,1]
            scale[a*N:(a+1)*N]=np.maximum(scale[a*N:(a+1)*N],v)
    return cent*scale[:,None,None]

def solve(n,m,ob,pins):
    tri,dx,dy=operators(n,m);bound=tensor_bound(ob,n,m);matrix=np.linalg.cholesky(bound).swapaxes(1,2)
    size=2*n*m;empty=sparse.csr_matrix((size,n*m))
    def lin(k):return dx.multiply(matrix[:,k,0,None])+dy.multiply(matrix[:,k,1,None])
    A=sparse.vstack((empty,lin(0),lin(1)),format='csr')[np.arange(3*size).reshape(3,size).T.ravel(),1:].tocsc()
    b=np.tile([1.,0.,0.],size)
    c=np.zeros(n*m)
    for sg,p in zip((1.,-1.),pins):
        ids,w=bary(p,n,m);np.add.at(c,ids,sg*w)
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=160
    settings.tol_feas=3e-8;settings.tol_gap_abs=1e-7;settings.tol_gap_rel=5e-8
    model=clarabel.DefaultSolver(sparse.csc_matrix((n*m-1,n*m-1)),c[1:],A,b,
                                 [clarabel.SecondOrderConeT(3) for _ in range(size)],settings)
    res=model.solve()
    if res.x is None or 'Infeasible' in str(res.status):raise ArithmeticError(str(res.status))
    phi=np.r_[0.,res.x];g=np.column_stack((dx@phi,dy@phi));s=np.zeros(size)
    for i in range(6):
        for j in range(6):
            B=ob.inverse(points(n,m,i/5,j/5))
            for a in range(2):
                if (a==0 and i<j) or (a==1 and i>j):continue
                sl=slice(a*n*m,(a+1)*n*m);v=g[sl]
                s[sl]=np.maximum(s[sl],np.sqrt(np.einsum('pi,pij,pj->p',v,B,v)))
    ab=[]
    for p in pins:
        ix,w=bary(p,n,m);ab.append(float(phi[ix]@w))
    mn,mx=float(phi.min()),float(phi.max());ncut=256;edges=np.linspace(mn,mx,ncut+1)
    lo=np.maximum(0,np.searchsorted(edges,phi[tri].min(1),side='left')-1)
    hi=np.minimum(ncut-1,np.searchsorted(edges,phi[tri].max(1),side='right')-1)
    cap=np.zeros(ncut)
    for a,b,v in zip(lo,hi,s):cap[a:b+1]=np.maximum(cap[a:b+1],v)
    if np.any(cap<=0):raise ArithmeticError('uncovered range')
    def primitive(v):
        return float(np.maximum(0.,np.minimum(v,edges[1:])-edges[:-1])@(1/cap))
    result=dict(n=n,m=m,status=str(res.status),raw=abs(ab[1]-ab[0]),maximum_slope=float(s.max()),
                single_normalized=abs(ab[1]-ab[0])/s.max(),value_normalized=abs(primitive(ab[1])-primitive(ab[0])),
                registered_raw_labels=pins.tolist(),min_value=mn,max_value=mx,values=ab)
    return result,phi,cap

def main():
    ctx.prec=120;tic=time.monotonic();m=ray.FastMovie()
    saved=np.load(next(Path('new-repair').rglob('true-focal-repair-of-the-coupled-physical-and-material-torus-proposal.npz')))
    m.anchor=saved['world_centers'];m.direction=saved['world_directions'];co=saved['coef']
    C=tuple(saved[j][-1] for j in ('focal_centers','focal_normals','focal_tangents'))
    pins=m.registered(F(1),joint.marks)[2];data=[];arrays={}
    for name,ob in [('initial_parallel_terminal',Endpoint(m,np.zeros_like(co))),('retained_repair_terminal',Endpoint(m,co,(C,saved['repair_proposal'][-1])))]:
        for n,b in ((48,32),(96,64),(192,96)):
            res,y,level=solve(n,b,ob,pins);data.append([name,res])
            arrays[f'potential_{name}_{n}_{b}']=y.reshape(n,b)
            arrays[f'slope_by_value_{name}_{n}_{b}']=level
            print('REAL WHOLE-TORUS POTENTIAL',name,res,flush=True)
    result=dict(data=data,seconds=time.monotonic()-tic)
    np.savez_compressed('whole-terminal-torus-Lipschitz-potentials-and-value-slope-tables.npz',**arrays)
    Path('true-endpoint-distance-calibration-at-the-two-harmonic-witnesses.json').write_text(json.dumps(result))
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)
if __name__=='__main__':main()
