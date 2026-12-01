"""Certify the continuous Euclidean Hessian of a fixed nodal q151 scalar height."""
import argparse,hashlib,json,math
from fractions import Fraction as F
from bisect import bisect_left,bisect_right
from pathlib import Path
import numpy as np
from annulus_lobatto import Annulus,Q,fl,R,SOURCES,digest
from bernstein_laurent import Poly,angular_height,mean_slope

BI=1<<90
def log_reduced(z):
    x=(z-1)/(z+1)
    assert 0<=x<=F(1,3)
    lo=BI*x.numerator//x.denominator;hi=(BI*x.numerator+x.denominator-1)//x.denominator
    ql=lo*lo//BI;qh=(hi*hi+BI-1)//BI
    a,b=lo,hi;low=high=0
    for n in range(1,70,2):
        low+=a//n;high+=(b+n-1)//n
        a=a*ql//BI;b=(b*qh+BI-1)//BI
    return F(2*low,BI),F(2*high+1,BI)
LOG2=log_reduced(F(2))
def log_bounds(x):
    d=x.numerator.bit_length()-x.denominator.bit_length();s=x/(F(2)**d)
    if s<1:d-=1;s*=2
    a,b=log_reduced(s);c,d2=LOG2
    return a+min(d*c,d*d2),b+max(d*c,d*d2)

def split(c,t):
    w=list(c);lo=[];hi=[]
    while w:
        lo.append(w[0]);hi.append(w[-1]);w=[(1-t)*x+t*y for x,y in zip(w,w[1:])]
    return lo,hi[::-1]

def sub(c,l,u):
    if l:c=split(c,l)[1];u=(u-l)/(1-l)
    return split(c,u)[0] if u<1 else c

def radial_coeffs(p,left,ns,idx):
    n=len(p.a)-1;d=F(1,ns);a=d*idx
    vals=[[sum(F(math.comb(j,k)*math.comb(i,k),math.comb(5,k))*d**k*a**(j-k)
               for k in range(min(i,j)+1)) for j in range(n+1)] for i in range(6)]
    den=math.lcm(*(s.denominator for row in vals for s in row))
    T=np.asarray([[s.numerator*(den//s.denominator) for s in row]for row in vals],dtype=object)
    out=T@p.a
    den*=p.den*left.numerator**2
    out*=left.denominator**2
    return np.array([[float(F(v,den)) for v in row] for row in out])

def trig_table(N,M):
    co=np.empty((M,N+1));si=np.empty_like(co)
    for j in range(N+1):
        # theta=2 atan(j/N). Compute exp(2i theta) exactly.
        a=N*N-j*j;b=2*N*j;den=N*N+j*j
        real=a*a-b*b;imag=2*a*b;den=den*den
        u,v,q=1,0,1
        for k in range(M):
            u,v=u*real-v*imag,u*imag+v*real;q*=den
            co[k,j]=float(F(u,q));si[k,j]=float(F(v,q))
    return co,si

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('field','geometry','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--sub',type=int,default=3);p.add_argument('--quarter',type=int,default=1024)
    args=p.parse_args();z=np.load(args.field);g=json.loads(args.geometry.read_text());M=len(z['Hphysical'])
    assert tuple(g['source_sha256'])==SOURCES and z['geometry'].item()==hashlib.sha256(json.dumps(g['geometry'],separators=(',',':')).encode()).hexdigest()
    assert any(v['accepted'] and v['field_sha256']==digest(args.field) for v in json.loads((args.field.parent/'history.json').read_text()))
    cells=[(F(l),F(u),list(map(F,c))) for l,u,c in g['geometry']];fl.RO=Q(1,10**5)
    md=Annulus(fl.numerical(cells),z['Hphysical'],np.zeros(M),2*M+1);r,w,A=md.background(z['x']);r[-1]=R;y=z['y'];dy=z['dy']
    jets=((r*w)[:,None]*y[:M].T,w[:,None]*y[M+1:].T,(w/r)[:,None]*(dy[M+1:]+A*y[M+1:]).T)
    means=(w*y[M],(w/r)*(dy[M]+A*y[M]));ns=args.sub;N=args.quarter
    info=hashlib.sha256()
    for v in (r,*jets,*means):info.update(np.asarray(v,dtype='<f8').tobytes())
    ends=[u for _,u,_ in cells];ag=[c for _,_,c in cells];wg=[[k+q for k,q in zip(c,fl.lift(fl.derivative(c,u-l)))] for l,u,c in cells]
    co,si=trig_table(N,M);fac=1-F((2*M)**2,2*N*N)
    assert fac>0 and N<=4096 and M<=128
    scale=10**8;margins=[2**63-1,2**63-1];rmax=0.;maxfr=F(0);maxq=F(0);maxrr=F(0)
    def bg(l,u):
        vals=[];slopes=[];B=ends[-1];ro=F(1,100000)
        if l<ro:
            lo=log_bounds(l/ro)[0]+B;hi=min(B,log_bounds(min(u,ro)/ro)[1]+B)
            assert lo>=0
            for j in range(bisect_right(ends,lo),min(len(cells)-1,bisect_left(ends,hi))+1):
                a,b,_=cells[j];left=(max(a,lo)-a)/(b-a);right=(min(b,hi)-a)/(b-a)
                if left>=1:continue
                vals.extend(sub(ag[j],left,right));slopes.extend(sub(wg[j],left,right))
        if u>=ro:
            for rr in (max(l,ro),u):
                zz=(rr/F(R))**2;vals.append(fl.K*(1-F(2,3)*zz+zz**2/5));slopes.append(fl.K*(1-zz)**2)
        return min(vals),max(vals),min(slopes),max(slopes)
    for i in range(len(r)-1):
        l,u=F(r[i]),F(r[i+1]);d=u-l;rad=Poly.rational([[l],[d]]);h=angular_height(jets,i,d)
        hr=h.radial_derivative(d);P=hr+mean_slope(means,i,d);pr=P.radial_derivative(d);ht=h.angular()
        mats=[pr*rad*rad,hr.angular()*rad-ht,-ht.angular()+P*rad]
        # Checked absolute Fourier-control bound for the conversion and matrix dot-product error budget.
        for j in range(ns):
            ll=l+d*F(j,ns);uu=ll+d/ns;al,ah,wl,wh=bg(ll,uu)
            v=[radial_coeffs(pol,ll,ns,j) for pol in mats]
            baseline=np.array([float(F(((5-k)*(4-k)*ll**2+2*k*(5-k)*ll*uu+k*(k-1)*uu**2),20*ll**2))for k in range(6)])
            v[0][:,M]+=float((wl+wh)/2)*baseline;v[2][:,M]+=float((al+ah)/2)*baseline
            assert max(np.max(np.sum(abs(w),axis=1)) for w in v)<100
            rmax=max(rmax,max(np.max(abs(w)) for w in v))
            rr=v[0][:,M,None]+2*v[0][:,M+1:]@co
            rt=-2*v[1][:,M+1:]@si
            tt=v[2][:,M,None]+2*v[2][:,M+1:]@co
            oscale=F(3305,1000) if ll<F(1,100000) else F(54,100)
            background=max(wh-wl,ah-al)/2;q=(oscale-background)*fac*scale
            limit=q.numerator//q.denominator
            assert max(np.max(abs(a)) for a in [rr,rt,tt])<8 and limit<400000000
            ab=(np.ceil(abs(rt)*scale)+2).astype(np.int64)
            for sign in (-1,1):
                er=limit-(np.ceil(sign*rr*scale)+2).astype(np.int64)
                et=limit-(np.ceil(sign*tt*scale)+2).astype(np.int64)
                assert np.min(er)>0 and np.min(et)>0 and np.max(er)<1200000000 and np.max(et)<1200000000
                det=er*et-ab*ab;mn=int(np.min(det))
                if mn<=0:raise ArithmeticError((i,j,'height threshold',float(ll),float(uu),mn))
                cls=int(ll>=F(1,100000));margins[cls]=min(margins[cls],mn)
        maxfr=max(maxfr,P.upper()/l);maxq=max(maxq,ht.upper()/l**2);maxrr=max(maxrr,pr.upper())
    out=dict(field=digest(args.field),metric=z['geometry'].item(),radii_height_jets=info.hexdigest(),modes=M,nodes=len(r),sub=ns,
             rational_quarter_circle_intervals=N,micro_height_hessian_upper=3.305,regular_height_hessian_upper=.54,positive_matrix_margins=margins,
             max_perturb_fr_over_r_upper=float(np.nextafter(float(maxfr),np.inf)),max_abs_ftheta_over_r2_upper=float(np.nextafter(float(maxq),np.inf)),
             max_perturb_frr_upper=float(np.nextafter(float(maxrr),np.inf)),max_rounded_control=float(rmax),
             scope='Continuous exact scalar height Hessian; shape-operator conversion and its development require the separate frame estimate.')
    args.out.write_text(json.dumps(out,indent=2)+'\n');print(out,flush=True)
if __name__=='__main__':main()
