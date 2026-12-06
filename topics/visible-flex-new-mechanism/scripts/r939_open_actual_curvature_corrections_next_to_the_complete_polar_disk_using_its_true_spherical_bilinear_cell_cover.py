"""Repair late physical curvature peaks on newly accessible true-cap-adjacent material using all saved layouts."""
import json,sys,time
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
import r939_reduce_opposite_signed_spindle_curvature_peaks_and_whole_surface_area_errors_with_overlapping_focal_and_measured_normal_area_fields as previous
import r939_bound_the_distance_to_an_entire_true_moving_spindle_cap_by_its_material_quadrilaterals_and_normal_curvature as disk
core=previous.core
old,area=previous.old,previous.area
physical,measured=previous.physical,previous.measured
apply,cert,mesh_step,contacts=previous.apply,previous.cert,previous.mesh_step,previous.contacts
model,area_directions=previous.model,previous.area_directions


def formerly_frozen_rows(src):
    rows=[]
    for index in range(3):
        name=f'focal-peak-model-8-0-{index}.npz'
        with np.load(src/name) as f:
            matrix=f['A'];rhs=f['b']
            slope=matrix[:,-1];fixed=(np.max(abs(matrix[:,:-1]),axis=1)==0)&(slope>0)
            rows.append(dict(name=name,rows=int(len(rhs)),columns=int(matrix.shape[1]),positive_epigraph_zero_shape_rows=int(fixed.sum()),
                             minimal_epigraph_upper=float(np.min(rhs[fixed]/slope[fixed])) if fixed.any() else None))
    return rows


def new_clusters(fs,rays,op,limit,cover):
    entries=[]
    for k,f in enumerate(fs):
        ix,jx=np.where(abs(f['K'])>min(op['threshold'],abs(f['K']).max()-.10))
        entries.extend((abs(f['K'][i,j]),k,int(i),int(j)) for i,j in zip(ix,jx))
    groups=[];reports=[]
    for abs_k,k,i,j in sorted(entries,reverse=True):
        f=fs[k];C=f['X'][i];old_cap=float(cover.nodes.query(C)[0])-cover.old
        if any(np.linalg.norm(C-c)<.59*min(r,limit) for c,r,_,_ in groups):continue
        height=.80*(C[2]-.05);new_cap=cover.lower(C,limit+.006)
        rad=min(limit,height,new_cap-.0015)
        previous_radius=min(limit,height,old_cap-.033)
        if len(reports)<24:
            reports.append(dict(layout=k,point=i,principal=j,curvature=float(abs_k),center=C.tolist(),old_cap=old_cap,
                                new_cap=new_cap,old_radius=previous_radius,new_radius=rad))
        if rad<.005:continue
        if any(np.linalg.norm(C-c)<=.62*min(r,rad) for c,r,_,_ in groups):continue
        e=f['N'][i];v=rays[k][i,:,j]@f['T'][i];v/=np.linalg.norm(v)
        groups.append((C,rad,e,v))
        if len(groups)>=op['regions']:break
    return groups,reports
def main(cfg,src,out):
    op=cfg['focal_area'];beg=time.perf_counter();history=[]
    def emit(tag,**kw):
        d=dict(tag=tag,seconds=time.perf_counter()-beg,**kw);history.append(d)
        (out/'summary.json').write_text(json.dumps(history,allow_nan=False))
        print('REGISTERED_TRUE_CAP_COVER_FOCUS',tag,json.dumps(d,allow_nan=False),flush=True)
    emit('previous_three_models',matrices=formerly_frozen_rows(src))
    for j in op['times']:
        hard=area.read(src,f'closed-shape-hard-{j}.npz');H=(hard['X'],hard['N'])
        if H[0][:192*29,2].max()>=.049:raise ValueError('The shape support could enter the lower donor')
        cover=disk.Cover(H);D=[];Ms=[];frames=[];fixed=[]
        for k in range(6):
            ref=area.read(src,f'facewise-new-reference-closed-0-{k%2}.npz')
            fixed.append(dict(lower=ref['CR'],upper=ref['P1']))
            if k<4:
                d=area.read(src,f'late-source-world-{j}-{k}.npz');M=area.read(src,f'late-source-mesh-{j}-{k}.npz')
            else:
                d=area.read(src,f'late-extra-world-{j}-{k%2}.npz')
                if any(not np.array_equal(d[key],D[k%2][key]) for key in ('x','u')) or np.max(abs(d['reference_G']-D[k%2]['reference_G']))>1e-12:raise ArithmeticError('Different material nodes or initial reference')
            d['pl_reference']=area.pl(ref['X'],ref['F'])
            P=physical(d['W'],d['N'],d['reference_G'])
            if np.max(abs(P[0]['G']-d['G']))>2e-8 or np.max(abs(P[0]['II']-d['II']))>2e-8:raise ValueError('Saved physical forms disagree')
            if k>=4:
                if old.orientation(frames[k%2][0])*old.orientation(P[0])<0:P=physical(d['W'],-d['N'],d['reference_G'])
                d.update({key:P[0][key] for key in ('G','II','K','N')})
                waist=int(np.sum(abs(Ms[k%2]['X'][:,2])<1e-13))
                if not waist or 192%waist:raise ArithmeticError('Unresolved mesh waist')
                X,N,F,meta=old.middle.spectra.surface.build(d,hard,192,29,192//waist);M=old.middle.shape_mesh(X,N,F,fixed[k],op['load_count'])
            D.append(d);Ms.append(M);frames.append(P)
        for it in range(op['steps']):
            FF=[f[0] for f in frames];rays=[f[1] for f in frames]
            B=np.array([abs(f['K']).max() for f in FF]);G=np.array([abs(f[3]).max() for f in frames])
            A=np.array([measured(d,m,p[4]) for d,m,p in zip(D,Ms,frames)])
            S=np.array([m['ratios'].max() for m in Ms]);ball0=contacts(FF,H,op['r']);accepted=False
            emit('baseline',index=j,iteration=it,peak=B.tolist(),area=A.tolist(),gram=G.tolist(),signed_ball=ball0.tolist(),spectrum=S.tolist(),extrema=old.extrema(FF,D))
            for grp,radius in enumerate(op['radii']):
                groups,report=new_clusters(FF,rays,op,radius,cover)
                emit('full_cap_clearance',index=j,iteration=it,radius=radius,groups=len(groups),whole_cap_bilinear_remainder=str(cover.interpolation),peaks=report)
                if not groups or not any(s['new_radius']>=.005 and s['new_radius']>s['old_radius']+.002 for s in report):continue
                charge=area_directions(D[5],FF[5],H,op['area_radius'],op['broad_regions'])
                if not charge:continue
                groups+=charge
                fields,owners=core.group_fields(groups)
                c=model(D,Ms,frames,fields,op,H,grp,j,it,out)
                if c is None:
                    emit('empty_direction',index=j,iteration=it,radius=radius);continue
                for alpha in (1.,.65,.36,.16,.07,.025):
                    co=alpha*c;speed=cert(groups,fields,owners,co)
                    if speed<=0:continue
                    wns=[apply(d['W'],f['N'],fields,owners,co) for d,f in zip(D,FF)]
                    trial=[physical(w,n,d['reference_G']) for (w,n),d in zip(wns,D)]
                    pp=np.array([abs(f[0]['K']).max() for f in trial]);gg=np.array([abs(f[3]).max() for f in trial])
                    pts=[mesh_step(m,fields,owners,co) for m in Ms]
                    ar=np.array([measured(d,dict(X=p[0],F=p[2]),f[4]) for d,p,f in zip(D,pts,trial)])
                    ok=(pp.max()<B.max()-.0001 and np.all(pp<=np.maximum(B,1/op['r'])+.0015) and np.all(gg<=G+.0007)
                          and np.all(abs(ar)<=abs(A)+.000035) and abs(ar[[1,3,5],1]).mean()<=abs(A[[1,3,5],1]).mean()-op['minimum_area_descent'])
                    bb=None;ss=None
                    if ok:
                        bb=contacts([f[0] for f in trial],H,op['r']);ok=np.all(bb<=np.maximum(0,ball0+1.5e-7))
                    if ok:
                        new_m=old.middle.systems(pts,fixed,op['load_count']);ss=np.array([m['ratios'].max() for m in new_m])
                        ok=np.all(ss<=S+.0002) and ss.max()<=S.max()+.0001
                    emit('trial',index=j,iteration=it,radius=radius,alpha=alpha,peak=pp.tolist(),gram=gg.tolist(),area=ar.tolist(),
                            lower_speed=float(speed),ball=None if bb is None else bb.tolist(),spectrum=None if ss is None else ss.tolist(),accepted=bool(ok))
                    if not ok:continue
                    np.savez_compressed(out/f'accepted-cap-covered-spatial-focal-{j}-{it}.npz',center=np.stack([v.C for v in fields]),
                        radius=[v.r for v in fields],direction=np.stack([v.e for v in fields]),tangent=np.stack([v.v for v in fields]),mode=[v.mode for v in fields],
                        owner=owners,coeff=co,lower_speed=str(speed),index=j,time=cfg['shared_read']['times'][j],hard_cover='quadrilateral',guard_pad=.0015)
                    for k,(d,p,(w,n),m) in enumerate(zip(D,trial,wns,new_m)):
                        d.update(W=w,**{s:p[0][s] for s in ('N','II','G','K')})
                        np.savez_compressed(out/f'true-cap-covered-spatial-focal-world-{j}-{it}-{k}.npz',**{key:v for key,v in d.items() if key!='pl_reference'})
                        np.savez_compressed(out/f'true-cap-covered-spatial-focal-mesh-{j}-{it}-{k}.npz',**m)
                    frames=trial;Ms=new_m;accepted=True
                    break
                if accepted:break
            if not accepted:break
    emit('complete',accepted=[v.name for v in sorted(out.glob('accepted-cap-covered-spatial-focal-*.npz'))])

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
