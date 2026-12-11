from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2098/fit.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:31260]
print(prefix+r'''    arc,dig,paid0,cycles=[[16542309882,"f236a8b226aa3323335b5a185a40d0454e43a851c0816afd79359b0ec5346ad4",120,52],[16542374656,"83520d19a9f23034b44293aa4ef58a7cbdd8fdff71bbc77089c854f4a9976df6",207,58],[16545057008,"c43969079777fe25d34309745dd9f8cd045c312b066a70cc8d8a80f731156c7f",126,47]][part]
    archive=get_file(arc,dig)
    with np.load(io.BytesIO(archive.read('coupled-state.npz')),allow_pickle=False) as a:
        assert a['paid']==paid0 and a['npar']==npar and np.max(abs(ts-a['ts']))<1.e-15
        z=a['controls'];damping=float(a['damping'])
    rec=json.loads(archive.read('coupled-progress.json'))
    init=rec["init"];history=rec["history"]
    assert len(history)==paid0 and history[-1]['it']==cycles
    model=Shared(nx,ny,nq,L,ts,D,K)
    def go(z,normal=False):return model.step(z,normal)
    initial=checks=None;st=time.monotonic()
    def save():
        np.savez_compressed('coupled-state.npz',controls=z,config=[D,M,K,nx,ny,nq],npar=npar,ts=ts,paid=len(history),damping=damping)
        Path('coupled-progress.json').write_text(json.dumps(dict(init=init,history=history))+'\n')
    save()
    for it in range(cycles,limit):
        if it>cycles:del HH,H,C
        y,H,g=go(z,True)
        diag=np.maximum(H.diagonal(),1.e-9)
        rr=float(y@y);paid=0
        for trial in range(15):
            HH=H.copy(order='F');HH.flat[::HH.shape[0]+1]+=damping*diag
            try:C=cho_factor(HH,lower=True,overwrite_a=True,check_finite=False)
            except np.linalg.LinAlgError:
                damping*=10
                continue
            def solve(v):return cho_solve(C,v,check_finite=False)
            repeat=0
            while repeat<9:
                p=solve(-g)
                pred=-g@p+damping*((p*p)@diag)
                value=np.inf
                for step in ([1.,.33,.09] if repeat==0 else [1.,.45]):
                    x=step*p
                    a=go(z+x)
                    cost=a@a
                    estimate=step*(-(2-step)*(g@p)+step*damping*((p*p)@diag))
                    if cost<value:value=cost;best=x;Y=a;modeldec=estimate;which=step
                    if cost<rr+50*estimate and cost>rr-.94*estimate:
                        # Correct bending in the residual at this step. Keep its damping center.
                        for cut in range(3):
                            d=solve(-model.adj(a)-damping*diag*x+(1-step)*g)
                            b=go(z+x+d);cost2=b@b
                            if cost2>=cost:break
                            x=x+d;cost,a=cost2,b
                            if cost<value:value=cost;best=x;Y=a;modeldec=estimate;which=step
                            if cost<rr-.93*estimate:break
                    if value<rr-.18*estimate:break
                if not value<rr:break
                ratio=(rr-value)/max(modeldec,1.e-40)
                z+=best;rr=value;paid+=1;repeat+=1
                if repeat==1:first=ratio*which
                history.append(dict(it=it+1,cost=float(rr),pred=float(modeldec),mu=damping))
                if ratio<.2 or which<.5 or repeat==9:break
                g=model.adj(Y)
            if paid:
                damping=max(1.e-15,damping*(.24 if paid>=6 and first>.66 else .55 if paid>=3 and first>.55 else 3.5 if first<.18 else 1.))
                break
            damping*=14
        print('CYCLE',it+1,paid,len(history),rr,damping,trial+1,round(time.monotonic()-st,3),flush=True)
        if not paid:break
        save()
    del model,H,HH,C
    final=validation(z,L,D,K,ts,161,79,360,8*nt-7)
    bound=check_time(z,L,D,K,ts,161,79,360)
    report=dict(initial=initial,final=final,timebound=bound,differential=checks,init=init,history=history)
    Path('coupled-report.json').write_text(json.dumps(report)+'\n')
    print('FINISHED_COUPLED',len(history),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest(),flush=True)
if __name__=='__main__':main()
''',end="")
