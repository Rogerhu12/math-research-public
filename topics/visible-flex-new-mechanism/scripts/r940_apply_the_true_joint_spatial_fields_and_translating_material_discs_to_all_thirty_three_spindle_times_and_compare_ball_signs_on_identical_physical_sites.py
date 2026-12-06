"""Apply a genuine joint thirty-three-time shape and material direction, including same-physical-point comparison of both signed ball gates."""
from fractions import Fraction as Q
from pathlib import Path
import json
import sys
import time
import numpy as np
from scipy.spatial import cKDTree
import r940_form_the_complete_thirty_three_time_common_metric_cones_with_both_translating_material_discs_and_true_physical_fields_at_dual_active_times as model
import r940_transfer_the_actual_exterior_calibrated_middle_shape_repair_to_every_time_of_the_registered_spindle_and_update_the_thirty_three_time_common_metric as earlier

joined=model.joined;middle=model.middle;fit=model.fit;rep=model.rep
read=joined.read;core=joined.core


def labeling(record,alpha):
    fs=[]
    for p,e,v,r,d in zip(record['centers'],record['axes'],record['directions'],record['radii'],record['degree'],strict=True):
        if Q(float(p[0]))-Q(float(r))<=Q(12,1000) or Q(float(p[0]))+Q(float(r))>=Q(988,1000):raise ArithmeticError('A material disc crosses a fixed collar')
        fs.append((model.Translation if d==0 else rep.Label)(p,e,v,r))
    co=alpha*record['coeff'];grid=record['time_controls']
    neighbors=model.joint.overlap([f.center for f in fs],[f.r for f in fs])
    bound=max(sum((abs(Q(float(v[i]))) for i in ix),Q()) for ix in neighbors for v in co)
    if bound>=Q(1,2):raise ArithmeticError('Unbounded finite material registration')
    return fs,co,grid,bound


def physical(path,alpha=1.):
    d=read(path);fs=[model.tm.Field(p,e,v,r,int(k)) for p,e,v,r,k in zip(d['center'],d['axis'],d['direction'],d['radius'],d['degree'],strict=True)]
    c=alpha*d['co'];return fs,c


def guard(parent,t,fields):
    H=parent.hard(t);cap,fill=parent.clearance(H[:2],1.49,.723,192,29)
    C=np.array([f.center for f in fields]);r=np.array([f.r for f in fields]);a=cKDTree(cap).query(C)[0]-fill;b=cKDTree(H[0]).query(C)[0]
    q=np.clip((np.minimum(a,b)-r-.0001)/.0005,0,1)
    return q*q*q*(10+q*(-15+6*q))


def temporal_window(t,ts,j):
    if t==ts[j]:return 1.
    if j>0 and ts[j-1]<t<ts[j]:a=(t-ts[j-1])/(ts[j]-ts[j-1])
    elif j<len(ts)-1 and ts[j]<t<ts[j+1]:a=(ts[j+1]-t)/(ts[j+1]-ts[j])
    else:return 0.
    return float(a*a*a*(10+a*(-15+6*a)))


def load_worlds(src):
    states=[];gt=[];refs=[]
    for k in (0,1):
        g=read(src/f'thirty-three-time-common-tensors-after-exposed-middle-spindle-repair-{k}.npz');gt.append(g)
        row=[read(src/model.source_name(j,k,True)) for j in range(33)]
        for j,d in enumerate(row):
            if not np.array_equal(d['x'],g['x']) or np.max(abs(d['G']-g['all_material_tensors'][:,j])/(1+abs(d['G'])))>3.e-10:
                raise ArithmeticError('The positive-time material baseline changed')
        states.append(row);refs.append(row[0])
    return states,gt,refs


class Movie:
    def __init__(self,parent,material,groups,ts):
        self.parent=parent;self.ts=parent.ts;self.initial=parent.initial;self.clearance=parent.clearance
        self.fields,self.co,self.grid,self.bound=labeling(material,1.)
        self.groups=groups;self.physical_times=ts;self.cache=None
    def hard(self,t):return self.parent.hard(t)
    def active(self,t):
        if self.cache is not None and self.cache[0]==t:return self.cache[1]
        out=[]
        for j,(fs,c) in self.groups.items():
            w=temporal_window(t,self.physical_times,j)
            if w:
                g=guard(self.parent,t,fs);out.append((fs,w*g*c,g))
        self.cache=t,out
        return out
    def eval(self,t,x,u,second=True):
        P,J,H=joined.changed.parameter_jet(t,x,u,self.fields,self.co,self.grid)
        F=self.parent.eval(t,P[:,0],P[:,1]%(2*np.pi),True)
        W=joined.changed.compose_values(core.pack(F),J,H);n=F['N']
        for fs,c,_ in self.active(t):W,n=model.tm.apply(W,n,fs,c)
        a,_,_=core.area.forms(W,n);F.update(a,frame=a['T'],I=a['G'])
        if not second:F.pop('acc',None)
        return F


def valid_geometry(worlds,refs,hard,fs,co):
    old=[middle.outward(d)[0] for d in worlds]
    trial=[fit.moved(d,fs,co) for d in old]
    B,a,k=joined.phys.measures(old,refs,hard,1.)
    C,z,h=joined.phys.measures(trial,refs,hard,1.)
    # Curvature and the two exterior-oriented tests compare identical physical labels, including all old material grids.
    feasible=bool(h<=max(k,1/fit.RAD)+.00018 and np.all(C[:,0]<=np.maximum(B[:,0],1/fit.RAD)+.00018)
                  and np.all(C[:,1]<=np.maximum(B[:,1],0)+2.e-7) and np.max(abs(z-a))<=1.15e-5)
    return feasible,dict(original_curvature=k,new_curvature=h,original_rolling=B.tolist(),new_rolling=C.tolist(),
                         original_areas=a.tolist(),new_areas=z.tolist())


def positional_check(movie,proof,times,out,layout,r=.354):
    from math import isqrt
    # Directed evaluation of the chord inequality on the binary coordinate table only.
    # A separate enclosure of the true spatial positions is necessary to transfer a positive result.
    def root(v,upper):
        n=1<<88;k=isqrt((v.numerator*n*n)//v.denominator)
        return Q(k+(int(k*k*v.denominator<v.numerator*n*n) if upper else 0),n)
    def ratio(p,n,eta):
        lo=max(Q(),root(p,False)-2*eta);hi=root(n,True)+2*eta;r0=Q(177,500)
        if not 0<hi<2*r0:return Q(-1)
        a=lo*lo*(1-hi*hi/(4*r0*r0))/(hi*hi);return (a-1)/(a+1)
    data=[];trials=[]
    for w in proof['witnesses'][:3]:
        if len(w['numerator'])!=1 or len(w['denominator'])!=1:continue
        up,down=w['numerator'][0],w['denominator'][0]
        if up['direction']!=down['direction']:continue
        axis=np.array(up['direction'],float);axis/=np.hypot(axis[0],axis[1]/(2*np.pi));steps=np.array([.001,.004,.012,.028,.048])
        scales=np.column_stack((-steps/2,steps/2)).ravel();x=w['x']+scales*axis[0];u=w['u']+scales*axis[1]
        if x.min()<=0 or x.max()>=1:continue
        world=[]
        for term in (up,down):
            t=float(times[int(term['time_index'])]);X=joined.changed.evaluated(movie,t,x,u)[0];world.append(X)
        for i,h in enumerate(steps):
            p,n=[sum((Q(float(b))-Q(float(a)))**2 for a,b in zip(X[2*i],X[2*i+1],strict=True)) for X in world]
            eps=ratio(p,n,Q());robust=ratio(p,n,Q(1,100000))
            data.append([x[2*i:2*i+2],u[2*i:2*i+2],*world[0][2*i:2*i+2],*world[1][2*i:2*i+2]])
            trials.append(dict(positive_time=int(up['time_index']),negative_time=int(down['time_index']),h=float(h),x=float(w['x']),u=float(w['u']),
                               chord_squared=[str(p),str(n)],conditional_binary_bound=str(eps),conditional_if_all_four_true_positions_within_1e_5=str(robust),
                               displayed_lower=float(eps),displayed_lower_with_allowance=float(robust)))
    if data:np.savez_compressed(out/f'finite-chords-at-the-measured-thirty-three-time-stresses-{layout}.npz',
                                material_pairs=np.array([[a[0],a[1]] for a in data]),worlds=np.array([a[2:] for a in data]))
    (out/f'conditional-finite-position-bounds-at-the-thirty-three-time-stresses-{layout}.json').write_text(json.dumps(trials))
    return max((a['displayed_lower'] for a in trials),default=None),max((a['displayed_lower_with_allowance'] for a in trials),default=None),len(trials)


def main(cfg,src,out):
    tic=time.perf_counter();events=[]
    def emit(ev,**kw):
        q=dict(event=ev,seconds=time.perf_counter()-tic,**kw);events.append(q)
        (out/'summary.json').write_text(json.dumps(events,allow_nan=False));print('REGISTERED_TRUE_JOINT_THIRTY_THREE_SPINDLE',json.dumps(q,allow_nan=False),flush=True)
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    parent=earlier.registered(pc,src);states,gs,refs=load_worlds(src);times=gs[0]['times']
    baseline=[float(g['actual_error'].max()) for g in gs]
    raw=read(src/'proposed-translating-and-linear-material-discs-on-thirty-three-spindle-times.npz')
    fitting=cfg['retained_joint_result'];groups={};hard={};chosen={}
    for item in fitting['physical']:
        j=item['index'];f,c=physical(src/f'proposed-physical-source-at-thirty-three-spindle-time-{j}.npz');groups[j]=(f,c)
        hard[j]=read(src/f'real-moving-hard-disks-at-thirty-three-spindle-time-{j}.npz')
        g=guard(parent,float(times[j]),f)
        if not np.all(g==1):raise ArithmeticError(('Actual active hard support gate disagrees with the fit',j,g.min()))
        d=[row[j] for row in states];chosen[j]=0.
        for alpha in (1.,.65,.35,.16,.068,.025):
            ok,detail=valid_geometry(d,refs,hard[j],f,alpha*c)
            emit('shape_only_precheck',j=j,alpha=alpha,accepted=ok,**detail)
            if ok:chosen[j]=alpha;break
    for trial_id,alpha in enumerate(cfg['material_trials']):
        fs,co,grid,bound=labeling(raw,alpha);moved=[];count=0
        for l,frames in enumerate(states):
            new=[frames[0]]
            for j in range(1,len(times)):
                v,n=joined.changed.pull(parent,float(times[j]),frames[j],fs,co,grid);count+=n;new.append(v)
                np.savez_compressed(out/f'translated-material-before-physical-spindle-{trial_id}-{j}-{l}.npz',**v)
            moved.append(new)
        used={};true_detail={}
        for j,(f,c) in groups.items():
            used[j]=0.
            if chosen[j]<=0:continue
            union=[s[j] for s in states]+[s[j] for s in moved]
            for scale in (1.,.60,.28,.10):
                ca=chosen[j]*scale;ok,detail=valid_geometry(union,refs,hard[j],f,ca*c)
                emit('both_materials_physical_comparison',trial=trial_id,j=j,physical_coefficient=ca,accepted=ok,**detail)
                if ok:used[j]=ca;true_detail[j]=detail;break
        tables=[];errs=[];applied=[]
        for l,frames in enumerate(moved):
            row=[fit.moved(v,groups[j][0],used[j]*groups[j][1]) if j in used and used[j] else v for j,v in enumerate(frames)];applied.append(row)
            A=np.stack([d['G'] for d in row],axis=1)
            g=dict(x=gs[l]['x'],u=gs[l]['u'],times=times,all_material_tensors=A,**joined.phys.spatial.reference.common_metric(A,cfg['mu']))
            tables.append(g);errs.append(float(g['actual_error'].max()))
        good=max(errs)<max(baseline)-.00003
        emit('actual_joint_trial',trial=trial_id,material_amplitude=alpha,material_source_points=count,physical_amplitude=used,
             global_material_D=float(bound),baseline=baseline,common_errors=errs,accepted=good)
        if not good:continue
        material=dict(raw,coeff=co);np.savez_compressed(out/'accepted-translating-material-and-spatial-spindle-family.npz',**material)
        keep={}
        for j,sc in used.items():
            if sc>0:
                f,c=groups[j];np.savez_compressed(out/f'accepted-complete-physical-joint-spindle-time-{j}.npz',**fit.field_data(f,sc*c))
                keep[j]=(f,sc*c)
        movie=Movie(parent,material,keep,times)
        for l,(g,row) in enumerate(zip(tables,applied,strict=True)):
            np.savez_compressed(out/f'accepted-thirty-three-time-joint-spindle-common-tensors-{l}.npz',**g)
            proof=joined.changed.dual.certificate(g,count=4)
            (out/f'exact-balanced-rays-after-joint-thirty-three-times-{l}.json').write_text(json.dumps(proof))
            for j in range(1,len(times)):
                if j in keep:np.savez_compressed(out/f'accepted-joint-physical-and-material-spindle-site-{j}-{l}.npz',**row[j])
            ids=np.unique(np.r_[np.argsort(g['actual_error'])[-14:],np.argsort(gs[l]['actual_error'])[-14:],np.linspace(0,len(g['x'])-1,17,dtype=int)])
            L=np.linalg.inv(np.linalg.cholesky(g['metric'][ids]));worst=0.
            for j in sorted(set([3,13,20,30,*keep])):
                if j>=32:continue
                t=float((times[j]+times[j+1])/2);d=joined.blocks(movie,t,g['x'][ids],g['u'][ids])
                ev=np.linalg.eigvalsh(L@d['G']@L.transpose(0,2,1));err=float(abs(ev-1).max());worst=max(worst,err)
                np.savez_compressed(out/f'genuinely-new-subinterval-of-the-joint-spindle-{j}-{l}.npz',time=t,**d)
            lb,robust,count=positional_check(movie,proof,times,out,l)
            emit('finite_certificate_and_new_times',layout=l,finite=[proof['best_finite_lower_display'],proof['upper_display']],new_between_time_error=worst,
                 conditional_chord_lower=lb,conditional_chord_lower_with_1e_5_positions=robust,chord_configurations=count)
        break


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
