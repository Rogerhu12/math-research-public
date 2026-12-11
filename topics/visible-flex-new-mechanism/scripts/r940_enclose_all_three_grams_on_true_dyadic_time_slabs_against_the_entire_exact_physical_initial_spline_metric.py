"""Enclose the full material Gram of a dyadic spline movie against one frozen, physically induced spline metric."""
from fractions import Fraction
from pathlib import Path
import subprocess
import numpy as np
import spline
from certify_dynamic_full_step import NET

# The inherited tensor net differentiates actual Bezier positions before spatial/time hulls.
# Only the two true first derivatives are used. Local cell coordinates are common to both surfaces.
CHECK=r'''
using Tang=array<V,2>;
long long visits,passed,remain;long long denom,epsnum;
ofstream lefts;
V center(const V&a){V z;for(int i=0;i<3;i++)z[i]=I(mid(a[i]));return z;}
I dotprod(const V&a,const V&b){I z(0);for(int k=0;k<3;k++)z=z+a[k]*b[k];return z;}
Tang mean_frame(const Net&a){
    Tang result;
    for(int k=0;k<2;k++)for(int co=0;co<3;co++){
        double l=1e100,h=-1e100;
        for(int t=0;t<2;t++)for(int i=0;i<6;i++)for(int j=0;j<6;j++){
            auto x=a.z[t][i][j][k][co];l=min(l,x.l);h=max(h,x.h);
        }
        result[k][co]=I(l*.5+h*.5);
    }return result;
}
bool matrix_lower(const Tang&base,const Tang&a,const Tang&b,const I&scale,const I&subtract){
    I v[3];int c=0;
    for(int i=0;i<2;i++)for(int j=i;j<2;j++){
        v[c++]=scale*(dotprod(a[i],base[j])+dotprod(base[i],a[j])-dotprod(base[i],base[j]))-subtract*dotprod(b[i],b[j]);
    }
    return v[0].l>0&&v[2].l>0&&(v[0]*v[2]-sq(v[1])).l>0;
}
bool accept_gram(const Net&moving,const Net&fixed,const I&lo,const I&hi){
    Tang a=mean_frame(moving),b=mean_frame(fixed);
    for(int t=0;t<2;t++)for(int i=0;i<6;i++)for(int j=0;j<6;j++){
        Tang A={moving.z[t][i][j][0],moving.z[t][i][j][1]};
        Tang B={fixed.z[t][i][j][0],fixed.z[t][i][j][1]};
        if(!matrix_lower(b,B,A,hi,I(1))||!matrix_lower(a,A,B,I(1),lo))return false;
    }return true;
}
int split_axis(const Net&a,const Net&b){
    double sep[3]={};for(const Net*p:{&a,&b})for(int t=0;t<2;t++)for(int i=0;i<6;i++)for(int j=0;j<6;j++)for(int k=0;k<2;k++)for(int z=0;z<3;z++){
        auto x=p->z[t][i][j][k][z];
        if(!i)sep[0]=max(sep[0],abs(mid(x)-mid(p->z[t][5][j][k][z])));
        if(!j)sep[1]=max(sep[1],abs(mid(x)-mid(p->z[t][i][5][k][z])));
        if(!t)sep[2]=max(sep[2],abs(mid(x)-mid(p->z[1][i][j][k][z])));
    }return int(max_element(sep,sep+3)-sep);
}
void gram_chase(const Net&a,const Net&b,const I&lo,const I&hi,int t,int tile,int level,long long addr,int&fuel){
    visits++;fuel++;if(accept_gram(a,b,lo,hi)){passed++;return;}
    if(level>=16||fuel>=1200){remain++;lefts<<t<<" "<<tile<<" "<<level<<" "<<addr<<"\n";return;}
    Net al,ah,bl,bh;int d=split_axis(a,b);
    bisect(a,al,ah,d);bisect(b,bl,bh,d);
    gram_chase(al,bl,lo,hi,t,tile,level+1,addr*8+2*d,fuel);
    gram_chase(ah,bh,lo,hi,t,tile,level+1,addr*8+2*d+1,fuel);
}
int main(int argc,char**argv){
    if(argc!=3)return 1;setup();is_chart=false;epsnum=stoll(argv[1]);denom=stoll(argv[2]);
    I eps=I(double(epsnum))/I(double(denom));if(eps.h>=1||eps.l<=0)return 2;
    I lo=I(1)-eps,hi=I(1)+eps;
    auto frozen=loadphase(0);ifstream in("chosen_edges_of_the_dyadic_world.txt");ofstream stats("world/initial-induced-metric-continuous-counts.txt");
    lefts.open("world/initial-induced-metric-remaining-addresses.txt");int t;
    while(in>>t){
        auto f=loadphase(t),g=loadphase(t+1);visits=passed=remain=0;
        for(int i=0;i<n*m;i++){
            auto q=net(f[i],g[i]);auto p=net(frozen[i],frozen[i]);int fuel=0;
            gram_chase(q,p,lo,hi,t,i,0,0,fuel);
        }
        cout<<"fixed physical initial tensor full material and time cover "<<t<<" "<<visits<<" "<<passed<<" "<<remain<<endl;
        stats<<t<<" "<<visits<<" "<<passed<<" "<<remain<<"\n";stats.flush();
    }return 0;
}
'''


def run(K,den,epsilon,edges):
    K=np.asarray(K);edges=np.unique(np.asarray(edges,int))
    if K.dtype.kind not in 'iu' or max(abs(int(K.min())),abs(int(K.max())))>=2**53 or den&(den-1):
        raise ArithmeticError('coordinates must enter the interval code exactly')
    if not len(edges) or min(edges)<0 or max(edges)>=len(K)-1 or not 0<epsilon<1:raise ValueError('edge or spectral threshold')
    N,M=K.shape[1:3]
    base=spline.CPP.replace('constexpr int n=81,m=73;','constexpr int n=%d,m=%d;'%(N,M))
    base=base.replace('int main(int argc,char**argv){','int original_quintic_main(int argc,char**argv){')
    # Only the spline component and subdivision routines are required from the dynamic net.
    src=base+NET[:NET.index('long long fastpass=')]+CHECK
    Path('true_induced_initial_comparison.cpp').write_text(src)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','true_induced_initial_comparison.cpp','-o','true_induced_initial_comparison'],check=True)
    world=Path('world/world-time-spline-sites.bin')
    try:
        with world.open('wb') as f:
            for a in K:(a.astype('<f8')/den).tofile(f)
        Path('chosen_edges_of_the_dyadic_world.txt').write_text(''.join(str(x)+'\n' for x in edges))
        e=Fraction(epsilon);subprocess.run(['./true_induced_initial_comparison',str(e.numerator),str(e.denominator)],check=True)
    finally:world.unlink(missing_ok=True)
    counts=np.loadtxt('world/initial-induced-metric-continuous-counts.txt',dtype=np.int64,ndmin=2)
    if not np.array_equal(edges,counts[:,0]):raise ArithmeticError('a requested physical edge has not been evaluated')
    return dict(fixed_reference='the entire exact physical first spline',epsilon=[e.numerator,e.denominator],total_edges=len(K)-1,
                checked_edges=edges.tolist(),visits=int(counts[:,1].sum()),leaves=int(counts[:,2].sum()),remaining=int(counts[:,3].sum()))
