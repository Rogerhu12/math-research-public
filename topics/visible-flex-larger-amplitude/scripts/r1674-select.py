"""Print a chosen four-sector continuation as C++ on stdout.

1 and 2 change the characteristic controls. 3 extends past radial speed one.
"""
from pathlib import Path
import sys

case = int(sys.argv[1])
if case not in range(1,4):
    raise SystemExit("choose 1, 2 or 3")
source = Path(__file__).with_name("r1674-continue.cpp").read_text().splitlines(keepends=True)
if case == 1:
    source[338:339] = r''' for(int n:{672,1344,2688})Run(n).run();
'''.splitlines(keepends=True)
    source[333:334] = r'''   cout<<setprecision(17)<<"candidate "<<n<<" "<<best;
'''.splitlines(keepends=True)
    source[330:331] = r'''     if(z<c || toss()<exp((c-z)/(.026*cool*95./n))){p=w;c=z;if(c<best){best=c;keep=p;}}
'''.splitlines(keepends=True)
    source[326:329] = r'''     int j=toss()<.14?13:int(toss()*21),span=1+int(toss()*2.4);
     double amp=(toss()-.5)*(.65*cool+.032)*sqrt(95./n);
     H w=p;
     if(j==13) w[13]=clamp(p[13]+amp*.1,1.72,2.36);
     else if(j>13)for(int t=j;t<min(21,j+span);t++)w[t]=clamp(p[t]+amp*.24,-.48,.48);
     else for(int t=j;t<min(13,j+span);t++)w[t]=clamp(p[t]+amp,1.7,14.);
'''.splitlines(keepends=True)
    source[322:324] = r''' for(auto [n,k]:vector<pair<int,int>>{{84,3500},{124,2000},{180,900},{256,450}}){
   double c=eval(p,n),best=c;H keep=p;
'''.splitlines(keepends=True)
    source[319:321] = r''' H p{};for(int j=0;j<13;j++)p[j]=par[j];p[13]=Amax;
 eval(p,720,true);
 p[14]=.1;p[15]=.18;p[16]=.15;p[17]=.11;p[18]=.06;p[19]=.025;
 for(int n:{480,960})eval(p,n,true);
 mt19937_64 gen(13992179);
'''.splitlines(keepends=True)
    source[312:317] = r'''   Run r(n);r.quiet=!report;r.metric();r.fan();r.develop();auto &pt=r.point(r.M,r.mark);
   double Z=-pt.P.z,err=200*(.60-r.minaxis+2.1*max(0.,.25094-Z))+6*max(0.,r.maxprincipal-3.94)+.42*pow(r.lp/(r.M*r.U),.25)+2*max(0.,.01-r.minzero);
   if(!isfinite(err)||r.minjac<.05)return 100;
   return err;
 }catch(...){return 100;}
'''.splitlines(keepends=True)
    source[307:309] = r'''using H=array<double,21>;
void setup(H p){for(int i=0;i<13;i++)par[i]=p[i];Amax=p[13];for(int i=1;i<=7;i++)tilt[i]=p[13+i];}
'''.splitlines(keepends=True)
    source[250:251] = []
    source[229:237] = []
    source[182:183] = r'''       auto rate=[&](double x,double b){auto [a,g]=coef(x);double p=side*steer(x);return a*(p-b)+g*b*(1-p*b);};
'''.splitlines(keepends=True)
    source[172:174] = r'''          auto [a,g]=coef(X+ds*C/2+dt*(pass?B[j]:Q[j])/2+ds*dt*S/4);
          S=pass?a*(p*q-c*b):a*(p*b-c*q);
'''.splitlines(keepends=True)
    source[108:109] = r'''   return {tab[i].a*(1-t)+tab[i+1].a*t,tab[i].g*(1-t)+tab[i+1].g*t};
'''.splitlines(keepends=True)
    source[106:107] = r''' pair<double,double> coef(double X){
'''.splitlines(keepends=True)
    source[102:103] = r'''    tab[j].g=raw[i-1].g*(1-t)+raw[i].g*t;tab[j].a=raw[i-1].a*(1-t)+raw[i].a*t;
'''.splitlines(keepends=True)
    source[73:98] = []
    source[69:70] = r'''    w.a=-w.p*sqrt(B*w.r/w.nu);
'''.splitlines(keepends=True)
    source[67:68] = r'''    double f=double(i)/K,z=Amax*f*f*f;auto [B,Q]=rate(z);
'''.splitlines(keepends=True)
    source[62:64] = r'''  for(int i=1;i<=K;i++){
    double t=(i-.5)/K,a=Amax*t*t*t,da=3*Amax*t*t/K;
'''.splitlines(keepends=True)
    source[60:61] = r'''  int K=24*N;
'''.splitlines(keepends=True)
    source[47:48] = r''' int side=1,mark=0; double minaxis=5,mini=0,minzero=3,hermite=0;
'''.splitlines(keepends=True)
    source[29:31] = r'''struct Law{double X=0,v=0,r=1,p=-1,nu=0,k=0,a=0,g=0,b=0,sigma=0;};
'''.splitlines(keepends=True)
if case == 2:
    source[338:339] = r''' for(int n:{672,1344,2688,3456})Run(n).run();
'''.splitlines(keepends=True)
    source[333:334] = r'''   cout<<setprecision(17)<<"candidate "<<n<<" "<<best;
'''.splitlines(keepends=True)
    source[330:331] = r'''     if(z<c || toss()<exp((c-z)/(.018*cool*95./n))){p=w;c=z;if(c<best){best=c;keep=p;}}
'''.splitlines(keepends=True)
    source[326:329] = r'''     int j=toss()<.14?13:int(toss()*21),span=1+int(toss()*2.4);
     double amp=(toss()-.5)*(.35*cool+.023)*sqrt(95./n);
     H w=p;
     if(j==13) w[13]=clamp(p[13]+amp*.1,1.72,2.36);
     else if(j>13)for(int t=j;t<min(21,j+span);t++)w[t]=clamp(p[t]+amp*.32,-.48,.48);
     else for(int t=j;t<min(13,j+span);t++)w[t]=clamp(p[t]+amp,1.7,14.);
'''.splitlines(keepends=True)
    source[322:324] = r''' for(auto [n,k]:vector<pair<int,int>>{{88,3600},{120,2800},{192,1450},{264,600}}){
   double c=eval(p,n),best=c;H keep=p;
'''.splitlines(keepends=True)
    source[319:321] = r''' H p{};for(int j=0;j<13;j++)p[j]=par[j];p[13]=Amax;
 eval(p,720,true);
 p[14]=-.03;p[15]=-.04;p[16]=.05;p[17]=.06;p[18]=.04;p[19]=.025;
 for(int n:{480,960})eval(p,n,true);
 mt19937_64 gen(7749912511);
'''.splitlines(keepends=True)
    source[312:317] = r'''   Run r(n);r.quiet=!report;r.metric();r.fan();r.develop();auto &pt=r.point(r.M,r.mark);
   double Z=-pt.P.z,err=140*(.60-r.minaxis+3.2*max(0.,.2508-Z))+40*max(0.,r.maxprincipal-3.970)+.20*pow(r.lp/(r.M*r.U),.25)+2*max(0.,.01-r.minzero);
   if(!isfinite(err)||r.minjac<.05)return 100;
   return err;
 }catch(...){return 100;}
'''.splitlines(keepends=True)
    source[307:309] = r'''using H=array<double,21>;
void setup(H p){for(int i=0;i<13;i++)par[i]=p[i];Amax=p[13];for(int i=1;i<=7;i++)tilt[i]=p[13+i];}
'''.splitlines(keepends=True)
    source[250:251] = []
    source[229:237] = []
    source[182:183] = r'''       auto rate=[&](double x,double b){auto [a,g]=coef(x);double p=side*steer(x);return a*(p-b)+g*b*(1-p*b);};
'''.splitlines(keepends=True)
    source[172:174] = r'''          auto [a,g]=coef(X+ds*C/2+dt*(pass?B[j]:Q[j])/2+ds*dt*S/4);
          S=pass?a*(p*q-c*b):a*(p*b-c*q);
'''.splitlines(keepends=True)
    source[108:109] = r'''   return {tab[i].a*(1-t)+tab[i+1].a*t,tab[i].g*(1-t)+tab[i+1].g*t};
'''.splitlines(keepends=True)
    source[106:107] = r''' pair<double,double> coef(double X){
'''.splitlines(keepends=True)
    source[102:103] = r'''    tab[j].g=raw[i-1].g*(1-t)+raw[i].g*t;tab[j].a=raw[i-1].a*(1-t)+raw[i].a*t;
'''.splitlines(keepends=True)
    source[73:98] = []
    source[69:70] = r'''    w.a=-w.p*sqrt(B*w.r/w.nu);
'''.splitlines(keepends=True)
    source[67:68] = r'''    double f=double(i)/K,z=Amax*f*f*f;auto [B,Q]=rate(z);
'''.splitlines(keepends=True)
    source[62:64] = r'''  for(int i=1;i<=K;i++){
    double t=(i-.5)/K,a=Amax*t*t*t,da=3*Amax*t*t/K;
'''.splitlines(keepends=True)
    source[60:61] = r'''  int K=24*N;
'''.splitlines(keepends=True)
    source[47:48] = r''' int side=1,mark=0; double minaxis=5,mini=0,minzero=3,hermite=0;
'''.splitlines(keepends=True)
    source[29:31] = r'''struct Law{double X=0,v=0,r=1,p=-1,nu=0,k=0,a=0,g=0,b=0,sigma=0;};
'''.splitlines(keepends=True)
sys.stdout.writelines(source)
