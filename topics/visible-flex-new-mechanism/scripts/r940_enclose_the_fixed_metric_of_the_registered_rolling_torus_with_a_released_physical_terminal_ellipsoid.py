"""Price all 435 continuous intervals after changing the actual terminal ellipsoid of the registered torus."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json
import numpy as np
from flint import ctx
from complete_ellipsoid_chart_windows import certify_chart
from released_terminal_ellipsoids import UNIT,NODE,IJ,unflatten,psd,exact_ep
from physical_ellipsoid_material_chart import proof,UNIT as MUNIT,NODES,NX,SHAPE,AXES
from terminal_signed_procrustes import marked_endpoint_data
from halfdensity_shape_loads import law
from actual_two_new_physical_tori import RUN,ZIP,REPORT,PARAMETERS
from selected_ellipsoid_movie import SELECTED_RUN,SELECTED_ZIP,MOVE_REPORT,MOVE_PARAMETERS
from retained_terminal_world import TERMINAL_RUN,TERMINAL_ZIP,TERMINAL_REPORT,TERMINAL_PARAMETERS
OUT='three_whole_foundations_for_the_actual_changed_terminal_ellipsoid_and_fixed_material_metric.json'
def main():
    ctx.prec=196;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    A=json.loads((p/REPORT).read_text());B=json.loads((p/MOVE_REPORT).read_text());C=json.loads((p/TERMINAL_REPORT).read_text())
    rb=A['trials'][A['selected']];ci=C['selected'];bi=B['selected']
    if not all(z['finished'] for z in (A,B,C)) or A['selected']!=0 or bi is None or ci is None or (B['parent'],B['archive'])!=(RUN,ZIP) or (C['parent'],C['archive'])!=(SELECTED_RUN,SELECTED_ZIP) or not rb['endpoint']['valid'] or rb['tube']['remaining_box_counts']!=[0,0] or set(rb['tube']['certified_slabs'])!=set(range(435)):raise ValueError('incompatible physical or material parent')
    with np.load(p/PARAMETERS,allow_pickle=False) as z,np.load(p/MOVE_PARAMETERS,allow_pickle=False) as a,np.load(p/TERMINAL_PARAMETERS,allow_pickle=False) as b:
        K=z['controls'];d=int(z['spatial_denominator']);ref=z['reference_controls'];rd=int(z['reference_spatial_denominator']);f=z['log_metric'];fd=int(z['log_metric_denominator']);pr=z['initial_product'];tau=z['clock']
        field=a['coefficients'];P=b['coefficients'];sha=hashlib.sha256(K.tobytes(order='C')).hexdigest()
        if any(v!=sha for v in (str(z['world_sha256'].item()),B['physical_control_sha'],C['source_control'],str(a['base_control_sha'].item()),str(b['base_sha'].item()))) or int(z['choice'])!=0 or int(a['choice'])!=bi or int(b['choice'])!=ci or int(a['base_run'])!=RUN or str(a['base_zip'].item())!=ZIP:raise ValueError('different underlying Cartesian controls')
        if len(tau)!=436 or not np.array_equal(a['clock'],tau) or not np.array_equal(b['clock'],tau) or not np.array_equal(a['nodes'],NODES) or not np.array_equal(a['material_shape'],SHAPE) or not np.array_equal(a['physical_axes'],AXES) or int(a['unit'])!=MUNIT or not np.array_equal(b['material_nodes'],NODES) or not np.array_equal(b['material_field'],field[:,:NX]) or not np.array_equal(b['nodes'],NODE) or int(b['unit'])!=UNIT or int(b['material_unit'])!=MUNIT or MUNIT!=UNIT:raise ValueError('different real material or spatial fields')
    lip=proof(field)
    if [lip,MUNIT]!=B['positive_chart_exact'] or lip>=MUNIT or P.dtype.kind!='i' or P.shape!=(len(NODE),7) or P[0].any() or not P[-1,:6].any() or np.max(abs(P))>=1<<49:raise ValueError('invalid actual released ellipsoids')
    I=np.eye(3,dtype=int).astype(object)
    for row in P:
        z=unflatten(row[:6].astype(object));u=int(row[6])
        if u<0 or not psd(z-u*I) or not psd(2*u*I-z):raise ValueError('the closed rolling transfer fails on a spatial knot')
    cap=F(*rb['endpoint']['D_rational']);law.parent.certified.DEN=d;witness=C['witness']
    base=law.parent.certified.endpoints(K[0],K[-1],np.array(witness['points']),witness['weighted'],cap)
    if base!=witness['proof'] or not base['valid']:raise ValueError('incorrect signed material marks')
    data=marked_endpoint_data(law.parent.certified,K[0],K[-1],witness);ep=exact_ep(data,cap,P)
    if ep!=C['accepted'][ci]['endpoint'] or not ep['valid']:raise ValueError('new terminal world misses its true signed bounds')
    alpha=F(262137,262144)
    if cap*alpha>F(258686377,100000000):raise ValueError('different fixed-target curvature allowance')
    txt=Path('true-positive-chart-and-ellipsoids.meta')
    def line(z):return ' '.join(str(int(v)) for v in z)+'\n'
    txt.write_text(line([len(NODES),*SHAPE,MUNIT])+''.join(line([k,*v[:NX]]) for k,v in zip(NODES,field))+line([len(NODE)])+''.join(line([k,*v[:6]]) for k,v in zip(NODE,P)))
    w=F(int(pr[0]),8);c=F(int(pr[1]),int(pr[2]))
    if F(float(c))!=c or not 0<=w<=1 or c<=0 or d&(d-1) or rd&(rd-1):raise ArithmeticError('changed exact metric constants')
    result=certify_chart(K,ref,w,c,d,rd,f,fd,'true_terminal_chart_form.hpp')
    e=ep['image_lower'];image=alpha*F(*e)
    info=dict(finished=True,physical_run=TERMINAL_RUN,physical_zip=TERMINAL_ZIP,scale=str(alpha),diameter=str(alpha*cap),rolling=str(alpha*cap/10),signed=ep['signed'],image_lower=str(image),material_lip=[lip,MUNIT],**result)
    (o/OUT).write_text(json.dumps(info));print('released terminal world on its one fixed material metric',info,flush=True)
if __name__=='__main__':main()
