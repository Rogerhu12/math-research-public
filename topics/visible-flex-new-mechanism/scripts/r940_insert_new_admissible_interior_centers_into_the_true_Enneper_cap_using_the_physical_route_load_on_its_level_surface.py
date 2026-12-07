"""Insert free source sites selected by their actual support for the material-path loads."""
import inspect,itertools,json,math,time
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import cdist,pdist
import prepare as base
from rebuild import phase,macro,calc_d

def setup():
    base.extract("paths.py",["query"])
    base.extract("dual.py",["subsimplices","dual_envelope"])
    base.extract("smaller.py",["circles","hard"])
    src=inspect.getsource(base.measure).replace("def measure(","def world_load(")
    src=src.replace("worst[chosen]+.007","worst[chosen]+.050").replace("pd[ii,jj]+.009","pd[ii,jj]+.003")
    src=src.replace("    free=x[mat.n:];","    return J,info,x,dx,values,ds\n    free=x[mat.n:];")
    exec(compile(src,"true-registered-route-loads","exec"),base.__dict__)

def register(mat,D):
    T=phase(D);mat.test_radius=D/10
    if T is None:raise ValueError("exceeds hard macro domain")
    mat.ht=np.asarray([base.field(*mat.uv.T,t) for t in np.linspace(0,T,17)])
    mat.chord=np.max(np.linalg.norm(mat.ht[:,:,None]-mat.ht[:,None],axis=3),axis=0)
    return T

def material_info(mat,A,D):
    T=register(mat,D)
    J,info,x,dx,v,ds=base.world_load(mat,A)
    y=x[mat.n:];dx=dx[mat.n:]
    grad=v[:,1:4];n0=mat.n0[mat.n:]
    charge=-np.einsum("ij,ij->i",dx,n0)/(2*base.R*np.einsum("ij,ij->i",grad,n0))
    mean=y-base.R*grad;dual=2*y-mean
    var=2*(base.R**2-np.sum((y-mean)**2,axis=1))
    spread=var+np.sum((mean-dual)**2,axis=1)
    return J,info,y,mean,dual,spread,charge,T,joint_diameter_load(mat,x,ds,D,T)

def admit(C,hull,bank,A,maxD):
    if not len(C):return C,np.empty(0)
    C=C[bank.query(C)[0]>2*base.R+.017]
    C=C[cKDTree(A).query(C)[0]>.012]
    if not len(C):return C,np.empty(0)
    latest=np.concatenate([cdist(x,hull).max(axis=1)+2*base.R for x in np.array_split(C,max(1,len(C)//150))])
    return C[latest<maxD],latest[latest<maxD]

def distinct(C,h):
    if not len(C):return C
    idx=np.unique(np.floor(C/h).astype(int),axis=0,return_index=True)[1]
    return C[np.sort(idx)]

def candidate_points(y,mean,du,charge):
    positive=np.flatnonzero(charge>1e-7)
    pos=positive[np.argsort(charge[positive])[-min(180,len(positive)):]]
    if not len(pos):return np.empty((0,3))
    norm=du[pos]-mean[pos];norm/=np.linalg.norm(norm,axis=1)[:,None]
    aux=np.eye(3)[np.argmin(abs(norm),axis=1)];a=np.cross(norm,aux);a/=np.linalg.norm(a,axis=1)[:,None];b=np.cross(norm,a)
    result=[]
    for h in (.025,.055,.095,.145,.205,.28):
        for width,angles in [(0,[0]),(.095,np.arange(8)*math.pi/4),(.18,np.arange(8)*math.pi/4)]:
            for theta in angles:
                result.append(mean[pos]+h*norm+width*(math.cos(theta)*a+math.sin(theta)*b))
    return distinct(np.vstack(result),.028)

def select(A,P,possibleD,active,baseD,diam_load,number=8):
    charge,mean,dual,alpha=active
    j=np.flatnonzero(abs(charge)>1e-9)
    q,m,d,r2=charge[j],mean[j],dual[j],alpha[j]
    if not len(P) or not len(j):return []
    changes=[]
    for C in np.array_split(P,max(1,len(P)//220)):
        b=(cdist(C,d,"sqeuclidean")-r2[None])/2
        v2=np.maximum(cdist(C,m,"sqeuclidean"),1e-12)
        amount=np.clip(-b/v2,0,1)
        changes.append(amount*b+.5*amount**2*v2)
    delta=np.vstack(changes)
    best=np.zeros(len(j));layers=[];taken=[];oldD=baseD
    for index in range(number):
        gains=(np.minimum(delta,best[None])-best[None])@q
        gains+=max(0.,diam_load)*(np.maximum(possibleD,oldD)-oldD)
        if taken:
            ds=cdist(P,taken)
            gains[ds.min(axis=1)<.17]=np.inf
            gains[ds.max(axis=1)>4.347-2*base.R]=np.inf
        winner=int(np.argmin(gains))
        if not np.isfinite(gains[winner]) or gains[winner]>-1e-8:break
        c=P[winner];taken.append(c)
        layers.append((c,float(gains[winner])))
        best=np.minimum(best,delta[winner]);oldD=max(oldD,possibleD[winner])
    return layers
def hard_velocity(p,u,t):
    return np.column_stack([4*p**3*np.sin(3*u+4*t)/3,4*p**3*np.cos(3*u+4*t)/3,-2*p*p*np.sin(2*(u+t))])

def joint_diameter_load(mat,x,ds,D,T):
    """Differentiate the true squared three-position/largest-chord cost with r=D/10 and T chosen by the hard macro budget."""
    phi=1.000002;rw=D/10
    times=np.linspace(0,T,len(mat.ht));nt=len(times);dJdt=0.;dJdr=0.
    velocities=np.array([hard_velocity(*mat.uv.T,t) for t in times])
    for i in range(0,24,3):
        A,B,C=mat.ht[-1,i:i+3];At,Bt,Ct=velocities[-1,i:i+3]
        AB=A-B;ABt=At-Bt
        v=x-mat.hard0[i+2];bare=np.linalg.norm(v,axis=1)
        a=np.minimum(bare/(2*rw*phi),np.pi/2)
        L=2*rw*np.sin(a);Lr=2*(np.sin(a)-a*np.cos(a))
        U,V=phi*ds[i],phi*ds[i+1];g=np.full(len(x),-100.);gt=np.zeros(len(x));gr=np.zeros(len(x))
        for m in np.linspace(.12,.94,34):
            z=(1-m)*A+m*B-C;zt=(1-m)*At+m*Bt-Ct
            h=np.linalg.norm(z);dh=np.dot(z,zt)/max(1e-13,h)
            rem=np.maximum(L-h,0)
            pred=rem**2-(1-m)*U**2-m*V**2+m*(1-m)*np.dot(AB,AB)
            improve=pred>g;g[improve]=pred[improve]
            gt[improve]=(-2*rem*dh+2*m*(1-m)*np.dot(AB,ABt))[improve]
            gr[improve]=(2*rem*Lr)[improve]
        loc=np.flatnonzero(mat.free);ix=loc[np.argsort(g[loc])[-min(35,len(loc)):]]
        price=np.maximum(g[ix]+.050,0.)/len(ix)
        dJdt+=np.dot(price,gt[ix]);dJdr+=np.dot(price,gr[ix])
    pd=mat.chord/phi-ds[:,:mat.n];pd[(mat.chord<.95)|np.tri(mat.n,dtype=bool)]=-100
    ii,jj=np.unravel_index(np.argsort(pd,axis=None)[-40:],pd.shape)
    for i,j in zip(ii,jj):
        where=mat.ht[:,i]-mat.ht[:,j]
        station=int(np.argmax(np.linalg.norm(where,axis=1)))
        unit=where[station]/max(np.linalg.norm(where[station]),1e-11)
        time_speed=np.dot(unit,velocities[station,i]-velocities[station,j])*station/(nt-1)
        dJdt+=4*max(pd[i,j]+.003,0.)/len(ii)*time_speed/phi
    # Verify which of the four singular-value prices is active, rather than assuming it.
    hard_branch=2*1.075**2*np.sin(T)
    if abs(hard_branch-macro(T))>5e-10:raise ArithmeticError("different orthogonal branch")
    dTdD=.3/(2*1.075**2*np.cos(T))
    return dJdt*dTdD+dJdr/10

def padded_sources(A,sites,pool,H,bank,Dmax,dilation):
    proposals=[];tree=cKDTree(A)
    for c,_ in sites:
        r,ix=tree.query(c,k=12)
        center=A[ix[0]]+dilation*(c-A[ix[0]])
        proposals.append(center[None])
        # Fill the body between the new supporting site and its old nearby population.
        for t in (.25,.5,.75):
            proposals.append(t*center+(1-t)*A[ix])
        neighbors=pool[np.linalg.norm(pool-c,axis=1)<.10]
        if len(neighbors):
            j=tree.query(neighbors)[1]
            proposals.append(A[j]+dilation*(neighbors-A[j]))
    proposal=distinct(np.vstack(proposals),.024)
    P,_=admit(proposal,H,bank,A,Dmax)
    kept=[]
    for p in P:
        if kept and np.linalg.norm(np.asarray(kept)-p,axis=1).max()>=Dmax-2*base.R:continue
        kept.append(p)
    return np.vstack([A,kept]) if kept else A

def run():
    out=Path("out");out.mkdir(exist_ok=True);tic=time.perf_counter()
    setup()
    orig=np.load(next(Path("original").rglob("whole-physical-world-and-short-route-refinements.npz")))
    accepted=np.load(next(Path("accepted").rglob("actual-differentiated-complete-cap.npz")))
    A=accepted["evaluated_sites"].copy();base.R=.5;base.ROUTE_R=.42
    h,n,_=base.hard(1.075,352,1024);bank=cKDTree(h+base.R*n)
    work=base.Material(orig["Y"],orig["oracle"][:,1:4],.061)
    held=base.Material(orig["Y"],orig["oracle"][:,1:4],.039)
    result,_=base.dual_envelope(A,base.R,203319)
    geom=float(result["global_gradient_radius"]);base.ROUTE_R=min(.42,.995*geom)
    D=calc_d(A,base.R);J,rec,x,mean,dual,spread,ch,T,dload=material_info(work,A,D)
    print("RECEIVED_NEW_BASE",D,T,J,rec,geom,flush=True)
    history=[];trials=[];start_len=len(A)
    np.savez_compressed(out/"received-complete-source.npz",A=A,R=base.R,D=D,T=T)
    for it in range(8):
        H=A[ConvexHull(A).vertices]
        P,possibleD=admit(candidate_points(x,mean,dual,ch),H,bank,A,4.347)
        selected=select(A,P,possibleD,(ch,mean,dual,spread),D,dload)
        if not len(selected):
            print("NO_NEW_ADMISSIBLE_BENEFICIAL_SUPPORT",len(P),flush=True);break
        accepted_step=False
        seen=set()
        for count,scale in [(8,1.),(4,1.),(8,.58),(2,1.),(4,.55),(1,.8),(2,.35),(1,.28)]:
            count=min(count,len(selected))
            if (count,scale) in seen:continue
            seen.add((count,scale))
            Y=padded_sources(A,selected[:count],P,H,bank,4.347,scale)
            if len(Y)==len(A):continue
            newD=calc_d(Y,base.R)
            try:
                newJ,ninfo,newx,nmean,ndual,nspread,nch,newT,ndload=material_info(work,Y,newD)
            except ValueError as ex:
                trials.append(dict(step=it,count=count,scale=scale,reason=str(ex)));continue
            if newJ>=J-1e-8:
                trials.append(dict(step=it,count=count,scale=scale,reason="material merit",dJ=newJ-J));continue
            gr,raw=base.dual_envelope(Y,base.R,203319+it,retain=True)
            rad=float(gr["global_gradient_radius"]);top=gr["finite_topology"]
            trials.append(dict(step=it,count=count,scale=scale,added=len(Y)-len(A),D=newD,
                               radius=rad,dJ=newJ-J,topology=top))
            if rad<newD/10+.0002 or top["b0"]!=1 or top["b1"] or top["b2"]:continue
            A=raw["A"];D=calc_d(A,base.R);J,rec,x,mean,dual,spread,ch,T,dload=material_info(work,A,D)
            geom=rad;accepted_step=True
            item=dict(iteration=it,new_sites=len(A)-start_len,diameter=D,phase=T,macro=macro(T),
                      radius=geom,material=rec,load_per_diameter=dload)
            history.append(item);np.savez_compressed(out/"accepted-physical-source-insertions.npz",A=A,R=base.R,D=D,T=T)
            print("ACCEPTED_PHYSICAL_SITE_INSERTION",json.dumps(item),flush=True);break
        (out/"all-attempted-source-insertions.json").write_text(json.dumps(dict(trials=trials,history=history),indent=2))
        if not accepted_step:break
    register(held,D);Jf,last,xx=base.measure(held,A,False)
    data=dict(diameter=D,T=T,macro=macro(T),finite_radius=geom,source_count=len(A),
              accepted=len(history),held=last,history=history,trials=trials,seconds=time.perf_counter()-tic)
    np.savez_compressed(out/"complete-post-insertion-actual-cap.npz",A=A,hard_tags=held.uv,surface=xx,
                        material_ids=held.ids,R=base.R,D=D,T=T)
    (out/"complete-admissible-source-and-surface.json").write_text(json.dumps(data,indent=2))
    print("WHOLE_FREE_INITIAL_BODY_AFTER_SOURCE_INSERTION",json.dumps({k:v for k,v in data.items() if k not in ("trials","history")}),flush=True)

if __name__=="__main__":run()
