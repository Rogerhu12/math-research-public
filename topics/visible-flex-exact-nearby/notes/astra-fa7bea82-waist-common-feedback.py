"""Receive the original CG common-input positive feedback through the actual R150/R156 graph."""
import argparse
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path


def sha(b):
    return hashlib.sha256(b).hexdigest()


def upper(records, key):
    x = records[key]['ball']
    mid,rad = x.strip('[]').split(' +/- ')
    return F(mid)+F(rad)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--repo',type=Path,required=True);p.add_argument('--work',type=Path,required=True)
    a=p.parse_args()
    rel='topics/visible-flex-exact-nearby/notes/outer_rows_and_rough_positive_observations_ci/run-43844596176-1/actual-scientific-conclusion.json'
    blob=(a.repo/rel).read_bytes()
    assert len(blob)==60416 and sha(blob)=='ba8e647cc4572333407b8979f98315e94dbab53ff2ff0086fe1d1dcdb0f17b79'
    data=json.loads(blob)
    assert data['complete'] and data['proved'] and str(data['run_id'])=='43844596176'
    rows=data['complete_new_graphs']
    obs=rows['complete_genuine_and_rough_observations']['complete_new_records']
    end=rows['complete_outer_low_and_affine_rows']['complete_new_records']
    f=upper(obs,'complete_Phi_upper')
    u=upper(obs,'complete_Upsilon_upper')
    endnorm=u*upper(end,'complete_high_outer_row_upper')
    ell=F('.000001083805')
    boundary=F('8.81e29')
    assert f<F('1.87e36') and endnorm<F('3.295e29') and endnorm**2*(1+ell)**2<F('.14')*boundary**2
    assert f<2**121 and boundary<2**100
    root=F('19.464492')*f+F('1.938748')*F('.000005422')*boundary
    # Selected-height exponents were canceled algebraically before numerical comparison.
    reserve=F(1,10**30)
    physical=F('7.83')*root+reserve
    individual=F('8.120197')*root+reserve
    joint=F('15.85')*root+reserve
    r2=F('.097')**2+F('.022')**2
    for raw_n,norm_n,q in [(F('2.850e38'),F('2.835e37'),physical),
                           (F('2.955e38'),F('2.940e37'),individual),
                           (F('5.768e38'),F('5.739e37'),joint)]:
        assert q<raw_n and r2*q*q<norm_n*norm_n
    out={'source':sha(Path(__file__).read_bytes()),'WOBSA':sha(blob),'body':'1.870e36',
         'actual_affine_endpoint_pair':'3.295e29','terminal_energy_datum':'8.81e29',
         'selected_height':'2^-31223011','WPL':'2.850e38','each_mean':'2.955e38','joint':'5.768e38',
         'normalized_WPL':'2.835e37','normalized_each_mean':'2.940e37','normalized_joint':'5.739e37'}
    raw=(json.dumps(out,sort_keys=True,separators=(',',':'))+'\n').encode()
    (a.work/'common-feedback.json').write_bytes(raw)
    print(len(raw),sha(raw),flush=True)


if __name__=='__main__':
    main()
