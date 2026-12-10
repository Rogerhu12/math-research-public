"""Extend the exact saved additive physical layers at the frozen c515 metric."""
from r940_correct_the_actual_c515_cap_by_nested_cartesian_position_fields_against_its_single_frozen_metric import *
import gc

def read_layers(cfg,ancestor):
    fn=Path(cfg['prior_state'])
    assert sha(fn)==cfg['prior_sha256']
    f=np.load(fn,allow_pickle=False)
    assert str(f['source_sha256'])==ancestor
    levels=f['levels'].tolist()
    assert levels==[[64,8],[128,16],[256,32]]
    layers=[]
    for i,(n,k) in enumerate(levels):
        v=f['coefficients_%02d'%i].copy()
        assert v.shape==(n-1,3*k+1) and np.isfinite(v).all()
        layers.append((n,k,v))
    return layers

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    began=time.monotonic();file=Path(cfg["repair_state"]);ancestor=sha(file)
    if ancestor!=cfg["repair_state_sha256"] or np.finfo(LD).nmant<112:raise ArithmeticError("actual 113-bit parent")
    data=np.load(file,allow_pickle=False);K,N=int(data["K"]),int(data["N"])
    if (K,N)!=(48,260):raise ArithmeticError("unexpected actual basis")
    kn=data["radial_knots_decimal"].astype(LD);strings=data["background_integral_parameters_decimal"]
    y,_=prior.quadrature(kn,4)
    P=base.PClass(ext.Profile(),K,N,data["controls"],str(data["amplitude"]),strings.astype(LD),kn,y)
    P.background_decimal=strings
    z=data["local_state_decimal"].astype(LD)
    if abs(P.pole_amplitude(z)-P.amplitude)>LD("1e-28"):raise ArithmeticError("parent amplitude")
    modes=4*K+20
    cap=ext.HalfTurn(P.controlled,np.asarray(z,float),K,N,modes=modes,samples=4*modes+64,
                    position=prior.HybridPosition(P,z))
    # The previous 1369 by 1424 grid is the guard, not the entire acceptance diagnostic.
    def yy(n,o):return (1-np.cos(np.pi*(np.arange(n)+o)/n))/2
    fields=read_layers(cfg,ancestor)
    guard=Grid(cap,yy(1367,.231),1424,9,'previous-unused')
    old=guard.audit(fields)
    if abs(old['peak']-cfg['prior_peak'])>3e-12:raise ArithmeticError(('prior physical peak',old))
    emit('RESTORED_ALL_CARTESIAN_LAYERS',dict(member=cfg['prior_sha256'],guard=old))
    # The same actual parent and three layers, no re-fit or reset.
    work=Grid(cap,np.sort(np.r_[(np.arange(4096)+.411)/4096,yy(323,.627),.8631530015157393,.8666184313467933]),cfg["angles"],8,"work")
    independent=Grid(cap,yy(1931,.813),1080,9,"veto")
    current=[work.audit(fields),old,independent.audit(fields)]
    levels=[];trials=[]
    emit('NESTED_ACTUAL_START',dict(current=current))
    for n,k,steps in cfg["levels"]:
        for g in [work,guard,independent]:g.stage(n,k)
        stage=np.zeros((n-1,3*k+1));summary_start=current;accepted=0
        for step in range(steps):
            power=0 if step==0 else min(5,step+1)
            band,rhs,peak=assemble(work,power)
            if step==0:band_gate(work,band,rhs,power,peak)
            start=max(a["peak"] for a in current[:2])
            best=None
            for reg in cfg["damping"]:
                try:Z=solve(band,rhs,reg)
                except np.linalg.LinAlgError:continue
                increments=[g.normalized_increment(Z) for g in [work,guard]]
                dv=max(float(abs(x).max()) for V in increments for x in V)
                scale=min(1.,cfg["maximum_first_jet_step"]/max(1e-20,dv))
                for half in range(cfg["halvings"]):
                    t=scale*2.**(-half)
                    result=[g.trial(V,t) for g,V in zip([work,guard],increments)]
                    val=max(q["peak"] for q in result)
                    trials.append(dict(n=n,k=k,step=step,damping=reg,scale=t,work_guard=val))
                    if val<start*(1-1e-7) and (best is None or val<best[0]):
                        best=(val,t*Z,reg,t,result)
                    if half and val>start*2:continue
                    if val<start*.90:break
                if best is not None and best[0]<start*.18:break
            del band
            if best is None:
                emit("CARTESIAN_NO_ACCEPT",dict(n=n,k=k,step=step,start=start));break
            val,V,reg,t,result=best
            inc=independent.normalized_increment(V);additional=independent.trial(inc,1.)
            if additional["peak"]>max(a["peak"] for a in current)*(1+1e-5):
                emit("CARTESIAN_INDEPENDENT_VETO",dict(n=n,k=k,step=step,actual=additional));break
            current=[g.advance(g.normalized_increment(V),1.) for g in [work,guard]]
            current.append(independent.advance(inc,1.));stage+=V;accepted+=1
            state=persist(out,"cartesian-actual-progress",fields+[(n,k,stage)],ancestor)
            emit("CARTESIAN_ACCEPT",dict(n=n,k=k,step=step,reg=reg,t=t,current=current,state=state))
        if accepted:fields.append((n,k,stage.copy()))
        snapshot=persist(out,"cartesian-level-%d-%d"%(n,k),fields,ancestor)
        row=dict(n=n,k=k,accepted=accepted,initial=summary_start,final=current,member=snapshot)
        levels.append(row);emit("CARTESIAN_LEVEL",row)
        (out/"nested-cartesian-progress.json").write_text(json.dumps(dict(levels=levels,trials=trials),indent=2,allow_nan=False,default=wire)+"\n")
    final=persist(out,"actual-next-nested-cartesian-state",fields,ancestor)
    # Neither check below participates in the step decisions. Evaluate the
    # same cumulative coefficients in both orders of angular quadrature.
    prior_summary=summary(guard)
    del work,guard,independent,g
    inc=increments=None
    gc.collect()
    bank=[]
    for n0,off,nt,order in ((2267,.1627,1568,9),(2873,.57931,1704,10)):
        audit=Grid(cap,yy(n0,off),nt,order,'new-unused')
        for idx,item in enumerate(fields):
            result=audit.audit([item])
            if idx>=2:
                row=dict(shape=[n0+2,nt],level=idx,gram=result)
                bank.append(row);emit('NEW_AUDIT_PHYSICAL_LAYER',row)
        unseen=summary(audit)
        del audit
        gc.collect()
    report=dict(parent=ancestor,frozen_profile=data["controls"].tolist(),beta=str(z[-1]),
        levels=levels,final=final,guard=prior_summary,unseen=unseen,unseen_levels=bank,elapsed_seconds=time.monotonic()-began,
        status="actual physical corrections over a fixed parent metric; one finite static cap, no all-time or reach inference")
    (out/"actual-next-nested-cartesian-gram.json").write_text(json.dumps(dict(report,trials=trials),indent=2,allow_nan=False,default=wire)+"\n")
    emit("ACTUAL_NEXT_NESTED_CARTESIAN_FINAL",report)
if __name__=="__main__":main()
