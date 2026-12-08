"""Test the complete physical initial metric used by the unsmoothed density solver against its intrinsic curvature budget."""
from pathlib import Path
import subprocess
import spline
BODY=r'''
double lk=1e300,hk=-1e300;long long good=0,bad=0,attempts=0,nb=0;int top_level=0;
void branch(const P&p,int i,int level,int u,int v,long long addr,ofstream&out){
    attempts++;auto q=jets(p);auto raw=cross3(q[0],q[1]);I a=length_sq(raw);I K;
    bool gauss=false; if(a.l>0){
        I m=dot3(raw,q[2]),n=dot3(raw,q[3]),l=dot3(raw,q[4]);
        K=(m*l-sq(n))/sq(a);I rho2=sq(r);I z=K*rho2;
        gauss=z.l>-.99&&z.h<.99;
        if(gauss && positive(q)){lk=min(lk,K.l);hk=max(hk,K.h);good++;top_level=max(top_level,level);return;}
    }
    if(level>=21){out<<i<<" "<<level<<" "<<addr<<" "<<gauss<<" "<<K.l<<" "<<K.h<<"\n";bad++;return;}
    int dim=u<=v?0:1;P lo,hi;divideP(p,lo,hi,dim);
    branch(lo,i,level+1,u+(dim==0),v+(dim==1),2*addr,out);branch(hi,i,level+1,u+(dim==0),v+(dim==1),2*addr+1,out);
}
int main(){
 setup();r=I(266501)/1000000;auto X=loadphase(0);
 ofstream out("world/outstanding-initial-intrinsic-and-focal-patches.txt");for(int i=0;i<n*m;i++)branch(X[i],i,0,0,0,0,out);
 ofstream sum("world/initial-intrinsic-focal-quartic-certificate.txt");sum<<setprecision(17)<<n*m<<" "<<attempts<<" "<<good<<" "<<bad<<" "<<lk<<" "<<hk<<" "<<top_level<<"\n";
 cout<<setprecision(17)<<"actual entire initial quartic material curvature "<<n*m<<" "<<attempts<<" "<<good<<" "<<bad<<" "<<lk<<" "<<hk<<" depth "<<top_level<<endl;
}
'''
def main():
    Path('world').mkdir(exist_ok=True)
    c=spline.CPP.replace('constexpr int n=81,m=73','constexpr int n=81,m=89').replace('world/world-time-spline-sites.bin','previous/canonical-period-world-knots.bin')
    c=c[:c.index('int main(int argc,char**argv){')]
    Path('initial_gauss.cpp').write_text(c+BODY);subprocess.run(['g++','-std=c++17','-O3','-ffp-contract=off','-fno-fast-math','initial_gauss.cpp','-o','initial_gauss'],check=True)
    subprocess.run(['./initial_gauss'],check=True)
if __name__=='__main__':main()
