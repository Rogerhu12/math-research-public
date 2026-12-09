// Reuse the identical directed kernel, exact binary field description and prior paid leaves.
#define main full_elliptic_interval_driver
#include "r940_enclose_the_entire_nonconvex_elliptic_annulus_on_actual_spline_and_angle_cells.cpp"
#undef main
int main(int argc,char**argv){
 if(argc!=7)return 2;
 ifstream f(argv[1]);vector<I>v(11);for(auto&p:base){for(I&a:v)a=readi(f);p=Poly(v);}
 for(I&a:add)a=readi(f);for(I&a:A)a=readi(f);for(auto&a:endb)for(auto&b:a)for(double&z:b)f>>z;
 int n;f>>n;spans.resize(n);for(auto&s:spans){f>>s.lo>>s.hi;for(auto&p:s.spl){vector<I>b(4);for(auto&x:b)x=readi(f);p=Poly(b);}}
 if(!f)return 3;
 init_angle();ifstream pending(argv[2]);openboxes.open(argv[3]);openboxes<<setprecision(17);
 int group=atoi(argv[4]),groups=atoi(argv[5]),i=0,j,dep;double l,h,b,e;long long budget=atoll(argv[6]);
 int owned=0;while(pending>>j>>l>>h>>b>>e>>dep){
  if((i++%groups)!=group)continue;owned++;solve(j,l,h,b,e,dep,budget);
 }
 cout<<setprecision(17)<<"ACTUAL_ELLLIPTIC_REMAINING_COVER "<<group<<" "<<i<<" "<<owned<<" "<<visits<<" "<<paid<<" "<<remain<<" "<<minf<<" "<<mind<<" "<<mins<<endl;
 if(i!=196||owned==0)return 4;
}
