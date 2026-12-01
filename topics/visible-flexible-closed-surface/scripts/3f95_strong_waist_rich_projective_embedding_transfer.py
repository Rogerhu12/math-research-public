"""Exact embedding, image separation, and diameter transfer for the registered projective position."""
import argparse
import hashlib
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
def evaluate(height,ray):
    if sha(height)!='06ecc92fe9109e57c4abbc98aae52a3b7e9c21111df7d1aa0a92903b44c73b8d' or sha(ray)!='da448bdb135c61b7cb3cee6cd4d16b6b371510fe905787fda5af7a89e54fe025':
        raise ValueError('geometry transfer requires these complete registered physical inputs')
    with np.load(height,allow_pickle=False) as z:
        if str(z['previous'])!='e8c98584c2f4c2f090eeb300f1c1544e2145aca38e2111d72edde8731982ea62':raise ValueError('incorrect certified R436 ancestor')
        cs=z['c']
        if list(z['ks'])!=[0,3,-3,6,-6] or cs.shape!=(2,23,5):raise ValueError('different height tensor')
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
    return dict(input_height=sha(height),input_ray=sha(ray),physical='4e71429ec0137ceb3eee10bca1e1bc3c113325397a0846820ed86d25cc04ca48',
        target='53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d',
        height_amplitude=str(M),height_vertical_derivative_lower=str(vertical_derivative),ray_displacement_upper=str(ray_shift),
        total_displacement_upper=str(displacement),diameter_upper=str(diameter),material_lower=str(material),labelled_ratio_lower=str(material/diameter),
        image_point_separation_lower=str(image_gap),material_pass=material/diameter>Q(1,20),
        display=dict(height=float(M),D=float(diameter),ratio=float(material/diameter),image_point_gap=float(image_gap)))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('height',type=Path);p.add_argument('ray',type=Path)
    o=p.parse_args();print(json.dumps(evaluate(o.height,o.ray)),flush=True)
