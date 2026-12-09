"""Refine only the remaining 132 focal cells of the second 24/256 period-driven trial."""
from earlier_correlated_area_focal_proof import *
from period_world_trial import actual
EXTRA=EXTRA.replace('previous/remaining-blend-refined-focal-addresses.txt','previous/remaining-full-step-focal.txt').replace('Both z;int t,i;','Both z{};int t,i;').replace('g>>t>>i>>z.od>>z.oa>>z.ld>>z.la','g>>t>>i>>z.od>>z.oa').replace('ct!=408732','ct!=132')
def main():
    ctx.prec=181;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    f,K0,parent,K,frame,idx,cap=actual(lambda n:np.load(p/n));num,den=cap
    S=np.load(p/'complete_physical_area_scales_of_the_second_twenty_four_over_256_period_driven_world.npz')
    d=json.loads((p/'the_actual_all_time_geometric_status_of_the_period_driven_second_twenty_four_over_256_world.json').read_text())
    if d['raw_D']!=cap or d['focal_remaining']!=132 or d['pairs_remaining']!=0 or d['strict_obstruction']:
        raise ArithmeticError('different true physical geometry receipt')
    A=moments(I(K[0]/DEN),gauss10(),4);area_linear_factor,area_quadratic_factor=ratio_bound(K[0],K[1]-K[0],A[0]);row=S['area'][0]
    x,y,z=[ab(a) for a in row[2::2]]
    def blossom(a,b):return (1-a)*(1-b)*x+(a*(1-b)+b*(1-a))*y+a*b*z
    bins=[]
    for j in range(128):
        a=arb(j)/128;b=arb(j+1)/128;up=max(t.upper() for t in (blossom(a,a),blossom(a,b),blossom(b,b)))
        bins.append(max(int(S['lower'][0]),int(((A[0]/up).sqrt()*2**32).lower().floor().unique_fmpz())))
    Path('phase-zero-correlation.txt').write_text(f'{area_linear_factor:.17g} {area_quadratic_factor:.17g}\n'+' '.join(map(str,bins)))
    (o/'world-time-spline-sites.bin').write_bytes((K[:2]/DEN).astype('<f8').tobytes())
    Path('rem.cpp').write_text('#include <map>\n'+''.join(strings())+NET+EXTRA)
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','rem.cpp','-o','rem'],check=True)
    try:subprocess.run(['./rem',str(num),str(den)],check=True)
    finally:(o/'world-time-spline-sites.bin').unlink(missing_ok=True)
    cnt=np.loadtxt(o/'counts-at-the-actual-physical-diameter.txt',dtype=np.int64).tolist()
    print('registered 24/256 world correlated initial scale and complete residual',area_linear_factor,area_quadratic_factor,cnt,flush=True)
    report(o,'the_132_exact_remaining_focal_boxes_of_the_second_twenty_four_over_256_period_driven_world.json',
           dict(raw_D=[num,den],area_initial=list(map(str,A)),J_over_A=[area_linear_factor,area_quadratic_factor],counts=cnt))
if __name__=='__main__':main()
