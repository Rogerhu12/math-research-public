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

def loadbody():
    a,s,_=[16524547854,"91ac572bf1b70370ad9b54c281f49664489ed8f3e0485bb31ea11bffd11f6da8",672]
    z=get_file(a,s).read("coupled-state.npz")
    assert hashlib.sha256(z).hexdigest()=="6cb39d1e94dd2f24dd80c4ebfd13c1e4884abc0fd03c38b6334adf553cac0427"
    with np.load(io.BytesIO(z),allow_pickle=False) as f:
        return tuple(np.ascontiguousarray(f[k]) for k in ["x","y","U","V","wt","seam"])
def anchors(U):
    def sq(row,a):
        j=[1,0,-1,0]
        return sum(sum(exact(row[m,k])*j[(a*m-int(k==1))%4] for m in range(15))**2 for k in range(3))
    assert sq(U[0,0,0],0)>Q(13671,10000)**2
    assert sq(U[-1,0,0],0)<Q(7022,10000)**2
    i,dist=max(((i,sq(U[-1,i,0],1)) for i in range(len(U[0])-1)),key=lambda p:p[1])
    assert dist>Q(18027,10000)**2
    vals=[]
    for k in range(1,len(U[0])-1):
        for j in range(3):
            e=sq(U[0,k,1],j);g=sq(U[-1,k,1],j)
            vals.append((abs(e-g)/(e+g),k,j))
    m=max(vals)
    print("ANCHORS",i,dec(dist),m[1:],dec(m[0]),m[0]>Q(1,1000000),flush=True)
def trigs(n):
    from flint import arb,ctx
    ctx.prec=128
    def get(f):
        x=float(f)
        assert abs(f-arb(x))<arb('1e-15')
        return x
    z=[arb.pi()*(2*i)/n for i in range(n)]
    f=np.array([get(v.cos()) for v in z]);g=np.array([get(v.sin()) for v in z])
    ids=np.outer(np.arange(n//2+1),np.arange(15))%n
    return f[ids],g[ids]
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
#include <cmath>
#include <algorithm>
using namespace std;
struct M{double a,b,c;};
M operator+(M x,M y){return {x.a+y.a,x.b+y.b,x.c+y.c};}
M operator-(M x,M y){return {x.a-y.a,x.b-y.b,x.c-y.c};}
M operator*(M x,double t){return {x.a*t,x.b*t,x.c*t};}
double dot(const double*x,const double*y){return x[0]*y[0]+x[1]*y[1]+x[2]*y[2];}
int choose(int n,int i){int a=1;for(int j=1;j<=i;j++)a=a*(n-j+1)/j;return a;}
struct Stats{
    int miss=0,nodes=0,depth=0,flip=0;
    double rad=0,gap=1.e4,small=1.e4;
};
constexpr double eps=.00026;
bool pd(M p,double g){
    double a=p.a-g,c=p.c-g;
    return a>0 && c>0 && a*c-p.b*p.b>1.e-19;
}
void check(M*z,double*w,M ref,double gap,int lev,Stats&st){
    st.nodes++;st.depth=max(lev,st.depth);
    bool ok=true;
    for(int i=0;i<=16;i++){
        M err=z[i]-ref;
        if(!(pd(ref*eps+err,gap) && pd(ref*eps-err,gap))){ok=false;break;}
    }
    if(ok)return;
    if(lev==10){st.miss++;return;}
    M x[17],y[17],v[17];double a[17],b[17],u[17];
    copy_n(z,17,v);copy_n(w,17,u);
    for(int i=0;i<=16;i++){
        x[i]=v[0];y[16-i]=v[16-i];a[i]=u[0];b[16-i]=u[16-i];
        for(int j=0;j<16-i;j++){
            double sum=u[j]+u[j+1];
            v[j]=v[j]*(u[j]/sum)+v[j+1]*(u[j+1]/sum);
            u[j]=sum*.5;
        }
    }
    check(x,a,ref,gap,lev+1,st);check(y,b,ref,gap,lev+1,st);
}

extern "C" void scan(double*data,int nq,int n,double*wt,double*wr,double*out){
    double t[9],r[8],u[17]={},v[15]={};
    for(int i=0;i<9;i++)t[i]=choose(8,i)*wt[i];
    for(int i=0;i<n;i++)r[i]=choose(n-1,i)*wr[i];
    for(int i=0;i<9;i++)for(int j=0;j<9;j++)u[i+j]+=t[i]*t[j];
    for(int i=0;i<n;i++)for(int j=0;j<n;j++)v[i+j]+=r[i]*r[j];
    double wc[17];
    for(int i=0;i<17;i++)wc[i]=u[i]/choose(16,i);
    auto H=new M[nq][15][17]();
    Stats st;
    for(int k=0;k<nq;k++){
        for(int i=0;i<9;i++)for(int j=0;j<9;j++){
            double wt0=t[i]*t[j]/u[i+j];
            for(int a=0;a<n;a++)for(int b=0;b<n;b++){
                const double *x=data+((k*9+i)*n+a)*6,*y=data+((k*9+j)*n+b)*6;
                double w=wt0*(r[a]*r[b]/v[a+b]);
                M q={dot(x,y),dot(x,y+3),dot(x+3,y+3)};
                H[k][a+b][i+j]=H[k][a+b][i+j]+q*w;
            }
        }
    }
    for(int h=0;h<2*n-1;h++){
        double top=0;
        for(int j=0;j<nq;j++)top=max(top,H[j][h][0].a+H[j][h][0].c);
        st.rad=max(st.rad,top);
        double gap=eps*(top+1.e-6)*.00093+3.e-9;
        st.gap=min(st.gap,gap);
        for(int k=0;k<nq;k++){
            check(H[k][h],wc,H[k][h][0],gap,0,st);
            if(st.miss>200){st.flip=1;break;}
        }
        if(st.flip)break;
    }
    delete[] H;
    out[0]=st.miss;out[1]=st.nodes;out[2]=st.depth;out[3]=st.rad;out[4]=st.gap;out[5]=st.flip;
}

"""

def main():
    part=int(os.environ["SECTION"]);st=time.monotonic()
    Path("enclose.cpp").write_text(kernel)
    subprocess.run(["g++","-std=c++17","-O3","-ffp-contract=off","-fno-fast-math","-march=native","-shared","-fPIC","enclose.cpp","-o","net.so"],check=True)
    lib=ctypes.CDLL("./net.so");fn=lib.scan
    pt=np.ctypeslib.ndpointer(dtype='float64',flags='C_CONTIGUOUS')
    fn.argtypes=[pt,ctypes.c_int,ctypes.c_int,pt,pt,pt];fn.restype=None
    x,y,U,V,wt,seam=loadbody()
    assert min(wt)>.01 and max(wt)<16
    anchors(U)
    f,g=trigs(2048)
    results=[];count=0
    for side,(r,pos) in enumerate(((x,U),(y,V))):
        for j in range(part,len(r)-1,2):
            u,w=radial(r,pos,j,side,V,seam)
            A=np.empty((len(f),9,len(w),2,3))
            assert np.max(np.sum(abs(u[:,:,1:3]),axis=-1))<18
            assert w.min()>1.e-12 and w.max()<16
            for k in range(3):
                for i in range(2):
                    h=g if (k==1)!=bool(i) else f
                    A[:,:,:,i,k]=(h@u[:,:,1+i,k].reshape(-1,15).T).reshape(len(f),9,len(w))
            assert np.max(abs(A))<12
            a=np.empty(6);fn(A,len(f),len(w),wt,w,a)
            results.append([side,j,a.tolist()])
            count+=1
            if a[0]>0:print("MISSING",side,j,a.tolist(),flush=True)
            if j%22<2:print('PATCH',side,j,round(time.monotonic()-st,2),flush=True)
    h=np.array([v[-1] for v in results])
    summary=dict(count=count,unresolved=h[:,0].sum(),nodes=h[:,1].sum(),maximum=h.max(axis=0).tolist(),minimum=h.min(axis=0).tolist())
    print('FULL_GRAM',json.dumps(summary),flush=True)
    path=Path("coupled-report.json")
    path.write_text(json.dumps(dict(summary=summary,results=results))+'\n')
    print('FINISHED_COUPLED',count,hashlib.sha256(path.read_bytes()).hexdigest(),flush=True)
if __name__=='__main__':main()
