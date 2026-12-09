"""Enclose the actual cohomology change on the two different parallels
inside the initial stationary-shape interval. An arbitrary small
trace-free affine correction and every possible marking are allowed.
"""
from pathlib import Path
import json,subprocess
import numpy as np
from flint import arb,ctx
from geometry import Basis
from moving_quadratic_world_recovery import frame
from intrinsic_marking_gate_of_actual_208_sections import matrix,receipt,periodic,contrast
from directed_hodge import SOURCE
import spline

PAR=r'''
I off;
I posroot(I a){return root(a);}
Series posroot(Series a){return rad(a);}
I squarev(I a){return sq(a);}
Series squarev(Series a){return square(a);}
template<class U> using Vec3=array<U,3>;
template<class U> Vec3<U> wedge(const Vec3<U>&a,const Vec3<U>&b){
    Vec3<U> v;
    for(int j=0;j<3;j++)v[j]=a[(j+1)%3]*b[(j+2)%3]-a[(j+2)%3]*b[(j+1)%3];
    return v;
}
template<class U> void parallel(Vec3<U>&x,Vec3<U>&y,const Vec3<U>&xx,const Vec3<U>&xy,const Vec3<U>&yy){
    auto a=wedge(x,y),a1=wedge(xx,y),b1=wedge(x,xy),a2=wedge(xy,y),b2=wedge(x,yy);
    U len=posroot(squarev(a[0])+squarev(a[1])+squarev(a[2]));
    Vec3<U> n;
    for(int j=0;j<3;j++){n[j]=a[j]/len;a1[j]=a1[j]+b1[j];a2[j]=a2[j]+b2[j];}
    auto k1=n[0]*a1[0]+n[1]*a1[1]+n[2]*a1[2],k2=n[0]*a2[0]+n[1]*a2[1]+n[2]*a2[2];
    for(int j=0;j<3;j++){
        x[j]=x[j]-off*((a1[j]-k1*n[j])/len);
        y[j]=y[j]-off*((a2[j]-k2*n[j])/len);
    }
}
'''
def cpp(n,m):
    source=SOURCE
    source=source.replace('array<Net,4>','array<Net,7>').replace('array<Values,4> f','array<Values,7> f')
    source=source.replace('for(int k=0;k<4;k++)f[k]=at_nodes(n[k]);','for(int k=0;k<7;k++)f[k]=at_nodes(n[k]);')
    source=source.replace('uu.derivative(1)};','uu.derivative(1),xx.derivative(0).derivative(0),xx.derivative(0).derivative(1),xx.derivative(1).derivative(1)};')
    source=source.replace('struct Net {',PAR+'\nstruct Net {')
    source=source.replace('JetVector c,v,w;','parallel(x,y,series(n[4],axis),series(n[5],axis),series(n[6],axis));\n    JetVector c,v,w;')
    source=source.replace('I area=root(length_sq(cross3(x,y)));','parallel(x,y,f[4][i][j],f[5][i][j],f[6][i][j]);\n        I area=root(length_sq(cross3(x,y)));')
    source=source.replace('visits=leaves=height=0;M[q]=whole(q*64);','off=q?I(3)/5000:I(57)/5000;visits=leaves=height=0;M[q]=whole(q);')
    source=source.replace('q*64','q').replace('2.e-9,-depth','8.e-9,-depth')
    prefix=spline.CPP.replace('constexpr int n=81,m=73;',f'constexpr int n={n},m={m};').replace('int main(int argc,char**argv){','int old_entry(int argc,char**argv){')
    if 'array<Net,4>' in source or source.count('parallel(x,y,')!=2 or 'off=q?' not in source:raise RuntimeError('parallel integral source assembly')
    return prefix+source

def main():
    ctx.prec=180;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    data=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz')
    den=int(data['denominator']);K=data['controls'][0]
    if den&(den-1) or abs(K).max()>=2**53:raise ArithmeticError('dyadic initial net')
    C=K.astype(float)/den;n,m=C.shape[:2];q=np.indices((n,m)).reshape(2,-1).T/np.array([n,m])
    W=Basis(q,n,m,2).jets(C);N,_,G,_,_=frame(W);T=W[:,1:3]
    b=np.einsum('nsc,nc->ns',W[:,3:],N)[:,[0,1,1,2]].reshape(-1,2,2)
    dN=-b@np.linalg.solve(G,T)
    U=[];H=[]
    for d in (.0114,.0006):
        h,l,st=periodic(T-d*dN,n,m);U.append(l);H.append(h)
    numeric=float(contrast(H[0],H[1]))
    print('early parallel independent harmonic contrast',numeric,H,flush=True)
    np.array(U).tofile(o/'registered-chart-spline-sites.bin');np.stack((C,C)).tofile(o/'world-time-spline-sites.bin')
    Path('two-parallel-energy.cpp').write_text(cpp(n,m))
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','two-parallel-energy.cpp','-o','par-energy'],check=True)
    subprocess.run(['./par-energy'],check=True)
    for name in ('world-time-spline-sites.bin','registered-chart-spline-sites.bin'):(o/name).unlink()
    lines=[r for r in (o/'actual-directed-endpoint-marked-energies.txt').read_text().splitlines() if r.startswith('phase ')]
    M=[matrix(row.split()[2:8]) for row in lines];res=receipt(M)
    ratio=arb(res['min_ratio']);spread=(arb(2).sqrt()*arb(31)/20000).exp()
    # P(0)=0. The later affine can reduce a cohomology contrast by
    # at most its singular-value ratio. Uniform scale cancels.
    safe=(ratio/spread).lower()
    phase=(safe-1)/(safe+1)
    result=dict(numeric_log_distance=numeric,exact_hull=str(ratio),affine_distortion=str(spread),
       whole_small_affine_ordinary_lower=str(max(arb(0),phase.lower())),
       trial=[[[str(y) for y in row] for row in x] for x in M],all_markings=res,phase_lines=lines)
    (o/'all_markings_for_the_early_offset_pair_even_after_a_free_small_affine.json').write_text(json.dumps(result))
    print('entire early physical affine ball marking-adjusted obstruction',{k:v for k,v in result.items() if k!='all_markings'},flush=True)
if __name__=='__main__':main()
