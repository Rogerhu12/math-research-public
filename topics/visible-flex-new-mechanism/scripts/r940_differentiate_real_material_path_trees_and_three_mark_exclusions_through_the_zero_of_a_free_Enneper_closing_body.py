"""Change the initial body through actual path sensitivities and active Wells source centers."""
import ast
import itertools
import json
import math
import subprocess
import time
from pathlib import Path
import numpy as np
from numba import njit
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components,dijkstra
from scipy.spatial import ConvexHull,Delaunay,cKDTree
from scipy.spatial.distance import pdist,cdist
from skimage.measure import marching_cubes

R=.5
ROUTE_R=.42
Q=6553600

def extract(path,names):
    obj=ast.parse(Path(path).read_text())
    nodes=[v for v in obj.body if isinstance(v,ast.FunctionDef) and v.name in names]
    if len(nodes)!=len(names):
        raise ArithmeticError("missing original arithmetic or geometric primitive")
    exec(compile(ast.Module(nodes,[]),path,"exec"),globals())

def field(p,u,t):
    return np.column_stack([p*np.cos(u)-p**3*np.cos(3*u+4*t)/3,p*np.sin(u)+p**3*np.sin(3*u+4*t)/3,p*p*np.cos(2*(u+t))])

class Material:
    def __init__(self,Y,normals,spacing):
        uv=[]
        for sh in np.arange(4)*np.pi/2:
            for sign in [-1,1]:
                uv.extend([(rad,sh+sign*ang) for rad,ang in [(1.075,np.pi/2),(1.075,99*np.pi/64),(.61*1.075,23*np.pi/16)]])
        uv.extend([(1.075,j*np.pi/24) for j in range(48)])
        self.uv=np.array(uv)
        self.hard0=field(*self.uv.T,0)
        self.ht=np.array([field(*self.uv.T,t) for t in np.linspace(0,.60,13)])
        self.chord=np.max(np.linalg.norm(self.ht[:,:,None]-self.ht[:,None],axis=3),axis=0)
        self.n=len(uv)
        ids=np.unique(np.floor(Y/spacing).astype(int),axis=0,return_index=True)[1]
        self.x=np.vstack([self.hard0,Y[ids]])
        self.n0=np.vstack([np.zeros_like(self.hard0),normals[ids]])
        self.n0[:self.n,2]=1
        self.n0/=np.linalg.norm(self.n0,axis=1)[:,None]
        self.ids=ids
        self.edges=cKDTree(self.x).query_pairs(.235,output_type="ndarray")
        # Only actual surface samples outside the prescribed disk receive free-point penalties.
        p=np.linspace(0,1.075,177)
        u=np.linspace(0,2*np.pi,513)[:-1]
        pp,uu=np.meshgrid(p,u,indexing="ij")
        self.free=cKDTree(field(pp.ravel(),uu.ravel(),0)).query(self.x)[0]>.04
        self.free[:self.n]=False

    def project(self,A):
        np.savetxt("sites.txt",A,header=f"{len(A)} {R}",comments="",fmt="%.16g")
        x=self.x.copy();off=np.zeros(len(x)-self.n)
        for it in range(12):
            v=query(x[self.n:])
            den=np.einsum("ij,ij->i",v[:,1:4],self.n0[self.n:])
            if den.min()<.32:
                raise ValueError("transverse reference rays lost")
            if np.max(np.abs(v[:,0]))<3e-11:break
            off-=np.clip(v[:,0]/den,-.13,.13)
            x[self.n:]=self.x[self.n:]+off[:,None]*self.n0[self.n:]
        v=query(x[self.n:])
        if np.max(np.maximum(np.abs(v[:,0]),v[:,5]))>1e-7:
            raise ValueError("actual level did not converge")
        return x,v

@njit
def tree_pull(ds,pre,load,x,route_radius):
    adj=np.zeros_like(x)
    for j in range(len(ds)):
        order=np.argsort(ds[j])[::-1]
        for k in order:
            p=pre[j,k]
            if p<0 or load[j,k]==0:continue
            d=x[k]-x[p];size=np.sqrt(np.dot(d,d))
            if size>1e-12:
                w=load[j,k]/(size*np.sqrt(1-(size/(2*route_radius))**2))
                adj[k]+=w*d;adj[p]-=w*d
            load[j,p]+=load[j,k]
    return adj

def measure(mat,A,full=True):
    x,values=mat.project(A)
    e=mat.edges
    size=np.linalg.norm(x[e[:,0]]-x[e[:,1]],axis=1)
    if size.max()>2*ROUTE_R-.015:raise ValueError("one proposed graph link is too long")
    # A fixed conservative initial reach for this physical objective. Each final finite
    # body receives its own full-cell radius check before interpreting these prices.
    w=2*ROUTE_R*np.arcsin(np.minimum((size+2e-7)/(2*ROUTE_R),.999))
    graph=coo_matrix((w,(e[:,0],e[:,1])),shape=(len(x),)*2).tocsr()
    ds,pre=dijkstra(graph+graph.T,indices=np.arange(mat.n),return_predecessors=True)
    if not np.isfinite(ds).all():raise ValueError("initial complete sample disconnected")
    loads=np.zeros_like(ds);dx=np.zeros_like(x);gaps=[];J=0.
    phi=1.000002;rw=getattr(mat,"test_radius",.424)
    for i in range(0,24,3):
        A1,B1,C1=mat.ht[-1,i:i+3]
        D2=np.sum((A1-B1)**2)
        delta=x-mat.hard0[i+2]
        bare=np.linalg.norm(delta,axis=1)
        a=np.minimum(bare/(2*rw*phi),np.pi/2)
        lower=2*rw*np.sin(a)
        U,V=phi*ds[i],phi*ds[i+1]
        worst=np.full(len(x),-100.);mu=np.zeros(len(x));rem=np.zeros(len(x))
        for m in np.linspace(.12,.94,34):
            r=np.maximum(lower-np.linalg.norm((1-m)*A1+m*B1-C1),0.)
            g=r*r-(1-m)*U*U-m*V*V+m*(1-m)*D2
            new=g>worst;worst[new]=g[new];mu[new]=m;rem[new]=r[new]
        worst[~mat.free]=-100
        locations=np.flatnonzero(mat.free)
        chosen=locations[np.argsort(worst[locations])[-min(35,len(locations)):]]
        positive=np.maximum(worst[chosen]+.007,0.)
        J+=np.sum(positive**2)/(2*len(chosen))
        lam=positive/len(chosen)
        loads[i,chosen]+=-2*phi*lam*(1-mu[chosen])*U[chosen]
        loads[i+1,chosen]+=-2*phi*lam*mu[chosen]*V[chosen]
        dx[chosen]+=(2*lam*rem[chosen]*np.cos(a[chosen])/(phi*np.maximum(bare[chosen],1e-8)))[:,None]*delta[chosen]
        gaps.append(float(worst[chosen].max()))
    pd=mat.chord/phi-ds[:,:mat.n]
    pd[(mat.chord<.95)|np.tri(mat.n,dtype=bool)]=-100
    chosen=np.argsort(pd,axis=None)[-40:]
    ii,jj=np.unravel_index(chosen,pd.shape);pos=np.maximum(pd[ii,jj]+.009,0.)
    J+=4*np.mean(pos**2)/2
    loads[ii,jj]-=4*pos/len(pos)
    info=dict(objective=float(J),three_mark_squared_gaps=gaps,hard_chord_gap=float(pd.max()),
              largest_squared_excess=max(gaps),points=len(x))
    if not full:return J,info,x
    dx+=tree_pull(ds,pre,loads,x,ROUTE_R)
    free=x[mat.n:];N=mat.n0[mat.n:];val=values
    den=np.einsum("ij,ij->i",N,val[:,1:4])
    push=-np.einsum("ij,ij->i",dx[mat.n:],N)/(2*R*den)
    mean=free-R*val[:,1:4]
    grad=np.zeros_like(A)
    for k in range(4):
        ids=np.rint(val[:,8+k]).astype(int);ok=ids>=0
        np.add.at(grad,ids[ok],(push[ok]*val[ok,12+k])[:,None]*(A[ids[ok]]+mean[ok]-2*free[ok]))
    return J,info,x,grad

def main():
    out=Path("out");out.mkdir(exist_ok=True);tic=time.perf_counter()
    extract("paths.py",["query"])
    extract("dual.py",["subsimplices","dual_envelope"])
    extract("smaller.py",["circles","hard"])
    geo=np.load(next(Path("original").rglob("complete-positive-geometry-sites.npz")))
    world=np.load(next(Path("original").rglob("whole-physical-world-and-short-route-refinements.npz")))
    raw=geo["A"].copy();nh=22529
    if len(raw)!=34000 or geo["q"]!=1.075:raise ValueError("unexpected starting body")
    Y=world["Y"];N=world["oracle"][:,1:4].copy()
    working=Material(Y,N,.087);held=Material(Y,N,.061)
    # Continuous-hard-center clearance margin is paid for every mobile inner center.
    hx,nn,_=hard(1.075,352,1024);bt=cKDTree(hx+.5*nn)
    mobile=np.arange(nh,len(raw))
    clearance=bt.query(raw[mobile])[0]-1.017
    safe=np.clip(clearance/.085,0,1)
    support=mobile[safe>.01]
    centers=raw[support][np.unique(np.floor(raw[support]/.28).astype(int),axis=0,return_index=True)[1]]
    B=np.exp(-cdist(raw[mobile],centers,"sqeuclidean")/(2*.37**2))
    B*=safe[:,None]
    B/=np.maximum(1.,B.sum(axis=1))[:,None]
    G=B.T@B+np.eye(len(centers))*1.5
    from scipy.linalg import cho_factor,cho_solve
    factor=cho_factor(G)
    coeff=np.zeros((len(centers),3))
    def state(c):
        A=raw.copy();A[mobile]+=B@c
        moved=np.linalg.norm(A[mobile]-raw[mobile],axis=1)>1e-12
        if moved.any() and np.min(bt.query(A[mobile][moved])[0])<1.016:
            raise ValueError("new interior centers violate retained analytic exterior allowance")
        if np.max(np.linalg.norm(A[mobile]-raw[mobile],axis=1))>.42:raise ValueError("outside current source trust region")
        return A
    def evaluate(c):
        A=state(c);j,info,x,g=measure(working,A)
        return j,info,x,B.T@g[mobile]
    j,info,x,g=evaluate(coeff);history=[info]
    checks=[[-.23137920860313582,-.23186454133931542,-.23155962851397388],
            [-.7730815980248376,-.7720379902190557,-.7723428275699615]]
    reported=[.010041419424288373,.006789604273084841,.006421570231844394,.006241275089997054,.0061964523516996875,.006174095927788953]
    def checkpoint(label):
        np.savez_compressed(out/"latest-complete-site-shape.npz",A=state(coeff),controls=centers,coefficient=coeff,
                            original=raw,mobile=mobile,B_layout=working.ids,tag=label)
        (out/"latest-accepted-history.json").write_text(json.dumps(history,indent=2))
    for frac,target in zip([1.,.125,.015625,.0078125,.001953125,.0009765625],reported):
        direction=-cho_solve(factor,g)
        direction*=.080/np.linalg.norm(B@direction,axis=1).max()
        coeff=coeff+frac*direction
        j,info,x,g=evaluate(coeff)
        if abs(j-target)>2e-7:
            # A changed shortest-path tie can perturb the resolved direction without
            # corrupting the actual candidate. Preserve the replay error explicitly.
            print("FROZEN_STEP_CROSS_IMPLEMENTATION_CHANGE",target,j,flush=True)
        info["exact_original_step"]=frac;info["original_objective"]=target;history.append(info)
        checkpoint("original-accepted-fraction")
    A=state(coeff)
    oldr,oldarr=dual_envelope(A,.5,164920,retain=True)
    oldD=1+math.sqrt(float(pdist(oldarr["A"][ConvexHull(oldarr["A"]).vertices],"sqeuclidean").max()))
    oldheld=measure(held,oldarr["A"],False)[1]
    rec=dict(geometry_radius=oldr["global_gradient_radius"],diameter=oldD,
             held=oldheld,work=history[-1],seconds=time.perf_counter()-tic)
    (out/"recovered-six-step-actual-whole-shape.json").write_text(json.dumps(rec,indent=2))
    print("INDEPENDENT_REPLAY_FINISHED",json.dumps(rec),flush=True)
    # The larger comparison radius covers D/10 throughout the diameter allowance.
    working.test_radius=.435;held.test_radius=.435
    j,info,x,g=evaluate(coeff);history.append(info)
    def constrained(A,gradient):
        d=-cho_solve(factor,gradient);d*=.12/max(np.linalg.norm(B@d,axis=1).max(),1e-12)
        basis=np.zeros((len(A),B.shape[1]));basis[mobile]=B
        # Assemble tangent halfspaces for all upper-near center diameters.
        hv=ConvexHull(A).vertices
        H=A[hv];pp=[];nn=[];rr=[]
        for h in range(0,len(hv),80):
            ds=cdist(H[h:h+80],H)
            ij=np.argwhere(ds>3.345-.19)
            if len(ij):
                k=ij[:,0]+h;i=hv[k];v=hv[ij[:,1]];ok=i<v
                i=i[ok];v=v[ok];delta=A[i]-A[v];size=np.linalg.norm(delta,axis=1)
                pp.append(basis[i]-basis[v]);nn.append(delta/size[:,None]);rr.append(3.3448-size)
        # Preserve the true exterior of the native disk. Fixed zero-control sources
        # need no clearance beyond their already established original contacts.
        sel=mobile[safe>.00001]
        dist,idx=bt.query(A[sel]);near=dist<1.19
        if near.any():
            i=sel[near];sd=dist[near]
            pp.append(basis[i]);nn.append(-(A[i]-bt.data[idx[near]])/sd[:,None]);rr.append(sd-1.01615)
        PP=np.vstack(pp);NN=np.vstack(nn);bound=np.concatenate(rr)
        keep=(np.einsum("ij,ij->i",PP,PP)>1e-17)
        PP=PP[keep];NN=NN[keep];bound=bound[keep]
        used=[];d0=d.copy()
        for it in range(14):
            violation=np.einsum("ij,ij->i",PP@d,NN)-bound
            if used:violation[used]=-np.inf
            new=np.flatnonzero(violation>1e-7)
            if not len(new):break
            subset=new[np.argsort(violation[new])[-min(10,len(new)):]]
            used.extend(subset.tolist())
            P=PP[used];Ndir=NN[used];B0=bound[used]
            Minv=cho_solve(factor,P.T).T
            MM=(P@Minv.T)*(Ndir@Ndir.T)
            linear=np.einsum("ij,ij->i",P@d0,Ndir)-B0
            from scipy.optimize import minimize
            fun=lambda v:(.5*v@(MM@v)-v@linear,MM@v-linear)
            opt=minimize(fun,np.zeros(len(used)),jac=True,method="L-BFGS-B",bounds=[(0,None)]*len(used),
                          options=dict(ftol=2e-14,gtol=5e-8,maxiter=500,maxls=35))
            d=d0-Minv.T@(opt.x[:,None]*Ndir)
        peak=float(np.linalg.norm(B@d,axis=1).max())
        if peak>.15:d*=.15/peak
        return d,len(used),float(np.max(np.einsum("ij,ij->i",PP@d,NN)-bound))
    for iteration in range(10):
        direction,ncuts,viol=constrained(state(coeff),g)
        if np.sum(g*direction)>-1e-12:break
        reasons={};accepted=False
        for jstep in range(9):
            step=.5**jstep;trial=coeff+step*direction
            try:
                A=state(trial)
                dh=float(np.sqrt(np.max(pdist(A[ConvexHull(A).vertices],"sqeuclidean")))+1)
                if dh>4.345:raise ValueError("diameter")
                val,stats,trialx,ng=evaluate(trial)
                if val>=j-1e-10:raise ValueError("actual merit")
            except ValueError as exc:
                tag=str(exc);reasons[tag]=reasons.get(tag,0)+1
                continue
            accepted=True;coeff,j,info,x,g=trial,val,stats,trialx,ng
            info.update(diameter=dh,step=step,active_geometry_halfspaces=ncuts,
                        worst_predicted_violation=viol,rejected=reasons)
            history.append(info);checkpoint("new-constrained-direction")
            break
        print("CONSTRAINED_SOURCE_SHAPE_STEP",iteration,accepted,j,info["largest_squared_excess"],
              info["hard_chord_gap"],ncuts,viol,reasons,flush=True)
        if not accepted:break
    A=state(coeff);result,data=dual_envelope(A,.5,164920,retain=True)
    actual=data["A"];D=1+math.sqrt(float(pdist(actual[ConvexHull(actual).vertices],"sqeuclidean").max()))
    h0=measure(held,raw,False)[1];last=measure(held,actual,False)
    answer=dict(replayed_steps=6,new_accepted_steps=sum("step" in record for record in history),history=history,fd=checks,held_initial=h0,held_final=last[1],
       diameter=D,finite_radius=result["global_gradient_radius"],topology=result["finite_topology"],
       geometric_margin=result["global_gradient_radius"]-D/10,seconds=time.perf_counter()-tic)
    np.savez_compressed(out/"actual-differentiated-complete-cap.npz",input=raw,sites=A,evaluated_sites=actual,coef=coeff,
                 controls=centers,closed_world=last[2],old_world_ids=held.ids,hard_tags=held.uv)
    (out/"complete-physical-route-source-descent.json").write_text(json.dumps(answer,indent=2))
    print("WHOLE_ACTUAL_ENNEPER_PATH_PULLBACK",json.dumps({k:v for k,v in answer.items() if k!="history"}),flush=True)
if __name__=="__main__":main()
