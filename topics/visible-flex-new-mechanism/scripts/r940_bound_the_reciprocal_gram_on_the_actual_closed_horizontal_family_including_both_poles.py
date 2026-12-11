"""Tighten the all-time checks to both relative eigenvalues of the metric on the physical disk."""
import r940_prove_the_full_normal_tube_and_material_invertibility_of_a_closed_moving_oval_by_bernstein_boxes as box

profiles=r'''
bool witness=false;
double upper=0;
I ratio_at(I Y){
 // B(1-Y)/Y evaluated over every intersected profile span.
 I v=1-Y;
 double lo=inf,hi=-inf;
 for(int i=0;i<17;i++){
  I a=bracket(kn[i]/1000.),b=bracket(kn[i+1]/1000.);
  if(v.b<a.a || b.b<v.a)continue;
  I u=(v-a)/(b-a);
  u.a=max(0.,u.a);u.b=min(1.,u.b);
  if(u.a>u.b)continue;
  double w[6];copy(prof[i],prof[i]+6,w);
  double z=(u.a+u.b)*.5,d=0.;
  for(int j=1;j<6;j++)d=max(d,abs(w[j]-w[j-1]));
  for(int j=1;j<6;j++)for(int k=0;k<6-j;k++)w[k]=w[k]*(1-z)+w[k+1]*z;
  I p=I(w[0])+I(-1.e-7,1.e-7)+I(-1.,1.)*(bracket(5*d)+I(0.,1.e-7))*I(norm(u-z));
  if(i<16){
    I q=1-(a+(b-a)*u);q.a=max(q.a,Y.a);q.b=min(q.b,Y.b);
    assert(q.a>0 && q.a<=q.b);p=p/q;
  }
  lo=min(lo,p.a);hi=max(hi,p.b);
 }
 assert(lo<inf && lo<=hi);
 return {lo,hi};
}
'''
test=r''' I vy=value(12),Y=pole?y*vy:vy;
 I Bbar=ratio_at(Y),B=Bbar*Y;
 I p=L*va/rho,q=(L*vu-hua*p)/w;
 I r=Bbar*vy*ta/rho,j=(B*tu-hua*r)/w;
 I G=sq(p)+sq(r),E=sq(q)+sq(j),F12=p*q+r*j;
 I lo=1/(1+bracket(upper)),hi=1/(1-bracket(upper));
 if(witness){
  I mid=(G+E)*.5,dif=root(sq((G-E)*.5)+sq(F12));
  I a=mid-dif,b=mid+dif;
  assert(a.a>0 && b.a>0);
  I e1=1/a-1,e2=1-1/b;
  cout<<setprecision(17)<<"POINT_WITNESS {\"lo\":"<<max(e1.a,e2.a)<<",\"hi\":"<<max(e1.b,e2.b)<<"}"<<endl;
  assert(max(e1.a,e2.a)>up(.042));return 0;
 }
 if(!(G.a>lo.b && hi.a>G.b))return 7;
 if(!(((G-lo)*(E-lo)-sq(F12)).a>0 && ((hi-G)*(hi-E)-sq(F12)).a>0))return 8;
'''
witness=r''' upper=.06;
 seg=5;
 witness=true;
 auto l=make_unique<Box>(),r=make_unique<Box>();
 Box a=box[seg];I u(kn[seg]/1000.,kn[seg+1]/1000.),x(-1.,1.);
 for(int i=0;i<20;i++){
  split(a,*l,*r,false);double h=.5*(u.a+u.b);
  if(0.191128<h){u.b=h;a=*l;}else{u.a=h;a=*r;}
  split(a,*l,*r,true);h=.5*(x.a+x.b);
  if(0.768401110856859<h){x.b=h;a=*l;}else{x.a=h;a=*r;}
 }
 assert(test(a,u,x,I(0),40)==0);witness=false;
'''

def extend():
    cpp=box.CPP.replace('int test(',profiles+'\nint test(')
    cpp=cpp.replace(' double rad=0;',test+'\n double rad=0;')
    cpp=cpp.replace('for(seg=0;',witness+'\n for(seg=0;')
    cpp=cpp.replace('=="tube"','=="six"')
    cpp=cpp.replace('auto l=make_unique<Box>(),r=make_unique<Box>();split(b,',"""
 if(depth>=10 && x.b-x.a>1.e-7 && depth%3!=1 &&
   (x.a<-.99999||x.b>.99999) && (x.b-x.a)>(u.b-u.a)*(u.b-u.a)*8)dir=true;
 auto l=make_unique<Box>(),r=make_unique<Box>();split(b,""")
    cpp=cpp.replace(' if(depth>=7&&(depth-7)%6==0){',"""
 double scores[3]={0,0,0};
 if(depth>=7){
  for(int k:{1,4,5,7,10,11,12,13,14,15,16}){
   double weights=1.;
   if(k>=6 && k<12)weights=exp(-18*.5*(u.a+u.b));
   double va=0,da=0,db=0,dt=0;
   for(int i=0;i<M;i++)for(int j=0;j<N;j++){
    double p=b.a[k][0][i][j]*(1-.5*(t.a+t.b))+b.a[k][1][i][j]*.5*(t.a+t.b);
    va=max(va,abs(p));
    dt=max(dt,abs(b.a[k][1][i][j]-b.a[k][0][i][j])*(t.b-t.a));
    if(i<M-1){
     double q=b.a[k][0][i+1][j]*(1-.5*(t.a+t.b))+b.a[k][1][i+1][j]*.5*(t.a+t.b);
     da=max(da,5*abs(q-p));
    }
    if(j<N-1){
     double q=b.a[k][0][i][j+1]*(1-.5*(t.a+t.b))+b.a[k][1][i][j+1]*.5*(t.a+t.b);
     db=max(db,11*abs(q-p));
    }
   }
   double fac=weights/max(.06,va*weights);
   scores[0]+=fac*da;scores[1]+=fac*db;scores[2]+=fac*dt;
   if(k>=6&&k<12)scores[0]+=fac*va*18*(u.b-u.a);
  }
  scores[0]+=6*(u.b-u.a);
  scores[1]+=abs(sqrt(max(0.,1-x.a*x.a))-sqrt(max(0.,1-x.b*x.b)));
 }
 if(depth>=7 && scores[2]>max(scores[0],scores[1])){
""")
    cpp=cpp.replace(' auto l=make_unique<Box>(),r=make_unique<Box>();split(b,',"""
 if(depth>=7)dir=scores[1]>scores[0];
 auto l=make_unique<Box>(),r=make_unique<Box>();split(b,""")
    box.CPP=cpp

if __name__=="__main__":
    extend()
    box.main()
