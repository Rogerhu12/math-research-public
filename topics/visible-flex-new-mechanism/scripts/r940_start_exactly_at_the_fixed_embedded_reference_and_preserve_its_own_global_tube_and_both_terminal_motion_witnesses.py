"""Use a truly admissible embedded reference as the initial image.

After a simultaneous fixed change of all material coordinates its
initial metric is exactly the raw first form of the selected section.
Only translations at later times are used for this first path.  They
do not affect its actual images.  Both endpoint signs and the image
motion are bounded for precisely that path and its own initial diameter.
"""
from pathlib import Path
from fractions import Fraction
import json,subprocess
import numpy as np
from flint import arb,ctx
from geometry import Basis
from registered_harmonic_balanced import points,mix
from direct_positive_harmonic_torus import SH,DEN,direct_diameter,sparse_weights
from complete_geometric_coverage_of_the_frozen_metric_world import actual
from actual_between_site_two_contacts import dlower
from section_chord_integrable_bending_branch import sharp
from eight_actual_world_and_one_full_tensor import Stage,TARGET
from joint_after_post_parallel import compiled
from certify_dynamic_full_step import strings,NET,MAIN
from certify_complete_areas_and_material_motion import moments,gauss10,quadratic,at,fr
from joint_true_area_material_torus import area_and_gradient
from time_dependent_material_clocks_of_frozen_section import range0
from forward_bounds import I
from constant_area_parallel_repair import report

def exact_area(x):return fr(Fraction(float(x)))
def sign_price(P,R,q,shift,sc,D,old):
    X=Basis(q,*SH,0).jets(P/DEN)[:,0];Y=Basis(q+shift,*SH,0).jets(R/DEN)[:,0]
    out=[];used=[];lo,hi=sc
    for sign,seed in zip((1,-1),old):
        w=sparse_weights(X,float(((lo+hi)/2).mid())*Y,seed)
        ids=np.flatnonzero(w>1.e-13)
        first=[at(P,q[j],DEN) for j in ids];last=[]
        for j in ids:
            p=q[j]+shift
            delta=[abs(fr(Fraction(float(q[j,k])))+fr(Fraction(float(shift[k])))-fr(Fraction(float(p[k])))) for k in range(2)]
            box=list(at(R,p,DEN))
            for k in range(3):
                radius=sum(delta[h]*SH[h]*int(abs(np.roll(R[...,k],-1,axis=h)-R[...,k]).max())/DEN for h in (0,1))
                box[k]+=arb(0,radius.upper())
            last.append(box)
        a,b,c=quadratic(first,last,dict(labels=list(range(len(ids))),weights=w[ids].tolist(),sign=sign))
        v=a-c*c/b
        if c/b<lo:v=a+b*lo**2-2*c*lo
        elif c/b>hi:v=a+b*hi**2-2*c*hi
        out.append(str((v.sqrt()/D).lower()) if v>0 else '0')
        used.append(dict(labels=ids.tolist(),weights=w[ids].tolist()))
    return out,used

def main():
    ctx.prec=176;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);read=lambda name:np.load(p/name)
    f,K,_,_=actual(read);times=f['time'];source=read('one_true_torus_section_certified_at_its_own_initial_diameter_and_fitted_to_all_registered_world_times.npz')
    status=json.loads((p/'initial_image_admissibility_of_the_unscaled_reference_sections_and_one_common_registered_metric.json').read_text())['status']
    bank=read('whole_harmonic_material_atlas_and_positive_common_density_on_the_balanced_parallel.npz')['motion_weights']
    ids=[r['knot'] for r in status if r['positive']];selected=int(source['knot'])
    if selected not in ids:raise ArithmeticError('unproved initial reference')
    gs=gauss10();frozen=moments(I(K[0]/DEN),gs,2)
    q=points((25,29));ref=points((51,57),.261);BA=Basis(points((75,81),.317),*SH,1)
    trial=[];out=[];ar={};ds={};lo={};sections={}
    def cache(j):
        if j not in ar:
            ar[j]=moments(I(K[j]/DEN),gs,2)
            ds[j]=direct_diameter(K[j]);lo[j]=dlower(K[j])[0]
            sections[j]=area_and_gradient(K[j]/DEN,BA)
    for i in ids:
        if i==0:continue
        cache(i);P=K[i];upper=arb(int(ds[i][0]))/int(ds[i][1]);s0=(frozen[0]/ar[i][1]).sqrt().lower()
        inherited=next(row['inherited'] for row in status if row['knot']==i)
        few=np.unique(np.r_[0,len(times)-1,np.arange(0,len(times),24)])
        pool=[]
        for j in few:
            j=int(j)
            if j==i:continue
            # The dyadic material displacement is an explicit design variable.
            shift=np.rint((mix(f['shift_time'],times[j],f['registered_shift'])-mix(f['shift_time'],times[i],f['registered_shift']))*65536)/65536
            sj=area_and_gradient(K[j]/DEN,BA);scale=np.sqrt(sections[i]/sj)
            X=Basis(q,*SH,0).jets(P/DEN)[:,0];Y=scale*Basis(q+shift,*SH,0).jets(K[j]/DEN)[:,0]
            vals=[]
            for sign,w in zip((1,-1),bank):
                wp=sparse_weights(X,Y,w);Xc=X-wp@X;Yc=Y-wp@Y;C=Xc.T@(wp[:,None]*Yc);S=np.linalg.svd(C,compute_uv=False)
                v=wp@((Xc**2+Yc**2).sum(1))-2*(S[0]+S[1]+sign*np.sign(np.linalg.det(C))*S[2]);vals.append(np.sqrt(max(0,v))/float(upper))
            pool.append((min(vals),j,shift))
        pool.sort(key=lambda x:-x[0])
        for _,j,shift in pool[:3]:
            cache(j);sl=(ar[i][0]/ar[j][1]).sqrt().lower();su=(ar[i][1]/ar[j][0]).sqrt().upper()
            marks,bank2=sign_price(P,K[j],q,shift,(sl,su),upper,bank)
            image=max(arb(0),(sl*lo[j]-upper)/2,(lo[i]-su*arb(int(ds[j][0]))/int(ds[j][1]))/2)
            section=Basis(ref,*SH,1).jets(P/DEN)[:,1:3];G=section@section.swapaxes(1,2)
            sm=np.unique(np.r_[np.linspace(0,1,75),np.arange(0,1,.03123),1.]);bounds=[]
            for t in sm:
                tau=(1-t)*times[i]+t*times[j];Y=mix(times,tau,K)/DEN
                s2=sections[i]/area_and_gradient(Y,BA)
                T=Basis(ref+t*shift,*SH,1).jets(Y)[:,1:3]
                bounds.append(range0(s2*(T@T.swapaxes(1,2)),G))
            bounds=np.asarray(bounds);item=dict(start=i,end=j,initial_exact=True,times=[float(times[i]),float(times[j])],
                raw_initial_D=list(map(int,ds[i])),physical_initial_D_upper=str((upper*(frozen[1]/ar[i][0]).sqrt()).upper()),
                inherited_entire_tube=bool(inherited),shift_numerator=np.rint(shift*65536).astype(int).tolist(),denominator=65536,
                marked_lower=marks,image_lower=str((image*s0).lower()),spectrum=[bounds[:,0].min(),bounds[:,1].max()])
            trial.append(item);out.append(bank2)
            print('one fixed true reference metric with an exact zero-strain initial image and registered terminal',item,flush=True)
    # Check other phases with the new initial diameter. A static certificate on
    # the first section alone does not raise the tube guarantee of the whole path.
    S=read('complete_raw_area_and_scale_of_the_selected_free_initial_world.npz')
    if S['D'].tolist()!=list(map(int,direct_diameter(K[0]))) or len(S['area'])!=len(times)-1:
        raise ArithmeticError('incorrect area certificate for the physical mother')
    fun=compiled();qg=points((51,57),.527);bg=Basis(qg,*SH,2);stored={}
    Path('section-path.cpp').write_text(''.join(strings())+NET+MAIN)
    program=Path('section-path').resolve()
    for entry in trial:
        if entry['inherited_entire_tube'] or min(map(arb,entry['marked_lower']))<=arb('.3') or arb(entry['image_lower'])<=0:continue
        i=entry['start'];j=entry['end'];left,right=sorted((i,j));dn,dd=ds[i];negative=[]
        for k0 in np.unique(np.r_[j,np.linspace(left,right,17).astype(int)]):
            k0=int(k0)
            if k0==i:continue
            tag=(i,k0)
            if tag not in stored:
                Z=K[k0];ww=bg.jets(Z/DEN);G=ww[:,1:3]@ww[:,1:3].swapaxes(1,2)
                loarea=S['area'][min(k0,len(K)-2),1 if k0<len(K)-1 else 5]
                if k0:loarea=max(loarea,S['area'][k0-1,5])
                true_low=lo[i]*(exact_area(loarea)/ar[i][1]).sqrt().lower()
                st=Stage(ww,None,qg,qg,G,np.zeros((*TARGET,3)),float(true_low.mid())/10,fun)
                stored[tag]=sharp(Z,st,qg,true_low)
            if any(arb(a)>1 for a in stored[tag]):
                negative=[k0,*stored[tag]];break
        entry['strict_failed_phase']=negative
        if negative:
            print('new initial diameter rejects an intervening genuine phase',i,j,negative,flush=True);continue
        if not program.exists():
            subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','section-path.cpp','-o',str(program)],check=True)
        wd=Path('path_'+str(i)+'_'+str(j));outdir=wd/'world';outdir.mkdir(parents=True,exist_ok=True)
        target=outdir/'world-time-spline-sites.bin';target.write_bytes((K.astype('<f8')/DEN).tobytes())
        lower=[]
        for k0 in range(left,right):
            upper=max(exact_area(a) for a in S['area'][k0,2::2]);bnd=(ar[i][0]/upper).sqrt().lower()
            lower.append(int((bnd*2**32).floor().unique_fmpz()))
        (wd/'chosen-full-step-slabs.txt').write_text(''.join(f'{h} {z}\\n' for h,z in zip(range(left,right),lower)))
        try:subprocess.run([str(program),str(dn),str(dd)],cwd=wd,check=True)
        finally:target.unlink(missing_ok=True)
        C=np.loadtxt(outdir/'continuous-new-full-step-slab-counts.txt',ndmin=2,dtype=np.int64)
        if C[:,0].tolist()!=list(range(left,right)) or C[:,1].tolist()!=lower:raise ArithmeticError('incorrect path scale')
        entry['counts']=C.sum(0).tolist();entry['new_complete_tube']=C[:,5].sum()==0 and C[:,-1].sum()==0
        entry['new_complete_tube']=bool(entry['new_complete_tube'])
        for file in outdir.glob('*.txt'):(o/(str(i)+'_'+str(j)+'_'+file.name)).write_bytes(file.read_bytes())
        print('new interval with its actual initial section diameter',entry,flush=True)
    def score(a):
        return max(1-a['spectrum'][0],a['spectrum'][1]-1)
    qualified=[i for i,a in enumerate(trial) if (a['inherited_entire_tube'] or a.get('new_complete_tube')) and min(map(arb,a['marked_lower']))>arb('.30') and arb(a['image_lower'])>0]
    best=min(qualified,key=lambda j:score(trial[j])) if qualified else None
    if best is not None:
        v=trial[best];np.savez_compressed(o/'one_exactly_initial_matched_reference_and_a_certified_geometric_terminal_path.npz',
            start=v['start'],end=v['end'],shift_numerator=v['shift_numerator'],denominator=v['denominator'],
            initial_metric_raw=np.int64(v['start']),time=times)
    report(o,'matching_the_reference_exactly_at_the_initial_image_and_preserving_its_own_diameter_and_motion.json',
           dict(original_choice=selected,selected=best,qualified=qualified,trials=trial,selected_measure=out[best] if best is not None else []))
if __name__=='__main__':main()
