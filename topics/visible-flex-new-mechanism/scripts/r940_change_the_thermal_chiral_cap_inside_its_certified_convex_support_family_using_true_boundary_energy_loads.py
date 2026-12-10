"""Fit the physical support function in the already certified convex family on both independently marked disks."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import linprog
from scipy.spatial import ConvexHull,cKDTree
from r940_locate_every_actual_material_ray_of_the_chiral_thermal_cap_between_a_convex_contact_hull_and_all_its_supporting_planes import Thermal,IntegralClock,Isothermal,LocalMap,grids,support
from r940_change_the_real_fourteenth_spatial_cap_by_the_complete_marked_dirichlet_spectrum_and_price_its_unknown_poles import DiskEnergy,frames

def contacts(n,P,D):
    base=np.sum(n*P,axis=1);points=[];scores=[]
    for ax,ay,az,rad,cx,cy,cz,a,wd in D:
        co,si=np.cos(a),np.sin(a);R=np.array([[co,-si,0],[si,co,0],[0,0,1.]])
        Q=R@np.diag(np.square([ax,ay,az]))@R.T
        q=n@Q;s=np.sqrt(np.sum(q*n,axis=1));E=[cx,cy,cz]+rad*n+q/s[:,None]
        gap=np.sum((E-P)*n,axis=1);t=np.clip((gap+wd)/(2*wd),0,1)
        f=t**3*(10+t*(-15+6*t))
        delta=2*wd*t**4*(2.5+t*(-3+t))+np.maximum(0.,gap-wd)
        dp=f[:,None]*(E-P)+(delta-gap*f)[:,None]*n
        points.append(dp);scores.append(delta)
    return np.stack(points,axis=2),np.stack(scores,axis=1)

def plane(norm,h,w):
    if np.min(h)<=0:raise ArithmeticError('reference center outside polyhedron')
    a=norm/h[:,None];big=np.max(np.sum(a*a,axis=1))*(1+1e-12)
    lifted=np.c_[a,np.sqrt(np.maximum(0.,big-np.sum(a*a,axis=1)))]
    idx=cKDTree(lifted).query(np.c_[w,np.zeros(len(w))])[1];den=np.sum(w*norm[idx],axis=1)
    return h[idx]/den,idx,den

def attach(tab,O,vertex,Is):
    q=vertex['material'];F=tab['faces'];n=tab['n'];d=q[F[:,1:]]-q[F[:,:1]]
    flat=(1-tab['ss']/tab['ss'][-1])[:,None]*np.c_[np.cos(tab['u']),np.sin(tab['u'])]
    disk=DiskEnergy(F,np.arange(n),frames(tab['angle'],6));Z,_=disk.solve(flat)
    return dict(**tab,disk=disk,Z=Z,di=np.linalg.inv(d),scale=Is.k(np.minimum(1,np.linalg.norm(q[F].mean(axis=1),axis=1))),rim=vertex['positions'][:n],O=O,q=q)

def data(n,P,O,dp,dh,beta,tabs,inner=False,grad=False):
    ph=np.sum((P-O)*n,axis=1)
    h=ph+dh@beta
    if inner:
        ch=ConvexHull(P-O+np.einsum('nij,j->ni',dp,beta));nf=ch.equations[:,:3];hh=-ch.equations[:,3]
    val=[];allg=[]
    for t in tabs:
        w,F=t['w'],t['faces'];r,ids,dn=plane(n,h,w);X=t['O']+r[:,None]*w;dr=dh[ids]/dn[:,None]
        spread=None;eta=None;add=None
        if inner:
            lo,fi,_=plane(nf,hh,w);gap=r-lo
            if gap.min()<-1e-7:raise ArithmeticError('inconsistent contact pool')
            add=nf[fi];r=(r+lo)/2;X=t['O']+r[:,None]*w
            spread=float(gap.max());raderr=np.maximum(0,gap/2);raderr[:t['n']]=0
        X[:t['n']]=t['rim'];dr[:t['n']]=0
        E,state=t['disk'].solve(X);ev,evec=eigh(E,t['Z']);ff=X[F[:,1:]]-X[F[:,:1]]
        if inner:eta=float((np.linalg.norm(raderr[F[:,1:]]+raderr[F[:,:1]],axis=1)/np.linalg.svd(ff,compute_uv=False)[:,-1]).max())
        lin=t['di']@ff/t['scale'][:,None,None];G=lin@lin.transpose(0,2,1);eig=np.linalg.eigvalsh(G)
        row=dict(energy=ev.tolist(),worst=float(np.abs(np.log(ev)).max()),gram=[float(eig.min()),float(eig.max())],node=len(w),spread=spread,
            relative_element_radius_uncertainty=eta,first_pair=(np.pi*E[:2,:2]).tolist())
        val.append((row,X,r,add))
        if grad:
            deriv=[]
            for j,e in enumerate(ev):
                d=t['disk'].bilinear_vertex_load(state,evec[:,j],evec[:,j]);deriv.append((np.sum(d*w,axis=1)@dr)/e)
            allg.append(np.array(deriv))
    return val,allg

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    def f(s):return next(root.rglob(s))
    z=np.load(f('true-horizontal-maximum-test-binary-spline-input.npz'));S=Thermal(np.load(f('actual-chiral-parabolic-port-for-the-positive-disk.npz')),np.load(f('actual-complete-spherical-support-cap-and-parabolic-boundary.npz')),cfg)
    assert hashlib.sha256(f('true-horizontal-maximum-test-binary-spline-input.npz').read_bytes()).hexdigest()==cfg['frozen_input']
    S.freeze(z,1,cfg['thermal_peak'],cfg['thermal_width']);C=IntegralClock(S,{**cfg,'velocity_width':.08});x=np.load(f('complete-physical-dirichlet-cap-and-invertible-material-chart.npz'))['x'];Is=Isothermal(C.L,x[147:].reshape(-1,3))
    cert=json.loads(f('certified-admissible-rolling-support-donors.json').read_text());ix=cert['accepted'];D=[cert['donors'][j]['parameters'] for j in ix];nd=len(D)
    pool=np.load(f('support-and-contact-pool-0.npz'));n,P,O=pool['support_normals'],pool['contact_points'],pool['origin']
    tabs,_=grids(C,cfg['spatial_target_grids']);tabs=[attach(t,O,np.load(f(f'spatial-thermal-cap-0-{i}-0.npz')),Is) for i,t in enumerate(tabs)]
    dp,dh=contacts(n,P,D)
    def calc(w,**kwargs):return data(n,P,O,dp,dh,w,tabs,**kwargs)
    def score(v):return max(q[0]['worst'] for q in v)
    runs=[];unit=np.vstack((np.zeros(nd),np.eye(nd)));bank=[]
    for i,w in enumerate(unit):
        v,_=calc(w);bank.append([q[0] for q in v])
    k=min(range(len(unit)),key=lambda j:max(a['worst'] for a in bank[j]));b=unit[k].copy()
    print(json.dumps(dict(first_candidate=k,donor_index=ix[k-1] if k else None,initial=bank[k],raised=bank[1])),flush=True)
    for step in range(cfg['steps']):
        vals,grad=calc(b,grad=True);u=np.concatenate([np.log(v[0]['energy']) for v in vals]);A=np.vstack(grad)
        aub=np.vstack((np.c_[A,-np.ones(len(A))],np.c_[-A,-np.ones(len(A))],np.r_[np.ones(nd),0.]));bub=np.r_[-u,u,1-b.sum()]
        opt=linprog(np.r_[np.zeros(nd),1.],A_ub=aub,b_ub=bub,bounds=[(max(-z,-.4),min(1-z,.4)) for z in b]+[(0,None)],method='highs')
        if not opt.success:break
        best=score(vals);changed=False
        for alpha in (1.,.5,.25,.125,.0625):
            w=np.maximum(0,b+alpha*opt.x[:-1]);w=w/max(1,w.sum())
            # The published physical member is a nonnegative dyadic support mixture with sum at most one.
            w=np.floor((2**36)*w)/(2**36);vv,_=calc(w)
            if score(vv)<best-1e-7:
                b=w;r=[v[0] for v in vv];runs.append(dict(step=step+1,alpha=alpha,weights=w.tolist(),rows=r));changed=True
                print(json.dumps(dict(step=step+1,objective=score(vv),gram=[v['gram'] for v in r],nonzero=int((w>0).sum()))),flush=True);break
        if not changed:break
    for it in range(cfg['refine']+1):
        vals,_=calc(b,inner=True);rows=[v[0] for v in vals]
        if it==cfg['refine'] or max(v['spread'] for v in rows)<cfg['gap_eps']:break
        extra=np.concatenate([a[np.argsort(np.abs(r-plane(n,np.sum((P-O)*n,axis=1)+dh@b,t['w'])[0]))[-550:]] for (_,X,r,a),t in zip(vals,tabs)])
        extra=np.unique(extra,axis=0);extra=extra[cKDTree(n).query(extra)[0]>2e-11]
        if not len(extra):break
        newP=support(S,extra,None);d1,d2=contacts(extra,newP,D);P=np.vstack((P,newP));n=np.vstack((n,extra));dp=np.concatenate((dp,d1));dh=np.vstack((dh,d2))
    result=dict(weights=b.tolist(),accepted_ids=ix,original_discrete=bank[1],best_individual=k,candidate_rows=bank,history=runs,final=rows,points=len(n))
    (out/'support-mixture-prices.json').write_text(json.dumps(result,separators=(',',':')))
    for i,((row,X,r,_),t) in enumerate(zip(vals,tabs)):
        np.savez_compressed(out/f'physical-support-mixture-mesh-{i}.npz',X=X,q=t['q'],w=t['w'],u=t['u'],s=t['ss'],faces=t['faces'],r=r)
    np.savez_compressed(out/'attained-admissible-physical-support-mixture.npz',normal=n,raw_point=P,origin=O,weights=b,donors=D,indices=ix)
    print(json.dumps(dict(weights=b.tolist(),final=rows,points=len(n))),flush=True)
if __name__=='__main__':main()
