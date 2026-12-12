"""Continue the actual normal-loop sphere with scalar Gauss mass, complete strains, normal loops and true material witnesses."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.optimize import linprog
from scipy.spatial.transform import Rotation
import r940_vary_the_actual_spherical_normal_field_against_closed_polar_metric_circulations_and_the_initial_registered_tensor as loop
base,core,free,joint=loop.base,loop.core,loop.free,loop.joint
tr,clock=loop.tr,loop.clock

def signed_values(x,y,w):
    ans=[]
    for ww,sg in zip(w,(1,-1)):
        ww=ww/ww.sum();a=x-ww@x;b=y-ww@y
        U,S,Vh=np.linalg.svd((ww[:,None]*b).T@a)
        Q=U@np.diag([1,1,sg*np.linalg.det(U@Vh)])@Vh
        ans.append(float(np.sqrt(ww@np.sum((b-a@Q.T)**2,axis=1))))
    return np.array(ans)

def positive(model,c):
    u,p,q,a,b,d=model.rawB@c;den=(u*u+p*p+q*q)**1.5
    return float(model.w@(u*np.maximum(0.,a*d-b*b)/den))

def spatial(model,site,c):
    X,N,G,S=model.full(site,c)
    return X,G,np.linalg.eigvalsh(S),np.sum(X*N,axis=1)

def specs(G,cov):return np.log(np.linalg.eigvalsh(loop.sym(cov@G@tr(cov))))
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    def get(name):return np.load(next(root.rglob(name)))
    source=get('actual-physical-sphere-after-material-loop-circulation-and-initial-tensor-steps.npz')
    frozen=get('frozen-full-tensor-parallel-physical-and-material-movie.npz')
    model=loop.Sphere(root,cfg['quad']);P=source['physical'].copy();assert np.array_equal(P[0],model.P[0]) and np.any(P!=model.P)
    model.P=P;w=frozen['weights'];used=np.flatnonzero(w.max(axis=0)>0)
    w=w[:,used];marks=frozen['marked'][used];mend=model.site(1.,marks);mstart=model.site(0.,marks);X0m=model.full(mstart,P[0])[0]
    grid=joint.sphere(cfg['grid'])[0]@Rotation.from_rotvec([.027,-.099,.081]).as_matrix()
    gs0=model.site(0.,grid);Wi=np.linalg.inv(np.linalg.cholesky(model.full(gs0,P[0])[2]))
    tgrid=[float(t) for t in np.linspace(0,1,cfg['check_times'])];work=cfg['times']
    sites={t:model.site(t,grid) for t in sorted(set(tgrid+work))}
    rec=json.loads(next(root.rglob('closed-normal-loop-prices-and-candidate-geometry.json')).read_text())['coarse']
    packs={}
    for t in cfg['loop_times']:
        rows=rec[str(int(t)) if t==int(t) and str(int(t)) in rec else str(t)][:cfg['nloop']]
        a=np.array([r[0] for r in rows]);d=np.array([r[1] for r in rows])
        packs[t]=loop.make(model,t,a,d,cfg['loop_angles'],.29)
    R=cfg['radius'];target=positive(model,P[0]);inds=np.array([i for k in cfg['degrees'] for i in range(k*k,(k+1)**2)])
    def audit(Q):
        stages=[];ms=[];es=[];ks=[];hs=[];ls=[]
        for t in tgrid:
            co=clock(t)@Q;X,G,K,H=spatial(model,sites[t],co)
            e=float(np.max(abs(specs(G,Wi))));k=float(np.max(abs(K)));h=float(min(H));mp=positive(model,co)
            ls0=loop.loop_rows(model,packs[t],co)[0] if t in packs else []
            if len(ls0) and min(ls0)<0:raise ArithmeticError('loss of a recorded positive loop')
            ll=float(max(ls0)) if len(ls0) else 0.
            ms.append(mp);es.append(e);ks.append(k);hs.append(h);ls.append(ll);stages.append([t,mp,e,k,h,ll])
        sig=signed_values(X0m,model.full(mend,Q[1])[0],w)
        return dict(mass_error=max(abs(np.array(ms)-target)),gram=max(es),focal=R*max(ks),support=min(hs),loop=max(ls),
                    signed=sig.tolist(),stages=stages)
    old=audit(P);original=P.copy();records=[];accept=[];threshold=cfg['mark_floor']
    print('INITIAL INDEPENDENT SPACETIME GAUSS NORMAL AND MARKED DATA',json.dumps(old),flush=True)
    for step in range(cfg['steps']):
        vals=[];jacs=[];tags=[];hours=[]
        # Exchange the worst of the independent times in addition to the base clocks.
        chosen=set(work)
        for col,func in [(1,lambda v:abs(v-target)),(2,abs),(3,abs)]:
            chosen.update(s[0] for s in sorted(old['stages'],key=lambda c:-func(c[col]))[:2])
        for t in sorted(chosen):
            if t==0:continue
            c=clock(t)@P;idxclock=clock(t)[1:4];X,G,K,H=spatial(model,sites[t],c);E=specs(G,Wi)
            ke=np.argsort(-np.max(abs(E),axis=1))[:cfg['sites']];kk=np.argsort(-np.max(abs(K),axis=1))[:cfg['focal_sites']]
            ix=np.unique(np.r_[ke,kk]);small=model.site(t,grid[ix]);ie=np.searchsorted(ix,ke);ik=np.searchsorted(ix,kk)
            def price(c):
                x,g,k,h=spatial(model,small,c);pp=positive(model,c)
                eg=specs(g[ie],Wi[ke]).ravel()
                lv=loop.loop_rows(model,packs[t],c)[0] if t in packs else np.array([])
                kv=R*k[ik].ravel()
                sig=signed_values(X0m,model.full(mend,c)[0],w) if t==1 else np.array([])
                return np.r_[pp-target,eg,lv,kv,sig],([0]+[1]*len(eg)+[2]*len(lv)+[3]*len(kv)+[4]*len(sig))
            xv,cats=price(c);gdir=np.zeros((len(xv),len(inds)))
            for j,a in enumerate(inds):
                d=np.zeros(len(c));d[a]=cfg['fd']
                gdir[:,j]=(price(c+d)[0]-price(c-d)[0])/(2*cfg['fd'])
            vals.extend(xv);jacs.extend((gdir[:,None,:]*idxclock[None,:,None]).reshape(len(xv),-1));tags.extend(cats);hours.extend([t]*len(xv))
        vals=np.asarray(vals);jacs=np.asarray(jacs);tags=np.asarray(tags);col=jacs.shape[1];A=[];B=[]
        for v,d,k in zip(vals,jacs,tags):
            slack=np.zeros(3)
            if k<3:
                slack[k]=-1;A.append(np.r_[d,slack]);B.append(-v)
                if k in (0,1):A.append(np.r_[-d,slack]);B.append(v)
            elif k==3:
                A.extend((np.r_[d,slack],np.r_[-d,slack]));B.extend((cfg['focal_work']-v,cfg['focal_work']+v))
            else:A.append(np.r_[-d,slack]);B.append(v-threshold)
        weights=[cfg['mass_weight']/old['mass_error'],cfg['gram_weight']/old['gram'],cfg['loop_weight']/old['loop']]
        sol=linprog([0.]*col+weights,A_ub=A,b_ub=B,bounds=[(-cfg['trust'],cfg['trust'])]*col+[(0,None)]*3,method='highs')
        if not sol.success:print('JOINT PHYSICAL LINEAR SUBPROBLEM',sol.message,flush=True);break
        direction=sol.x[:col].reshape(3,-1)
        for a in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
            Q=P.copy();Q[np.ix_([1,2,3],inds)]+=a*direction
            try:now=audit(Q)
            except (ValueError,ArithmeticError):continue
            records.append([step,a,now['mass_error'],now['gram'],now['loop'],now['focal'],now['support'],now['signed']])
            if (now['mass_error']<old['mass_error']-1e-8 and now['gram']<old['gram']-1e-8 and now['loop']<=old['loop']+1e-8 and
                now['focal']<1 and now['support']>R and min(now['signed'])>threshold):
                P=Q;old=now;accept.append(records[-1]);print('ACCEPTED JOINT PHYSICAL MASS NORMAL AND STRAIN CHANGE',json.dumps(records[-1]),flush=True);break
        else:break
    # Independent spherical quadrature, rotated material net, and interstitial clocks for both endpoints of the optimization.
    fine=loop.Sphere(root,cfg['mass_recheck']);fv=joint.sphere(cfg['grid'])[0]@Rotation.from_rotvec([-.096,.042,.037]).as_matrix()
    W2=np.linalg.inv(np.linalg.cholesky(fine.full(fine.site(0.,fv),P[0])[2]));ind=[]
    for t in np.linspace(0.,1.,2*cfg['check_times']-1):
        ss=fine.site(float(t),fv);each=[]
        for T in (original,P):
            c=clock(t)@T;X,G,K,H=spatial(fine,ss,c)
            each.append([positive(fine,c),float(np.max(abs(specs(G,W2)))),float(R*np.max(abs(K))),float(min(H))])
        ind.append([float(t),*each])
    tab=np.array(ind[0][1:]);summary=[]
    for j in (1,2):
        baseMass=ind[0][j][0];summary.append([max(abs(x[j][0]-baseMass) for x in ind),max(x[j][1] for x in ind),max(x[j][2] for x in ind),min(x[j][3] for x in ind)])
    print('INDEPENDENT ROTATED FULL MATERIAL AND DOUBLE-TIME PRICE',len(ind),summary,flush=True)
    np.savez_compressed(out/'actual-global-sphere-after-joint-positive-mass-normal-loop-and-marked-constraints.npz',physical=P,original=original,marks=marks,weights=w)
    (out/'joint-positive-mass-normal-loop-full-initial-metric-and-two-signed-witnesses.json').write_text(json.dumps(dict(accepted=accept,trials=records,final=old,target=target,independent=ind,summary=summary)))
if __name__=='__main__':main()
