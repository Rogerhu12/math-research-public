"""Use covariant Bernstein variations on the 26 original initial patches with unresolved focal signs."""
from pathlib import Path
import subprocess
import numpy as np
import spline,finite_cov
BODY=r'''
long long visits2=0,done2=0,left2=0;double margin2=1e100;
ofstream no2;
void rec2(const Slab&s,int id,int depth,string addr){
 visits2++;auto d=nonlinear(s);if(d.pass){done2++;margin2=min(margin2,d.lower);return;}
 if(depth>=16){left2++;no2<<id<<" "<<addr<<"\n";return;}
 int dim=d.split==2?depth%2:d.split;Slab lo,hi;divideS(s,lo,hi,dim);
 rec2(lo,id,depth+1,addr+char(48+2*dim));rec2(hi,id,depth+1,addr+char(49+2*dim));
}
int main(){
 setup();r=I(266501)/1000000;auto X=loadphase(0);ifstream p("world/the-26-saved-focal-patch-ids.txt");int id,old=0;
 no2.open("world/remaining-correlated-initial-focal-tickets.txt");
 while(p>>id){rec2(Slab{{X[id],X[id]}},id,0,"s");old++;}
 if(old!=26)throw 84;cout<<setprecision(17)<<"correlated true initial focal remainder "<<old<<" "<<visits2<<" "<<done2<<" "<<left2<<" "<<margin2<<endl;
 ofstream out("world/actual-correlated-initial-focal-summary.txt");out<<setprecision(17)<<old<<" "<<visits2<<" "<<done2<<" "<<left2<<" "<<margin2<<"\n";
}
'''
def main():
 p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
 a=np.load(p/'complete-initial-gauss-and-pending-focal-address-groups.npz')['counts'];ids=np.flatnonzero(a);assert len(ids)==26
 np.savetxt(o/'the-26-saved-focal-patch-ids.txt',ids,fmt='%d')
 base=spline.CPP.replace('constexpr int n=81,m=73','constexpr int n=81,m=89').replace('world/world-time-spline-sites.bin','previous/canonical-period-world-knots.bin').replace('int main(int argc,char**argv){','int parent_main(int argc,char**argv){')
 c=finite_cov.SOURCE;c=c[:c.index('long long active_count')]
 Path('initial_cov.cpp').write_text(base+c+BODY);subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','initial_cov.cpp','-o','initial_cov'],check=True)
 subprocess.run(['./initial_cov'],check=True)
if __name__=='__main__':main()
