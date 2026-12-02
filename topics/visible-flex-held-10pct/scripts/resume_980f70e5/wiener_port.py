"""Certified Fourier arithmetic for the arclength-normalized analytic cap and cone terminal jet."""
import argparse,json,math
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from arc_port_jet import sha

N=512
P=150
S=1<<P
K=16
def ceil(x):return -((-x.numerator)//x.denominator)
def roundq(q):return (2*q.numerator+q.denominator)//(2*q.denominator)
def pack(a,byte):
    pos=b''.join(max(0,x).to_bytes(byte,'little') for x in a)
    neg=b''.join(max(0,-x).to_bytes(byte,'little') for x in a)
    return int.from_bytes(pos,'little')-int.from_bytes(neg,'little')
def conv(a,b):
    if not any(a) or not any(b):return [0]*(len(a)+len(b)-1)
    n=len(a)+len(b)-1
    bits=max(map(abs,a)).bit_length()+max(map(abs,b)).bit_length()+min(len(a),len(b)).bit_length()+3
    w=(bits+7)//8
    offset=(1<<(8*w-1))
    bias=int.from_bytes(offset.to_bytes(w,'little')*n,'little')
    prod=(pack(a,w)*pack(b,w)+bias).to_bytes(n*w,'little')
    return [int.from_bytes(prod[k:k+w],'little')-offset for k in range(0,len(prod),w)]

class Ball:
    def __init__(self,r,i,err=0):
        self.r=r;self.i=i;self.err=Q(ceil(Q(err)*S),S)
        self.size=Q(sum((K+abs(j-N))**2*(abs(x)+abs(y)) for j,(x,y) in enumerate(zip(r,i))),K*K*S)
    @property
    def norm(self):return self.size+self.err
    def center(self):return Ball(self.r,self.i)
    def __neg__(self): return Ball([-x for x in self.r],[-x for x in self.i],self.err)
    def __add__(self,y):
        if not isinstance(y,Ball):y=scalar(y)
        return Ball([a+b for a,b in zip(self.r,y.r)],[a+b for a,b in zip(self.i,y.i)],self.err+y.err)
    __radd__=__add__
    def __sub__(self,y):return self+(-y)
    def __rsub__(self,y):return (-self)+y
    def scale(self,q):
        q=Q(q)
        o=[[],[]];e=0
        for v,w in zip((self.r,self.i),o):
            for j,t in enumerate(v):
                raw=t*q.numerator;n=(2*raw+q.denominator)//(2*q.denominator);w.append(n)
                e+=(K+abs(j-N))**2*abs(raw-n*q.denominator)
        return Ball(*o,self.err*abs(q)+Q(e,K*K*S*q.denominator))
    def __mul__(self,y):
        if not isinstance(y,Ball):return self.scale(y)
        rr=conv(self.r,y.r);ii=conv(self.i,y.i);ri=conv(self.r,y.i);ir=conv(self.i,y.r)
        out=[[],[]];lost=0
        for j,(u,v,w,t) in enumerate(zip(rr,ii,ri,ir)):
            k=j-2*N
            for raw,axis in ((u-v,0),(w+t,1)):
                new=0
                if abs(k)<=N:
                    new=(raw+S//2)//S;out[axis].append(new)
                lost+=(K+abs(k))**2*abs(raw-S*new)
        return Ball(*out,self.err*y.norm+self.size*y.err+Q(lost,K*K*S*S))
    __rmul__=__mul__
    def primitive(self):
        # The operand is even with zero true mean; choose the odd primitive vanishing at zero.
        assert not any(self.i) and self.r==self.r[::-1]
        out=[];err=Q(0)
        for j,v in enumerate(self.r):
            k=j-N;q=-Q(v,k) if k else Q(0);n=roundq(q);out.append(n)
            err+=abs(q-n)*(K+abs(k))**2/(K*K*S)
        return Ball([0]*len(out),out,self.err+err)
    def derivative_center(self):
        assert self.err==0
        return Ball([-(i-N)*z for i,z in enumerate(self.i)],[(i-N)*z for i,z in enumerate(self.r)])

def scalar(v):
    q=Q(v)*S;n=roundq(q);r=[0]*(2*N+1);r[N]=n
    return Ball(r,[0]*len(r),abs(q-n)/S)
def realpoly(modes,vals,sin,degree=0):
    r=[0]*(2*N+1);i=r.copy();err=Q(0)
    for k,v0 in zip(modes,vals):
        k=int(k);v=Q(float(v0))
        for sign in ((1,-1) if k else (1,)):
            f=sign*k
            z=v*f**degree/(2 if k else 1)
            base=(degree+(-sign if sin else 0))%4
            if base>=2:z=-z
            n=roundq(z*S);(i if base%2 else r)[N+f]+=n
            err+=abs(z-Q(n,S))*(K+k)**2/(K*K)
    return Ball(r,i,err)
def inv(a,root=False):
    # A sampled approximation is used only to initialize the exact residual proof below.
    assert not any(a.i) and a.r==a.r[::-1]
    count=1
    while count<8*N:count*=2
    f=np.zeros(count);js=np.arange(-N,N+1);f[js%count]=[float(Q(t,S)) for t in a.r]
    v=np.fft.ifft(f).real*count
    assert np.min(v)>0
    g=np.fft.fft(1/np.sqrt(v) if root else 1/v).real/count
    Y=Ball([roundq(Q(float(g[abs(j)]))*S) for j in js],[0]*len(js))
    one=scalar(1);ac=a.center()
    for _ in range(3):
        if root:Y=(Y*(3-ac*Y*Y)).scale(Q(1,2)).center()
        else:Y=(Y*(2-ac*Y)).center()
    defect=(one-(a*Y*Y if root else a*Y)).norm
    assert defect<1 and sum(Y.r)>0
    # AY=1-e or AY^2=1-e; the binomial tail for (1-e)^(-1/2) is bounded by the geometric tail.
    # AY^2 near one, real nonvanishing Y, and Y(0)>0 select the positive branch everywhere.
    return Ball(Y.r,Y.i,Y.size*defect/(1-defect))
def dot(a,b):return sum((x*y for x,y in zip(a,b)),scalar(0))
def cross(a,b):return [a[(j+1)%3]*b[(j+2)%3]-a[(j+2)%3]*b[(j+1)%3] for j in range(3)]
def times(a,b):return [a*x for x in b]
def plus(a,b):return [x+y for x,y in zip(a,b)]
def center_mean(a):
    t=scalar(Q(a.r[N],S));t.err+=a.err
    return t
def signed(value):
    return math.nextafter(float(value),math.inf)
def main():
    global N
    p=argparse.ArgumentParser(description=__doc__)
    for x in ('raw','port','out'): p.add_argument('--'+x,type=Path,required=True)
    p.add_argument('--order',type=int,default=640)
    a=p.parse_args();N=a.order;d=json.loads(a.raw.read_bytes());meta=json.loads(a.port.with_suffix('.json').read_bytes())
    assert sha(a.raw)==meta['raw'] and sha(a.port)==meta['array']
    with np.load(a.port) as z:
        Pjet=z['jets'];po,pe=z['odd'],np.r_[0,z['even']];R=Q(float(z['radius']));W=Q(float(z['slope']))
    assert max(pe)<N and R==Q(float.fromhex(d['R_hex'])) and W==Q(float.fromhex(d['W_hex']))
    oo,ee=d['odd'],[0]+d['even'];hx=float.fromhex
    vals=[list(map(hx,d['x_odd_cos_hex'])),list(map(hx,d['y_odd_sin_hex'])),list(map(hx,[d['z_mean_hex']]+d['z_even_cos_hex']))]
    def raw(n):return [realpoly(f,z,j==1,n) for j,(f,z) in enumerate(zip((oo,oo,ee),vals))]
    g,t,q,j=[raw(n) for n in range(4)];D=cross(t,q);h2=dot(t,t);hI=inv(h2,True);h=h2*hI;H=dot(D,D);HI=inv(H);Dinv=inv(H,True)
    mu=center_mean(h);muI=inv(mu);qp=(h*muI-1).primitive()
    T=times(hI,t);B=times(Dinv,D);normalF=cross(B,T)
    kap=H*Dinv*hI*hI*hI;ki=inv(kap);tau=dot(D,j)*HI
    kp=kap*(dot(D,cross(t,j))*HI-3*dot(t,q)*hI*hI)
    aa=-muI*ki;E=scalar(1+W*W);EI=inv(E,True)
    arg=E-aa*aa;bi=-inv(arg,True);bb=arg*bi
    ap=kp*ki*ki*hI;bp=-aa*ap*bi
    v=plus(times(aa,normalF),times(bb,B))
    vt=plus(T,plus(times(ap-bb*mu*tau,normalF),times(bp+aa*mu*tau,B)))
    nn=times(EI,plus(times(bb,normalF),times(-aa,B)))
    M=dot(nn,vt)
    # C=R mu k b/sqrt(E) is strictly negative; use known reciprocals, including sign.
    ci=Q(1,R)*muI*ki*bi*E*EI
    U=times(M*M*ci,nn)
    ctr=[scalar(0),scalar(0),scalar(vals[2][0])]
    X=[c+R*muI*(v-c) for c,v in zip(ctr,g)]
    vel=mu*hI
    # Exact implicit derivative theta_psi=h/mu and its reciprocal for the first and second jets.
    velpsi=-mu*dot(t,q)*hI*hI*hI
    out=[]
    for k,vec in enumerate([X,v,U]):
        limits=[]
        segs=np.split(Pjet[k],[len(po),2*len(po)])
        for ax,(fr,co) in enumerate(zip((po,po,pe),segs)):
            degree=5;v0=realpoly(fr,co,ax==1);ans=v0;pw=scalar(1)
            for ind in range(1,degree+1):
                pw=pw*qp
                ans=ans+(pw*realpoly(fr,co,ax==1,ind)).scale(Q(1,math.factorial(ind)))
            z=int(max(fr))*qp.norm
            assert z<1
            ans.err+=v0.norm*z**(degree+1)/math.factorial(degree+1)/(1-z/(degree+2))
            dif=vec[ax]-ans
            def bound(order):
                return Q(sum(abs(j-N)**order*(abs(x)+abs(y)) for j,(x,y) in enumerate(zip(dif.r,dif.i))),S)+K**order*dif.err
            vbound=bound(0)
            d1=vel.norm*bound(1)
            d2=vel.norm**2*bound(2)+vel.norm*velpsi.norm*bound(1)
            limits.append([signed(t) for t in (vbound,d1,d2)])
        out.append([signed(sum(Q(v[c]) for v in limits)) for c in range(3)])
    rec=dict(source=sha(Path(__file__)),raw=sha(a.raw),port=sha(a.port),limit=N,precision=P,
             wiener_scale=K,mu_bounds=[math.nextafter(float(Q(mu.r[N],S)-mu.err),-math.inf),signed(Q(mu.r[N],S)+mu.err)],
             phase_norm=signed(qp.norm),terminal_difference_L1_by_radial_and_angular_order=out)
    a.out.write_text(json.dumps(rec,indent=2)+'\n');print(rec,flush=True)
if __name__=='__main__':main()
