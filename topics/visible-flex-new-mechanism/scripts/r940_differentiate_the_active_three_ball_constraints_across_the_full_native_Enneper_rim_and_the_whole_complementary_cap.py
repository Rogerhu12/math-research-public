"""Move the entire cap under all detected hard angles with true shortest-tree and site derivatives."""
import inspect,itertools,json,math,time
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import cdist
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import minimize
import audit
import prepare as base
import insert as support
from rebuild import calc_d,macro

def setup():
    support.setup()
    src=inspect.getsource(audit.search_lenses).replace('def search_lenses(','def strongest(')
    src=src.replace('    for start in range','    arg=np.zeros((len(x),5));\n    for start in range',1)
    key='                up=np.flatnonzero(improve&(values>0))'
    src=src.replace(key,'''                anyrow=np.flatnonzero(improve)
                if len(anyrow):
                    aa=anyrow;bb=ji[aa];cc=ki[aa];kk=np.minimum(cc,4)
                    hard=np.where(cc==5,cn[aa,bb]%len(ht),ci[aa,bb,kk])
                    typ=np.where(cc==5,1+(cn[aa,bb]>=len(ht)).astype(int),0)
                    arg[start+aa]=np.stack([i[aa],js[aa,bb],hard,np.full(len(aa),m),typ],axis=1)
'''+key)
    src=src.replace('return most,uniq,total_checked','return most,arg,total_checked')
    exec(compile(src,"full-rim-active-positions","exec"),audit.__dict__)

def material(Y,N,h,edge,free_h):
    m=base.Material(Y,N,h);n0=m.n
    uv=[[1.075,2*np.pi*j/256] for j in range(256)]
    uv.extend((rad*1.075,2*np.pi*j/64) for rad in (.30,.61,.83) for j in range(64))
    m.uv=np.array(uv);m.n=len(uv);m.hard0=base.field(*m.uv.T,0)
    m.x=np.r_[m.hard0,m.x[n0:]];m.n0=np.r_[np.tile([0.,0.,1.],(m.n,1)),m.n0[n0:]]
    m.edges=cKDTree(m.x).query_pairs(edge,output_type="ndarray")
    free=np.flatnonzero(m.free[n0:]);m.selected=free[np.unique(np.floor(m.x[m.n+free]/free_h).astype(int),axis=0,return_index=True)[1]]
    return m

def current(m,A,R=.435,T=.60,withgrad=True):
    x,val=m.project(A);h=base.field(*m.uv.T,T);p,u=m.uv.T
    nx=-2*p*np.cos(u+T)/(1+p*p);ny=2*p*np.sin(u+T)/(1+p*p)
    N=np.c_[np.cos(T)*nx+np.sin(T)*ny,-np.sin(T)*nx+np.cos(T)*ny,(1-p*p)/(1+p*p)]
    e=m.edges;size=np.linalg.norm(x[e[:,0]]-x[e[:,1]],axis=1)
    if size.max()>=.78:raise ValueError("registered graph too distorted")
    w=.84*np.arcsin((size+2e-7)/.84)
    H=coo_matrix((w,(e[:,0],e[:,1])),shape=(len(x),)*2).tocsr()
    ds,pre=dijkstra(H+H.T,indices=np.arange(m.n),return_predecessors=True)
    if not np.isfinite(ds).all():raise ValueError("material graph disconnected")
    phi=1.000002
    sel=m.selected+m.n
    most,arg,count=audit.strongest(x[sel],m.ids[m.selected],phi*ds[:,sel].T,m.hard0,h,N,m.uv,R)
    groups=(np.floor(m.uv[arg[:,0].astype(int),1]*8/(2*np.pi)).astype(int))%8
    use=[];price=np.zeros(len(sel));J=0.
    # Equal weight for the worst local material loads in each true angular sector.
    for s in range(8):
        ix=np.flatnonzero(groups==s)
        if not len(ix):continue
        v=ix[np.argsort(most[ix])[-min(28,len(ix)):]]
        d0=np.maximum(most[v]+.028,0.)
        price[v]=d0/len(v)
        J+=.5*np.mean(d0*d0);use.extend(v.tolist())
    ix=np.array(use,int);worst=int(np.argmax(most))
    far=audit.far_chords(m.uv,T)
    deficit=far/phi-ds[:,:m.n]
    deficit[(far<.85)|np.tri(m.n,dtype=bool)]=-100
    top=np.argsort(deficit,axis=None)[-60:];hi,hj=np.unravel_index(top,deficit.shape)
    cost=np.maximum(deficit[hi,hj]+.002,0.)
    J+=2*np.mean(cost**2)
    info=dict(objective=float(J),largest_squared_excess=float(most.max()),positive=int((most>0).sum()),
              checked=int(count),stations=len(x),free_evaluated=len(sel),hard_chord_gap=float(deficit.max()),
              worst=[int(m.ids[m.selected[worst]]),*arg[worst].tolist()],max_by_octant=[float(most[groups==s].max()) if (groups==s).any() else None for s in range(8)])
    if not withgrad:return J,info,x
    da=np.zeros_like(ds);dx=np.zeros_like(x)
    for k in ix:
        if price[k]<=0:continue
        f=sel[k];a,b,c=arg[k,:3].astype(int);mu=arg[k,3];typ=int(arg[k,4]);lam=price[k]
        da[a,f]-=2*phi*phi*lam*(1-mu)*ds[a,f]
        da[b,f]-=2*phi*phi*lam*mu*ds[b,f]
        if typ==0:
            v=x[f]-m.hard0[c];bare=np.linalg.norm(v);alpha=min(np.pi/2,bare/(2*R*phi))
            lower=2*R*np.sin(alpha);d=np.linalg.norm((1-mu)*h[a]+mu*h[b]-h[c])
            dx[f]+=2*lam*max(lower-d,0.)*np.cos(alpha)*v/(phi*max(bare,1e-12))
    da[hi,hj]-=4*cost/(len(cost)*phi)
    dx+=base.tree_pull(ds,pre,da,x,.42)
    free=x[m.n:];n0=m.n0[m.n:];grad=val[:,1:4]
    charge=-np.einsum("ij,ij->i",dx[m.n:],n0)/(2*base.R*np.einsum("ij,ij->i",grad,n0))
    mean=free-base.R*grad;dual=2*free-mean
    spread=2*(base.R**2-np.sum((free-mean)**2,axis=1))+np.sum((mean-dual)**2,axis=1)
    source=np.zeros_like(A)
    for l in range(4):
        ids=np.rint(val[:,8+l]).astype(int);ok=ids>=0
        np.add.at(source,ids[ok],(charge[ok]*val[ok,12+l])[:,None]*(A[ids[ok]]+mean[ok]-2*free[ok]))
    return J,info,free,mean,dual,spread,charge,source

def movement(A,source,bank):
    mobile=np.arange(22529,len(A));cn=A[mobile]
    dist,neighbor=bank.query(cn);safe=np.clip((dist-1.0155)/.055,0,1.)
    cand=cn[safe>.02];controls=support.distinct(cand,.31)
    P=np.exp(-cdist(cn,controls,"sqeuclidean")/(2*.31**2))
    P*=safe[:,None];P/=np.maximum(1.,P.sum(axis=1))[:,None]
    factor=cho_factor(P.T@P+np.eye(len(controls))*1.8)
    g=P.T@source[mobile];d=-cho_solve(factor,g)
    if np.linalg.norm(P@d,axis=1).max()<1e-11:return np.zeros_like(A)
    d*=.14/np.linalg.norm(P@d,axis=1).max()
    B=np.zeros((len(A),len(controls)));B[mobile]=P
    hv=ConvexHull(A).vertices;H=A[hv];PP=[];NN=[];RHS=[]
    for j in range(0,len(hv),80):
        D=cdist(H[j:j+80],H);ii,jj=np.nonzero(D>3.346-.21)
        if len(ii):
            a=hv[j+ii];b=hv[jj];keep=a<b
            a=a[keep];b=b[keep];dif=A[a]-A[b];sep=np.linalg.norm(dif,axis=1)
            PP.append(B[a]-B[b]);NN.append(dif/sep[:,None]);RHS.append(3.346-sep)
    keep=(safe>1e-5)&(dist<1.225)
    PP.append(P[keep]);NN.append(-(cn[keep]-bank.data[neighbor[keep]])/dist[keep,None]);RHS.append(dist[keep]-1.01565)
    PP=np.vstack(PP);NN=np.vstack(NN);RHS=np.concatenate(RHS)
    keep=np.sum(PP*PP,axis=1)>1e-18;PP=PP[keep];NN=NN[keep];RHS=RHS[keep]
    d0=d.copy();used=[]
    for _ in range(17):
        violation=np.einsum("ij,ij->i",PP@d,NN)-RHS
        if used:violation[used]=-np.inf
        indices=np.flatnonzero(violation>3e-7)
        if not len(indices):break
        used.extend(indices[np.argsort(violation[indices])[-min(12,len(indices)):]].tolist())
        q=PP[used];n=NN[used];Mi=cho_solve(factor,q.T).T
        G=(q@Mi.T)*(n@n.T);v=np.einsum("ij,ij->i",q@d0,n)-RHS[used]
        f=lambda l:(.5*l@(G@l)-l@v,G@l-v)
        sol=minimize(f,np.zeros(len(used)),jac=True,method="L-BFGS-B",bounds=[(0,None)]*len(used),options=dict(maxiter=500,ftol=2e-14))
        d=d0-Mi.T@(sol.x[:,None]*n)
    res=np.zeros_like(A);res[mobile]=P@d
    scale=np.max(np.linalg.norm(res,axis=1))
    if scale>.17:res*=.17/scale
    return res

def main():
    setup();out=Path("out");out.mkdir(exist_ok=True);tic=time.perf_counter()
    o=np.load(next(Path("original").rglob("whole-physical-world-and-short-route-refinements.npz")))
    seed=np.load(next(Path("accepted").rglob("complete-post-insertion-actual-cap.npz")) )
    A=seed["A"];base.R=.5;base.ROUTE_R=.42
    h,n,_=base.hard(1.075,352,1024);bank=cKDTree(h+.5*n)
    m=material(o["Y"],o["oracle"][:,1:4],.069,.21,.13)
    held=material(o["Y"],o["oracle"][:,1:4],.045,.19,.105)
    geo,_=base.dual_envelope(A,.5,204418)
    rad=float(geo["global_gradient_radius"]);D=calc_d(A,.5)
    obj,info,free,mean,dual,spread,ch,grad=current(m,A)
    history=[info];trials=[];print("ALL_448_INITIAL",json.dumps(info),flush=True)
    for step in range(13):
        H=A[ConvexHull(A).vertices]
        P,pp=support.admit(support.candidate_points(free,mean,dual,ch),H,bank,A,4.347)
        plan=support.select(A,P,pp,(ch,mean,dual,spread),D,0.,number=14)
        direction=movement(A,grad,bank)
        def options():
            if plan:
                for c,v in ((14,1.),(7,.8),(14,.50)):
                    yield "insert-"+str(c)+"-"+str(v),support.padded_sources(A,plan[:c],P,H,bank,4.347,v)
            for v in (1.,.5,.20,.075):
                Y=A+v*direction;move=np.linalg.norm(v*direction,axis=1)>1e-11
                if move.any() and bank.query(Y[move])[0].min()>1.0155:yield "move-"+str(v),Y
        accepted=False
        for name,Y in options():
            if len(Y)==len(A) and np.max(abs(A-Y))<1e-10:continue
            d=calc_d(Y,.5)
            if d>=4.347:continue
            try:new,stat,_=current(m,Y,withgrad=False)
            except ValueError as ex:trials.append([step,name,str(ex)]);continue
            if new>=obj-2e-6:
                trials.append([step,name,"actual material objective",new]);continue
            g,data=base.dual_envelope(Y,.5,204419+step,retain=True);radius=float(g["global_gradient_radius"])
            top=g["finite_topology"]
            if radius<d/10+.002 or top["b0"]!=1 or top["b1"] or top["b2"]:
                trials.append([step,name,"entire physical geometry",new,radius,d]);continue
            A=data["A"];rad=radius;D=calc_d(A,.5)
            obj,info,free,mean,dual,spread,ch,grad=current(m,A)
            info.update(step=step,action=name,diameter=D,radius=rad,sites=len(A))
            history.append(info);accepted=True
            np.savez_compressed(out/"complete-active-all-angle-body.npz",A=A,R=.5,D=D,T=.6)
            (out/"all-accepted-and-attempted.json").write_text(json.dumps(dict(history=history,trials=trials),indent=2))
            print("ALL_448_ACCEPTED",json.dumps(info),flush=True);break
        if not accepted:
            print("NO_ACCEPTED_ALL_448_STEP",step,json.dumps(trials[-12:]),flush=True);break
    j,ind,world=current(held,A,withgrad=False)
    np.savez_compressed(out/"complete-all-angle-physical-cap.npz",A=A,material_ids=held.ids,world=world,hard_tags=held.uv,D=D,T=.60)
    result=dict(history=history,trials=trials,final=info,independent=ind,diameter=D,radius=rad,macro=macro(.60),seconds=time.perf_counter()-tic)
    (out/"whole-all-angle-changed-cap.json").write_text(json.dumps(result,indent=2))
    print("ALL_448_INDEPENDENT",json.dumps({k:v for k,v in result.items() if k not in ("history","trials")}),flush=True)

if __name__=="__main__":main()
