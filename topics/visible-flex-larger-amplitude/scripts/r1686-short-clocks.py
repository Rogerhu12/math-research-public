"""Emit the short-clock support experiment as C++."""
from pathlib import Path
import subprocess
import sys

base = subprocess.check_output([sys.executable, str(Path(__file__).with_name("r1685-contacts.py"))], text=True)
sys.stdout.write(base[:base.index(" for(int n:{1040")] + r''' for(int n:{1152,2304,4608}){
  Run r(n);r.quiet=true;r.metric();r.fan();r.develop();
  const int k=r.U;
  const double du=2*W/k,rho=.2505;
  vector<Frame> p(4*k);
  for(int i=0;i<4*k;i++){
   int j=(i+k/2)%(4*k),sec=j/k,loc=j%k;
   Frame f=r.point(r.M,(sec&1)?k-loc:loc);
   f.P=r.act(f.P,sec)*(1/rho);f.E=r.act(f.E,sec);f.T=r.act(f.T,sec);
   p[i]=f;
  }
  auto ray=[&](int j)->const Frame&{return p[(j+4*k)%(4*k)];};
  cout<<setprecision(13);
  double bar=10,late=10;
  for(int j=0;j<=k/2;j++){
    auto A=ray(-k/2+j),B=ray(k/2-j);
    double a=hypot(A.P.x,A.P.y),b=hypot(B.P.x,B.P.y);
    double m=hypot(a-b,A.P.z-B.P.z);
    if(m>=2.0) bar=2*W-2*j*du;
    if(m>=2.01) late=2*W-2*j*du;
    if(j%max(1,k/48)==0&&2*j*du>=.42&&2*j*du<=.86)
      cout<<"clock "<<n<<" "<<2*W-2*j*du<<" "<<m<<" "<<a<<" "<<b<<" "<<A.P.z<<" "<<B.P.z<<endl;
  }
  cout<<"last "<<n<<" "<<du<<" "<<bar<<" "<<late<<endl;
  for(double length:{2.56,2.60}){
    double chi=0,zslack=5.;
    for(int j=0;j<=k/2;j++){
      auto a=ray(-k/2+j),b=ray(k/2-j);
      auto f=[&](double x){
         return x<=cos(length)?x*sin(length)+sqrt(1-x*x)*(1-cos(length)):length-acos(x)+sqrt(1-x*x);
      };
      zslack=min({zslack,a.P.z-f(-a.E.z),-b.P.z-f(b.E.z)});
      if(zslack>.04)chi=j*du;
    }
    cout<<"signed "<<n<<" "<<length<<" "<<chi<<endl;
    vector<pair<double,double>> opts;
    auto support=[&](V y,const Frame& f){
      double th=acos(clamp(-f.E.dot(y),-1.,1.));
      double q=f.T.dot(y),k=q*q*.5,s=0,t=0,u=th;
      for(auto [x,z]:array<pair<double,double>,4>{{{.5,.462},{1,.761},{1.7,.935},{length,.988}}}){
        double v=th-x+k*z;
        if(u<=0)s+=x-t;
        else s+=(x-t)*((sin(u)-sin(max(0.,v))+max(0.,-v))/(u-v));
        t=x;u=v;
      }
      return s;
    };
    auto passes=[&](V vec,V P,const Frame&a,const Frame&b){
      double v=vec.norm();if(v<1.e-5)return false;
      V y=vec*(1/v);double d=P.dot(y);
      if(d<.04)return false;
      return d>.021+17.3*du/2+.5*(support(y,a)+support(y*(-1),b));
    };
    for(int i=4;i<=60;i++){
      double l=.05*i;
      opts.push_back({l,length+l-2*atan(l)+.016+(3.32+3.55*l)*du/2});
    }
    double gap=0,worst=0,pos=0;
    for(int j=0;j<=k/2;j++){
      int start=-1,last=-1,big=0,at=0;
      for(int i=0;i<2*k;i++){
        auto &a=ray(i+j),&b=ray(i+2*k-j);
        V P=(a.P-b.P)*.5,E=(a.E-b.E)*.5;
        if(P.norm()<1.06)continue;
        bool ok=false;
        for(auto [l,d]:opts){
          V Y=P+E*l;
          if(Y.dot(Y)>d*d&&P.dot(Y)>.08*Y.norm()){
            ok=true;break;
          }
        }
        if(!ok){
          for(double x:{.5,.85,1.3,2.,3.4}){
            V d=P+E*x;
            if(passes(d,P,a,b)){ok=true;break;}
            if(d.norm()<1.e-5)continue;
            V y=d*(1/d.norm());
            auto slope=[](double q){q=clamp(q,-.98,1.);return sqrt((1-q)/(1+q));};
            if(passes(P+(a.E*slope(-y.dot(a.E))-b.E*slope(y.dot(b.E)))*.5,P,a,b)){ok=true;break;}
          }
        }
        if(ok){
          if(start<0)start=i;
          else if(i-last>big){at=last;big=i-last;}
          last=i;
        }
      }
      if(start<0)big=2*k;
      else if(start+2*k-last>big){at=last;big=start+2*k-last;}
      if(big*du>gap){gap=big*du;worst=j*du;pos=at*du;}
      if(j%(k/24)==0||j==k/2)
       cout<<"gap "<<n<<" "<<length<<" "<<j*du<<" "<<gap<<" "<<worst<<" "<<pos<<" "<<big*du<<endl;
    }
  }
 }
}
''')
