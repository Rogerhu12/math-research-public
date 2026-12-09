"""Correlate the actual second quadratic slab with its initial surface by a telescoping signed area integral, and replay only its surviving boxes."""
import io,json,hashlib,subprocess,zipfile
from fractions import Fraction
from pathlib import Path
import numpy as np
from flint import arb,ctx
from correlated_start_area import CPP as AREA,cube_times,root_time
from correlated_first_slab import CPP as FOCAL,compressed
from complete_static_harmonic_torus_reach import strings
from cover_released_conformal import source,edit
from conformal_weighted_area import b_slab,DEN
from verify_selected_anisotropic_world import actual_selected
from constant_area_parallel_repair import report

N=256
M=8

def segment_box(ts,j,h0,h1,maps):
    a=Fraction(float(ts[j]));b=Fraction(float(ts[j+1]))
    u=root_time(ts,h0)[0];v=root_time(ts,h1)[1]
    t0=max(float(a),np.nextafter(float(a+(b-a)*u),-np.inf))
    t1=min(float(b),np.nextafter(float(a+(b-a)*v),np.inf))
    l,h,_=b_slab(t0,t1,maps['knots'],maps['centers'],int(maps['denominator']))
    return [int(x) for x in np.r_[l,h]]

def telescoping(K,ts,maps,active,o):
    cpp=edit(AREA,'for(auto &v:b0){if(!(f>>z))throw runtime_error("zero parameter");v=I(ldexp(double(z),-45));}',
        'long long bl[3],bh[3];for(auto &v:bl)f>>v;for(auto &v:bh)f>>v;for(int j=0;j<3;j++)b0[j]=I(ldexp(double(bl[j]),-45),ldexp(double(bh[j]),-45));')
    cpp=edit(cpp,'g.h=I(double(i)/256.,double(i+1)/256.);','int li,ui;f>>li>>ui;g.h=I(double(li)/256.,double(ui)/256.);')
    cpp=edit(cpp,'if(depth<6)','if(depth<8)')
    Path('tel-area.cpp').write_text(strings()[0]+cpp)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','tel-area.cpp','-o','tel-area'],check=True)
    cumulative=arb(0);bounds={};boxes={}
    for j in range(2):
        for s in range(M):
            h0=Fraction(s,M);h1=Fraction(s+1,M);q0=segment_box(ts,j,h0,h0,maps)
            # The binary integers stay exactly representable before the two
            # divisions by powers of two. h is the local linear blend on this piece.
            raw=np.stack([(M-s)*K[j]+s*K[j+1],(M-s-1)*K[j]+(s+1)*K[j+1]])
            if np.max(abs(raw))>=2**52:raise ArithmeticError('subknots outside exact binary range')
            bins=[(N,N,N,segment_box(ts,j,h1,h1,maps))]
            if j==1:
                for i in active:
                    if int(i)*M//N==s:
                        lo=int(i)*M-s*N;hi=lo+M
                        boxes[int(i)]=segment_box(ts,j,Fraction(int(i),N),Fraction(int(i)+1,N),maps)
                        bins.append((int(i),lo,hi,boxes[int(i)]))
            Path('correl-gauges.txt').write_text('\n'.join([' '.join(map(str,q0))]+[' '.join(map(str,(i,lo,hi,*q))) for i,lo,hi,q in bins])+'\n')
            bank=o/'world-time-spline-sites.bin';(raw.astype('<f8')/(M*DEN)).tofile(bank)
            try:subprocess.run(['./tel-area'],check=True)
            finally:bank.unlink(missing_ok=True)
            tab=np.loadtxt(o/'correlated-area-differences-on-the-actual-first-slab.txt',ndmin=2)
            if list(tab[:,0])!=[x[0] for x in bins]:raise ArithmeticError('telescoping indices')
            def difference(row):
                return arb(float(row[1])).union(arb(float(row[2])))
            for r in tab[1:]:bounds[int(r[0])]=cumulative+difference(r)
            cumulative+=difference(tab[0])
    return bounds,boxes

def main():
    ctx.prec=188;o=Path('world');o.mkdir(exist_ok=True)
    K,ts,maps,proof=actual_selected()
    with zipfile.ZipFile(Path('..')/'saved.zip') as z:
        names={Path(n).name:n for n in z.namelist()}
        info=json.loads(z.read(names['actual_selected_world_residual_focal_and_chord_covers_at_its_own_initial_diameter.json']))
        R=np.loadtxt(io.BytesIO(z.read(names['remaining-two-clock-restricted-focal-cells.txt'])),ndmin=2,dtype=np.int64)
        witnesses=json.loads(z.read(names['physical_point_checks_on_the_actual_remaining_successive_world_slabs.json']))
    if R.shape!=(32463,8) or np.any(R[:,0]!=1) or info['remaining_pairs']!=0:raise ArithmeticError('wrong residual world')
    H=json.loads((Path('previous')/'directed_harmonic_periods_on_the_selected_successive_ellipsoidal_and_quadratic_world.json').read_text())
    if any(hashlib.sha256(K[int(j)].astype('<i8').tobytes()).hexdigest()!=v for j,v in H['physical_hashes'].items()):raise ArithmeticError('world knot identity')
    cg=compressed(R);lo,hi=cube_times(cg)
    mask=np.zeros(N+1,np.int64);np.add.at(mask,np.floor(N*lo).astype(int),1);np.add.at(mask,np.ceil(N*hi).astype(int),-1)
    active=np.flatnonzero(np.cumsum(mask)[:-1])
    bounds,boxes=telescoping(K,ts,maps,active,o)
    cap=arb(info['raw_cap']).upper();al,au=map(arb,proof['raw_area'][0]);a0=al.union(au)
    table=[];ratios={}
    for i in active:
        i=int(i);u=1+bounds[i]/a0
        if not u>0:raise ArithmeticError('area quotient')
        ratios[i]=u;radius=(cap*u.sqrt()/10).upper();n=int(np.ceil(float(radius)*2**42))+2
        if arb(n)/2**42<radius:raise ArithmeticError('radius conversion')
        table.append((i,n,*boxes[i]))
    np.savetxt('correl-bins.txt',table,fmt='%d');np.savetxt('compressed-open.txt',cg,fmt='%d')
    samples=[]
    for w in witnesses['points']:
        if w['phase']==1:
            i=min(N-1,int(Fraction(w['blend'])*N))
            if i in ratios:samples.append(str((arb(witnesses['initial_diameter_lower'])*arb(w['raw_curvature'])*ratios[i].lower().sqrt()/10).lower()))
    print('second-slab area ratio bins, true point',len(active),max(float(r.width()) if hasattr(r,'width') else float(r.upper()-r.lower()) for r in ratios.values()),samples,flush=True)
    if any(arb(x)>1 for x in samples):counts=[]
    else:
        pre=source().rsplit('int main(int argc,char**argv){',1)[0]
        pre=edit(pre,'ofstream frem;','extern int current_row,extra_level;extern long long extra_code;ofstream frem;')
        pre=edit(pre,'if(level>=16||fuel>=3500)','if(level>=16||fuel>=4800)')
        pre=edit(pre,'frem<<phase<<" "<<tile<<" "<<level<<" "<<addr','frem<<current_row<<" "<<extra_level<<" "<<extra_code<<" "<<level<<" "<<addr')
        driver=edit(FOCAL,'if(phase!=0)','if(phase!=1)')
        Path('second-focal.cpp').write_text(pre+driver);subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','second-focal.cpp','-o','second-focal'],check=True)
        bank=o/'world-time-spline-sites.bin';(K[1:3].astype('<f8')/DEN).tofile(bank)
        try:subprocess.run(['./second-focal'],check=True)
        finally:bank.unlink(missing_ok=True)
        counts=np.loadtxt(o/'correlated-first-slab-final-numbers.txt',dtype=np.int64).tolist()
        if counts[0]!=len(cg):raise ArithmeticError('missing residual boxes')
    np.savez_compressed(o/'quadratic_world_second_slab_telescoping_subtree_addresses.npz',merged=cg,bins=table)
    report(o,'final_second_slab_telescope_for_the_true_spatially_quadratic_world.json',dict(ph=1,counts=counts,active=active.tolist(),area_ratios={str(k):str(v) for k,v in ratios.items()},points=samples,raw_cap=str(cap)))
    print('final second-slab telescope',len(R),len(cg),counts,samples,flush=True)
if __name__=='__main__':main()
