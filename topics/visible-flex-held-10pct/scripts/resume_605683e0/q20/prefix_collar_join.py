"""Certify the full Cartesian Cauchy correction on the R126 tensor at the R132 outer boundary."""
import argparse,json
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from resume import digest,read,verified
from wiener_jet import D,J,c,cosine,sine,modes,ceil
from join_band import end_band

def field(k,v,f):return sum(f(int(m),F(a)) for m,a in zip(k,v,strict=True))
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--archive',type=Path,required=True);p.add_argument('--tensor',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    assert digest(a.tensor)=='e8d758d74170402e3a3f9a0031a30fd47cc7bed3fc6e67c0fa848c306bf6f315'
    archive=a.archive.resolve()
    _,H=verified(archive);d=read(archive/'q20-H.json');cfg=read(archive/'q20-actual-coupled/effective-tail-config.json')
    with np.load(a.tensor,allow_pickle=False) as t:
        A=t['jets'][:,:,-1];odd,even=t['odd'],t['even']
    assert list(even)==d['modes'];u=field(even,H,cosine)
    q=field(even,[-int(m)*F(h) for m,h in zip(even,H)],sine)
    u2=field(even,[-int(m)**2*F(h) for m,h in zip(even,H)],cosine)
    r,w=F(cfg['rCut']),F(cfg['wCut']);E=1+w*w;Ep=-14*w*w/r;K=Ep/(2*r*E**2)
    sq=c(E).root();cj=c(F('6.05e-13')).widen(ceil(3*D,200000000000000))
    ur=(c(F(A[1,64]))+field(even,d['Hs'],cosine))*sq+cj
    dz=-field(even,[F(v)*int(m) for m,v in zip(even,d['Hs'])],sine)*sq
    S=1-q*q*c(1/r**2);det=E*S-ur*ur
    omega=(1+ur*u2*S.inv()*c(1/r))*det.root().inv()
    T=J*modes([(1,1,0)])*(J*omega.integral()).exponential();n=-J*T
    vel=r*S.root();at=-ur*q*vel.inv();bt=(det*S.inv()).root()
    Y=(vel*T).integral();Yr=at*T+bt*n
    B=u2+ur*c(r/E);C=dz-q*c(1/r)
    hrr=(C*C+K*r*r*det)*B.inv()
    urr=c(Ep/(2*E))*ur+hrr
    nz=(F(1,E)*det).root();nt=-nz*q*vel.inv();nn=-(nz*ur+at*nt)*bt.inv()
    Yrr=c(Ep/(2*E))*Yr+hrr*nz.inv()*(nt*T+nn*n)
    # The fixed R126 meridian atlas uses these exact binary64 values, as in TruePrefix.
    wf=cfg['wCut'];rf=cfg['rCut']
    import math
    rs=F(-1/math.sqrt(1+wf*wf));rss=F(-wf*(-7*wf/rf)/(1+wf*wf)**2)
    out=[]
    for i,(xy,z) in enumerate([(Y,-u+c(F(A[0,64]))),(rs*Yr,-rs*ur),
                               (rs*rs*Yrr+rss*Yr,-rs*rs*urr-rss*ur)]):
        old=field(odd,A[i,:32],cosine)+J*field(odd,A[i,32:64],sine)
        oldz=c(F(A[i,64]))+field(even,A[i,65:],cosine)
        err=(xy-old).size()+(z-oldz).size()
        out.append(dict(order=i,weighted_xy=float((xy-old).size()),weighted_z=float((z-oldz).size()),combined=float(err),
                        exact_upper=str(err),center_remainder_xy=float(F((xy-old).err,D)),center_remainder_z=float(F((z-oldz).err,D))))
    band=end_band(a.tensor,out)
    for item,limit in [('metric_relative_upper','0.0000001376'),('principal_curvature_upper','8.001'),
                       ('normalized_first_correction','0.000000039'),('normalized_second_correction','0.000505')]:
        assert F(band[item]['exact'])<F(limit)
    assert F(band['positive_angular_jacobian']['exact'])>F('.089')
    assert F(band['positive_horizontal_projection']['exact'])>F('.299')
    assert F(band['support_lower']['exact'])>F('.3489996')
    obj=dict(tensor_sha256=digest(a.tensor),radius=str(r),slope=str(w),atlas_first=str(rs),atlas_second=str(rss),
             all_angle_cartesian_end_jet_difference=out,final_span=band)
    a.out.write_text(json.dumps(obj,indent=2)+'\n')
    print(json.dumps(out))
if __name__=='__main__':main()
