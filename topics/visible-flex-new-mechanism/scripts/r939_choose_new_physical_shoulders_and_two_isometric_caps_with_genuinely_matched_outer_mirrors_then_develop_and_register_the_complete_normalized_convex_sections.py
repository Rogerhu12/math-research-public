"""Develop normalized horizontal donor sections from the archived physical mirror roots."""
import hashlib,json,sys,time
from pathlib import Path
from types import SimpleNamespace
import numpy as np
import r939_select_the_true_hard_shoulder_cut_and_receiver_together_from_two_opposite_physical_length_intersections_and_construct_their_meridians_at_the_actual_outer_height as new
import r939_build_strictly_convex_horizontal_sections_with_two_prescribed_rolling_center_meridians_by_normalizing_both_true_donors_and_varying_their_minkowski_weights as norm
import r939_move_all_five_restored_ordered_slope_worlds_and_both_outer_material_labels_against_their_moving_true_initial_tensor_and_actual_principal_bends as old

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());src=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    op=cfg['normalized'];prior=cfg['bounded_slopes'];clock=time.perf_counter();book={'rows':[]}
    def emit(key,val):
        book['rows'].append(dict(kind=key,**val));t=json.dumps(book,default=old.compare.old.convert,allow_nan=False)
        (out/'summary.tmp').write_text(t);(out/'summary.tmp').replace(out/'summary.json')
        print('NORMALIZED_SECTIONS',key,json.dumps(val,default=old.compare.old.convert,allow_nan=False),flush=True)

    data=[];shoulders=[]
    for item in cfg['hard_inputs']:
        with np.load(src/item['name']) as m:
            shoulders.append(new.Shoulder(m));data.append((m['hardX'],m['hardN']))
    opt=cfg['search'];rank=[];cache={};lots=[]
    def pair(i,cap,cut):
        key=i,tuple(cap),cut
        if key not in cache:cache[key]=new.Pair(shoulders[i],i/4,cap,cut,op['r'])
        return cache[key]
    for jj,cap in enumerate(opt['receivers']):
        for cut in opt['shoulder_cuts']:
            row=dict(receiver=jj,cap=cap,lower=cut);frames=[]
            try:
                for i in (0,4):
                    p=pair(i,cap,cut)
                    if new.broad.cap_section_radius(p)['physical_minimum_height']<=cut+.77:raise ValueError('Two hard collar height budgets exceed this separation')
                    frames.append(new.moment.axis_window(p.for_moments(op['cut_padding']),opt['screen']))
                tar,gap=new.moment.targets(frames)
                row.update(gaps=gap,endpoint_lengths=tar.tolist())
                # Keep physical length room in both directions and enough realized radius for a smooth five-frame intermediate family.
                merit=min(gap)-.15*abs(gap[0]-gap[1])
                rank.append((merit,jj,cut));row['merit']=merit
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:row['failure']=str(e)
            lots.append(row)
    emit('changed_hard_endpoints',dict(rows=lots))
    chosen=None
    for merit,jj,cut in sorted(rank,reverse=True)[:opt['fine_candidates']]:
        cap=opt['receivers'][jj];frames=[];mid=[];rec=dict(receiver=jj,cap=cap,cut=cut)
        try:
            for i in range(5):
                p=pair(i,cap,cut);m=p.for_moments(op['cut_padding'])
                frames.append(new.moment.axis_window(m,opt['fine']))
                # All angular displacement windows remain real physical inputs even though interpolation uses convex sections.
                u=np.linspace(0,np.pi/2,65)
                mm=new.moment.Rule(m,u,opt['screen']);mid.append(float(mm.room.min()))
            tar,gap=new.moment.targets(frames);angles=[];log=[]
            for f,target in zip(frames,tar):
                a,row=new.moment.solve_axes(f,target,opt['fine']);angles.append(a);log.append(row)
            rec.update(refined_gaps=gap,all_angle_rooms=mid,targets=tar.tolist(),true_roots=log)
            score=(min(gap)>2e-5,min(min(gap),.10),
                   -max(np.max(a) for a in angles))
            # The optional diagnostic fallback keeps its actual mismatch visible if no crossed-length equality is attained.
            if chosen is None or score>chosen[0]:chosen=score,jj,cut,frames,angles,tar
        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:rec['failure']=str(e)
        emit('refined_new_hard_family',rec)
    if chosen is None:raise ArithmeticError('Every changed physical shoulder/receiver pair failed the new refined test')
    score,jj,cut,frames,angles,tar=chosen;cap=opt['receivers'][jj]
    emit('selected_new_hard',dict(receiver=jj,cap=cap,cut=cut,opposite_length_root=bool(score[0]),target=tar.tolist()))
    ws=[];fs=[];cloud=[]
    def save(w,f,i):
        np.savez_compressed(out/f'normalized-donor-field-{i}.npz',weights=w.weights,knots=w.knots,stop=w.d,fade=w.fade,
                fixed_samples=[v.ok_size for v in w.freeze],fixed_heights=[v.height for v in w.freeze],
                fixed_angular_patches_0=w.freeze[0].poly.c,fixed_angular_patches_1=w.freeze[1].poly.c,
                graded=f.c,material_knots=op['material_knots'],shape_aspect=op['rounding'],material_angular=f.na)

    for i,(frame,a) in enumerate(zip(frames,angles)):
        p=pair(i,cap,cut);X,N,Y,M,hm=old.entry.broad.hard_checks(p,*data[i])
        cloud.append(SimpleNamespace(hardX=np.r_[X,Y],hardN=np.r_[N,M]))
        b=new.Meridians(p,frame,a,op)
        np.savez_compressed(out/f'new-actual-mirrors-{i}.npz',breaks=b.raw_breaks,coeff=b.poly.c,
                cap=cap,lower_material=cut,time=i/4,original_target=tar[i],strength=a)
        emit('physical_arcs',dict(time=i/4,**b.info,hard=hm))
        w=norm.Normalized(b,op)
        f=old.graded.GradedField(old.flow.Field(*prior['flow_size']),op['material_knots'],op['angular'])
        original=old.bend_rows(w,op,False);ax0=old.compare.mirrors(b,12)
        hist=w.bending_fit(op);g=old.bend_rows(w,op,False);ax=old.compare.mirrors(w,12)
        ws.append(w);fs.append(f);save(w,f,i)
        emit('whole_surface',dict(time=p.t,uncorrected=original,geometry=g,
             mirror_difference=[ax[j]['length']-ax0[j]['length'] for j in (0,1)],
             fixed_profile_minima=[v.rhomin for v in w.freeze],fit=hist,meridians=ax,
             area=old.compare.footprint(w,57,4),elapsed=time.perf_counter()-clock))
    xo,uo=old.compare.old.layout(*op['work'])
    ss,err=old.choose_charts(ws,fs,xo[::10],uo[::10]);emit('selected_coordinates',dict(chart=type(ss[0]).__name__,errors=err))
    for it in range(op['joint_steps']):
        try:
            rows=old.metric(ss,fs,xo,uo);shape=[old.bend_rows(w,op,False) for w in ws];merit=old.score(rows,shape,op)
            ds,dl,stats=old.joint.step(ss,fs,xo,uo,dict(op,bends=lambda w:old.bend_rows(w,op)[:2]))
            base=[w.delta.copy() for w in ws];labels=[f.c.copy() for f in fs]
            amax=min(1.,.65/max(1e-12,max(abs(a).max() for a in ds)))
            lmax=max(abs(a).max() for a in dl);amax=min(amax,.055/max(lmax,1e-10))
            def assign(t):
                for w,f,c,l,d,v in zip(ws,fs,base,labels,ds,dl):w.delta=c+t*amax*d;f.c=l+t*amax*v
            best=merit,0;tests=[]
            for t in op['rates']:
                assign(t);row=dict(t=t,fine_jacobian=max(f.norm_bound() for f in fs))
                try:
                    if row['fine_jacobian']>=.78:raise ArithmeticError('Positive material Jacobian budget')
                    ge=[old.bend_rows(w,op,False) for w in ws]
                    if min(v['density'] for v in ge)<min(0.,min(v['density'] for v in shape))-.00002:
                        raise ArithmeticError('The actual outer focal orientation worsened')
                    mm=old.metric(ss,fs,xo,uo);cost=old.score(mm,ge,op);row.update(cost=cost,metrics=mm,geometry=ge)
                    if cost<best[0]-2e-7:best=cost,t
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:row['cause']=str(e)
                tests.append(row)
            assign(best[1])
            for i,(w,f) in enumerate(zip(ws,fs)):save(w,f,i)
            emit('registered_step',dict(iteration=it,start=merit,accepted=best,trust=amax,proposal=stats,trials=tests))
            if best[1]==0:break
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:emit('registered_domain',dict(iteration=it,error=str(e)));break
    for j,layout in enumerate(op['held']):
        x,u=old.compare.old.layout(*layout);G=None
        for i,(w,s,f) in enumerate(zip(ws,ss,fs)):
            z,phi=old.compare.angular_grid(w,*op['held_geometry'][j]);raw=w.support(z,phi);F=old.direct.actual(raw,z,phi,w.p.r)
            row=dict(layout=j,time=i/4,geometry=old.bend_rows(w,dict(op,bend_grid=op['held_geometry'][j]),False),
                cloud=old.compare.old.geometry_cloud(cloud[i],F),area=old.compare.footprint(w,73+24*j,5+j),axes=old.compare.mirrors(w,10+j*3))
            try:
                V=old.bearing.material(s,f,x,u);G=V['g'] if i==0 else G
                if G is not None:row['metric']=old.flow.measure(G,V['g'])
                np.savez_compressed(out/f'normalized-actual-{j}-{i}.npz',x=x,u=u,X=V['X'],N=V['N'],K=V['K'],I=V['g'],T=V['T'],Z=V['Z'],phi=V['phi'])
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:row['material_domain']=str(e)
            emit('held',row)
        files=[out/f'normalized-actual-{j}-{i}.npz' for i in (0,4)]
        if all(k.exists() for k in files):
            graphs=[old.compare.paths.load_graph(k,op['r'],op['neighbors']) for k in files]
            for side in (0,1):emit('all_hard_paths',dict(layout=j,source=side,witnesses=old.compare.paths.compare(graphs[side],graphs[1-side],op['r'])))
    emit('complete',dict(seconds=time.perf_counter()-clock,files=[dict(name=f.name,size=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest()) for f in sorted(out.glob('*.npz'))]))

if __name__=='__main__':main()
