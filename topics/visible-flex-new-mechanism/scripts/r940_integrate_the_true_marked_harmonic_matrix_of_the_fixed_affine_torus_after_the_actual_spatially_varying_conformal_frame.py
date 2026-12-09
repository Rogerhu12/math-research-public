"""Integrate the fixed affine target in its true moving conformal frame, and compare it to the previously certified physical sections."""
from pathlib import Path
from fractions import Fraction as F
import json,zipfile,subprocess,hashlib
import numpy as np
from scipy.ndimage import spline_filter
from flint import arb,ctx
import spline,directed_hodge
from interval_material_anchors import exact_parameter
from affine_conformal_rows import Basis,points,rational_jets,SH,DEN,Periods
from selected_embedded_reference import load_world
from endpoint_conformal_proof import fr
from directed_energy_pairs import distance,measure
from constant_area_parallel_repair import report

PUSH=r'''
I bpar[3],chol[3][3];
template<class T>T constant(I x);
template<>I constant<I>(I x){return x;}
template<>Series constant<Series>(I x){Series z{};z.a[0]=x;return z;}
template<class T>array<T,3> transformed(const array<T,3>&z,const array<T,3>&v){
    T zz{},bz{},zv{},bv{},bb{};
    for(int i=0;i<3;i++){
        auto b=constant<T>(bpar[i]);zz=zz+z[i]*z[i];bz=bz+b*z[i];zv=zv+z[i]*v[i];bv=bv+b*v[i];bb=bb+b*b;
    }
    T two=constant<T>(I(2)),w=constant<T>(I(1))-two*bz+bb*zz;
    array<T,3>V{},res{};
    // Both material tangents are multiplied by the same w^2. This positive
    // scalar cancels exactly in the two-dimensional Dirichlet integrand.
    for(int i=0;i<3;i++){
        auto b=constant<T>(bpar[i]);
        V[i]=w*(v[i]-two*zv*b)-two*(bb*zv-bv)*(z[i]-zz*b);
    }
    for(int j=0;j<3;j++)for(int i=0;i<3;i++)res[j]=res[j]+V[i]*constant<T>(chol[i][j]);
    return res;
}
'''
RUN=r'''
int run(){
    setup();gauss_setup();
    ifstream f("target-linear-and-conformal-parameters.bin",ios::binary);
    auto get=[&](I&v){double a,b;f.read((char*)&a,8);f.read((char*)&b,8);if(!f||a>b||!isfinite(a)||!isfinite(b))throw 4;v=I(a,b);};
    for(auto &v:bpar)get(v);for(auto&row:chol)for(auto&v:row)get(v);
    auto m=whole(0);ofstream o("world/directed-intrinsic-fixed-affine-reference-energy.txt");o<<hexfloat;
    for(auto &v:m)o<<v.l<<" "<<v.h<<" ";o<<defaultfloat<<visits<<" "<<leaves<<" "<<height<<"\n";
    return 0;
}
}
int main(){return marked_energy::run();}
'''

def edit(s,a,b,n=1):
    if s.count(a)!=n:raise ArithmeticError(('source mismatch',a,s.count(a)))
    return s.replace(a,b)

def factors(raw,den):
    P=[[arb(int(x))/den for x in row] for row in raw];L=[[arb(0) for _ in range(3)] for _ in range(3)]
    for i in range(3):
        for j in range(i+1):
            v=P[i][j]-sum(L[i][k]*L[j][k] for k in range(j))
            if i==j and not v>0:raise ArithmeticError('unproved physical matrix positivity')
            L[i][j]=v.sqrt() if i==j else v/L[j][j]
    return L

def program():
    base=edit(spline.CPP,'int main(int argc,char**argv){','int original_spline_main(int argc,char**argv){')
    base=edit(base,'constexpr int n=81,m=73;',f'constexpr int n={SH[0]},m={SH[1]};')
    C=directed_hodge.SOURCE.split('int run(){')[0]
    C=edit(C,'array<Series,3> energy_series(',PUSH+'\narray<Series,3> energy_series(')
    C=edit(C,'array<Net,4>','array<Net,5>',3)
    C=edit(C,'    JetVector c,v,w;','    auto pos=series(n[4],axis);x=transformed(pos,x);y=transformed(pos,y);\n    JetVector c,v,w;')
    C=edit(C,'array<Values,4> f;','array<Values,5> f;')
    C=edit(C,'for(int k=0;k<4;k++)f[k]=at_nodes(n[k]);','for(int k=0;k<5;k++)f[k]=at_nodes(n[k]);')
    C=edit(C,'        I area=root(length_sq(cross3(x,y)));','        x=transformed(f[4][i][j],x);y=transformed(f[4][i][j],y);\n        I area=root(length_sq(cross3(x,y)));')
    C=edit(C,'uu.derivative(0),uu.derivative(1)};','uu.derivative(0),uu.derivative(1),xx};')
    return base+C+RUN

def main():
    ctx.prec=190;o=Path('world');o.mkdir(exist_ok=True);p=Path('previous')
    W,ts,g,_=load_world();r=np.load(p/'one_equal_area_physical_reference_for_the_selected_true_quadratic_torus.npz')
    i=int(r['section']);t=float(r['time']);den=int(r['denominator']);P=r['physical_tensor']
    if i!=144 or ts[i]!=t:raise ArithmeticError('target section')
    b=exact_parameter(g['maps'],t);L=factors(P,den);bp=[fr(x) for x in b]
    params=bp+[z for row in L for z in row]
    ranges=[[np.nextafter(float(z.lower()),-np.inf),np.nextafter(float(z.upper()),np.inf)] for z in params]
    np.array(ranges,dtype='<f8').tofile('target-linear-and-conformal-parameters.bin')
    q=Basis(points(SH),*SH,1);jet=rational_jets(q.jets(W[i]/DEN),np.asarray(b,float))
    tangent=(jet[:,1:3]@np.linalg.cholesky(P.astype(float)/den)).reshape(*SH,2,3)
    ph=Periods(tangent);x=np.stack(np.meshgrid(np.arange(SH[0])/SH[0]+.125,np.arange(SH[1])/SH[1],indexing='ij'),axis=-1)
    y=ph.U-x
    field=np.stack([spline_filter(y[...,j],order=5,mode='grid-wrap') for j in range(2)]+[np.zeros(SH)],axis=-1)
    ticks=np.rint(field*2**35).astype(np.int64);trial=ticks.astype(float)/2**35
    if np.max(abs(q.jets(trial)[:,0,:2].reshape(*SH,2)-y))>1.e-6:raise ArithmeticError('material trial potentials')
    (W[i].astype('<f8')/DEN).tofile(o/'world-time-spline-sites.bin');trial.astype('<f8').tofile(o/'registered-chart-spline-sites.bin')
    Path('true-affine-harmonic.cpp').write_text(program())
    try:
        subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','true-affine-harmonic.cpp','-o','true-affine-harmonic'],check=True)
        subprocess.run(['./true-affine-harmonic'],check=True)
    finally:
        (o/'world-time-spline-sites.bin').unlink(missing_ok=True);(o/'registered-chart-spline-sites.bin').unlink(missing_ok=True)
    row=(o/'directed-intrinsic-fixed-affine-reference-energy.txt').read_text().split()
    v=[fr(F(float.fromhex(s))) for s in row[:6]];M=[v[j].union(v[j+1]) for j in (0,2,4)];cnt=list(map(int,row[6:]))
    with zipfile.ZipFile(Path('..')/'saved.zip') as ar:
        names={Path(s).name:s for s in ar.namelist()};old=json.loads(ar.read(names['directed_harmonic_periods_on_the_selected_successive_ellipsoidal_and_quadratic_world.json']))
    if old['physical_branch']!='integrable_periodic_spatial_controls':raise ArithmeticError('moving material source')
    rows=[]
    for j,m in old['H'].items():
        lo,hi=distance([arb(z) for z in m],M);eps=(lo*lo-1)/(lo*lo+1)
        rows.append([int(j),str(lo),str(hi),str(eps.lower())])
    best=max(rows,key=lambda r:float(arb(r[-1]).mid()))
    np.savez_compressed(o/'two_integer_quintic_trial_potentials_for_the_exact_affine_reference_torus.npz',controls=ticks,denominator=2**35)
    print('true complete affine target energies',cnt,list(map(str,M)),str(measure(M)),'relative to registered moving family',rows,'strongest',best,flush=True)
    report(o,'actual_fixed_affine_reference_harmonic_matrix_and_its_canonical_metric_error_from_the_returned_429_control_world.json',
           dict(section=i,time=t,source_hash=hashlib.sha256(W[i].astype('<i8').tobytes()).hexdigest(),affine=P.tolist(),denominator=den,
                conformal_parameter=[str(z) for z in b],matrix=list(map(str,M)),trial_determinant=str(measure(M)),counts=cnt,period_comparison=rows,best=best))
if __name__=='__main__':main()
