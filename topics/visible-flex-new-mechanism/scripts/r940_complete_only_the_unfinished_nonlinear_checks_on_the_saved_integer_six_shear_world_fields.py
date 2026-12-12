"""Complete the nonlinear physical tests of the integer fields saved before the former job timeout."""
from pathlib import Path
import json
import shutil
import numpy as np
from flint import arb
import continue_the_attained_triplet_of_volume_preserving_world_shears as original
from maintained_triangular_shear_host import physical,three,one,win,ID,ZIP,GAIN_REPORT,DEN

OUT,PAR=original.OUT,original.PAR
BANK='computed_three_axis_spatial_world_fields.npz'
CANCELLED=48877923601
ARCHIVE='5356d46106cb023c7ded4caca21ec2cd59ee8a76fe84fc35d71be9d04eeb08ff'

def finish(d, checkpoint, saved, continuation):
    source,archive=(ID,ZIP) if continuation is None else (continuation.ID,continuation.ZIP)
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
        frs=[(np.array(a,dtype=np.int64),int(k)) for a,k in checkpoint['axes']]
        axes=[a/k for a,k in frs]
    extra_knots=[] if stage is None else np.r_[stage.knots,d.model.ts[[4,41,109,153,192,237,311,326]]]
    kn=np.unique(np.r_[d.knots,extra_knots,d.model.ts[[3,80,125,164,210,279,300,322,329,331]]]);zero=np.zeros((len(kn),3,three.op.DIM),np.int64)
    ep=lambda c:three.directed_endpoint(d,cap,marks,ends,frs,c,DEN)
    inc=ep(zero)
    if not inc['valid']:raise ArithmeticError('combined old true macros')
    radius=lambda v:np.nextafter(float((arb(v['D'])/10).upper()),np.inf)
    r=radius(inc);data2={}
    for t,X,T,P,F,s in data:
        X,T=fixed(t,X,T);F=afterjet(t,F)
        data2[float(t)]=(X,T,F,s)
    q=d.q;tt=d.times;spec=[]
    for j,t in enumerate(tt):
        e=np.linalg.eigvalsh(d.tang[j]@d.tang[j].swapaxes(1,2));spec.append([1-e[:,0].min(),e[:,1].max()-1])
    spec=np.array(spec);baseline=spec.max(0)
    if stage is None:
        if np.max(abs(baseline-row['held']))>3e-7:raise ArithmeticError(('different physical frame-16 tensor',baseline,row['held']))
    elif np.any(baseline>stage.sides+3e-7):raise ArithmeticError(('different three-shear field',baseline,stage.sides))
    if (checkpoint['parent']!=source or checkpoint['reference']!=d.view['reference_sha']
            or checkpoint['gain']!=ct or checkpoint['frame']!=int(frame)
            or not np.array_equal(kn,checkpoint['knots']) or np.max(abs(baseline-checkpoint['baseline']))>4e-8):
        raise ArithmeticError('different attained physical world, clocks, reference tensor or checkpoint')
    with np.load(saved,allow_pickle=False) as z:
        fields=z['fields'].copy()
        programs=z['programs'].copy()
        if int(z['denominator'])!=DEN or not np.array_equal(z['knots'],kn) or fields.shape[1:]!=zero.shape:
            raise ArithmeticError('different integer physical field dimensions')
    proposals=list(zip(programs.astype(int).tolist(),fields))
    if not proposals:raise ValueError('empty saved bank')
    S=dict(checkpoint)
    S.update(finished=False,selected=None,trials=[],checkpoint_run=CANCELLED,checkpoint_sha256=ARCHIVE,
             reused_programs=programs.tolist(),retained_field_count=len(fields))
    save=lambda:d.fit.report(d.output,OUT,S)
    save()
    cand=[zero];bounds=[inc];keys=[None]
    for j,f in proposals:
        for factor in (1,2,4,8,16):
            a=np.rint(f/factor).astype(np.int64)
            if any(np.array_equal(a,x) for x in cand):continue
            m=ep(a);S['trials'].append(dict(program=j,divisor=factor,endpoint=m))
            if m['valid']:cand.append(a);bounds.append(m);keys.append(len(S['trials'])-1)
    cf=[z/DEN for z in cand];rr=[radius(m) for m in bounds];scores=np.zeros((len(cf),2))
    extra=np.unique(np.r_[(np.arange(143)+.237)/143,(tt[3::13]+tt[2::13][:len(tt[3::13])])/2])
    WW=np.linalg.inv(np.linalg.cholesky(d.view['held_reference_tensor']));live=set(range(len(cf)));best=max(baseline)
    def price(j,t,X,T,prune):
        for k in list(live):
            if k==0:V=T
            else:_,V=three.move(X,T,axes,ico(t,cf[k],kn))
            lam=np.linalg.eigvalsh(V@V.swapaxes(1,2));score=np.array([1-lam[:,0].min(),lam[:,1].max()-1])
            scores[k]=np.maximum(scores[k],score)
            if k and prune and max(scores[k])>=best-1e-9:live.remove(k)
    previous_trials=checkpoint.get('trials',[])
    reuse_spectrum=('independent_baseline' in checkpoint and len(previous_trials)==len(S['trials'])
            and all(isinstance(previous_trials[keys[k]].get('all_spectral_sites'),bool) for k in range(1,len(cf))))
    if reuse_spectrum:
        if checkpoint['grid']!=[len(tt),len(extra),len(q)]:raise ArithmeticError('different complete price grid')
        scores[0]=checkpoint['independent_baseline'];best=max(scores[0])
        S['independent_baseline']=scores[0].tolist();S['grid']=checkpoint['grid']
        for k in range(1,len(cf)):
            old=previous_trials[keys[k]];cur=S['trials'][keys[k]]
            if (old['program'],old['divisor'])!=(cur['program'],cur['divisor']):raise ValueError('different trial index')
            scores[k]=old['sides'];cur.update(sides=old['sides'],all_spectral_sites=old['all_spectral_sites'])
            if not old['all_spectral_sites']:live.remove(k)
        S['reused_complete_spectrum']=True;save()
    else:
        for j,t in enumerate(extra):
            env=d.model.state(t)[0];q0,J,_=d.model.material(q,t,env)
            F,s=d.field(t,one.reg.Basis(q0,*one.reg.SH,2));X,T=inherited(t,F[:,0],WW@(s*(J@F[:,1:3])));X,T=fixed(t,X,T)
            price(j,t,X,T,False)
        best=max(best,max(scores[0]));idx=np.argpartition(spec.max(1),-min(30,len(tt)))[-min(30,len(tt)):]
        for j in np.r_[idx,np.setdiff1d(np.arange(len(tt)),idx)]:
            price(j,tt[j],d.pos[j],d.tang[j],True)
        if stage is not None and np.max(abs(scores[0]-stage.sides))>5e-7:raise ArithmeticError(('independent all-time saved coefficient check',scores[0],stage.sides))
        S.update(independent_baseline=scores[0].tolist(),grid=[len(tt),len(extra),len(q)])
        for k in range(1,len(cf)):S['trials'][keys[k]].update(sides=scores[k].tolist(),all_spectral_sites=k in live)
        save()
    gt=np.unique(np.r_[d.geoT,(np.arange(151)+.375)/151]);gc=np.zeros((len(cf),3))
    reuse_geom=(reuse_spectrum and 'independent_geometry' in checkpoint and all('all_geometry' in previous_trials[keys[k]] for k in range(1,len(cf))))
    if reuse_geom:
        oldg=checkpoint['independent_geometry']
        if oldg[:2]!=[len(gt),len(d.gb.x)]:raise ValueError('different geometry packet')
        gc[0]=oldg[2]
        for k in range(1,len(cf)):
            gc[k]=previous_trials[keys[k]]['geometry']
            if not previous_trials[keys[k]]['all_geometry']:live.discard(k)
        S['reused_complete_geometry']=True
    else:
        for j,t in enumerate(gt):
            F,s=jet(t,d.gb)
            for k in list(live):
                Y=F if k==0 else three.jets(F,axes,ico(t,cf[k],kn))
                gc[k]=np.maximum(gc[k],d.area.contact_price(s*Y,rr[k]))
                if k and max(gc[k])>=1:live.remove(k)
            if not (j+1)%50:
                S['new_geometry_progress']=[j+1,len(gt),sorted(live),gc.tolist()];save()
    S['independent_geometry']=[len(gt),len(d.gb.x),gc[0].tolist()];save()
    for k in range(1,len(cf)):S['trials'][keys[k]].update(geometry=gc[k].tolist(),all_geometry=k in live)
    for k in sorted(live,key=lambda i:max(scores[i]),reverse=True):
        hh=[]
        for t,(X,T,F,s) in data2.items():
            x,U=three.move(X,T,axes,ico(t,cf[k],kn));hh.append(three.actual_laws(x,U,axes,False))
        R=np.ptp(hh,axis=0).tolist()
        if not k:S['baseline_intrinsic_ranges']=R;continue
        S['trials'][keys[k]]['intrinsic_ranges']=R
        if max(scores[k])<best-1e-9:
            S['selected']=keys[k];best=max(scores[k])
            np.savez_compressed(d.output/PAR,weights=cand[k],knots=kn,denominator=DEN,axes=np.array([f[0] for f in frs]),
                axis_denominators=[f[1] for f in frs],parent_gain=ct,parent_frame=frame,world=source,target=d.view['reference_sha'])
        save()
    S['finished']=True;save()
    print('three composed physical shears on the attained registered torus',S['grid'],S['independent_baseline'],S['independent_geometry'],S['selected'],
          None if S['selected'] is None else S['trials'][S['selected']],'baseline laws',S.get('baseline_intrinsic_ranges'),flush=True)
def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    reports=p/'recover_six_shear_checkpoint.json'
    if not reports.is_file():reports=p/OUT
    saved=p/'recover_integer_six_shear_bank.npz'
    if not saved.is_file():saved=p/BANK
    rec=json.loads(reports.read_text()) if reports.is_file() else {}
    if rec and rec.get('parent')!=original.ID:raise ValueError('unexpected parent identity in checkpoint')
    summary=dict(parent=original.ID,checkpoint_run=CANCELLED,checkpoint_sha256=ARCHIVE,
                 files=[x.name for x in p.iterdir() if 'shear' in x.name],keys=list(rec),
                 programs=len(rec.get('programs',[])),trials=len(rec.get('trials',[])),stored_integer_bank=saved.is_file())
    print('actual contents of cancelled straight-shear checkpoint',json.dumps(summary),flush=True)
    if rec.get('finished'):
        if rec['selected'] is not None:shutil.copyfile(p/PAR,out/PAR)
        (out/OUT).write_text(json.dumps(rec));return
    if not saved.is_file() or 'knots' not in rec:
        summary.update(finished=True,selected=None,status='no recoverable additional field; the genuine three-shear parent is retained')
        (out/OUT).write_text(json.dumps(summary))
        print(summary['status'],flush=True);return
    one.ID,one.ZIP=original.ID,original.ZIP
    one.main(joint=lambda d:finish(d,rec,saved,original),only_inputs=True)

if __name__=='__main__':main()
