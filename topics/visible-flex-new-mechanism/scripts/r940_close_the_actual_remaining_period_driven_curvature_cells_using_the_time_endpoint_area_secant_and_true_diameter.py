"""Use the exact endpoint area secant and the true spline diameter on the 920 retained cells."""
from earlier_correlated_area_focal_proof import *
from period_world_trial import actual
from sharp_world_diameter_and_persistent_focal_points import DIAM,centers,selected
from actual_between_site_two_contacts import foc,directed
from scipy.optimize import minimize
import spline
EXTRA=EXTRA.replace('previous/remaining-blend-refined-focal-addresses.txt','current-prior-addresses.txt').replace('ct!=408732','ct!=920')

def sharp_diameter(K,L,old):
    den=2**27
    raw=sorted({int(((L+arb(s))*den).upper().ceil().unique_fmpz()) for s in ('0.000002','0.000008','0.000025','0.000058')})
    core=spline.CPP.replace('int main(int argc,char**argv){','int original_spline_main(int argc,char**argv){').replace('constexpr int n=81,m=73;',f'constexpr int n={SH[0]},m={SH[1]};')
    Path('sharp.cpp').write_text(core+DIAM)
    dest=Path('world/world-time-spline-sites.bin');dest.write_bytes((K[:1].astype('<f8')/DEN).tobytes())
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','sharp.cpp','-o','sharp'],check=True)
    try: subprocess.run(['./sharp',*map(str,raw)],check=True)
    finally: dest.unlink(missing_ok=True)
    tab=np.loadtxt('world/directed-actual-initial-diameter-caps.txt',ndmin=2,dtype=np.int64)
    ok=[int(z[0]) for z in tab if z[-1]==0]
    return ([ok[0],den] if ok and arb(ok[0])/den<arb(old[0])/old[1] else old),tab.tolist()

def main():
    ctx.prec=181;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    f,K0,prev,K,frame,trial,old=actual(lambda n:np.load(p/n))
    S=np.load(p/'complete_physical_area_scales_of_the_second_twenty_four_over_256_period_driven_world.npz')
    d=json.loads((p/'the_actual_all_time_geometric_status_of_the_period_driven_second_twenty_four_over_256_world.json').read_text())
    oldreplay=json.loads((p/'the_132_exact_remaining_focal_boxes_of_the_second_twenty_four_over_256_period_driven_world.json').read_text())
    R=np.loadtxt(p/'remaining-focal-at-the-actual-diameter.txt',ndmin=2,dtype=np.int64)
    if R.shape!=(920,7) or np.any(R[:,3:5]) or oldreplay['counts'][-1]!=len(R) or old!=d['raw_D']:
        raise ArithmeticError('different retained addresses')
    rows=np.column_stack((np.zeros(len(R),dtype=np.int64),R[:,:3],R[:,5:7]))
    np.savetxt('current-prior-addresses.txt',rows,fmt='%d')
    L=arb(d['raw_diameter_lower']).lower();(num,den),tree=sharp_diameter(K,L,old)
    gs=gauss10();A=moments(I(K[0]/DEN),gs,4);Ae=moments(I(K[1]/DEN),gs,4)
    j1,j2=map(float,oldreplay['J_over_A']);row=S['area'][0]
    hmax=max(arb(0),(Ae[1]/A[0]-1+arb(j2)).upper())
    area_linear_factor=float(np.nextafter(float(hmax.upper()),np.inf));area_quadratic_factor=0.
    if area_linear_factor>=j1:area_linear_factor=j1;area_quadratic_factor=j2
    y=centers(rows);candidates=selected(K,np.vstack((y,np.column_stack((np.zeros(len(y)),y[:,1:])))),0,row,float(A[0].mid()))
    sites=[]
    for seed in candidates:
        def obj(w):return -foc(K,0,w)*np.sqrt(1+w[0]*float((Ae[0]/A[0]-1).mid()))
        opt=minimize(obj,seed,method='L-BFGS-B',bounds=[(0.,1.),*(zip(seed[1:]-.018,seed[1:]+.018))],options=dict(maxiter=70,ftol=1e-14))
        w=opt.x if np.isfinite(opt.fun) and opt.fun<obj(seed) else seed
        v,loc=directed(K,0,w,0);h=arb(loc[1]);a=max(arb(0),(1-h*arb(j1)-h*h*arb(j2)).lower())
        ratio=(L*v*a.sqrt()/10).lower();sites.append(dict(ratio=str(ratio),coordinates=loc))
        if ratio>1:break
    sites.sort(key=lambda item:-float(arb(item['ratio']).mid()))
    if arb(sites[0]['ratio'])>1:
        print('true forbidden point at required radius',sites[0],flush=True)
        report(o,'true_remaining_cells_stationary_curvature_and_chord_area_secant_of_second_period_world.json',
               dict(cap=[num,den],diameter_tree=tree,contacts=sites,strict_negative=True));return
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
    report(o,'true_remaining_cells_stationary_curvature_and_chord_area_secant_of_second_period_world.json',
           dict(cap=[num,den],diameter_tree=tree,contacts=sites,strict_negative=False,area_initial=list(map(str,A)),area_final=list(map(str,Ae)),J_over_A=[area_linear_factor,area_quadratic_factor],counts=cnt))
if __name__=='__main__':main()
