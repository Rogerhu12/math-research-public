"""Check all actual physical jets, then attempt a globally bounded whole-time ambient spectral step."""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,vstack,hstack,eye
from scipy.spatial import cKDTree
import oblate as ob
import clockreg
TIMES=np.linspace(0,1,9);WIDTH=.9;BUDGET=.012
def labels(ntheta,nv,extra):
    us=np.arange(ntheta)*2*np.pi/ntheta;vs=np.linspace(-.975,.975,nv)
    ex=ob.stations(0,12,np.array(extra));return us,vs,ex
def states(ntheta,nv,extra,ng,use_clock):
    us,vs,ex=labels(ntheta,nv,extra);raw=[];errs=[];slopes=[]
    for t in TIMES:
        wr=[]
        for v in vs:
            w,st=clockreg.row(v,us,t,ng,use_clock);wr.append(w);errs.append(st['inverse']);slopes.append(st['lowest_derivative'])
        raw.append(np.vstack(wr+[ob.Local(t).jets(ex)]))
    return np.array(raw),dict(maximum_arc_inversion=float(max(errs)),minimum_clock_derivative=float(min(slopes)),regular_count=len(us)*len(vs),patch_count=len(ex))
def sr(mat):
    v,q=np.linalg.eigh(mat)
    return (q/np.sqrt(np.maximum(v,1e-20))[...,None,:])@q.swapaxes(-1,-2)
def eigrows(W):
    G=W[...,1:3,:]@W[...,1:3,:].swapaxes(-1,-2);Q=sr(G);val=[];ids=[];dirs=[]
    for j in range(len(W)):
        for i in range(j):
            v,q=np.linalg.eigh(Q[i]@G[j]@Q[i]);L=np.log(np.maximum(v,1e-30))
            which=np.argmax(abs(L),axis=1);ix=np.arange(len(which));vv=(Q[i]@q)[ix,:,which];l=L[ix,which]
            val.append(abs(l));ids.append((i,j));dirs.append((np.sign(l),vv))
    er=np.array(val);common=sr(G.mean(0));e=np.linalg.eigvalsh(common@G@common)
    return er,ids,dirs,dict(maximum_two_time_log=float(er.max()),mean_two_time_log=float(er.mean()),all_pair_rms=float(np.sqrt((er**2).mean())),maximum_relative_to_one_mean=float(abs(e-1).max()))
def cps(t):
    # Opposite centers share coefficients with opposite signs; their supports are disjoint.
    m=ob.stations(58,0,[] )[:-2];r=ob.rotation(t);N=m@r.T;hn=N@ob.H
    c=hn/np.sqrt(ob.dotv(hn,N))[:,None]+ob.R*N;p=ob.Local(t).P
    def ramp(q,cut):return ob.smooth((q-cut)/.15)
    gate=ramp(np.linalg.norm(c-p,axis=1),WIDTH+.02)*ramp(np.linalg.norm(c+p,axis=1),WIDTH+.02)*ramp(np.linalg.norm(c,axis=1),WIDTH+.84)
    return c,gate
def derivs(X,c,gate):
    h=WIDTH;dj=[];val=[];second=[]
    for s in (1.,-1.):
        d=X[:,None,:]-s*c[None,:,:];z=np.maximum(0,1-(d*d).sum(-1)/h**2)
        val.append(s*gate*z**3)
        dj.append(-s*6/h**2*gate[None,:,None]*z[:,:,None]**2*d)
        second.append(s*gate[None,:,None,None]*((24/h**4*z)[:,:,None,None]*d[:,:,:,None]*d[:,:,None,:]-(6/h**2*z**2)[:,:,None,None]*np.eye(3)))
    return val[0]+val[1],dj[0]+dj[1],second[0]+second[1]
def displaced(W,weights):
    out=W.copy()
    for t,(w,c) in enumerate(zip(W,weights)):
        centers,gate=cps(TIMES[t])
        for start in range(0,len(w),200):
            sel=slice(start,start+200);S=w[sel];v,d,H=derivs(S[:,0],centers,gate);M=np.einsum('nka,kb->nab',d,c);H=np.einsum('nkab,kd->nabd',H,c)
            out[t,sel,0]+=v@c
            for k in range(1,6):out[t,sel,k]+=np.einsum('na,nab->nb',S[:,k],M)
            for k,(i,j) in enumerate([(1,1),(1,2),(2,2)]):out[t,sel,3+k]+=np.einsum('na,nabd,nb->nd',S[:,i],H,S[:,j])
    return out
def rows(W,er,ids,dirs,regions):
    ntime=len(W);nc=len(cps(0)[0]);ind=[];raw=[]
    # Include true extrema both globally and separately on the regular grid and nested hard/transition charts.
    for k,(i,j) in enumerate(ids):
        ix=[]
        for zone in regions:
            n=min(18,len(zone));ix.extend(zone[np.argpartition(er[k,zone],-n)[-n:]])
        ix=np.unique(ix);delta=np.zeros((len(ix),ntime,nc,3))
        sign,v=dirs[k];v=v[ix]
        for t,sg in [(i,-1),(j,1)]:
            S=W[t,ix];q=np.einsum('ni,nic->nc',v,S[:,1:3]);c,gate=cps(TIMES[t]);d=derivs(S[:,0],c,gate)[1]
            delta[:,t]=2*sg*sign[ix,None,None]/np.sum(q*q,axis=1)[:,None,None]*np.einsum('nkd,nd->nk',d,q)[:,:,None]*q[:,None,:]
        ind.extend(er[k,ix]);raw.extend(delta.reshape(len(ix),-1))
    return np.array(ind),np.array(raw)
def kstats(W):
    X=W[:,0];A=W[:,1:3];N=ob.unit(np.cross(A[:,0],A[:,1]));N*=np.where(ob.dotv(X,N)>=0,1.,-1.)[:,None]
    h=(W[:,3:]*N[:,None]).sum(-1);M=np.stack([h[:,0],h[:,1],h[:,1],h[:,2]],-1).reshape(-1,2,2)
    Q=sr(A@A.swapaxes(1,2));K=np.linalg.eigvalsh(Q@M@Q)
    return dict(max_k=float(np.max(abs(K))),minimum_support=float(ob.dotv(X,N).min()),max_radius=float(np.linalg.norm(X,axis=1).max()))
def main():
    out=Path('result');out.mkdir(exist_ok=True);extra=np.geomspace(1e-13,.018,23)
    base,ub=states(60,23,extra,768,False);W,st=states(60,23,extra,768,True)
    e0,ids,ds,g0=eigrows(base);er,ids,dirs,g=eigrows(W);z=st['regular_count'];regions=[np.arange(z),np.arange(z,len(W[0]))]
    g0['regular_max_log']=float(e0[:,:z].max());g['regular_max_log']=float(er[:,:z].max());g['hard_and_collars_max_log']=float(er[:,z:].max())
    print('actual_oblate_sphere_base_and_clock',g0,g,st,flush=True)
    vals,A=rows(W,er,ids,dirs,regions);n=A.shape[1];nc=len(cps(0)[0]);B=[csr_matrix(np.c_[A,-np.ones(len(vals)),-A])];rhs=[-vals]
    groups=np.zeros((len(TIMES),n))
    for i in range(len(TIMES)):groups[i,i*3*nc:(i+1)*3*nc]=1
    B.append(csr_matrix(np.c_[groups,np.zeros(len(TIMES)),groups]));rhs.append(np.full(len(TIMES),BUDGET))
    # Secondary directional work distinguishes candidates when a protected station ties the worst error.
    bias=A.mean(0);objective=np.r_[.04*bias,1.,-.04*bias]
    sol=linprog(objective,A_ub=vstack(B),b_ub=np.concatenate(rhs),bounds=[(0,None)]*n+[(None,None)]+[(0,None)]*n,method='highs')
    if not sol.success:raise RuntimeError(sol.message)
    direction=(sol.x[:n]-sol.x[n+1:]).reshape(len(TIMES),nc,3)
    allrows=[]
    for alpha in [0.,1.,.5,.25,.125]:
        Y=displaced(W,alpha*direction);ep,_,_,s=eigrows(Y);s['alpha']=alpha;s['regular_max_log']=float(ep[:,:z].max());allrows.append(s)
    accept=min(allrows,key=lambda s:(round(s['maximum_two_time_log'],10),s['mean_two_time_log']))
    fact=accept['alpha'];coef=fact*direction
    held,hs=states(104,37,np.geomspace(6e-14,.02,33),1536,True);Y=displaced(held,coef);eb,_,_,gb=eigrows(held);ee,_,_,ga=eigrows(Y)
    h=hs['regular_count'];gb['regular_max_log']=float(eb[:,:h].max());ga['regular_max_log']=float(ee[:,:h].max());ga['collar_max_log']=float(ee[:,h:].max())
    geom=[kstats(v) for v in Y];movement=max(float(np.sum(abs(w))) for w in coef)
    print('whole_geometry_safe_active_metric_step',sol.fun,'alpha',fact,'max_ambient_l1',movement,'held_before',gb,'held_after',ga,'geometry',max(s['max_k'] for s in geom),min(s['minimum_support'] for s in geom),flush=True)
    report=dict(raw=g0,clock=g,work_trials=allrows,accepted=accept,lp=float(sol.fun),budget=movement,held_before=gb,held_after=ga,held_clock=hs,held_geometry=geom,materials=TIMES.tolist())
    (out/'complete-registered-physical-family.json').write_text(json.dumps(report,indent=1)+'\n')
    np.savez_compressed(out/'all-time-bounded-world-coefficients.npz',times=TIMES,coefficients=coef,centers=np.array([cps(t)[0] for t in TIMES]),activation=np.array([cps(t)[1] for t in TIMES]))
    # Equal material station labels in the regular (u,v) chart including the two y-poles.
    nu,nv=72,40;u=np.arange(nu)*2*np.pi/nu;v=np.linspace(-1,1,nv+1)[1:-1];faces=[]
    last=1+len(v)*nu
    for j in range(nu):
        k=(j+1)%nu;faces.extend([[0,1+k,1+j],[last,1+(len(v)-1)*nu+j,1+(len(v)-1)*nu+k]])
    for a in range(len(v)-1):
        for j in range(nu):
            k=(j+1)%nu;l=1+a*nu;faces.extend([[l+j,l+k,l+nu+k],[l+j,l+nu+k,l+nu+j]])
    for i in [0,2,4,6,8]:
        t=TIMES[i];loc=ob.Local(t);pole=loc.jets(np.array([[0.,-1.,0.],[0.,1.,0.]]))
        Z=np.vstack([pole[:1],*[clockreg.row(b,u,t,1024,True)[0] for b in v],pole[1:]])
        c,gate=cps(t);new=Z[:,0].copy()
        for start in range(0,len(Z),250):
            sl=slice(start,start+250);new[sl]+=derivs(Z[sl,0],c,gate)[0]@coef[i]
        np.savez_compressed(out/f'actual-material-mesh-{i}.npz',world_xyz=new,faces=np.array(faces,np.int32),material_u=u,material_v=v,exact_marks=np.array([loc.P,-loc.P]))
if __name__=='__main__':main()
