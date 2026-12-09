#define main old_complete_ellipse_driver
#include "r940_enclose_the_entire_nonconvex_elliptic_annulus_on_actual_spline_and_angle_cells.cpp"
#undef main
int main(int argc,char**argv){
 int n=atoi(argv[1]),modes=atoi(argv[2]);ofstream out(argv[3],ios::binary);init_angle();
 auto emit=[&](I v){out.write((char*)&v.l,8);out.write((char*)&v.h,8);};
 for(int j=0;j<4;j++)for(int i=0;i<n;i++){
  double lo=i/double(n),hi=(i+1)/double(n);double mid=(lo+hi)*.5;
  I phi=HALF*mid;I x=omega_endpoint(mid);I ul=omega_endpoint(lo),uh=omega_endpoint(hi);
  I du(0,max((x-ul).h,(uh-x).h));I u,ph;
  if(j==0){u=x;ph=phi;}else if(j==1){u=PI-x;ph=PI-phi;}
  else if(j==2){u=PI+x;ph=PI+phi;}else{u=2*PI-x;ph=2*PI-phi;}
  auto s=tr(ph);I v=root(sq(ax*s.first)+sq(bz*s.second));
  emit(du);emit(-ax*s.first/v);emit(bz*s.second/v);
  for(int k=0;k<modes;k++){auto q=tr(u*k);emit(q.second);emit(-q.first);}
 }
}
