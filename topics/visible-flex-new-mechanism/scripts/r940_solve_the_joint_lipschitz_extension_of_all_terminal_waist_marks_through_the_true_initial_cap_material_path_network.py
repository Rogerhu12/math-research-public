"""A common planar image for every free material node, with a balanced vector load on the same paths."""
import json
import sys
from pathlib import Path
import numpy as np
import clarabel
from scipy import sparse
from scipy.spatial import cKDTree
from r940_register_the_new_convex_hull_initial_metric_to_the_actual_complete_macro_cap_by_two_positive_time_dependent_disk_shears import InitialMetric,read_state,TAU

def make(n,m):
    ang=TAU*np.arange(m)/m;rad=np.linspace(0.,1.,n+1)[1:]
    p=np.vstack(([[0.,0.]],(rad[:,None,None]*np.stack((np.cos(ang),np.sin(ang)),axis=1)[None]).reshape(-1,2)))
    boundary=np.arange(len(p)-m,len(p));E=set()
    def link(i,j):
        if i!=j:E.add(tuple(sorted((int(i),int(j)))))
    for i,near in enumerate(cKDTree(p).query(p,k=10)[1]):
        for j in near:link(i,j)
    # Include large angular displacements without approximating a short meridian by many radial spokes.
    for i,v in enumerate(p):
        for j in boundary[::max(1,m//12)]:link(i,j)
        if i:
            k=(i-1)//m;h=(i-1)%m
            for step in (1,2,3):
                for rot in (-4,-2,0,2,4):
                    if k+step<n:link(i,1+(k+step)*m+(h+rot)%m)
    for i in boundary:
        for j in boundary:link(i,j)
    return p,boundary,np.array(sorted(E),int),ang
def lengths(M,p,E,order):
    # Gauss on four subsegments; no curve length is inferred from a chord of the physical shape.
    s,w=np.polynomial.legendre.leggauss(order);s=np.concatenate([(j+(s+1)/2)/4 for j in range(4)])
    w=np.tile(w/8,4);result=np.zeros(len(E));T0=M.W.pair.corner()[0]
    for j in range(0,len(E),90):
        ids=E[j:j+90];a=p[ids[:,0]];d=p[ids[:,1]]-a;x=a[:,None,:]+s[None,:,None]*d[:,None,:]
        r2=np.sum(x*x,axis=-1);y=(1-r2).ravel();v=(np.arctan2(x[:,:,1],x[:,:,0])/TAU).ravel()
        dy=-2*np.einsum('nki,ni->nk',x,d)
        du=(x[:,:,0]*d[:,None,1]-x[:,:,1]*d[:,None,0])/(TAU*np.maximum(r2,1e-30));dirs=np.stack((dy,du),axis=-1).reshape(-1,2)
        mask=r2.ravel()>1.e-18;vnorm=np.empty(len(y))
        if mask.any():
            G=M.actual(y[mask],v[mask])[0]
            vnorm[mask]=np.sqrt(np.einsum('ni,nij,nj->n',dirs[mask],G,dirs[mask]))
        if not mask.all():
            vnorm[~mask]=np.linalg.norm(np.repeat(d,len(s),axis=0)[~mask]@T0,axis=1)
        result[j:j+len(ids)]=vnorm.reshape(len(ids),-1)@w
    return result

def solve(p,bound,E,L,z):
    ni=bound[0];nv=2*ni+1;i,j=E.T
    mark=np.zeros((len(p),2));mark[bound]=z
    rr=[];cc=[];aa=[]
    for k in (0,1):
        row=3*np.arange(len(E))+k+1
        for u,sign in ((i,-1.),(j,1.)):
            mask=u<ni;rr.extend(row[mask]);cc.extend(2*u[mask]+k);aa.extend(np.full(mask.sum(),sign))
        rr.extend(row);cc.extend(np.full(len(E),nv-1));aa.extend(mark[j,k]-mark[i,k])
    A=sparse.coo_matrix((aa,(rr,cc)),shape=(3*len(E),nv)).tocsc()
    off=np.zeros((len(E),3));off[:,0]=L
    obj=np.zeros(nv);obj[-1]=-1;sett=clarabel.DefaultSettings();sett.verbose=False
    sett.tol_gap_abs=3.e-9;sett.tol_gap_rel=3.e-9;sett.tol_feas=3.e-9;sett.max_iter=140
    prog=clarabel.DefaultSolver(sparse.csc_matrix((nv,nv)),obj,A,off.ravel(),[clarabel.SecondOrderConeT(3)]*len(E),sett)
    opt=prog.solve()
    if str(opt.status) not in ('Solved','AlmostSolved'):raise ValueError(('material path finite convex extension',str(opt.status)))
    x=np.array(opt.x);aux=1/x[-1];Y=mark.copy();Y[:ni]=x[:-1].reshape(ni,2)*aux
    v=np.array(opt.z).reshape(-1,3)[:,1:];v*=np.sign(np.sum((mark[i]-mark[j])*v))
    # Restore exact force balance at every interior station. Each correction uses a path edge ending at the boundary.
    scale=1<<40;flow=np.array([[int(round(float(a)*scale)),int(round(float(b)*scale))] for a,b in v],dtype=object)
    f=np.zeros((len(p),2),dtype=object);np.add.at(f,i,flow);np.add.at(f,j,-flow)
    outgoing=[[] for k in p]
    for k,(i0,j0) in enumerate(E):outgoing[i0].append((j0,k,1));outgoing[j0].append((i0,k,-1))
    parent={};order=list(bound);seen=set(order)
    for j0 in order:
        for i0,k,sg in outgoing[j0]:
            if i0 not in seen:seen.add(i0);order.append(i0);parent[i0]=(j0,k,-sg)
    for i0 in reversed(order[len(bound):]):
        j0,k,sg=parent[i0];delta=f[i0].copy();flow[k]-=sg*delta;f[i0]-=delta;f[j0]+=delta
    if np.any(f[:ni]):raise ArithmeticError('unbalanced integer vector path force')
    if max(np.max(abs(f)),np.max(abs(flow)))>=2**53:raise ArithmeticError('unexpectedly large integer path force')
    flow=flow.astype(np.int64);f=f.astype(np.int64)
    den=L@np.linalg.norm(flow.astype(float),axis=1);num=np.sum(z*f[bound]);dual=abs(num)/den
    stretch=np.linalg.norm(Y[i]-Y[j],axis=1)/L
    direct=i>=ni;pair=np.max(stretch[direct])
    return dict(solver=aux,primal=float(max(stretch)),balanced=float(dual),pair=float(pair)),Y,flow
def main(root,aux,out):
    W,rim,_,_=read_state(root,aux);read=lambda n:json.loads(next(aux.rglob(n)).read_text())
    h=read('convex-hull-physical-initial-cap-and-corotated-full-movie-on-its-own-new-tensor.json')
    m=read('positive-relative-two-shear-disk-maps-for-the-actual-released-initial-metric.json')
    coeff=np.array(h['coeff']);coeff=coeff if m['chosen']=='convex' else coeff*0.;M=InitialMetric(W,coeff)
    p,b,E,a=make(7,32);L=lengths(M,p,E,4);fine=lengths(M,p,E,8);err=float(np.max(abs(L-fine)/(1+fine)))
    out.mkdir(exist_ok=True);data={};rec=dict(vertices=len(p),edges=len(E),selected=m['chosen'],length_quadrature_difference=err,states=[])
    for t in np.linspace(0.,1.,9):
        r=rim.rim(a,float(t))[:,0];z=np.column_stack((r.real,r.imag));q,Y,J=solve(p,b,E,fine,z)
        rec['states'].append(dict(t=float(t),**q));data['Y'+str(len(rec['states']))]=Y;data['force'+str(len(rec['states']))]=J
        print('ONE COMMON PLANAR EXTENSION AND EXACTLY BALANCED INTERIOR VECTOR FORCES',float(t),q,flush=True)
    np.savez_compressed(out/'genuine-initial-material-paths-common-planar-waist-skeleton-and-integer-vector-flows.npz',coord=p,index=b,edges=E,L=fine,**data)
    (out/'boundary-extension-of-current-waist-on-true-initial-material-path-network.json').write_text(json.dumps(rec))
    print('PATH NETWORK COMPLETE',rec['vertices'],rec['edges'],err,rec['states'][-1],flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
