"""Use full harmonic area modes to bound physical corrections even when registration is free."""
import json
import math
import subprocess
from fractions import Fraction as F
from pathlib import Path
import r940_bound_the_true_marked_harmonic_metrics_at_the_ends_of_the_certified_rational_torus_for_every_continuous_chart_and_any_integral_change_of_basis as trials
from r940_construct_two_degree_one_periodic_quartic_dirichlet_trials_on_all_exact_quintic_patches_of_the_certified_torus import write_inputs

AREA=[(F(9235935641100985,39582418599936),F(9235937739931585,39582418599936)),
      (F(513093610192165,2199023255552),F(513093744056617,2199023255552))]
UNIT=10**12


def sqr(z):
    a,b=z
    return (0 if a<=0<=b else min(a*a,b*b),max(a*a,b*b))


def sqrt_up(x):
    k=math.isqrt(x.numerator*UNIT**2//x.denominator)
    if k*k*x.denominator<x.numerator*UNIT**2:k+=1
    return F(k,UNIT)


def sqrt_down(x):
    return F(math.isqrt(x.numerator*UNIT**2//x.denominator),UNIT)


def signed(v):
    a,b=v
    return (-a,-b) if a<0 or (a==0 and b<0) else (a,b)


def mom_data():
    h={};m={}
    for row in Path('directed-rational-area-fourier-and-harmonic-errors.txt').read_text().splitlines():
        s=row.split();phase=int(s[1])//47
        num=lambda i:F.from_float(float(s[i]))
        if s[0]=='H':
            H=[(num(j),num(j+1)) for j in (4,6,8)]
            det=trials.determinant_upper(H)
            h[phase]=(H,det,num(3)/(num(2)*AREA[phase][0]))
        else:
            v=(int(s[2]),int(s[3]))
            x,y=sqr((num(4),num(5))),sqr((num(6),num(7)))
            a=AREA[phase]
            m[phase,v]=(sqrt_down(x[0]+y[0])/a[1],sqrt_up(x[1]+y[1])/a[0])
    if len(h)!=2 or len(m)!=36:raise ValueError('missing physical endpoints or harmonic frequencies')
    return h,m


def bounds(h,m):
    data=[{},{}]
    for (t,v),moment in m.items():
        H,d,C=h[t]
        e=trials.interval(H,*v)
        work=sqrt_up(C*e[1]*(1-1/d))
        data[t][v]=dict(moment=(max(F(0),moment[0]-work),min(F(1),moment[1]+work)),
            trial=moment,trial_error=work,energy=(e[0]/d,e[1]),C=C)
    return data


def cert_for_basis(mat,h,data):
    a,b=mat['first'];c,d=mat['second']
    ratio=F(mat['ratio']);edges=[]
    for v,p in data[0].items():
        w=signed((a*v[0]+c*v[1],b*v[0]+d*v[1]))
        if w not in data[1]:continue
        q=data[1][w]
        gap=max(p['moment'][0]-q['moment'][1],q['moment'][0]-p['moment'][1])
        if gap>0:
            M=min(p['C']*q['energy'][1],q['C']*p['energy'][1])
            edges.append((v,w,gap,M))
    def witness(e,K):
        k=(1+e)/(1-e);L=K*k;B=K*k*k
        if ratio>L:return ('harmonic_energy',mat['ray'])
        for v,w,gap,M in edges:
            g=gap-(B-1)
            if g>0 and g*g>(L-1)**2*L*M:return ('area_frequency',v,w)
        return None
    def search(affine):
        # True integer bisection. The tested lower bound is monotone.
        lo=0;hi=250000000
        while lo<hi:
            mid=(lo+hi+1)//2
            e=F(1,10**6) if affine else F(mid,10**9)
            K=1+F(mid,10**9) if affine else F(1)
            if witness(e,K):lo=mid
            else:hi=mid-1
        return lo
    e=search(False);k=search(True)
    return dict(first=mat['first'],second=mat['second'],epsilon_parts_per_billion=e,
        required_excess_condition_product_ppb=k,source_e=witness(F(e,10**9),F(1)),
        source_K=witness(F(1,10**6),1+F(k,10**9)),hodge_ratio=str(ratio),mode_count=len(edges))


def main():
    write_inputs()
    Path('core.hpp').write_text(trials.pinned(trials.CORE))
    base=trials.constant(trials.pinned(trials.SPLINE),'CPP').replace('int main(int argc,char**argv){','int unused_original_spline_main(int argc,char**argv){')
    extra=trials.constant(trials.pinned(trials.ENERGY),'SOURCE').split('Measure whole(int t){')[0]
    if extra.count('ldexp(2.e-9,-depth)')!=1:raise ValueError('unexpected quadrature tolerance')
    extra=extra.replace('ldexp(2.e-9,-depth)','ldexp(2.e-12,-depth)')
    cpp=next(Path('scripts').glob('r940_integrate_the_complete_true_rational_torus_harmonic_area_modes_and_bound_the_periodic_trial_errors.cpp')).read_text()
    Path('full-area-modes.cpp').write_text(base+extra+cpp)
    subprocess.run(['g++','-O3','-fno-fast-math','-ffp-contract=off','-std=c++17','full-area-modes.cpp','-o','full-area-modes'],check=True)
    subprocess.run(['./full-area-modes'],check=True)
    h,m=mom_data();data=bounds(h,m)
    matrices=trials.separation([h[t][0] for t in range(2)])['matrices']
    cert=[cert_for_basis(z,h,data) for z in matrices]
    identity=next(r for r in cert if r['first']==[1,0] and r['second']==[0,1])
    # Outside the enumerated set the energy ratio exceeds 3/2. For K=1
    # it forces epsilon>1/5; for one ppm K>1.49999. Clip the epsilon proof accordingly.
    all_e=min([200000000]+[r['epsilon_parts_per_billion'] for r in cert])
    all_k=min([250000000]+[r['required_excess_condition_product_ppb'] for r in cert])
    result=dict(identity=identity,all_classes_relative_ppb=all_e,necessary_condition_product_excess_ppb_at_one_ppm=all_k,
        phase_poincare=[float(h[j][2]) for j in range(2)],trial_determinants=[float(h[j][1]) for j in range(2)],
        matrices=len(cert),frequency_count=len(data[0]),maximum_certified_moment_gap_in_identity=float(max(
            max(data[0][v]['moment'][0]-data[1][v]['moment'][1],data[1][v]['moment'][0]-data[0][v]['moment'][1]) for v in data[0])))
    with open('true-rational-torus-all-affine-registration-period-and-area-mode-obstructions.json','w') as f:
        json.dump(dict(summary=result,affine_certificates=cert,frequencies=[{str(k):v for k,v in row.items()} for row in data]),f,default=str)
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)
if __name__=='__main__':main()
