"""Check the one fixed marked metric definition and the exact original-flat-metric obstruction.

This computes rational defining data, not an induced metric fitted to any numerical layer.
The direct tensor identity and the exterior error transport are proved in R212.
"""
import argparse
import hashlib
import json
import math
from fractions import Fraction as F
from pathlib import Path

BASE='c9ab14177a91a7cd49d5ba95f401032abee0d36fb0c2a9395ab4087d480a5159'
CUFF_LOWER=F('2.20232948509e-35')  # Original metric, proved in R209.

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def outward(q,upper):
    x=float(q)
    if (upper and F(x)<q) or (not upper and F(x)>q):
        x=math.nextafter(x,math.inf if upper else -math.inf)
    return x

def certify(path):
    d=json.loads(path.read_bytes())
    assert d['schema']=='held10.fixed_marked_metric.v1' and d['base_metric_sha256']==BASE
    assert d['outside_supports']=='g' and d['on_support_j']=='g+db_j tensor db_j'
    assert d['bump_formula']=='b_j(q)=h*max(1-|q-p_j|^2/r_j^2,0)^4'
    canonical=json.dumps(d,ensure_ascii=True,sort_keys=True,separators=(',',':')).encode('ascii')
    rm=F(1,10**36);rb=rm/32
    expected=[('north',[rm/4,F(0)]),('north',[F(0),rm/4]),('north',[-rm/4,F(0)]),('south',[F(0),F(0)])]
    markers=d['markers'];assert len(markers)==4
    h=F(markers[0]['height']);ks=[];radii=[];points=[]
    for j,(m,(side,point)) in enumerate(zip(markers,expected)):
        r2=F(m['radius_squared']);k=F(3326397+j,10**6)
        assert m['side']==side and list(map(F,m['center']))==point
        assert 0<r2<=rb**2 and F(m['height'])==h==k*r2/8
        assert sum(map(abs,point))+rb<CUFF_LOWER
        ks.append(k);radii.append(r2);points.append(point)
    assert h==ks[0]*rb**2/8
    for i in range(3):
        for j in range(i):
            dist2=sum((x-y)**2 for x,y in zip(points[i],points[j]))
            # (r_i+r_j)^2 <= 2(r_i^2+r_j^2).
            assert dist2>2*(radii[i]+radii[j])
    floor=(F(27,128)*ks[0])**2*radii[0]
    # |db|^2=k^2*r_j^2*u*(1-u)^6; the maximum is at u=1/7.
    maxima=[k*k*r2*F(6**6,7**7) for k,r2 in zip(ks,radii)]
    largest=max(maxima)
    assert 0<floor<largest
    return dict(source=sha(Path(__file__)),definition_file_sha256=sha(path),
        fixed_marked_metric_id=hashlib.sha256(canonical).hexdigest(),base_metric=BASE,
        fixed_support_extent_upper=str(rm/4+rb),original_exact_flat_cuff_lower=str(CUFF_LOWER),
        disjoint_marker_supports=True,bump_height=str(h),marker_curvatures=list(map(str,ks)),
        original_metric_point_error_exact=str(floor),original_metric_point_error_lower=outward(floor,False),
        global_metric_perturbation_exact=str(largest),global_metric_perturbation_upper=outward(largest,True),
        identity='F_n,alpha^*euclidean-g_star=P_minus_alpha^*(Y_n^*euclidean-g), when Y_n is exactly planar on the fixed rotationally invariant cuff.',
        error_transport='The all-time global g_star relative operator error is exactly the unmarked global g relative operator error.',
        scope='One fixed target metric and exact tensor identities. Exterior spatial convergence is a separate task.')

def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--definition',type=Path,default=Path(__file__).parent/'parameters/keep-fixed-marked-metric/definition.json')
    a.add_argument('--out',type=Path,required=True)
    o=a.parse_args();r=certify(o.definition);o.out.parent.mkdir(parents=True,exist_ok=True)
    o.out.write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps({k:r[k] for k in ('fixed_marked_metric_id','original_metric_point_error_lower','global_metric_perturbation_upper')}))

if __name__=='__main__':main()
