"""Exact embedding, image separation, and diameter transfer for the registered projective position."""
import argparse
import hashlib
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np

def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def upper_sqrt(q):
    import math
    scale=10**28
    return Q(math.isqrt((q*scale**2).numerator//(q*scale**2).denominator)+1,scale)
def lower_sqrt(q):
    import math
    scale=10**28
    return Q(math.isqrt((q*scale**2).numerator//(q*scale**2).denominator),scale)
def unchanged_labels(native,overlay,right,slower):
    spec=importlib.util.spec_from_file_location('triangle',Path(__file__).with_name('3f95_short_waist_material_rigid_witness.py'))
    w=importlib.util.module_from_spec(spec);spec.loader.exec_module(w)
    cs=[w.Box(q)*Q(1,2) for q in (2,1,-1,-2,-1,1)]
    b=w.sqrtbox(w.Box(3))*Q(1,2);ss=[w.Box(0),b,b,w.Box(0),-b,-b]
    high=w.Box('1.5858100','1.5858113');low=2*w.Box('1.4816970305','1.4816970308')-high
    corrections=[[w.Box(0) for d in range(3)] for _ in range(6)]
    for path in (native,overlay):
        with np.load(path,allow_pickle=False) as z:
            spans=int(z['spans']);mult=int(z['equator_multiplicity']);ks=z['ks']
            c=w.half_controls(z['c'].reshape(spans+mult-2,2*len(ks)+1,3),spans,mult)
        for i in range(6):
            tr=[w.Box(1)]+[cs[(int(k)*i)%6] for k in ks]+[ss[(int(k)*i)%6] for k in ks]
            corrections[i]=[a+sum(t*z for t,z in zip(tr,col)) for a,col in zip(corrections[i],c.T)]
    radii=[];slopes=[]
    for i,(a,b,c) in enumerate(corrections):
        rad=high if i%2==0 else low
        # h=pi/3 is a rigid rotation of one of these six labelled vectors.
        x=rad*cs[i]+a;y=rad*ss[i]+b
        nearest=lambda t:Q(0) if t.l<=0<=t.h else min(abs(t.l),abs(t.h))
        rr=lower_sqrt(nearest(x)**2+nearest(y)**2)
        if rr<=right or max(abs(c.l),abs(c.h))>=slower*rr:raise ValueError('ambient support reaches a labelled endpoint')
        radii.append(rr);slopes.append(max(abs(c.l),abs(c.h))/rr)
    return min(radii),max(slopes)

def evaluate(native,overlay,height,ray):
    if sha(native)!='257f7a85dd4703ed578de58befd22131323b66064c9579db59c2094ff100f77f' or sha(overlay)!='b4b01e5c84908174bdda341ad933756cb94ef089fbb832b723990fb7d492d1a8':
        raise ValueError('different R436 labelled equator')

    if sha(height)!='06ecc92fe9109e57c4abbc98aae52a3b7e9c21111df7d1aa0a92903b44c73b8d' or sha(ray)!='da448bdb135c61b7cb3cee6cd4d16b6b371510fe905787fda5af7a89e54fe025':
        raise ValueError('geometry transfer requires these complete registered physical inputs')
    with np.load(height,allow_pickle=False) as z:
        if str(z['previous'])!='e8c98584c2f4c2f090eeb300f1c1544e2145aca38e2111d72edde8731982ea62':raise ValueError('incorrect certified R436 ancestor')
        cs=z['c']
        if list(z['ks'])!=[0,3,-3,6,-6] or cs.shape!=(2,23,5):raise ValueError('different height tensor')
        height_right=Q(float(z['right']))
        coeffs=[[list(map(lambda x:Q(float(x)),row)) for row in sheet] for sheet in cs]
        # Convex spline weights multiply entire angular rows. Each real sin/cos pair is bounded by its Euclidean norm.
        def row_norm(row):
            return abs(row[0])+upper_sqrt(row[1]**2+row[2]**2)+upper_sqrt(row[3]**2+row[4]**2)
        M=max(row_norm(row) for sheet in coeffs for row in sheet)
        # More precise monotonicity uses the literal difference between matching upper/lower angular controls.
        diff=max(row_norm([a-b for a,b in zip(u,v)]) for u,v in zip(*coeffs))
    with np.load(ray,allow_pickle=False) as z:
        ids=list(map(lambda x:Q(float(x)),z['coefficients']))
        s,w,amp,start,end=ids
        if not (0<w<s and 0<start<end and amp>0):raise ValueError('expected inward reciprocal-radius well')
    marker_r,marker_s=unchanged_labels(native,overlay,height_right,s-w)
    parent_norm=upper_sqrt(Q('3.409883245'))
    # R436 gives this global norm bound on the moving part, i.e. every point that the ambient maps can move.
    parent_diameter=Q('3.69317385')
    factor=parent_norm*amp
    ray_shift=(parent_norm+M)*factor/(1-factor)
    vertical_derivative=1-Q(15,8)*diff
    if vertical_derivative<=0 or factor>=1:raise ArithmeticError('ambient derivative failed')
    displacement=M+ray_shift
    diameter=parent_diameter+2*displacement
    material=Q('0.18522003208')
    # R436 moving-image separation and the original static-domain distance are both strict.
    image_gap=min(lower_sqrt(Q('.02598725'))-displacement,Q('.55804130'))
    if image_gap<=0:raise ArithmeticError('image gap no longer paid')
    return dict(marker_minimum_radius=str(marker_r),marker_maximum_absolute_slope=str(marker_s),input_height=sha(height),input_ray=sha(ray),physical='4e71429ec0137ceb3eee10bca1e1bc3c113325397a0846820ed86d25cc04ca48',
        target='53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d',
        height_amplitude=str(M),height_vertical_derivative_lower=str(vertical_derivative),ray_displacement_upper=str(ray_shift),
        total_displacement_upper=str(displacement),diameter_upper=str(diameter),material_lower=str(material),labelled_ratio_lower=str(material/diameter),
        image_point_separation_lower=str(image_gap),material_pass=material/diameter>Q(1,20),
        display=dict(height=float(M),D=float(diameter),ratio=float(material/diameter),image_point_gap=float(image_gap)))
if __name__=='__main__':
    p=argparse.ArgumentParser()
    for n in ('native','overlay','height','ray'):p.add_argument(n,type=Path)
    o=p.parse_args();print(json.dumps(evaluate(o.native,o.overlay,o.height,o.ray)),flush=True)
