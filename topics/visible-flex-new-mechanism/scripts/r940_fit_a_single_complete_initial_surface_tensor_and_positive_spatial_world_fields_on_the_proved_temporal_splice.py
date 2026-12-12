"""Fit an actual rolling-radius-preserving physical movie and one static full initial-surface tensor."""
from fractions import Fraction
from pathlib import Path
import json

import numpy as np
from scipy.optimize import linprog
import reach_preserving_registered_affine_parent as parent
from certified_splice_and_preceding_affine_law import RUN, HASH, GRAPH, BASE, AFFINE

SPLICE='certified_splicing_of_actual_physical_knot_intervals_with_a_common_endpoint_world.json'
NET='complete_globally_covered_registered_physical_world_after_temporal_splicing.npz'
OUT='complete_static_initial_tensor_and_reach_preserving_world_fields_on_the_actually_spliced_torus.json'
PAR='attained_positive_physical_matrices_and_one_complete_static_reference_on_the_certified_splice.npz'
I=np.eye(3)
UNIT=1<<26


def read(p):
    link=json.loads((p/'bound_complete_physical_parent.json').read_text())
    report=json.loads((p/SPLICE).read_text())
    if (link['run'],link['sha256'])!=(RUN,HASH) or (report['source'],report['base'],report['chart'])!=(GRAPH,BASE,parent.CHART_RUN):
        raise ValueError('wrong retained temporal splice')
    with np.load(p/NET,allow_pickle=False) as z:
        K=z['controls'].copy();tk=z['times'].copy();den=int(z['denominator'])
        if (int(z['source']),int(z['base']),int(z['chart']))!=(GRAPH,BASE,parent.CHART_RUN) or not np.array_equal(z['selected'],report['selected']):
            raise ValueError('wrong coefficient array')
    if not report['finished'] or not report['all_continuous'] or report['inherited_full_slabs']+len(set(report['changed_slabs']))!=len(tk)-1:
        raise ValueError('missing continuous geometry')
    if den<=0 or den&(den-1) or np.max(np.abs(K))>=2**53 or not report['endpoint']['valid']:
        raise ValueError('invalid exact world')
    ep=report['endpoint']
    d=json.loads((p/parent.CHART_DATA).read_text())
    b=json.loads((p/'released_terminal_material_labels_on_the_certified_two_end_physical_torus.json').read_text())
    with np.load(p/parent.CHART_MEM,allow_pickle=False) as z:
        layers=z['layers'].copy();tn=z['nodes'].copy()
        if int(z['denominator'])!=parent.chart.DEN or not np.array_equal(tn,b['nodes']):raise ValueError('wrong material shear')
    if len(layers)!=b['retained_layers'] or not d['finished'] or not d['patches'] or any(np.any(x[0]) or min(parent.chart.diagonal_bound(x))<=0 for x in layers) or not all(parent.clock.valid(x,b['guards']) for x in d['patches']):
        raise ValueError('unverified material chart')
    prev=json.loads((p/parent.OUT).read_text());j=int(prev['selected'])
    if (prev['world'],prev['chart'],j)!=(BASE,parent.CHART_RUN,8) or not prev['finished']:raise ValueError('wrong warm affine law')
    with np.load(p/parent.PAR,allow_pickle=False) as z:
        A=z['triangular'][j].copy();u=z['positive_transfer'][j].copy();t=z['nodes'].copy()
        if int(z['world'])!=BASE or int(z['denominator'])!=parent.DEN:raise ValueError('incompatible triangular matrices')
    check(A,u)
    oldS=I*(prev['b_denominator']/prev['b_numerator'][j])
    return K,tk,den,ep,parent.clock.Clock(list(layers),d['patches']),tn,b['guards'],t,A,u,oldS


def check(A,u):
    iq=np.eye(3,dtype=int).astype(object);unit=parent.DEN**2
    if not np.array_equal(A[0],parent.DEN*iq) or len(A)!=len(u):raise ValueError('the initial map must be the identity')
    for B,h in zip(A,u):
        h=int(h);Q=B.astype(object)@B.astype(object).T
        if h<unit or min(np.diag(B))<=0 or not parent.psd(Q-h*iq) or not parent.psd((2*h-unit)*iq-Q):raise ArithmeticError('full rolling-radius transfer failed')


def vector(P):
    return np.array([P[0,0],P[1,1],P[2,2],P[0,1],P[0,2],P[1,2]])


def fit(samples,times,Z0,nodes,start,initial,epsilon,trust):
    k=len(nodes);s0=7*k;n=s0+7;eta=n-1;rows=parent.Rows(n)
    x=np.r_[np.concatenate([vector(p) for p in start]),np.linalg.eigvalsh(start)[:,0],vector(initial),.03]
    bounds=[(v-trust,v+trust) for v in x[:6*k]]+[(1.,2.2)]*k
    bounds+=[(v-.42,v+.42) for v in x[s0:s0+6]]+[(-.5,1.)]
    for h,val in enumerate(vector(I)):bounds[h]=(float(val),float(val))
    for i in range(1,k):
        for h in range(6):
            delta=max(.026,4*(nodes[i]-nodes[i-1]),abs(x[6*i+h]-x[6*(i-1)+h])+.02)
            for sign in (-1,1):rows.add([6*i+h,6*(i-1)+h],[sign,-sign],delta)
    objective=np.zeros(n);objective[-1]=1
    history=[]
    for it in range(22):
        S=parent.matrix(x[s0:s0+6]);val,vec=np.linalg.eigh(S);cone=0.
        for ix,sg,cap in ((0,-1,-.5),(2,1,2.3)):
            rows.add(range(s0,s0+6),sg*parent.coeff(vec[:,ix]),cap);cone=max(cone,sg*val[ix]-cap)
        H=(Z0@S)@Z0.swapaxes(1,2)
        P=np.stack([parent.matrix(x[6*i:6*i+6]) for i in range(k)])
        for i in range(k):
            ev,V=np.linalg.eigh(P[i]);u=6*k+i
            rows.add([*range(6*i,6*i+6),u],[*(-parent.coeff(V[:,0])),1],0.)
            rows.add([*range(6*i,6*i+6),u],[*parent.coeff(V[:,-1]),-2],-1.)
            cone=max(cone,x[u]-ev[0],1+ev[-1]-2*x[u])
        excess=-np.inf
        for Z,t in zip(samples,times):
            i,h=parent.at(t,nodes);G=(Z@((1-h)*P[i]+h*P[i+1]))@Z.swapaxes(1,2)
            for sign in (-1,1):
                scale=1+sign*epsilon
                ev,V=np.linalg.eigh(sign*(G-scale*H));scores=ev[:,1];excess=max(excess,float(scores.max()))
                ids=np.argpartition(scores,-4)[-4:]
                for z in ids:
                    v=V[z,:,1];a=sign*parent.coeff(v@Z[z]);b=-sign*scale*parent.coeff(v@Z0[z])
                    rows.add([*range(6*i,6*i+12),*range(s0,s0+6),eta],[*((1-h)*a),*(h*a),*b,-1],0.)
        history.append([it,float(x[eta]),excess,float(cone),len(rows.rhs)])
        if it and excess<=x[eta]+2e-5 and cone<2e-6:break
        res=linprog(objective,A_ub=rows.sparse(),b_ub=rows.rhs,bounds=bounds,method='highs')
        if not res.success:raise ArithmeticError(('coupled full positive metrics',res.message))
        x=res.x
    return np.stack([parent.matrix(x[6*i:6*i+6]) for i in range(k)]),parent.matrix(x[s0:s0+6]),history


def metric_reference(S):
    L=np.rint(UNIT*np.linalg.cholesky(S)).astype(np.int64)
    if min(np.diag(L))<=0:raise ValueError('singular target')
    return L


def ranges(Z,P,W):
    T=W@Z
    G=(T@P)@T.swapaxes(1,2);a=G[:,0,0];b=G[:,1,1];v=np.hypot(a-b,2*G[:,0,1])
    return float(.5*(a+b-v).min()),float(.5*(a+b+v).max())


def matrices(A):
    Q=A.astype(float)/parent.DEN
    return Q@Q.swapaxes(1,2)


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    K,tk,den,ep,c,tn,guards,nodes,base,ub,oldS=read(p)
    times=np.unique(np.r_[nodes,tk[::4],(tk[1:]+tk[:-1])[::8]/2,(np.arange(41)+.471)/41])
    q=np.unique(np.vstack([parent.core.parent.points((41,47),.289),parent.core.parent.points((35,31),.725),
                 *(np.asarray(g['q']) for g in guards),np.array([g['q'] for g in c.patches])]),axis=0)
    jets=lambda q,t:parent.physics(K,tk,den,c,tn,q,t)
    a=jets(q,0.)
    w=np.linalg.inv(np.linalg.cholesky(a@a.swapaxes(1,2)))
    frames=[w@jets(q,t) for t in times];Z0=w@a
    P0=matrices(base);law=[np.repeat((parent.DEN*I).astype(np.int64)[None],len(nodes),axis=0),base]
    beta=[np.full(len(nodes),parent.DEN**2,dtype=np.int64),ub];refs=[metric_reference(oldS)]
    targets=[0,0];descriptions=['original splice','warm affine law'];history=[]
    for eps,trust in ((.54,.15),(.49,.25),(.44,.30)):
        P,S,hist=fit(frames,times,Z0,nodes,P0,oldS,eps,trust);history.append(hist)
        for amp in (.5,1.):
            trial=[parent.actual((1-amp)*X+amp*Y,1.,i==0) for i,(X,Y) in enumerate(zip(P0,P))]
            A=np.stack([v[0] for v in trial]);u=np.asarray([v[1] for v in trial],dtype=np.int64)
            check(A,u);law.append(A);beta.append(u);refs.append(metric_reference((1-amp)*oldS+amp*S))
            targets.append(len(refs)-1);descriptions.append([eps,trust,amp])
    del frames
    theta=2*np.pi*(np.arange(23)+.417)/23;circle=np.c_[np.cos(theta),np.sin(theta)]
    Q=np.unique(np.vstack([q,parent.core.parent.points((67,71),.513),parent.core.parent.points((61,67),.845),
                     *((np.asarray(g['q'])+g['radius']*r*circle)%1 for g in c.patches for r in (.41,.73,.93))]),axis=0)
    T=np.unique(np.r_[tk,times,(tk[1:]+tk[:-1])/2,(np.arange(109)+.625)/109,(np.arange(113)+.367)/113])
    basejet=jets(Q,0.);factors=[]
    for L in refs:
        H=basejet@(L.astype(float)/UNIT)
        factors.append(np.linalg.inv(np.linalg.cholesky(H@H.swapaxes(1,2))))
    pairs=sorted({(l,j) for l,j0 in enumerate(targets) for j in (0,j0)}|{(l,j) for l in (0,1) for j in range(len(refs))})
    small={ij:np.inf for ij in pairs};big={ij:-np.inf for ij in pairs}
    Aarr=np.stack(law);Pall=np.stack([matrices(a) for a in law])
    endpoints=[parent.registered_ends(K,den,ep,c,guards,x[-1]) for x in law]
    np.savez_compressed(o/PAR,world=RUN,chart=parent.CHART_RUN,nodes=nodes,triangular=Aarr,physical_denominator=parent.DEN,
                        positive_transfer=np.stack(beta),reference_triangular=np.stack(refs),reference_denominator=UNIT,targets=targets)
    radius=Fraction(*ep['D_rational'])/10
    D=dict(finished=False,world=RUN,world_sha=HASH,applied_warm_law=AFFINE,chart=parent.CHART_RUN,
           training=[len(times),len(q)],independent=[len(T),len(Q)],cases=descriptions,targets=targets,
           radius=[radius.numerator,radius.denominator],endpoints=endpoints,exchange=history)
    def save():(o/OUT).write_text(json.dumps(D))
    for ix,t in enumerate(T):
        z=jets(Q,t);i,f=parent.at(t,nodes);P=(1-f)*Pall[:,i]+f*Pall[:,i+1]
        for l,j in pairs:
            lo,hi=ranges(z,P[l],factors[j]);small[l,j]=min(small[l,j],lo);big[l,j]=max(big[l,j],hi)
        if (ix+1)%160==0:
            D['priced']=ix+1;save()
    records={};peak={}
    for l,j in pairs:
        lo,hi=small[l,j],big[l,j]
        records[f'{l},{j}']=[lo,hi];peak[l,j]=max(1-lo,hi-1)
    good=[l for l,j in enumerate(targets) if l>=2 and endpoints[l]['valid'] and peak[l,j]+1e-7<min(peak[0,j],peak[1,j],peak[1,0])]
    selected=min(good,key=lambda l:peak[l,targets[l]],default=None)
    best=min([0,1]+[l for l in range(2,len(law)) if endpoints[l]['valid']],key=lambda l:peak[l,targets[l]])
    D.update(finished=True,selected=selected,best_combined=best,fixed_tensor_spectra=records);save()
    compare=sorted({0,1,best}|({selected} if selected is not None else set()))
    shape=(43,47);qa=parent.core.parent.points(shape,.313);targetjet=jets(qa,0.)
    def period(tangent):
        form=parent.PeriodicForms(tangent.reshape(*shape,2,3))
        return [float(form.area),*form.H.ravel().tolist()]
    periods={l:[] for l in compare}
    for v in np.unique(np.r_[nodes,tk[::13],(np.arange(43)+.241)/43]):
        z=jets(qa,v);i,w=parent.at(v,nodes)
        for l in compare:
            P=(1-w)*Pall[l,i]+w*Pall[l,i+1]
            periods[l].append([float(v),*period(z@np.linalg.cholesky(P))])
    D.update(marked_area_periods=periods,comparison_target_periods={j:period(targetjet@(refs[j]/UNIT)) for j in {targets[l] for l in compare}});save()
    for l in compare:
        j=targets[l];print('spliced full static tensor and physical change',l,j,D['independent'],records[f'{l},{j}'],
                           records[f'0,{j}'],records[f'1,{j}'],records[f'{l},0'],endpoints[l],flush=True)


if __name__=='__main__':main()
