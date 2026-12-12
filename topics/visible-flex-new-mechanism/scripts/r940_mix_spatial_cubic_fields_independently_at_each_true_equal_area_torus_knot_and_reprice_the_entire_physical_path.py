"""Choose new normalized Cartesian fields on successive actual quarter-torus time intervals."""
from pathlib import Path
import json
import numpy as np
from scipy.spatial import cKDTree
from flint import arb,ctx
import run_projected_complete_cubic_world_on_the_returned_equal_area_quarter as fit
from returned_quarter_spatial_cubic_for_joint_time_selection import ID,ZIP

OUT='joint_cubic_time_choices_on_the_true_equal_area_quarter_torus.json'
PAR='actual_knots_and_world_coefficients_for_the_chosen_normalized_quarter_path.npz'
DEN=fit.DEN


def load_world(p):
    earlier,sha=fit.ID,fit.ZIP
    try:
        fit.ID,fit.ZIP=ID,ZIP
        m=fit.Movie(p)
    finally:
        fit.ID,fit.ZIP=earlier,sha
    rec=json.loads((p/fit.OUT).read_text())
    if not rec['finished'] or (rec['source'],rec['source_zip'])!=(earlier,sha):
        raise ArithmeticError('different spatial cubic field search')
    with np.load(p/fit.PAR,allow_pickle=False) as z:
        if int(z['source'])!=earlier or int(z['denominator'])!=DEN or not np.array_equal(z['prior'],m.C):
            raise ArithmeticError('different physical cubic bank or earlier shape')
        nodes=z['knots'].copy()
        full=z['controls'].copy()
        keys=z['trial_keys']
        if [[None if i<0 else int(i),int(j)] for i,j in keys]!=rec['keys']:
            raise ArithmeticError('different cubic gain table')
        bank=np.stack([np.zeros_like(full[0]) if i<0 else np.rint(full[i]*(j/16)).astype(np.int64) for i,j in keys])
    index=rec['selection'] if rec['selection'] is not None else 0
    return m,nodes,bank,index,rec


def unique_fields(controls):
    result=[];seen=set()
    for c in controls:
        key=c.tobytes()
        if key not in seen and fit.bounds.slope(c)<DEN:
            result.append(c);seen.add(key)
    return result


class Sample:
    def __init__(self,m,t,area_shape,material,geometry):
        state=m.state(t)
        self.body=m.d
        self.area=m.base(state,area_shape)[:,:3]
        self.metric,self.frame=m.registered(t,state,material)
        self.metric=self.metric[:,:3]
        self.shape=m.deform(m.d.raw(state[0],geometry),state[1])
        self.traces=[fit.volume.Trace(a) for a in (self.area,self.metric,self.shape)]

    def push(self,c):
        return [s.add(a,c/DEN)-a for s,a in zip(self.traces,(self.area,self.metric,self.shape))]

    def evaluate(self,change,radii):
        scale=self.body.scale((self.area+change[0])[:,1:3])
        G=scale*(self.frame@(self.metric+change[1])[:,1:3])
        spectrum=np.array(fit.model.core.spectrum(G))
        last=largest_radius(scale*(self.shape+change[2]),radii)
        return spectrum,last


def largest_radius(F,radii):
    # Binary search the sorted actual endpoint radii; feasibility is monotone.
    # The closest other sample to each normal-ball center gives the sign of
    # the maximum ball penetration for that foot and radius.
    X=F[:,0];T=F[:,1:3]
    N=np.cross(T[:,0],T[:,1]);jac=np.linalg.norm(N,axis=1)
    if not np.all(jac>0):return -1
    N=N/jac[:,None]
    W=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    B=(F[:,[3,4,4,5]]@N[:,:,None])[...,0].reshape(-1,2,2)
    curvature=np.max(abs(np.linalg.eigvalsh(W@B@W.swapaxes(1,2))))
    tree=cKDTree(X);ii=np.arange(len(X))
    if np.min(tree.query(X,k=2)[0][:,1])<=0:return -1
    def passed(r):
        rr=r/(1-3e-11)
        if rr*curvature>=1:return False
        for sg in (-1,1):
            ids=tree.query(X+sg*rr*N,k=2)[1]
            j=np.where(ids[:,0]!=ii,ids[:,0],ids[:,1]);d=X[j]-X
            if np.any(2*sg*rr*np.einsum('ni,ni->n',N,d)>=np.einsum('ni,ni->n',d,d)):return False
        return True
    low=-1;high=len(radii)
    while high-low>1:
        mid=(low+high)//2
        if passed(radii[mid]):low=mid
        else:high=mid
    return low


def distinct_order(keys,n):
    result=[]
    for k in keys:
        if k not in result:result.append(k)
        if len(result)==n:break
    return result


def choose_nodes(m,nodes,bank,current,ids,geo,reference_radius):
    layers=[]
    for j,t in enumerate(nodes):
        data=Sample(m,t,(29,33),ids,geo)
        inputs=unique_fields([bank[current,j],*bank[:,j]])
        scores=[data.evaluate(data.push(c),[reference_radius]) for c in inputs]
        def ranking(s):
            spectrum,feasible=s
            return (feasible<0,max(spectrum),sum(spectrum))
        rank=sorted(range(len(scores)),key=lambda k:ranking(scores[k]))
        small=rank[:3]
        enriched=[np.rint((inputs[a]+inputs[b])/2).astype(np.int64) for i,a in enumerate(small) for b in small[i+1:]]
        enriched.extend(np.rint(1.5*inputs[a]-.5*inputs[0]).astype(np.int64) for a in small)
        extra=unique_fields([*inputs,*enriched])[len(inputs):]
        inputs.extend(extra);scores.extend(data.evaluate(data.push(c),[reference_radius]) for c in extra)
        rank=sorted(range(len(scores)),key=lambda k:ranking(scores[k]))
        lo=min(range(len(scores)),key=lambda k:(scores[k][1]<0,scores[k][0][0]))
        hi=min(range(len(scores)),key=lambda k:(scores[k][1]<0,scores[k][0][1]))
        keep=distinct_order([0,rank[0],lo,hi,*rank],6)
        layers.append(np.stack([inputs[k] for k in keep]))
    return layers


def endpoint_pairs(m,layers):
    marks={};rr={}
    for i,a in enumerate(layers[0]):
        for j,b in enumerate(layers[-1]):
            v=fit.bounds.enclose(m.d,m.bank,m.C,np.stack([a,b]))
            if v.get('valid'):
                marks[i,j]=v
                radius=np.nextafter(float((arb(v['D'])/10).upper()),np.inf)
                if i in rr and rr[i]!=radius:raise ArithmeticError('initial diameter depends on the terminal node')
                rr[i]=radius
    if (0,0) not in marks:raise ArithmeticError('incoming actual endpoint proof was not recovered')
    radii=sorted(set(rr.values()))
    return marks,radii,{i:radii.index(r) for i,r in rr.items()}


def edge_table(m,nodes,layers,material,geo,radii,times):
    table=[]
    for j,(left,right) in enumerate(zip(layers,layers[1:])):
        lo,hi=nodes[j:j+2];ts=np.unique(np.r_[lo,hi,times[(times>lo)&(times<hi)]])
        shape=(len(left),len(right));errors=np.zeros((*shape,2));allowed=np.full(shape,len(radii)-1,int)
        for t in ts:
            p=Sample(m,t,(31,35),material,geo)
            a=(t-lo)/(hi-lo);L=[p.push(c) for c in left];R=[p.push(c) for c in right]
            # Distinct edges at an endpoint collapse to the identical physical section.
            left_i=range(1) if t==hi else range(len(left));right_i=range(1) if t==lo else range(len(right))
            for u in left_i:
                for v in right_i:
                    increment=[(1-a)*x+a*y for x,y in zip(L[u],R[v])]
                    cost,k=p.evaluate(increment,radii)
                    address=(slice(None) if t==hi else u,slice(None) if t==lo else v)
                    errors[address]=np.maximum(errors[address],cost);allowed[address]=np.minimum(allowed[address],k)
        table.append((errors,allowed))
    return table


def paths(table,marks,initial_radius):
    result=set()
    for (start,end),_ in marks.items():
        for weights in ((1.,1.),(1.02,1.),(1.,1.02)):
            states={start:(0.,0.,(start,))}
            for e,allowed in table:
                new={}
                for a,(top,total,path) in states.items():
                    for b,row in enumerate(e[a]):
                        if allowed[a,b]<initial_radius[start]:continue
                        local=float(np.max(row*weights))
                        prop=(max(top,local),total+local,path+(b,))
                        if b not in new or prop<new[b]:new[b]=prop
                states=new
            if end in states:result.add(states[end][2])
    return result


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);ctx.prec=180
    m,nodes,bank,current,rec=load_world(p)
    W=m.W;ids=np.arange(len(W.q));ts=W.M.ts
    ref_radius=np.nextafter(float((arb(rec['marks'][current]['D'])/10).upper()),np.inf)
    basis=lambda sh:fit.model.reg.Basis(fit.model.fit.points(sh),*fit.model.reg.SH,2)
    geo0=basis((21,25))
    layers=choose_nodes(m,nodes,bank,current,ids[::4],geo0,ref_radius)
    marks,radii,initial_radius=endpoint_pairs(m,layers)
    times=np.unique(np.r_[nodes,ts[::5],(nodes[:-1]+nodes[1:])/2,(np.arange(53)+.27)/53])
    table=edge_table(m,nodes,layers,ids[::4],geo0,radii,times)
    proposals=paths(table,marks,initial_radius)
    incumbent=tuple(0 for _ in nodes);proposals.discard(incumbent)
    def coarse(a):
        return float(max(table[j][0][u,v].max() for j,(u,v) in enumerate(zip(a,a[1:]))))
    best=sorted(proposals,key=lambda a:(coarse(a),a))
    # Preserve distinct endpoint choices as well as the lowest common-tensor prices.
    candidates=[incumbent,*best[:4]]
    for path in best:
        if (path[0],path[-1]) not in [(k[0],k[-1]) for k in candidates]:candidates.append(path)
        if len(candidates)>=8:break
    C=np.stack([np.stack([L[i] for L,i in zip(layers,a)]) for a in candidates])
    if not np.array_equal(C[0],bank[current]):raise ArithmeticError('incoming full spatial field changed')
    keys=[marks[a[0],a[-1]] for a in candidates]
    cut=[radii[initial_radius[a[0]]] for a in candidates]
    np.savez_compressed(out/PAR,source=ID,knots=nodes,controls=C,paths=candidates,denominator=DEN)
    S=dict(finished=False,source=ID,source_zip=ZIP,old_selection=current,sizes=[len(x) for x in layers],
        coarse_times=len(times),all_distinct_paths=len(best),candidates=candidates,coarse_prices=list(map(coarse,candidates)),endpoints=keys)
    save=lambda:(out/OUT).write_text(json.dumps(S))
    save()
    spectral_times=set(np.unique(np.r_[nodes,ts,(ts[:-1]+ts[1:])/2,W.view['price_times'],(np.arange(171)+.443)/171]))
    geometry_times=set(np.unique(np.r_[nodes,ts,W.view['geometry_times'],(np.arange(181)+.793)/181]))
    audits=sorted(spectral_times|geometry_times)
    spectrum=np.zeros((len(C),2));geometry=np.zeros((len(C),3));active=set(range(len(C)))
    slopes=[max(fit.bounds.slope(control) for control in field) for field in C]
    if max(slopes)>=DEN:raise ArithmeticError('lost the global spatial derivative bound')
    S.update(full_metric_times=len(spectral_times),full_geometry_times=len(geometry_times),world_slope_numerators=slopes,denominator=DEN)
    geometry_sites=None
    for j,t in enumerate(audits):
        state=m.state(t);A=m.base(state,(61,67))[:,:3];ta=fit.volume.Trace(A)
        if t in spectral_times:
            F,J=m.registered(t,state,ids);F=F[:,:3];tf=fit.volume.Trace(F)
        if t in geometry_times:
            raw=m.deform(m.d.raw(state[0],W.gf),state[1]);tg=fit.volume.Trace(raw);geometry_sites=len(raw)
        # Entire neighboring paths can coincide over many intervals. Reuse
        # the physical jets at this time only if the cubic coefficients agree.
        shapes={}
        for k in list(active):
            control=fit.model.op.interpolate(t,nodes,C[k])/DEN
            key=control.tobytes()
            if key not in shapes:
                sc=m.d.scale(ta.add(A,control)[:,1:3])
                spec=None if t not in spectral_times else fit.model.core.spectrum(sc*(J@tf.add(F,control)[:,1:3]))
                shape=None if t not in geometry_times else sc*tg.add(raw,control)
                shapes[key]=(spec,shape,{})
            spec,shape,charged=shapes[key]
            if spec is not None:spectrum[k]=np.maximum(spectrum[k],spec)
            if shape is not None:
                if cut[k] not in charged:charged[cut[k]]=fit.model.prev.aff.contact_price(shape,cut[k])
                geometry[k]=np.maximum(geometry[k],charged[cut[k]])
                if k and max(geometry[k])>=1:active.remove(k)
        if (j+1)%50==0:
            S.update(audited=j+1,active=sorted(active),spectrum=spectrum.tolist(),geometry=geometry.tolist());save()
    if max(geometry[0])>=1:
        accepted=[k for k in active if k]
    else:
        accepted=[k for k in active if k and max(spectrum[k])<max(spectrum[0])-1e-10]
    order=sorted(accepted,key=lambda k:max(spectrum[k]))
    law_times=np.unique(np.r_[nodes,ts[::4],ts[315],ts[-1],(np.arange(43)+.23)/43])
    laws={k:[] for k in active}
    for t in law_times:
        st=m.state(t);F=m.base(st,(43,49));data=fit.volume.Trace(F)
        for k in active:
            c=fit.model.op.interpolate(t,nodes,C[k])/DEN
            six=data.add(F,c)
            laws[k].append(fit.model.core.laws(six,m.d.scale(six[:,1:3]),(43,49))[:3])
    law={}
    for k,a in laws.items():
        a=np.asarray(a);law[k]=dict(ranges=np.ptp(a,axis=0).tolist(),terminal=(a[-1]-a[0]).tolist(),
            at315=(a[np.searchsorted(law_times,ts[315])]-a[0]).tolist())
    selected=order[0] if order else None
    joint=next((k for k in order if abs(law[k]['terminal'][2])<abs(law[0]['terminal'][2])
                and max(abs(np.array(law[k]['at315'][:2])))<max(abs(np.array(law[0]['at315'][:2])))),None)
    S.update(finished=True,audited=len(audits),material=len(ids),geometry_sites=geometry_sites,intrinsic_times=len(law_times),
        active=sorted(active),spectrum=spectrum.tolist(),geometry=geometry.tolist(),law=law,selection=selected,intrinsic_and_metric=joint);save()
    print('true time-coupled cubic physical paths on the equiareal quarter',S['audited'],len(ids),S['all_distinct_paths'],
          spectrum[0],geometry[0],selected,None if selected is None else (spectrum[selected],geometry[selected],keys[selected],law[selected]),flush=True)

if __name__=='__main__':main()
