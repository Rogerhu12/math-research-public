"""Receive every original right input on the four propagated physical root columns."""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
from flint import arb, ctx


def sha(data):
    return hashlib.sha256(data).hexdigest()


def A(x):
    x = F(x)
    return arb(x.numerator) / x.denominator


def out(v):
    n = 1 << 95
    return str(F(int((v*n).upper().ceil().unique_fmpz()), n))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--work', required=True, type=Path)
    p.add_argument('--source-sha', required=True)
    args = p.parse_args()
    ctx.prec = 192
    folder = args.work / 'four-natural'
    kb = (folder/'right-kernels.json').read_bytes()
    assert (len(kb),sha(kb))==(14353,'f01993605f25e33ec86f6184a09866176d8d37fc7f833b4341957b52ddb22ae6')
    ks = json.loads(kb)
    assert len(ks['dangerous'])==128 and ks['modes']==list(range(97,101))
    assert ks['denominator']==1<<85 and ks['nodes']==8192 and ks['range']==[97,2240]
    full = (folder/'full-negative.json').read_bytes()
    assert sha(full)==args.source_sha
    f = json.loads(full)
    assert f['near']+f['strict']==3073 and len(f['individual'])==4
    den = ks['denominator']
    G = A('10.611')*A('1.061')*(A('.097')**2+A('.022')**2).sqrt()/A('1.1')
    rates = {}
    for tag in ('full_signed_raw_error','full_signed_raw','full_signed_left_high','full_signed_mean'):
        b = [A(col[tag]) for col in f['individual']]
        q = [z*(4*j)/(1+arb(16*j*j))**(A(2)/3) for j,z in zip(ks['modes'],b,strict=True)]
        qn = sum(z*z for z in q).sqrt()
        danger = A(0)
        for kg,box in ks['dangerous'].values():
            assert len(box)==4
            co = []
            for rl,rh,il,ih in box:
                assert rl<=rh and il<=ih
                co.append((A(max(abs(rl),abs(rh))**2+max(abs(il),abs(ih))**2)).sqrt()/den)
            danger += (A(F(kg,den))*sum(z*c for z,c in zip(q,co,strict=True)))**2
        finite = A('10.611')*((danger+(A('1.013')*qn/256)**2).sqrt()+(A('.001478195413789')+A('.000734476777421'))*qn)
        direct = G*sum(z*z for z in b).sqrt()
        rates[tag] = dict(normalized=out(finite.min(direct)),primitive=out(qn),dangerous=out(danger.sqrt()),direct=out(direct))
    # R258 derived these two majorants from the individual weighted Cauchy roots
    # before either constant receiver. Thus the same majorants control the complete
    # unweighted mixed root after undoing the two particular propagation constants.
    mixed = A('.000846459')*A(5).sqrt()/(A('.571')*A('9.446614'))+A('.000056416')/(A('.571')*A('7.83'))
    high_tail = A('.000846459')+A('.000056416')
    raw_tail = A('7.83')*mixed/A('.73524916')
    mean_tail = A('8.120197')*mixed
    all_high=A(rates['full_signed_left_high']['normalized'])+high_tail
    all_raw=A(rates['full_signed_raw']['normalized'])+raw_tail
    all_mean=A(rates['full_signed_mean']['normalized'])+mean_tail
    result=dict(source=sha(Path(__file__).read_bytes()),kernel=sha(kb),source_ledger=sha(full),front=rates,
                remaining=dict(high=out(high_tail),mixed=out(mixed),raw=out(raw_tail),each_mean=out(mean_tail)),
                full=dict(true_left_high=out(all_high),raw=out(all_raw),each_mean=out(all_mean),normalized_low=out(A('.876')*all_raw)))
    data=(json.dumps(result,sort_keys=True,separators=(',',':'))+'\n').encode()
    (folder/'full-right-negative.json').write_bytes(data)
    print(len(data),sha(data),flush=True)
    for k,v in result['full'].items():print(k,float(F(v)),flush=True)


if __name__=='__main__':
    main()
