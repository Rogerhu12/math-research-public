"""Use the accepted ruled quarter and freeze its own six actual time sections for all new orientations."""
import json
from pathlib import Path
import numpy as np
from flint import arb,ctx
from actual_whole_ruled_torus_step import PhysicalParent,mean_reference,metric_for,DEN
from actual_integrable_bent_cylinder_torus_step import points,unique_rows,sample_disks,distances,period_record,report,digest
from integrable_rotating_cylinder_world import quaternion_matrix,RotationTable
from common_ruled_auxiliary import RuledWorld
from finite_cylindrical_world_cones import shape,spectrum
from affine_conformal_rows import Periods
from actual_quaternion_peak import solve,rotation,ID


def main():
    ctx.prec=175;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    B=PhysicalParent(p);bound=B.bound
    saved=np.load(p/'genuine_ruled_world_and_its_frozen_physical_section_mean_metric.npz')
    rec=json.loads((p/'actual_geometry_and_centered_material_marks_of_the_saved_twenty_two_coordinate_ruled_worlds.json').read_text())
    if bound['run']!=48475212099 or rec['selected']!=3 or rec['gains'][3]!=.25 or B.index!=5 or str(saved['old_world'])!=digest(B.K) or int(saved['denominator'])!=DEN:raise ArithmeticError('actual ruled quarter seed')
    R=np.stack([quaternion_matrix(q) for q in saved['rotation_quaternions']])
    rule=RuledWorld(saved['rotation_time'],R,saved['waves'],saved['phase_shift'],saved['curvature']);rule.rotation.q=saved['rotation_quaternions'].copy()
    coef=saved['ticks'][3]/DEN;indices=list(map(int,saved['reference_knots']));mac=rec['endpoint'][3]
    rad=float(arb(mac['diameter']).upper())/10
    def setup(q):
        _,_,material,sections=mean_reference(B,rule,q,indices)
        return material,metric_for(sections,coef)
    def both(t,q,material):
        return B.jets(t,q),rule.design(t,material)@coef
    work=np.unique(np.r_[B.ts[::10],B.ts[[0,1,2,3,23,77,139,140,144,164,168,191,192,193,194,195,291,-1]],(np.arange(37)+.369)/37])
    sites=unique_rows(np.vstack((points((29,37),.37),B.qh[::4],sample_disks(B.patches,13))))
    geom=unique_rows(np.vstack((points((35,43),.43),B.g['q'][::4],sample_disks(B.patches,23),np.array(rec['locations'][3])[:,1:])))
    qm,H=setup(sites);G=rule.material(geom);L=np.linalg.inv(np.linalg.cholesky(H));path=[];history=[]
    for t in work:
        Y,Z=both(t,sites,qm);gg,zz=both(t,geom,G);sc,aux=shape(gg+zz,B.g['fun'],rad)
        q,c=solve(L@Y[:,1:3],L@Z[:,1:3],gg,zz,sc,aux,rad,path[-1] if path else ID)
        history.append(c);path.append(q)
    path=np.asarray(path);gains=[0.,1.,.5,.25,.125];curves=[]
    for gain in gains:
        mats=[rotation((1-gain)*ID+gain*q) for q in path]
        curves.append(RotationTable(work,np.stack(mats)))
    np.savez_compressed(out/'actual_quaternion_orientation_paths_of_the_accepted_whole_ruled_quarter.npz',gains=gains,clock=work,
        numerators=np.stack([c.q for c in curves]),ruled_ticks=saved['ticks'][3],knots=indices,source_world=digest(B.K))
    print('quaternion spectral lower and feasible upper',len(work),np.max([[a[k] for k in ('original','after','dual')] for a in history],axis=0),flush=True)
    tt=np.unique(np.r_[saved['held_time'],work,(np.arange(59)+.452)/59]);q=unique_rows(np.vstack((saved['held_material'],points((49,55),.512))))
    local,M=setup(q);previous=B.oldref.at(q);mass=np.sqrt(np.linalg.det(M));mass/=mass.sum()
    peak=np.zeros((len(gains),2));old=np.zeros_like(peak);rms=np.zeros(len(gains))
    for t,wt in zip(tt,np.diff(np.r_[0,.5*(tt[:-1]+tt[1:]),1.])):
        Y,Z=both(t,q,local)
        for i,c in enumerate(curves):
            T=Y[:,1:3]+Z[:,1:3]@c.at(t).T;ss=spectrum(T,M)[0]
            peak[i]=np.maximum(peak[i],ss.max(0));old[i]=np.maximum(old[i],spectrum(T,previous)[0].max(0))
            rms[i]+=wt*(mass@np.sum(ss*ss,axis=1))
    hg=(49,55);hq=points(hg);lh,HH=setup(hq);T0=np.zeros((len(hq),2,3));T0[:,:,:2]=np.linalg.cholesky(HH)
    href=Periods(T0.reshape(*hg,2,3)).H
    ht=np.unique(np.r_[saved['harmonic_times'],work,(np.arange(41)+.462)/41]);hs=[[] for _ in gains];areas=[[] for _ in gains]
    for t in ht:
        Y,Z=both(t,hq,lh)
        for i,c in enumerate(curves):
            T=Y[:,1:3]+Z[:,1:3]@c.at(t).T
            P=Periods(T.reshape(*hg,2,3));hs[i].append(P.H);areas[i].append(P.density.mean())
    cost=[]
    for h,a in zip(hs,areas):
        h=np.array(h);cost.append([float(distances(h,href).max()),*period_record(h,ht,B.ts),float(np.log(max(a)/min(a)))])
    ids=[i for i in range(1,len(gains)) if peak[i].max()<peak[0].max()-1e-8 and cost[i][1]<=cost[0][1]+1e-8]
    geo=unique_rows(np.vstack((geom,points((53,61),.713),points((39,45),.427),sample_disks(B.patches,41),B.g['q'][::3])))
    gt=np.unique(np.r_[B.ts,ht,work,(np.arange(89)+.419)/89]);lg=rule.material(geo)
    maxima={i:np.zeros(4) for i in [0,*ids]};bad={};where={i:np.zeros((4,3)) for i in maxima}
    for t in gt:
        if not ids:break
        Y,Z=both(t,geo,lg)
        for i in maxima:
            if i in bad:continue
            try:v=shape(Y+Z@curves[i].at(t).T,B.g['fun'],rad)[0]
            except (ArithmeticError,np.linalg.LinAlgError) as exc:
                if i==0:raise
                bad[i]=[float(t),str(exc)];continue
            if not np.isfinite(v).all():
                if i==0:raise ArithmeticError('nonfinite input')
                bad[i]=[float(t),'nonfinite shape'];continue
            for k in range(4):
                j=int(v[:,k].argmax())
                if v[j,k]>maxima[i][k]:maxima[i][k]=v[j,k];where[i][k]=[t,*geo[j]]
            if i and maxima[i].max()>=1:bad[i]=[float(t),float(maxima[i].max())]
    ok=[i for i in ids if i not in bad and maxima[i].max()<1]
    chosen=min(ok,key=lambda i:peak[i].max()) if ok else 0
    np.savez_compressed(out/'independent_full_metric_peaks_and_marked_energies_of_the_actual_quaternion_orientation_paths.npz',time=tt,q=q,
        geometry_time=gt,geometry_material=geo,reference_time=indices,prior_product_reference=B.oldref.sha,selected=chosen,
        marked_time=ht,marked_matrices=hs,areas=areas)
    answer=dict(source=bound,ruled_parent=rec['original'],accepted_incoming_index=3,original_product=B.oldref.sha,
        comparison='unchanged arithmetic mean of the six true sections of the original accepted ruled quarter at its recorded material points',
        reference_knots=indices,endpoint=mac,endpoint_transfer='centered norms of each complete endpoint field are unchanged by rotation',
        gains=gains,training_count=len(work),training_bounds=[[v['original'],v['after'],v['dual']] for v in history],
        contact_range=[min(v['contact_rows'] for v in history),max(v['contact_rows'] for v in history)],
        training_iterations=sum(len(v['iterations']) for v in history),held=[len(tt),len(q)],peak=peak.tolist(),prior_product_peaks=old.tolist(),
        rms=np.sqrt(rms).tolist(),periods=cost,full_geometry_tested=bool(ids),geometry=[len(gt),len(geo)] if ids else [0,0],
        focal_and_chords={str(i):s.tolist() for i,s in maxima.items()} if ids else {},geometry_sites={str(i):s.tolist() for i,s in where.items()} if ids else {},
        failed=bad,eligible=ids,qualified=ok,selected=chosen)
    report(out,'real_whole_quaternion_orientations_and_the_immutable_ruled_quarter_metric.json',answer)
    print('true quarter geometry and fixed target orientation verdict',answer,flush=True)

if __name__=='__main__':main()
