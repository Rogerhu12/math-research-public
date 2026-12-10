"""Measure the intrinsic curvature of the immutable mean of six actual ruled-quarter tensor sections."""
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from actual_whole_ruled_torus_step import PhysicalParent,DEN
from actual_integrable_bent_cylinder_torus_step import points,digest,sample_disks,unique_rows,report
from common_ruled_auxiliary import RuledWorld
from integrable_rotating_cylinder_world import quaternion_matrix

def target(B,rule,c,indices,q):
    loc=rule.material(q)
    W=np.stack([B.jets(B.ts[i],q)+rule.design(B.ts[i],loc)@c for i in indices])
    # Xi has six physical Cartesian triples; every component has the same registered material labels.
    X=W.transpose(1,2,0,3).reshape(len(q),6,-1)/np.sqrt(len(indices))
    T=X[:,1:3];A=X[:,3:];g=T@T.swapaxes(1,2);det=np.linalg.det(g)
    if min(det)<=0:raise ArithmeticError('nonpositive candidate metric')
    conn=(A@T.swapaxes(1,2))@np.linalg.inv(g)
    normal=A-conn@T
    h=(np.sum(normal[:,0]*normal[:,2],axis=1)-np.sum(normal[:,1]**2,axis=1))/det
    Kext=((A[:,0]*A[:,2]).sum(1)-(A[:,1]**2).sum(1)
        -(conn[:,0]*(A[:,2,None]@T.swapaxes(1,2))[:,0]).sum(1)+(conn[:,1]*(A[:,1,None]@T.swapaxes(1,2))[:,0]).sum(1))/det
    if np.max(abs(h-Kext))>2e-8*max(1.,abs(h).max()):raise ArithmeticError('independent Gauss contractions')
    return h,np.sqrt(det),np.linalg.eigvalsh(g)

def main():
    ctx.prec=155;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);B=PhysicalParent(p)
    saved=np.load(p/'genuine_ruled_world_and_its_frozen_physical_section_mean_metric.npz')
    rec=json.loads((p/'actual_geometry_and_centered_material_marks_of_the_saved_twenty_two_coordinate_ruled_worlds.json').read_text())
    if B.index!=5 or rec['selected']!=3 or int(saved['denominator'])!=DEN or str(saved['old_world'])!=digest(B.K):raise ArithmeticError('incorrect real mean-section tensor')
    rule=RuledWorld(saved['rotation_time'],np.stack([quaternion_matrix(q) for q in saved['rotation_quaternions']]),
        saved['waves'],saved['phase_shift'],saved['curvature']);rule.rotation.q=saved['rotation_quaternions'].copy()
    c=saved['ticks'][3]/DEN;indices=list(map(int,saved['reference_knots']));base=B.endpoint;D=arb(rec['endpoint'][3]['diameter']).upper()
    # D0(new) >= D0(old)-2||V(0)||; the former lower bound predates both the disks and the ruled field.
    S=arb(.40).union(arb(2)/5)+arb(.21).union(arb(21)/100);coeff=[abs(arb(int(v)))/DEN for v in saved['ticks'][3]]
    b=S*sum(coeff[:3])+S*S*sum(coeff[3:6])/2+sum((coeff[6+2*i]+coeff[7+2*i])/(2*arb.pi()*arb(int(k@k)).sqrt()) for i,k in enumerate(rule.waves))
    low=(arb(base['original_diameter_lower'])-2*arb(base['sup_displacement'])-2*b).lower()
    if low<=0:raise ArithmeticError('physical diameter lower')
    records=[];badpoints=[];checks=[]
    for grid,off in [((49,57),.231),((97,109),.517),((193,219),.379)]:
        q=points(grid,off);z=[target(B,rule,c,indices,chunk) for chunk in np.array_split(q,(len(q)+3000)//3001)]
        K=np.concatenate([v[0] for v in z]);rho=np.concatenate([v[1] for v in z]);ev=np.concatenate([v[2] for v in z])
        lo=int(K.argmin());hi=int(K.argmax());badpoints.extend([q[lo],q[hi]])
        recg=dict(grid=list(grid),material_offset=off,minimum=float(K[lo]),maximum=float(K[hi]),where=[q[lo].tolist(),q[hi].tolist()],
            area=float(rho.mean()),signed_integral=float((K*rho).mean()),positive_integral=float((np.maximum(0.,K)*rho).mean()),
            normalized_peak_using_lower_D=float(low)**2*float(abs(K).max())/100,
            normalized_peak_using_upper_D=float(D)**2*float(abs(K).max())/100,
            tensor_eigen_range=[float(ev[:,0].min()),float(ev[:,1].max())])
        records.append(recg)
    material=unique_rows(np.vstack((saved['held_material'],sample_disks(B.patches,57),badpoints)))
    steps=[.004,.0008,.00016,.000032]
    extreme=None
    for step in steps:
        z=[target(B,rule,c,indices,chunk)[0] for chunk in np.array_split(material,(len(material)+2600)//2601)];K=np.concatenate(z);lo=K.argmin();hi=K.argmax()
        extreme=[float(K[lo]),float(K[hi]),material[lo].tolist(),material[hi].tolist()]
        checks.append(extreme)
        near=np.mgrid[-3:4,-3:4].reshape(2,-1).T
        material=unique_rows(np.vstack(((material[lo]+step*near)%1,(material[hi]+step*near)%1)))
    ans=dict(parent=48475212099,ruled_index=3,knots=indices,old_world=digest(B.K),true_diameter_lower=str(low),true_diameter_upper=str(D),
        tensor='arithmetic mean of the six installed quarter sections',grids=records,worst_refinements=checks,extreme=extreme,
        curvature_type='numerical two-jet Gauss equation using the 18-dimensional isometric mean-section immersion')
    report(out,'the_intrinsic_gaussian_curvature_of_the_actual_fixed_ruled_quarter_six_section_tensor.json',ans)
    print('six true ruled-quarter sections and the curvature of their immutable mean metric',ans,flush=True)

if __name__=='__main__':main()
