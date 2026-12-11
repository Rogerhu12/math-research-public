from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2102/restore.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:31234]
print(prefix+r'''        difference=np.max(abs(data['controls'][-npar:]-pars))
        print("ARCHIVE_PARS",float(difference),data['controls'][-npar:].tolist(),flush=True)
        assert data['npar']==npar and list(data['config'])==[D,M,K,nx,ny,nq]
        pars=data['controls'][-npar:].copy()
        filterB=mask[:-len(weights)-1:-1]*denominator(ts,pars)[0][None,:]*np.array(weights)[:,None]*np.sqrt(nt)
        model.anchor=np.array([[1.3720368831331549,1.3683273439307992,1.3572789866994084,1.339150635848545,1.3143714599878618,1.283446608452965,1.2468723795974086,1.205187091349593,1.1591283245331307,1.1097618848406954,1.0584748753413653,1.006828134891991,0.9563689153598128,0.90849464946785,0.8643603554603498,0.8248117757787323,0.7903891033280184,0.7614299155597889,0.7382235306237155,0.721132096331753,0.7106022056467354,0.7070368846950752],[1.3720368831331542,1.366990965570756,1.352004603946986,1.3275611462729109,1.2944068037782857,1.2533390859908218,1.2051870913495926,1.1510962930747077,1.0928042102624143,1.0325975272822803,0.9729662654741368,0.9162415918693081,0.8643603554603491,0.818707863865051,0.780115186060918,0.7490875180681793,0.726123120669636,0.7118824787563623,0.7070368846950744]][part])
        z=data['controls'][:-npar].reshape(nt,-1)
        mu=float(data['damping'])
    st=time.monotonic()
    hist=json.loads(archive.read("coupled-progress.json"))["history"]
    assert len(hist)==count
    tests=[]
    f0=model.step(z);print("RESTORED_LOSS",float(f0@f0),hist[-1][1],flush=True)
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
