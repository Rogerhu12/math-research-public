"""Continue the stored whole-disk world fields using a distributed relative-tensor derivative and finite exchanges."""
from pathlib import Path
import json,sys
import numpy as np
from scipy import sparse
from r940_cover_the_entire_registered_material_disk_with_two_independent_physical_spline_fields_against_both_finite_gram_pencils import Bank,Disk,Lattice,TAU,price,old,upper,candidates,solve,valid

def rowscale(a,v):return a.multiply(v[:,None]).tocsr()
def tangent_derivatives(T,w0,w1):
    cols=[[],[],[]];n=w0.shape[1]
    for j in range(3):
        cols[0].append(rowscale(w0,2*T[:,0,j]));cols[1].append(rowscale(w0,T[:,1,j])+rowscale(w1,T[:,0,j]));cols[2].append(rowscale(w1,2*T[:,1,j]))
    order=np.arange(3*n).reshape(3,n).T.ravel()
    return [sparse.hstack(x,format='csr')[:,order] for x in cols]
def metric(Z):
    T=Z[:,:,1:3];g=T@T.swapaxes(2,3);L=np.linalg.inv(np.linalg.cholesky(g[0]));B=L@g[1]@L.swapaxes(1,2)
    return np.stack((B[:,0,0]-1,np.sqrt(2)*B[:,0,1],B[:,1,1]-1)).ravel(),L
def full_normal(Z,B,ids,peak,verify=False):
    q=Z[:,ids];R,L=metric(q);n=len(ids);T0=L@q[0,:,1:3];T=L@q[1,:,1:3];C=T@T.swapaxes(1,2);P=B.a[6*ids+1];Q=B.a[6*ids+2]
    w0=rowscale(P,L[:,0,0]);w1=rowscale(P,L[:,1,0])+rowscale(Q,L[:,1,1]);a,b,c=tangent_derivatives(T0,w0,w1);g,h,k=tangent_derivatives(T,w0,w1)
    rows=[sparse.hstack((-rowscale(a,C[:,0,0]),g),format='csr'),
          np.sqrt(2)*sparse.hstack((-.5*rowscale(a+c,C[:,0,1])-rowscale(b,C[:,0,0]),h),format='csr'),
          sparse.hstack((-2*rowscale(b,C[:,0,1])-rowscale(c,C[:,1,1]),k),format='csr')]
    J=sparse.vstack(rows,format='csr');E=np.abs(np.linalg.eigvalsh(C)-1).max(axis=1);wt=.035+np.minimum(1.15,E/peak)**8;wt=wt/wt.sum();weight=np.tile(wt,3)
    if verify:
        dv=np.sin(np.arange(J.shape[1])*.71).reshape(2,-1,3);dT=np.stack([B[ids]@v for v in dv]);eps=1e-7
        fd=(metric(q+eps*dT)[0]-metric(q-eps*dT)[0])/(2*eps);err=float(np.max(abs(fd-J@dv.ravel())));print('DISTRIBUTED TRUE FREE INITIAL CHOLESKY DERIVATIVE',err,len(ids),flush=True)
        if err>2e-7:raise ValueError('actual relative-tensor derivative')
    H=(J.T@rowscale(J,weight)).tocsc();grad=J.T@(R*weight)
    # Both objective weights are fixed during the current convex solve.
    return 72*H+sparse.eye(J.shape[1],format='csc')*.22,72*grad
def offenders(v,current,r,ys,us):
    p,e,k=price(v,r);g=e.reshape(len(ys),len(us));mi=set(np.argsort(e)[-24:]);fi=set()
    for a in np.array_split(np.arange(len(ys)),13):
        for b in np.array_split(np.arange(len(us)),9):
            q=g[np.ix_(a,b)];i,j=np.unravel_index(q.argmax(),q.shape)
            if q[i,j]>=.965*current:mi.add(a[i]*len(us)+b[j])
    for q in k:
        if q.max()>.982:
            fi.update(np.argsort(q)[-22:])
    return mi,fi
def run(root,out):
    out.mkdir(exist_ok=True);d=Disk(root);of,=root.rglob('actual-local-world-fields-on-the-registered-cap-pair.npz');prior=np.load(of);lf,=root.rglob('actual-globally-covered-independent-waist-cap-worlds.npz');z=np.load(lf)
    M=prior['polar'];D=float(prior['D0_upper']);C=z['coefficients'].copy();saved=float(z['D0_upper'])
    ys=np.unique(np.r_[0.,(np.arange(111)+.27)/111,np.arange(0,512,3)/512,np.arange(21)/21,[.064453125,.185546875,.861328125,.875,.99609375,1-1.8e-7]]);us=TAU*(np.arange(137)+.423)/137
    w=old(Bank(d,ys,us,M),d,prior);B=Lattice(w,d,int(z['m']))
    if not np.array_equal(B.centers,z['centers']) or abs(upper(D,C[0])-saved)>1e-12:raise ValueError('inconsistent saved representation')
    cur=B.add(w.z,C);r=saved/10;ids0=np.arange(len(w.y));i0=ids0[(ids0%len(us))%3==0];forced=set();fguard=set();hist=[];stack=[];trust=.0018
    for step in range(12):
        ids,feet,peak=candidates(cur,r,ys,us,forced);gauss=full_normal(cur,B,i0,peak,verify=step==0);best=None;sig=[]
        for exchange in range(5):
            ids=np.array(sorted(set(ids)|forced));feet=np.array(sorted(set(feet)|fguard))
            dc,meta=solve(cur,B,ids,feet,C,r,.94*peak,trust,objective=gauss)
            if dc is None:break
            newm=set();newf=set()
            for back in range(9):
                alpha=2.**-back;coef=C+alpha*dc;diam=upper(D,coef[0])
                if diam>2.109:continue
                v=B.add(w.z,coef);pp,e,ks=price(v,diam/10)
                if back==0:
                    newm,newf=offenders(v,peak,diam/10,ys,us);sig.append([exchange,len(ids),len(feet),pp['peak'],max(pp['focal']),meta[0]])
                if pp['peak']>=peak-2e-7 or not valid(pp):continue
                pp,_,_=price(v,diam/10,True)
                if not valid(pp):continue
                if best is None or pp['peak']<best[0]:best=(pp['peak'],alpha,diam,coef,v,pp,meta)
                break
            added=len((newm-forced)-set(ids))+len((newf-fguard)-set(feet));forced|=newm;fguard|=newf
            if best is not None and best[1]>=.35 or not added:break
        if best is None:
            trust*=.48;print('KEEP ACTUAL GLOBAL PARENT',step,sig,flush=True)
            if trust<1.1e-5:break
            continue
        _,alpha,diam,C,cur,p,meta=best;r=diam/10;stack.append(C.copy());hist.append(dict(step=step,alpha=alpha,D=diam,price=p,exchange=sig))
        print('ACCEPT DISTRIBUTED FINITE WORLD STEP',json.dumps(hist[-1]),flush=True)
        trust=np.clip(trust*(1.12 if alpha>=.5 else .82),.00015,.0035)
        _,e,k=price(cur,r);forced={i for i in forced if e[i]>.83*e.max()};fguard={i for i in fguard if k[:,i].max()>.91}
    yy=np.unique(np.r_[np.arange(512)/512,(np.arange(173)+.63)/173,np.arange(21)/21,1-1.8e-7]);uu=TAU*(np.arange(233)+.719)/233;f=old(Bank(d,yy,uu,M),d,prior);bf=Lattice(f,d,int(z['m']))
    parent=price(bf.add(f.z,z['coefficients']),saved/10,True)[0]
    if abs(parent['peak']-.02576660752177906)>3e-7:raise ValueError('independent actual parent mismatch')
    best=None;held=[];bound=parent['peak']
    for ix in sorted(set(range(0,len(stack),2))|({len(stack)-1} if stack else set())):
        c=stack[ix];diam=hist[ix]['D'];vv=bf.add(f.z,c);p,e,k=price(vv,diam/10,True);j=int(e.argmax());p['site']=[float(f.y[j]),float(f.u[j])];held.append((ix,diam,p))
        if p['peak']<bound and valid(p):
            best=ix;bound=p['peak'];np.savez_compressed(out/'actual-distributed-global-two-cap-fields.npz',coefficients=c,centers=bf.centers,m=bf.m,D0_upper=diam)
    (out/'distributed-two-world-return.json').write_text(json.dumps(dict(history=hist,held=held,best=best)))
    print('REFINED DISTRIBUTED TWO WORLD RETURN',json.dumps(dict(parent=parent,best=best,held=held)),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
