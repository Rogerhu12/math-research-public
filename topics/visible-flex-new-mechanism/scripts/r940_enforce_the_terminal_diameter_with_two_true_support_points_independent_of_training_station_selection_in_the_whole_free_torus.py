"""One shared tensor and three free physical coefficients in time on the actual two-mark torus."""
import json,time
from pathlib import Path
import numpy as np
import scipy.sparse as sp
from scipy.spatial import cKDTree,ConvexHull,distance
import clarabel
import canonical as C
R=.992;D=9.92
I2=np.eye(2)
def frame(t):
    j=min(int(2*t),1);a=2*t-j;h=a**3*(10-15*a+6*a*a);w=np.zeros(3);w[j:j+2]=[1-h,h];return w
def flat(a,b):return (a[...,None]*b[...,None,:]).reshape(len(a),-1)
def dot(a,b):return np.einsum('...i,...i->...',a,b)
def physical_basis(W):
    """Cartesian affine, quadratic and smooth local displacements, differentiated through the physical two-jet."""
    X=W[:,0];n=len(W);Ta=W[:,1:3];q=W[:,3:];co=[];gr=[];hs=[]
    for i in range(3):
        co.append(X[:,i]/4);gr.append(np.broadcast_to(np.eye(3)[i]/4,(n,3)));hs.append(np.zeros((n,3,3)))
    for i,j in [(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)]:
        co.append(X[:,i]*X[:,j]/12)
        gr.append((X[:,i,None]*np.eye(3)[j]+X[:,j,None]*np.eye(3)[i])/12)
        g=(np.outer(np.eye(3)[i],np.eye(3)[j])+np.outer(np.eye(3)[j],np.eye(3)[i]))/12
        hs.append(np.broadcast_to(g,(n,3,3)))
    sites=[(r*np.cos(a),r*np.sin(a),z,h) for z in (-2.7,0.,2.7) for a in np.arange(7)*2*np.pi/7 for r,h in [(2.2,2.3)]]
    sites.extend((r*np.cos(a),r*np.sin(a),0.,1.8) for a in np.arange(4)*np.pi/2 for r in (1.1,3.2))
    for x,y,z,h in sites:
        g=-(X-np.array([x,y,z]))/h**2;v=np.exp(-np.sum((X-np.array([x,y,z]))**2,axis=1)/(2*h*h))
        co.append(v);gr.append(v[:,None]*g);hs.append(v[:,None,None]*(g[:,:,None]*g[:,None,:]-np.eye(3)/h**2))
    val=np.stack(co,axis=1);g=np.stack(gr,axis=1);db=np.einsum('nij,nkj->nik',Ta,g)
    h=np.stack(hs,axis=1);hb=np.einsum('nid,nkde,nje->nijk',Ta,h,Ta)
    extra=np.einsum('nid,nkd->nik',q,g)+np.stack([hb[:,0,0],hb[:,0,1],hb[:,1,1]],axis=1)
    return np.concatenate([val[:,None,:],db,extra],axis=1)
def center_basis(v,u,z):
    Y=z.coords(v,u)[0];p,q=(2*np.pi*Y).T;out=[np.ones_like(p)]
    for a,b in [(1,0),(0,1),(1,1),(1,-1),(2,0),(0,2)]:
        ph=a*p+b*q;out.extend([np.cos(ph),np.sin(ph)])
    return np.stack(out,axis=1)
def tensorfield(h,coef):
    H=h@coef;S=H[:,[0,1,1,2]].reshape(-1,2,2)
    e,U=np.linalg.eigh(S);ex=np.exp(e);d=e[:,1]-e[:,0]
    f=np.divide(ex[:,1]-ex[:,0],d,out=np.exp(e.mean(axis=1)),where=d>1e-8)
    D=np.stack([ex[:,0],f,f,ex[:,1]],axis=1).reshape(-1,2,2)
    E=(U*ex[:,None,:])@U.swapaxes(-1,-2);out=[]
    for M in [np.array([[1.,0],[0,0]]),np.array([[0.,1],[1,0]]),np.array([[0.,0],[0,1.]])]:
        a=U@((U.swapaxes(-1,-2)@M@U)*D)@U.swapaxes(-1,-2);out.append(a)
    return E,np.stack(out,axis=-1)
def setup(W,v,u,times,z,reference,cl):
    n=len(v);ie=np.linalg.inv(np.linalg.cholesky(reference[:,1:3]@reference[:,1:3].swapaxes(-1,-2)))
    # A smoothed explicit time-pair center. It is constant in the optimization, and the free tensor factor may move.
    w1=W[-1][:,1:3];g=ie@(w1@w1.swapaxes(-1,-2))@ie.swapaxes(-1,-2)
    d,U=np.linalg.eigh(g);half=(U*np.sqrt(d)[:,None,:])@U.swapaxes(-1,-2)
    p=np.linalg.inv(np.linalg.cholesky(half))@ie
    h=center_basis(v,u,z)
    return dict(W=W,b=[physical_basis(w) for w in W],p=p,h=h,t=times,cl=cl,marks=[np.argmin(abs(v)+abs(u-a)) for a in [np.pi/2,3*np.pi/2]])
def terminal_support():
    from scipy.optimize import minimize
    bank=C.SpineIntegrals();query=C.AreaCoordinates(1.,bank);v=np.linspace(0,C.V,100,endpoint=False);u=np.linspace(0,2*np.pi,160,endpoint=False)
    vv,uu=np.meshgrid(v,u,indexing='ij');W,_=C.M.raw(vv,uu,query.a,query.beta)
    d=np.array([.625,0.,.780625]);d/=np.linalg.norm(d);v0=(W[:,:,0]@d).ravel()
    pairs=[]
    def val(x,sign):
        w=C.M.raw(np.array([x[0]]),np.array([x[1]]),query.a,query.beta)[0][0]
        return sign*(w[0]@d),sign*(w[1:3]@d)
    for sign in (1.,-1.):
        ix=np.argmin(sign*v0);x0=np.array([vv.flat[ix],uu.flat[ix]])
        opt=minimize(val,x0,args=(sign,),jac=True,method='BFGS',options={'gtol':1e-11,'maxiter':80})
        x=opt.x;w=C.M.raw(np.array([x[0]]),np.array([x[1]]),query.a,query.beta)[0][0]
        pairs.append(w)
    W=np.stack(pairs);B=physical_basis(W)[:,0];width=float((W[1,0]-W[0,0])@d)
    assert width>10.10
    return W[:,0],B,d
SUPPORT=None

def full_rows(loc,tw,n,dc):
    out=np.zeros((len(loc),n))
    for i,w in enumerate(tw):
        if w:out[:,i*dc:(i+1)*dc]=w*loc
    return out
def actual(data,c,hc,linear=False):
    W,bb,pr,hh,times,cl=(data[k] for k in ('W','b','p','h','t','cl'));nr=3*c[0].size+hc.size+1;dc=c[0].size;hn=3*dc
    E,dE=tensorfield(hh,hc);ei=np.linalg.inv(np.linalg.cholesky(E))
    rows=[];scalars=[];metrics=[];poses=[];states=[];drows=[];marks=data['marks'];allcur=[];allball=[];ranges=[]
    for t,w,b in zip(times,W,bb):
        tw=frame(t);pcoef=np.einsum('i,ikd->kd',tw,c)
        Y=w+np.einsum('nsk,kd->nsd',b,pcoef);X=Y[:,0]
        T=pr@Y[:,1:3];B=pr@b[:,1:3];G=T@T.swapaxes(-1,-2)
        eig=np.linalg.eigvalsh(ei@G@ei.swapaxes(-1,-2));lp=np.log(eig);peak=np.max(abs(lp),axis=1)
        N=-np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
        Tw=Y[:,1:3];ig=np.linalg.inv(Tw@Tw.swapaxes(-1,-2));acc=Y[:,3:]
        II=-np.einsum('nj,nij->ni',N,acc)[:,[0,1,1,2]].reshape(-1,2,2)
        L=np.linalg.inv(np.linalg.cholesky(Tw@Tw.swapaxes(-1,-2)))
        kv,kvv=np.linalg.eigh(L@II@L.swapaxes(-1,-2));allcur.append(float(abs(kv).max()))
        matrows=[]
        order=np.argsort(peak)[::-1];idx=np.unique(np.r_[order[:20],order[:min(len(order),300):8],np.arange(len(X))[::max(1,len(X)//17)]])
        if linear:
            for a,j in ((0,0),(0,1),(1,1)):
                matrows.append(flat(B[idx,a],T[idx,j])+flat(B[idx,j],T[idx,a]))
            rates=np.stack(matrows,axis=1)
            de=dE[idx][:,[0,0,1],[0,1,1]]
            metric_dE=(hh[idx,None,:,None]*de[:,:,None,:]).reshape(len(idx),3,-1)
            metrics.append((t,tw,idx,G[idx],rates,E[idx],metric_dE))
        def add(val,row,scale=None):
            val=np.asarray(val);scalars.extend(val.tolist())
            if linear:
                rows.append(full_rows(row,tw,nr,dc))
        for pos in (0,1):
            sg=1. if pos==0 else -1.
            vals=1+sg*R*kv[:,pos]
            sort=np.argsort(vals);ix=np.unique(np.r_[sort[:30],sort[:190:6],np.arange(0,len(X),max(1,len(X)//12))]);vals=vals[ix]
            row=None
            if linear:
                e=np.einsum('nji,nj->ni',L[ix],kvv[ix,:,pos]);ev=kv[ix,pos]
                V0=np.einsum('ni,nij->nj',e,Tw[ix]);eB=np.einsum('ni,nij->nj',e,b[ix,1:3]);cw=np.stack([e[:,0]**2,2*e[:,0]*e[:,1],e[:,1]**2],axis=1)
                acc0=np.einsum('ni,nij->nj',cw,acc[ix]);accB=np.einsum('ni,nij->nj',cw,b[ix,3:])
                u=np.einsum('nij,njk,nk->ni',ig[ix],Tw[ix],acc0)
                dk=flat(np.einsum('ni,nij->nj',u,b[ix,1:3])-accB,N[ix])-2*ev[:,None]*flat(eB,V0)
                row=sg*R*dk
            add(vals,row)
        def dn(ix,direction):
            aa=np.einsum('nij,njk,nk->ni',ig[ix],Tw[ix],direction)
            return -flat(np.einsum('ni,nij->nj',aa,b[ix,1:3]),N[ix])
        minball=1.;tree=cKDTree(X[cl])
        for sign in (-1,1,2):
            p=X[cl]+(sign if sign!=2 else 1)*R*N[cl]
            tr=cKDTree(X[cl]-R*N[cl]) if sign==2 else tree
            _,jj=tr.query(p,k=10);ip=np.repeat(cl,jj.shape[1]);iq=cl[jj.ravel()]
            dd=X[iq]-X[ip];ss=dot(dd,dd);ok=ss>.085**2
            ip,iq,dd,ss=ip[ok],iq[ok],dd[ok],ss[ok]
            if sign==2:ray=dd-R*(N[ip]+N[iq]);val=(dot(ray,ray)-4*R**2)/ss
            else:ray=dd-sign*R*N[ip];val=(ss-2*sign*R*dot(N[ip],dd))/ss
            i=np.argsort(val)[:38];minball=min(minball,float(val.min()))
            row=None
            if linear:
                pp,qq=ip[i],iq[i]
                row=2*flat(b[qq,0]-b[pp,0],ray[i])
                if sign==2:row-=2*R*(dn(pp,ray[i])+dn(qq,ray[i]))
                else:row-=2*sign*R*dn(pp,dd[i])
                row=(row-2*val[i,None]*flat(b[qq,0]-b[pp,0],dd[i]))/ss[i,None]
            add(val[i],row)
        allball.append(minball);mi,mj=marks;mv=X[mj]-X[mi];mc=float(np.linalg.norm(mv))
        if t==0:
            mrow=full_rows(flat((b[mj,0]-b[mi,0])[None],(mv/mc)[None]),tw,nr,dc) if linear else None;mstart=mc
            cv=cl[ConvexHull(X[cl]).vertices];ds=distance.cdist(X[cv],X[cv]);sd=float(ds.max())
            i,j=np.unravel_index(np.argsort(ds.ravel())[-32::2],ds.shape);dist=ds[i,j];dr=(X[cv[j]]-X[cv[i]])/dist[:,None]
            add(D-dist,-flat(b[cv[j],0]-b[cv[i],0],dr) if linear else None)
            ranges.append(sd)
        if t==1:
            scalars.append(mstart-mc-.6*D)
            if linear:rows.append(mrow-full_rows(flat((b[mj,0]-b[mi,0])[None],(mv/mc)[None]),tw,nr,dc))
            wX,wB,direc=SUPPORT
            fixed=wX+wB@pcoef;width=float((fixed[1]-fixed[0])@direc)
            ranges.extend([mc,width,mstart]);add([width-D-.035],flat((wB[1]-wB[0])[None],direc[None]) if linear else None)
        states.append(dict(t=float(t),log=float(peak.max()),rms=float(np.sqrt(np.mean(lp**2))),eig=[float(eig.min()),float(eig.max())],curvature=allcur[-1],ball=minball))
        poses.append(Y)
    rec=dict(states=states,log=max(q['log'] for q in states),rms=np.mean([q['rms'] for q in states]),geometry_min=float(np.min(scalars)),range=ranges,curvature=max(allcur),ball=min(allball))
    return rec,poses,metrics,rows,np.array(scalars)

def solver(mt,geo,bs,tau,c,hc,trust):
    dc=c[0].size;hn=3*dc;n=hn+hc.size+1
    Ar=[-np.vstack(geo),np.eye(n),-np.eye(n)]
    low=np.r_[np.full(hn,trust),np.full(hc.size,.09),.35];hi=low.copy();hi[-1]=.08
    bv=[np.where(bs>0,.96*bs,bs)+3e-10,hi,low];cones=[clarabel.NonnegativeConeT(len(bs)+2*n)]
    transform=np.array([[1.,0.,1.],[1.,0.,-1.],[0.,2.,0.]])
    for t,tw,ix,g,gm,e,em in mt:
        for upper,sign in ((True,1.),(False,-1.)):
            k=np.exp(sign*tau)
            K=sign*(k*e-g);entries=K[:,[0,0,1],[0,1,1]]
            Dm=np.zeros((len(ix),3,n))
            for j,w in enumerate(tw):
                if w:Dm[:,:,j*dc:(j+1)*dc]=-sign*w*gm
            Dm[:,:,hn:-1]=sign*k*em;Dm[:,:,-1]=k*e[:,[0,0,1],[0,1,1]]
            Ar.append(-np.einsum('ij,pjk->pik',transform,Dm).reshape(-1,n));bv.append((entries@transform.T).ravel())
            cones.extend([clarabel.SecondOrderConeT(3) for _ in ix])
    A=sp.vstack([sp.csc_matrix(b) for b in Ar],format='csc');b=np.concatenate(bv)
    linear_count=len(bs)+2*n
    cones0=b[linear_count:].reshape(-1,3)
    zero_feas=min(b[:linear_count].min(),np.min(cones0[:,0]-np.linalg.norm(cones0[:,1:],axis=1)))
    print('STRICT_ORIGIN_FEASIBILITY',float(zero_feas),float(np.min(bs)),float(np.min(cones0[:,0]-np.linalg.norm(cones0[:,1:],axis=1))),flush=True)
    if zero_feas<-.000002:raise ValueError(('invalid origin',zero_feas,bs.argmin(),bs.min()))
    cost=np.zeros(n);cost[-1]=1
    sett=clarabel.DefaultSettings();sett.verbose=False;sett.max_iter=110;sett.tol_feas=3e-8;sett.tol_gap_abs=4e-8;sett.tol_gap_rel=4e-8
    reg=np.r_[np.full(hn,.035),np.full(hc.size,.025),.04]
    sol=clarabel.DefaultSolver(sp.diags(reg,format='csc'),cost,A,b,cones,sett).solve()
    if str(sol.status) not in ('Solved','AlmostSolved'):
        from scipy.optimize import linprog
        C0=A[linear_count::3,:];C1=A[linear_count+1::3,:];C2=A[linear_count+2::3,:]
        b0,b1,b2=cones0.T;AA=[A[:linear_count,:]];BB=[b[:linear_count]]
        def append_cut(u,v):
            AA.append(C0-sp.diags(u)@C1-sp.diags(v)@C2);BB.append(b0-u*b1-v*b2)
        for ang in np.arange(8)*np.pi/4:
            append_cut(np.full(len(b0),np.cos(ang)),np.full(len(b0),np.sin(ang)))
        outer=None
        for cut in range(18):
            lp=linprog(cost,A_ub=sp.vstack(AA,format='csr'),b_ub=np.concatenate(BB),bounds=(None,None),method='highs')
            if not lp.success:break
            z=lp.x;d0=b0-C0@z;d1=b1-C1@z;d2=b2-C2@z;norm=np.hypot(d1,d2)
            violation=max(-float(np.min(b[:linear_count]-A[:linear_count,:]@z)),float(np.max(norm-d0)))
            outer=[cut,violation]
            if violation<=3e-7:return z,'HiGHS full-cone-checked after '+str(sol.status),violation
            den=np.maximum(norm,1e-16);append_cut(d1/den,d2/den)
        return None,str(sol.status)+'; support LP '+str(outer),None
    z=np.asarray(sol.x);delta=b-A@z;nlin=len(bs)+2*n;oc=delta[nlin:].reshape(-1,3)
    v=max(-float(delta[:nlin].min()),float(np.max(np.linalg.norm(oc[:,1:],axis=1)-oc[:,0])))
    return z,str(sol.status),v

def subset(v,u,w,iv,iu):
    iv=np.unique(np.r_[np.clip(iv,0,len(v)-1),0]);iu=np.unique(np.r_[np.clip(iu,0,len(u)-1),np.argmin(abs(u-np.pi/2)),np.argmin(abs(u-3*np.pi/2))])
    vv,uu=np.meshgrid(v[iv],u[iu],indexing='ij')
    return vv.ravel(),uu.ravel(),w[:,iv[:,None],iu[None,:]].reshape(9,-1,6,3)

def getheld(b,z,v,u,times):
    return np.array([C.registered(z,C.AreaCoordinates(t,b),v,u,0.)[0] for t in times])
def check(data,c,hc):
    initial,res,mt,geo,bs=actual(data,c,hc,True);t,tw,idx,g,gm,e,em=mt[3]
    rng=np.random.default_rng(9531);dc=rng.normal(size=c.shape);dh=rng.normal(size=hc.shape);step=1e-6;v=np.array([.60,-.80]);iw=7;j=idx[iw];k=1.3
    ux=(v[0]**2,2*v[0]*v[1],v[1]**2)
    f=float(np.array(ux)@(k*em[iw]@dh.ravel()-gm[iw]@np.einsum('i,ikd->kd',tw,dc).ravel()))
    def ev(a):
        Y=data['W'][3][j]+data['b'][3][j]@np.einsum('i,ikd->kd',tw,c+a*dc)
        T=data['p'][j]@Y[1:3];E=tensorfield(data['h'][[j]],hc+a*dh)[0][0]
        return float(v@(k*E-T@T.T)@v)
    fd=(ev(step)-ev(-step))/(2*step)
    assert abs(fd-f)<1.5e-6,(fd,f)
    return dict(absolute=abs(fd-f),finite=fd,analytic=f)
def main():
    global SUPPORT
    SUPPORT=terminal_support()
    tic=time.monotonic();out=Path('result');out.mkdir(exist_ok=True)
    z0=np.load('staged/previous.npz');v=z0['v'];u=z0['theta'];w=z0['six'];time9=z0['t']
    bank=C.SpineIntegrals();z=C.AreaCoordinates(0.,bank)
    v1,u1,w1=subset(v,u,w,np.arange(0,len(v),3),np.arange(0,len(u),3));t17=np.linspace(0,1,17)
    mid=getheld(bank,z,v1,u1,t17[1::2]);new=np.empty((17,)+w1.shape[1:]);new[::2]=w1;new[1::2]=mid
    data=setup(new,v1,u1,t17,z,w1[0],np.arange(len(v1)))
    va,ua,wa=subset(v,u,w,np.arange(1,len(v),3),np.arange(1,len(u),3))
    hard=setup(wa,va,ua,time9,z,wa[0],np.arange(len(va)))
    oldrep=json.loads(Path('staged/previous-joint.json').read_text());print('PRIOR_GEOMETRY_BASE',[(q['geometry_min'],q['range']) for q in oldrep['base']],flush=True)
    c=np.zeros((3,data['b'][0].shape[-1],3));hc=np.zeros((data['h'].shape[-1],3))
    fd=check(data,c,hc);history=[];baseline=[]
    print('FULL_JOINT_DIFFERENTIAL',fd,flush=True)
    for i in range(9):
        r,ps,mt,g,bs=actual(data,c,hc,True);r2,ps2,mt2,g2,bs2=actual(hard,c,hc,True)
        if i==0:
            baseline=[r,r2];print('ACTUAL_PHYSICAL_ORIGIN',[(q['geometry_min'],q['range']) for q in baseline],flush=True)
        old=max(r['log'],r2['log']);zstep,st,viol=solver(mt+mt2,g+g2,np.r_[bs,bs2],old,c,hc,.060 if i<4 else .082)
        step=0.;last=None
        if zstep is not None:
            dc=zstep[:c.size].reshape(c.shape);dh=zstep[c.size:-1].reshape(hc.shape)
            for a in (1.,.55,.30,.15,.075,.035,.015,.006,.002):
                a0=actual(data,c+a*dc,hc+a*dh)[0];a1=actual(hard,c+a*dc,hc+a*dh)[0]
                peak=max(a0['log'],a1['log']);gm=min(a0['geometry_min'],a1['geometry_min']);last=[peak,gm]
                if peak<old-2e-7 and gm>=-2e-6:
                    step=a;c+=a*dc;hc+=a*dh;break
        history.append(dict(iter=i,before=old,status=st,raw=viol,alpha=step,after=last,predicted_dtau=None if zstep is None else float(zstep[-1])))
        print('FREE_INITIAL_SHAPE_AND_COMMON_TENSOR',history[-1],flush=True)
        if not step:break
    final=actual(data,c,hc);cfit=actual(hard,c,hc)[0]
    vv=np.unique(C.M.M.layout(32,4,.617)[0][:,0]);uu=np.unique(np.r_[np.pi/2,3*np.pi/2,np.pi/2+(np.arange(46)+.673)*2*np.pi/46])
    vh,uh=np.meshgrid(vv,uu,indexing='ij');vh=vh.ravel();uh=uh.ravel()
    t33=np.linspace(0,1,33);wh=getheld(bank,z,vh,uh,t33)
    held=setup(wh,vh,uh,t33,z,wh[0],np.arange(len(vh))[::2])
    orig=actual(held,c*0,hc*0)[0];full=actual(held,c,hc);audit=full[0]
    field=np.array(full[1])[::4,::3];np.savez_compressed(out/'whole-joint-free-initial-torus-and-positive-tensor.npz',physical_controls=c,tensor_controls=hc,v=vh[::3],theta=uh[::3],t=t33[::4],six=field)
    rep=dict(fd=fd,hist=history,base=baseline,train=final[0],training_alt=cfit,held_start=orig,held=audit,seconds=time.monotonic()-tic)
    (out/'summary.json').write_text(json.dumps(rep,indent=2)+'\n')
    compact=lambda q:{k:q[k] for k in ('log','rms','geometry_min','curvature','ball','range')}
    print('GENUINE_JOINT_TORUS_AND_FREE_G_END',json.dumps(dict(fd=fd,hist=history,start=compact(orig),after=compact(audit),seconds=rep['seconds'])),flush=True)
if __name__=='__main__':main()
