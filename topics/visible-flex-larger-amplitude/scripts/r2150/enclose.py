from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2142/fit.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:10158]
print(prefix+r'''
from flint import arb,arb_mat,ctx
from math import comb
import subprocess,ctypes
ctx.prec=320
def exact(x):
    a,b=float(x).as_integer_ratio()
    return arb(a)/b
eps=arb(2)**-52
def rnd(y):
    s=float(y)
    assert abs(y-exact(s)) < eps*abs(y)+arb(2)**-142, str(y)
    return s
def rndv(y):
    s=float(y)
    assert abs(y-exact(s)) < eps, str(y)
    return s
def lin(a):
    return arb_mat([[exact(v) for v in x] for x in a])
def cosrow(i,n):
    return (arb.pi()*i/n).cos()
def card(t,x):
    prod=[arb(1)]
    for y in x:prod.append(prod[-1]*(t-y))
    a=arb(1)
    L=len(x)-1
    for j in range(L,-1,-1):
        prod[j]=prod[j]*a*((-1)**j)/(2 if j==L or not j else 1)
        a*=t-x[j]
    den=sum(prod[:-1])
    out=[p/den for p in prod[:-1]]
    assert sum(map(abs,out))<10
    return out
def bern(ww,s):
    return [w*comb(25,k)*s**k*(1-s)**(25-k) for k,w in enumerate(ww)]
def flatten(ww):
    n=48
    def inv(j):return 1/sum(bern(ww,(1+cosrow(j,n))/2))**2
    data=[inv(j) for j in range(n+1)]
    data[0]/=2;data[n]/=2
    C=[2*sum(data[j]*cosrow(j*i,n) for j in range(n+1))/n for i in range(n+1)]
    C[0]/=2;C[-1]/=2
    worst=arb(0)
    for i in range(241):
        x=cosrow(i,240)
        p=sum(c*cosrow(j*i,240) for j,c in enumerate(C))
        e=abs(p*sum(bern(ww,(1+x)/2))**2-1)
        assert e<arb(1)/200
        if e>worst:worst=e
    print("FLAT",float(worst))
def read_state(a,b,file,inner):
    raw=get_file(a,b).read(file)
    assert hashlib.sha256(raw).hexdigest()==inner
    with np.load(io.BytesIO(raw),allow_pickle=False) as f:
        return {k:f[k] for k in f.files}
fine=read_state(16564689306,"a47856ee74ce7b3d821fb64fd51acd26f9f6844bb4baee0ed6b137afd264fd9a","coupled-state.npz","49345ebbbfde43787fb829a5b826d60bd598e0c3d6b17297b9d8c816c88a93a4")
bases=read_state(16567381659,"7f31054ada06236aa203c5cd5dbae3db5b5651669caa11344d3593d2e7e98865","geometry-spaces.npz","244d228fa488a0916809c4bc3fa90e51de36609ea71279b5443eb98f0492b668")
assert not fine['U'][0].any() and told[0]==fine['t'][0]==0
assert fine['cfg'].tolist()[:3]==[59,57,32]
def times(slab,n):
    W=list(map(exact,wt[slab]))
    flatten(W)
    ta,tb=map(exact,[0,.25,.75,1][slab:slab+2])
    t1=list(map(exact,told));t2=list(map(exact,fine['t']))
    ref=np.zeros(141)
    ref[[26,27,44]]=1
    T=[ref]
    for i in range(n+1):
        z=(1-cosrow(i,n))/2
        row=bern(W,z)
        t=ta+(tb-ta)*z
        T.append([rndv(s/sum(row)) for s in row]+[0.]+list(map(rndv,card(t,t1)+card(t,t2))))
    T=np.ascontiguousarray(T)
    assert T.shape==(n+2,141)
    return T
def angles(n):
    out=np.empty((6,58,n+1))
    for j in range(58):
        for k in range(n+1):
            a=arb.pi()*(j*k)/(2*n)
            c,s=map(rndv,[a.cos(),a.sin()])
            out[:,j,k]=[c,s,c,-s,c,-s]
    return out
def convert(D,M,K,disk):
    # columns of the T-coefficient maps for each radial/angular derivative
    if not disk:
        a=[[int(i<l and (l-i)%2==1)*(1 if not i else 2)*l for l in range(D+1)] for i in range(D+1)]
        b=[[M*int(i==l) for l in range(D+1)] for i in range(D+1)]
        return arb_mat(a)*(2/exact(X)),arb_mat(b)
    s=max(M+2*(K-1),1)
    a=[[0]*K for i in range(s)]
    b=[[0]*K for i in range(s)]
    for j in range(K):
        # p(z)= sum_{u=0}^j binom(j,u) binom(j+m,j-u) (z-1)^(j-u) z^u
        for u in range(j+1):
            g=comb(j,u)*comb(j+M,j-u)
            for v in range(j-u+1):
                h=M+2*(u+v)
                if not h:continue
                A=g*comb(j-u,v)*(-1)**(j-u-v)
                L=h-1
                for w in range(L//2+1):
                    l=L-2*w
                    U=A*comb(L,w)*(1 if not l else 2)*(1<<(s-L))
                    a[l][j]+=h*U;b[l][j]+=M*U
    c=(arb(1)/(1<<s))/exact(geom.R)
    return arb_mat(a)*c,arb_mat(b)*c
def corrections(disk):
    out=np.zeros((6,58,114,120))
    for g,(D,M,K,V,r) in enumerate([(d,m,k,zinit.reshape(1,-1),0),(Do,Mo,Ko,zold,1),(59,57,32,fine['U'],17)]):
        start=0
        for h in range(3):
            for l in range(int(h!=2),M+1,2):
                L=bases[f'g{g}_m{l}']
                assert L.shape[0]==D+1+K and M<=57 and D<=59 and K<=32
                block=V[:,start:start+L.shape[1]];start+=L.shape[1]
                C=lin(block)*lin(L[D+1:] if disk else L[:D+1]).transpose()
                for a,P in enumerate(convert(D,l,K,disk)):
                    T=C*P.transpose()
                    out[3*a+h,l,r:r+len(V),:T.ncols()]=[[rnd(t) for t in x] for x in T.tolist()]
        assert start==V.shape[1]
    mass=float(abs(out).sum(axis=(1,3)).max())
    assert mass<3,mass
    print("CORRECTION_MASS",disk,mass,flush=True)
    return out.reshape(-1,120),mass
def physical_coeff(slab,disk,j,h,left):
    # physical derivatives from the true endpoint data, including the exact seam
    P=V0 if disk else U0
    p=np.zeros((6,26,27,6))
    A,B=map(exact,seam)
    for ti in range(27):
        s,t=(slab,ti) if ti<26 else (0,0)
        for l in range(26):
            for a in ([0,1] if l%2 else [2]):
                y0,d0,f0=map(exact,P[s,t,j,:,l,a])
                if not disk and j+2==len(xk):
                    y1,v,w=map(exact,V0[s,t,-1,:,l,a])
                    d1=A*v;f1=A*A*w+B*v
                else:y1,d1,f1=map(exact,P[s,t,j+1,:,l,a])
                c=h*f0/2
                i=(y1-y0)/h-d0-c;k=d1-d0-2*c;v=h*f1/2-c
                coeff=[d0,c,10*i-4*k+v,-15*i+7*k-2*v,6*i-3*k+v]
                p[a,l,ti,:5]=[rnd((u+1)*z) for u,z in enumerate(coeff)]
                if not l:continue
                if disk:
                    if not j:assert y0==0
                    p[a+3,l,ti,0]=rnd(l*y0/left) if j else 0.
                    p[a+3,l,ti,1:]=[rnd(l*z) for z in coeff]
                else:
                    p[a+3,l,ti,0]=rnd(l*y0)
                    p[a+3,l,ti,1:]=[rnd(l*h*z) for z in coeff]
    mass=float(abs(p).sum(axis=(1,3)).max())
    assert mass<120,(mass,disk,j)
    return p,mass
def radial_tables(disk,j,knots,h,left,u,v,n):
    Y=[];X0=[];X1=[]
    for i in range(n+1):
        z=(u+(1-cosrow(i,n))/2)/v
        r=left+h*z
        t=r/exact(knots[-1])
        if not disk:t=2*t-1
        A=[arb(1),t]
        for l in range(2,120):A.append(2*t*A[-1]-A[-2])
        Y.append(list(map(rndv,A)))
        R=[z**l for l in range(6)]
        X0.append(list(map(rndv,R)))
        if not disk:V=R
        elif j:V=[left/r]+[h*w/r for w in R[1:]]
        else:V=[arb(0)]+R[:5]
        X1.append(list(map(rndv,V)))
    return np.array(X0),np.array(X1),np.array(Y)

kernel=r"""
#include <math.h>
#include <stdlib.h>
double gram(const double* E,const double* G,long n,long nq){
    double res=0;
    for(long j=0;j<n;j++){
        double a=0,b=0,c=0;
        for(int i=0;i<3;i++){
            double x=E[i*n+j],y=E[(3+i)*n+j];
            a+=x*x;b+=x*y;c+=y*y;
        }
        long k=j%nq;
        a-=G[k];b-=G[nq+k];c-=G[2*nq+k];
        double e=a*a+2*b*b+c*c;
        if(!isfinite(e))return -1;
        if(e>res)res=e;
    }
    return sqrt(res);
}
"""
def machine():
    Path('gram.c').write_text(kernel)
    subprocess.run(['gcc','-std=c11','-O3','-march=native','-ffp-contract=off','-shared','-fPIC','gram.c','-lm','-o','gram.so'],check=True)
    f=ctypes.CDLL('./gram.so').gram
    f.argtypes=[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_long,ctypes.c_long]
    f.restype=ctypes.c_double
    return f
def sample_bound(P,C,T,Q,tab,gram):
    X0,X1,Y=tab
    nr=len(Y);nq=Q.shape[-1]
    A=np.zeros((6,58,141,nr))
    A[:3,:26,:27]=P[:3]@X0.T
    A[3:,:26,:27]=P[3:]@X1.T
    A[:,:,27:]=(C@Y.T).reshape(6,58,114,nr)
    B=np.ascontiguousarray(A.transpose(0,3,1,2)).reshape(-1,141)
    H=(B@T.T).reshape(6,nr,58,len(T))
    V=H[:,:,:,0]@Q
    ref=np.stack([(V[:3]**2).sum(axis=0),(V[:3]*V[3:]).sum(axis=0),(V[3:]**2).sum(axis=0)])
    ref=np.ascontiguousarray(ref)
    peak=0.
    for i in range(1,len(T),48):
        x=H[:,:,:,i:i+48].transpose(0,3,1,2).reshape(6,-1,58)
        z=np.ascontiguousarray(x@Q)
        e=gram(z.ctypes.data,ref.ctypes.data,z.size//6,nq*nr)
        assert e>=0
        peak=max(peak,e)
    return peak
def enclose(part):
    t0=time.monotonic()
    slab=part//4;disk=(part//2)%2;sub=part%2
    knots=yk if disk else xk
    print("DOMAIN",part,slab,disk,sub,len(knots),old[:6],flush=True)
    assert len(knots)==(225 if disk else 353)
    nr=72;nt=568;nq=128
    gram=machine()
    T=times(slab,nt);Q=angles(nq)
    C,cm=corrections(disk)
    report=[];largest=0.
    for j in range(sub,len(knots)-1,2):
        left=exact(knots[j]);h=exact(knots[j+1])-left
        v=1
        if disk and j:
            while h*8>left*v:v+=1
        scale=exact(knots[-1])
        assert h*(1 if disk else 2)/(2*scale*v)<arb(11)/1000,(j,h,scale)
        P,pm=physical_coeff(slab,disk,j,h,left)
        for u in range(v):
            tab=radial_tables(disk,j,knots,h,left,u,v,nr)
            val=sample_bound(P,C,T,Q,tab,gram)
            report.append([j,u,v,val,pm])
            if val>largest or not len(report)%10:
                print("GRID",slab,disk,j,u,v,val,pm,round(time.monotonic()-t0,2),flush=True)
            largest=max(largest,val)
        Path('coupled-progress.json').write_text(json.dumps(report)+'\n')
    mp=max(x[-1] for x in report)
    summary=[part,slab,disk,len(report),largest,mp,cm]
    Path('coupled-report.json').write_text(json.dumps(dict(summary=summary,cells=report))+'\n')
    print("CERTIFICATE",*summary,hashlib.sha256(Path("coupled-report.json").read_bytes()).hexdigest(),flush=True)
if __name__=="__main__":enclose(int(os.environ['SECTION']))
''',end="")
