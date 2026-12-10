"""Test actual additive torus deformations with globally chosen time-dependent rotations of one common material field."""
import json
from pathlib import Path
import numpy as np
from flint import arb,ctx
from actual_whole_ruled_torus_step import PhysicalParent
from actual_integrable_bent_cylinder_torus_step import points,unique_rows,sample_disks,distances,period_record,report,digest,SCALE
from finite_cylindrical_world_cones import spectrum,shape
from affine_conformal_rows import Periods
from common_global_load_rotation import FourierField,build,audit as derivative_check

CDEN=2**32


def actual_parent(p):
    B=PhysicalParent(p)
    rec=json.loads((p/'actual_physical_mixed_disk_gains_with_one_fixed_product_tensor_and_fresh_harmonic_and_geometry_checks.json').read_text())
    f=np.load(p/'actual_world_coefficients_and_complete_fixed_metric_prices_after_independent_disjoint_gain_selection.npz')
    if B.index!=5 or str(f['base_target'])!=B.oldref.sha or str(f['raw_parent'])!=digest(B.K) or int(f['selection'])!=rec['selected_index']:
        raise ArithmeticError('actual selected independent disk parent')
    B.c=f['selected']/int(f['denominator'])
    B.endpoint=rec['magnitudes'][rec['selected_index']]
    B.original_upper=arb(B.endpoint['initial_diameter']).upper()
    B.parent_cap=B.original_upper;B.diameter_equal=False
    cert_path=p/'compact_material_disks_and_the_complete_initial_torus_diameter_under_independent_physical_gains.json'
    if cert_path.exists():
        from true_compact_disks_and_initial_diameter import displacement
        certificate=json.loads(cert_path.read_text())
        if certificate['base']!=digest(B.K) or certificate['original_run']!=48468981660:raise ArithmeticError('compact support diameter binding')
        b=max(displacement(row) for row in f['selected'])
        B.diameter_equal=any(not proof['unpaid'] and b<=arb(proof['material_displacement_upper']).lower() for proof in certificate['proofs'])
        if certificate['same_initial_diameter_for_all_independent_library_choices']:B.diameter_equal=True
        if B.diameter_equal:
            raw=json.loads((p/'focused_true_initial_area_curvature_and_diameter_payments_of_the_full_torus_step.json').read_text())
            D=(arb(raw['upper'])*arb(B.proof['physical_s0'][1])).upper()
            B.parent_cap=min(B.parent_cap,D)
    B.g['D']=float(B.parent_cap.upper())
    return B,rec,f


def endpoint_bound(B,field,ticks):
    n=len(ticks);coeff=[[arb(int(a))/CDEN for a in row] for row in ticks]
    if n!=len(field.freq):raise ArithmeticError('shared field size')
    scal=[]
    for wave in np.repeat(field.waves,2,axis=0):
        k2=int(wave@wave);scal.append(1/(2*arb.pi()*arb(k2).sqrt()*(1+arb(3)*k2/40)))
    cap=sum(s*sum(v*v for v in c).sqrt() for s,c in zip(scal,coeff)).upper()
    D0=arb(B.endpoint['initial_diameter']);D=(B.parent_cap+2*cap).upper()
    outs=[];loss=[];grid=points((25,29))
    for j,mark in enumerate(B.proof['signed']):
        weights=[arb(float(w)) for w in mark['weights']];mass=sum(weights);values=[]
        for key in mark['labels']:
            i,k=divmod(int(key),29)
            qq=[(arb(i)/25,arb(k)/29),tuple(arb(float(x)) for x in grid[int(key)])]
            both=[]
            for q in qq:
                v=[arb(0)]*3
                for ii,(vec,scale,c) in enumerate(zip(np.repeat(field.waves,2,axis=0),scal,coeff)):
                    phase=2*arb.pi()*(int(vec[0])*q[0]+int(vec[1])*q[1])
                    z=scale*(phase.sin() if ii%2 else phase.cos())
                    v=[a+z*b for a,b in zip(v,c)]
                both.append(v)
            values.append([a.union(b) for a,b in zip(*both)])
        mean=[sum(w*v[k] for w,v in zip(weights,values))/mass for k in range(3)]
        variance=sum(w*sum((v[k]-mean[k])**2 for k in range(3)) for w,v in zip(weights,values))/mass
        lost=(2*max(arb(0),variance.upper()).sqrt()).upper();loss.append(str(lost))
        outs.append(str(((D0.lower()*arb(B.endpoint['signed'][j])-lost)/D).lower()))
    return dict(initial_diameter=str(D),signed=outs,image=str((arb(B.endpoint['image'])-2*cap).lower()),sup=str(cap),centered_mark_loss=loss)


def moved(W,phi,t,design):
    c,rot=design
    if rot is None:return W
    return W+(phi@c)@rot.at(t).T


def metric(B,times,q,field,controls):
    m=B.oldref.at(q);mass=np.sqrt(np.linalg.det(m));mass/=mass.sum();phi=field.jets(q)
    hi=np.zeros((len(controls),2));err=np.zeros(len(controls));where=np.zeros((len(controls),2,3))
    tw=np.diff(np.r_[0.,.5*(times[1:]+times[:-1]),1.])
    for t,weight in zip(times,tw):
        W=B.jets(t,q)
        for i,design in enumerate(controls):
            E=spectrum(moved(W,phi,t,design)[:,1:3],m)[0];mx=E.argmax(axis=0)
            for j,k in enumerate(mx):
                if E[k,j]>hi[i,j]:hi[i,j]=E[k,j];where[i,j]=[t,*q[k]]
            err[i]+=weight*(mass@np.sum(E*E,axis=1))
    return hi,np.sqrt(err),where


def periods(B,times,grid,field,controls):
    q=points(grid);phi=field.jets(q);href=B.oldref.period(grid);H=[[] for c in controls];A=[[] for c in controls];bad={}
    for t in times:
        W=B.jets(t,q)
        for i,design in enumerate(controls):
            if i in bad:continue
            try:P=Periods(moved(W,phi,t,design)[:,1:3].reshape(*grid,2,3))
            except (np.linalg.LinAlgError,ArithmeticError) as ex:
                if i==0:raise
                bad[i]=[float(t),str(ex)];continue
            H[i].append(P.H);A[i].append(float(P.density.mean()))
    costs=[]
    for i,entry in enumerate(H):
        if i in bad:costs.append(None);continue
        u=np.asarray(entry);a=np.asarray(A[i])
        costs.append([float(distances(u,href).max()),*period_record(u,times,B.ts),float(np.log(a.max()/a.min()))])
    return costs,H,A


def main():
    ctx.prec=165
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    B,parent,saved=actual_parent(p);field=FourierField()
    times=np.unique(np.r_[B.ts[::16],B.ts[[0,1,2,3,140,144,164,191,192,193,194,195,291,-1]],(np.arange(29)+.359)/29])
    q=unique_rows(np.vstack((points((33,39),.37),sample_disks(B.patches,13),B.qh[::3])))
    geo=unique_rows(np.vstack((points((39,43),.529),B.g['q'][::4],sample_disks(B.patches,23))))
    hg=(31,37);derivative_audit=derivative_check(B,field,.417,q,points(hg),hg,geo)
    orient,res,sev,mag=build(B,field,times,q,points(hg),hg,geo)
    work=[(np.zeros((len(field.freq),3)),None)];origin=[[-1,0.]];ticks=[np.zeros_like(work[0][0],dtype=np.int64)]
    for j,(c,r,h) in enumerate(orient):
        norm=field.scale@np.linalg.norm(c,axis=1)
        for budget in [.0005,.0015,.004,.008,.014]:
            integer=np.rint(c*(budget/norm)*CDEN).astype(np.int64)
            ticks.append(integer);work.append((integer/CDEN,r));origin.append([j,budget])
    ticks=np.asarray(ticks);marks=[endpoint_bound(B,field,v) for v in ticks]
    loc=field.jets(points((5,7),.271));audit=0.
    for c,rot in work[1:]:
        T=loc[:,1:3]@c;G=T@T.swapaxes(1,2)
        V=T@rot.at(.438).T;audit=max(audit,float(abs(V@V.swapaxes(1,2)-G).max()))
    if audit>3e-13:raise ArithmeticError('common auxiliary physical Gram')
    np.savez_compressed(o/'true_global_common_field_coefficients_and_whole_stress_rotation_paths.npz',ticks=ticks,denominator=CDEN,
        orientation_knots=times,quaternion_ticks=np.stack([r.q for c,r,h in orient]),phase_force_scales=mag,
        training_marked_log_energies=res,training_geometry=sev,waves=field.waves,parent_disks=saved['selected'],choices=origin)
    hi,rr,_=metric(B,times,q,field,work);cost,_,_=periods(B,times,hg,field,work);front=[]
    for j in range(len(orient)):
        possible=[i for i in range(1,len(work)) if origin[i][0]==j and hi[i].max()<hi[0].max()-1e-7
            and cost[i] is not None and cost[i][1]<cost[0][1]+1e-7 and min(map(arb,marks[i]['signed']))>arb(3)/10 and arb(marks[i]['image'])>0]
        if possible:
            front.append(min(possible,key=lambda i:(hi[i].max()+.3*cost[i][1],rr[i])))
            front.append(min(possible,key=lambda i:origin[i][1]))
    front=[0,*sorted(set(front))];chosen=0;geom={};holes={};pos={};fixed=hi[[0]];rms=rr[[0]];ind=[cost[0]];G=[0,0]
    print('measured whole-world rotation response',[(h['mix'],h['unrotated'],h['last']) for c,r,h in orient],hi,rr,cost,front,flush=True)
    if len(front)>1:
        controls=[work[i] for i in front]
        tt=np.unique(np.r_[saved['reference_times'],times,(np.arange(63)+.617)/63]);qq=unique_rows(np.vstack((saved['material_sites'],points((53,59),.438))))
        fixed,rms,at=metric(B,tt,qq,field,controls)
        ht=np.unique(np.r_[saved['period_times'],(np.arange(37)+.643)/37]);ind,H,A=periods(B,ht,(49,55),field,controls)
        elig=[i for i in range(1,len(front)) if fixed[i].max()<fixed[0].max()-1e-8 and ind[i] is not None and ind[i][1]<ind[0][1] and ind[i][0]<=ind[0][0]+1e-7]
        gg=unique_rows(np.vstack((geo,points((49,57),.713),sample_disks(B.patches,41),B.g['q'][::3])));bp=field.jets(gg)
        gt=np.unique(np.r_[B.ts,ht,(np.arange(71)+.419)/71])
        if elig:
            G=[len(gt),len(gg)]
            for i in [0,*elig]:geom[i]=np.zeros(4);pos[i]=np.zeros((4,3))
            for t in gt:
                W=B.jets(t,gg)
                for i in geom:
                    if i in holes:continue
                    try:z=shape(moved(W,bp,t,controls[i]),B.g['fun'],float(arb(marks[front[i]]['initial_diameter']).upper())/10)[0]
                    except (ArithmeticError,np.linalg.LinAlgError) as exc:
                        if i==0:raise
                        holes[i]=[float(t),str(exc)];continue
                    if not np.isfinite(z).all():
                        if i==0:raise ArithmeticError('nonfinite parent curvature or chord')
                        holes[i]=[float(t),'nonfinite candidate curvature or chord'];continue
                    for k in range(4):
                        j=int(z[:,k].argmax())
                        if z[j,k]>geom[i][k]:geom[i][k]=z[j,k];pos[i][k]=[t,*gg[j]]
                    if i and geom[i].max()>=1:holes[i]=[float(t),float(geom[i].max())]
            ok=[i for i in elig if i not in holes and geom[i].max()<1]
            if ok:chosen=front[min(ok,key=lambda i:(fixed[i].max(),ind[i][1],rms[i]))]
        np.savez_compressed(o/'held_full_metric_and_active_sites_for_the_actual_oriented_common_world_fields.npz',
            times=tt,q=qq,peak=fixed,rms=rms,locations=at,choices=front,period_time=ht)
    record=dict(raw_parent=digest(B.K),incoming_disk=parent['selected_states'],compact_parent_diameter_equality=bool(B.diameter_equal),incoming_diameter_cap=str(B.parent_cap),frozen_tensor=B.oldref.sha,field_modes=len(field.freq),
        physical_derivative_audit=derivative_audit,orientation_audit=[h for c,r,h in orient],common_quadratic_error=audit,controls=origin,work_peak=hi.tolist(),work_rms=rr.tolist(),
        work_periods=cost,qualified_for_independent=front,held_peaks=fixed.tolist(),held_rms=rms.tolist(),held_periods=ind,
        bounds=marks,physically_selected=chosen,geometry_sites=G,shape={str(front[i]):v.tolist() for i,v in geom.items()},
        where={str(front[i]):v.tolist() for i,v in pos.items()},geometry_failures=holes)
    report(o,'common_material_world_field_with_time_rotations_selected_from_the_complete_torus_stresses.json',record)
    print('actual complete world and immutable common-tensor verdict',record,flush=True)

if __name__=='__main__':main()
