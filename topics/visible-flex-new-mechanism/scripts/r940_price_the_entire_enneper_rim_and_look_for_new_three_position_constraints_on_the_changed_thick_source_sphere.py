"""Compute complete-time chord prices and independently search new coupled path constraints on the changed body."""
import itertools,json,math,time
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree
from scipy.spatial.distance import cdist
import prepare as base
from rebuild import phase,macro,calc_d

def far_chords(uv,T):
    p,u=uv.T;z=p*np.exp(1j*u);h=-(p**3)*np.exp(-3j*u)/3;c=p*p*np.exp(2j*u)
    a=z[:,None]-z;b=h[:,None]-h;v=c[:,None]-c
    constant=abs(a)**2+abs(b)**2+.5*abs(v)**2
    coeff=2*a*np.conj(b)+.5*v*v
    tstar=np.remainder(-np.angle(coeff),2*np.pi)/4
    value=np.maximum(coeff.real,(coeff*np.exp(4j*T)).real)
    value=np.where(tstar<=T,abs(coeff),value)
    return np.sqrt(np.maximum(0,constant+value))

def search_lenses(x,matids,U,h0,ht,nt,uv,R):
    phi=1.000002
    tree=cKDTree(ht);normaltree=cKDTree(np.r_[ht+R*nt,ht-R*nt])
    hh=cdist(ht,ht,"sqeuclidean");polar=np.remainder(uv[:,1],2*np.pi)
    groups=[np.flatnonzero((polar>=a*np.pi/4)&(polar<(a+1)*np.pi/4)) for a in range(8)]
    cases=[];most=-np.ones(len(x))*10;total_checked=0;bestold=[]
    for start in range(0,len(x),48):
        xx=x[start:start+48];uu=U[start:start+48];nn=len(xx);ids=np.arange(nn)[:,None]
        closest=np.argsort(uu,axis=1)[:,:4]
        sample=np.arange(nn)
        for jj in range(4):
            i=closest[:,jj]
            # Select a low-cost rival in each independent direction. The extra best four rivals
            # prefer condensed upper balls with large separation on the terminal image.
            score=hh[i]-uu*uu
            rivals=[group[np.argmax(score[:,group],axis=1)] for group in groups if len(group)]
            rivals.extend(np.argsort(score,axis=1)[:,-4:].T)
            js=np.column_stack(rivals);dsq=hh[i[:,None],js]
            for m in (.12,.25,.38,.52,.66,.76,.83,.89,.935,.97):
                centers=(1-m)*ht[i,None,:]+m*ht[js]
                r2=(1-m)*uu[sample,i,None]**2+m*uu[ids,js]**2-m*(1-m)*dsq
                query=centers.reshape(-1,3)
                d,ci=tree.query(query,k=5);d=d.reshape(nn,-1,5);ci=ci.reshape(nn,-1,5)
                bare=np.linalg.norm(xx[:,None,None,:]-h0[ci],axis=3)
                req=2*R*np.sin(np.minimum(np.pi/2,bare/(2*R*phi)))
                floor=np.maximum(req-d,0)
                excess=floor**2-r2[:,:,None]
                dn,cn=normaltree.query(query);dn=dn.reshape(nn,-1);cn=cn.reshape(nn,-1)
                normal_excess=np.maximum(R-dn,0)**2-r2
                comb=np.concatenate([excess,normal_excess[:,:,None]],axis=2)
                flat=np.argmax(comb.reshape(nn,-1),axis=1)
                ji,ki=np.unravel_index(flat,comb.shape[1:])
                values=comb[sample,ji,ki];improve=values>most[start:start+nn]
                up=np.flatnonzero(improve&(values>0))
                for a in up:
                    b,c=ji[a],ki[a];isnormal=c==5
                    cs=int(cn[a,b]%len(ht) if isnormal else ci[a,b,c])
                    cases.append((float(values[a]),int(matids[start+a]),int(i[a]),int(js[a,b]),cs,
                                     float(m),(1+int(cn[a,b]>=len(ht))) if isnormal else 0,
                                     float(uu[a,i[a]]),float(uu[a,js[a,b]]),float(np.linalg.norm(xx[a]-h0[cs]))))
                most[start:start+nn]=np.maximum(most[start:start+nn],values)
                total_checked+=comb.size
    cases.sort(reverse=True);uniq=[];seen=set()
    for e in cases:
        t=(e[2],e[3],e[4],e[6])
        if t not in seen:uniq.append(e);seen.add(t)
        if len(uniq)==180:break
    return most,uniq,total_checked

def main():
    out=Path("out");out.mkdir(exist_ok=True);tic=time.perf_counter()
    base.extract("paths.py",["query"])
    original=np.load(next(Path("original").rglob("whole-physical-world-and-short-route-refinements.npz")))
    entries=list(Path("accepted").rglob("complete-post-insertion-actual-cap.npz"))
    if entries:
        source=np.load(entries[0]);A=source["A"]
    else:
        source=np.load(next(Path("accepted").rglob("actual-differentiated-complete-cap.npz")));A=source["evaluated_sites"]
    D=calc_d(A,.5);R=D/10;T=phase(D)
    q=1.075;nr=256;uv=[[q,2*np.pi*j/nr] for j in range(nr)]
    uv.extend([(a*q,2*np.pi*j/64) for a in (.30,.61,.83) for j in range(64)])
    uv=np.array(uv);n=len(uv)
    mat=base.Material(original["Y"],original["oracle"][:,1:4],.046)
    xx,val=mat.project(A);x=xx[mat.n:];h0=base.field(*uv.T,0);ht=base.field(*uv.T,T)
    xyz=np.r_[h0,x];e=cKDTree(xyz).query_pairs(.19,output_type="ndarray")
    leng=np.linalg.norm(xyz[e[:,0]]-xyz[e[:,1]],axis=1)
    w=.84*np.arcsin((leng+2e-7)/.84)
    half=coo_matrix((w,(e[:,0],e[:,1])),shape=(len(xyz),)*2).tocsr();graph=half+half.T
    ds=dijkstra(graph,indices=np.arange(n))
    if not np.isfinite(ds).all():raise ArithmeticError("disconnected material path graph")
    exact=far_chords(uv,T);sample=np.max([cdist(base.field(*uv.T,t),base.field(*uv.T,t)) for t in np.linspace(0,T,35)],axis=0)
    fd=float(np.max(sample-exact))
    if fd>2e-7:raise ArithmeticError("phase sign mismatch")
    pd=exact/1.000002-ds[:,:n];remote=exact>.85
    rid=np.unravel_index(np.argmax(np.where(remote,pd,-100)),pd.shape)
    # Draw only geometrically free witnesses. Each initial sample is the reprojected
    # actual zero from the original fine registry, with a second coarser cover for the lens search.
    sel=np.flatnonzero(mat.free[mat.n:]);sel=sel[np.unique(np.floor(x[sel]/.14).astype(int),axis=0,return_index=True)[1]]
    p,u=uv.T;uu=u+T
    nx=-2*p*np.cos(uu)/(1+p*p);ny=2*p*np.sin(uu)/(1+p*p)
    N=np.c_[np.cos(T)*nx+np.sin(T)*ny,-np.sin(T)*nx+np.cos(T)*ny,(1-p*p)/(1+p*p)]
    most,cases,number=search_lenses(x[sel],mat.ids[sel],1.000002*ds[:,n+sel].T,h0,ht,N,uv,R)
    outdata=dict(D=D,R=R,T=T,macro=macro(T),nodes=len(xyz),edges=len(e),hard=n,pairs=n*(n-1)//2,
                 phase_test_upper=fd,hard_max=float(pd[rid]),hard_labels=list(map(int,rid)),
                 free_searched=len(sel),lens_tests=number,positive_free=int((most>0).sum()),
                 max_coupled=float(most.max()),distinct_witnesses=cases[:24],seconds=time.perf_counter()-tic)
    np.savez_compressed(out/"complete-new-thick-cap-material-distance-audit.npz",uv=uv,h0=h0,ht=ht,nt=N,comparison_radius=R,
                        physical=x[sel],original_ids=mat.ids[sel],path_upper=ds[:,n+sel].T,hard_upper=ds[:,:n],hard_far=exact,
                        most=most,strongest=np.asarray(cases),T=T,D=D)
    (out/"expanded-material-and-positions.json").write_text(json.dumps(outdata,indent=2))
    print("EXPANDED_MATERIAL_WINDOW",json.dumps(outdata),flush=True)
if __name__=="__main__":main()
