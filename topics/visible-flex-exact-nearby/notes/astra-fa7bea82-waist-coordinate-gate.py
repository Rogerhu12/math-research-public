"""Complete ASQ10.6 coordinate gate on the constrained chart after the original P97."""
import argparse
import gzip
import hashlib
import json
import subprocess
from fractions import Fraction
from pathlib import Path

from flint import arb, ctx


def A(x):
    q = Fraction(x)
    return arb(q.numerator)/q.denominator


def require(test, message):
    if not test:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo', required=True, type=Path)
    parser.add_argument('--work', required=True, type=Path)
    args = parser.parse_args()
    topic = args.repo/'topics/visible-flex-exact-nearby'
    ctx.prec = 256
    manifest = (topic/'notes/2026-11-27-inverse-density-lift-inputs.json').read_bytes()
    require(sha(manifest)=='eca231e77b0248c5585c751c157f82fc6d86985bb4fd24722bc51c9029b71a1d','pinned whole IL manifest')
    actual = (topic/'notes/inverse_density_lift_ci/run-45896427415-1/actual-original-inverse-density-lift.json').read_bytes()
    require(sha(actual)=='9427186020322b43d99d49fc239c2150949f3155cafc66217ac01469bea88b5e','pinned actual IL')
    receipts = {}
    def native(role):
        spec = next(q for q in json.loads(manifest)['historical_inputs'] if q['role']==role)
        blob = subprocess.check_output(['git','-C',str(args.repo),'show',spec['commit']+':'+spec['path']])
        require(len(blob)==spec['bytes'] and sha(blob)==spec['sha256'],'complete original '+role)
        receipts[role] = sha(blob)
        return json.loads(gzip.decompress(blob))
    cover = native('terminal_cover_native')
    kdata = native('K_native')
    state = cover['exact_terminal_phase_state']
    require(len(state)==2 and all(len(row)==129 for row in state),'both whole original terminals')
    full = [(Fraction(x),Fraction(y)) for x,y in state[1]]
    require(full[64][1]==0 and all(full[64-j]==(full[64+j][0],-full[64+j][1]) for j in range(1,65)),
            'actual second terminal, exact mean and reality')
    s = A('.1')
    da = sum(8*j*(A(x)**2+A(y)**2).sqrt()*(4*j*s).exp() for j,(x,y) in enumerate(full[65:],1))
    require(da<A('.04355'),'terminal derivative on one-tenth strip')
    ks,kc = (kdata[f'exact_postcomposition_{kind}_coefficients'] for kind in ('sine','cosine'))
    require(len(ks)==len(kc)==48,'complete postcomposition')
    dk = sum(4*j*(A(abs(Fraction(x)))+A(abs(Fraction(y))))*(4*j*(1+da)*s).exp()
             for j,(x,y) in enumerate(zip(ks,kc),1))
    require(dk<A('.000060') and da+(1+da)*dk<A('.05'),'whole trial derivative within one-twentieth')
    # Exact geometric series after the opposite-sign contour shift, including all frequencies.
    z=(-8*s).exp(); first=97
    nsum=16*z**first*(first**2/(1-z)+2*first*z/(1-z)**2+z*(1+z)/(1-z)**3)
    r=(-8*s*A('.95')).exp()
    require((nsum*r/(1-r)).sqrt()<A('7e-15'),'entire trial opposite-sign operator after actual P97')
    max_input=388*(-A(97)/64).exp()
    require(max_input<A('85.233'),'max over all n>=97')
    e=A('.0000002211')
    for bound,rows in (('.016009',45100),('.022765',91200)):
        require(A('7e-15')+4*e*max_input*arb(rows).sqrt() < A(bound),'true Parseval output row sum')
    dleft=(1+A(37)/388)*A('.016009')+(A('1.08')/192+A('.008')/4)*A('.022765')
    dright=A('1.11')*A('.573')*(1+A('.839')/388)
    require(dleft<A('.017710') and dright<A('.637406'),'complete ordered opposite-sign factors')
    rho=(arb(5831714953207175)+arb(5).sqrt())/21212218271020390
    beta=A('18.478324305027005').union(A('18.478338742519616'))
    cut=2048
    for j in range(97,cut+1):
        dist=2*abs((arb.pi()*j*rho+(beta/(2*j)).atan()-arb.pi()/4).sin())
        require(dist>0,'actual positive-i chord excludes zero')
        cap=A('.000754') if j in (99,190) else A('.000112')
        require(1/(8*j*j*dist)<cap,'original twice-primitive bound at '+str(j))
    require(A('.573')/(4*(cut+1))<A('.000112'),'whole remaining M input')
    v=A('2.374')/4
    vh=A(12044)/(4*46)**3
    require((v*v+2*v*vh).sqrt()<A('.596'),'true separated 99/190 multiplier Gram')
    tv=((A('.596')*A('.000754'))**2+(A('1.08')*A('.000112'))**2).sqrt()
    require(tv<A('.000465379'),'complete T_v twice-primitive')
    ell=A('41.6')
    total=arb(0)
    for j in range(11,cut+1):
        total+=((4*j-ell)/((4*j)**3*abs((arb.pi()*j*rho).sin())))**2
    ah=ell*A('.839')+12044*(2*total).sqrt()
    require(ah<90,'entire original derivative coefficient through 2048')
    require(A('.573')/(4*arb(96).sqrt())<A('.01463'),'one-sign twice-primitive L-infinity norm')
    middle=(A('1.335')/388+A('.00024')*A('.573')+(A('1.08')/192+A('.008')/4)*A('.839')*A('.573')
            +37*tv+A(37)/388*(90*A('.000754')+A('.023')*A('.01463'))+A('.017710')*A('.637406'))
    require(middle<A('.042255'),'whole M to M coordinate part')
    gate=(A('.042255')**2+A('.0018')**2+A('.00004')**2+A('.000052')**2).sqrt()
    require(gate<A('.042294'),'all-frequency coordinate gate')
    require(A('.042294')+A('9.62')*(A('.097')**2+A('.022')**2).sqrt()<1,'sufficient whole raw supplier')
    record={'source':sha(Path(__file__).read_bytes()),'IL':sha(actual),'natives':receipts,
            'unprojected_trial_opposite':'7e-15','whole_D_on_P97':'.022765','high_D_on_P97':'.016009',
            'D_left':'.017710','D_right':'.637406','alpha_prime_head':'90','v_twice_primitive':'.000465379',
            'middle_to_middle':'.042255','all_coordinate':'.042294','physical_normalized_open_gate':'.957706',
            'raw_sufficient':'9.62'}
    payload=(json.dumps(record,sort_keys=True,separators=(',',':'))+'\n').encode()
    (args.work/'coordinate-gate.json').write_bytes(payload)
    print(len(payload),sha(payload),flush=True)


if __name__=='__main__':
    main()
