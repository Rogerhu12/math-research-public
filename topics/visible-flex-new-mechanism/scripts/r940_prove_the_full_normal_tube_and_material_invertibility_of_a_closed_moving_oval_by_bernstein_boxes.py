"""Rigorous enclosure for the two endpoint vectors in sections-2.npz.
Exact rational change of basis, followed by convex subdivision with a
uniform rounding budget and interval operations on the resulting hulls.
"""
from fractions import Fraction as Q
from math import comb
import numpy as np
from pathlib import Path
import json,sys,hashlib,subprocess,itertools

def unit(n=6):
    return np.array([Q(1)]+[Q(0)]*(n-1),dtype=object)

def mul(p,a,b):
    assert not p[-1]
    return a*p+b*np.r_[Q(0),p[:-1]]
def D(p):return np.array([-(i+1)*p[i+1] for i in range(5)]+[Q(0)],dtype=object)
def replace(p,a,b):
    s=0*unit(len(p))
    for c in p[::-1]:s=mul(s,a,b)+c*unit(len(p))
    return s
def basis(span,kn):
    knots=[Q(0)]*5+kn+[Q(1)]*5
    X=[int(i==span+5)*unit() for i in range(len(knots)-1)]
    for p in range(1,6):
        def nxt(i):
            a=knots[i];b=knots[i+p];c=knots[i+1];d=knots[i+p+1]
            return (mul(X[i],1-a,-1)/(b-a) if b>a else 0*unit())+(mul(X[i+1],d-1,1)/(d-c) if d>c else 0*unit())
        X=[nxt(i) for i in range(len(X)-1)]
    assert (sum(X)==unit()).all()
    return np.stack(X[3:-3])
def cheb(first):
    P=[unit(12),mul(unit(12),0,first)]
    while len(P)<12:P.append(mul(P[-1],0,2)-P[-2])
    return np.stack(P)
def tobez(n,a,b):
    # columns are Bernstein coefficients of successive powers of a+b*s.
    return np.array([[sum(Q(comb(i,k)*comb(j,k),comb(n,k))*a**(j-k)*b**k for k in range(min(i,j)+1)) for j in range(n+1)] for i in range(n+1)],dtype=object)
def quotient(p):
    assert np.all(p[0]==0)
    return np.concatenate((p[1:],p[:1]))
def exact(V,kn,pi):
    l=pi/2
    H=Q("1.424");P=Q("1.08");L=Q("2.257");K=Q("-0.25")
    M=Q(".895")/(Q(4**10,21*comb(20,10))-Q(1,21))
    C=Q(".323")+M*Q(comb(20,10),4**10)
    y=np.array([[0,0,0,10,-15,6],[0,0,0,4,-7,3],[0,0,0,Q(1,2),-1,Q(1,2)]],dtype=object)*Q(1)
    p,y=y,np.stack([replace(row,Q(1),Q(-1)) for row in y])
    j=np.arange(12,dtype=object)*2
    T=cheb(1);U=np.vstack([unit(12)*0,cheb(2)[:-1]])
    A=tobez(11,Q(-1),Q(2))
    k=16
    x=np.array([Q(float(f)) for f in V],dtype=object)
    assert len(x)==1136
    mats=x[k:].reshape(2,-1)
    def product(v,w):return np.outer(v,w)
    for m,(a,b) in enumerate(zip(kn,kn[1:])):
        Z=tobez(5,1-a,a-b)
        N=basis(m,kn)
        B=C*p[0]-K*C*L*L*p[2]+L*y[1]+x[:k]@N
        if b==1:B=quotient(B)
        assert min(Z@B)>0,(m,np.array(Z@B,float))
        yield Z@B
        for t,fields in enumerate(mats):
            rho=np.array([C]+[Q(2*(-1)**i*comb(20,10+i),4**10)*M for i in range(1,11)]+[Q(0)],dtype=object)
            rho[[2,4,6]]+=np.array([25,-168,143],dtype=object)*Q(".0168")*t/336
            h0=rho/(1-j*j)
            g=np.r_[Q(0),rho[1:]/(j[1:]*C)]
            h=product(p[0],h0)+product(P*l*y[1],unit(12))+N.T@fields[:192].reshape(k,12)
            e=product(-K*(H*l)**2*p[2],rho)
            v=product(y[0]+(H*l*p[1]-P*l*y[1])/L,unit(12))+N.T@fields[192:384].reshape(k,12)
            r=product(p[0],g)
            r[:,1:]+=N.T@fields[384:].reshape(k,11)
            def block(z,fade):
                d=lambda w:np.stack([D(f) for f in w.T]).T-fade*w
                w=d(z)
                return [z@T,w@T,(-j*z)@U,d(w)@T,(-j*w)@U,((1-j*j)*z)@T]
            def der(z):return np.stack([D(f) for f in z.T]).T
            VY=product(unit(),unit(12))-v
            terms=block(h,0)+block(e,18)+[VY@T,der(v)@T,(-j*v)@U,der(r)@U,product(unit(),unit(12))+(j*r)@T]
            for i,w in enumerate(terms):
                if i in [5,11,12,14] and b==1:w=quotient(w)
                yield Z@w@A.T

def controls(data,kn):
    p=Q('3.14159265358979323846264338327950288419716939937510')
    # Every individual control is affine in pi, affine in pi^2, or constant.
    for x,y in zip(exact(data,kn,p),exact(data,kn,p+Q(1,10**50)),strict=True):
        a=x.astype('<f8')
        assert np.max(abs(a))<65536,np.max(abs(a))
        for v,w,r in zip(x.flat,y.flat,a.flat):
            z=Q(float(r))
            assert max(abs(z-v),abs(z-w))<Q(1,10**10)
        yield a
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    f=Path(cfg['sources'][0]['input'])
    assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sources'][0]['sha']
    v=np.load(f,allow_pickle=False)
    kn=[Q(str(a)) for a in cfg['knots']]
    assert np.all(np.array(cfg["knots"])==v['knots']) and (v['times']==[0,1]).all()
    assert int(v["modes"])==11 and int(v["k"])==16
    with open('coeff.bin','wb') as g:
        np.array([int(t*1000) for t in kn],dtype='<i4').tofile(g)
        assert all((t*1000).denominator==1 for t in kn) and len(kn)==18
        for row in controls(v['X'],kn):row.tofile(g)
    Path("hull.cpp").write_text(CPP)
    subprocess.run(["g++","-std=c++17","-O3","-fno-fast-math","-ffp-contract=off","hull.cpp","-o","hull"],check=True)
    for check in cfg['checks']:
        line=subprocess.check_output(["./hull",check],text=True)
        print(line,flush=True)
        q=out/(check+'.txt')
        q.write_text(line)
        print("BOX_FILE",json.dumps(dict(name=check,sha=hashlib.sha256(q.read_bytes()).hexdigest())),flush=True)
CPP=r'''
#include <bits/stdc++.h>
using namespace std;
static_assert(numeric_limits<double>::is_iec559 && sizeof(double)==8);
constexpr double inf=numeric_limits<double>::infinity();
double dn(double a){return nextafter(a,-inf);}
double up(double a){return nextafter(a,inf);}
struct I{
 double a,b;
 I(double z=0):a(z),b(z){}
 I(double u,double v):a(u),b(v){}
 I operator-()const{return I(-b,-a);}
};
I operator+(I p,I q){return I(dn(p.a+q.a),up(p.b+q.b));}
I operator-(I p,I q){return p+(-q);}
I operator*(I p,I q){
 double a=p.a*q.a,b=p.a*q.b,c=p.b*q.a,d=p.b*q.b;
 return I(dn(min(min(a,b),min(c,d))),up(max(max(a,b),max(c,d))));
}
I operator/(I p,I q){assert(q.a>0);return p*I(dn(1/q.b),up(1/q.a));}
I sq(I p){double x=p.a*p.a,y=p.b*p.b;return I(p.a*p.b<=0?0:dn(min(x,y)),up(max(x,y)));}
I root(I p){assert(p.b>=0);return I(dn(sqrt(max(0.,p.a))),up(sqrt(p.b)));}
double norm(I p){return max(abs(p.a),abs(p.b));}
I bracket(double x){return I(dn(x),up(x));}
I H=bracket(1.424),L=bracket(2.257),ell=bracket(1.5707963267948966),R=bracket(.296);
double sinc(double x,int m){
 double g=1;
 for(int i=16;i>=1;--i)g=1-g*x*x/((2*i+m)*(2*i-1+m));
 return g;
}
double expm(double u){
 double f=1.,x=-18*u/32;
 for(int i=24;i>=1;--i)f=1+x*f/i;
 for(int j=0;j<5;j++)f=f*f;
 return f;
}
I span(double a,double b){return I(dn(a-1e-12),up(b+1e-12));}
const int F=17,N=12,M=6,B=N*M;
struct Box{
 double a[F][2][M][N];
};
int kn[18];double prof[17][6];int seg;
long long leaves,nodes;int deep;
void split(const Box& b,Box &left,Box &right,bool x){
 for(int k=0;k<F;k++)for(int t=0;t<2;t++){
  auto &p=b.a[k][t];
  auto &l=left.a[k][t],&r=right.a[k][t];
  if(x){
   for(int i=0;i<M;i++){
    double q[N];copy(p[i],p[i]+N,q);
    for(int j=0;j<N;j++){
     l[i][j]=q[0];r[i][N-1-j]=q[N-1-j];
     for(int h=0;h<N-1-j;h++)q[h]=(q[h]+q[h+1])*.5;
    }
   }
  }else{
   double q[M][N];memcpy(q,p,sizeof q);
   for(int i=0;i<M;i++){
    for(int j=0;j<N;j++){
     l[i][j]=q[0][j];r[M-1-i][j]=q[M-1-i][j];
    }
    for(int h=0;h<M-1-i;h++)for(int j=0;j<N;j++)q[h][j]=(q[h][j]+q[h+1][j])*.5;
   }
  }
 }
}
double minrho=1e9,minjac=1e9,minvu=1e9,minmargin=1e9,maxrad=0;
int test(const Box &b,I u,I x,I t,int depth){
 bool pole=seg==16;
 u=I(max(0.,dn(u.a-1e-13)),min(1.,up(u.b+1e-13)));
 I y=1-u;
 I s=root(1-sq(x));
 I ang=ell*y;
 I z=H*span(sinc(ang.b,0),sinc(ang.a,0));
 I zu0=H*sq(ell)*span(sinc(ang.b,1),sinc(ang.a,1));
 I zu=zu0*y,zuu=-sq(ell)*z;
 I ex=span(expm(u.b),expm(u.a));
 auto value=[&](int k){
  double l=inf,r=-inf;
  for(int i=0;i<M;i++)for(int j=0;j<N;j++){
   double a=b.a[k][0][i][j],d=b.a[k][1][i][j]-a;
   double p=a+d*t.a,q=a+d*t.b;
   l=min(l,min(p,q));r=max(r,max(p,q));
  }
  return I(dn(l-2e-8),up(r+2e-8));
 };
 I rho=value(5)+ex*value(11);
 if(!(rho.a>0))return 1;
 I hu=value(1)+ex*value(7),huu=value(3)+ex*value(9);
 I w2=sq(zu)+sq(hu),w=root(w2);
 if(!(w.a>0 && w2.a>0))return 2;
 I hua=s*(value(4)+ex*value(10));
 I c=R*(pole?zu0:zu)/(rho*w),d=hua/w;
 I e=R*(hu*zuu-huu*zu)/(w2*w);
 double m=min(1-norm(e),1-norm(c));
 if(!(m>0))return 3;
 // Both leading minors, with the Schur numerator factored.
 m=min(m,((1-c)*(1-e)-c*sq(d)).a);
 m=min(m,((1+c)*(1+e)+c*sq(d)).a);
 if(!(m>0))return 4;
 I vu=value(13),va=s*value(14),tu=s*value(15),ta=value(16);
 I jac=vu*ta-(pole?y*va:va)*tu;
 if(!(jac.a>0 && vu.a>0))return 5;
 double rad=0;
 if(t.a==0){
  I h=value(0)+ex*value(6),ha=s*(value(2)+ex*value(8));
  I d2=sq(z)+sq(h)+sq(ha);
  if(!(d2.b<sq(bracket(1.48)).a))return 6;
  rad=root(d2).b;
 }
 minrho=min(minrho,(pole?rho:rho/y).a);
 minjac=min(minjac,jac.a);minvu=min(minvu,vu.a);
 minmargin=min(minmargin,m);maxrad=max(maxrad,rad);
 return 0;
}
void visit(const Box& b,I u,I x,I t,int depth){
 nodes++;deep=max(deep,depth);
 int q=test(b,u,x,t,depth);
 if(!q){leaves++;return;}
 if(depth>=59||nodes>120000000){
  cerr<<setprecision(17)<<"failed condition "<<q<<" segment "<<seg<<" nodes "<<nodes<<" depth "<<depth<<" u "<<u.a<<" "<<u.b<<" x "<<x.a<<" "<<x.b<<" t "<<t.a<<" "<<t.b<<endl;exit(2);
 }
 if(depth>=7&&(depth-7)%6==0){
  double h=.5*(t.a+t.b);
  visit(b,u,x,I(t.a,h),depth+1);visit(b,u,x,I(h,t.b),depth+1);return;
 }
 bool dir=depth<7?depth%2==0:((depth-7)%6)%2==1;
 if(depth>=7 && (depth-7)%6==5)dir=((depth-7)/6)%2==0;
 auto l=make_unique<Box>(),r=make_unique<Box>();split(b,*l,*r,dir);
 if(dir){
  double h=.5*(x.a+x.b);
  visit(*l,u,I(x.a,h),t,depth+1);visit(*r,u,I(h,x.b),t,depth+1);
 }else{
  double h=.5*(u.a+u.b);
  visit(*l,I(u.a,h),x,t,depth+1);visit(*r,I(h,u.b),x,t,depth+1);
 }
}
int main(int argc,char**argv){
 assert(argc==2 && string(argv[1])=="tube");
 ifstream in("coeff.bin",ios::binary);
 in.read((char*)kn,sizeof kn);
 Box box[17];
 for(int a=0;a<17;a++){
  in.read((char*)prof[a],sizeof prof[a]);
  for(int t=0;t<2;t++)for(int k=0;k<F;k++)in.read((char*)box[a].a[k][t],sizeof box[a].a[k][t]);
 }
 assert(in&&in.peek()==EOF);
 for(seg=0;seg<17;seg++){
  // use the normalized dyadic parameter, track physical u with extra
  // endpoint padding at the hull evaluation.
  visit(box[seg],I(kn[seg]/1000.,kn[seg+1]/1000.),I(-1,1),I(0,1),0);
  cerr<<"done "<<seg<<" leaves "<<leaves<<" depth "<<deep<<endl;
 }
 cout<<setprecision(17)<<"ALL_BOXES {\"leaves\":"<<leaves<<",\"deep\":"<<deep<<",\"margin\":"<<minmargin<<",\"radius\":"<<maxrad<<",\"rho\":"<<minrho<<",\"jac\":"<<minjac<<",\"vu\":"<<minvu<<"}"<<endl;
}
'''
if __name__=="__main__":main()
