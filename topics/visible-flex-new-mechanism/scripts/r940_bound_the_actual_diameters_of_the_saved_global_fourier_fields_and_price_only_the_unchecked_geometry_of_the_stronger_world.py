"""Bound the diameter of a saved Fourier world field before testing its unpaid geometry."""
from pathlib import Path
import json
import numpy as np
from flint import arb, ctx
from forward_bounds import I
from actual_integrable_bent_cylinder_torus_step import points, unique_rows, sample_disks, report, digest
from integrable_rotating_cylinder_world import RotationTable, quaternion_matrix
from common_global_load_rotation import FourierField
from finite_cylindrical_world_cones import shape
from whole_common_field_with_measured_rotations import actual_parent
from true_fixed_tensor_on_compact_contact_material_charts import cache_world

def interval(a):
    return I(np.nextafter(float(a.lower()),-np.inf),np.nextafter(float(a.upper()),np.inf))

def diameter(ticks, waves, den, N=48):
    # Periodic bilinear interpolation has error <=(sup|Fxx|+sup|Fyy|)/(8N^2).
    q=np.indices((N,N),dtype=np.int64).reshape(2,-1).T
    X=I(np.zeros((len(q),3))); H=arb(0)
    trig=[]
    for sine in (False,True):
        vals=[]
        for j in range(N):
            a=2*arb.pi()*j/N
            vals.append(interval(a.sin() if sine else a.cos()))
        trig.append(I(np.array([v.l for v in vals]),np.array([v.h for v in vals])))
    for k,(v,row) in enumerate(zip(np.repeat(waves,2,axis=0),ticks)):
        k2=int(v@v)
        coeff=[arb(int(x))/den for x in row]
        amp=1/(2*arb.pi()*arb(k2).sqrt()*(1+arb(3)*k2/40))
        theta=(q@v)%N
        coeffI=[interval(amp*b) for b in coeff]
        vec=I(np.array([v.l for v in coeffI]),np.array([v.h for v in coeffI]))
        X=X+trig[k%2][theta][:,None]*vec
        H+=(2*arb.pi())**2*k2*amp*sum(x*x for x in coeff).sqrt()
    mult=2**32
    scaled=X*mult
    lo=np.floor(scaled.l).astype(np.int64);hi=np.ceil(scaled.h).astype(np.int64)
    diff=max(int(hi[:,j].max())-int(lo[:,j].min()) for j in range(3))
    if 3*diff**2>=2**63:raise ArithmeticError('integer chord overflow')
    m2=0
    for j in range(0,len(q),32):
        delta=np.maximum(abs(hi[j:j+32,None,:]-lo[None,:,:]),abs(lo[j:j+32,None,:]-hi[None,:,:]))
        m2=max(m2,int(np.max((delta*delta).sum(axis=2))))
    grid=(arb(m2).sqrt()/mult).upper()
    remainder=(H/(4*N**2)).upper()
    return (grid+remainder).upper(), dict(N=N,count=len(q),pairs=len(q)*(len(q)+1)//2,
                integer_max_sq=m2,grid_diameter=str(grid),two_interpolation_errors=str(remainder))

def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);ctx.prec=176
    B,mix,saved=actual_parent(p);cache_error=cache_world(B)
    orig=json.loads((p/'common_material_world_field_with_time_rotations_selected_from_the_complete_torus_stresses.json').read_text())
    data=np.load(p/'true_global_common_field_coefficients_and_whole_stress_rotation_paths.npz')
    if B.bound['run']!=48478340663 or B.bound['sha256']!='8973f4e90eb4df330d5fc1f3cf5a433381b953d43cf148fd603d6cb1705516c7':
        raise ArithmeticError('actual broad parent')
    if orig['physically_selected']!=11 or orig['qualified_for_independent']!=[0,11,13] or not B.diameter_equal or not np.array_equal(data['parent_disks'],saved['selected']):
        raise ArithmeticError('incorrect accepted and previously stopped fields')
    if orig['raw_parent']!=digest(B.K) or list(orig['geometry_failures'].values())[0][0]!=0:
        raise ArithmeticError('different initial focal failure')
    geom=unique_rows(np.vstack((points((39,43),.529),B.g['q'][::4],sample_disks(B.patches,23))))
    gg=unique_rows(np.vstack((geom,points((49,57),.713),sample_disks(B.patches,41),B.g['q'][::3])))
    ht=np.unique(np.r_[saved['period_times'],(np.arange(37)+.643)/37])
    gt=np.unique(np.r_[B.ts,ht,(np.arange(71)+.419)/71])
    if [len(gt),len(gg)]!=orig['geometry_sites'] or gt[0]!=0:raise ArithmeticError('original physical samples')
    den=int(data['denominator']);field=FourierField()
    if den!=2**32 or not np.array_equal(data['waves'],field.waves):raise ArithmeticError('field convention')
    bp=field.jets(gg);stats={}
    for i in (11,13):
        ticks=data['ticks'][i]
        width,cert=diameter(ticks,field.waves,den)
        before=orig['bounds'][i]; old=arb(before['initial_diameter'])
        new=min(old.upper(),(B.parent_cap+width).upper())
        signed=[str((arb(v).lower()*old.lower()/new).lower()) for v in before['signed']]
        rf=np.nextafter(float((new/10).upper()),np.inf); ratio=rf/(float(old.upper())/10); z=np.asarray(orig['shape'][str(i)])*ratio
        where=np.array(orig['where'][str(i)]);last=None;count=0
        if i==13 and z.max()<1:
            j=int(data['choices'][i,0]);qq=data['quaternion_ticks'][j]
            rot=RotationTable(data['orientation_knots'],np.stack([quaternion_matrix(x) for x in qq]));rot.q=qq.copy()
            coef=ticks/den
            for t in gt[1:]:
                W=B.jets(t,gg)+(bp@coef)@rot.at(t).T
                try:v=shape(W,B.g['fun'],rf)[0]
                except (ArithmeticError,np.linalg.LinAlgError) as exc:
                    last=[float(t),str(exc)];break
                if not np.isfinite(v).all():raise ArithmeticError('nonfinite contact')
                count+=1
                for k in range(4):
                    a=int(v[:,k].argmax())
                    if v[a,k]>z[k]:z[k]=v[a,k];where[k]=[t,*gg[a]]
                if z.max()>=1:
                    last=[float(t),float(z.max())];break
        if i==13 and z.max()>=1 and last is None:last=[0.,float(z.max())]
        stats[str(i)]=dict(physical_choice=i,field_diameter_certificate=cert,field_diameter_upper=str(width),
            old_diameter_cap=before['initial_diameter'],new_diameter_cap=str(new),signed=signed,image=before['image'],
            previous_unchanged_samples=len(gt) if i==11 else 1,previous_maxima_after_radius_change=(np.asarray(orig['shape'][str(i)])*ratio).tolist(),
            new_times_tested=count,first_failed=last,sampled_max=z.tolist(),locations=where.tolist(),
            passed_all_four_on_original_complete_sample=(last is None and (i==11 or count==len(gt)-1) and z.max()<1))
    rec=dict(prior=B.bound,material_shape=orig['incoming_disk'],base_diameter=str(B.parent_cap),cache_error=cache_error,original_samples=[len(gt),len(gg)],states=stats)
    report(out,'sharp_true_initial_diameters_and_the_previously_unreached_geometry_of_two_saved_global_world_fields.json',rec)
    print('same Fourier fields after directed initial diameter bounds',rec,flush=True)

if __name__=='__main__':main()
