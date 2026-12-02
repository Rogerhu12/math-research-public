"""Check the exact three signed Gram entries of alternative finite .280 ports read from the original changed-rim integration."""
import argparse,json,hashlib
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from keep_macro_cartesian_jets import K,R,outward
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def physical_w(r,coef):
    u=r/R;w0=K*r*(1-Q(2,3)*u**2+Q(1,5)*u**4);w=w0
    wins=[(50,250),(100,280),(100,280),(18,100),(150,285),(200,285),(30,160),(65,220),(45,120),(120,200),(200,250),(30,70),(240,285)]
    for j,(l,h) in enumerate(wins):
        l,h=Q(l,1000),Q(h,1000)
        if l<r<h:
            t=(r-l)/(h-l);val=Q(float.fromhex(coef[j]))*(4*t*(1-t))**3
            w+=-w0*val if j==1 else val
    return w
def laurent(vals,ks,sgn,der=0):
    d=2*max(Q(x).denominator for x in vals);n=int(max(ks));re=np.zeros(2*n+1,dtype=object);im=re.copy()
    for z,m in zip(vals,ks):
        m=int(m);x=int(Q(z)*d/(2 if m else 1))
        if not m:re[n]=x if not der else 0
        elif (sgn,der)==(0,0):re[n-m]=re[n+m]=x
        elif (sgn,der)==(1,0):im[n-m]=x;im[n+m]=-x
        elif sgn==0:im[n+m]=m*x;im[n-m]=-m*x
        else:re[n+m]=re[n-m]=m*x
    return re,im,d
def dd(a,b):
    terms=[]
    for (x,y,p),(u,v,q) in zip(a,b):
        terms.append((np.convolve(x,u)-np.convolve(y,v),np.convolve(x,v)+np.convolve(y,u),p*q))
    n=max(len(t[0]) for t in terms);den=max(p for _,_,p in terms);re=np.zeros(n,dtype=object);im=re.copy()
    for x,y,p in terms:
        h=(n-len(x))//2;re[h:h+len(x)]+=x*(den//p);im[h:h+len(y)]+=y*(den//p)
    return re,im,den
def norm(a,t):
    x,y,d=a;dd=d*t.denominator;re=x*t.denominator;re[len(re)//2]-=int(t.numerator*d);z=sum(abs(v) for v in re)+t.denominator*sum(abs(v) for v in y)
    return Q(z,dd)
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('integration','geometry','out'):p.add_argument('--'+n,type=Path,required=True)
    p.add_argument('--highest-odd',type=int,default=255);p.add_argument('--mode',choices=['position','integrated-tangent'],default='integrated-tangent');a=p.parse_args()
    doc=json.loads(a.integration.with_suffix('.json').read_bytes());assert sha(a.integration)==doc['arrays'] and sha(a.geometry)==doc['geometry']
    with np.load(a.integration) as z:c=z['coefficients'];r=Q(z['radius'].item())
    geo=json.loads(a.geometry.read_bytes());E=1+physical_w(r,geo['coefficients_hex'])**2;od=np.arange(1,a.highest_odd+1,2);ev=np.arange(2,a.highest_odd+2,2);ks=(od,od,np.r_[0,ev])
    used=c[[0,1,3]].copy()
    if a.mode=='integrated-tangent':
        k=np.arange(1,len(c[0]));used[0,1:]=c[2,1:]/(1j*k[:,None])
    def coeff(p,m,coord):
        t=np.array([-2*x.imag if coord==1 else (2 if f else 1)*x.real for f,x in zip(m,p[m,coord])]);return t
    rows=[[coeff(row,mm,q) for q,mm in enumerate(ks)] for row in used];v=[laurent(x,mm,j==1) for j,(x,mm) in enumerate(zip(rows[1],ks))];t=[laurent(x,mm,j==1,1) for j,(x,mm) in enumerate(zip(rows[0],ks))]
    A=norm(dd(v,v),E)/E;B=norm(dd(v,t),Q(0))/r;C=norm(dd(t,t),r*r)/(r*r)
    # sqrt(E)>=1; the mixed bound uses the smaller denominator r.
    U=max(A+B,C+B);jets=np.stack([np.concatenate(row) for row in rows])
    arr=a.out.with_suffix('.npz');np.savez_compressed(arr,odd=od,even=ev,radius=float(r),jets=jets)
    out=dict(source=sha(Path(__file__)),integration=sha(a.integration),geometry=sha(a.geometry),arrays=sha(arr),raw=doc['raw'],radius=str(r),direction=a.mode,highest_odd=int(od[-1]),highest_even=int(ev[-1]),entry_l1_upper=list(map(lambda v:outward(v,True),(A,B,C))),spectral_upper=outward(U,True),scope='Finite material rim defined by three laboratory trigonometric rows. Its Gram bound is exact coefficient arithmetic; it does not enclose distance to the infinite-dimensional R232 jet.')
    a.out.write_text(json.dumps(out,indent=2)+'\n');print(out)
if __name__=='__main__':main()
