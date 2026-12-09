"""All ordered feet of the complete true signed band. The near proof uses the signed offset tangent angles."""
from pathlib import Path
from fractions import Fraction as F
import json,subprocess
import numpy as np
from flint import arb,acb
import r940_continue_the_true_negative_curvature_gamma20_band_by_correlated_characteristic_cones_and_weighted_first_derivatives as b
from r940_replace_the_frozen_gamma20_boundary_jet_by_exact_arclength_and_gauss_codazzi_compatible_circle_data import rat,dm,rm,KG
N=8192
R=F(101,100)
W=F(1,64)
def angular(C):
    reverse=[int(f"{k:013b}"[::-1],2) for k in range(N)]
    roots=[acb(0,2*arb.pi()*k/N).exp() for k in range(N//2)];half=arb.pi()/N
    def one(ds,du,ax):
        cf=[acb(rat(F(float(q.real))),rat(F(float(q.imag))))*(acb(0,k)**du if du else 1) for k,q in enumerate(C[:,ds,ax])]
        def fft(n):
            a=[acb(0)]*N
            for k,q in enumerate(cf):a[reverse[k]]=q*(acb(0,k)**n if n else 1)
            length=2
            while length<=N:
                h=length//2;ind=N//length
                for i in range(0,N,length):
                    for j in range(h):
                        x=a[i+j];y=roots[j*ind]*a[i+j+h];a[i+j]=x+y;a[i+j+h]=x-y
                length*=2
            return [v.real for v in a]
        x,dx=fft(0),fft(1);rem=half**2*sum((k*k*abs(z) for k,z in enumerate(cf)),arb(0))/2
        return [v+arb(0,dm(half*abs(a)+rem)) for v,a in zip(x,dx)]
    return [[one(i,j,k) for k in range(3)] for i,j in ((0,0),(0,1),(1,0))]
def all_shapes(p,m,reg,K,sg):
    # Retain every correlated final box for this predicate, using the same invariant bounds as the width theorem.
    M=F(266145288385083,70368744177664);S=(0,b.hi(W)) if sg==1 else (-b.hi(W),0);D=b.D
    den=b.sub(b.sub(b.co(1),b.times(b.co(KG),S)),b.times(b.co(K/2),b.sq(S)))
    tau=b.divide(b.sub(b.co(-KG),b.times(b.co(K),S)),den)
    lam=b.root(b.divide(b.co(-K),den));M0=F(int(max(np.abs(p).max(),np.abs(m).max())),D)
    assert M0+W*F(b.mag(tau),D)*M*(F(3,2)+M*M)<M
    g=reg["exact_whole_arclength_clock"];Cmin=F(g["radius_C0_directed"][0])*F(den[0],D)*(1-F(g["max_abs_clock_derivative_minus_one"]))
    radius=b.ceil(W*M*N/(2*F("3.14159265358979")*Cmin))+2
    low=lambda a:b.minimum_filter1d(a,size=2*radius+1,mode="wrap")
    high=lambda a:b.maximum_filter1d(a,size=2*radius+1,mode="wrap")
    ret=[]
    for x,X,y,Y in zip(low(p[:,0]),high(p[:,1]),low(m[:,0]),high(m[:,1])):
        p0=int(x),int(X);m0=int(y),int(Y);P=U=b.co(-M)[0],b.co(M)[1]
        for j in range(10):
            a=b.neg(b.times(tau,b.add(b.times(U,b.add(b.co(F(3,4)),b.sq(P))),b.times(b.co(F(1,4)),P))))
            v=b.neg(b.times(tau,b.add(b.times(P,b.add(b.co(F(3,4)),b.sq(U))),b.times(b.co(F(1,4)),U))))
            P,U=b.common(P,b.add(p0,b.times(S,a))),b.common(U,b.add(m0,b.times(S,v)))
        c=b.divide(b.times(b.co(2),lam),b.sub(P,U))
        aa=b.times(c,b.times(P,U));bb=b.times(c,b.times(b.co(F(1,2)),b.add(P,U)))
        def ar(z):return arb(rat(F(z[0]+z[1],2*D)),dm(rat(F(z[1]-z[0],2*D))))
        ret.append((ar(aa),ar(bb)))
    return ret

def main():
    def data(d):
        [p]=Path(d).rglob("*.json");return json.loads(p.read_text())
    [q]=Path("canonical").rglob("*.npz")
    with np.load(q) as z:C=z["hard"]
    receipt=data("certified-wider");reg=data("actual-corrected-world");circ=data("directed-circle");K=F(circ["gauss_rational"])
    cases=[v for v in receipt["case"] if F(v["width"])==W]
    assert len(cases)==2 and {v["sign"] for v in cases}=={-1,1} and all(v["strict_amplitude_and_separation_complete"] and F(v["maximum_focal_numerator"],b.D)<F(764,1000) for v in cases)
    p,m,_,_=b.true_initial(C,reg,circ["directed"],K);fields={sg:all_shapes(p,m,reg,K,sg) for sg in (-1,1)}
    raw=angular(C);de=rat(F(reg["whole_two_sided_position_transfer"]["complete_rim_tangent_change_upper"]))
    nr=16;D=1<<26;bank=np.zeros((2,N,nr,3,2),dtype=np.int64)
    k=rat(F(764,1010));err=(k+rat(R)*k*k*arb(2).sqrt())*rat(W)**2/2
    for j in range(N):
        pos,v,old=[[a[j] for a in item] for item in raw];L=sum(x*x for x in v).sqrt()
        T=[x/L for x in v];e=[x+arb(0,dm(de)) for x in old];normal=[e[(a+1)%3]*T[(a+2)%3]-e[(a+2)%3]*T[(a+1)%3] for a in range(3)]
        for iz in range(nr):
            I=arb(rat(W*F(2*iz+1-nr,nr)),dm(rat(W/nr)));aa,bb=fields[1 if iz>=nr//2 else -1][j]
            for izz,sgn in enumerate((1,-1)):
                for a in range(3):
                    z=pos[a]+sgn*rat(R)*normal[a]+I*((1-sgn*rat(R)*aa)*e[a]-sgn*rat(R)*bb*T[a])+arb(0,dm(err))
                    bank[izz,j,iz,a]=[int(np.floor(rm(z*D))),int(np.ceil(dm(z*D)))]
    bank.tofile("ordered-offset-bounds.bin")
    from pathlib import Path as P
    P("offset-tree.cpp").write_text(CPP);subprocess.run(["g++","-std=c++17","-O3","offset-tree.cpp","-o","offset-tree"],check=True)
    ans=json.loads(subprocess.check_output(["./offset-tree"],text=True));ans.update(width=str(W),radius=str(R),dyadic_coordinate_denominator=D,input_width_run=48376289128)
    print("CERTIFIED COMPLETE TRUE ANNULUS OPPOSITE FOOT COVER",json.dumps(ans,separators=(",",":")),flush=True)
    P("complete-true-gamma20-annulus-ordered-normal-ball-pairs.json").write_text(json.dumps(ans,separators=(",",":")))

CPP=r"""
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <iostream>
#include <vector>
#include <cassert>
using namespace std;
using L=int64_t;
const int N=8192, S=16;
const L D=1LL<<26;
struct Box{L t[3][2];};
struct Node{Box box;int l,r,z,h,ca=-1,cb=-1;};
Box raw[2][N][S];
vector<Node> tr[2];
int build(int side,int l,int r,int z,int h){
 int at=tr[side].size(); tr[side].push_back({raw[side][l][z],l,r,z,h});
 if(r-l==1 && h-z==1)return at;
 int ca,cb;
 // Angular spans are split before each short radial span.
 if(r-l>1 && (r-l)*2>=h-z){int m=(l+r)/2;ca=build(side,l,m,z,h);cb=build(side,m,r,z,h);}
 else {int m=(z+h)/2;ca=build(side,l,r,z,m);cb=build(side,l,r,m,h);}
 Node &a=tr[side][at];a.ca=ca;a.cb=cb;
 for(int k=0;k<3;k++){a.box.t[k][0]=min(tr[side][ca].box.t[k][0],tr[side][cb].box.t[k][0]);a.box.t[k][1]=max(tr[side][ca].box.t[k][1],tr[side][cb].box.t[k][1]);}
 return at;
}
L nearc=0,distc=0,leftc=0,visited=0,last[4]={};
bool close_angle(const Node&a,const Node&b){
 int dmin=max(0,max(a.l-(b.r-1),b.l-(a.r-1)));
 int dmax=max(abs(a.l-(b.r-1)),abs(b.l-(a.r-1)));
 return dmax<=63 || dmin>=N-63;
}
void visit(int i,int j){
 const Node&a=tr[0][i],&b=tr[1][j];visited++;
 if(close_angle(a,b)){nearc++;return;}
 __int128 d2=0;
 for(int k=0;k<3;k++){L d=max((L)0,max(a.box.t[k][0]-b.box.t[k][1],b.box.t[k][0]-a.box.t[k][1]));d2+=(__int128)d*d;}
 if(d2*10000>=(__int128)40804*D*D){distc++;return;}
 if(a.ca<0 && b.ca<0){leftc++;last[0]=a.l;last[1]=a.z;last[2]=b.l;last[3]=b.z;return;}
 auto sz=[](const Node&a){return (a.r-a.l)*(a.h-a.z);};
 if(b.ca<0 || (a.ca>=0 && sz(a)>=sz(b))){visit(a.ca,j);visit(a.cb,j);}
 else {visit(i,b.ca);visit(i,b.cb);}
}
int main(){FILE*f=fopen("ordered-offset-bounds.bin","rb");assert(f && fread(raw,sizeof(raw),1,f)==1);fclose(f);
 build(0,0,N,0,S);build(1,0,N,0,S);visit(0,0);
 cout<<"{\"visited\":"<<visited<<",\"angular_path_leaves\":"<<nearc<<",\"integer_separated_leaves\":"<<distc<<",\"remaining_atomic_boxes\":"<<leftc<<",\"last_unresolved\":["<<last[0]<<","<<last[1]<<","<<last[2]<<","<<last[3]<<"]}\n";
}
"""
if __name__=="__main__":main()
