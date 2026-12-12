"""Reopen the attained straight-shear torus, then use a measured low-dimensional physical response space."""
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from scipy.optimize import linprog
import interrupted_curved_volume_world as continuation

host=continuation.host
physical=host.physical
three=continuation.curved
win=host.win
DEN=host.DEN
ID,ZIP,GAIN_REPORT=host.ID,host.ZIP,host.GAIN_REPORT
RUN=48921527031
HASH='0a808c7be04152c8ac7c7be37d8b26993bbdd00eb82a507274981054ee76b421'
OUT='compact_physical_spacetime_response_of_three_curved_volume_preserving_shears_on_the_actual_returned_torus.json'
PAR='attained_curved_spatial_shear_after_the_compact_spacetime_metric_response.npz'
BANK='all_completed_reduced_curved_world_directions_before_any_independent_price.npz'


def fit(table,kn,interp,M,trust,initial,weight):
    d=len(M);kk=len(kn);m=kk*d;n=m+9;rows=[];rhs=[]
    for t,grams,law,geo in table:
        def linear(row):
            x=np.zeros(n);a=row@M.T
            for j,w in interp(float(t),kn):x[j*d:(j+1)*d]+=w*a
            return x
        for A,b,slot in grams+geo:
            for v,y in zip(A,b):
                x=linear(v)
                if slot is not None:x[m]=-1.
                rows.append(x);rhs.append(-y)
        if law is not None:
            h,J=law
            for i in range(4):
                for sign in (-1,1):
                    x=linear(sign*J[i]);x[m+1+i]=-1.;x[m+5+i]=-sign
                    rows.append(x);rhs.append(-sign*h[i])
    # Direct entrywise bounds apply to each entire spatial net, including all combinations of response vectors.
    for j in range(kk):
        x=np.zeros((len(M.T),n));x[:,j*d:(j+1)*d]=M.T
        rows.extend(x);rows.extend(-x);rhs.extend([initial if j==0 else trust]*(2*len(x)))
    cost=np.r_[np.zeros(m),1.,weight,np.zeros(4)]
    o=linprog(cost,A_ub=np.asarray(rows),b_ub=np.asarray(rhs),
              bounds=[(-trust*3,trust*3)]*m+[(0.,2.)]+[(0.,3.)]*4+[(None,None)]*4,method='highs')
    if not o.success:return None,dict(valid=False,message=o.message)
    C=np.rint(DEN*(o.x[:m].reshape(kk,d)@M)).astype(np.int64).reshape(kk,3,-1)
    return C,dict(valid=True,working_peak=float(o.x[m]),objective=float(o.fun))


def solve(d, completed_bank=False, outer_stage=None):
    ctx.prec=180;receipt=d.read('exact_partial_curved_profile_setup_before_reducing_the_world_response.json')
    if receipt.get('finished',False):raise ValueError('different completed world')
    if receipt['selected'] is not None or any(v.get('status')==0 for v in receipt['programs']):
        raise ValueError('positive solved field must be restored separately')
    source,archive=continuation.ID,continuation.ZIP
    prev,ico,inherited,oldjets,prior_motion,data,memo,frames,fields,rawclock=physical.reopen(d,source,archive)
    const=d.read(physical.OUT);stopped=d.read(GAIN_REPORT)
    if not const['finished'] or not stopped['finished'] or stopped['selected'] is not None or const['selected'] is None:raise ArithmeticError('the actual latest field changed')
    row=const['trials'][const['selected']];frame=row['frame'];ct=int(row['gain_numerator'])
    with np.load(d.previous/physical.PAR) as z:
        base=z['controls'].copy();clock=z['clock'].copy();den=int(z['denominator'])
        if int(z['frame'])!=frame or den!=physical.DEN*physical.GAIN or not np.array_equal(rawclock,clock) or str(z['target'].item())!=memo['held']:raise ArithmeticError('retained frame')
        if not np.array_equal(base,fields[np.flatnonzero(frames==frame)[0]]*ct):raise ArithmeticError('different physical coefficient gain')
    fr=physical.old.FRAMES[frame];axis=fr[0]/fr[1];frs=three.frames(fr);axes=[A/n for A,n in frs]
    def fixed(t,X,T):
        c=ico(t,base,clock)/den;g=win.local_values(X,axis,c,1)
        return X+g[...,0,None]*axis[0],T+(((T@axis[1:].T)@g[...,1:3,None])*axis[0])
    def afterjet(t,F):return win.jets(F,axis,ico(t,base,clock)/den)
    stage=None
    if continuation is not None:
        stage=continuation.Returned(d,ico,ct,frame,frs,ID)
        if outer_stage is not None:stage=outer_stage(d,stage,ico,ct,frame)
        old_fixed=fixed;old_after=afterjet
        def fixed(t,X,T):return stage.tangents(t,*old_fixed(t,X,T))
        def afterjet(t,F):return stage.jets(t,old_after(t,F))
    def jet(t,B):
        F,s=oldjets(t,B);return afterjet(t,F),s
    for j,t in enumerate(d.times):d.pos[j],d.tang[j]=fixed(t,d.pos[j],d.tang[j])
    marks=[[win.directed_point(q,base[k],den,fr) for q in d.marks[k]] for k in (0,-1)]
    ends=[win.directed_point(q,base[-1],den,fr) for q in d.ends]
    earlier=prior_motion(base,frame,den);cap=(arb(earlier['diameter_upper'])/arb(d.ep['physical_s0'][0])).upper()
    if stage is not None:
        cap,marks,ends=stage.endpoints(cap,marks,ends)
        frs=[(np.asarray(v,dtype=np.int64),int(k)) for v,k in receipt['axes']] if outer_stage is None else continuation.select_frames(d.pos,d.tang)
        axes=[a/k for a,k in frs]
    kn=np.unique(np.r_[0.,.13,.31,.51,.69,.82,.92,1.]);zero=np.zeros((len(kn),3,three.op.DIM),np.int64)
    terminal_chord=tuple(ends)
    if len(terminal_chord)!=2:raise ValueError("incomplete actual terminal diameter chord")
    ep=lambda c:three.directed_endpoint(d,cap,marks,terminal_chord,frs,c,DEN)
    inc=ep(zero)
    if not inc['valid']:raise ArithmeticError('combined old true macros')
    radius=lambda v:np.nextafter(float((arb(v['D'])/10).upper()),np.inf)
    r=radius(inc);data2={}
    for t,X,T,P,F,s in data:
        X,T=fixed(t,X,T);F=afterjet(t,F)
        data2[float(t)]=(X,T,F,s)
    if receipt['parent']!=source or receipt['reference']!=d.view['reference_sha'] or receipt['frame']!=frame or receipt['gain']!=ct:
        raise ArithmeticError('partial setup does not identify this same genuine world')
    tt=d.times;q=d.q;spec=np.array([np.array([1-e[:,0].min(),e[:,1].max()-1]) for e in
                                (np.linalg.eigvalsh(T@T.swapaxes(1,2)) for T in d.tang)])
    baseline=spec.max(0)
    if outer_stage is None and np.max(abs(baseline-np.asarray(receipt['baseline'])))>3.e-7:raise ArithmeticError('stored physical baseline disagrees')
    if outer_stage is not None and np.any(baseline>stage.held_sides+3.e-7):raise ValueError('the new actual baseline exceeds its signed parent price')
    S=dict(finished=False,parent=source,partial_run=RUN,partial_zip=HASH,reference=d.view['reference_sha'],setup_checks=receipt['checks'],
           checked_axes=[[a.tolist(),int(k)] for a,k in frs],parent_model=stage.chosen,baseline=baseline.tolist(),endpoint=inc,knots=kn.tolist(),programs=[],trials=[])
    if outer_stage is not None:S.update(previous_actual_curved_run=stage.RUN,previous_actual_curved_zip=stage.HASH,previous_curved_trial=stage.chosen)
    def save():d.fit.report(d.output,OUT,S)
    save()
    ranks=np.unique(np.r_[np.linspace(0,len(tt)-1,25,dtype=int),np.argsort(-spec[:,0])[:10],np.argsort(-spec[:,1])[:10]])
    datak=sorted(data2);choose=[datak[i] for i in np.unique(np.linspace(0,len(datak)-1,min(6,len(datak)),dtype=int))]
    time_ids=np.unique(np.r_[ranks,[int(np.argmin(abs(tt-t))) for t in choose]])
    if completed_bank:
        prior=d.read('partial_completed_curved_programs_before_endpoint_pricing.json')
        if prior['finished'] or prior['parent']!=source or prior['partial_run']!=RUN or prior['partial_zip']!=HASH or prior['reference']!=d.view['reference_sha'] or prior['checked_axes']!=receipt['axes'] or prior['trials'] or not np.array_equal(prior['baseline'],baseline):raise ValueError('different completed optimization stage')
        with np.load(d.previous/BANK,allow_pickle=False) as z:
            if int(z['source'])!=RUN or str(z['partial_sha'])!=HASH or int(z['denominator'])!=DEN or not np.array_equal(z['knots'],kn) or not np.array_equal(z['axes'],np.array([v for v,_ in frs])) or not np.array_equal(z['axis_denominators'],np.array([b for _,b in frs])):raise ValueError('wrong saved physical direction bank')
            ids=z['programs'].tolist();laws=z['fields'].copy()
        if ids!=[j for j,x in enumerate(prior['programs']) if x['valid']] or not ids or laws.shape!=(len(ids),*zero.shape):raise ArithmeticError('incomplete returned solved fields')
        proposals=list(zip(ids,laws))
        for key in ('response_rows','response_basis_count','time_sections','intrinsic_and_geometry_times','programs'):S[key]=prior[key]
        S['recovered_completed_world_programs']=ids;save()
        print('recovered completed Cartesian shear programs without solving them again',ids,S['response_rows'],S['time_sections'],flush=True)
    else:
        table=[];pool=[]
        for t,mode in [*[(float(tt[j]),int(j)) for j in time_ids],*[(float(t),-1) for t in choose]]:
            if mode>=0:
                grams,_=three.dual_rows(d.pos[mode],d.tang[mode],axes,9);laws=None;geo=[]
            else:
                hx,ht,F,s=data2[t];grams=[]
                laws=three.actual_laws(hx,ht,axes,True,physical_scale=s)
                geo=three.geometry(F,s,r,axes)
            table.append((t,grams,laws,geo))
            for A,b,slot in grams+geo:
                for row in A:
                    norm=np.linalg.norm(row)
                    if norm>1.e-14:pool.append(row/norm)
            if laws is not None:
                for row in laws[1]:
                    norm=np.linalg.norm(row)
                    if norm>1.e-14:pool.append(row/norm)
        if not pool:raise ArithmeticError('empty physical response space')
        a=np.array(pool);E,V=np.linalg.eigh(a.T@a)
        rank=16 if outer_stage is None else 24
        good=np.flatnonzero(E>1.e-10*E[-1])[-rank:];M=V[:,good].T.copy()
        M/=np.maximum(abs(M).max(axis=1,keepdims=True),1.e-15)
        S.update(response_rows=len(pool),response_basis_count=len(M),time_sections=len(table),intrinsic_and_geometry_times=choose);save()
        proposals=[]
        fits=((.005,.00025,[.08,.08,.36,.12]),(.013,.0006,[.15,.12,.75,.15]),(.024,.0012,[.045,.045,.18,.08])) if outer_stage is None else ((.0035,.00015,[.08,.08,.26,.1]),(.008,.00035,[.12,.12,.40,.12]),(.016,.0008,[.03,.03,.14,.06]))
        for trust,ini,cost in fits:
            a,info=fit(table,kn,d.parent.interpolate,M,trust,ini,cost)
            S['programs'].append(info)
            if a is not None:
                proposals.append((len(S['programs'])-1,a))
                np.savez_compressed(d.output/BANK,source=RUN,partial_sha=HASH,denominator=DEN,programs=[j for j,_ in proposals],
                                    fields=np.stack([v for _,v in proposals]),knots=kn,axes=np.array([a for a,b in frs]),axis_denominators=[b for a,b in frs])
            save()
    candidates=[zero];ends=[inc];ids=[None]
    for i,a in proposals:
        for k in (1,2,4,8,16):
            z=np.rint(a/k).astype(np.int64)
            if any(np.array_equal(z,v) for v in candidates):continue
            e=ep(z);S['trials'].append(dict(program=i,divisor=k,endpoint=e))
            if e['valid']:candidates.append(z);ends.append(e);ids.append(len(S['trials'])-1)
    radii=[radius(e) for e in ends];cf=[v/DEN for v in candidates]
    # First evaluate every physical proposal at the donor's strongest material sites and real times.
    # Completed independent groups are written before the next group starts.
    extra=np.unique(np.r_[(np.arange(137)+.437)/137,(tt[3::13]+tt[2::13][:len(tt[3::13])])/2])
    WW=np.linalg.inv(np.linalg.cholesky(d.view['held_reference_tensor']));scores=np.zeros((len(cf),2));live=set(range(len(cf)))
    def price(t,X,T,prune):
        for i in list(live):
            V=T if not i else three.move(X,T,axes,ico(t,cf[i],kn))[1]
            E=np.linalg.eigvalsh(V@V.swapaxes(1,2));scores[i]=np.maximum(scores[i],[1-E[:,0].min(),E[:,1].max()-1])
            if i and prune and scores[i].max()>=scores[0].max()-1.e-9:live.remove(i)
    # A final donor peak must be known before a candidate is pruned.
    scores[0]=baseline.copy()
    for j,t in enumerate(extra):
        env=d.model.state(t)[0];q0,J,_=d.model.material(q,t,env)
        F,s=d.field(t,host.one.reg.Basis(q0,*host.one.reg.SH,2));X,T=inherited(t,F[:,0],WW@(s*(J@F[:,1:3])));X,T=fixed(t,X,T)
        price(t,X,T,False)
        if (j+1)%45==0:S.update(extra_priced=j+1,observed_sides=scores.tolist());save()
    for n0,j in enumerate(np.r_[time_ids,np.setdiff1d(np.arange(len(tt)),time_ids)]):
        price(tt[j],d.pos[j],d.tang[j],True)
        if (n0+1)%125==0:S.update(saved_grid_priced=n0+1,surviving=sorted(live),observed_sides=scores.tolist());save()
    S.update(independent_baseline=scores[0].tolist(),grid=[len(tt),len(extra),len(q)])
    for i in range(1,len(cf)):S['trials'][ids[i]].update(sides=scores[i].tolist(),all_spectral_sites=i in live)
    save()
    if not any(i for i in live):
        S.update(finished=True,selected=None,reason='all proposals eliminated by actual independent held-tensor directions')
        save();print('all compact curved fields eliminated on independent tensor rows',S['grid'],scores[0],len(cf)-1,flush=True);return
    gt=np.unique(np.r_[d.geoT,(np.arange(149)+.477)/149]);gc=np.zeros((len(cf),3))
    contact_price=getattr(three,'finite_contact_price',d.area.contact_price)
    for j,t in enumerate(gt):
        F,s=jet(t,d.gb)
        for i in list(live):
            Y=F if not i else three.jets(F,axes,ico(t,cf[i],kn))
            gc[i]=np.maximum(gc[i],contact_price(s*Y,radii[i]))
            if i and gc[i].max()>=1:live.remove(i)
        if (j+1)%90==0:S.update(geometry_priced=j+1,geometry_max=gc.tolist(),surviving=sorted(live));save()
    S['independent_geometry']=[len(gt),len(d.gb.x),gc[0].tolist()]
    for i in range(1,len(cf)):S['trials'][ids[i]].update(geometry=gc[i].tolist(),all_geometry=i in live)
    select=min((i for i in live if i and scores[i].max()<scores[0].max()-1.e-9),key=lambda i:scores[i].max(),default=None)
    S['selected']=None if select is None else ids[select]
    if select is not None:
        np.savez_compressed(d.output/PAR,weights=candidates[select],knots=kn,denominator=DEN,axes=np.array([a for a,b in frs]),
             axis_denominators=[b for a,b in frs],parent_gain=ct,parent_frame=frame,world=source,target=d.view['reference_sha'],partial_run=RUN)
    for i in sorted({0,*([select] if select is not None else [])}):
        hh=[]
        for t,(X,T,F,s) in data2.items():
            X,V=three.move(X,T,axes,ico(t,cf[i],kn));hh.append(three.actual_laws(X,V,axes,False,physical_scale=s))
        v=np.ptp(hh,axis=0).tolist()
        if i:S['trials'][ids[i]]['intrinsic_ranges']=v
        else:S['baseline_intrinsic_ranges']=v
    S['finished']=True;save();print('compact curved fields on the actual returned torus',S['response_basis_count'],S['grid'],scores[0],gc[0],S['selected'],
        None if select is None else S['trials'][ids[select]],flush=True)


if __name__=='__main__':
    three._GEOMETRY_CHECKS=2
    host.three=three;host.one.ID,host.one.ZIP=continuation.ID,continuation.ZIP
    host.one.main(joint=solve,only_inputs=True)
