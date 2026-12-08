"""Optimize the two physical stretches under oriented re-registration of saved images.

The two components of a periodic lift change independently. Local modulation
also permits the signed harmonic displacement to vary across the material torus.
Every temporal row uses both adjacent controls. Accepted integer-valued charts
have a positive global Bernstein determinant bound on all spatial and time cells.
"""
from pathlib import Path
import json,time
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
import r940_invert_two_whole_harmonic_torus_lifts_with_clamped_displacement_witnesses_and_retest_the_fixed_tensor_on_the_new_cartesian_movie as harmonic

last=harmonic.last
fix=harmonic.fix
Q=harmonic.Q
N=harmonic.NX*harmonic.NY

def periodic_samples(p,n,m):
    indices=[];values=[]
    for a,k in enumerate((n,m)):
        u=p[:,a]*k;i=np.floor(u).astype(int)[:,None]+np.arange(-2,4)
        indices.append(i%k);values.append(np.nan_to_num(last.SP(u[:,None]-i+3),nan=0.))
    j=(indices[0][:,:,None]*m+indices[1][:,None,:]).reshape(-1)
    v=(values[0][:,:,None]*values[1][:,None,:]).reshape(-1)
    return sparse.csr_matrix((v,j,36*np.arange(len(p)+1)),shape=(len(p),n*m)).toarray()

def modes(target,c):
    # Construct the interpolation grid explicitly; downstream base cubature
    # may use a shifted tensor lattice.
    pp=np.stack(np.meshgrid(np.arange(harmonic.NX)/harmonic.NX,np.arange(harmonic.NY)/harmonic.NY,indexing='ij'),axis=-1).reshape(-1,2)
    small=periodic_samples(pp,8,5);mod=periodic_samples(pp,5,3)
    raw=(target-c)[:,:,None]*mod[:,None,:]
    basis=np.zeros((N,2,2*small.shape[1]+mod.shape[1]))
    n=small.shape[1];basis[:,0,:n]=small;basis[:,1,n:2*n]=small
    # Each coefficient is measured in material-coordinate units.
    div=np.maximum(.0025,np.max(abs(raw),axis=(0,1)));basis[:,:,2*n:]=raw/div
    return basis

def temporal(kn,t):
    k=np.clip(np.searchsorted(kn,t,side='right')-1,0,len(kn)-2)
    f=(t-kn[k])/(kn[k+1]-kn[k])
    return int(k),float(f)

def composed(m,t,p,B,co):
    U=harmonic.fields(B,co);x=(p+U[:,0])%1
    W=m.raw(t,x);J=U[:,1:3];out=W.copy()
    out[:,1:3]=J@W[:,1:3]
    S=W[:,[3,4,4,5]].reshape(-1,2,2,3)
    out[:,3:]=np.einsum('pai,pbj,pijd->pabd',J,J,S,optimize=True)[:,[0,0,1],[0,1,1]]+U[:,3:]@W[:,1:3]
    return out,W,J

def field(m,kn,co,t,p,B):
    k,f=temporal(kn,t)
    return composed(m,t,p,B,(1-f)*co[k]+f*co[k+1])

def scan(m,kn,co,times,p,include_marks=False):
    bb=harmonic.basis(p);L=m.lower(p);peak=0.;largestlog=0.;ss=0.;area=0.
    for t in times:
        Z,_,_=field(m,kn,co,t,p,bb);T=L@Z[:,1:3];s=np.linalg.eigvalsh(T@T.swapaxes(1,2))
        peak=max(peak,float(abs(s-1).max()));largestlog=max(largestlog,float(abs(np.log(s)).max()));ss+=np.mean(np.log(s)**2)
        area=max(area,float(abs(np.log(np.prod(s,axis=-1))/2).max()))
    v=dict(peak=peak,log=largestlog,rms=float(np.sqrt(ss/len(times))),logarea=area)
    if include_marks:
        labels=m.parent.m.base.ms;B=harmonic.basis(labels)
        marks=[field(m,kn,co,t,labels,B)[0][:,0] for t in (kn[0],kn[-1])]
        v['macro']=float(last.base.macro(marks,m.parent.m.base.weights))
    return v

def jacobian(B,W,J,L,U,theta):
    # theta is the existing whitened symmetric eigendirection at each row.
    # Derivatives of F_t with respect to the evaluated material point enter
    # in addition to derivatives of the material lift.
    uc=[(b@U.reshape(N,-1)).reshape(len(W),2,-1) for b in B[:3]]
    dJ=np.stack(uc[1:3],axis=1)
    dF=np.einsum('padk,pdi->paik',dJ,W[:,1:3],optimize=True)
    H=W[:,[3,4,4,5]].reshape(-1,2,2,3)
    dF+=np.einsum('pad,pdei,pek->paik',J,H,uc[0],optimize=True)
    e=np.einsum('pa,pab->pb',theta,L)
    u=np.einsum('pa,pad,pdi->pi',e,J,W[:,1:3])
    return 2*np.einsum('pi,pa,paik->pk',u,e,dF,optimize=True)

def rows(m,kn,controls,banks,times,p,trust):
    b=harmonic.basis(p);fullL=m.lower(p);nper=banks[0].shape[-1];nall=nper*len(kn)
    rr=[];cc=[];vv=[];upper=[];nrows=0;fd=None
    for number,t in enumerate(times):
        k,f=temporal(kn,t);Z,W,J=field(m,kn,controls,t,p,b);T=fullL@Z[:,1:3]
        eig,dirs=np.linalg.eigh(T@T.swapaxes(1,2));score=abs(eig-1).max(1)
        idx=np.unique(np.r_[last.leaders(p,score,34),np.argsort(score)[-15:],np.arange(number%23,len(p),max(1,len(p)//12))])
        # Two eigenvalues on both signs. If their separation is small, two
        # bisecting directions are present as well; each accepted field is
        # independently tested on both exact eigenvalues.
        theta=np.concatenate([dirs[idx,:,0],dirs[idx,:,1],(dirs[idx,:,0]+dirs[idx,:,1])/np.sqrt(2)])
        ii=np.tile(idx,3);bb=[x[ii] for x in b[:3]];L=fullL[ii]
        value=np.sum((np.einsum('pa,pai->pi',theta,T[ii]))**2,axis=1)-1
        slices=[]
        for jj,w in ((k,1-f),(k+1,f)):
            if w<1e-14:continue
            d=jacobian(bb,W[ii],J[ii],L,banks[jj],theta)*w;slices.append((jj,d))
        if fd is None and len(slices)==2:
            j,d=slices[0];v=np.cos(np.arange(nper)+.7);dt=2e-7
            jacfield=(banks[j]@v)*(1-f)
            current=(1-f)*controls[k]+f*controls[k+1]
            def cost(a):
                Y=composed(m,t,p[ii],harmonic.basis(p[ii]),current+a*jacfield)[0]
                return np.sum((np.einsum('pa,pab,pbi->pi',theta,L,Y[:,1:3]))**2,axis=1)
            fd=float(np.max(abs((cost(dt)-cost(-dt))/(2*dt)-d@v)))
        for sg in (1.,-1.):
            v0=nrows+np.arange(len(ii));upper.extend((-sg*value).tolist())
            for jj,d in slices:
                ix,jx=np.nonzero(abs(d)>1e-13)
                rr.extend((v0[ix]).tolist());cc.extend((jj*nper+jx).tolist());vv.extend((sg*d[ix,jx]).tolist())
            rr.extend(v0.tolist());cc.extend([nall]*len(ii));vv.extend([-1.]*len(ii))
            nrows+=len(ii)
    C=sparse.csr_matrix((vv,(rr,cc)),shape=(nrows,nall+1))
    ans=linprog(np.r_[np.zeros(nall),1.],A_ub=C,b_ub=np.asarray(upper),
                bounds=[(-trust,trust)]*nall+[(0.,None)],method='highs-ipm')
    if not ans.success:raise RuntimeError(ans.message)
    z=ans.x[:-1].reshape(len(kn),nper)
    return np.array([a@v for a,v in zip(banks,z)]),dict(rows=nrows,controls=nall,matrix_nnz=C.nnz,peak=float(ans.x[-1]),fd=fd)

def main():
    start=time.monotonic();m=harmonic.Movie()
    doc=np.load(next(Path('two-harmonic').rglob('two-global-positive-material-chart-lifts-on-the-continued-cartesian-worlds.npz')))
    if np.any(doc['source']) or np.any(doc['image']):raise ValueError('new start is the retained identity')
    kn=m.kn;raw=doc['raw_all'];bc=doc['reference'];banks=[modes(bc,c) for c in raw];current=np.zeros_like(raw,dtype=np.int64)
    p=fix.pts(73,41,.149,.591);ts=np.unique(np.r_[kn,(kn[:-1]+kn[1:])/2,np.linspace(kn[0],kn[-1],32)])
    hp=fix.pts(109,61,.716,.469);ht=np.unique(np.r_[kn,np.linspace(kn[0],kn[-1],103)])
    init=scan(m,kn,current/Q,ht,hp,True);best=init;history=[]
    for stage in range(3):
        delta,model=rows(m,kn,current/Q,banks,ts,p,.00075/(stage+1)**.5)
        scale=0.;tests=[]
        for a in (1.,.5,.25,.125,.0625):
            trial=current+np.rint(Q*a*delta).astype(np.int64);det=harmonic.minjac(trial)
            if det<=0:continue
            v=scan(m,kn,trial/Q,ht,hp,True);tests.append([a,det,v])
            if v['peak']<best['peak']-2e-6 and v['macro']>.3*last.DMAX+.003:
                current=trial;best=v;scale=a;break
        history.append(dict(model=model,scale=scale,tests=tests))
        print('TRUE LOCALLY SIGNED MATERIAL STEP',stage,model,scale,best,flush=True)
        if not scale:break
    xp=fix.pts(131,73,.337,.829);xt=np.unique(np.r_[kn,np.linspace(kn[0],kn[-1],119)])
    old=scan(m,kn,np.zeros_like(current),xt,xp,True);final=scan(m,kn,current/Q,xt,xp,True)
    validation=bool(final['peak']<old['peak'] and final['macro']>.3*last.DMAX+.003)
    proposed=current.copy()
    if not validation:current=np.zeros_like(current);final=old
    out=dict(accepted=int(sum(row['scale']>0 for row in history)),held_selection=validation,
             initial=old,final=final,first_held=[init,best],det_integer=harmonic.minjac(current),denominator=Q,
             stations=len(xp),times=len(xt),seconds=time.monotonic()-start)
    np.savez_compressed('globally-invertible-local-signed-torus-material-charts.npz',coef=current,proposed=proposed,kn=kn,Q=Q,parent=48127346629)
    Path('physical-stretch-constrained-local-material-registrations.json').write_text(json.dumps(dict(summary=out,history=history)))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)
if __name__=='__main__':main()
