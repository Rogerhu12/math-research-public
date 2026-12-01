"""Continuous metric, curvature, support and rim-frame bounds for the finite C2 native deep disk."""
import argparse
from fractions import Fraction as Q
import hashlib
import json
import math
from pathlib import Path

import numpy as np


def read(p):
    return json.loads(p.read_bytes())


def sha(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def up(x,bits=100):
    """Positive dyadic ceiling. Bounds additive prefix denominators on 1152 or more stages."""
    if not x:
        return Q(0)
    assert x>0
    e=x.numerator.bit_length()-x.denominator.bit_length()-bits
    unit=Q(1<<e) if e>=0 else Q(1,1<<(-e))
    return -(-(x/unit).numerator//(x/unit).denominator)*unit


def fup(x):
    y=float(x)
    if Q(y)<x:
        y=math.nextafter(y,math.inf)
    assert Q(y)>=x
    return y


def absmax(c):
    return max(map(abs,c))


def diff(c,span):
    return [(len(c)-1)*(v-u)/span for u,v in zip(c,c[1:])]


def height_controls(lo,hi,h0,h1,s0,s1,d0,d1):
    d=hi-lo
    return [h0,h0+d*s0/5,h0+2*d*s0/5+d*d*d0/20,
            h1-2*d*s1/5+d*d*d1/20,h1-d*s1/5,h1]


def r_times_derivative(lo,hi,der,j):
    n=len(der)
    return ((n-j)*lo*(der[j] if j<n else 0)+j*hi*(der[j-1] if j else 0))/n


def span_bounds(lo,hi,left,right):
    """Fourier l1 and degree-two weighted Wiener bounds of the same physical polynomial."""
    d=hi-lo
    hL,sL,ddL,muL,mdL=left
    hR,sR,ddR,muR,mdR=right
    mu=[muL,muL+d*mdL/3,muR-d*mdR/3,muR]
    mean=absmax(mu);meanrr=absmax(diff(mu,d))
    u=mean;urr=meanrr;p=Q(0);z=Q(0);rr=meanrr;rt=Q(0);tt=mean/lo
    for idx,(h0,h1,s0,s1,d0,d1) in enumerate(zip(hL,hR,sL,sR,ddL,ddR,strict=True),1):
        freq=2*idx;weight=(1+freq)**2
        cs=height_controls(lo,hi,h0,h1,s0,s1,d0,d1)
        der=diff(cs,d);der2=diff(der,d)
        bb,ss,aa=absmax(cs),absmax(der),absmax(der2)
        u+=weight*ss;urr+=weight*aa;p+=weight*freq*bb/lo;z+=bb
        rad_der=[r_times_derivative(lo,hi,der,j) for j in range(6)]
        rr+=aa
        rt+=freq*absmax([hz-val for hz,val in zip(rad_der,cs)])/lo**2
        tt+=absmax([hz-freq**2*val for hz,val in zip(rad_der,cs)])/lo**2
    return map(up,(u,urr,p,z,mean,max(rr+rt,tt+rt)))


def main():
    ag=argparse.ArgumentParser(description=__doc__)
    for key in ('work','circles','collar','geometry','template-certificate','out'):
        ag.add_argument('--'+key,type=Path,required=True)
    a=ag.parse_args()
    from sys import path
    path.insert(0,str(Path(__file__).resolve().parent.parent/'geometry'))
    from cut_transport import fixed_cut_interval
    nodefile=a.circles/'computational-circles.npz';receipt=read(a.circles/'return.json')
    collar=read(a.collar/'return.json');terminal=read(a.collar/'terminal/circles.json')
    cfg=read(a.work/'runtime.json');par=read(a.work/'ready.json')['parameters'];bind=read(a.work/'binding.json')
    cert=read(a.template_certificate)
    ident='8269f46bb405ec999c17a462a305c7f2ad5e3d3a842bf96e0ac31499b061172d'
    assert cert['config_sha256']==ident==par['microParent']==bind['template'] and cert['meridional_absolute_curvature_bound']=='binary64(2.65)'
    assert cert['parallel_absolute_curvature_bound']=='binary64(2.65)' and 0<cert['all_cells_slope_upper']<=.130000000001
    assert Q(cert['normalization']['lower_exact'])>max(Q(0),Q(cert['outer_lambda_required_upper']))
    assert collar['original_FJ_wire_pair_verified'] and receipt['inner_terminal_and_outer_cut_words_checked']
    assert receipt['all_circles_sha256']==sha(nodefile)
    assert receipt['input']['binding']==sha(a.work/'binding.json')==collar['native_binding']
    assert receipt['input']['runtime']==sha(a.work/'runtime.json') and receipt['input']['collar']==sha(a.collar/'return.json')
    assert receipt['stages']==144*cfg['depth']==collar['stages'] and receipt['modes']==cfg['modes']==collar['modes']
    assert receipt['input']['state']==collar['source_state'] and receipt['field']==collar['field'] and receipt['metric']==collar['metric']
    assert par['physicalSlopeFactor']==1.1*bind['h'] and par['curvatureBound']==2.65
    m=cfg['modes'];n=receipt['stages'];h=Q(bind['h']);f=Q(par['physicalSlopeFactor']);cap=Q(cert['all_cells_slope_upper'])
    spec=read(a.geometry);cells=spec.get('geometry',spec.get('log_bernstein'))
    assert cells and sha(a.geometry)==bind['accepted_geometry']
    frozen=spec['geometry'] if 'geometry' in spec else spec
    geometry_digest=hashlib.sha256(json.dumps(frozen,sort_keys=isinstance(frozen,dict),separators=(',',':')).encode()).hexdigest()
    assert geometry_digest==bind['annulus_geometry']==collar['metric']
    radlo,radhi=fixed_cut_interval(Q(cells[-1][1]));grid=1<<320
    I0=Q(math.floor(radlo*grid),grid);I1=Q(math.ceil(radhi*grid),grid)
    R=Q(float(.295));gamma=Q(float(1.1));Kexact=gamma*Q(par['curvatureBound'])*(1+cap**2)**2
    assert 0<I0<I1 and I1/I0<1+Q(1,10**40)
    a0=Q(terminal['flat_radius']);assert a0==Q(float(.295))-Q(float(.245))>0
    rot=h*Q(terminal['next_radius'])
    with np.load(nodefile) as z:
        assert z['source_state'].item()==collar['source_state'] and z['field'].item()==collar['field'] and z['metric'].item()==collar['metric']
        data=z['nodes'];assert data.shape==(n+1,3*m+4) and np.isfinite(data).all()
    def unpack(v):
        index=int(v[0]);r=h*Q(float(v[1]));q=[Q(float(t)) for t in v[2:]]
        return index,r,([h*x for x in q[:m]],q[m:2*m],[x/h for x in q[2*m:3*m]],q[-2],q[-1]/h)
    nodes=[unpack(v) for v in data[::-1]]
    zero=([Q(0)]*m,[Q(0)]*m,[Q(0)]*m,Q(0),Q(0))
    nativeR=nodes[-1][1]/h
    assert abs(nativeR/R-1)<Q(1,10**13)
    L0=I0/(nativeR*h);L1=I1/(nativeR*h)
    assert 0<L0<=L1 and max(abs(L0-1),abs(L1-1))<Q(1,10**12)
    # The exact analytic metric is used even between original sample radii.
    # In the rational mesh rbar=h*x, the background is w_target(L*rbar).
    # L=r_i/(nativeR*h). The final immersion is L times the developed work immersion.
    W=up(gamma*(I1/R)*cap);K=up(L1*Kexact)
    cuff=h*nativeR*a0/R
    nodes.insert(0,(n+1,rot,zero));assert 0<cuff<rot<nodes[1][1]
    assert nodes[1][1]==h*Q(terminal['circles'][-1]['radius'])
    assert [r[0] for r in nodes]==list(range(n+1,-1,-1))
    # Bounded on the exactly rotational disk before the first polynomial.
    Kbase=max(K,W/cuff);E=1+W**2;phi=C=meanZ=Q(0)
    stats={'metric':(Q(0),n+1),'K':(Kbase,n+1),'horizontal_gradient_change':(Q(0),n+1),
           'horizontal_hessian_change':(Q(0),n+1),'vertical_hessian_change':(Q(0),n+1),
           'radius_support':(rot,n+1),'absolute_Z_support':(W*rot,n+1),'vertical_change':(Q(0),n+1)}
    first_span=None
    for (il,lo,left),(ih,hi,right) in zip(nodes,nodes[1:]):
        assert hi>lo and ih+1==il
        span=hi-lo
        U,Urr,P,H0,mean,vertical=span_bounds(lo,hi,left,right)
        G=(2*W+U)*U;e=G+E*P**2
        if max(G,e)>=Q(1,4):
            raise ArithmeticError(f'Unresolved horizontal square-root bound on original interval {ih}')
        phi1=up(4*P*(K*(1+W*U)+E*Urr))
        phi=up(phi+span*phi1)
        if phi>=Q(1,2):
            raise ArithmeticError(f'Unresolved weighted phase at original interval {ih}')
        V=up(2*(G+phi));C=up(C+span*V);meanZ=up(meanZ+span*mean)
        V1=up(4*(W*Urr+U*(K+Urr)+phi1));angular=up(2*C/lo)
        off=V+(1+V)*angular+(W+U)*P
        metric=up(off+2*angular+angular**2+P**2)
        if metric>=1:
            raise ArithmeticError(f'Unresolved metric on original interval {ih}')
        horizon=up(V1+4*(V/lo+C/lo**2)+V/lo+4*C/lo**2)
        curvature=up((max(K,W/lo)+horizon+vertical)/(1-metric))
        bounds=dict(metric=metric,K=curvature,horizontal_gradient_change=V+angular,
                    horizontal_hessian_change=horizon,vertical_hessian_change=vertical,
                    radius_support=hi+C,absolute_Z_support=W*hi+meanZ+H0,vertical_change=meanZ+H0)
        for key,x in bounds.items():
            if x>stats[key][0]:
                stats[key]=(up(x),ih)
        if first_span is None:
            first_span={k:fup(up(x)) for k,x in bounds.items()}
    radius=nodes[-1][1]
    # These weighted norms include the first and second angular derivatives.
    # The phases and positions refer to the one fixed, inner, rotational Cartesian frame.
    rim=dict(ri_lower=I0,ri_upper=I1,normalized_iC_plus_Ctheta=up(2*C/radius),
             normalized_iC_plus_Ctheta_theta=up(4*C/(L0*radius**2)),phi_W2=phi,C_W2=up(L1*C),V_W2=V,
             radial_phase_derivative_W2=up(phi1/L0),horizontal_second_radial_W2=up(V1/L0),
             C_over_r_squared=up(C/(L0*radius**2)),phi_over_r=up(phi/(L0*radius)),
             vertical_translation_relative_to_rotation=up(L1*meanZ),
             horizontal_position_l2=up(L1*C),horizontal_radial_l2=V,horizontal_theta_l2=up(2*L1*C),
             horizontal_rr_l2=up(V1/L0),horizontal_rtheta_l2=2*V,horizontal_thetatheta_l2=up(4*L1*C))
    for key,(val,where) in list(stats.items()):
        if key in ('K','horizontal_hessian_change','vertical_hessian_change'):
            stats[key]=(up(val/L0),where)
        if key in ('radius_support','absolute_Z_support','vertical_change'):
            stats[key]=(up(val*L1),where)
    # The rotational core is flat on the fixed open disk r<a0*r_i/R.
    # Angular norm convention is sum_k (1+|k|)^2 |Fourier_k|, including both signs.
    # The center is fixed; the horizontal displacement has no constant translation by reflection/half-turn.

    result=dict(source_state=collar['source_state'],field=collar['field'],metric=collar['metric'],
        original_FJ_input=collar['original_FJ_input_sha256'],original_FJ_output=collar['original_FJ_output_sha256'],
        scientific_inputs={k:sha(p) for k,p in dict(circles=nodefile,receipt=a.circles/'return.json',
            collar=a.collar/'return.json',binding=a.work/'binding.json',full_metric=a.geometry,template_certificate=a.template_certificate).items()},
        fixed_cuff_bounds=list(map(str,(a0*I0/R,a0*I1/R))),rotational_through_bounds=list(map(str,(L0*rot,L1*rot))),
        exact_cut_B=cells[-1][1],continuous_field_metric=geometry_digest,root_work_radius=str(nativeR),
        registration_L_bounds=list(map(str,(L0,L1))),weighted_fourier_norm='sum (1+abs(k))^2 abs(coeff[k])',
        frame_gauge='X+iY=e^{i theta}(r+C), radial direction=e^{i(theta+phi)}, C=phi=0 on the fixed disk. No constant plane translation.',
        spans=n+1,original_stages=n,background_dwr=fup(Kexact),background_abs_w=fup(W),
        maxima={k:{'upper':fup(v),'stage':j,'dyadic_upper':str(v)} for k,(v,j) in stats.items()},
        positive_horizontal_projection=stats['horizontal_gradient_change'][0]<1,
        K_below_3_35=stats['K'][0]<Q('3.35'),first_quintic_work_units=first_span,
        outer_common_frame={k:str(v) for k,v in rim.items()},
        scope='Continuous finite disk, exact rotational flat cuff and quintic/C2 height formed from the bound original shooting node jets. Common frame starts on the fixed disk. Exterior transport, any seam correction, whole-surface reach and exact isometry are separate.')
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result),flush=True)


if __name__=='__main__':
    main()
