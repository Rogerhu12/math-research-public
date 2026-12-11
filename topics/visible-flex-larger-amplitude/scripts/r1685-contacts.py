"""Emit the asymmetric measurement program without any parameter search."""
from pathlib import Path
import subprocess
import sys

script = Path(__file__).with_name("r1677-select.py")
base = subprocess.check_output([sys.executable, str(script), "2"], text=True)
sys.stdout.write(base[:base.index("double obj(")] + r'''int main(){
 H p{3.9088227963915587,3.5656158395077839,3.5302857083173556,3.969981445258226,4.7219879112755407,5.5692807063378122,6.3341249197927656,7.1025561554199328,8.0021746876852351,9.0172943625627457,10.117348173788299,11.788064053694912,13.160836063598802,2.2572804125321104,3.4866474737738415,3.5623649857447583,3.479700647977229,3.5976412828910029,3.0696517385955353,2.2863260974351247,2.1554300216075379,2.1142425884500224,2.23,-0.0079945853259833569,-0.067248842879046894,-0.0093002341306577547,0.0060273898733967206,0.007201875895311266,0.00877711203529195,0.0043764672225235666}; setup(p);extra=.26;
 for(int n:{1040,2080,4160}){
  Run r(n);r.quiet=true;r.metric();r.fan();r.develop();
  auto get=[&](int j){return r.point(r.M,j);};
  auto d=r.ring.back();Frame o=get(r.U/2);
  cout<<setprecision(15)<<"aperture "<<n<<" "<<d.v/.2505<<" "<<d.r/.2505<<" "<<d.p<<" "<<r.maxprincipal<<" "<<hypot(o.P.x,o.P.y)/.2505<<" "<<o.P.z/.2505<<" "<<o.P.dot(o.N)/.2505<<" "<<atan2(o.P.y,o.P.x)<<endl;
  const double du=2*W/r.U,q=.55,y=sqrt(1-q*q),h=.2505;
  double A=1.e3,B=1.e3,Z=1.e3,S=1.e3,D=1.e3,L=1.e3,H=0;
  for(int j=0; j<=r.U/2;j++){
    Frame a=get(j),b=get(r.U-j);
    for(auto f:{a,b})H=max(H,hypot(f.P.x,f.P.y)/h);
    if(j*du<=.30+du){
      A=min(A,min(a.P.x-a.P.y,b.P.x+b.P.y)/sqrt(2)/h);
      B=min(B,min(a.E.x-a.E.y,b.E.x+b.E.y)/sqrt(2));
    }
    if(j*du<=pi/12+du){
      Z=min(Z,min(a.P.z,-b.P.z)/h);
      S=min(S,min(a.E.z,-b.E.z));
    }
    if(W-j*du>=.30-du&&W-j*du<=pi/6+du){
      D=min(D,(q*(a.P.x+b.P.x)+y*(a.P.z-b.P.z))/(2*h));
      L=min(L,(q*(a.E.x+b.E.x)+y*(a.E.z-b.E.z))/2);
    }
  }
  cout<<"bounds "<<n<<" "<<du<<" "<<A<<" "<<B<<" "<<Z<<" "<<S<<" "<<D<<" "<<L<<" "<<H<<endl;
 }
}
''')
