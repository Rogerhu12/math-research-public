"""Write one of the two full R1677 experiments as a C++ translation unit."""
from pathlib import Path
import sys

case = int(sys.argv[1])
if case not in (1, 2):
    raise SystemExit("choose 1 or 2")
source = Path(__file__).with_name("r1674-continue.cpp").read_text().splitlines(keepends=True)
if case == 1:
    source[338:339] = r''' for(int n:{672,1344,2688}){try{Run r(n);r.run(); int j=3*r.M/4;cout<<"marker "<<n<<" "<<r.ring[j].v<<" "<<-r.point(j,r.U/2).P.z<<" "<<r.point(j,r.U/2).N.z<<" "<<r.ring[j].r<<" "<<r.ring[j].p<<endl;}catch(exception&e){cout<<"failed "<<e.what()<<endl;}}
'''.splitlines(keepends=True)
    source[330:331] = r'''     if(z<c || toss()<exp((c-z)/(.018*cool*95./n))){p=w;c=z;if(c<best){best=c;keep=p;}}
'''.splitlines(keepends=True)
    source[326:329] = r'''     int j=int(toss()*(15+int(12*e))),span=1+int(toss()*3.3);
     double amp=(toss()-.5)*(.64*cool+.014)*sqrt(95./n);
     H w=p;
     if(j<13)for(int t=j;t<min(13,j+span);t++)w[t]=clamp(p[t]+amp,1.9,17.);
     else if(j==13)w[j]=clamp(p[j]+amp*.11,1.85,2.46);
     else for(int t=j;t<min(23,j+span);t++)w[t]=clamp(p[t]+amp*.55,.75,3.99);
'''.splitlines(keepends=True)
    source[322:323] = r''' for(auto [n,k,e]:vector<tuple<int,int,double>>{{88,6500,.24},{128,4200,.27},{176,2200,.33},{216,1800,.39}}){
'''.splitlines(keepends=True)
    source[319:321] = r''' H p;for(int j=0;j<13;j++)p[j]=par[j];p[13]=Amax;
 for(int j=0;j<9;j++)p[j+14]=post[j+1];p[14]=3.53;p[15]=3.46;p[16]=3.41;
 mt19937_64 gen(711877913);
'''.splitlines(keepends=True)
    source[313:315] = r'''   int c=3*r.M/4;
   double z=r.maxprincipal+.92*pow(r.lp/(r.M*r.U),.25)+27*max(0.,.001-r.wall);
   z+=42*max(0.,.251+r.point(c,r.U/2).P.z)+16*max(0.,r.ring[c].v-.4015)+3*max(0.,1.02-r.ring.back().p);
   if(!isfinite(z)||r.minjac<.01)return 300;
   if(report)cout<<"marker "<<n<<" "<<r.ring[c].v<<" "<<-r.point(c,r.U/2).P.z<<" "<<r.point(c,r.U/2).N.z<<" "<<r.ring[c].r<<" "<<r.ring[c].p<<endl;
'''.splitlines(keepends=True)
    source[307:309] = r'''using H=array<double,23>;
void setup(H p){
 for(int j=0;j<13;j++)par[j]=p[j];Amax=p[13];
 for(int j=0;j<9;j++)post[1+j]=p[j+14];
}
'''.splitlines(keepends=True)
if case == 2:
    source[338:339] = r''' for(int n:{672,1344,2688}){try{Run r(n);r.run();obj(r,true);}catch(exception&e){cout<<"failed "<<e.what()<<endl;}}
'''.splitlines(keepends=True)
    source[330:331] = r'''     if(z<c || toss()<exp((c-z)/(.015*cool*95./n))){p=w;c=z;if(c<best){best=c;keep=p;}}
'''.splitlines(keepends=True)
    source[326:329] = r'''     int j=toss()<.46?23+int(7*toss()):int(toss()*(15+int(12*e))),span=1+int(toss()*3.3);
     double amp=(toss()-.5)*(.32*cool+.02)*sqrt(95./n);
     H w=p;
     if(j<13)for(int t=j;t<min(13,j+span);t++)w[t]=clamp(p[t]+amp,1.9,17.);
     else if(j==13)w[j]=clamp(p[j]+amp*.08,1.85,2.46);
     else if(j<23)for(int t=j;t<min(23,j+span);t++)w[t]=clamp(p[t]+amp*.43,.75,3.99);
     else for(int t=j;t<min(30,j+span);t++)w[t]=clamp(p[t]+amp*.22,-.55,.55);
'''.splitlines(keepends=True)
    source[322:323] = r''' extra=.20;eval(p,720,true);
 p[23]=.04;p[24]=.052;p[25]=.061;p[26]=.098;p[27]=.033;
 eval(p,480,true);eval(p,960,true);
 for(auto [n,k,e]:vector<tuple<int,int,double>>{{88,6900,.16},{112,4200,.21},{160,2100,.24},{216,1100,.26}}){
'''.splitlines(keepends=True)
    source[319:321] = r''' H p{3.8960091150541722,3.938899461316943,3.7292148465200428,3.9484764010407964,4.5198525997108288,5.2830002514183301,6.0602700066674533,6.9171652005034696,7.8614342957649663,8.8761844320669212,9.9781438705205829,11.594093883462108,12.27238691560769,2.2019528293701791,3.5123660600152009,3.5481524056205389,3.474801561235799,3.4072305178144751,3.1781206217252831,2.1001776681166815,2.168049041732226,2.1142425884500224,2.23};
 mt19937_64 gen(16237231);
'''.splitlines(keepends=True)
    source[313:315] = r'''   double z=obj(r,report);
   if(!isfinite(z)||r.minjac<.01)return 300;
'''.splitlines(keepends=True)
    source[307:309] = r'''using H=array<double,30>;
void setup(H p){
 for(int j=0;j<13;j++)par[j]=p[j];Amax=p[13];
 for(int j=0;j<9;j++)post[1+j]=p[j+14];
 for(int j=1;j<=7;j++)tilt[j]=p[j+22];
}
double obj(Run &r,bool report){
   int c=3*r.M/4;
   auto A=r.point(c,0),B=r.point(c,r.U),F=r.point(c,r.U/2);
   double a=hypot(A.P.x,A.P.y),b=hypot(B.P.x,B.P.y),stroke=hypot(a-b,A.P.z-B.P.z),q=F.E.z;
   double z=2.2*max(0.,r.maxprincipal-3.966)+.28*pow(r.lp/(r.M*r.U),.25)+22*max(0.,.001-r.wall);
   z+=60*max(0.,.5013-stroke)+6*max(0.,r.ring[c].v-.423)+2*max(0.,1.035-r.ring.back().p);
   double target=F.P.x+.239*(1+F.E.x)-abs(F.P.y+.239*F.E.y);
   z+=5.5*(.595-target)-.65*abs(q)-.9*abs(a-b);
   if(report)cout<<setprecision(13)<<"marker "<<r.N<<" "<<r.ring[c].v<<" "<<a<<" "<<b<<" "<<A.P.z<<" "<<B.P.z<<" "<<stroke<<" "<<F.P.x<<" "<<F.P.y<<" "<<F.P.z<<" "<<F.E.x<<" "<<F.E.y<<" "<<F.E.z<<" "<<target<<endl;
   return z;
}
'''.splitlines(keepends=True)
    source[275:276] = r'''   for(int k=0;k<4;k++)rest.push_back({act(F.P,k),act(F.N,k),i==M?act(F.E,k):V{},i,j,k});
'''.splitlines(keepends=True)
    source[265:267] = r'''   if(k&1)swap(a.x,a.y);
   if(k>=2){a.x=-a.x;a.y=-a.y;}
'''.splitlines(keepends=True)
    source[254:255] = r'''    cout<<"lip "<<N<<" "<<2*W*j/U-W;
'''.splitlines(keepends=True)
    source[233:234] = r'''       if(j==U/2)axgap=min(axgap,sqrt(2.)*(F.P.x-abs(F.P.y))-.501);
'''.splitlines(keepends=True)
    source[227:229] = r'''     maxpolar=max(maxpolar,abs(atan2(F.P.y,F.P.x)-u+W));
     if(j==U||j==0){int k=j==U?1:3;mt=max(mt,max({(F.P-act(F.P,k)).norm(),(F.E-act(F.E,k)).norm(),(F.N-act(F.N,k)).norm()}));}
'''.splitlines(keepends=True)
    source[214:214] = r'''     if(!j||j==U){b.m=0;if(r.X>=W){b.n=copysign(sqrt(abs(b.n*r.k*r.k/b.l)),b.n);b.l=-r.k*r.k/b.n;}}
'''.splitlines(keepends=True)
    source[203:204] = r'''    double u=2*W*j/U-W;V y{cos(u),sin(u),0};point(0,j)=Frame{y,y*(-1),{-sin(u),cos(u),0},{0,0,1}};
'''.splitlines(keepends=True)
    source[193:197] = []
    source[190:191] = r'''    v.push_back({W+X,1,0,1});v.push_back({W-X,-1,0,-1});
    v.push_back({0,-1,0,-1});v.push_back({2*W,1,0,1});
'''.splitlines(keepends=True)
    source[158:160] = r'''        if(pass&&!j)bx=edge(side==1?left:right,X);
        if(pass&&!i)bw=edge(side==1?left:right,X);
'''.splitlines(keepends=True)
    source[151:152] = r'''      double X=(pass?X0:eps)+s,u=base,C=1,P=pass?edge(side==1?left:right,X+.5*ds):side*steer(X+.5*ds);
'''.splitlines(keepends=True)
    source[147:148] = r'''    if(pass)for(int j=0;j<=N;j++) Q[j]=edge(side==1?left:right,X0+(j+.5)*h);
'''.splitlines(keepends=True)
    source[135:137] = r'''  for(int loop=0;loop<4;loop++){
    bool pass=loop>=2;side=(loop&1)?-1:1;
'''.splitlines(keepends=True)
    source[124:127] = r'''       if(u>W){u=2*W-u;m=-m;}
       if(side<0){u=-u;l=-l;n=-n;}
       u+=W;if(u<-.0001||u>2*W+.0001)throw runtime_error("sector spilling");
'''.splitlines(keepends=True)
sys.stdout.writelines(source)
