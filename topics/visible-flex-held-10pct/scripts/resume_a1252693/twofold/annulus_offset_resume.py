"""Continue the same signed residual homotopy from an already accepted original Lobatto checkpoint."""
from pathlib import Path
import numpy as np
import sys
from e459_high_feedback import GEO,TAIL,bits,read,write,sha,require
sys.path[:0]=[str(GEO),str(TAIL)]
from affine_macro_model import specification,metric_key,install_background
from annulus_lobatto import Annulus,Q,fl,SOURCES,assemble
from annulus_node_nullspace import correction


def peak(x):
    return float(np.max(abs(x)))


def resume_unit(base,geom,port,cut,target,stage,out,angles,sign,tol=2e-9):
    """Return a fully rechecked tau=1 archive or None at the same minimum-step/attempt limit."""
    out.mkdir(exist_ok=True,parents=True)
    request=out/'request.json'
    if request.exists():require(read(request)==sign,'Different signed residual continuation')
    else:write(request,sign)
    gg=read(geom);row=next(x for x in read(base.parent/'history.json') if x['field_sha256']==sha(base) and x['accepted'])
    portdata=read(port);bb=read(cut.with_name('return.json'));tg=read(target)
    require(sha(geom)==row['geometry_file_sha256'] and sha(port)==row['port_sha256'] and row['angles']==angles
            and portdata['graph_sha256']==sha(port.with_name('graph.json.gz')) and list(SOURCES)==row['source_sha256']
            and bb['verified'] and bb['field']==sha(base) and bb['boundary_sha256']==sha(cut),'Changed original physical seed')
    with np.load(base) as z,np.load(cut) as bc:
        key=z['geometry'].item();t=z['x'];x0=np.c_[z['y'].T,z['dy'].T];c=z['coefficients'];m=len(z['Hphysical'])
        H=np.array([float.fromhex(v) for v in tg['target_height_hex']])
        require(tg['metric']==key==metric_key(gg)==bb['metric'] and gg==specification(gg['log_bernstein'],c)
                and H.shape==(m,) and bits(z['y'][:m,0])==bits(bc['U']),'Different outside H or inside physical germ')
        fl.RO=Q('.00001');grid=fl.numerical([(Q(lo),Q(hi),list(map(Q,cc))) for lo,hi,cc in gg['log_bernstein']])
        md=Annulus(grid,H,np.asarray(portdata['D'])[:m],angles);install_background(md,c);md.U0,md.P0,md.J0=bc['U'],bc['P'],bc['J']
    F0,domain=assemble(md,t,x0,1.)
    require(domain>0 and np.isfinite(F0).all(),'Invalid original homotopy offset')
    marker=out/'latest.json'
    if marker.is_file():
        check=read(marker);cp=out/check['checkpoint'];attempts=check['attempts']
        require(sha(cp)==check['sha256'] and check['request']==sha(request),'Corrupt restored intermediate state')
    else:
        cp=stage/'latest-homotopy.npz';attempts=read(stage/'attempts.json')
    with np.load(cp) as z:
        tau=float(z['fraction']);state=np.c_[z['y'].T,z['dy'].T]
        require(bits(t)==bits(z['x']) and z['metric'].item()==key and state.shape==x0.shape,'Different checkpoint mesh or metric')
    accepted=[v for v in attempts if v['success'] and v['fraction']<=tau];assert accepted and accepted[-1]['fraction']==tau
    F,D=assemble(md,t,state,1.);rest=peak(F-(1-tau)*F0)
    require(D>0 and rest<tol and abs(rest-accepted[-1]['homotopy_residual'][-1])<2e-11,'State fails the same original offset equations')
    # Only failure records newer than the persisted anchor restrict the remaining interval.
    prior=[v['fraction'] for v in accepted if v['fraction']<tau]
    inc=min(.25,1.4*(tau-max(prior,default=0.)),1-tau)
    failed=[v['fraction'] for v in attempts[attempts.index(accepted[-1])+1:] if not v['success'] and v['fraction']>tau]
    if failed:inc=min(inc,.5*(min(failed)-tau))
    prev=None;record=list(attempts)
    for _ in range(len(record),55):
        if tau==1:break
        goal=1. if 1-tau<=inc*(1+1e-12) else tau+inc
        if inc<=0 or (goal<1 and inc<1/4096):return None
        off=(1-goal)*F0
        trial=state.copy() if prev is None else state+(goal-tau)/(tau-prev[0])*(state-prev[1])
        norms=[];ok=False;error=None
        try:
            for it in range(14):
                F,D=assemble(md,t,trial,1.);res=F-off;norms.append(peak(res))
                if D>0 and norms[-1]<tol:ok=True;break
                if it==13:break
                dx=correction(md,t,trial,1.,residual_offset=off);merit=res@res
                for j in range(13):
                    cand=trial-dx*2.**(-j);fc,dc=assemble(md,t,cand,1.);rd=fc-off
                    if dc>0 and rd@rd<merit:trial=cand;break
                else:break
        except (FloatingPointError,np.linalg.LinAlgError) as ex:error=str(ex)
        record.append(dict(fraction=goal,success=ok,homotopy_residual=norms,failure=error))
        write(out/'attempts.json',record)
        if not ok:inc=(goal-tau)/2;continue
        prev=tau,state;tau=goal;state=trial
        dest=out/('accepted-%03d.npz'%len(record));y,v=np.split(state,2,axis=1)
        np.savez_compressed(dest,x=t,y=y.T,dy=v.T,metric=key,fraction=tau)
        write(marker,dict(checkpoint=dest.name,sha256=sha(dest),request=sha(request),attempts=record))
        inc=min(.25,inc*1.4,1-tau)
    if tau!=1:return None
    value,D=assemble(md,t,state,1.);require(D>0 and peak(value)<tol,'Final original physical rows failed')
    unit=out/'unit.npz';np.savez_compressed(unit,x=t,state=state,Hphysical=H,coefficients=c,geometry=key,angles=angles)
    write(unit.with_suffix('.json'),dict(sha256=sha(unit),fraction=1.,seed=sha(base),metric=key,source_port=sha(port),
                    source_cut=sha(cut),root_original_residual=peak(value),input_request=sha(request),last_checkpoint=sha(marker)))
    return unit
