"""Recover the two matched end curves, change their physical profiles and construct all complete surfaces at true height."""
import hashlib,json,sys,time
from pathlib import Path
from types import SimpleNamespace
import numpy as np
import r939_move_the_actual_two_mirror_curves_inside_a_physical_diameter_budget_while_preserving_both_registered_outer_arclength_equalities as arcs
import r939_fit_both_physical_principal_bend_signs_and_the_entire_radius_on_positive_normalized_horizontal_sections_with_two_realized_outer_mirrors as models

old=models.old;native=arcs.native;PER=2*np.pi

def hard_cloud(p,sh):
    a=sh[0][:,2]<=p.lo
    X=sh[0][a];N=sh[1][a];cap=p.raw.right
    z,u=np.meshgrid(np.linspace(p.hi,cap.H-.00015,29),PER*np.arange(235)/235,indexing='ij');z=z.ravel();u=u.ravel()
    F=old.direct.actual(p.right.section(z,u),z,u,0.)
    return SimpleNamespace(hardX=np.vstack((X,F['X'],[0.,0.,cap.H])),hardN=np.vstack((N,F['N'],[0.,0.,1.])))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());src=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    op=cfg['outer'];prior=cfg['bounded_slopes'];clock=time.perf_counter();book=dict(rows=[])
    def emit(k,row):
        book['rows'].append(dict(kind=k,**row))
        (out/'summary.tmp').write_text(json.dumps(book,default=old.compare.old.convert,allow_nan=False))
        (out/'summary.tmp').replace(out/'summary.json');print('REAL_OUTER_MERIDIANS',k,json.dumps(row,default=old.compare.old.convert,allow_nan=False),flush=True)
    pairs=[];seeds=[];cloud=[];targets=[];bases=[];arc=[];vc={};start=[]
    for i,item in enumerate(cfg['hard_inputs']):
        with np.load(src/item['name']) as f:
            shoulder=native.Shoulder(f);sh=(f['hardX'],f['hardN'])
        with np.load(src/f'new-actual-mirrors-{i}.npz') as f:
            cap=f['cap'];cut=float(f['lower_material']);base=native.Pair(shoulder,i/4,cap,cut,op['r'])
            seed=arcs.Seed(f,base);target=f['original_target'].copy()
        p=arcs.Pair(base,op);pairs.append(p);seeds.append(seed);targets.append(target)
        cloud.append(hard_cloud(p,sh))
        aop=dict(op,R=(1-p.t)*op['r0']+p.t*op['r1']);m=p.for_moments(op['cut_padding'])
        arc.append([arcs.Arc(m,seed,j,target[j],aop) for j in (0,1)])
        with np.load(src/f'normalized-donor-field-{i}.npz') as f:
            start.append((f['weights'].copy(),f['graded'].copy()))
        info=[]
        for j,a in enumerate(arc[-1]):
            q=seed.q(a.p.lo+a.L*a.X,j);g=1/np.sqrt(1-q*q)
            h=a.left[0]+np.r_[0,np.cumsum((a.w*q*g).reshape(-1,a.power).sum(axis=1))]
            zz=a.p.lo+a.L*a.grid
            info.append(dict(old_length=a.rim+a.w@g,old_radius=np.hypot(zz,h).max(),old_support_error=h[-1]-a.right[0]))
        emit('physical_original',dict(time=p.t,cut=cut,cap=cap.tolist(),hard_levels=p.anchor,registered_axes=info))
    tlen=np.zeros(2)
    def pair_solve(keys,target,allow):
        group=[arc[i][j] for i,j in keys]
        for a in (allow,max(allow,.145)):
            v,stats=arcs.solve(group,target,op,a);emit('real_two_moment_solve',dict(keys=keys,target=target,allow=a,**stats))
            if stats['accepted']:break
        else:raise ArithmeticError(f'The physical mirror solve did not close the two moments at {keys}')
        for key,v0 in zip(keys,v):vc[key]=v0
        return stats['common_length']
    for j in (0,1):tlen[j]=pair_solve([(0,j),(4,1-j)],targets[0][j],op['common_length_room'])
    for i in range(1,4):
        t=i/4
        for j in (0,1):pair_solve([(i,j)],(1-t)*tlen[j]+t*tlen[1-j],0.)
    ws=[];fs=[];ss=[]
    def save(w,f,i):
        np.savez_compressed(out/f'outer-positive-field-{i}.npz',weights=w.weights,knots=w.knots,
                    fixed_angular_patches_0=w.freeze[0].poly.c,fixed_angular_patches_1=w.freeze[1].poly.c,
                    fixed_angular_samples=[v.ok_size for v in w.freeze],graded=f.c)
    for i,p in enumerate(pairs):
        q=[vc[i,j] for j in (0,1)];b=arcs.Meridians(p,arc[i],q,op)
        np.savez_compressed(out/f'outer-real-meridians-{i}.npz',breaks=b.raw_breaks,coeff=b.poly.c,
                  knots=arc[i][0].knots,unit_normal_coeff=np.stack([a.coeff(y) for a,y in zip(arc[i],q)]),t=p.t,cap=cap,cut=cut)
        w=models.World(b,op,start[i][0]);f=old.graded.GradedField(old.flow.Field(*prior['flow_size']),op['material_knots'],op['angular'])
        if f.c.shape==start[i][1].shape:f.c[:]=start[i][1]
        ws.append(w);fs.append(f);save(w,f,i)
        before=old.bend_rows(w,op,False);hist=w.bending_fit(op);after=old.bend_rows(w,op,False);save(w,f,i)
        surface=models.Outer(w);ss.append(surface)
        emit('complete_outer_graph',dict(time=p.t,reintegrated=b.info,before=before,after=after,bend_history=hist,
                    true_six_trace=old.entry.previous.cap_boundary(surface,f),true_meridians=old.compare.mirrors(w,14)))
    x,u=old.compare.old.layout(*op['work'])
    for i in range(op['joint_steps']):
        M=old.metric(ss,fs,x,u);G=[old.bend_rows(w,op,False) for w in ws];cost=old.score(M,G,op)
        ds,dl,stats=old.joint.step(ss,fs,x,u,dict(op,bends=lambda w:old.bend_rows(w,op)[:2]))
        co=[w.delta.copy() for w in ws];lab=[f.c.copy() for f in fs]
        step=min(1.,.6/max(1e-12,max(abs(a).max() for a in ds)),.035/max(1e-12,max(abs(a).max() for a in dl)))
        def apply(t):
            for w,f,c,l,d,v in zip(ws,fs,co,lab,ds,dl):w.delta=c+t*step*d;f.c=l+t*step*v
        def merit(mm,gg):
            return old.score(mm,gg,op)+op['joint_size']*max(max(0.,v['diameter']/2-(op['r0']*(1-j/4)+op['r1']*j/4)) for j,v in enumerate(gg))
        best=merit(M,G),0.;trials=[]
        for rate in op['rates']:
            apply(rate);row=dict(rate=rate)
            try:
                if max(f.norm_bound() for f in fs)>=.78:raise ArithmeticError('Material Jacobian budget exceeded')
                gg=[old.bend_rows(w,op,False) for w in ws];mm=old.metric(ss,fs,x,u)
                v=merit(mm,gg);row.update(value=v,gram=[m['gram'] for m in mm],curvature=[a['peak'] for a in gg],D=[a['diameter'] for a in gg])
                if v<best[0]-2e-7:best=v,rate
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:row['rejected']=str(err)
            trials.append(row)
        apply(best[1])
        for j,(w,f) in enumerate(zip(ws,fs)):save(w,f,j)
        emit('whole_joint_step',dict(iteration=i,start=merit(M,G),reference=cost,accepted=best,scale=step,linear_model=stats,trials=trials))
        if best[1]==0:break
    for l,layout in enumerate(op['held']):
        x,u=old.compare.old.layout(*layout);G=None
        for i,(w,s,f) in enumerate(zip(ws,ss,fs)):
            F=old.bearing.material(s,f,x,u,True);g=F['g'];G=g if i==0 else G
            z,phi=old.compare.angular_grid(w,*op['held_geometry'][l]);H=w.support(z,phi);Y=old.direct.actual(H,z,phi,0.)
            limits=old.bend_rows(w,dict(op,bend_grid=op['held_geometry'][l]),False)
            row=dict(time=i/4,layout=l,geometry=limits,cloud=old.compare.old.geometry_cloud(cloud[i],Y),
                     area=old.compare.footprint(w,79+l*26,5+l),arcs=old.compare.mirrors(w,13+4*l),
                     metric=old.flow.measure(G,g),true_hard_six=old.entry.previous.cap_boundary(s,f))
            np.savez_compressed(out/f'outer-held-{l}-{i}.npz',x=x,u=u,X=F['X'],N=F['N'],K=F['K'],I=g,T=F['T'],Z=F['Z'],phi=F['phi'])
            emit('held',row)
        graphs=[old.compare.paths.load_graph(out/f'outer-held-{l}-{i}.npz',op['r'],op['neighbors']) for i in (0,4)]
        for j in (0,1):emit('hard_to_hard',dict(layout=l,source=j,witnesses=old.compare.paths.compare(graphs[j],graphs[1-j],op['r'])))
    emit('complete',dict(seconds=time.perf_counter()-clock,files=[dict(name=f.name,bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest()) for f in sorted(out.glob('*.npz'))]))

if __name__=='__main__':main()
