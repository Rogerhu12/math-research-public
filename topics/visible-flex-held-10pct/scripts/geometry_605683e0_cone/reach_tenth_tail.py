"""True integral, curvature and prospective pole-to-cut budget for a low-curvature fixed radial metric."""
import argparse
from fractions import Fraction as F
from pathlib import Path
import subprocess
import sys

from background import change, derive
from spatial_bootstrap import digest, read, write

CONFIG=Path(__file__).with_name('reach_tenth_tail.json')
SHA='6d838a020a439d130010569986af80a980550bc4781219ede80044fecc94fa9b'


def bounds(data):
    lo=lambda key:F(data[key]['lower_exact'])
    hi=lambda key:F(data[key]['upper_exact'])
    cfg=read(CONFIG)
    rc=F.from_float(cfg['rCut'])
    cuff=rc-F.from_float(cfg['width'])
    assert cuff>F('.0119') and lo('positive_exact_normalization')>235
    assert lo('cell0_inner_radius')>F('.09422') and hi('exact_background_height')<F('.010713')
    W=F('.130000000002')
    assert F.from_float(data['all_cells_slope_upper'])<W
    k=F.from_float(cfg['curvatureBound']);assert k<F('2.650000000001')
    # For every n>=16 the zero valley and unit segment weights agree with the deep unmodified source.
    d=F.from_float(.006);eta=d*F.from_float(.05);Y=6*d+6*eta/(1-F('.36'))
    assert 7*Y/F('3.46')<F('.1') and F(3,20)**4*2**11>1
    assert F('.065')*F(10,9)*64*F(3,20)/d<256
    for n,e,f,limit in [(159,278,239,F('.32')),(160,280,240,F('.16'))]:
        Wn=F(256,2**e)
        rate=F(7,2)*F(15,8)*Wn*(17+F(7*n,5))/(cuff*F(1,5000*2**f))+7*Wn/cuff
        assert rate<limit
    assert F(17,20)*F(1212,1205)<1
    # Original protected collar and untouched cells are covered by the same two radial speed bounds.
    rx=cuff*eta/F('3.47')
    assert F('.065')*F('.000607')*(1+F(15,4))<k*235*rx/(2*(1+F('.065')**2))
    assert 7*eta/F('3.46')<F('.000607') and F('.0641')/(1-F('.000607'))<F('.065')
    assert W**2<(F('1.37')*lo('cell0_inner_radius'))**2*(1+W**2)
    assert F('.008000000002')/cuff<F('.673')
    assert k*F('1.37')<F('3.631')
    chord=F('.065');assert 1+W**2<(1+W*chord)**2
    metric=F('1.000074');assert metric**2>(1+F('.000001'))*(1+F('.012')**2)
    L=F('.29573');B=F('.025');assert metric*(rc+chord*hi('exact_background_height'))<L
    assert L**2-F('.2947')**2<B**2
    gamma=F('.84');support=F('.388');assert (F('1.20')-B)**2*(1-gamma**2)>(support+L*gamma)**2
    assert L**2+(F('1.29')+B+F('.35'))**2<F('1.692')**2
    return dict(background_meridional_curvature_at_most='binary64(2.65)',background_circular_curvature_less_than='1.37',absolute_intrinsic_Gaussian_curvature_less_than='3.631',
                conditional_meridian_less_than='.29573',required_cut_horizontal_radius_at_least='.2947',required_cut_height=['1.20','1.29'],
                required_induced_height_gradient_at_most='.84',conditional_outward_support_greater_than='.388',conditional_half_column='.35',conditional_tail_ball_radius_less_than='1.692')


def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--source',required=True,type=Path);ap.add_argument('--out',required=True,type=Path);ap.add_argument('--node',default='node');args=ap.parse_args()
    if digest(CONFIG)!=SHA:raise ValueError('Different low-curvature fixed radial metric')
    out=args.out.resolve();out.mkdir(parents=True,exist_ok=False);derive(out)
    integral=out/'cone-integrals.py';s=integral.read_text()
    for before,after in [('assert lower(aa) > mp.mpf(1)/25','assert lower(aa) > mp.mpf(119)/10000'),("cfg.get('warpWeightLevels', [])[1:]","cfg.get('warpWeightLevels', [])[16:]"),("cfg['curvatureBound'] == 8","cfg['curvatureBound'] == 2.65"),('chi*abs(w*dz)/(8*E*iv.sqrt(E))',"chi*abs(w*dz)/(q(cfg['curvatureBound'])*E*iv.sqrt(E))"),('Arest = TV/8+radial_rest',"Arest = TV/q(cfg['curvatureBound'])+radial_rest")]:
        s=change(s,before,after)
    integral.write_text(s)
    subprocess.run([args.node,out/'dump-cone.mjs',args.source.resolve(),CONFIG,out/'constants.json'],check=True)
    subprocess.run([sys.executable,integral,'--input',out/'constants.json','--out',out/'integrals.json','--cells','16','--panels','128'],check=True)
    r=read(out/'integrals.json');write(out/'receipt.json',dict(config_sha256=SHA,verified=bounds(r),**{k:r[k] for k in ['positive_exact_normalization','cell0_inner_radius','exact_background_height','all_cells_slope_upper']}))

if __name__=='__main__':main()
