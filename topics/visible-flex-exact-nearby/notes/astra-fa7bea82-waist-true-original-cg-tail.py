"""Price the physical positive coupled return on the original input tail."""
import argparse
import base64
import gzip
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
from flint import arb, ctx

ctx.prec=192
def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def ball(x):
    a=F(x)
    return arb(a.numerator)/a.denominator

def endpoint(x,d=1):
    if str(x).startswith('['):
        c,r=x.strip('[]').split('+/-')
        return ball(F(c.strip() or 0)+d*F(r))
    return ball(x)

def lock(path,n,h):
    raw=path.read_bytes()
    assert len(raw)==n and sha(raw)==h
    return raw

def canon(x):
    return (json.dumps(x,separators=(',',':'),sort_keys=True)+'\n').encode()

def main():
    parser=argparse.ArgumentParser()
    for n in ('repo','work','primitive'):
        parser.add_argument('--'+n,required=True,type=Path)
    args=parser.parse_args()
    notes=args.repo/'topics/visible-flex-exact-nearby/notes'
    old=lock(args.work/'plateau-positive.json',537,'131a0e8c8968cb1d63d2040079d14d5d4184512c7cbea2caf92e99da47c7274b')
    coeff=lock(notes/'weighted_model_Theta_receiver_ci/run-46122573619-1/actual-weighted-model-Theta-receiver.json',12593,'587ec4c28e521c8b04a85d42fad02bd5a53b4468ac9fdf217206ef40f231e3ae')
    w=json.loads(coeff)['copied_complete_input_records']['original_AS_global_bounds']
    assert endpoint(w['new_raw_trial_Astrip_upper']['ball'])<39
    assert endpoint(w['complete_original_map_imaginary_lower']['ball'],-1)>ball('.983')
    assert endpoint(w['complete_source_error_derivative_columns'][3]['ball'])<ball('5.475')
    roots=lock(notes/'root_natural_negative_window_explicit_constants_ci/run-43792291190-1/actual-scientific-conclusion.json',57079,'579b09aa7164ec4800187436248fdafca85691066afa419ed6fa8b6ab1de3086')
    rt=json.loads(roots)
    assert rt['proved'] and rt['complete'] and rt['failure'] is None
    sv=rt['complete_saved_scalar_records_read_verbatim'];o=rt['complete_original_objects_read_verbatim']
    domain=o['root_domain'];op=o['ordered_operator']
    original=lock(args.primitive,19396957,'658db1f0771527ae4f4b5268c0642e31172621114a832509754163ad0b1c34ab')
    line=next(x for x in original.splitlines() if b' R150_PRIMITIVE_MOMENT ' in x)
    packet=json.loads(line.split(b' R150_PRIMITIVE_MOMENT ',1)[1])['record']
    packed=base64.b64decode(packet['base64'],validate=True)
    raw=gzip.decompress(packed)
    assert sha(packed)==packet['gzip_sha256'] and len(raw)==packet['bytes'] and sha(raw)==packet['sha256']
    row=json.loads(raw)
    assert row[0]==0 and list(map(F,row[3:5]))==[F(1191984371497,5000000000000),F(2383968743003,10000000000000)]
    A,D,b=[ball(F(x,2**112)) for x in row[-1][:3]]
    M0=6144;m=M0-768;s=ball('.45')
    def h(B):return (s*(arb(M0+4*B).sqrt()-arb(M0).sqrt())).exp()
    def get(x,k):return endpoint(x[k])
    delta=(h(192)-1)*(2*b*A*D/768+2*b*A*D/(m-384))
    J=get(domain,'J1');L=get(domain,'L0');eta=endpoint(domain['eta_low'],-1)
    assert delta<ball('.07') and delta*J/m<1
    r=sum(endpoint(x)*h(n) for x,n in zip(sv['R0_terms'],[192,384,576,192,384,384,0,576],strict=True))
    e=h(384)*sum(endpoint(x) for x in sv['amplitude_terms'])
    kernel=get(op,'Ai_A_upper')+get(domain,'lambda_up')*get(op,'Ai_D_upper')/eta+e+get(sv,'n_minus_two_thirds')/eta*(r+J/(1-delta*J/m)*(L+delta)*(get(sv,'leading_I')+r/4))
    l2=205000*arb(388)**(-ball(1)/6)*kernel*arb(M0)**(ball(7)/6)
    Lcut,N,K=40000,24576,16384
    rho=ball(185)/4096
    C=ball('1.11');T=ball('1.048');Lam=ball('10.611')
    d1=1-(-ball(2)/64).exp();d2=1-(-ball('1.8')/64).exp()
    leak=(arb(N)/d2).sqrt()*(-(ball('.9')*Lcut-N)/64).exp()
    leak+=ball('.08')*C*(-ball('.9')*Lcut/64).exp()/(d1*d2).sqrt()
    inner=Lam*(4*K)*(T*leak+C*rho**42/(1-rho))*ball('1.28')*(1+ball('.839')/4)
    assert inner<ball('1e-46'),str(inner)
    q0=(-ball('.983')/32).exp()
    def low_raw(J):
        z=J-Lcut
        g=ball('.6' if J>=2**34 else '1.28')
        a=272*39*q0**z*(z+1)/(1-q0)**2+17*ball('5.475')/(8*z**2)
        return arb(Lcut).sqrt()*a*g
    def allsmall(J):return Lam*T*C*low_raw(J)+inner
    gates={26:'.13',28:'.008',30:'.0005',34:'.000001',40:'3e-10'}
    print('delta,l2,inner:',delta,l2,inner,flush=True)
    assert l2<ball('1.1e10')
    for j,gate in gates.items():
        cost=l2*allsmall(2**j)+ball('3e-14')
        print(j,cost,flush=True)
        assert cost<ball(gate)
    qF=allsmall(2**20)*(1+arb(388)**2)**(-ball(2)/3)
    print('finite',qF,flush=True)
    assert qF<ball('1.4e-11')
    result={'source':sha(Path(__file__).read_bytes()),'R263':sha(old),'WMA':sha(coeff),'RNEA':sha(roots),'root_caps':sha(raw),
            'natural_operator_L2':'1.1e10','ordinary_tail_joint_gates':gates,'ordinary_qF_tail_from_2^20':'1.4e-11','raw_high_to_natural_below_K':'1e-46','L':Lcut,'N':N,'K':K}
    out=canon(result)
    (args.work/'true-original-cg-tail.json').write_bytes(out)
    print(len(out),sha(out))

if __name__=='__main__':
    main()
