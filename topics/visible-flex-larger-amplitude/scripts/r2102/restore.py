from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2102/fit.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:30845]
print(prefix+r'''    arc,dig,count=[[16547470296,"2cd12a11428a4290d0f691449f7e6c25551f9c97feb72fb0ea407853df275936",94],[16547397335,"30fff3e8768795e8d07645f1328dfa9b5ec2f6e001ba154d2dc2aab689d45af0",66]][part]
    archive=get_file(arc,dig)
    with np.load(io.BytesIO(archive.read('coupled-state.npz')),allow_pickle=False) as data:
        assert data['paid']==count and np.max(abs(data['ts']-ts))<1.e-15
        assert np.array_equal(data['controls'][-npar:],pars)
        z=data['controls'][:-npar].reshape(nt,-1)
        mu=float(data['damping'])
    st=time.monotonic()
    hist=json.loads(archive.read("coupled-progress.json"))["history"]
    assert len(hist)==count
    tests=[]
    def full():return np.r_[z.ravel(),pars]
    def save():
        np.savez_compressed('coupled-state.npz',controls=full(),config=[D,M,K,nx,ny,nq],npar=npar,ts=ts,paid=len(hist),damping=mu)
        Path('coupled-progress.json').write_text(json.dumps(dict(history=hist))+'\n')
    save()
    for it in range(count,limit):
        r,H,S,g=model.step(z,True)
        diag=np.maximum(np.array([A.diagonal() for A in H]),1.e-9)
        if not it:
            w=np.random.default_rng(2508).normal(size=z.shape);w/=np.linalg.norm(w)
            tests=[]
            for dt in [1.e-8,1.e-9,1.e-10]:
                q=(model.step(z+dt*w)-model.step(z-dt*w))/(2*dt)
                v=np.sum(g*w);h=form(H,S,w)
                tests.append([float(abs(r@q-v)/(1+abs(v))),float(abs(q@q-h)/(1+h))])
            print('CHECK',tests,flush=True)
            assert min(max(x) for x in tests)<2.e-5
        rr=r@r;ok=False;best=(rr,0.,0.)
        for trial in range(16):
            try:p=direction(H,S,g,diag,mu)
            except np.linalg.LinAlgError:
                mu*=6;continue
            gg=np.sum(g*p);hh=-gg-mu*np.sum(diag*p*p)
            if not it and not trial:
                print('SCHUR',gg,hh,form(H,S,p),flush=True)
            best=(rr,0.,0.)
            for a in [1.,.4,.16,.0625]:
                b=model.step(z+a*p)
                val=b@b;pred=-a*(2*gg+a*hh)
                if val<best[0]:best=(val,a,pred)
                if val<rr-.4*pred:break
            if best[1]:
                val,a,pred=best
                ratio=(rr-val)/max(pred,1.e-40)
                z+=a*p;ok=True
                mu=max(2.e-12,mu*(.29 if a==1. and ratio>.76 else 3. if a<.4 or ratio<.15 else 1.))
                break
            mu*=16
        del H,S
        print('JOINT',it,ok,rr,best,mu,trial,time.monotonic()-st,flush=True)
        if not ok:break
        hist.append([it,float(val),float(mu),a]);save()
    print('TAIL_PAID',np.linalg.norm(filterB@z,axis=1),flush=True)
    del model
    final=validation(full(),L,D,K,ts,151,73,312,6*nt-5)
    bound=check_time(full(),L,D,K,ts,151,73,312)
    Path('coupled-report.json').write_text(json.dumps(dict(differential=tests,history=hist,final=final,timebound=bound))+'\n')
    print('FINISHED_COUPLED',len(hist),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest(),flush=True)
if __name__=='__main__':main()
''',end="")
