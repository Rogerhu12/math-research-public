"""Close exactly the old unresolved blend-two-tree addresses at the newly proved physical diameter."""
from pathlib import Path
import subprocess
import numpy as np
from flint import arb,ctx
from whole_24_physical_world_geometry import actual
from restricted_area_focal_replay import PART
from reprice_specific_failed_trial_contacts_and_area import ab
from certify_dynamic_full_step import strings,NET
from certify_complete_areas_and_material_motion import convolution,values,gauss10,ai,cross,isum,sum_axis,sqrtbox,moments
from direct_positive_harmonic_torus import DEN,SH
from forward_bounds import I
from constant_area_parallel_repair import report
import json
EXTRA=r'''
struct Both{int od,ld;long long oa,la;int depth()const{return od+ld;}
 int code(int l)const{return l<od?int((oa>>(3*(od-l-1)))&7):int((la>>(3*(ld-(l-od)-1)))&7);}};
long long vis=0,direct_done=0,new_done=0,new_left=0;int tile0;
I num,den,area_linear_factor,area_quadratic_factor;long long bins0[128];ofstream output;
void use_radius(double a,double b){
    int l=max(0,min(127,int(floor(a*128)))),h=max(l,min(127,int(ceil(b*128))-1));
    long long lo=bins0[l];for(int i=l+1;i<=h;i++)lo=min(lo,bins0[i]);
    I u(b);I corr=root(I(1)/(I(1)+u*area_linear_factor+sq(u)*area_quadratic_factor));
    I previous=I(double(lo))/I(4294967296.);
    r=num/(den*I(10)*I(max(previous.l,corr.l)));radius_upper=r.h;
}
bool check(const Net&p,double a,double b,int &axis){
    vis++;use_radius(a,b);array<V,5>w=p.z[0][0][0];double span[3]{};
    for(int e=0;e<2;e++)for(int i=0;i<=5;i++)for(int j=0;j<=5;j++)for(int k=0;k<5;k++){
        auto v=p.z[e][i][j][k];cover(w[k],v);
        for(int l=0;l<3;l++){double m=k<2?1.:12.;
          if(i==0)span[0]=max(span[0],m*abs(mid(v[l])-mid(p.z[e][5][j][k][l])));
          if(j==0)span[1]=max(span[1],m*abs(mid(v[l])-mid(p.z[e][i][5][k][l])));
          if(e==0)span[2]=max(span[2],m*abs(mid(v[l])-mid(p.z[1][i][j][k][l])));
        }
    }axis=int(max_element(span,span+3)-span);return positive(w)||affine_positive(p,w);
}
void refine(const Net&p,double a,double b,const Both&z,int d,long long address){
    int ax;if(check(p,a,b,ax)){new_done++;return;}
    if(d>=13||vis>1600000){new_left++;output<<tile0<<" "<<z.od<<" "<<z.oa<<" "<<z.ld<<" "<<z.la<<" "<<d<<" "<<address<<"\n";return;}
    Net x,y;bisect(p,x,y,ax);double m=.5*(a+b);
    refine(x,a,ax==2?m:b,z,d+1,address*8+2*ax);refine(y,ax==2?m:a,b,z,d+1,address*8+2*ax+1);
}
void follow(const Net&p,double a,double b,const vector<Both>&z,int level){
    int ax;if(check(p,a,b,ax)){direct_done+=z.size();return;}
    vector<Both> group[6];
    for(auto &v:z){
        if(v.depth()==level){if(z.size()!=1)throw runtime_error("overlapping inputs");refine(p,a,b,v,0,0);return;}
        int c=v.code(level);if(c<0||c>=6)throw runtime_error("invalid code");group[c].push_back(v);
    }
    int used=0;for(int d=0;d<3;d++)if(group[2*d].size()||group[2*d+1].size()){
        used++;Net l,h;bisect(p,l,h,d);double m=.5*(a+b);
        if(group[2*d].size())follow(l,a,d==2?m:b,group[2*d],level+1);
        if(group[2*d+1].size())follow(h,d==2?m:a,b,group[2*d+1],level+1);
    }if(used!=1)throw runtime_error("inconsistent tree partition");
}
int main(int argc,char**argv){
    setup();is_chart=false;num=I(double(stoll(argv[1])));den=I(double(stoll(argv[2])));
    ifstream f("phase-zero-correlation.txt");double x,y;f>>x>>y;area_linear_factor=I(x);area_quadratic_factor=I(y);
    for(auto &v:bins0){f>>v;if(v<=0)throw runtime_error("missing blend scale");}
    ifstream g("previous/remaining-blend-refined-focal-addresses.txt");map<int,vector<Both>> grouped;Both z;int t,i;long long ct=0;
    while(g>>t>>i>>z.od>>z.oa>>z.ld>>z.la){if(t||z.od>16||z.ld>17||i<0||i>=n*m)throw runtime_error("different retained shape");
      grouped[i].push_back(z);ct++;}
    if(ct!=408732)throw runtime_error("input count");
    early=loadphase(0);late=loadphase(1);output.open("world/remaining-focal-at-the-actual-diameter.txt");
    for(auto &u:grouped){tile0=u.first;follow(net(early[tile0],late[tile0]),0.,1.,u.second,0);}
    ofstream s("world/counts-at-the-actual-physical-diameter.txt");s<<ct<<" "<<vis<<" "<<direct_done<<" "<<new_done<<" "<<new_left<<endl;
    cout<<"remaining true physical cells at their actual diameter "<<ct<<" "<<vis<<" "<<direct_done<<" "<<new_done<<" "<<new_left<<endl;
}
'''
def ratio_bound(P,D,A):
    Q=I(P/DEN);V=I(D/DEN);g=gauss10();total=[I(np.zeros(SH)),I(np.zeros(SH))]
    for u,wu in g:
        line=[]
        for field in (Q,V):
            line.extend(convolution(field,0,values(u,SH[0],j)) for j in (0,1))
        for v,wv in g:
            T=[]
            for j in (0,2):
                T.extend([convolution(line[j+1],1,values(v,SH[1],0)),convolution(line[j],1,values(v,SH[1],1))])
            C1=cross(T[2],T[1])+cross(T[0],T[3]);C2=cross(T[2],T[3])
            for i,C in enumerate((C1,C2)):total[i]+=ai(wu*wv)*isum(C[...,l].sq() for l in range(3))
    ans=[]
    for v in total:
        s=sqrtbox(sum_axis(sum_axis(v,0),0)/int(np.prod(SH)))
        ans.append(float(np.nextafter(float((arb(float(s.h))/A).upper()),np.inf)))
    return ans
def main():
    ctx.prec=181;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    f,K0,K,_=actual(lambda n:np.load(p/n));S=np.load(p/'complete_area_scales_of_the_24_of_256_full_cartesian_torus_in_raw_initial_units.npz')
    d=json.loads((p/'actual_spline_initial_diameter_and_curvature_at_the_persistent_cell_centers_of_the_full_physical_step.json').read_text())
    num,den=d['new_cap']
    if [num,den]!=[42716328,16777216] or d['strict_failure']:raise ArithmeticError('different sharp physical diameter or actual forbidden point')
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
    report(o,'true_initial_diameter_and_complete_focal_remainder_with_correlated_time_zero_area.json',
           dict(raw_D=[num,den],area_initial=list(map(str,A)),J_over_A=[area_linear_factor,area_quadratic_factor],counts=cnt))
if __name__=='__main__':main()
