"""Shared construction of the actual rational spatial jets, the integral
radius, and the covariant focal enclosure. A subset of time pieces can be
restored without rebuilding any retired proof tree."""
from pathlib import Path
import numpy as np
from flint import arb
import spline,finite_cov
from true_complete_rational_area_scales import aligned
from complete_rational_geometry import CPP,bound,PRE
from forward_bounds import I,differences
def prepare(w,ff,good,aa,pieces):
 K=w['controls'];den=int(w['denominator']);eta=w['material_weight_controls'].astype(float)/(32*2**20)
 if den<=0 or den&(den-1) or abs(K).max()>2**52:raise ArithmeticError('input coefficients')
 rr=arb(int(w['dnum']))/(10*int(w['dden']))
 src=[format(bound(rr,1),'.17g'),format(bound(good['initial_area'][0],-1),'.17g'),*map(str,eta.shape)]
 src.extend(format(v,'.17g') for v in eta.ravel());dx=I(eta)
 for i in range(4):
    current=dx
    for j in range(4):
        src.append(format(float(current.mag().max()),'.17g'));current=differences(current,1)
    dx=differences(dx,0)
 for row in aa['time_bounds']:
    for v in (row['area0'][1],row['area1'][1],row['upper_time_quadratic_coefficient']):src.append(format(bound(v,1),'.17g'))
 Path('rational-geometry-metadata.txt').write_text(' '.join(src)+'\n')
 with open('rational-aligned-control-banks.bin','wb') as z:
    item_bytes=K.shape[1]*K.shape[2]*3*2*8
    for j in sorted({i//4 for i in pieces}):
        bank=[]
        for C,sh,q in zip(K[4*j:4*j+5],ff['shift'][j],ff['quaternion'][j]):
            X=aligned(C,sh,q,den);bank.append(np.stack([X.l,X.h],axis=-1))
        for k in range(4):
            ph=4*j+k
            if ph in pieces:
                z.seek(2*ph*item_bytes);bank[k].tofile(z);bank[k+1].tofile(z)
def source(K):
 code=spline.CPP.split('int main(int argc,char**argv){')[0].replace('constexpr int n=81,m=73;',f'constexpr int n={K.shape[1]},m={K.shape[2]};')
 start=code.index('vector<P> loadphase(int t){');a=code.index('    vector<P> patches(n*m);',start)
 code=code[:start]+'''vector<P> readnet(int t){
    ifstream f("rational-aligned-control-banks.bin",ios::binary);
    f.seekg((long long)t*n*m*6*sizeof(double));vector<V>A(n*m);
    for(auto&v:A)for(auto&x:v){double l,h;f.read((char*)&l,8);f.read((char*)&h,8);if(!f||!isfinite(l)||!isfinite(h)||l>h)throw 8;x=I(l,h);}
'''+code[a:]
 code=code[:code.index('void chase(')]
 a,b=finite_cov.SOURCE.split('long long active_count')[0].split('Decision nonlinear(const Slab&s){')
 old='net6(s.ends[0],W);net6(s.ends[1],W+36);';assert old in b
 b=b.replace(old,'makejets(q,c,W);')
 a0,a1=CPP.split('long long vis,passes,lefts;')
 code+=a+PRE+a0+'Decision decide(const Mixed&q,const Coord&c){'+b+'long long vis,passes,lefts;'+a1
 return code
