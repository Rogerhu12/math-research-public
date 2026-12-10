"""Price the missing geometry of the five saved whole ruled fields, retaining the original metric prices."""
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from actual_whole_ruled_torus_step import PhysicalParent,DEN
from actual_integrable_bent_cylinder_torus_step import points,sample_disks,unique_rows,report,digest
from common_ruled_auxiliary import RuledWorld
from finite_cylindrical_world_cones import shape
from integrable_rotating_cylinder_world import quaternion_matrix


def true_displacement(q,waves,angles,k,tick):
    theta=lambda a,b:2*arb.pi()*(int(a)*q[0]+int(b)*q[1])
    aa=arb(.40).union(arb(2)/5);bb=arb(.21).union(arb(21)/100)
    s=aa*(theta(1,0)-arb(float(angles[0]))).cos()+bb*(theta(1,1)-arb(float(angles[1]))).cos()
    k=arb(float(k));w=(1+k*k).sqrt();co=(w*s).cos();si=(w*s).sin();z=arb(0)
    ga=[[k*k/(w*w),z,k/(w*w)],[1/(w*w),z,-k/(w*w)],[z,1/w,z]]
    ta=[[z,z,z],[z,arb(1),z],[-1/w,z,k/w]]
    bi=[[-k*ga[0][0]+k,z,1-k*ga[0][2]],[-k*v for v in ga[1]],[-k*v for v in ga[2]]]
    frame=[ga,ta,bi]
    c=[arb(int(v))/DEN for v in tick]
    integrals=[[s,si/w,(1-co)/w],[s*s/2,s*si/w+(co-1)/(w*w),-s*co/w+si/(w*w)]]
    ans=[sum(c[3*m+j]*integrals[m][l]*frame[j][l][a] for m in range(2) for j in range(3) for l in range(3)) for a in range(3)]
    h=z
    for j,(a,b) in enumerate(waves):
        u=theta(a,b);h+=(c[6+2*j]*u.cos()+c[7+2*j]*u.sin())/(2*arb.pi()*arb(int(a*a+b*b)).sqrt())
    return [v+h*(ga[0][a]+co*ga[1][a]+si*ga[2][a]) for a,v in enumerate(ans)]


def signed_bound(B,rule,tick,old):
    # Proper endpoint rotations drop out of each weighted centered norm.
    numer=arb(B.endpoint['initial_diameter']).lower()
    s=arb(.40).union(arb(2)/5)+arb(.21).union(arb(21)/100)
    coeff=[abs(arb(int(w)))/DEN for w in tick]
    cap=s*sum(coeff[:3])+s*s*sum(coeff[3:6])/2
    cap+=sum((coeff[6+2*i]+coeff[7+2*i])/(2*arb.pi()*arb(int(v@v)).sqrt()) for i,v in enumerate(rule.waves))
    upper=(arb(B.endpoint['initial_diameter'])+2*cap).upper();witness=[];loss=[];grid=points((25,29))
    for j,mark in enumerate(B.proof['signed']):
        wt=[arb(float(w)) for w in mark['weights']];mass=sum(wt);total=arb(0)
        for clock in (rule.curvature[0],rule.curvature[-1]):
            values=[]
            for key in mark['labels']:
                k=int(key);i,l=divmod(k,29)
                q=[(arb(i)/25).union(arb(float(grid[k,0]))),(arb(l)/29).union(arb(float(grid[k,1])))]
                values.append(true_displacement(q,rule.waves,rule.shift,clock,tick))
            center=[sum(w*v[a] for w,v in zip(wt,values))/mass for a in range(3)]
            var=sum(w*sum((v[a]-center[a])**2 for a in range(3)) for w,v in zip(wt,values))/mass
            total+=max(arb(0),var.upper()).sqrt()
        loss.append(str(total.upper()))
        refined=((numer*arb(B.endpoint['signed'][j])-total)/upper).lower()
        generic=((numer*arb(B.endpoint['signed'][j])-2*cap)/upper).lower()
        witness.append(str(max(generic,refined)))
    return dict(diameter=str(upper),image=str((arb(B.endpoint['image'])-2*cap).lower()),signed=witness,centered_loss=loss)


def main():
    ctx.prec=170;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    B=PhysicalParent(p);bound=B.bound
    f=np.load(p/'genuine_ruled_world_and_its_frozen_physical_section_mean_metric.npz')
    rec=json.loads((p/'the_new_ruled_worlds_and_their_actual_positive_mean_section_metrics_on_the_registered_torus.json').read_text())
    if bound['run']!=48471085696 or B.index!=5 or str(f['old_world'])!=digest(B.K) or int(f['incoming_disk'])!=5 or int(f['denominator'])!=DEN or rec['geometry'] or rec['physical_selection'] is not None:
        raise ArithmeticError('wrong physical fields or repeated existing geometry')
    R=np.stack([quaternion_matrix(v) for v in f['rotation_quaternions']])
    rule=RuledWorld(f['rotation_time'],R,f['waves'],f['phase_shift'],f['curvature'])
    rule.rotation.q=f['rotation_quaternions'].copy()
    ticks=f['ticks'];controls=ticks/DEN
    mac=[signed_bound(B,rule,v,old) for v,old in zip(ticks,rec['endpoint_bounds'])]
    geo=unique_rows(np.vstack((points((53,61),.713),points((39,45),.427),sample_disks(B.patches,41),B.g['q'][::3])))
    gt=np.unique(np.r_[B.ts,(np.arange(89)+.419)/89,f['harmonic_times']]);gl=rule.material(geo)
    maxima=np.zeros((len(ticks),4));where=np.zeros((len(ticks),4,3));bad={}
    for t in gt:
        Y=B.jets(t,geo);E=rule.design(t,gl)
        for i,c in enumerate(controls):
            if i in bad:continue
            r=float(arb(mac[i]['diameter']).upper())/10
            try:z=shape(Y+E@c,B.g['fun'],r)[0]
            except (ArithmeticError,np.linalg.LinAlgError) as exc:
                if not i:raise
                bad[i]=[float(t),str(exc)];continue
            if not np.isfinite(z).all():
                if not i:raise ArithmeticError('nonfinite parent')
                bad[i]=[float(t),'nonfinite candidate'];continue
            for j in range(4):
                k=int(z[:,j].argmax())
                if z[k,j]>maxima[i,j]:maxima[i,j]=z[k,j];where[i,j]=[t,*geo[k]]
            if i and maxima[i].max()>=1:bad[i]=[float(t),float(maxima[i].max())]
    peak=np.max(rec['fixed_mean_spectrum'],axis=1);h=np.asarray(rec['harmonic_area_prices'])
    eligible=[i for i in range(1,len(ticks)) if i not in bad and peak[i]<peak[0] and h[i,1]<h[0,1]
              and min(map(arb,mac[i]['signed']))>arb(3)/10 and arb(mac[i]['image'])>0]
    chosen=min(eligible,key=lambda i:(peak[i],h[i,1])) if eligible else 0
    data=dict(original=bound,parent=digest(B.K),candidate_specific_static_section_means=True,original_metric_work_repeated=False,
              gains=rec['gains'],selected=chosen,eligible=eligible,sites=[len(gt),len(geo)],shape=maxima.tolist(),
              locations=where.tolist(),failure=bad,endpoint=mac,saved_spectra=rec['fixed_mean_spectrum'],
              saved_rms=rec['rms'],saved_marked=rec['harmonic_area_prices'])
    report(out,'actual_geometry_and_centered_material_marks_of_the_saved_twenty_two_coordinate_ruled_worlds.json',data)
    print('all saved ruled-world geometry and independent centered witnesses',data,flush=True)

if __name__=='__main__':main()
