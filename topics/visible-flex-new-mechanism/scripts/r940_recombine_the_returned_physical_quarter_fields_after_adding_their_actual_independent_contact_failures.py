"""Use the actual returned cubic fields as independent physical columns at every knot, with cuts from their rejected shapes."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from flint import arb
import previous_complete_cubic_physical_model as old

graph=old.graph
fit=old.fit
OUT='nonlinear_contact_exchange_of_the_returned_quarter_cubic_fields.json'
PAR='retained_combinations_of_the_returned_quarter_cubic_control_fields.npz'
WINNER='selected_world_after_the_rejected_contacts_are_fed_back_to_the_physical_hull.npz'
PARENT=48923031355
ZIP='1f5e7d16e8f34a9ce56224bb65c2f2bbbe76c3cae0b4faecbb5ef814817c8ced'


class Full:
    def trace(self,F):
        op=fit.volume.Trace(F)
        return op,op.rows


def fields_at_return(p,C,nodes):
    report=json.loads((p/old.OUT).read_text())
    if not report['finished'] or report['source']!=old.CERTIFIED_GRAPH or report['selected'] is not None:
        raise ValueError('unexpected prior physical selection')
    with np.load(p/old.PAR,allow_pickle=False) as z:
        if int(z['denominator'])!=graph.DEN or int(z['source'])!=old.CERTIFIED_GRAPH or not np.array_equal(z['knots'],nodes) or not np.array_equal(z['prior'],C):
            raise ValueError('wrong attained cubic physical world')
        controls=z['controls'];keys=z['keys']
    if keys.tolist()!=report['keys'] or not np.array_equal(controls[0],C):raise ValueError('physical candidate list changed')
    slots={}
    for k,(program,gain) in enumerate(keys):
        if program>=0 and (program not in slots or keys[slots[program],1]<gain):slots[int(program)]=k
    chosen=list(slots.values())
    return report,controls,chosen


def propose(m,nodes,C,ep,rep,bank,selected):
    full=Full();den=graph.DEN;fields=(bank[selected]-C).astype(float)/den
    nt=len(nodes);nf=len(fields);n=nt*nf;U=old.Rows(n+2)
    working=np.unique(np.r_[nodes,(nodes[1:]+nodes[:-1])/2,m.W.M.ts[::5],m.W.M.ts[315],1.,(np.arange(79)+.397)/79,
                            [v['time'] for v in rep['rejected'].values()]])
    recognized=set(np.r_[nodes,m.W.M.ts[315],1.])
    ids=np.arange(len(m.W.q));R=np.nextafter(float((arb(ep['D'])/10).upper()),np.inf)
    geom=fit.model.reg.Basis(fit.model.fit.points((31,37)),*fit.model.reg.SH,2)
    field=fields.reshape(nf,nt,-1);ref=None;refrows=None;actual_bad=0
    # This finite secant steers the proposal only. Every returned body's diameter and reach threshold are paid again.
    rd=np.array([float((arb(rep['marks'][i]['D'])/arb(ep['D'])-1).mid()) if 'D' in rep['marks'][i] else 0. for i in selected])
    def terms(row,j,w):
        return [(j*nf,(1-w)*(field[:,j]@row)),((j+1)*nf,w*(field[:,j+1]@row))]
    for t in working:
        j=int(np.clip(nodes.searchsorted(t,side='right')-1,0,nt-2));w=(t-nodes[j])/(nodes[j+1]-nodes[j])
        state=m.state(t)
        c=((1-w)*C[j]+w*C[j+1])/den
        sample=(31,37) if t in recognized else (37,43)
        AF=m.base(state,sample)[:,:3];AO,AR=full.trace(AF)
        scale,ar,harm,hrows=old.areas(m,AF,AO,AR,c,t in recognized)
        F,J=m.registered(t,state,ids);F=F[:,:3]
        for x,z,v,_,_,_ in old.spectral(F,J,c,full,scale):
            U.append([*terms(x+z*ar,j,w),(n,[-1.])],-v)
        raw=m.deform(m.d.raw(state[0],geom),state[1])
        for x,z,v in old.contact(raw,c,full,scale,R):
            U.append([*terms(x+z*ar,j,w),(0,v*rd)],max(.9985,v)-v)
        if t in recognized:
            if ref is None:ref=np.asarray(harm);refrows=hrows
            for h,(val,hrow) in enumerate(zip(harm,hrows)):
                for sig in (-1.,1.):
                    U.append([*terms(sig*hrow,j,w),(0,-sig*field[:,0]@refrows[h]),(n+1,[-1.])],-sig*(val-ref[h]))
        rejected=[int(i) for i,v in rep['rejected'].items() if v['time']==t]
        if rejected:
            rawfine=m.deform(m.d.raw(state[0],m.W.gf),state[1])
            Af=m.base(state,(61,67))[:,:3];AO,AR=full.trace(Af)
            for i in rejected:
                h=((1-w)*bank[i,j]+w*bank[i,j+1])/den
                scale,ar,_,_=old.areas(m,Af,AO,AR,h,False)
                r=np.nextafter(float((arb(rep['marks'][i]['D'])/10).upper()),np.inf)
                for x,z,value in old.contact(rawfine,h,full,scale,r):
                    row=x+z*ar
                    # Translate the new supporting row from this finite physical trial back to the saved parent.
                    U.append([*terms(row,j,w),(0,value*rd)],max(0.,.9988-value+row@(h-c).ravel()+value*(r/R-1)))
                actual_bad+=1
    A=U.matrix();b=np.asarray(U.rhs);directions=[];checks=[]
    for trust,release,aw in ((.8,False,.02),(1.25,True,.04),(2.,True,.1),(1.25,True,0.)):
        bounds=[(-trust/4,trust)]*n+[(0,None),(0,None)]
        if not release:
            for k in range(nf):bounds[k]=bounds[n-nf+k]=(0,0)
        price=np.zeros(n+2);price[-2:]=[1,aw]
        opt=linprog(price,A_ub=A,b_ub=b,bounds=bounds,method='highs',options={'time_limit':90.})
        checks.append(dict(trust=trust,released=release,harmonic_weight=aw,status=int(opt.status),success=bool(opt.success)))
        if opt.success:
            x=opt.x[:n].reshape(nt,nf);checks[-1].update(linear_tensor=float(opt.x[-2]),linear_period=float(opt.x[-1]))
            d=np.einsum('jk,kj...->j...',x,fields,optimize=True)
            if np.max(abs(d))>1e-12:directions.append((d,len(checks)-1))
    return directions,checks,len(working),actual_bad


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    m,nodes,C,ep=old.restore(p)
    rep,bank,chosen=fields_at_return(p,C,nodes)
    details=dict(original_trials=len(bank),original_survivors=rep['surviving'],original_rejected=rep['rejected'],
                 original_programs=rep['checks'],original_price_grid=rep['price_grids'],selected_columns=chosen)
    if not chosen:
        (o/OUT).write_text(json.dumps(dict(source=PARENT,finished=True,no_nonzero_returned_columns=True,**details)))
        print('no real nonzero returned quarter columns',details,flush=True);return
    directions,checks,count,failed=propose(m,nodes,C,ep,rep,bank,chosen)
    trials=[C];keys=[[-1,0]]
    for d,program in directions:
        for gain in (24,16,8,4,2,1):
            a=C+np.rint(graph.DEN*gain*d/16).astype(np.int64)
            if all(fit.bounds.slope(v)<graph.DEN for v in a) and not any(np.array_equal(a,b) for b in [*trials,*bank]):
                trials.append(a);keys.append([program,gain])
    marks=[fit.bounds.enclose(m.d,m.bank,m.C,k) for k in trials]
    good=[k for k,v in enumerate(marks) if v.get('valid')]
    if 0 not in good:raise ArithmeticError('the incoming physical movement was lost')
    np.savez_compressed(o/PAR,knots=nodes,controls=np.array(trials),keys=np.array(keys),denominator=graph.DEN,
                        source=PARENT,prior=C)
    D=dict(source=PARENT,source_zip=ZIP,working_times=count,field_dimension=len(nodes)*len(chosen),historical_physical_contacts=failed,**details,
           checks=checks,keys=keys,marks=marks,trials=[],selected=None,finished=False)
    save=lambda:(o/OUT).write_text(json.dumps(D));save()
    ts=m.W.M.ts;ids=np.arange(len(m.W.q));W=m.W
    spec=set(np.unique(np.r_[nodes,ts,(ts[:-1]+ts[1:])/2,W.view['price_times'],(np.arange(197)+.429)/197]))
    geo=set(np.unique(np.r_[nodes,ts,W.view['geometry_times'],(np.arange(193)+.771)/193]))
    laws=set(np.unique(np.r_[nodes,ts[::4],ts[315],1.,(np.arange(47)+.619)/47]))
    schedule=sorted(spec|geo|laws)
    peaks=np.zeros((len(trials),2));ratios=np.zeros((len(trials),3));law={k:[] for k in good}
    active=set(good);radii={k:np.nextafter(float((arb(marks[k]['D'])/10).upper()),np.inf) for k in good}
    D['price_grids']=[len(spec),len(ids),len(geo),len(laws)];D['rejected']={}
    for it,t in enumerate(schedule):
        st=m.state(t);area=m.base(st,(61,67))[:,:3];at=fit.volume.Trace(area)
        if t in spec:
            F,J=m.registered(t,st,ids);F=F[:,:3];tf=fit.volume.Trace(F)
        if t in geo:
            G=m.deform(m.d.raw(st[0],W.gf),st[1]);tg=fit.volume.Trace(G)
        if t in laws:
            H=m.base(st,(43,49))[:,:3];th=fit.volume.Trace(H)
        cache={}
        for k in sorted(active):
            c=fit.model.op.interpolate(t,nodes,trials[k])/graph.DEN
            key=c.tobytes()
            if key not in cache:
                sc=m.d.scale(at.add(area,c)[:,1:3])
                s=fit.model.core.spectrum(sc*(J@tf.add(F,c)[:,1:3])) if t in spec else None
                shape=sc*tg.add(G,c) if t in geo else None
                h=fit.model.core.laws(th.add(H,c),sc,(43,49))[:3] if t in laws else None
                cache[key]=(s,shape,h,{})
            s,shape,h,prices=cache[key]
            if s is not None:peaks[k]=np.maximum(peaks[k],s)
            if h is not None:law[k].append(h)
            if shape is not None:
                if radii[k] not in prices:prices[radii[k]]=fit.model.prev.aff.contact_price(shape,radii[k])
                ratios[k]=np.maximum(ratios[k],prices[radii[k]])
                if k and max(ratios[k])>=1:
                    active.remove(k);D['rejected'][k]=dict(time=float(t),geometry=ratios[k].tolist())
        if (it+1)%60==0:
            D.update(audited=it+1,spectrum=peaks.tolist(),geometry=ratios.tolist(),surviving=sorted(active));save()
    def summarize(z):
        a=np.array(z);times=sorted(laws)
        return dict(ranges=np.ptp(a,axis=0).tolist(),early=(a[times.index(ts[315])]-a[0]).tolist(),terminal=(a[-1]-a[0]).tolist())
    measures={k:summarize(law[k]) for k in active}
    valid=sorted((k for k in active if k and max(peaks[k])<max(peaks[0])-1e-10),key=lambda k:max(peaks[k]))
    repairs=sorted((k for k in active if k and max(ratios[0])>=1),key=lambda k:max(peaks[k]))
    joint=next((k for k in valid if abs(measures[k]['terminal'][2])<abs(measures[0]['terminal'][2]) and
                max(map(abs,measures[k]['early'][:2]))<max(map(abs,measures[0]['early'][:2]))),None)
    best=joint if joint is not None else valid[0] if valid else repairs[0] if repairs else None
    D['repaired_failed_baseline']=bool(best is not None and best not in valid)
    if best is not None:
        np.savez_compressed(o/WINNER,knots=nodes,controls=trials[best],denominator=graph.DEN,selection=best,source=PARENT)
    D.update(selected=best,intrinsic_and_metric=joint,finished=True,audited=len(schedule),spectrum=peaks.tolist(),
             geometry=ratios.tolist(),measures=measures,surviving=sorted(active));save()
    print('returned physical column hull and cuts from the actual rejected quarter fields',D['price_grids'],D['field_dimension'],
          peaks[0],ratios[0],measures[0],best,None if best is None else (peaks[best],ratios[best],marks[best],measures[best]),flush=True)


if __name__=='__main__':main()
