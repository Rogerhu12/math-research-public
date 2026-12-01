"""Enclose both horizontal and vertical parts of the actually developed terminal collar."""
import argparse
import json
import hashlib
import math
from fractions import Fraction as Q
from pathlib import Path


def upper_float(q):
    result=float(q)
    if Q(result)<q:
        result=math.nextafter(result,math.inf)
    assert Q(result)>=q
    return result


def file_hash(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ('work','patch','out'):
        ap.add_argument('--'+name,type=Path,required=True)
    ap.add_argument('--root',type=Path,help='Independently bind the complete original all-node root when present')
    a=ap.parse_args()
    load=lambda p:json.loads(p.read_text())
    raw=load(a.patch/'circles.json'); patch=load(a.patch/'patch.json')
    bind=load(a.work/'binding.json'); params=load(a.work/'ready.json')['parameters']
    n=patch['depth']; h=Q(bind['h']); last=raw['circles'][-1]
    source=load(a.patch/'circle-source.json')
    assert patch['physical_metric']==bind['annulus_geometry']==source['metric']
    assert source['field']==bind['annulus_sha256'] and source['depth']==n
    assert source['source_state']==patch['source_state'] and len(source['source_state'])==64
    for entry,path in [('binding',a.work/'binding.json'),('runtime',a.work/'runtime.json'),('graph',a.work/'graph.json'),
                       ('terminal_states',a.patch/'terminal-states.json'),('circles',a.patch/'circles.json'),('patch',a.patch/'patch.json'),
                       ('driver',a.work/'native/scripts/q151-actual-terminal.mjs')]:
        assert source[entry]==file_hash(path),entry
    if a.root:
        assert source['source_state']==file_hash(a.root/'verified-state.npz')
    assert len(raw['circles'])==n and [c['n'] for c in raw['circles']]==list(range(144,144*n+1,144))
    assert patch['cuff']==raw['flat_radius']*bind['h'] and patch['rotational_radius']==raw['next_radius']*bind['h']
    assert patch['terminal']==last['radius']*bind['h'] and 0<patch['cuff']<patch['rotational_radius']<patch['terminal']
    assert last['n']==144*n and 1<=n<params['protectCell']-1
    assert params['microParent']=='8269f46bb405ec999c17a462a305c7f2ad5e3d3a842bf96e0ac31499b061172d'
    assert n>=len(params['pulseCaps']) and n>=len(params['valleyCaps'])
    assert n>=len(params['warpWeightLevels']) and params['capMode']=='cut-preserving'
    assert params['slopeCap']==.008 and params['curvatureBound']==2.65 and params['physicalSlopeFactor']==1.1*float(h)
    # On this free interior cell chi=1 and the nonnegative radial warp
    # contains |dw0|/[K0(1+w0^2)^(3/2)]. Scale w by the actual native
    # factor, and scale its radial argument by the independently bound h.
    cap=Q(params['slopeCap']);factor=Q(params['physicalSlopeFactor'])
    W=factor*cap; K=(factor/h)*Q(params['curvatureBound'])*(1+cap**2)**2
    lo=h*Q(raw['next_radius']);hi=h*Q(last['radius']);d=hi-lo
    assert 0<lo<hi
    qs=list(map(Q,last['height']));rs=list(map(Q,last['slope']));ss=list(map(Q,last['second']))
    m=len(qs); assert len(bind['normalized_U'])==len(rs)==len(ss)==m
    slope=Q(last['meanSlopeCorrection']); acc=Q(last['meanSecondCorrection'])/h
    # Integral of the same cubic spline for mean slope used by the Cartesian
    # developer. Elevate its quartic antiderivative to Bernstein degree five.
    v4=[Q(0),Q(0),Q(0),d*(slope-d*acc/3)/4,d*(slope/2-d*acc/12)]
    controls=[[v4[0],*(Q(i,5)*v4[i-1]+(1-Q(i,5))*v4[i] for i in range(1,5)),v4[-1]]]
    for val,r,s in zip(qs,rs,ss,strict=True):
        val*=h; s/=h
        controls.append([Q(0),Q(0),Q(0),val-2*d*r/5+d*d*s/20,val-d*r/5,val])
    amp=[]; slope_b=[]; second_b=[]
    for c in controls:
        first=[5*(y-x)/d for x,y in zip(c,c[1:])]
        second=[4*(y-x)/d for x,y in zip(first,first[1:])]
        amp.append(max(map(abs,c)));slope_b.append(max(map(abs,first)));second_b.append(max(map(abs,second)))
    freq=[2*i for i in range(m+1)]
    norm=lambda c:sum((1+j)**2*x for j,x in zip(freq,c,strict=True))
    U=norm(slope_b); Urr=norm(second_b); P=norm([j*x/lo for j,x in zip(freq,amp)])
    E=1+W*W; G=(2*W+U)*U; e=G+E*P*P
    assert max(G,e)<Q(1,4)
    phi1=4*P*(K*(1+W*U)+E*Urr)
    phi=d*phi1;assert phi<Q(1,2)
    V=2*(G+phi); C=d*V; V1=4*(W*Urr+U*(K+Urr)+phi1)
    angular=2*C/lo
    off=V+(1+V)*angular+(W+U)*P
    angular_metric=2*angular+angular**2+P**2
    horizontal_hessian=V1+4*(V/lo+C/lo**2)+V/lo+4*C/lo**2
    vertical_hessian=Urr+2*(U+P)/lo+(U+norm(amp)/lo)/lo
    data=dict(metric=bind['annulus_geometry'],source_state=patch['source_state'],depth=n,
              maximum_absolute_meridian_slope=upper_float(W),maximum_absolute_meridian_slope_derivative=upper_float(K),
              horizontal_radial_difference=upper_float(V),horizontal_angular_difference=upper_float(angular),
              radial_phase_absolute=upper_float(phi),relative_metric_operator=upper_float(off+angular_metric),
              horizontal_cartesian_hessian_change=upper_float(horizontal_hessian),
              vertical_cartesian_hessian_change=upper_float(vertical_hessian),
              hessian_change=upper_float(horizontal_hessian+vertical_hessian),
              absolute_principal_curvature=upper_float((max(K,W/lo)+horizontal_hessian+vertical_hessian)/(1-off-angular_metric)),
              scope='Uniform physical formula bounds on the continuously developed terminal collar. Rational arithmetic treats the saved binary64 physical jets and material constants as inputs. Each bound is rounded to binary64 toward positive infinity.')
    a.out.write_text(json.dumps(data,indent=2)+'\n');print(data)
if __name__=='__main__':main()
