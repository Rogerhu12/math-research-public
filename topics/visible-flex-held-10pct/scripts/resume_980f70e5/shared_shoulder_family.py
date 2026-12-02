"""Certify a closed marked family against the one frozen metric including the exact finite common port's rounding lift."""
import argparse,json,math
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from cartesian_band_domain import read,sha,up,low,sqrt_up
from coupled_prefix_metric import powers
from material_shoulder_family import sgstart

def full_lift(sh,port,spans):
    rs=F(sh['radius_jets'][1,0,-1]);k=sh['knots'];J=sh['jets'];P=port['jets'];edge=J[:,:,-1]
    assert len(P)==3 and np.array_equal(port['odd'],sh['odd']) and np.array_equal(port['even'],sh['even']) and F(port['radius_s'].item())==rs
    m=np.r_[sh['odd'],sh['odd'],0,sh['even']];w=F(spans['right'])-F(spans['left']);assert w>0 and F(k[-1])==F(spans['right'])
    remainder=[[sum(abs(F(P[b,j])*rs**b-F(edge[b,j]))*int(m[j])**d for j in range(len(m))) for d in range(3)] for b in range(3)]
    poly=([0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,F(1,2),-1,F(1,2)])
    delta={}
    for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
        delta[i,j]=sum(w**(b-i)*remainder[b][j]*sum(abs(h[l])*math.factorial(l)//math.factorial(l-i) if isinstance(h[l],int) else abs(h[l])*math.factorial(l)/math.factorial(l-i) for l in range(i,6)) for b,h in enumerate(poly))
    # Radial Hermite and exact Fourier majorants suffice on the tiny-lift support. Flattening only occurs at the equator.
    assert F(spans['left'])>F(sh['lift_width'].item())
    raw=[F(0),F(0),F(0)]
    for n in range(len(k)-1):
        if F(k[n+1])<=F(spans['left']):continue
        u=powers(k[n:n+2],J[:,:,n:n+2]);magn=np.maximum(abs(u[0]),abs(u[1]));h=F(k[n+1])-F(k[n])
        for ix,(i,j) in enumerate(((2,0),(1,1),(0,2))):
            val=sum(sum(F(x)*int(m[kx])**j for kx,x in enumerate(row))*math.factorial(l)/math.factorial(l-i)/h**i for l,row in enumerate(magn) if l>=i)
            raw[ix]=max(raw[ix],val)
    return delta,raw

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('shoulder','cap','port','shoulder-metric','cap-metric','shoulder-geometry','cap-geometry','padded','fixed-shoulder','physical','phase','core','out'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();S,C=sha(a.shoulder),sha(a.cap);sm,cm,sg,cg=map(read,(a.shoulder_metric,a.cap_metric,a.shoulder_geometry,a.cap_geometry))
    phys,fixed,phase,core=map(read,(a.physical,a.fixed_shoulder,a.phase,a.core));sr,cr,pad=map(read,(a.shoulder.with_suffix('.json'),a.cap.with_suffix('.json'),a.padded.with_suffix('.json')))
    ph=sha(a.port);gh='8cbc474e6fba2c4b536974621eb27e6bc9c84af78ed846acba1cc7548ad78991'
    assert sr['arrays']==S==sm['tensor']==pad['unmodified_tensor'] and cr['arrays']==C==cm['cap']==cg['cap']
    assert ph==cm['port']==cg['port']==cr['new_common_finite_port']==sr['shared_corrected_port']
    assert cm['seed']==cg['seed']==sha(a.core) and cg['certificate']==sha(a.cap_metric) and cm['exact_two_jets_at_both_interfaces'] and cg['positive']
    assert sg['data_sha256']==sha(a.padded)==pad['arrays'] and sg['success'] and sg['failed_boxes']==0 and sg['excluded_center_width']==0
    assert phase['global_metric']==cm['metric']==sm['fixed_metric']==fixed['metric']==core['base_metric'] and cm['marked_metric']==cg['marked_metric']==core['marked_metric']==gh
    assert phase['tensor']==sm['original']==fixed['tensor'] and sm['physical']==sha(a.physical)
    with np.load(a.shoulder) as z,np.load(a.padded) as q,np.load(a.port) as pp,np.load(a.cap) as cap:
        assert len(z['knots'])-1==sm['complete_spans'] and sgstart(sg,z) and z['radius_jets'][2,0,-1]==0
        assert np.array_equal(z['odd'],cap['odd']) and np.array_equal(z['even'],cap['even']) and pp['radius_s']==cap['rs']==z['radius_jets'][1,0,-1]
        for k in z.files:
            if k not in ('core_coefficients','core_frequencies'):assert np.array_equal(q[k],z[k])
        cf=list(map(F,z['core_coefficients']));freq=z['core_frequencies'];assert np.array_equal(q['core_coefficients'][:len(cf)],z['core_coefficients']) and not np.any(q['core_coefficients'][len(cf):])
        assert np.array_equal(q['core_frequencies'][:len(cf)],freq) and F(z['chart_warp'].item())==F(.45299999999999996)
        delta,raw=full_lift(z,pp,sr['exact_residual_lift']);pole=F(cap['pole'].item())
    eps=F(sm['full_physical_Gram_upper']);ar=F(sg['bounds']['area_lower']);radius=F(sg['bounds']['radius_upper'])
    hp=max(abs(F(v)) for v in phys['profile']['coordinate_derivative_interval']);minhp=min(F(v) for v in phys['profile']['coordinate_derivative_interval'])
    rmax=F(fixed['physical_radius_upper']);ew=F(fixed['material_chart_warp_magnitude_upper']);end=F.from_float(1.9162102857354486)
    # On every material tangent g=hp^2 ds^2 + r^2 (phi_s ds+phi_psi dpsi)^2; the first and last quantities bound its trace and determinant.
    aphi=F(15,4)*ew/end;trace=hp*hp+rmax*rmax*(aphi*aphi+(1+ew)**2)
    size=sqrt_up((1+eps)*trace);mins=minhp*F(F.from_float(.295))*(1-ew)/sqrt_up(trace)
    d1=delta[1,0]+delta[0,1];d2=delta[2,0]+2*delta[1,1]+delta[0,2];d0=delta[0,0]
    cross=size*d1+d1*d1;dn=2*cross/ar;sing=ar/size
    assert d1<sing and ar>cross
    corrected_eps=eps+(2*size+d1)*d1/(mins*mins)
    k0=F(sg['thresholds']['curvature']);margin=F(sg['bounds']['curvature_psd_det_lower'])
    det=(1+eps)**2*hp**2*rmax**2*(1+ew)**2
    kb=k0-margin/(2*k0*det)
    shapeK=kb/(1-d1/sing)**2+((raw[0]+2*raw[1]+raw[2])*dn+d2)/(sing-d1)**2
    K=max(shapeK,F(cg['shape_bounds']['K']));sup=min(F(sg['bounds']['support_lower'])-d0-radius*dn,F(cg['shape_bounds']['support']))
    R=max(radius+d0,F(cg['shape_bounds']['radius']));rm=F(1,10**36);rb=rm/32
    ks=[F(i,10**6) for i in range(3326397,3326401)];assert K<ks[0] and rm<F(core['true_cuff_bounds'][0]) and pole>0
    height=ks[0]*rb**2/8;db=ks[-1]*rb;D=2*(R+height);support=(sup-height-R*db)/sqrt_up(1+db**2);reach=min(support,1/ks[-1])
    G=sum(c*(1-(-1)**(int(m)//2)) for m,c in zip(freq,cf))
    assert G*10>D and reach*10>D
    total=max(corrected_eps,F(cm['whole_continuous_cap_metric']))
    ans=dict(source=sha(Path(__file__)),sources={key:sha(getattr(a,key)) for key in ('shoulder','cap','port','shoulder_metric','cap_metric','shoulder_geometry','cap_geometry','padded','physical','phase','core')},
      metric=sm['fixed_metric'],marked_metric=gh,complete_closed_C2=True,exact_common_rim=True,complete_Gram=up(total),shoulder_Gram=up(corrected_eps),cap_Gram=cm['whole_continuous_cap_metric'],
      lift_jet_l1_upper={str(k):up(v) for k,v in delta.items()},old_second_derivative_l1_upper=[up(z) for z in raw],normal_difference=up(dn),
      unmarked_support=low(sup),unmarked_radius=up(R),unmarked_shoulder_principal=up(shapeK),unmarked_cap_principal=cg['shape_bounds']['K'],
      material_axis_gap=str(G),D=up(D),reach=low(reach),reach_over_D=low(reach/D),material_over_D=low(G/D),
      marker_principal=[str(k) for k in ks],positive_euclidean_quotient=True,euclidean_quotient_upper=up(2*height))
    a.out.write_text(json.dumps(ans,indent=2)+'\n');print(ans['complete_Gram'],ans['reach_over_D'],ans['material_over_D'])
if __name__=='__main__':main()
