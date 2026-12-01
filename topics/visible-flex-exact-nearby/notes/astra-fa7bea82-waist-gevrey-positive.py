"""New Gevrey-weighted energy and stable-port readback on the original high graph."""
from argparse import ArgumentParser
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
from flint import arb, ctx

ctx.prec = 256


def digest(data):
    return hashlib.sha256(data).hexdigest()


def endpoint(value, direction):
    if isinstance(value, str) and value.startswith('['):
        centre, radius = value.strip('[]').split(' +/- ')
        return F(centre) + direction * F(radius)
    return F(value)


def ball(value):
    value = F(value)
    return arb(value.numerator) / value.denominator


def main():
    parser = ArgumentParser()
    parser.add_argument('--repo', type=Path, required=True)
    parser.add_argument('--work', type=Path, required=True)
    args = parser.parse_args()
    notes = args.repo / 'topics/visible-flex-exact-nearby/notes'
    old = (notes / 'root_natural_negative_window_explicit_constants_ci/run-43792291190-1/actual-scientific-conclusion.json').read_bytes()
    assert len(old) == 57079 and digest(old) == '579b09aa7164ec4800187436248fdafca85691066afa419ed6fa8b6ab1de3086'
    obj = json.loads(old)
    assert obj['proved'] and obj['complete'] and obj['failure'] is None
    objects = obj['complete_original_objects_read_verbatim']
    root = objects['root_domain']
    operator = objects['ordered_operator']
    saved = obj['complete_saved_scalar_records_read_verbatim']
    assert len(saved['R0_terms']) == 8 and len(saved['amplitude_terms']) == 2
    def upper(data, key):
        return ball(endpoint(data[key], 1))
    eta = ball(endpoint(root['eta_low'], -1))
    sigma = ball('.8') * ball('.0000089')
    small = (sigma * arb(768).sqrt()).exp()
    dif = 385 * (small-1)
    lower = 2 * ball('1.592128') * dif
    drift = sigma * small * arb(385).sqrt() * ball('.083969')
    assert small < ball('1.000198') and lower < ball('.243') and drift < ball('.000012')
    # Every lost mixed term is in X=||sqrt(M)u||, Y=||(1+Mt)^(1/2)v||.
    raw = 2 * ball('1.000073') * lower
    cross = 4 * ball('.8') + 2 * (1 + arb(3).sqrt()) * drift
    even = raw + 2 * ball('.012') * arb(3)**ball('0.25') * drift
    assert (ball('1.228') - raw/388 - ball('.20')) * (ball('4.08') - even - ball('.50')) > (cross/2)**2
    assert ball('1.228')-raw/388 > ball('.2') and ball('4.08')-even > ball('.5')
    l0 = upper(root, 'L0')
    dl = dif*l0
    j0 = upper(root, 'J0')
    j1 = upper(root, 'J1')/(1-dl*j0)
    assert dl*j0 < ball('.012') and j1 < ball('.930')
    rterms = sum(ball(endpoint(x, 1)) for x in saved['R0_terms'])
    r0 = rterms * (sigma*48).exp()
    e2 = sum(ball(endpoint(x,1)) for x in saved['amplitude_terms']) * (sigma*48).exp()
    e = e2 + upper(saved,'n_minus_two_thirds')/eta * (r0 + j1*(l0+dl)*(upper(saved,'leading_I')+r0/4))
    diag = upper(operator,'Ai_A_upper') + upper(root,'lambda_up')*upper(operator,'Ai_D_upper')/eta
    assert e < ball('.32') and e + diag < ball('2.22')
    # q -> norm of the original prescribed, weighted physical t.
    stable = arb(388)**(-ball(1)/6) * ball('2.22')
    shell = (sigma*arb(1152).sqrt()).exp()/((2*ball('.00507850')).sqrt())
    endpoint_v = 1/(2*ball('.16069')).sqrt()
    body = ball('66.214')*shell
    terminal = ball('.008463') * arb(388)**(-ball(5)/6)*endpoint_v
    bc = (1+ball('.000001083805')) * terminal / ball('.14').sqrt()
    weak = ball('19.464492')*body + ball('1.938748')*ball('.000005422')*bc
    assert body < 660 and bc < 1
    # Reserve for both selected-height feedback and the physical receivers.
    assert ball('15.85')*weak*stable + 1 < 175000
    assert ball('8.120197')*weak*stable + 1 < 90000
    assert ball('7.83')*weak*stable + 1 < 87000
    natural = ball('10.611')*ball('1.061')*(ball('.097')**2+ball('.022')**2).sqrt()/ball('1.1')
    assert natural < ball('1.019')
    full = (1+1/arb(388)**2)**(ball(2)/3)*(5/(arb(1).exp()*sigma))**5
    assert full * ball(175000)*natural < ball('3e32')
    cutoff = 2**49
    freq = arb(4*cutoff)
    assert sigma*freq.sqrt() > 5
    far = (1+1/freq**2)**(ball(2)/3)*freq**(ball(5)/2)*(-sigma*freq.sqrt()).exp()
    assert ball(175000)*natural*far < ball('1e-98')
    # The L2 and homogeneous -1 estimates apply to the same natural graph.
    l2 = (ball(7)/(3*arb(1).exp()*sigma))**(ball(7)/3)
    m1 = (ball(13)/(3*arb(1).exp()*sigma))**(ball(13)/3)
    assert l2*ball(175000)<ball('2e17') and m1*ball(175000)<ball('3e28')
    result = {'source':digest(Path(__file__).read_bytes()),'RNEA':digest(old),'sigma':'0.00000712','root_graph_weighted':'2.22',
              'positive_shell_over_weighted_t':'exp(sigma*sqrt(1152))/sqrt(2*.00507850)',
              'joint_per_input_weight':'175000','each_mean_per_input_weight':'90000','WPL_per_input_weight':'87000',
              'whole_right_joint':'3e32','natural_cut':cutoff,'natural_tail_after_whole_original_right_joint':'1e-98',
              'natural_L2_joint':'2e17','natural_m1_joint':'3e28'}
    out=(json.dumps(result,sort_keys=True,separators=(',',':'))+'\n').encode()
    (args.work/'gevrey-positive.json').write_bytes(out)
    print(len(out),digest(out))


if __name__=='__main__':
    main()
