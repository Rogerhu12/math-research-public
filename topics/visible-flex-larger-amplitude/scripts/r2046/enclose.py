"""Closed rational film. Exact radial and angular conversion followed by R2034."""
import os, sys, time, math, hashlib, json, io, zipfile
from pathlib import Path
import numpy as np
import subprocess,ctypes
from flint import fmpq as Q
from math import comb
import urllib.request
def get_file(which,sha):
    req=urllib.request.Request("https://api.github.com/repos/Rogerhu12/math-research-public/actions/artifacts/%d/zip"%which,headers={"Authorization":"Bearer "+os.environ["GH_TOKEN"]})
    class RemoveAuth(urllib.request.HTTPRedirectHandler):
        def redirect_request(self,*a,**k):
            r=super().redirect_request(*a,**k)
            if r:r.remove_header("Authorization")
            return r
    with urllib.request.build_opener(RemoveAuth()).open(req,timeout=120) as resp:data=resp.read()
    assert hashlib.sha256(data).hexdigest()==sha
    return zipfile.ZipFile(io.BytesIO(data))

def exact(x):
    return Q(*float(x).as_integer_ratio())
def dec(x):
    return int(x.p)/int(x.q)
def prepare():
    aid,digest,_=[16522856693,"6be703ad1974d72dd9eb329fa81ea975d0720251ae92ff72a0dab451834f6fc0",168]
    arc=get_file(aid,digest)
    with np.load(io.BytesIO(arc.read('coupled-state.npz')),allow_pickle=False) as f:
        ts=f['ts'];p=f['p'];x=f['x'];y=f['y']
        u=f['U'];v=f['V'];seam=f['seam']
    assert len(ts)==9 and len(p)==6 and ts[0]==0 and ts[-1]==1
    def basis(d):
        return np.stack([comb(d,j)*ts**j*(1-ts)**(d-j) for j in range(d+1)],axis=1)
    d=basis(6)@np.r_[1.,np.exp(3*np.tanh(p))]
    L=np.linalg.solve(basis(8),np.diag(d))
    weights=L.sum(axis=1)
    assert np.min(weights)>.01 and np.max(weights)<16
    def move(P):
        Z=((L/weights[:,None])@P.reshape(9,-1)).reshape(P.shape)
        Z[0]=P[0];Z[-1]=P[-1]
        return Z
    U,V=move(u),move(v)
    U[:,0,0,::2]=0;U[:,0,2,::2]=0;U[:,0,1,1::2]=0
    assert not np.any(U[:,:,:,0,1]) and not np.any(V[:,:,:,0,1])
    heights=[]
    for body in (U[:,:-1],V):
        for a in (0,1,2):
            j=np.arange(15)*a
            f=np.array([1.,0,-1.,0.])[j%4]
            g=np.array([0.,1.,0.,-1.])[j%4]
            vals=(body[-1,:,0]*np.stack([f,g,f],axis=1)).sum(axis=1)
            heights.append(float(np.linalg.norm(vals,axis=-1).max()))
    print("SHAPE",weights.tolist(),heights,flush=True)
    return x,y,U,V,weights,seam

def angles(n=8):
    # u in [0,1], q=2atan(u) or pi-2atan(u)
    result=[]
    for j in range(n):
        A=[];B=[];D=[]
        for m in range(15):
            y=[(1,0)]
            for h in range(28):
                z=[(0,0)]*(len(y)+1);sign=1 if h<14+m else -1
                for i,(r,s) in enumerate(y):
                    for d in (0,1):
                        a,b=z[i+d];k=sign*(j+d)
                        z[i+d]=(a+n*r-k*s,b+n*s+k*r)
                y=z
            if m==0:
                D=[v[0] for v in y];assert min(D)>0 and all(v[1]==0 for v in y)
            A.append([a/d for (a,b),d in zip(y,D)])
            B.append([b/d for (a,b),d in zip(y,D)])
        w=np.array([d/(comb(28,i)*n**28) for i,d in enumerate(D)])
        for sign in (1,-1):
            m=np.arange(15);f=np.array(A).T*(sign**m);g=np.array(B).T*(sign**(m+1))
            assert max(abs(f).max(),abs(g).max())<2
            result.append((w,(f,g),(g,f)))
    return result
def poly(a,b,h):
    u=a[0];v=h*a[1];w=h*h*a[2]/2
    i=b[0]-u-v-w;j=h*b[1]-v-2*w;k=h*h*b[2]/2-w
    return [u,v,w,10*i-4*j+k,-15*i+7*j-2*k,6*i-3*j+k]
def timesr(f,r,h):
    return [r*f[0]]+[r*b+h*a for a,b in zip(f,f[1:])]+[h*f[-1]]
def add(f,g,c=1):
    return [a+c*b for a,b in zip(f,g)]
def bern(p,d):
    return [sum(p[j]*comb(i,j)/comb(d,j) for j in range(min(i+1,len(p)))) for i in range(d+1)]

def radial(grid,body,j,disk,V,seam):
    r=exact(grid[j]);h=exact(grid[j+1])-r
    mid=disk and j>0
    deg=7 if mid else 5
    q=bern([r*r,2*r*h,h*h],deg) if mid else [Q(1)]*(deg+1)
    assert min(q)>0
    coeff=np.empty((9,deg+1,6,3,15))
    rx,rxx=map(exact,seam)
    for t in range(9):
        for m in range(15):
            for k in range(3):
                a=list(map(exact,body[t,j,:,m,k]))
                b=list(map(exact,body[t,j+1,:,m,k]))
                if not disk and j==len(grid)-2:
                    f,g,z=map(exact,V[t,-1,:,m,k])
                    b=[f,rx*g,rx*rx*z+rxx*g]
                p=poly(a,b,h)
                u=[p[l]*l/h for l in range(1,6)]
                uu=[u[l]*l/h for l in range(1,5)]
                if not disk:
                    rows=[p,u,p,uu,u,[-m*m*v for v in p]]
                elif mid:
                    mul=lambda f:timesr(f,r,h)
                    rows=[mul(mul(p)),mul(mul(u)),mul(p),mul(mul(uu)),add(mul(u),p,-1),add(mul(u),p,-m*m)]
                else:
                    assert (not m or p[0]==0) and (m==1 or p[1]==0) and (m in (0,2) or p[2]==0)
                    rows=[p,u,[v/h for v in p[1:]],uu,
                          [p[l]*(l-1)/(h*h) for l in range(2,6)],
                          [p[l]*(l-m*m)/(h*h) for l in range(2,6)]]
                for i,row in enumerate(rows):
                    sign=(1 if k==1 else -1)*m if i in (2,4) else 1
                    coeff[t,:,i,k,m]=[dec(a*sign/b) for a,b in zip(bern(row,deg),q)]
    assert np.max(abs(coeff))<200
    return coeff,np.array(list(map(dec,q)))

kernel=r"""
// All scalar weights are positive. A block holds dehomogenized Bernstein controls.
#include <cmath>
#include <algorithm>
#include <vector>
#include <array>
#include <cassert>
using namespace std;
struct V{ double x,y,z; };
V operator+(V a,V b){return {a.x+b.x,a.y+b.y,a.z+b.z};}
V operator-(V a,V b){return {a.x-b.x,a.y-b.y,a.z-b.z};}
V operator*(V a,double b){return {a.x*b,a.y*b,a.z*b};}
double dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
double sq(V a){return dot(a,a);}
V W(V x){return {x.x,x.y,.12*x.z};}
V cross(V x,V y){return {x.y*y.z-x.z*y.y,x.z*y.x-x.x*y.z,x.x*y.y-x.y*y.x};}
struct A2 {double u,v;};
struct Net{
    int len[3],stride[3];
    vector<double> data;
    Net(int m,int a=29,int r=6){
        len[0]=m;len[1]=a;len[2]=r;
        stride[0]=a*r;stride[1]=r;stride[2]=1;
        data.resize(19*m*a*r);
    }
    int count()const{return data.size()/19;}
    const double* operator[](int i)const{return &data[19*i];}
    double* operator[](int i){return &data[19*i];}
    void halve(int ax,Net &p,Net &q)const{
        int n=len[ax],s=stride[ax];
        for(int first=0;first<count();first+=s*n)for(int l=first;l<first+s;l++){
            double w[29][19];
            for(int i=0;i<n;i++)copy_n((*this)[l+s*i],19,w[i]);
            for(int j=0;j<n;j++){
                copy_n(w[0],19,p[l+j*s]);
                copy_n(w[n-j-1],19,q[l+(n-j-1)*s]);
                for(int i=0;i+1<n-j;i++){
                    double a=w[i][18],b=w[i+1][18],c=a+b;
                    double x=a/c,y=b/c;
                    for(int k=0;k<18;k++)w[i][k]=x*w[i][k]+y*w[i+1][k];
                    w[i][18]=c*.5;
                }
            }
        }
    }
};
V pos(const double*x,int j){return {x[3*j],x[3*j+1],x[3*j+2]};}
struct State{
    double m[20]={};
    long long tries=0,leaves=0,miss=0,visits=0;
    State(){ m[0]=m[1]=m[2]=m[3]=m[4]=m[5]=1.e10; }
};
constexpr double rho=.33185,K=3.013;
struct Frame{
    V c,d,n;
    double E,F,G,det,gamma;
    A2 a,b[3];
    A2 dual(V v)const{
        double x=dot(c,v),y=dot(d,v);
        return {(G*x-F*y)/det,(E*y-F*x)/det};
    }
    Frame(const Net&B){
        double u[18]={};
        for(int i:{0,B.len[0]-1})for(int j:{0,B.len[1]-1})for(int k:{0,B.len[2]-1}){
            const double *p=B[i*B.stride[0]+j*B.stride[1]+k];
            for(int h=0;h<18;h++)u[h]+=p[h]/8;
        }
        c=pos(u,1);d=pos(u,2);
        V x=pos(u,0);
        n=cross(d,c);n=n*((dot(n,W(x))>0?1.:-1.)/sqrt(sq(n)));
        E=sq(c);G=sq(d);F=dot(c,d);det=E*G-F*F;
        for(int h=0;h<3;h++)b[h]=dual(pos(u,h+3));
        V z=W(x-n*(2*rho));
        a=dual(z);gamma=dot(n,z);
    }
};
double gap(double a,double b,double c){return .5*(a+c-sqrt((a-c)*(a-c)+4*b*b));}
// Rounded centers with positive absolute error radii.
struct B{
    double x,e;
    B(double a=0.,double r=0.):x(a),e(r){}
    double lo() const{return x-e;}
    double hi() const{return x+e;}
};
B ball(double x,double e){return B(x,1.00000000000002*e+1.e-15*abs(x)+1.e-265);}
B operator+(B a,B b){return ball(a.x+b.x,a.e+b.e);}
B operator-(B a,B b){return ball(a.x-b.x,a.e+b.e);}
B operator*(B a,B b){return ball(a.x*b.x,(abs(a.x)+a.e)*b.e+abs(b.x)*a.e);}
B inv(B a){return ball(1./a.x,(a.e/a.x)/(a.x-a.e));}
struct T{B x,y,z; T(B x1,B y1,B z1):x(x1),y(y1),z(z1){} T(V x1,double r=0.):x(x1.x,r),y(x1.y,r),z(x1.z,r){}};
T operator+(T a,T b){return {a.x+b.x,a.y+b.y,a.z+b.z};}
T operator-(T a,T b){return {a.x-b.x,a.y-b.y,a.z-b.z};}
T operator*(T a,B b){return {a.x*b,a.y*b,a.z*b};}
B dot(T a,T b){return a.x*b.x+a.y*b.y+a.z*b.z;}
T W(T x){return {x.x,x.y,x.z*B(.12,1.e-16)};}
B sq(T a){return dot(a,a);}
bool positive(B a,B b,B c,double &margin){
    if(!(a.lo()>0 && c.lo()>0))return false;
    B d=a*c-b*b;
    if(!(d.lo()>0))return false;
    margin=min(margin,d.lo());return true;
}
bool test(const Net&Q,State &s,bool first){
    Frame f(Q);
    if(!(f.det>0 && abs(sq(f.n)-1.)<1.e-13))return false;
    T n(f.n,3.e-13),c(f.c),d(f.d);
    B E=sq(c),F=dot(c,d),G=sq(d),H(rho,1.e-16),K2(K*K,1.e-13);
    double tilt=0,margin=1.e8,kin=1.e8,support=1.e8,ytop=0,rad=0;
    for(int t=0;t<Q.count();t++){
        int u=t;
        const double*x=Q[u];
        constexpr double eps=2.e-8;
        T P(pos(x,0),eps),A(pos(x,1),eps),D(pos(x,2),eps);
        s.visits++;
        if(first && u<Q.stride[0]){
            B r=sq(P);rad=max(rad,r.hi());
            if(!(r.hi()<1.657*1.657-1.e-10))return false;
        }
        B l=dot(c,A)*2-E,m=dot(c,D)+dot(d,A)-F,r=dot(d,D)*2-G;
        B det=l*r-m*m;
        if(!(l.lo()>0 && r.lo()>0 && det.lo()>1.e-8))return false;
        margin=min(margin,det.lo());
        B x0=dot(n,A),y0=dot(n,D);
        B t2=(r*x0*x0-m*x0*y0*2+l*y0*y0)*inv(det);
        if(!(t2.hi()<.62))return false;
        tilt=max(tilt,t2.hi());
        T Z=W(P)-A*f.a.u-D*f.a.v;
        B supporti=dot(n,Z-W(n)*H);
        if(!(supporti.lo()>0))return false;
        support=min(support,supporti.lo());
        B yi=sq(Z-W(n)*(H*2)-n*f.gamma);
        ytop=max(ytop,yi.hi());
        auto R=[&](int j){return T(pos(x,j+3),eps)-A*f.b[j].u-D*f.b[j].v;};
        T a=R(0),b=R(1),h=R(2);
        B aa=sq(a),ab=dot(a,b),ah=dot(a,h),bb=sq(b),bh=dot(b,h),hh=sq(h);
        B k=K2*det;
        if(!positive(k*l-(r*aa-m*ab*2+l*bb),k*m-(r*ab-m*(ah+bb)+l*bh),
                     k*r-(r*bb-m*bh*2+l*hh),kin))return false;
    }
    double d2=2*(1-sqrt(1-tilt))+1.e-12;
    double rest=support-sqrt(d2*(ytop+1.e-13))-d2*max(0.,rho+.5*f.gamma)-1.e-10;
    if(!(rest>0))return false;
    s.m[0]=min(s.m[0],margin);s.m[1]=min(s.m[1],kin);s.m[2]=min(s.m[2],rest);
    s.m[6]=max(s.m[6],tilt);s.m[7]=max(s.m[7],rad);
    return true;
}
int choose(const Net&Q){
    double w[3]={};
    for(int a=0;a<3;a++)for(int p=0;p<2;p++)for(int q=0;q<2;q++){
        int b=(a+1)%3,c=(a+2)%3;
        int z=p*(Q.len[b]-1)*Q.stride[b]+q*(Q.len[c]-1)*Q.stride[c];
        auto i=Q[z],j=Q[z+(Q.len[a]-1)*Q.stride[a]];
        double e=0;
        for(int u=0;u<6;u++){
            V x=pos(i,u),y=pos(j,u);
            e+=sq(x-y)/((u<3?.05:2)+sq(x)+sq(y));
        }
        w[a]=max(w[a],e);
    }
    return max_element(w,w+3)-w;
}
void visit(const Net&Q,int depth,bool init,State &s){
    s.tries++;s.m[8]=max(s.m[8],double(depth));
    if(test(Q,s,init)){s.leaves++;return;}
    if(depth>=18 || s.tries>50000){s.miss++;return;}
    int a=choose(Q);
    Net p(Q.len[0],Q.len[1],Q.len[2]),q(Q.len[0],Q.len[1],Q.len[2]);
    Q.halve(a,p,q);
    visit(p,depth+1,init,s);
    visit(q,depth+1,init&&a!=0,s);
}
extern "C" void apply(double *data,int r,double *out){
    Net q(9,29,r);
    copy_n(data,q.data.size(),q.data.begin());
    State s;
    visit(q,0,true,s);
    s.m[9]=s.tries;s.m[10]=s.leaves;s.m[11]=s.miss;s.m[12]=s.visits;
    copy_n(s.m,13,out);
}

"""

def main():
    part=int(os.environ["SECTION"]);st=time.monotonic()
    Path("enclose.cpp").write_text(kernel)
    subprocess.run(["g++","-std=c++17","-O3","-ffp-contract=off","-fno-fast-math","-march=native","-shared","-fPIC","enclose.cpp","-o","net.so"],check=True)
    lib=ctypes.CDLL("./net.so");fn=lib.apply
    pt=np.ctypeslib.ndpointer(dtype='float64',flags='C_CONTIGUOUS')
    fn.argtypes=[pt,ctypes.c_int,pt];fn.restype=None
    x,y,U,V,wt,seam=prepare()
    np.savez_compressed("coupled-state.npz",x=x,y=y,U=U,V=V,wt=wt,seam=seam)
    arc=angles()
    results=[]
    for side,(r,pos) in enumerate(((x,U),(y,V))):
        for j in range(part,len(r)-1,4):
            u,w=radial(r,pos,j,side,V,seam)
            A=np.empty((9,29,len(w),19))
            for l,(b,S,T) in enumerate(arc):
                A[:,:,:,18]=wt[:,None,None]*b[None,:,None]*w[None,None,:]
                for z in range(6):
                    R=T if z in (2,4) else S
                    for k in range(3):
                        A[:,:,:,z*3+k]=R[k%2]@u[:,:,z,k].transpose(0,2,1)
                assert np.all(np.isfinite(A)) and np.max(abs(A[:,:,:,:18]))<100. and A[:,:,:,18].min()>1.e-12 and A[:,:,:,18].max()<1.e8
                a=np.empty(13);fn(A,len(w),a)
                results.append([side,j,l,a.tolist()])
                if a[11]:print('MISSING',results[-1],flush=True)
            print('PATCH',side,j,round(time.monotonic()-st,2),np.array([v[3] for v in results[-len(arc):]])[:,9:].sum(axis=0).tolist(),flush=True)
            Path('coupled-progress.json').write_text(json.dumps(results))
    h=np.array([x[3] for x in results])
    summary=dict(count=len(h),minimum=h[:,:3].min(axis=0).tolist(),maximum=h[:,6:9].max(axis=0).tolist(),sums=h[:,9:].sum(axis=0).tolist())
    print("FULL_HULL",json.dumps(summary),flush=True)
    Path("coupled-report.json").write_text(json.dumps(dict(summary=summary,results=results)))
    print('FINISHED_COUPLED',len(h),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest(),flush=True)
if __name__=='__main__':main()
