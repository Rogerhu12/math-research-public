"""Validate the full new analytic width, the ordered weighted inverse and the physical return."""
import argparse
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from flint import arb, ctx

ctx.prec = 192

def digest(data):
    return hashlib.sha256(data).hexdigest()

def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(',', ':'))+'\n').encode()

def locked(path, size, fingerprint):
    data = path.read_bytes()
    assert len(data) == size and digest(data) == fingerprint
    return data

def exact(value):
    f = Fraction(value)
    return arb(f.numerator)/f.denominator

def endpoint(record, direction=1):
    value = record['ball']
    if not value.startswith('['):
        return exact(value)
    c, r = value.strip('[]').split('+/-')
    return exact(Fraction(c.strip() or 0) + direction*Fraction(r))

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo', required=True, type=Path)
    parser.add_argument('--work', required=True, type=Path)
    args = parser.parse_args()
    topic = args.repo/'topics/visible-flex-exact-nearby'
    notes = topic/'notes'
    old = locked(args.work/'analytic-signed-transport.json',770,'7144aa7630771a6da0398a03dafb9d224e31b3c73d02a0e60a765284cef781d7')
    received = json.loads(old)
    snraw = locked(notes/'signed_nonmean_density_H3_ci/run-43751213826-1/execution.json',42242,received['SNA'])
    science = json.loads(snraw)['actual_scientific_receipt']
    assert digest(canonical(science)) == received['science'] and science['actual_new_transport_subcells_completed']==12584
    final = science['complete_new_transport_conclusion']
    root = final['root_entry']
    wraw = locked(notes/'weighted_model_Theta_receiver_ci/run-46122573619-1/actual-weighted-model-Theta-receiver.json',12593,received['WMA'])
    wma = json.loads(wraw)['copied_complete_input_records']['original_AS_global_bounds']
    h = endpoint(root['ordinary_s_interval'][1])
    lower = [endpoint(x,-1) for x in root['complete_new_root_H3_error_columns']]
    upper = [endpoint(x) for x in final['complete_error_columns']['1']]
    mat = root['complete_energy']['matrix']
    I = [2*h*endpoint(mat[0][0]) + exact(2)/7*(upper[0]/lower[0]).log()]
    for q in (1,2,3):
        I.append(h*endpoint(mat[q][0]) + (upper[q]-lower[q])/lower[0])
    b = exact('.0085')
    x = 768*b
    integral = I[0]+b*I[1]+b*b*I[2]/2+((x.exp()-1-x-x*x/2)/768**3)*I[3]
    D = integral.exp()
    assert D/128<b
    c0 = arb(65).sqrt()*(128*b).exp()
    c3 = (2*sum((8*n*b).exp()/(4*n)**6 for n in range(33,385))).sqrt()
    modulus = endpoint(wma['new_raw_trial_Astrip_upper']) + (768*b).exp()*endpoint(wma['raw_trial_radius_columns'][0]) + D*(c0*upper[0]+c3*upper[3])
    assert modulus<39 and endpoint(wma['complete_original_map_imaginary_lower'],-1)>exact('.983')
    assert exact('.21055')*exact('2.41523')**2/(4*exact('1.25371'))<1
    print('drift moments', *I, '\nstrip integral,D,modulus', integral,D,modulus,flush=True)
    def input_factor(ti,to,n):
        assert 0<ti and ti<exact('.9')*to and to<=exact(1)/64
        z=(ti-exact('.983')/32).exp()
        assert z<1
        alpha=exact('.839')*(ti*n).exp()+272*39*z**(n+1)*(1+n*(1-z))/(1-z)**2
        Z=((1+(exact('.08')*exact('1.11'))**2)*(exact('1.1')*to-ti).sinh()/(exact('.9')*(exact('.9')*to-ti).sinh())).sqrt()
        return exact('10.611')*Z*exact('1.28')*(1+alpha/4)
    C=exact('1.1e10')/(arb(6144)**(exact(7)/6))
    def decay(M):
        return (-exact('.45')*(M.sqrt()-arb(6144).sqrt())).exp()
    full=[(8500,7150,'0.006','0.006816666666666666',688,'.411'),(8750,7175,'.014','1/64',656,'.13567'),
          (9000,7400,'.014','1/64',656,'.044827'),(9216,7600,'.014','1/64',656,'.017423'),
          (10000,8300,'.014','1/64',656,'.000622'),(11264,9425,'.014','1/64',656,'3.761e-6'),
          (12288,10350,'.014','1/64',656,'7.388e-8'),(16384,14000,'.014','1/64',656,'4.680e-14'),
          (24576,21350,'.014','1/64',656,'1.845e-24')]
    for J,K,a,b,n,gate in full:
        ti,to=exact(a),exact(b)
        assert (to/2)*6144>exact(13)/3
        M=arb(4*K)
        assert M>6144 and exact('.45')*M.sqrt()>5
        tail = exact('1.019')*C*(1+1/M**2)**(exact(2)/3)*M**(exact(5)/2)*decay(M)
        root = arb(6144)
        low1 = root**(exact(13)/6)*(to*root/4).exp()
        low2 = M**(exact(13)/6)*(to*M/4).exp()*decay(M)
        fee = C*low1.max(low2)*input_factor(ti,to,n)*(-ti*J).exp()/(1-(192*to).exp()/4096)+tail
        print('full',J,fee,flush=True);assert fee<exact(gate)
    finite=[(1024,'.013','.064'),(1536,'.0135','6.932e-5'),(2048,'.0137','6.369e-8'),(3072,'.0139','4.631e-14'),(4096,'.0139','3.049e-20'),(8192,'.014','4.292e-45')]
    for J,a,gate in finite:
        ti,to=exact(a),exact('1/64')
        fee=(1+arb(388)**2)**(-exact(2)/3)*400*(100*to-ti*J).exp()*input_factor(ti,to,656)
        print('qF',J,fee,flush=True);assert fee<exact(gate)
    out=canonical({'source':digest(Path(__file__).read_bytes()),'R272':digest(old),'SNA':digest(snraw),'WMA':digest(wraw),
                   'physical_strip':'1/128','raw_modulus':39,'full':full,'finite':finite})
    (args.work/'full-strip-poisson.json').write_bytes(out)
    print(len(out),digest(out))
if __name__=='__main__':
    main()
