"""Use the charge recurrence of the original full SN transport on an analytic strip."""
import argparse
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
from flint import arb,ctx

ctx.prec=192
def sha(x):return hashlib.sha256(x).hexdigest()
def canon(x):return (json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode()
def load(p,n,h):
    x=p.read_bytes();assert len(x)==n and sha(x)==h;return x
def ball(a):
    x=F(a);return arb(x.numerator)/x.denominator
def tip(rec,sgn=1):
    a=rec['ball']
    if not a.startswith('['):return ball(a)
    c,r=a.strip('[]').split('+/-')
    return ball(F(c.strip() or 0)+sgn*F(r))

def main():
    p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--work',type=Path,required=True);args=p.parse_args()
    topic=args.repo/'topics/visible-flex-exact-nearby';notes=topic/'notes'
    rb=load(notes/'signed_nonmean_density_H3_ci/run-43751213826-1/execution.json',42242,'eccb4ce4e7f8c783079e4400cd7a978214817d8092f50cd2bb8f1acbcf3d6ea6')
    sn=json.loads(rb)['actual_scientific_receipt']
    assert len(canon(sn))==22817 and sha(canon(sn))=='8fea75ce01dd4bbd0d20532332ed458af73634a995c1dbce5c3cbac511e0e8a0'
    assert sn['new_target_complete'] and sn['actual_gate_count']==21 and sn['actual_completed_original_transport_intervals']==3146
    assert sn['actual_new_transport_subcells_completed']==12584
    for file,h in (('fourfold_codazzi_signed_nonmean_density_H3.py','6c63241ae5ad865952620f68d63670604875b460e51b083ecb66127cb785b339'),
                   ('fourfold_codazzi_signed_density_transport_arithmetic.py','217a91e25ec7bb6cad5c115ddc4749f4d714c5ca47601e8ad8dd540e69ed1718')):
        assert sha((topic/'scripts'/file).read_bytes())==h
    final=sn['complete_new_transport_conclusion'];root=final['root_entry']
    z0=tip(root['complete_new_root_H3_error_columns'][0],-1);zT=tip(final['complete_error_columns']['1'][0])
    rootint=2*tip(root['complete_energy']['matrix'][0][0])*tip(root['ordinary_s_interval'][1])
    I=rootint+ball(2)/7*(zT/z0).log()
    assert I<ball('.036')
    wide=ball(3)/1024;narrow=ball(1)/512
    distortion=((768*wide).exp()*I).exp()
    assert narrow*distortion<wide
    coeff=load(notes/'weighted_model_Theta_receiver_ci/run-46122573619-1/actual-weighted-model-Theta-receiver.json',12593,'587ec4c28e521c8b04a85d42fad02bd5a53b4468ac9fdf217206ef40f231e3ae')
    rows=json.loads(coeff)['copied_complete_input_records']['original_AS_global_bounds']
    T=tip(rows['new_raw_trial_Astrip_upper'])+tip(rows['raw_trial_radius_columns'][0])*(768*wide).exp()
    T+=distortion*arb(769).sqrt()*(1536*wide).exp()*zT
    assert T<60 and tip(rows['complete_original_map_imaginary_lower'],-1)>ball('.983')
    prev=load(args.work/'true-original-cg-tail.json',610,'2e34579a8c3e0111e1c3480103bd2d9c05d0098e1f24e8540ec1de533af3cb4f')
    L2=ball('1.1e10');M0=6144;s=ball('.45');fee=L2/arb(M0)**(ball(7)/6)
    C=ball('1.11');Tinv=ball('1.048');Lam=ball('10.611');rho=ball(185)/4096;g=ball('1.28');Kalpha=ball('.839')
    d1=1-(-ball(2)/64).exp();d2=1-(-ball('1.8')/64).exp();den=(d1*d2).sqrt()
    q=(-4*ball('.983')*narrow).exp()
    def raw(J,L):
        u=J-L;assert u>0
        return arb(L).sqrt()*g*272*60*q**u*(1+(u-1)*(1-q))/(1-q)**2
    def shape(N,L):
        rr=(-(ball('.9')*L-N)/64).exp()/den
        off=(-ball('.9')*L/64).exp()/den
        return rr+ball('.08')*C*off
    full=[
        (21504,7296,9792,14121,'.16'),(22528,7680,10368,14896,'.023'),
        (24576,8448,11328,16309,'.00039'),(28672,10240,13696,19458,'1.9e-7'),
        (32768,12032,15872,22469,'1.1e-10'),(40960,15872,20672,28812,'8.2e-17'),
        (49152,19968,25536,35201,'1.5e-22')]
    print('drift,distortion,raw strip',I,distortion,T,flush=True)
    for J,K,N,L,gate in full:
        n=(N-K)//192;assert n>=1 and N<L
        M=arb(4*K);assert s*M.sqrt()>5
        far=ball('1.019')*fee*(1+1/M**2)**(ball(2)/3)*M**(ball(5)/2)*(-s*(M.sqrt()-arb(M0).sqrt())).exp()
        eh=Lam*(4*K)*(Tinv*shape(N,L)+C*rho**n/(1-rho))*g*(1+Kalpha/4)
        cost=L2*(Lam*Tinv*C*raw(J,L)+eh)+far
        print('whole',J,cost,flush=True);assert cost<ball(gate)
    finite=[(4096,788,'.017'),(6144,1484,'1e-6'),(8192,2188,'5e-11'),(12288,3604,'1.1e-19'),(16384,5036,'2.1e-28')]
    for J,L,gate in finite:
        w=(1+arb(388)**2)**(-ball(2)/3)
        cost=w*Lam*(C*raw(J,L)+400*shape(100,L)*g*(1+Kalpha/4))
        print('qF',J,cost,flush=True);assert cost<ball(gate)
    result={'source':sha(Path(__file__).read_bytes()),'SNA':sha(rb),'science':sha(canon(sn)),'WMA':sha(coeff),'R267':sha(prev),'raw_strip':'1/512','raw_modulus':60,'full':full,'qF':finite}
    out=canon(result);(args.work/'analytic-signed-transport.json').write_bytes(out);print(len(out),sha(out))

if __name__=='__main__':main()
