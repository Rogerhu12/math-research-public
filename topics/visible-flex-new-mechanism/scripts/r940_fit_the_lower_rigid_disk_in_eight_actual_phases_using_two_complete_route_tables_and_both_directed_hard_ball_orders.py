"""Fit a moving lower rigid disk to path, rolling-ball and steering bounds of two actual full initial subjects."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.spatial.transform import Rotation
from scipy.optimize import minimize,linprog
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra as run_paths
from numpy.polynomial.legendre import leggauss
import free,newtail,steergraph
from tensor import TensorBasis
from rods import hard

r=.49
xi=np.sqrt((1-1.e-6)/(1+1.e-6))
def direct_paths(p,u,v,world,angular_orders,pose):
    nr,nu,nv=len(p),len(u),len(v);du=2*np.pi/nu
    # Individual events at radial knots keep every quadrature interval in one actual spline piece.
    breaks=np.unique(np.r_[np.arange(19)/18,np.arange(24)/23,.25,.90])
    nrow=nr+nv-1;I=np.arange(nrow*nu).reshape(nrow,nu)
    a=[];b=[];weights=[];allerr=[]
    def add(i,j,values):
        a.extend(i.ravel());b.extend(j.ravel());weights.extend(values.ravel())
    def core_length(p0,dp,k,order):
        t,w=leggauss(order);t=(1+t)/2;w=w/2
        zz=p0[:,None]+dp[:,None]*t
        rate=(1+zz*zz)*np.hypot(dp[:,None],zz*k*du)
        return np.broadcast_to((rate@w)[:,None],(len(p0),nu))
    for k in (0,1,-1):
        val=core_length(p[:-1],np.diff(p),k,12)
        add(I[:nr-1],np.roll(I[1:nr],-k,axis=1),val)
    add(I[:nr],np.roll(I[:nr],-1,axis=1),np.broadcast_to(((1+p*p)*p*du)[:,None],(nr,nu)))
    # Tensor products evaluate one angular shift at all radial stations in each quadrature operation.
    def lengths(k,radial,order):
        t,w=leggauss(order);t=(t+1)/2;w=w/2
        if not radial:
            accum=np.zeros((nv,nu))
            for tau,wt in zip(t,w):
                J=world(v,u+tau*k*du)
                accum+=wt*abs(k*du)*np.linalg.norm(J[:,:,2],axis=-1)
            return accum
        segments=[]
        for j,(l,rr) in enumerate(zip(v,v[1:])):
            cuts=np.r_[l,breaks[(breaks>l+1.e-12)&(breaks<rr-1.e-12)],rr]
            for ll,h in zip(cuts,cuts[1:]):
                segments.append((j,ll,h,l,rr))
        accum=np.zeros((nv-1,nu))
        if k==0:
            inds,lo,hi,_,_=np.array(segments).T;inds=inds.astype(int)
            for tau,wt in zip(t,w):
                J=world(lo+(hi-lo)*tau,u)
                np.add.at(accum,inds,(wt*(hi-lo)*6.2)[:,None]*np.linalg.norm(J[:,:,1],axis=-1))
            return accum
        # The u offset within a segment depends on its placement inside the parent cell.
        # Bucket equal offsets for vectorized evaluations, preserving the true material directions.
        groups={}
        for j,ll,hh,l,rr in segments:
            aa=(ll-l)/(rr-l);bb=(hh-l)/(rr-l)
            key=(round(aa,12),round(bb,12));groups.setdefault(key,[]).append((j,ll,hh,l,rr))
        for (aa,bb),g in groups.items():
            ind,lo,hi,l,h=np.array(g).T;ind=ind.astype(int)
            for tau,wt in zip(t,w):
                vv=lo+(hi-lo)*tau
                J=world(vv,u+k*du*(aa+(bb-aa)*tau))
                vel=(6.2*(h-l))[:,None,None]*J[:,:,1]+k*du*J[:,:,2]
                np.add.at(accum,ind,(wt*(bb-aa))*np.linalg.norm(vel,axis=-1))
        return accum
    for k,radial in [(0,True),(1,True),(-1,True),(1,False)]:
        vals=[lengths(k,radial,od) for od in angular_orders]
        allerr.append(float(abs(vals[-1]-vals[0]).max()))
        # A convergence comparison records the applied numerical margin. No interval certificate is asserted.
        upper=np.maximum(vals[-1],vals[0])+4*abs(vals[-1]-vals[0])+1.e-10
        if radial:add(I[nr-1:-1],np.roll(I[nr:],-k,axis=1),upper)
        else:add(I[nr-1:],np.roll(I[nr-1:],-k,axis=1),upper)
    n=nrow*nu;lower=I[-1]
    # Exact Euclidean paths from the lower center or the four static boundary marks across their flat disk.
    for j in range(5):
        dd=np.full(nu,.12) if j==4 else .24*np.abs(np.sin((u-j*np.pi/2)/2))
        add(np.full(nu,n+j),lower,dd+1.e-12)
    edges=np.sort(np.stack((a,b),axis=1),axis=1)
    ix=np.lexsort((edges[:,1],edges[:,0]));edges=edges[ix];ww=np.asarray(weights)[ix]
    starts=np.r_[0,np.flatnonzero(np.any(np.diff(edges,axis=0)!=0,axis=1))+1]
    E=edges[starts];new_weights=np.minimum.reduceat(ww,starts)
    graph=coo_matrix((new_weights,(E[:,0],E[:,1])),shape=(n+5,n+5)).tocsr()
    D=run_paths(graph,directed=False,indices=np.arange(n,n+5))
    return D[:,:nr*nu],allerr
def get_graphs(z,pose,out):
    v=z['v'];u=z['u'];coef=z['coeff'];alpha=float(z['alpha']);sw=float(z['switch'])
    p=np.linspace(0,1.15,19);pp,uu=np.meshgrid(p,u,indexing='ij')
    C,N=hard(uu,pp);M,axis,center=newtail.rotation(pose)
    er=np.stack((np.cos(u),np.sin(u),0*u),-1)@M.T
    disk=center+np.linspace(.12,0,7)[1:,None,None]*er
    def world(vv,ww):
        return free.physical_base(vv,ww,pose,alpha,sw)+TensorBasis(vv,ww,6.2,int(z['spans']),int(z['modes'])).eval(coef)
    W=world(v,u);err=float(abs(W-z['six']).max())
    if err>2.e-9:raise ArithmeticError(('retained world mismatch',err))
    normal=np.cross(W[:,:,1],W[:,:,2]);normal/=np.linalg.norm(normal,axis=-1)[...,None]
    captured={}
    def trace(*args,**kw):
        A,B=run_paths(*args,**kw);captured['D']=A;return A,B
    original=steergraph.dijkstra;steergraph.dijkstra=trace
    try:
        g=steergraph.SteeredGraph(p,C,N,disk,u,axis,center,len(v))
        g.evaluate(W[:,:,0],normal,0.,False)
    finally:steergraph.dijkstra=original
    cond=captured['D'][:,:pp.size].reshape(5,len(p),len(u))[:,:,::2].reshape(5,-1)
    U,quad=direct_paths(p,u[::2],v[::2],world,(3,6),pose)
    np.savez_compressed(out/'both-whole-initial-route-tables.npz',source_xyz=np.r_[center+.12*er[::len(u)//4],center[None,:]],
                        p=p,u=u[::2],direct_material=U,conditional_steered=cond,refinement=quad)
    return p,u[::2],U,cond,err,quad
def rotation(v):return Rotation.from_rotvec(v).as_matrix()
def cloud(p,u,t):
    pp,uu=np.meshgrid(p,u,indexing='ij');return hard(uu.ravel()+t,pp.ravel())
def arrange(pose):
    M,e,center=newtail.rotation(pose);u=np.arange(4)*np.pi/2
    er=np.stack((np.cos(u),np.sin(u),0*u),1)@M.T
    return e,center,np.r_[.12*er,np.zeros((1,3))]
def gates(x,state,full=False):
    F,N,lo,upper,center,e,xy=state;A=rotation(x[3:]);axis=A@e;ctr=center+x[:3]
    Q=ctr+xy@A.T
    D=F[None,:,:]-Q[:,None,:];d=np.linalg.norm(D,axis=-1)
    rg=[d-upper,2*r*np.sin(np.minimum(np.pi/2,xi*lo/(2*r)))-d]
    # Distances to all points of the planar lower disk are analytic for a fixed upper point.
    gaps=[]
    for ii,jj in [(1,0),(-1,0),(0,1),(0,-1),(1,-1),(-1,1)]:
        V=F+ii*r*N-ctr
        h=V@axis
        planar=np.linalg.norm(V-h[:,None]*axis,axis=1)
        nearest=np.hypot(np.maximum(0,planar-.12),h+jj*r)
        gaps.append((abs(ii)+abs(jj))*r-nearest)
    rg.append(np.stack(gaps))
    t=D@axis
    flat=D-t[...,None]*axis
    plen=np.linalg.norm(flat,axis=2);V=flat/np.maximum(plen[...,None],1e-12)
    vv=np.full_like(d,-1.)
    for l in (0.,.16,.30):
        d1=D-l*V;z=np.einsum('qij,ij->qi',d1,N);a1=np.linalg.norm(d1-z[...,None]*N[None],axis=-1)
        for a in (0.,.13,.25):
            if a+l==0:continue
            b=np.hypot(a1-a,z)+(a*a+l*l)/(2*r)
            need=2*r*np.sin(np.clip((xi*lo-a-l)/(2*r),0,np.pi/2))
            vv=np.maximum(vv,np.where((plen>1e-10)|(l==0),need-b,-100.))
    rg.append(vv)
    if full:
        return [float(g.max()) for g in rg],Q,A
    # A high power and mean squared row use all violating sites instead of one unstable argmax.
    return sum(float(np.mean(np.maximum(g,0)**2)+3*np.mean(np.maximum(g,0)**4)+.30*np.max(np.maximum(g,0))**2) for g in rg)
def main():
    pose=int(sys.argv[1]);out=Path('out');out.mkdir(exist_ok=True)
    with np.load(next(Path('retained').rglob('independent-physical-2.npz'))) as zz:newtail.STORED=zz['coeff']
    with np.load(next(Path('fresh').rglob('held-free-stage-0.npz'))) as z:
        p,u,mat,cond,err,quad=get_graphs(z,pose,out)
    e,center,xy=arrange(pose);F0,N0=cloud(p,u,0.);lo=np.linalg.norm(F0[None]-center[None,None,:]-xy[:,None,:],axis=-1)
    allR=[];allX=[];records=[];prev=np.zeros(6);prev_material=np.zeros(6);ids=np.arange(len(p)*len(u)).reshape(len(p),len(u))[::2,::4].ravel()
    print('BOTH_REFERENCE_PATH_TABLES',pose,err,quad,float(mat.min()),float(cond.min()),flush=True)
    for it,tau in enumerate(np.arange(1,9)*np.pi/32):
        F,N=cloud(p,u,tau)
        # Upper coordinates remove the common world rigid rotation. The nominal stationary
        # receiving disk then has an additional positive material angle tau about its own axis.
        xref=xy@rotation(tau*e).T
        U=np.minimum(mat,cond)/xi
        S=(F,N,lo,U,center,e,xref)
        Sc=(F[ids],N[ids],lo[:,ids],U[:,ids],center,e,xref)
        # The center alone gives a pose-free affine relaxation with f=|Y|^2/2 free.
        # The sparse hard rows are retained so a later directed dual can price a true conflict.
        C=np.c_[-F,np.ones(len(F))];lo0=2*r*np.sin(np.minimum(np.pi/2,xi*lo[4]/(2*r)))
        H=np.vstack((C,-C));rhs=np.r_[(U[4]**2-(F*F).sum(1))/2,-(lo0**2-(F*F).sum(1))/2]
        lp=linprog(np.r_[np.zeros(4),1.],A_ub=np.c_[H,-np.ones(len(H))],b_ub=rhs,bounds=[(None,None)]*4+[(0,None)],method='highs')
        starts=[prev,np.zeros(6)]
        if it in (0,3,7):
            for lift in (.35,.85):
                starts+=[np.array([dx,0.,lift,0.,tilt,0.]) for dx,tilt in ((0,0),(.65,-.5),(-.65,.5))]
        sols=[]
        for v in starts:
            opt=minimize(gates,v,args=(Sc,),method='L-BFGS-B',bounds=[(-3,3)]*3+[(-3.14,3.14)]*3,
                    options=dict(maxiter=85,maxls=24,ftol=1.e-13))
            sols.append((gates(opt.x,S),opt.x))
        best=min(sols,key=lambda aa:aa[0])[1]
        fine=minimize(gates,best,args=(S,),method='L-BFGS-B',bounds=[(-3,3)]*3+[(-3.14,3.14)]*3,
                    options=dict(maxiter=115,maxls=30,ftol=2.e-14))
        x=fine.x if gates(fine.x,S)<gates(best,S) else best
        gap,Q,A=gates(x,S,True);raw=gates(np.zeros(6),S,True)[0]
        SM=(F,N,lo,mat/xi,center,e,xref)
        mstarts=[x,prev_material]
        if it in (3,7):mstarts.append(np.zeros(6))
        msol=[]
        for seed in mstarts:
            fit=minimize(gates,seed,args=(SM,),method='L-BFGS-B',bounds=[(-3,3)]*3+[(-3.14,3.14)]*3,
                         options=dict(maxiter=85,maxls=24,ftol=2.e-13))
            msol.extend([(gates(fit.x,SM),fit.x),(gates(seed,SM),seed)])
        xm=min(msol,key=lambda v:v[0])[1];prev_material=xm
        gm,Qm,Am=gates(xm,SM,True)
        if lp.success:
            np.savez_compressed(out/f'phase-{it+1}-center-lifted-relaxation.npz',
                H=H,rhs=rhs,x=lp.x,dual=lp.ineqlin.marginals)
        worldR=rotation(-tau*e);record={'phase':float(tau),'default':raw,'chosen':gap,'center_lifted_LP':float(lp.fun) if lp.success else None,
              'direct_material_only_gates':gm,'direct_material_only_upper_frame':xm.tolist(),
              'direct_material_only_world_center':(center+worldR@xm[:3]).tolist(),
              'direct_material_only_world_rotation':(worldR@Am@rotation(tau*e)).tolist(),
              'upper_frame_state':x.tolist(),'world_center':(center+worldR@x[:3]).tolist(),'world_rotation':(worldR@A@rotation(tau*e)).tolist()}
        print('REAL_RECEIVER_RIGID_WINDOW',pose,json.dumps(record),flush=True)
        records.append(record);prev=x;allR.append(record['world_rotation']);allX.append(record['world_center'])
    np.savez_compressed(out/'eight-actual-world-receiver-poses.npz',R=np.array(allR),center=np.array(allX),phases=np.arange(1,9)*np.pi/32)
    (out/'actual-rigid-results.json').write_text(json.dumps(records,indent=1))
if __name__=='__main__':main()
