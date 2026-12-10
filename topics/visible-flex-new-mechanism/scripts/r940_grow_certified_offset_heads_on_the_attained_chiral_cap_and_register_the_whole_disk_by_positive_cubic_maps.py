"""Continue the attained support mixture using certified active offset heads and globally injective material chart layers."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.linalg import eigh
from scipy.spatial import ConvexHull
from r940_change_the_thermal_chiral_cap_inside_its_certified_convex_support_family_using_true_boundary_energy_loads import plane,contacts,attach,Thermal,IntegralClock,Isothermal,LocalMap,grids

def bump(g,w):
    t=np.clip((g+w)/(2*w),0,1);v=t**3*(10+t*(-15+6*t))
    a=2*w*t**4*(2.5+t*(-3+t))+np.maximum(0,g-w)
    return a,v,a-g*v

def energy(n,P,O,tabs,details=False):
    h=np.sum(n*(P-O),axis=1);v=[];sens=[];high=[]
    for t in tabs:
        r,i,den=plane(n,h,t['w']);X=O+t['w']*r[:,None];X[:t['n']]=t['rim']
        E,state=t['disk'].solve(X);eig,V=eigh(E,t['Z']);v.append(eig);high.append(X)
        if details:
            z=[]
            for k,lam in enumerate(eig):
                load=t['disk'].bilinear_vertex_load(state,V[:,k],V[:,k]);ld=np.sum(load*t['w'],axis=1)/(den*lam);ld[:t['n']]=0
                z.append(np.bincount(i,ld,minlength=len(n)))
            sens.append(np.array(z))
    allv=np.concatenate(v);return abs(np.log(allv)).max(),v,sens,high

def gprice(t,X,q,iso,local=None):
    F=t['faces'];D=q[F[:,1:]]-q[F[:,:1]]
    det=np.linalg.det(D)
    if det.min()*det.max()<=0:raise ValueError('affine target triangles fold')
    inv=np.linalg.inv(D);P=X[F[:,1:]]-X[F[:,:1]];mid=q[F].mean(axis=1);rr=np.minimum(1,np.linalg.norm(mid,axis=1));k=iso.k(rr)
    L=inv@P/k[:,None,None];val,V=np.linalg.eigh(L@L.transpose(0,2,1));ell=np.log(val)
    if local is None:return float(abs(ell).max()),[float(val.min()),float(val.max())]
    B,_=local.data(q);bk=B[F].mean(axis=1);norm=mid/np.maximum(rr[:,None],1e-14);li=iso.k(rr,1)/k
    size=ell.shape[0];rows=[];tgt=[];rad=np.minimum(7,(rr*8).astype(int));th=((np.arctan2(mid[:,1],mid[:,0])+np.pi)*12/np.pi).astype(int)%24
    for j in (0,1):
        bad=np.abs(ell[:,j]);sel=set(np.argpartition(bad,-95)[-95:])
        for ix in np.unique(24*rad+th):
            subset=np.flatnonzero(24*rad+th==ix);sel.add(subset[np.argmax(bad[subset])])
        ix=np.array(sorted(sel));ff=F[ix];delta=B[ff[:,1:]]-B[ff[:,:1]]
        v=V[ix,:,j];a=np.einsum('ni,nij,njk->nk',v,inv[ix],delta)
        load=-2*(a[:,:,None]*v[:,None,:]+bk[ix,:,None]*li[ix,None,None]*norm[ix,None,:])
        rows.append(load.reshape(len(ix),-1));tgt.append(ell[ix,j])
    return np.vstack(rows),np.concatenate(tgt)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    def f(name):return next(root.rglob(name))
    inp=np.load(f('attained-admissible-physical-support-mixture.npz'));n=inp['normal'];raw=inp['raw_point'];O=inp['origin'];dp,_=contacts(n,raw,inp['donors']);P=raw+dp@inp['weights'];del dp
    z=np.load(f('true-horizontal-maximum-test-binary-spline-input.npz'));s=Thermal(np.load(f('actual-chiral-parabolic-port-for-the-positive-disk.npz')),np.load(f('actual-complete-spherical-support-cap-and-parabolic-boundary.npz')),cfg)
    s.freeze(z,1,cfg['thermal_peak'],cfg['thermal_width']);C=IntegralClock(s,{**cfg,'velocity_width':.08});x=np.load(f('complete-physical-dirichlet-cap-and-invertible-material-chart.npz'))['x'];iso=Isothermal(C.L,x[147:].reshape(-1,3))
    Ts=grids(C,cfg['spatial_target_grids'])[0];tabs=[attach(t,O,np.load(f(f'spatial-thermal-cap-0-{j}-0.npz')),iso) for j,t in enumerate(Ts)]
    cand=json.loads(f('certified-offset-heads-on-the-same-positive-cap.json').read_text());ids=cand['accepted'];d=np.array(cand['centers'])[ids];w=cand['width'];scores=n@d[:,:3].T+d[:,3];st=[];history=[]
    for j in range(cfg['head_steps']):
        base,e,load,xx=energy(n,P,O,tabs,True);h=np.sum(P*n,axis=1)
        delta,_,_=bump(scores-h[:,None],w);Z=np.concatenate(load)@delta
        v=np.log(np.concatenate(e));pred=np.max(np.abs(v[:,None]+.20*Z),axis=0);best=base;nexthead=None
        for k in np.argsort(pred)[:14]:
            dv,df,bal=bump(scores[:,k]-h,w)
            col=df[:,None]*(d[k,:3]+d[k,3]*n-P)+bal[:,None]*n
            for alpha in (1.,.5,.25,.125):
                err,ee,_,_=energy(n,P+alpha*col,O,tabs)
                if err<best-1e-7:best=err;nexthead=(int(k),alpha,alpha*col,[v.tolist() for v in ee])
        if nexthead is None:break
        k,alpha,change,ee=nexthead;P+=change;st.append([ids[k],alpha]);history.append(dict(step=j+1,head=ids[k],alpha=alpha,E=ee,worst=best))
        print(json.dumps(dict(step=j+1,head=ids[k],alpha=alpha,worst=best)),flush=True)
    h=np.sum(n*(P-O),axis=1);hull=ConvexHull(P-O);nm=hull.equations[:,:3];hh=-hull.equations[:,3];X=[];qs=[]
    for j,t in enumerate(tabs):
        lo,_,_=plane(nm,hh,t['w']);hi,_,_=plane(n,h,t['w']);rr=(lo+hi)/2
        if (lo-hi).max()>1e-7:raise ArithmeticError('brackets cross')
        xx=O+t['w']*rr[:,None];xx[:t['n']]=t['rim'];X.append(xx);qs.append(t['q'].copy())
        t['radial_width']=float((hi-lo).max())
    chart=LocalMap(.21);shape=(len(chart.axis),len(chart.axis),2);layers=[];logs=[]
    def price(qq):return [gprice(t,x,q,iso) for t,x,q in zip(tabs,X,qq)]
    before=price(qs)
    for j in range(cfg['clock_steps']):
        gs=[gprice(t,x,q,iso,chart) for t,x,q in zip(tabs,X,qs)];A=np.vstack([s[0] for s in gs]);y=np.concatenate([s[1] for s in gs]);a=np.vstack((np.c_[A,-np.ones(len(A))],np.c_[-A,-np.ones(len(A))]))
        opt=linprog(np.r_[np.zeros(A.shape[1]),1.],A_ub=a,b_ub=np.r_[-y,y],bounds=[(-.055,.055)]*A.shape[1]+[(0,None)],method='highs')
        if not opt.success:break
        v=opt.x[:-1].reshape(shape);p=np.pad(v,((1,1),(1,1),(0,0)));sl=np.hypot(*[np.linalg.norm(np.diff(p,axis=i),axis=2).max()/.21 for i in (0,1)])+3.75/.22*np.linalg.norm(v,axis=2).max()
        cf=v.reshape(-1,2);fac=min(1,.85/max(sl,1e-20));old=max(s[0] for s in price(qs));ok=False
        for a in (1.,.5,.25,.125,.0625,.03125):
            df=fac*a*cf;qq=[chart.apply(q,None,df)[0] for q in qs]
            try:cost=price(qq)
            except ValueError:continue
            if max(l[0] for l in cost)<old-2e-6:
                qs=qq;layers.append(df);logs.append(dict(j=j+1,lip=sl*fac*a,rows=cost));ok=True;break
        if not ok:break
    after=price(qs);report=dict(heads=st,history=history,charts=logs,initial_registered=before,final_registered=after,radial_width=[t['radial_width'] for t in tabs],dirichlet=[])
    for j,(t,xx,q) in enumerate(zip(tabs,X,qs)):
        E,_=t['disk'].solve(xx);report['dirichlet'].append(eigh(E,t['Z'],eigvals_only=True).tolist());np.savez_compressed(out/f'offset-head-disk-{j}.npz',X=xx,q=q,faces=t['faces'],s=t['ss'],u=t['u'])
    np.savez_compressed(out/'actual-offset-head-physical-cap-and-material-clock.npz',n=n,P=P,raw=raw,O=O,donors=inp['donors'],weights=inp['weights'],head_sequence=np.array(st),head_library=np.array(cand['centers']),chart=np.array(layers))
    (out/'attained-physical-offset-head-and-registered-disk.json').write_text(json.dumps(report,separators=(',',':')))
    print(json.dumps(dict(physical=st,material_steps=len(logs),last_registered=after,initial_registered=before,dirichlet=[(z[0],z[-1]) for z in report['dirichlet']],gap=report['radial_width'])),flush=True)
if __name__=='__main__':main()
