"""A physical three-section torus movie with common interior scales and one fixed metric."""
import inspect
import json
from pathlib import Path

import numpy as np
from flint import arb,ctx
from scipy.spatial.transform import Rotation

import actual_complete_physical_section_graph as sections
import quadratic_section_tensor_window as gram
import physical_fourier_bend_fields as physical
from affine_conformal_rows import Periods
from selected_complete_physical_section_graph import ID,ZIP

OUT='one_curved_torus_movie_through_registered_sections_with_a_common_scale_at_every_internal_knot.json'
PAR='three_section_controls_and_proper_poses_with_all_shared_scale_ticks.npz'
UNIT=np.array([0,0,0,sections.QDEN],dtype=np.int64)


def setup():
    p=Path('previous')
    marker=json.loads((p/'bound_complete_physical_parent.json').read_text())
    if marker['run']!=ID or marker['sha256']!=ZIP:raise ArithmeticError('unexpected completed straight-section graph')
    record=json.loads((p/sections.OUT).read_text())
    if not record['finished']:raise ArithmeticError('incomplete original graph')
    # Only recover the registered section coordinates. No straight path is recomputed.
    code=inspect.getsource(sections.main).split('    weights=np.load(')[0]
    mark='    pool=np.vstack((q,qg,qh))'
    if code.count(mark)!=1:raise ArithmeticError('inconsistent physical section assembly')
    code=code.replace(mark,"    original_q=q.copy();q=fit.unique_rows(np.vstack((q,fit.points((41,47),.283))))\n"+mark)
    code+="    return K,ts,g,layers,ref,ep,spots,old,q,qg,qh,gi,hi,L,jets,vertices,groups,original_q,hshape,endpoint_nets\n"
    env={**sections.__dict__}
    restore=sections.restore
    def bound(*a,**kw):
        # The bound file names this new primary. All previous physical integer arrays
        # must still hash to the original identities on which the straight job finished.
        oi,oz=sections.ID,sections.ZIP
        try:
            sections.ID,sections.ZIP=ID,ZIP
            return restore(*a,**kw)
        finally:sections.ID,sections.ZIP=oi,oz
    env['restore']=bound
    exec(compile(code,'restore-the-actual-end-and-intermediate-sections-only','exec'),env)
    data=env['main']()
    K,ts,g,layers,ref,ep,spots,old,q,qg,qh,gi,hi,L,jets,vertices,groups,oq,hshape,endpoint_nets=data
    with np.load(p/sections.PAR) as z:
        if not np.array_equal(oq,z['material']) or not np.array_equal(qg,z['geometry']):
            raise ArithmeticError('different shared material or normal sites')
    if sections.fit.digest(K)!=record['source'] or ref.sha!=record['target'] or [list(v) for v in vertices]!=record['vertices']:
        raise ArithmeticError('different physical world, target, or vertex ordering')
    return record,ts,g,ref,q,qg,qh,gi,hi,L,jets,vertices,groups,hshape,endpoint_nets


class Terminal:
    def __init__(self,left,right,proof,g):
        self.proof=proof
        self.D=arb(proof['raw_diameter'])
        self.sl,self.su=map(arb,proof['relative_scales'])
        self.s0=arb(proof['physical_s0'][0]);self.chord=arb(proof['terminal_raw_chord'])
        m=sections.fit.preserved.__globals__
        chart=g['chart'];C=g['c'];f=g['f'];ix=g['ix']
        mats=[[z[k] for z in chart['layers']]+[C['chart'][ix][k]] for k in (0,-1)]
        den=[int(chart['denominator'])]*len(chart['layers'])+[int(C['chart_denominator'])]
        bnet=g['maps']['centers'][[0,-1]]
        bp=[[arb(int(a))/m['BDEN'] for a in x] for x in bnet]
        self.rows=[];q=m['points']((25,29))
        for sign,row in zip((1,-1),proof['signed']):
            ids=row['labels'];w=row['weights']
            xy=[[m['transformed'](m['mapped_endpoint'](P,q[i],mats[j],den,f['registered_shift'][k]),bp[j])
                 for i in ids] for j,(P,k) in enumerate(((left,0),(right,-1)))]
            self.rows.append(m['quadratic'](*xy,dict(labels=list(range(len(ids))),weights=w,sign=sign)))

    def price(self,x,y):
        # x,y are physical terminal similarities. Only the initial physical
        # diameter occurs in the target radius and displacement threshold.
        l=self.sl*x;u=self.su*y;marks=[]
        for a,b,c in self.rows:
            if not b>0:raise ArithmeticError('vanishing terminal landmark variance')
            w=a-c*c/b
            if c/b<l:w=a+b*l*l-2*c*l
            elif c/b>u:w=a+b*u*u-2*c*u
            marks.append((w.sqrt()/self.D).lower() if w>0 else arb(0))
        image=(self.s0*(l*self.chord-self.D)/2).lower()
        return marks,image

    def interval(self):
        def admitted(x,y):
            signs,image=self.price(arb(x),arb(y))
            return min(signs)>arb(3)/10 and image>0
        if not admitted(1.,1.):return (1.,1.)
        ends=[]
        for outer in (.375,1.75):
            good,bad=1.,outer
            for _ in range(18):
                mid=(good+bad)/2
                if admitted(min(1.,mid),max(1.,mid)):good=mid
                else:bad=mid
            ends.append(good)
        lo=np.nextafter(float((1/arb(ends[1])**2).upper()),np.inf)
        hi=np.nextafter(float((1/arb(ends[0])**2).lower()),-np.inf)
        return min(1.,lo),max(1.,hi)


def posed(white,jets,i,m,j,ix,sample):
    A=white[i][sample];B=white[j][sample]
    first=jets[i][ix[sample],0];last=jets[j][ix[sample],0]
    outer=sections.rotations(A,B,first,last)
    goal=(A+B@outer[1 if len(outer)>1 else 0][1])/2
    center=(first+last@outer[1 if len(outer)>1 else 0][1])/2
    inner=sections.rotations(goal,white[m][sample],center,jets[m][ix[sample],0])
    for jt,jr in outer:
        for mt,mr in inner:
            yield mt,jt,mr,jr


def skey(curve,times):
    vals=np.asarray([gram.spectrum(gram.symprod(curve.at(t),curve.at(t))) for t in times])
    if np.any(vals[:,0]<=0):return 2.
    return max(0.,float(np.max((vals[:,1]-vals[:,0])/vals.sum(1))))


def edge_choices(vertices,groups,white,jets,i,j,ix,sample,ts):
    left=vertices[i][0];right=vertices[j][0]
    mids=[v for group in groups for v in group if left<vertices[v][0]<right]
    if not mids:return [dict(rows=[i,i,j],gain=0.,outer=UNIT.tolist(),inner=UNIT.tolist())]
    middle=(ts[right]+ts[left])/2
    dist=min(abs(ts[vertices[v][0]]-middle) for v in mids)
    mids=[v for v in mids if abs(ts[vertices[v][0]]-middle)<=dist+2.e-13]
    options=[];seen=set()
    for m in mids:
        for mt,jt,mr,jr in posed(white,jets,i,m,j,ix,sample):
            for gain in (0.,.5,1.,1.5,-.5):
                key=tuple(jt) if gain==0 else (m,*mt,*jt,gain)
                if key in seen:continue
                seen.add(key)
                curve=gram.Curve(white[i][sample],white[m][sample]@mr,white[j][sample]@jr,gain)
                floor=skey(curve,(0.,.25,.5,.75,1.))
                options.append((floor,len(options),dict(rows=[i,m,j],gain=gain,outer=jt.tolist(),inner=mt.tolist())))
    options.sort(key=lambda x:x[:2])
    return [x[2] for x in options[:3]]


def curve_for(choice,data):
    i,m,j=choice['rows'];mr=Rotation.from_quat(choice['inner']).as_matrix();jr=Rotation.from_quat(choice['outer']).as_matrix()
    curve=gram.Curve(data[i],data[m]@mr,data[j]@jr,choice['gain'])
    if 'world_ticks' in choice:curve.bend=curve.bend+4*data.correction(choice['world_ticks'])
    return curve


def assemble(seq,data,div):
    ranges=[];values=[]
    for c in seq:
        a,b=gram.windows(curve_for(c,data),div);ranges.extend(a);values.extend(b[:-1])
    values.append(b[-1])
    return np.asarray(ranges),np.asarray(values)


def contact_values(seq,data,div,r,fun):
    values=[]
    for c in seq:
        curve=curve_for(c,data)
        for k in range(2*div):values.append(sections.geometry(curve.at(k/(2*div)),r,fun))
    values.append(sections.geometry(curve.at(1.),r,fun))
    return np.asarray(values)


def main():
    ctx.prec=180
    record,ts,g,ref,q,qg,qh,gi,hi,L,jets,vertices,groups,hshape,endpoint_nets=setup()
    out=Path('world');out.mkdir(exist_ok=True)
    source=record['source'];target=record['target']
    baseline=record['baseline']
    if record['selected']:baseline=min(baseline,max(record['peak_interval'][0],0.))
    free=record.get('free_world_scale_graph',{})
    if free.get('selected'):
        baseline=min(baseline,max(max(e['sampled_sides']) for e in free['relative_poses_and_clock_denominators']))
    ix=np.arange(len(q));white=[L@A[ix,1:3] for A in jets]
    geometry=[A[gi] for A in jets];harmonic=[A[hi,1:3] for A in jets]
    groups=np.asarray([list(a) for a in groups],dtype=object)
    sample=np.unique(np.r_[np.arange(0,len(q),max(1,len(q)//191)),
        [np.argmax(np.linalg.eigvalsh(A@A.swapaxes(1,2))[:,1]) for A in white],
        [np.argmin(np.linalg.eigvalsh(A@A.swapaxes(1,2))[:,0]) for A in white]])
    sparse=[A[sample] for A in white]
    endpoints=[];late={}
    for i in groups[0]:
        for j in groups[-1]:
            epi=record['endpoint_pairs'][str((vertices[i][1],vertices[j][1]))]
            if not epi['valid']:continue
            pr=record['endpoint_proofs'][str((i,j))]
            terminal=Terminal(endpoint_nets[vertices[i][1]][0][0],endpoint_nets[vertices[j][1]][0][-1],pr,g)
            window=terminal.interval();late[i,j]=(terminal,window)
            lower,upper=gram.spectrum(gram.symprod(white[j],white[j]))
            enderr=max(max(sections.extremes(white[i])),1-lower/window[0],upper/window[1]-1,
                       (upper-lower)/(upper+lower))
            endpoints.append((enderr,i,j,epi))
    endpoints.sort(key=lambda x:x[:3])
    S=dict(source=source,target=target,baseline=baseline,selected=None,rounds=[],screened=0,
        material_sites=len(q),geometric_sites=len(qg),harmonic_grid=hshape,time_bound='Bernstein on evaluated binary material jets, numerical extrema; complete smooth space and strict arithmetic separate',
        previous_curve_artifact=ZIP,endpoint_floors_and_scale_windows=[
            [i,j,float(e),*map(float,late[i,j][1])] for e,i,j,ep in endpoints])
    saved={}
    def save():
        sections.fit.report(out,OUT,S)
        np.savez_compressed(out/PAR,**saved)
    save()
    cache={};final=[];missed=[];times=np.asarray([ts[vertices[a[0]][0]] for a in groups])
    for endfloor,first,last,ep in endpoints[:9]:
        if endfloor>=baseline-1.e-8:continue
        terminal,window=late[first,last]
        for count in (4,8,16):
            nodes=np.unique([int(np.argmin(abs(times-t))) for t in np.linspace(0.,1.,count+1)])
            path=[first,*[int(groups[k][0]) for k in nodes[1:-1]],last]
            bank=[]
            for i,j in zip(path[:-1],path[1:]):
                if (i,j) not in cache:cache[i,j]=edge_choices(vertices,groups,white,jets,i,j,ix,sample,ts)
                bank.append(cache[i,j])
            for rank in (0,1,2):
                seq=[a[min(rank,len(a)-1)] for a in bank]
                A,B=assemble(seq,sparse,2)
                test=gram.reach_scales(A,None,baseline-1.e-8,terminal=window)
                S['screened']+=1
                if test is None:
                    m,M=B.T
                    floor=2. if m.min()<=0 else max(0.,float(np.max((M-m)/(M+m))))
                    missed.append((floor+1.e-5,count,seq,ep))
                    continue
                est=gram.optimize(A,B,baseline,terminal=window)
                key=est.get('all_time_site_upper',baseline)
                final.append((key,len(final),seq,ep))
    S['screen_feasible']=len(final);save()
    final.sort(key=lambda x:x[:2]);missed.sort(key=lambda x:x[:2])
    candidates=[(cost,k,seq,ep) for k,(cost,_,seq,ep) in enumerate(final[:4])]
    sources=final[:2] if final else missed[:2]
    work=physical.Field([w[sample] for w in white],q[sample],'white',L[sample])
    white=physical.Field(white,q,'white',L)
    geometry=physical.Field(geometry,qg,'geometry')
    harmonic=physical.Field(harmonic,qh,'tangent')
    geo_rows=np.arange(0,len(qg),max(1,len(qg)//701))
    train_geo=physical.Field([g[geo_rows] for g in geometry.rows],qg[geo_rows],'geometry')
    Hstar=ref.period(hshape)
    S['physical_proposals']=[]
    for sid,(_,_,seq,ep) in enumerate(sources):
        r=float(np.nextafter(float((arb(ep['diameter'])/10).upper()),np.inf))
        priorities=[(skey(curve_for(c,work),(.25,.5,.75)),k) for k,c in enumerate(seq)]
        hot=[k for _,k in sorted(priorities,reverse=True)[:4]]
        moves={};trace={}
        for k in hot:
            c=seq[k]
            result=physical.propose(curve_for(c,work),curve_for(c,train_geo),curve_for(c,harmonic),
                work,train_geo,harmonic,hshape,Hstar,r,g['fun'],.20)
            if result is not None:moves[k],trace[str(k)]=result
        S['physical_proposals'].append(dict(seed=sid,arcs=seq,loaded=trace));save()
        for scale_index,damping in enumerate((1.,.375,.125)):
            if not moves:break
            row=[dict(c) for c in seq]
            for k,V in moves.items():row[k]['world_ticks']=np.rint(damping*V).astype(np.int64).tolist()
            A,B=assemble(row,work,4)
            lo,hi=B.T
            score=2. if lo.min()<=0 else float(np.max((hi-lo)/(hi+lo)))
            candidates.append((score,100+3*sid+scale_index,row,ep))
    direct=sorted((v for v in candidates if v[1]<100),key=lambda x:x[:2])[:3]
    changed=sorted((v for v in candidates if v[1]>=100),key=lambda x:x[:2])[:4]
    for _,idx,seq,ep in direct+changed:
        terminal,window=late[seq[0]['rows'][0],seq[-1]['rows'][-1]]
        r=float(np.nextafter(float((arb(ep['diameter'])/10).upper()),np.inf))
        div=8;A,B=assemble(seq,white,div)
        initial=gram.optimize(A,B,baseline,terminal=window)
        row=dict(trial=idx,arcs=seq,metric_only=initial,endpoint=ep);S['rounds'].append(row);save()
        if initial.get('all_time_site_upper',1.)>=baseline-1.e-8:continue
        contacts=contact_values(seq,geometry,div,r,g['fun'])
        trace=gram.optimize(A,B,baseline,contacts,window)
        row['with_geometry']=trace;save()
        if trace.get('all_time_site_upper',1.)>=baseline-1.e-8 or max(trace.get('finite_geometry',[2.]))>=1:continue
        # Retest the very same rounded clock on twice as many cells.
        fine=2*div
        A,B=assemble(seq,white,fine);c=contact_values(seq,geometry,fine,r,g['fun'])
        den=np.asarray(trace['q_ticks'],dtype=float)/trace['denominator']
        nodes=np.interp(np.linspace(0,1,len(A)+1),np.linspace(0,1,len(den)),den)
        elevated=(nodes[:-1,None]*(4.-np.arange(5))+nodes[1:,None]*np.arange(5))/4
        measured=np.interp(np.linspace(0,1,len(B)),np.linspace(0,1,len(den)),den)
        actual=max(1.-float(np.min(A[:,:,0]/elevated)),float(np.max(A[:,:,1]/elevated))-1.)
        sides=[1.-float(np.min(B[:,0]/measured)),float(np.max(B[:,1]/measured))-1.]
        geom=np.max(c*np.sqrt(measured[:,None]),axis=0)
        row.update(independent_upper=actual,independent_sides=sides,independent_geometry=geom.tolist())
        if actual>=baseline-1.e-8 or max(geom)>=1.:save();continue
        Hstar=ref.period(hshape);errors=[];areas=[]
        for e,choice in enumerate(seq):
            curve=curve_for(choice,harmonic)
            for k in range(2*fine+1):
                if e and k==0:continue
                t=k/(2*fine);tang=curve.at(t)/np.sqrt(measured[2*fine*e+k])
                P=Periods(tang.reshape(*hshape,2,3))
                errors.append(float(sections.fit.distances(P.H[None],Hstar)[0]))
                areas.append(float(P.density.mean()))
        k=(arb(trace['denominator'])/int(trace['q_ticks'][-1])).sqrt()
        marks,img=terminal.price(k,k)
        if not min(marks)>arb(3)/10 or not img>0:
            row['terminal_witness_unresolved']=True;save();continue
        row.update(terminal_similarity=str(k),signed_ratios=list(map(str,marks)),image_lower=str(img),
            marked_H_peak=max(errors),area_window=[min(areas)/areas[0],max(areas)/areas[0]])
        S['selected']=idx;S['metric_upper']=actual;S['endpoint']=ep;baseline=actual
        saved.update(rows=np.asarray([c['rows'] for c in seq],int),outer=np.asarray([c['outer'] for c in seq],np.int64),
            inner=np.asarray([c['inner'] for c in seq],np.int64),gain=np.asarray([c['gain'] for c in seq]),
            q_ticks=np.asarray(trace['q_ticks'],np.int64),divisions=div,denominator=trace['denominator'],
            world_ticks=np.asarray([c.get('world_ticks',np.zeros((len(physical.WAVES)*2,3),np.int64)) for c in seq],np.int64),
            wave_numbers=physical.WAVES,physical_denominator=physical.CDEN,source=source,target=target)
        save()
    S['finished']=True;save()
    print('joint curved physical sections with common node scales',
        {k:S.get(k) for k in ('source','target','baseline','screened','screen_feasible','selected','metric_upper')},flush=True)


if __name__=='__main__':
    main()
