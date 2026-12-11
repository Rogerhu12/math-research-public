"""Use previously untested continuous physical gain paths on a returned spatial torus field."""
import numpy as np
from flint import arb
import saved_signed_planar_gain_response as physical
import variable_world_gain_path as vp
from selected_whole_signed_planar_field_before_its_variable_clock import ID,ZIP,REPORT

one,old,win=physical.one,physical.old,physical.win
DEN,GAIN=physical.DEN,physical.GAIN
OUT='a_new_continuous_gain_clock_for_the_actual_planar_torus_world.json'
PAR='a_registered_torus_with_the_new_time_dependent_planar_gain.npz'


def solve(d):
    prev,ico,inherited,fulljets,motion,data,memo,frames,fields,clock=physical.reopen(d,ID,ZIP)
    static=d.read(REPORT)
    if not static['finished'] or static['source']!=prev['source'] or static['held']!=memo['held']:
        raise ArithmeticError('different returned signed-gain physical world')
    idx=static['selected'];oldtick=0
    if idx is not None:
        pr=static['trials'][idx];oldtick=int(pr['gain_numerator']);chosen=int(pr['frame'])
    elif len(frames)==1:chosen=int(frames[0])
    else:chosen=min(static['frames'],key=lambda a:min(max(b[1]) for b in a['chosen']))['frame']
    ci=np.where(frames==chosen)[0]
    if len(ci)!=1:raise ArithmeticError('lost actual planar coefficient field')
    co=fields[ci[0]];axis=old.FRAMES[chosen][0]/old.FRAMES[chosen][1];n,m=len(d.times),len(d.q)
    if idx is not None:
        with np.load(d.previous/physical.PAR) as z:
            if (int(z['frame'])!=chosen or int(z['denominator'])!=DEN*GAIN or not np.array_equal(z['clock'],clock)
                or not np.array_equal(z['controls'],co*oldtick) or z['target'].item()!=memo['held']):
                raise ArithmeticError('different retained scalar-gain field')
    if d.times[0]!=0 or d.times[-1]!=1:raise ArithmeticError('time grid does not contain the true endpoints')
    P=np.memmap('time-dependent-planar-response.bin',mode='w+',shape=(n,m,6),dtype='f8')
    for j,t in enumerate(d.times):
        T=d.tang[j];D=win.perturb_tangent(d.pos[j],T,axis,ico(t,co,clock)/DEN)
        P[j]=win.gram_polynomials(T,D)
    def gain(tt,ks):return np.interp(float(tt),d.times,ks)/GAIN
    oldpath=np.full(n,oldtick,dtype=np.int64);source_sides,_=vp.evaluate(P,oldpath/GAIN)
    selected=static['baseline'] if idx is None else pr['held']
    if np.max(abs(source_sides-selected))>3e-7:raise ArithmeticError(('different fixed-gain field',source_sides,selected))
    wticks=[];sources=[];records=[]
    S=dict(finished=False,selected=None,frame=chosen,source=ID,reference=d.view['reference_sha'],
           earlier_constant_numerator=oldtick,original_grid=list(P.shape[:2]),source_sides=source_sides.tolist(),directions=records,trials=[])
    def save():
        d.fit.report(d.output,OUT,S)
        if wticks:np.savez_compressed(d.output/'all_graph_selected_integer_gain_paths_on_the_actual_planar_world.npz',
                                        gains=np.stack(wticks),times=d.times,denominator=GAIN)
    for aa,bb,lip in ((oldtick,oldtick,4.),(oldtick,oldtick,64.),(0,0,24.),(oldtick,GAIN//4,12.),(oldtick,-GAIN//4,12.)):
        if (aa,bb) in sources and aa==bb and lip==24:continue
        sources.append((aa,bb));C=co[[0,-1]]*np.array([aa,bb],np.int64)[:,None]
        proof=motion(C,chosen,DEN*GAIN);rec=dict(start=aa,end=bb,lip=lip,ends=proof);records.append(rec);save()
        if not proof['valid']:continue
        z,report=vp.solve(P,d.times,oldtick/GAIN,aa/GAIN,bb/GAIN,lip);rec['exchange']=report;save()
        if z is None:continue
        k=np.rint(z*GAIN).astype(np.int64);k[0]=aa;k[-1]=bb
        for div in (1,2,4,8):
            v=oldtick+np.rint((k-oldtick)/div).astype(np.int64)
            if any(np.array_equal(v,w) for w in wticks):continue
            e,_=vp.evaluate(P,v/GAIN)
            if max(e)>=max(source_sides)-2e-8:continue
            wticks.append(v);S['trials'].append(dict(work=e.tolist(),source=len(records)-1,divisor=div));save()
    if wticks:
        q=d.q;W=np.linalg.inv(np.linalg.cholesky(d.view['held_reference_tensor']))
        extra=np.unique(np.r_[(np.arange(139)+.163)/139,(d.times[2::11]+d.times[1::11][:len(d.times[2::11])])/2])
        allp=[oldpath]+wticks;score=np.array([source_sides.tolist()]+[v['work'] for v in S['trials']])
        for j,t in enumerate(extra):
            env,_,_,_=d.model.state(t);q0,J,_=d.model.material(q,t,env)
            F,scale=d.field(t,one.reg.Basis(q0,*one.reg.SH,2));X,T=inherited(t,F[:,0],W@(scale*(J@F[:,1:3])))
            DP=win.gram_polynomials(T,win.perturb_tangent(X,T,axis,ico(t,co,clock)/DEN))
            for i,v in enumerate(allp):score[i]=np.maximum(score[i],win.spectrum(DP,gain(t,v)).max(0))
        best=max(score[0]);S['independent_comparison']=score[0].tolist();S['independent_times']=len(extra);save()
        geo=np.unique(np.r_[d.geoT,(np.arange(97)+.317)/97])
        for k in np.argsort(np.max(score[1:],axis=1)):
            row=S['trials'][k];kk=wticks[k];e=score[k+1];row['independent']=e.tolist();save()
            if max(e)>=best-1e-8:continue
            proof=motion(co[[0,-1]]*kk[[0,-1],None],chosen,DEN*GAIN);row['marks']=proof
            if not proof['valid']:continue
            rad=np.nextafter(float((arb(proof['diameter_upper'])/10).upper()),np.inf);geo_score=np.zeros(3)
            for j,t in enumerate(geo):
                F,sc=fulljets(t,d.gb);coef=gain(t,kk)*ico(t,co,clock)/DEN
                Y=win.jets(F,axis,coef);geo_score=np.maximum(geo_score,d.area.contact_price(sc*Y,rad))
                if max(geo_score)>=1:break
            row.update(geometry=geo_score.tolist(),geometry_times=j+1);save()
            if max(geo_score)>=1:continue
            periods=[]
            for i,(t,X,T,_,_,_) in enumerate(data):
                C=gain(t,kk)*co[i]/DEN;U=T+win.perturb_tangent(X,T,axis,C)
                periods.append(d.parent.parent.coordinates(d.parent.aff.Periods(U).H))
            row['period_ranges']=np.ptp(periods,axis=0).tolist();S['selected']=int(k);save()
            np.savez_compressed(d.output/PAR,source=ID,frame=chosen,coefficient_bank=co,bank_clock=clock,bank_denominator=DEN,
                                gain_ticks=kk,gain_clock=d.times,gain_denominator=GAIN,target=memo['held'])
            break
    S['finished']=True;save();print('continuous gain clock on the returned planar physical torus',S['source_sides'],S.get('independent_comparison'),
          [z.get('exchange',[])[-1:] for z in records],S['selected'],S['trials'][S['selected']] if S['selected'] is not None else None,flush=True)

if __name__=='__main__':
    one.ID,one.ZIP=ID,ZIP
    one.main(joint=solve,only_inputs=True)
