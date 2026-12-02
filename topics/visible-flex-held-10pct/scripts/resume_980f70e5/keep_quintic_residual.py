"""Exact rational Fourier/quintic signed residuals and complex-velocity bounds on the complete shifted reference."""
import argparse,ctypes,json,math,subprocess,tempfile
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from keep_codazzi_collar import sha,read
from keep_angular_reference_boxes import pack
from keep_wide_rim_domain import expo
from radial_exact_periodic_collar import ONE,CAP

class Polynomial:
    product=None
    def __init__(self,coeff,d=1,phase=0):
        self.a=np.array(coeff,dtype=object);self.d=d;self.phase=phase;self.m=(self.a.shape[1]-1)//2
        # Reducing common factors controls the purely radial exact denominators.
        g=d
        for z in self.a.flat:
            g=math.gcd(g,int(z))
            if g==1:break
        if g>1:self.a//=g;self.d//=g
    @classmethod
    def init(cls,coeff,ph=0):
        a=np.asarray(coeff,dtype=object);v=[Q(z) for z in a.flat];d=math.lcm(*[q.denominator for q in v]);return cls(np.array([q.numerator*(d//q.denominator) for q in v],dtype=object).reshape(a.shape),d,ph)
    def __neg__(a):return Polynomial(-a.a,a.d,a.phase)
    def __add__(a,b):
        if not isinstance(b,Polynomial):b=Polynomial.init([[b]])
        assert a.phase==b.phase;m=max(a.m,b.m);d=math.lcm(a.d,b.d);z=np.zeros((max(len(a.a),len(b.a)),2*m+1),dtype=object)
        for p in (a,b):z[:len(p.a),m-p.m:m+p.m+1]+=p.a*(d//p.d)
        return Polynomial(z,d,a.phase)
    __radd__=__add__
    def __sub__(a,b):return a+(-b)
    def __rsub__(a,b):return -a+b
    def __mul__(a,b):
        if not isinstance(b,Polynomial):
            q=Q(b);return Polynomial(a.a*q.numerator,a.d*q.denominator,a.phase)
        ar,br=a.a,b.a;nr=len(ar)+len(br)-1;ng=2*(a.m+b.m)+1
        if not a.m or not b.m:
            aa,bb=(ar,br) if not a.m else (br,ar);z=np.zeros((nr,ng),dtype=object)
            for i,c in enumerate(aa[:,0]):
                if c:z[i:i+len(bb)]+=bb*c
        else:
            bits=max(abs(int(x)) for x in ar.flat).bit_length()+max(abs(int(x)) for x in br.flat).bit_length()+min(ar.size,br.size).bit_length()+3;nb=(bits+7)//8;d=1<<(8*nb);h=d//2
            left,right=pack(ar,ng,nb),pack(br,ng,nb);c=Polynomial.product(left,right);L=nr*ng;mod=1<<(8*nb*L) if c<0 else 0;buf=(c+mod).to_bytes(L*nb,'little');carry=0;zz=[]
            for j in range(L):
                t=int.from_bytes(buf[j*nb:(j+1)*nb],'little')+carry;x=(t+h)%d-h;carry=(t-x)//d;zz.append(x)
            z=np.array(zz,dtype=object).reshape(nr,ng)
        return Polynomial(-z if a.phase and b.phase else z,a.d*b.d,(a.phase+b.phase)%2)
    __rmul__=__mul__
    def dx(a):return Polynomial([j*a.a[j] for j in range(1,len(a.a))],a.d,a.phase)
    def da(a):return Polynomial(a.a*np.arange(-2*a.m,2*a.m+1,2,dtype=object)*(-1 if a.phase else 1),a.d,1-a.phase)

def metric(R,W,windows,lo,hi):
    x=Polynomial.init([[hi],[lo-hi]]);u=x*(1/R);u2=u*u;base=(15*W/8)*u*(1-Q(2,3)*u2+Q(1,5)*u2*u2);wp0=(15*W/(8*R))*(1-u2)*(1-u2);w=base;wp=wp0
    for k,l,h,a in windows:
        if hi<=l or lo>=h:continue
        assert l<=lo<=hi<=h;t=(x-l)*(1/(h-l));g=t*(1-t);b=64*g*g*g;bd=(192/(h-l))*g*g*(1-2*t)
        if k=='relative':b,bd=-base*b,-(wp0*b+base*bd)
        w=w+a*b;wp=wp+a*bd
    return x,1+w*w,x*w*wp

def field(y,dy,i,dr,ph):
    # Inverse of the value/derivative Hermite matrix at 0, 1/2 and 1.
    mat=np.array([[1,0,0,0,0,0],[0,1,0,0,0,0],[-23,-6,16,-8,7,-1],[66,13,-32,32,-34,5],[-68,-12,16,-40,52,-8],[24,4,0,16,-24,4]],dtype=object)
    rows=[]
    for j in (i,i+1,i+2):
        for data,scale in ((y[j,ph],1),(dy[j,ph],dr)):
            a=[Q(z)*scale for z in data];rows.append([(-v if ph else v) for v in a[:0:-1]]+a)
    return Polynomial.init(mat@np.array(rows,dtype=object),ph)

def main(a):
    raw=read(a.raw);geo=read(a.geometry);assert sha(a.raw)=='ddd20b9ffa6c0ee9a266bb3f171a96097f0959af451ee129bf86ade1a553b0c3' and sha(a.geometry)=='80c24803e6f149743bd1f71e247acb3478ae9266e8fd1cc58f1984fb87ad3f30'
    z=np.load(a.ref);rr=list(map(Q,z['rational']));y=z['y'];dy=z['dy'];assert y.shape==dy.shape and y.shape in ((len(rr),2,225),(len(rr),2,385)) and all(float(r)==word for r,word in zip(rr,z['r']))
    R,W=(Q(float.fromhex(raw[k])) for k in ('R_hex','W_hex'));windows=[(k,Q(l),Q(h),Q(v)) for k,l,h,v in geo['macro_affine']['windows']];tmp=tempfile.TemporaryDirectory();lib=Path(tmp.name)/'mul.so';src=Path(__file__).with_name('keep_kronecker_product.c');subprocess.run(['cc','-O2','-fPIC','-shared',str(src),'-lgmp','-o',str(lib)],check=True);mul=ctypes.CDLL(str(lib)).keep_unsigned_product;mul.argtypes=[ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_void_p,ctypes.c_size_t];mul.restype=ctypes.c_int
    def exact_product(x,y):
        ax,ay=abs(x),abs(y);bx=ax.to_bytes(1+ax.bit_length()//8,'little');by=ay.to_bytes(1+ay.bit_length()//8,'little');n=len(bx)+len(by);out=ctypes.create_string_buffer(n);assert mul(bx,len(bx),by,len(by),out,n)==1;z=int.from_bytes(out.raw,'little');return -z if (x<0) != (y<0) else z
    Polynomial.product=staticmethod(exact_product)
    coef=None
    if a.multiplier:
        original=read(a.multiplier)
        assert sha(a.multiplier)=='547de1aabaf8c332e9d3fb306a989948924135254bda860f63773b01b049dc99' and original['base']==sha(a.raw) and original['strip']=='3/40'
        words=[int(v) for v in original['signed_nonnegative_numerators']]
        assert len(words)-1<=y.shape[2]-1 and original['largest_raw_frequency']==2*(len(words)-1)
        coef=Polynomial([list(reversed(words[1:]))+words],int(original['coefficient_denominator']))
    wt=[]
    for alpha in [Q(k,400) for k in range(30,0,-1)]:
        x=ONE;e=expo(alpha);EW=[];SW=[];CW=[]
        for j in range(6*(y.shape[2]-1)+1):
            inv=ONE/x;EW.append(x.r);SW.append((x.r-inv.l+1)//2);CW.append((x.r+inv.r+1)//2);x=x*e
        wt.append((EW,SW,CW))
    bank=a.out.open('w');idx=a.cells or range((len(rr)-1)//2)
    for k in idx:
        i=2*k;hi,mid,lo=rr[i:i+3];dr=lo-hi;assert 2*mid==lo+hi;r,E,q=metric(R,W,windows,lo,hi);E2=E*E;qe=E*q;b=field(y,dy,i,dr,0);v=field(y,dy,i,dr,1);bp,vp=b.da(),v.da();b2=b*b;v2=v*v
        def weighted(mag,den,full):
            # Nonnegative Fourier modes suffice for both signed parity classes.
            ks=[2*j for j in range(len(mag))];den*=CAP
            def ceil(v):return -((-v*10**16)//den)
            ans=[]
            for ew,sw,cw in wt:
                total=sum(v*ew[n] for v,n in zip(mag,ks));qq=[ceil(total)]
                if full:qq.extend([ceil(sum(v*ew[n]*n for v,n in zip(mag,ks))),ceil(total-mag[0]*CAP),ceil(sum(v*sw[n] for v,n in zip(mag,ks))),ceil(sum(v*cw[n] for v,n in zip(mag,ks)))])
                ans.append(qq)
            return ans
        def norms(p):
            mag=[sum(abs(z) for z in p.a[:,p.m+j])*(2 if j else 1) for j in range(p.m+1)]
            return weighted(mag,p.d,True)
        def residual(terms):
            # Separate large purely radial metric multipliers until summing a single angular mode.
            # This preserves the exact signed cancellation, with storage linear in radial degree.
            m=max(p.m for f,p in terms);d=math.lcm(*(f.d*p.d for f,p in terms))
            n=max(len(f.a)+len(p.a)-1 for f,p in terms);mag=[]
            factors=[(f.a[:,0]*(d//(f.d*p.d)),p) for f,p in terms]
            for j in range(m+1):
                coeff=np.zeros(n,dtype=object)
                for f,p in factors:
                    if j<=p.m:
                        ar=np.convolve(f,p.a[:,p.m+j]);coeff[:len(ar)]+=ar
                mag.append(sum(abs(v) for v in coeff)*(2 if j else 1))
            return weighted(mag,d,False)
        data=[norms(b),norms(v)]
        ab=b*vp-v*bp;av=v*vp;ag=b*bp
        if coef is not None:ab, av, ag=coef*ab,coef*av,coef*ag
        data.append(residual([(E2,r*(b.dx()*(1/dr))+ab),(E,b*v2),(256*q,b*b2)]))
        data.append(residual([(E2,r*(v.dx()*(1/dr))-av+v),(-qe,256*ag+v),(E,v*v2),(256*q,v*b2)]))
        del ab,av,ag
        mean=b.a[0,b.m]-sum(abs(z) for z in b.a[1:,b.m]);print(json.dumps([k,str(Q(mean,b.d)),data],separators=(',',':')),file=bank,flush=True)
        del r,E,q,E2,qe,b,v,bp,vp,b2,v2
    bank.close();tmp.cleanup()
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('raw','geometry','ref','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--multiplier',type=Path);p.add_argument('--cells',type=int,nargs='+');main(p.parse_args())
