"""Price all material directions and times of an accepted harmonic torus with independent endpoint disk charts."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,json
import numpy as np
from flint import ctx
from complete_ellipsoid_chart_windows import certify_chart
import actual_harmonic_shape_loads as parent
from independent_pinned_disk_fields import UNIT,NODES,AXES,separation
from selected_harmonic_and_unfinished_matrix_runs import HARM_RUN,HARM_ZIP
from retained_independent_disk_movie import DISK_RUN,DISK_ZIP,DISK_REPORT,DISK_PARAMS
from halfdensity_shape_loads import law
OUT='all_spatial_and_temporal_metric_windows_of_the_actual_independent_endpoint_disk_torus.json'
def main():
    ctx.prec=196;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    orig=json.loads((p/parent.OUT).read_text());new=json.loads((p/DISK_REPORT).read_text())
    idx=new['selected'];row=orig['trials'][orig['selected']]
    if not orig['finished'] or orig['selected']!=1 or not new['finished'] or idx is None or (new['parent'],new['archive'])!=(HARM_RUN,HARM_ZIP):raise ValueError('missing physical donor or accepted material disk field')
    if set(row['tube']['certified_slabs'])!=set(range(435)) or row['tube']['remaining_box_counts']!=[0,0]:raise ValueError('rolling movie mismatch')
    with np.load(p/parent.PAR,allow_pickle=False) as z,np.load(p/DISK_PARAMS,allow_pickle=False) as a:
        K=z['controls'];d=int(z['spatial_denominator']);ref=z['reference_controls'];rd=int(z['reference_spatial_denominator']);f=z['log_metric'];fd=int(z['log_metric_denominator']);pr=z['initial_product'];tau=z['clock'];sha=hashlib.sha256(K.tobytes(order='C')).hexdigest()
        fields=a['coefficients'];centers=a['centers'];radii=a['radii'];n=len(centers)
        if (str(z['world_sha256'].item()),new['source_control'],str(a['base_control'].item()))!=(sha,)*3 or int(a['base_run'])!=HARM_RUN or str(a['base_archive'].item())!=HARM_ZIP or int(z['choice'])!=1 or int(a['choice'])!=idx:raise ValueError('different full physical control')
        if int(a['unit'])!=UNIT or not np.array_equal(a['nodes'],NODES) or not np.array_equal(a['axes'],AXES) or not np.array_equal(a['clock'],tau) or len(tau)!=436 or not np.array_equal(centers,new['centers']) or not np.array_equal(radii,new['radii']):raise ValueError('different exact chart coefficients or physical time')
    xdim=4*n;lip=2*int(np.max(abs(fields[:,:xdim])))
    if not 3<=n<=42 or fields.shape!=(len(NODES),xdim+len(AXES)) or fields.dtype.kind!='i' or [lip,UNIT]!=new['uniform_chart_lip'] or lip>=UNIT or not np.any(fields[:,xdim:]) or np.min(fields[:,xdim:])<0 or fields[[0,-1],xdim:].any() or np.max(abs(fields))>=UNIT:raise ValueError('lost the true positive chart or physical world')
    cap=F(*row['endpoint']['D_rational']);witness=new['witness'];marks=np.unique(np.array(witness['points']),axis=0)
    law.parent.certified.DEN=d
    ep=law.parent.certified.endpoints(K[0],K[-1],np.array(witness['points']),witness['weighted'],cap)
    if ep!=witness['proof'] or not ep['valid']:raise ValueError('the marker coordinates do not reproduce the signed endpoint certificate')
    for j,(z,r) in enumerate(zip(centers,radii)):
        if not 0<r<.05 or np.any(z<0) or np.any(z>=1):raise ValueError('malformed periodic disk')
        if any(not np.array_equal(z,x) and separation(z,x)<=F(float(r))**2 for x in marks):raise ValueError('a selected disk moves a protected real marker')
        if any(separation(z,x)<=(F(float(r))+F(float(s)))**2 for x,s in zip(centers[:j],radii[:j])):raise ValueError('the closed disk supports meet')
    alpha=min(F(1),F((F(258686377,10**8)*2**26/cap).__floor__(),2**26))
    if not 0<alpha<=1 or alpha*cap>F(258686377,10**8):raise ArithmeticError('invalid common geometric scale')
    def line(vals):return ' '.join(str(int(t)) for t in vals)+'\n'
    Path('marked-disk-physical-controls.meta').write_text(line([len(NODES),n,UNIT,alpha.numerator,alpha.denominator])+''.join(line([k,*r]) for k,r in zip(NODES,fields)))
    np.column_stack([centers,radii]).astype('<f8').tofile('marked-disk-centers-and-radii.f64')
    w=F(int(pr[0]),8);c=F(int(pr[1]),int(pr[2]))
    if F(float(c))!=c:raise ValueError('static target product scalar must exactly round-trip')
    result=certify_chart(K,ref,w,c,d,rd,f,fd,'complete_physical_marked_disk_gram.hpp')
    result.update(finished=True,donor=HARM_RUN,donor_archive=HARM_ZIP,source=DISK_RUN,source_archive=DISK_ZIP,choice=idx,chart_lip=[lip,UNIT],physical_scale=str(alpha),initial_diameter_cap=str(alpha*cap),tube_radius=str(alpha*cap/10),unscaled_endpoint=ep)
    (o/OUT).write_text(json.dumps(result))
    print('entire registered and physically changed disk-world torus metric',result['tests'],result['counts'],result['point_exclusions'],flush=True)
if __name__=='__main__':main()
