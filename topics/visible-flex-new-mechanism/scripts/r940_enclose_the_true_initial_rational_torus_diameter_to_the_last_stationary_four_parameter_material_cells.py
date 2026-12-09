"""Enclose the true diameter of the unchanged initial biquintic torus by
a stationary four-parameter maximum. Only the maximizer is stationary;
all nonstationary boxes are excluded from the extremum for that reason."""
from pathlib import Path
from fractions import Fraction as F
import subprocess,json
import numpy as np
from scipy.optimize import minimize
from flint import arb,ctx
import spline,pairs
from continuous_rational_high_points import jet
from certify_complete_areas_and_material_motion import at
CPP=r'''
I cap2;long long blocks,separated,nostat,taylor,diameter_subvisits,remain;
V middle(const P&p){int c[6]={1,5,10,10,5,1};V x{};for(int i=0;i<6;i++)for(int j=0;j<6;j++)
 x=addv(x,scalev(I(c[i]*c[j])/I(1024),p[i][j]));return x;}
bool reject_box(const SpatialBounds&a,const SpatialBounds&b){
 V d=subv(a.x,b.x);if(length_sq(d).h<=cap2.l){separated++;return true;}
 if(nonzero(dot3(d,a.u))||nonzero(dot3(d,a.v))||nonzero(dot3(d,b.u))||nonzero(dot3(d,b.v))){nostat++;return true;}return false;
}
bool bound_stationary(const P&a,const P&b,const SpatialBounds&A,const SpatialBounds&B){
 auto ja=jets(a),jb=jets(b);V d=subv(A.x,B.x);I c=length_sq(subv(middle(a),middle(b)));V T[]={ja[0],ja[1],scalev(-1,jb[0]),scalev(-1,jb[1])};I sum=0;
 for(int i=0;i<4;i++)for(int j=0;j<4;j++){
    I k=2*dot3(T[i],T[j]);if(i<2&&j<2)k=k+2*dot3(d,ja[2+i+j]);if(i>=2&&j>=2)k=k-2*dot3(d,jb[2+(i-2)+(j-2)]);
    sum=sum+I(mag(k));
 }return (c+sum/I(8)).h<=cap2.l;
}
ofstream diameter_unfinished;
void close_cell(const P&a,const P&b,int aidx,int bidx,string path){
 diameter_subvisits++;auto A=spatial(a,a),B=spatial(b,b);if(reject_box(A,B))return;if(bound_stationary(a,b,A,B)){taylor++;return;}
 if(path.size()>=57){remain++;diameter_unfinished<<aidx<<" "<<bidx<<" "<<path<<"\n";return;}
 double lens[]={length_upper(A.u),length_upper(A.v),length_upper(B.u),length_upper(B.v)};
 int d=max_element(lens,lens+4)-lens;P l,h;if(d<2){divideP(a,l,h,d);close_cell(l,b,aidx,bidx,path+char('0'+2*d));close_cell(h,b,aidx,bidx,path+char('1'+2*d));}
 else{divideP(b,l,h,d-2);close_cell(a,l,aidx,bidx,path+char('0'+2*d));close_cell(a,h,aidx,bidx,path+char('1'+2*d));}
}
void visit_d(int ai,int bi){
 blocks++;const auto&a=hier[ai];const auto&b=hier[bi];if(reject_box(a.a,b.a))return;
 if(a.left<0&&b.left<0){int ia=a.i*m+a.j,ib=b.i*m+b.j;close_cell(early[ia],early[ib],ia,ib,"");return;}
 if(ai==bi){visit_d(a.left,a.left);visit_d(a.left,a.right);visit_d(a.right,a.right);return;}
 if(a.left>=0&&(b.left<0||widths(a.a.x)>=widths(b.a.x))){visit_d(a.left,bi);visit_d(a.right,bi);}
 else{visit_d(ai,b.left);visit_d(ai,b.right);}
}
int main(){
 setup();long long num,den;if(!(ifstream("diameter-rational-bound.txt")>>num>>den)||num<=0||den<=0)return 2;cap2=sq(I(double(num))/I(double(den)));
 early=loadphase(0);tiles.resize(n*m);for(int k=0;k<n*m;k++)tiles[k]=spatial(early[k],early[k]);hierarchy(0,0,n,m);
 diameter_unfinished.open("world/diameter_unfinished-initial-stationary-diameter-regions.txt");visit_d(0,0);
 ofstream ans("world/initial-diameter-stationary-coverage.txt");ans<<num<<" "<<den<<" "<<blocks<<" "<<separated<<" "<<nostat<<" "<<taylor<<" "<<diameter_subvisits<<" "<<remain<<endl;
 cout<<"entire-initial-diameter-stationary "<<num<<" "<<den<<" "<<blocks<<" "<<separated<<" "<<nostat<<" "<<taylor<<" "<<diameter_subvisits<<" "<<remain<<endl;return 0;
}
'''
def main():
 ctx.prec=176;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
 w=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz')
 C=w['controls'][0];den=int(w['denominator']);n,m=C.shape[:2];D=C.astype(float)/den
 if den&(den-1) or abs(C).max()>=2**52:raise ArithmeticError('exact controls')
 q=np.indices((n,m)).reshape(2,-1).T/[n,m];xy=jet(D,q)[:,0]
 def cost(z):
    W=jet(D,z.reshape(2,2));d=W[0,0]-W[1,0]
    return -d@d,-2*np.r_[W[0,1:3]@d,-W[1,1:3]@d]
 best=None
 for i in np.linspace(0,len(q)-1,21,dtype=int):
    for _ in range(8):
        j=np.argmax(np.sum((xy-xy[i])**2,axis=1));i,j=j,i
    r=minimize(cost,np.r_[q[i],q[j]],jac=True,method='BFGS',options={'gtol':1e-12,'maxiter':80})
    if best is None or r.fun<best.fun:best=r
 p0,p1=best.x.reshape(2,2)%1
 xx=[at(C,z,den) for z in (p0,p1)];dist=sum((a-b)**2 for a,b in zip(*xx)).sqrt()
 # The eight decimal numerator is an exact integer; acceptance compares
 # an upper Taylor bound against the lower endpoint of its square.
 dd=10**8;uu=int(np.ceil(float(dist.upper())*dd))+2;Path('diameter-rational-bound.txt').write_text(f'{uu} {dd}\n')
 D.tofile(out/'world-time-spline-sites.bin');code=spline.CPP.split('int main(int argc,char**argv){')[0].replace('constexpr int n=81,m=73;',f'constexpr int n={n},m={m};')
 code+=pairs.EXTRA.split('ofstream unresolved;')[0]+CPP;Path('init-diameter.cpp').write_text(code)
 subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','init-diameter.cpp','-o','init-diameter'],check=True);subprocess.run(['./init-diameter'],check=True)
 (out/'world-time-spline-sites.bin').unlink();ans=(out/'initial-diameter-stationary-coverage.txt').read_text().split()
 rr=dict(numerator=uu,denominator=dd,strict_lower=str(dist.lower()),maximizer_trial_coordinates=[p0.tolist(),p1.tolist()],counts=ans,proved_cap=int(ans[-1])==0)
 (out/'true-initial-diameter-after-four-parameter-stationarity.json').write_text(json.dumps(rr));print('strict-initial-spline-diameter',rr,flush=True)
if __name__=='__main__':main()
