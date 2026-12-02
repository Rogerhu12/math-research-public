"""A rational holomorphic noncharacteristic certificate for the genuine arclength-normalized keep rim."""
import argparse, hashlib, json, math
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from keep_rim_laurent import L, dot, cross, weights

def sha(path):
    with path.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()

def read(path):return json.loads(path.read_bytes())

def root(q,up=False):
    assert q>0
    d=1<<128
    a=math.isqrt(q.numerator*d*d//q.denominator)
    return Q(a+int(up),d)

def en(q):
    n=q*10**30
    return dict(lower=str(n.numerator//n.denominator),upper=str(-((-n.numerator)//n.denominator)),display=float(q))

def main(a):
    arc=read(a.domain);raw=read(a.rim);geo=read(a.geometry)
    assert sha(a.domain)=='71955e018a20256d7251b69a7e8bc0aea9114badf81794e2557c28c465737dd2'
    assert sha(a.rim)=='ddd20b9ffa6c0ee9a266bb3f171a96097f0959af451ee129bf86ade1a553b0c3'
    assert sha(a.geometry)=='80c24803e6f149743bd1f71e247acb3478ae9266e8fd1cc58f1984fb87ad3f30'
    assert sha(a.shoulder)==arc['shoulder']==raw['source_shoulder_sha256'] and sha(a.cap)==arc['cap']==raw['source_cap_sha256']
    assert arc['metric']=='c9ab14177a91a7cd49d5ba95f401032abee0d36fb0c2a9395ab4087d480a5159' and arc['field']==raw['source_field_sha256']
    hx=lambda z:Q(float.fromhex(z))
    R,W=map(hx,(raw['R_hex'],raw['W_hex']));E=1+W*W
    odd,even=raw['odd'],raw['even'];assert odd==list(range(1,176,2)) and even==list(range(2,177,2))
    x,y,z=map(lambda k:list(map(hx,raw[k])),('x_odd_cos_hex','y_odd_sin_hex','z_even_cos_hex'));zm=hx(raw['z_mean_hex'])
    with np.load(a.shoulder) as f,np.load(a.cap) as g:
        assert np.array_equal(f['jets'][:,:,-1],g['terminal_shoulder'])
        assert list(map(Q,f['jets'][0,:,-1]))==x+y+[zm]+z
    zero=[Q(0)]*177
    def terms(k,v):
        s=zero.copy()
        for j,b in zip(k,v,strict=True):s[j]=b
        return s
    C=[L.trig(terms(odd,x),zero),L.trig(zero,terms(odd,y)),L.trig(terms([0]+even,[zm]+z),zero)]
    d=[t.deriv() for t in C];dd=[t.deriv() for t in d];ddd=[t.deriv() for t in dd]
    P=dot(d,d);h=cross(d,dd);H=dot(h,h);J=dot(h,ddd);Pp=P.deriv();Hp=H.deriv()
    A=3*Pp*H-P*Hp;Ap=A.deriv();Jp=J.deriv()
    # These rational outward relaxations leave more than two binary64 ulps at each reported endpoint.
    pl=Q('0.29499963')**2;mul=Q('.2949997287');muh=Q('.2950002828');margin=Q('.0019940556')
    assert arc['source_speed_range'][0]>float(root(pl))+1e-11 and arc['mean_speed_range'][0]>float(mul)+1e-12
    assert arc['mean_speed_range'][1]<float(muh)-1e-12 and arc['scaled_curvature_condition'][0]>float(margin)+1e-12
    m2=(mul*mul+muh*muh)/2;dm2=(muh*muh-mul*mul)/2;Qc=E*m2*H-P*P*P;Qp=Qc.deriv()
    hl=(1+margin)*pl**3/(E*muh*muh);ql=margin*pl**3
    sigma=Q(1,32);weight=weights(sigma,max(B.m for B in (P,H,Qc,A,Ap,J,Jp,Qp)))
    dweight=[k-1 for k in weight]
    pmin=pl-P.norm(dweight);hmin=hl-H.norm(dweight);qmin=ql-Qc.norm(dweight)-E*dm2*H.norm(dweight)
    assert min(pmin,hmin,qmin)>0
    Pu=P.norm(weight);Qu=Qc.norm(weight)+E*dm2*H.norm(weight)
    pp=Pp.norm(weight);hp=Hp.norm(weight);qp=Qp.norm(weight)+E*dm2*hp
    ju=J.norm(weight);jp=Jp.norm(weight);au=A.norm(weight);ap=Ap.norm(weight)
    qlo=root(qmin);qhi=root(Qu,True);el=root(E);eu=root(E,True)
    nmin=qlo/(eu*Pu*root(Pu,True));nu=qhi/(el*pmin*root(pmin));cu=muh/root(pmin)
    mu=eu*muh*(au/(2*hmin*qlo)+ju/hmin)
    nd=nu*(qp/(2*qmin)+3*pp/(2*pmin))
    md=eu*muh*((ap+au*(hp/hmin+qp/(2*qmin)))/(2*hmin*qlo)+(jp+ju*hp/hmin)/hmin)
    # A single analytically regular cap profile contains the whole larger x-disc. All 13 actual windows are checked.
    tx=Q(1,1000);assert len(geo['macro_affine']['windows'])==13 and max(Q(row[2]) for row in geo['macro_affine']['windows'])<R*(1-tx)
    assert R*(1-tx)>Q(11,10**6)
    e2=2*tx/(1-2*tx);fmin=Q(8,15)-Q(4,15)*e2-e2**2/5;fmax=Q(8,15)+Q(4,15)*e2+e2**2/5
    wu=15*W*fmax/(8*(1-tx));emin=1-wu**2;qu=wu**2*e2**2/(fmin*emin)
    B=Q(1,128);assert B<nmin/2 and emin>0
    mn=mu+B;nn=nmin-B;dm=md+B/sigma;dn=nd+B/sigma
    f1=cu*dm+(mn*mn+qu)/(emin*nn)
    f2=cu*(2*mn*dm/nn+(mn*mn+qu)*dn/(nn*nn))+(1+qu)*mn
    T=tx
    while T*max(f1,f2)>=B:T/=2
    width=T/512;radial=R*width/(1+width)
    def discrepancy(k):
        return sum(abs(u-(R if j==1 else 0))*j**k for modes in (x,y) for j,u in zip(odd,modes,strict=True))
    def spatial(k):return discrepancy(k)+sum(abs(u)*j**k for j,u in zip(even,z,strict=True))
    # Norm-square bounds are avoided here by the triangle inequality in the Euclidean frame.
    e1=spatial(1);e2=spatial(2);ce=R*(e1+e2)+e1*e2
    bz=(R**2-ce)/(R**2+ce);assert bz>Q('.87')
    tu=(discrepancy(1)+max(R-mul,muh-R)+Q('.000002'))/root(pl)
    # The raw speed is within 1e-6 of R, not merely its mean.
    assert arc['source_speed_range'][1]<float(R+Q('.000001')) and root(pl)>R-Q('.000001')
    xy=R/mul*discrepancy(0)+R*max(R/mul-1,1-R/muh)
    neg_a=root(E/(1+Q('.007235')));assert arc['scaled_curvature_condition'][1]<.007235-1e-12
    assert arc['new_transverse_binormal_absolute'][1]<.085-1e-12
    nz=(neg_a*bz-Q('.085'))/eu
    # Along the real solution |F_r|=sqrt(E), |T_x|=|m|, and |nu_x|<=|m|+|m^2+q|/(|n|sqrt(E)).
    netxy=xy+R*width*root(1+wu**2,True);nett=tu+width*mn
    netnz=nz-width*(mn+(mn*mn+qu)/nn)
    assert netxy<Q('.001') and nett<Q('.003') and netnz>Q('.77')
    ans=dict(source=sha(Path(__file__)),laurent=sha(Path(__file__).with_name('keep_rim_laurent.py')),raw_rim=sha(a.rim),domain=sha(a.domain),shoulder=sha(a.shoulder),cap=sha(a.cap),geometry=sha(a.geometry),metric=arc['metric'],field=arc['field'],
        angular_input_strip=str(sigma),normalized_increment_radius=str(B),radial_Cauchy_scale=str(T),guaranteed_log_radial_width=str(width),angle_raw_psi_strip=str(sigma/16),
        radial_width_lower=en(radial),P_realpart_lower=en(pmin),H_realpart_lower=en(hmin),Q_realpart_lower=en(qmin),raw_to_material_derivative_upper=en(cu),
        n_modulus_lower=en(nmin),n_modulus_upper=en(nu),m_modulus_upper=en(mu),n_raw_derivative_upper=en(nd),m_raw_derivative_upper=en(md),
        radial_w_upper=en(wu),radial_q_upper=en(qu),normalized_rhs_upper=en(T*max(f1,f2)/B),horizontal_position_from_ideal_circle=en(netxy),
        horizontal_unit_tangent_from_ideal=en(nett),upward_normal_vertical_lower=en(netnz))
    a.out.write_text(json.dumps(ans,indent=2,allow_nan=False)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('rim','domain','cap','shoulder','geometry','out'):p.add_argument('--'+k,type=Path,required=True)
    main(p.parse_args())
