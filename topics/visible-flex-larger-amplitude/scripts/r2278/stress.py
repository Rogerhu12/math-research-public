from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2266/sections.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:30413]
print(prefix+r'''    for i,(p,h,mu) in enumerate([(2,1.,4.e-12),(2,1.,1.4e-13),(2,1.,3.e-14),(3,.8,9.e-14),(4,.55,2.e-13),(6,.4,4.e-13),(9,.22,8.e-13)][:3]):
        U=B+A.real(z)
        r,J=O.residual(U,True)
        w=dot(r,r);s=w.mean()+1.e-26
        beta=np.minimum(4.e3,(1.+w/s)**(.25*p-.5))
        solve=A.solve(J*beta[:,:,None,None,None],mu)
        y=solve(r*beta[:,:,None])
        d=A.real(y)
        linear=np.einsum('ijrhl,ijlh->ijr',J,d[:,:,1:3])
        u=solve((O.residual(U+d)-r-linear)*beta[:,:,None])
        del solve
        for j in range(8):
            new=z+h*y+h*h*u
            q=O.residual(B+A.real(new))
            ratio=np.linalg.norm(q*beta[:,:,None])/np.linalg.norm(r*beta[:,:,None])
            if ratio<=1.001:break
            h*=.5
        else:
            h=0.;new=z;q=r
        z=new
        hist.append([p,h,mu,stats(r),stats(r+linear),stats(q),float(z@A.b)])
        print('FIT',i,hist[-1],time.monotonic()-start,flush=True)
    return z,hist

# Constrained inverse and generalized stress operator (squared Frobenius objective).
def explore(A,U,mu,seed):
    O=A.O
    r,W=O.residual(U,True)
    H=A.form(W)
    diag=mu*np.maximum(1.e-6,H[0])
    H[0]+=diag
    L=cholesky_banded(H,lower=True,overwrite_ab=True,check_finite=False)
    inv=lambda z:cho_solve_banded((L,True),z,check_finite=False)
    b=inv(A.b);b/=A.b@b
    def sol(h):
        v=inv(h)
        return v-b*(A.b@v)
    def correct(r):return sol(-A.adj(np.einsum('ijrhl,ijr->ijhl',W,r)))
    a=r[:,:,0,None];c=r[:,:,2,None];e=r[:,:,1,None]/np.sqrt(2)
    def images(z):
        V=A.real(z)
        y=lin(W,V)
        normal=A.adj(np.einsum('ijrhl,ijr->ijhl',W,y))
        s=O.a[:,:,None]*V[:,:,1];t=O.d[:,:,None]*(V[:,:,2]-O.c[:,:,None]*V[:,:,1])
        dq=2*O.d[:,:,None]*(e*s+c*t)
        dx=2*O.a[:,:,None]*(a*s+e*t)-O.c[:,:,None]*dq
        K=A.adj(np.stack([dx,dq],axis=-1))
        return normal+diag*z,K
    rng=np.random.default_rng(56320+seed)
    P=[];HP=[];KP=[]
    start=correct(r)
    for i in range(27):
        if i==0:q=start
        elif i in (1,10,19):q=sol(rng.standard_normal(A.n)*np.sqrt(diag))
        else:q=sol(KP[-1])
        if i:
            for _ in range(2):q-=np.asarray(P).T@(np.asarray(HP)@q)
        h,k=images(q)
        sc=np.sqrt(q@h)
        if sc<1.e-28:break
        P.append(q/sc);HP.append(h/sc);KP.append(k/sc)
    P=np.array(P);HP=np.array(HP);KP=np.array(KP)
    from scipy.linalg import eigh
    G=P@HP.T;H=P@KP.T
    alpha,Z=eigh((H+H.T)*.5,(G+G.T)*.5)
    print('RITZ',mu,np.linalg.norm(G-np.eye(len(P))),alpha[:4].tolist(),alpha[-2:].tolist(),flush=True)
    # Choose a mode by its actual trial minimum in the two-coordinate Gram model.
    options=[]
    for idx in range(min(5,len(P))):
        z=Z[:,idx]@P
        v=A.real(z)
        d=lin(W,v)
        q=qres(O,v)
        lin2=np.sum(d*d)
        stress=2.*np.sum(r*q)
        reg=diag@(z*z)
        assert abs(stress-alpha[idx])<.001*(1+abs(stress))
        proj=correct(q)
        w=q+lin(W,A.real(proj))
        a0=np.sum(d*d)+2*np.sum(w*r)
        a1=2*np.sum(w*d)
        a2=np.sum(w*w)
        prod0=np.sum(r*d)
        roots=np.roots([4*a2,3*a1,2*a0,2*prod0])
        roots=[float(t.real) for t in roots if abs(t.imag)<1.e-15]
        test=[(x,2*prod0*x+x*x*(a0+x*(a1+x*a2))) for x in roots]
        h,pred=min(test,key=lambda e:e[1])
        print('STRESS_MODE',idx,lin2,reg,stress,stress/lin2,prod0,h,pred/np.sum(r*r),flush=True)
        options.append((pred,h,z,proj))
    return correct,options
def critical(A,B,z,mus):
    u=z.copy();O=A.O
    def score(z):
        U=B+A.real(z,True)
        r=O.residual(U)
        return [stats(r)[1],stats(r)[0],fullk(A,U,B)[0]]
    old=score(u)
    print('ENTER',old,flush=True)
    for j,mu in enumerate(mus):
        U=B+A.real(u)
        r=O.residual(U)
        fn,options=explore(A,U,mu,j)
        best=old;new=u
        for k,(pred,h,d,w) in enumerate(sorted(options,key=lambda q:q[0])[:3]):
            if pred>=0.:continue
            bound=np.max(np.linalg.norm(A.real(d,True)[:,:,0],axis=-1))
            h=np.sign(h)*min(abs(h),6.e-5/bound)
            for f in (1.,-.82,.50,-.33,.20,.1):
                a=f*h
                dz=a*d+a*a*w
                for step in range(4):
                    val=score(u+dz)
                    if val[0]<best[0] and val[2]<3.022 and val[1]<old[1]*2.:
                        best=val;new=u+dz
                        print('GAIN',j,k,step,a,val,flush=True)
                    if step==3 or val[0]>old[0]*1.e4:break
                    dz=a*d+fn(qres(O,A.real(dz)))
                if best[0]<old[0]*.975:break
        del fn,options
        print('CRITICAL_STEP',j,mu,old,best,flush=True)
        u=new;old=best
        for _ in range(2):
            V=B+A.real(u)
            r,J=O.residual(V,True)
            D=A.solve(J,mu)
            a=D(r);v=D(qres(O,A.real(a)))
            del D
            for h in (1.,.5,.25,.125,.0625):
                w=u+h*a+h*h*v;val=score(w)
                if val[0]<old[0] and val[2]<3.022:
                    u=w;old=val;break
    return u

cases=[["Curb",0,16588290079,"a501debab7d03e19ce7742c6497379f8440ea02ebda28f893fdd1921961f0a66",6,"a02582441466f23b9560d0d9d1b6b5b0c27d040e7b501362791da4ed7b33b5d0"]]

if __name__=="__main__":
    j=int(os.environ["SECTION"])
    design,part=divmod(j,4)
    cfg,pitch=[((149,99,54),.46),((198,131,62),.61)][design]
    setup=profile(cases[0]) if part!=3 else None
    t=[.31640625,.703125,.814,.51953125][part]
    def restore(p,shift):
        global peak
        if setup:return new_base(cfg,setup,pitch,p,shift)
        peak=pitch
        U=Band(cfg,new_grid(*cfg,p,shift))
        return U,U.O.baseline
    A,predict=restore(5,.5)
    B=predict(t)
    z,history=fit(A,B)
    new=critical(A,B,z,[2.e-13,2.e-14,4.e-15])
    np.savez_compressed("coupled-state.npz",cfg=cfg,pitch=pitch,t=t,old=z,new=new)
    del A,B,predict
    T,base=restore(7,.215)
    b=T.O.baseline(t);q=base(t)
    report=[]
    for a in (z,new):
        note=T.O.inspect(q+T.real(a,True),b)
        report.append(note);print("STRESS_AUDIT",t,json.dumps(note),flush=True)
    Path('coupled-report.json').write_text(json.dumps(report)+'\n')
    print('FINISHED_COUPLED',len(report),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest(),flush=True)
''',end="")
