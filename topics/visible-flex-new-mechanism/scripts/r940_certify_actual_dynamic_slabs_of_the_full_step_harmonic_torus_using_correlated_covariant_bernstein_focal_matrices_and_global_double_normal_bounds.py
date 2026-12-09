"""Directed focal and material-pair cover on dynamic slabs of the declared full-step physical torus.

The saved spline varies affinely in its monotone cubic blend. A directed
lower bound on the separate physical scale turns each slab into a single
raw curvature and double-foot radius requirement.
"""
from pathlib import Path
from fractions import Fraction
from math import isqrt
import subprocess
import numpy as np
from complete_static_harmonic_torus_reach import strings
from direct_positive_harmonic_torus import DEN,direct_diameter
from constant_area_parallel_repair import report
NET=r'''
struct Net{array<V,5> z[2][6][6];};
I combi(int n,int k){int a=1;for(int i=0;i<k;i++)a=a*(n-i)/(i+1);return I(a);}
I liftcoef(int old,int i,int k){
    if(k<0||k>old||i-k<0||i-k>5-old)return I(0);
    return combi(old,k)*combi(5-old,i-k)/combi(5,i);
}
Net net(const P&l,const P&h){
    Net a;
    for(int e=0;e<2;e++){
        const P&q=e?h:l;
        for(int i=0;i<=5;i++)for(int j=0;j<=5;j++){
            auto &z=a.z[e][i][j];
            for(int p=max(0,i-1);p<=min(4,i);p++)z[0]=addv(z[0],scalev(5*liftcoef(4,i,p),subv(q[p+1][j],q[p][j])));
            for(int p=max(0,j-1);p<=min(4,j);p++)z[1]=addv(z[1],scalev(5*liftcoef(4,j,p),subv(q[i][p+1],q[i][p])));
            for(int p=max(0,i-2);p<=min(3,i);p++){
                auto x=subv(subv(q[p+2][j],q[p+1][j]),subv(q[p+1][j],q[p][j]));
                z[2]=addv(z[2],scalev(20*liftcoef(3,i,p),x));
            }
            for(int p=max(0,i-1);p<=min(4,i);p++)for(int b=max(0,j-1);b<=min(4,j);b++){
                auto x=subv(subv(q[p+1][b+1],q[p][b+1]),subv(q[p+1][b],q[p][b]));
                z[3]=addv(z[3],scalev(25*liftcoef(4,i,p)*liftcoef(4,j,b),x));
            }
            for(int p=max(0,j-2);p<=min(3,j);p++){
                auto x=subv(subv(q[i][p+2],q[i][p+1]),subv(q[i][p+1],q[i][p]));
                z[4]=addv(z[4],scalev(20*liftcoef(3,j,p),x));
            }
        }
    }return a;
}
void bisect(const Net&p,Net&l,Net&h,int d){
    if(d==2){
        for(int i=0;i<6;i++)for(int j=0;j<6;j++)for(int k=0;k<5;k++){
            l.z[0][i][j][k]=p.z[0][i][j][k];h.z[1][i][j][k]=p.z[1][i][j][k];
            l.z[1][i][j][k]=h.z[0][i][j][k]=scalev(.5,addv(p.z[0][i][j][k],p.z[1][i][j][k]));
        }return;
    }
    for(int e=0;e<2;e++)for(int s=0;s<6;s++)for(int k=0;k<5;k++){
        array<V,6> a,x,y;
        for(int i=0;i<6;i++)a[i]=d?p.z[e][s][i][k]:p.z[e][i][s][k];
        divide_curve(a,x,y);
        for(int i=0;i<6;i++)if(d){l.z[e][s][i][k]=x[i];h.z[e][s][i][k]=y[i];}
            else{l.z[e][i][s][k]=x[i];h.z[e][i][s][k]=y[i];}
    }
}
long long fastpass=0,affpass=0,fvisit=0,fleft=0;
I norm_upper(V a){
    // Only the upper norm is needed. A box containing the zero vector is
    // admissible here, whereas the inherited reciprocal-safe root requires
    // a strictly positive lower endpoint.
    I q=length_sq(a);return I(root(I(max(1e-280,q.h))).h);
}
bool affine_positive(const Net&p,const array<V,5>&W){
    V U0=midvec(W[0]),V0=midvec(W[1]);double nu=mid(length_sq(U0));
    if(!(nu>0))return false;
    double a=1/sqrt(nu),x=mid(dot3(U0,V0))/nu;
    double vn=mid(length_sq(subv(V0,scalev(x,U0))));if(!(vn>0))return false;
    double b=1/sqrt(vn);
    auto basis=[&](const array<V,5>&w){
        array<V,5> z;
        z[0]=scalev(a,w[0]);z[1]=scalev(b,subv(w[1],scalev(x,w[0])));
        z[2]=scalev(I(a)*I(a),w[2]);
        z[3]=scalev(I(a)*I(b),subv(w[3],scalev(x,w[2])));
        z[4]=scalev(I(b)*I(b),addv(subv(w[4],scalev(2*I(x),w[3])),scalev(I(x)*I(x),w[2])));
        return z;
    };
    auto bw=basis(W);V u=midvec(bw[0]),v=midvec(bw[1]),nraw=cross3(u,v);
    I ls=length_sq(nraw);if(!(ls.l>0))return false;I len=root(ls);
    V n0=scalev(I(1)/len,nraw);
    V raw=cross3(bw[0],bw[1]);
    I proj=dot3(n0,raw);if(proj.l<=0)return false;
    I sine=norm_upper(cross3(n0,raw))/I(proj.l);
    if(!(sine.h<.8))return false;
    I cc=sq(sine)/(1+root(1-sq(sine)));
    double gu[3],gv[3];I err[3];V h[3];
    for(int k=0;k<3;k++){
        gu[k]=mid(dot3(u,midvec(bw[k+2])));gv[k]=mid(dot3(v,midvec(bw[k+2])));
        h[k]=subv(subv(bw[k+2],scalev(gu[k],bw[0])),scalev(gv[k],bw[1]));
        err[k]=r*(sine*norm_upper(cross3(n0,h[k]))+cc*I(mag(dot3(n0,h[k]))));
    }
    I gu0=dot3(u,u),gv0=dot3(v,v),guv=dot3(u,v);
    for(int e=0;e<2;e++)for(int i=0;i<6;i++)for(int j=0;j<6;j++){
        auto z=basis(p.z[e][i][j]);I bb[3];
        for(int k=0;k<3;k++)
            bb[k]=dot3(n0,subv(subv(z[k+2],scalev(gu[k],z[0])),scalev(gv[k],z[1])));
        I g0=2*dot3(u,z[0])-gu0,g2=2*dot3(v,z[1])-gv0;
        I g1=dot3(u,z[1])+dot3(v,z[0])-guv;
        for(int s:{-1,1}){
            I a=g0+s*r*bb[0]-I(err[0].h),c=g2+s*r*bb[2]-I(err[2].h);
            I cross=g1+s*r*bb[1]+I(-err[1].h,err[1].h);
            if(a.l<=0||c.l<=0||(a*c-sq(cross)).l<=0)return false;
        }
    }return true;
}
ofstream frem;
void stablechase(const Net&p,int dep[3],int phase,int tile,int level,long long addr,int &fuel){
    fuel++;fvisit++;array<V,5> w=p.z[0][0][0];
    double span[3]={0,0,0};
    for(int e=0;e<2;e++)for(int i=0;i<6;i++)for(int j=0;j<6;j++)for(int k=0;k<5;k++){
        auto &v=p.z[e][i][j][k];cover(w[k],v);
        for(int l=0;l<3;l++){
            double s=k<2?1.:12.;
            if(i==0)span[0]=max(span[0],s*abs(mid(v[l])-mid(p.z[e][5][j][k][l])));
            if(j==0)span[1]=max(span[1],s*abs(mid(v[l])-mid(p.z[e][i][5][k][l])));
            if(e==0)span[2]=max(span[2],s*abs(mid(v[l])-mid(p.z[1][i][j][k][l])));
        }
    }
    if(positive(w)){fastpass++;return;}
    if(affine_positive(p,w)){affpass++;return;}
    if(level>=16||fuel>=3500){fleft++;frem<<phase<<" "<<tile<<" "<<level<<" "<<addr<<"\n";return;}
    int d=int(max_element(span,span+3)-span);
    if(dep[d]>=8){for(int z=0;z<3;z++)if(dep[z]<dep[d])d=z;}
    Net lo,hi;bisect(p,lo,hi,d);dep[d]++;
    stablechase(lo,dep,phase,tile,level+1,addr*8+2*d,fuel);
    stablechase(hi,dep,phase,tile,level+1,addr*8+2*d+1,fuel);dep[d]--;
}
'''
MAIN=r'''
int main(int argc,char**argv){
    setup();is_chart=false;long long dn=stoll(argv[1]),dd=stoll(argv[2]);
    ifstream choose("chosen-full-step-slabs.txt");ofstream stat("world/continuous-new-full-step-slab-counts.txt");
    frem.open("world/remaining-full-step-focal.txt");unresolved.open("world/remaining-full-step-doubly-normal.txt");
    int t;long long scaleq;
    while(choose>>t>>scaleq){
        r=I(double(dn))*I(4294967296.)/(I(double(dd))*I(10)*I(double(scaleq)));
        radius_upper=r.h;path_limit=(PI*r).l;
        early=loadphase(t);late=loadphase(t+1);
        fastpass=affpass=fvisit=fleft=0;min_det=1e100;
        for(int i=0;i<n*m;i++){
            auto q=net(early[i],late[i]);int d[3]={0,0,0},fuel=0;stablechase(q,d,t,i,0,0,fuel);
        }
        cout<<"true dynamic harmonic full-step focal "<<t<<" "<<fvisit<<" "<<fastpass<<" "<<affpass<<" "<<fleft<<endl;
        hier.clear();tiles.resize(n*m);visit=big=disjoint=station=near=finevis=openpairs=bypath=0;fill_n(deep,5,0);
        for(int i=0;i<n*m;i++)tiles[i]=spatial(early[i],late[i]);
        spline_path_bounds::table(early,late);window_table();hierarchy(0,0,n,m);search_pair(0,0,t);
        stat<<t<<" "<<scaleq<<" "<<fvisit<<" "<<fastpass<<" "<<affpass<<" "<<fleft<<" "<<visit<<" "<<disjoint<<" "<<station<<" "<<near<<" "<<bypath<<" "<<finevis<<" "<<openpairs<<"\n";stat.flush();
        cout<<"true dynamic harmonic full-step two feet "<<t<<" "<<visit<<" "<<disjoint<<" "<<station<<" "<<near<<" "<<bypath<<" "<<finevis<<" "<<openpairs<<endl;
    }
}
'''
def scale_lower(a,b,tp,cp):
    # A convex time interpolation cannot dip below either endpoint
    # control in any of the scale segments meeting the physical time slab.
    l=max(0,np.searchsorted(tp,a,side='right')-1);h=min(len(tp)-1,np.searchsorted(tp,b,side='left'))
    k=min(cp[l:h+1]);sq=Fraction(isqrt(int(k)*2**32),2**32)
    bump=1+Fraction(3,128)*min(1,64*Fraction(float(a)))
    return int((sq*bump)*2**32)
def new_controls():
    p=Path('previous')
    f=np.load(p/'all_pair_compatible_physical_torus_and_one_material_translation_path_with_positive_density.npz')
    c=np.load(p/'actual_world_scale_path_and_complete_shared_positive_torus_tensor.npz')
    a=np.load(p/'full_direct_harmonic_world_simplex_with_same_certified_initial_surface_and_common_positive_tensor.npz')
    if int(a['steps'][-1])!=256:raise ValueError('unrecognized physical stage')
    K=f['world']+a['world_increment']
    if np.any(K[0]!=f['world'][0]) or c['squared_scale'][0]!=2**32:raise ValueError('initial carrier changed')
    n,d=direct_diameter(K[0])
    if [n,d]!=f['D'].tolist():raise ValueError('diameter mismatch')
    return f,c,a,K,n,d
def priority(f,a,K):
    ts=f['time'];t=a['checks'];v=a['prices'][-1,:,2:4].max(axis=1)
    ids=[0,len(ts)-2]
    for lo,hi in ((0.,.25),(.25,.5),(.5,.75),(.75,1.)):
        q=np.flatnonzero((t>lo+.005)&(t<hi))
        ii=q[np.argmax(v[q])];ids.append(np.clip(np.searchsorted(ts,t[ii],side='right')-1,0,len(ts)-2))
    delta=np.empty(len(ts)-1)
    for j in range(len(delta)):
        d=K[j+1]-K[j]
        delta[j]=max(abs(np.roll(d,-1,axis=i)-2*d+np.roll(d,1,axis=i)).max() for i in (0,1))
    ids.append(np.argmax(delta))
    return np.unique(ids)
def run(windows=None):
    o=Path('world');o.mkdir(exist_ok=True)
    f,c,a,K,n,d=new_controls();ts=f['time']
    pick=priority(f,a,K) if windows is None else np.array(windows,dtype=int)
    if len(pick)==0 or min(pick)<0 or max(pick)>=len(ts)-1:raise ValueError('invalid requested slab')
    (o/'world-time-spline-sites.bin').write_bytes((K.astype('<f8')/DEN).tobytes())
    lower=[scale_lower(ts[j],ts[j+1],c['scale_time'],c['squared_scale']) for j in pick]
    Path('chosen-full-step-slabs.txt').write_text(''.join(f'{j} {k}\n' for j,k in zip(pick,lower)))
    src=''.join(strings())+NET+MAIN
    Path('dynamic_harmonic.cpp').write_text(src)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','dynamic_harmonic.cpp','-o','dynamic_harmonic'],check=True)
    try:
        subprocess.run(['./dynamic_harmonic',str(n),str(d)],check=True)
    finally:
        (o/'world-time-spline-sites.bin').unlink(missing_ok=True)
    rows=np.loadtxt(o/'continuous-new-full-step-slab-counts.txt',dtype=np.int64,ndmin=2)
    if not np.array_equal(rows[:,0],pick):raise ArithmeticError('actual slab receipt mismatch')
    report(o,'directed_full_step_dynamic_slabs_of_the_harmonic_material_torus.json',
           dict(total_intervals=len(ts)-1,windows=pick.tolist(),directed_scale_numerators=lower,
                counts=rows.sum(0).tolist(),remaining_focal=int(rows[:,5].sum()),remaining_pairs=int(rows[:,-1].sum())))
if __name__=='__main__':run()
