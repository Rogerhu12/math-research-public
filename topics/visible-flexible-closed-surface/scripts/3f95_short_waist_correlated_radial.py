"""Radial mean-value and angular Bernstein certificate of an actual fitted rotating waist.

At each radius the target is the genuine Parseval mean of the stored reference.
Use the same physical radial parameter and its full first derivative in each box.
"""
import argparse,hashlib,importlib.util,json,math
from bisect import bisect_left
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
sp=importlib.util.spec_from_file_location('tensor',Path(__file__).with_name('3f95_short_waist_child_tensor_bounds.py'))
T=importlib.util.module_from_spec(sp);sp.loader.exec_module(T)
S,I,rat,box=T.S,T.I,T.rat,T.box

def trig(n,k,cos):
    # Equally spaced full circle, including the origin; use the exact quadrant.
    idx=(4*np.arange(n,dtype=np.int64)*k+(n if cos else 0))%(4*n)
    e=idx%(2*n);e=np.minimum(e,2*n-e)
    return (S.D.small_trig(I(e)*S.D.PI/(2*n))*I(np.where(idx<=2*n,1.,-1.)))[None,:]

def table(n,ks):
    def cols(b):
        cs=[];ss=[]
        for k in ks:
            c,s=trig(n,k,True),trig(n,k,False)
            c,s=((c,s),(-s,c),(-c,-s))[b]
            cs.append(c[0]*int(k)**b);ss.append(s[0]*int(k)**b)
        return T.stack([I(np.full(n,int(b==0)))]+cs+ss)
    return trig(n,1,True),trig(n,1,False),[cols(b) for b in range(3)]

def mean(x):
    n=x.l.shape[1]
    # For each signed sum use its absolute sum to account for every add.
    mag=np.maximum(np.abs(x.l),np.abs(x.h));loss=S.D.up(np.sum(mag,axis=1)*float(4*n*2.**-52)+1e-300)
    return I(S.D.down(np.sum(x.l,axis=1)-loss), S.D.up(np.sum(x.h,axis=1)+loss))[:,None]/n

def exact_at(arc):
    orig=arc.at
    def prefix(w):
        i=bisect_left(arc.nodes,w)
        if i<len(arc.nodes) and arc.nodes[i]==w:return I(arc.lo[i],arc.hi[i])
        j=i-1;l=arc.nodes[j];v=box(l,w);ph=S.physical(v,I(0),I(0),True,w<=S.d)
        speed=(ph[1].square()+ph[4].square()).sqrt()
        return I(arc.lo[j],arc.hi[j])+rat(w-l)*speed
    arc.at=lambda l,h:I(prefix(l).l,prefix(h).h)

def parts(root,sub,upper,flat,early):
    v=S.rows([box(l,h) for l,h in sub])
    if flat:p=list(S.flat(v))
    else:
        w=[root.enclose(l,h) for l,h in sub]
        x,y=[S.rows([box(*a) for a in col]) for col in zip(*w)]
        p=list(S.physical(v,x,y,True,early))
    if not upper:
        for i in (3,4,5,9,10,11):p[i]=-p[i]
    return p

def sheet(p,cn,sn,dm,dr,der):
    r,rv,rvv,z,zv,zvv,B,Bv,Bvv,C,Cv,Cvv=p
    ep=rat(S.eps); ep2=ep.square()
    V=(rv-3*ep*Bv*cn,ep*Bv*sn,zv+ep*Cv*cn)
    U=(8*ep*B*sn,r,-3*ep*C*sn)
    A=(rvv-3*ep*Bvv*cn,ep*Bvv*sn,zvv+ep*Cvv*cn)
    M=(8*ep*Bv*sn,rv,-3*ep*Cv*sn)
    c2=cn.square()-rat(Q(1,2));s2=sn.square()-rat(Q(1,2))
    dV,dU,dA,dM=dm[1:5]
    if not der:
        err=(ep2*(8*Bv.square()+Cv.square())*c2+2*S.dot(V,dV)+S.norm2(dV),
             ep2*(-24*Bv*B-3*Cv*C)*cn*sn+S.dot(V,dU)+S.dot(U,dV)+S.dot(dV,dU),
             ep2*(64*B.square()+9*C.square())*s2+2*S.dot(U,dU)+S.norm2(dU))
    else:
        err=(2*(ep2*(8*Bv*Bvv+Cv*Cvv)*c2+S.dot(A,dV)+S.dot(V,dA)+S.dot(dV,dA)),
             ep2*(-24*(Bvv*B+Bv.square())-3*(Cvv*C+Cv.square()))*cn*sn+
             S.dot(A,dU)+S.dot(V,dM)+S.dot(M,dV)+S.dot(U,dA)+S.dot(dA,dU)+S.dot(dV,dM),
             2*(ep2*(64*B*Bv+9*C*Cv)*s2+S.dot(M,dU)+S.dot(U,dM)+S.dot(dU,dM)))
    g0=rv.square()+zv.square()+ep2*(10*Bv.square()+Cv.square())/2
    g1=r.square()+ep2*(64*B.square()+9*C.square())/2
    if dr is None:return err,g0,g1
    vv,uu,aa,mm=dr[1:5];ee=mean(2*S.dot(V,vv)+S.norm2(vv));gg=mean(2*S.dot(U,uu)+S.norm2(uu))
    if der:
        d0=2*mean(S.dot(A,vv)+S.dot(V,aa)+S.dot(vv,aa))
        d1=2*mean(S.dot(M,uu)+S.dot(U,mm)+S.dot(uu,mm))
    else:d0=ee;d1=gg
    return (err[0]-d0,err[1],err[2]-d1),g0+ee,g1+gg

def raylow(a,b,c):
    result=0.
    for t in (0.,.25,.5,.75,1.,1.5,2.,4.,8.):
        for x,y in ((a,c),(c,a)):
            for sig in (-1,1):
                v=(x+sig*(2*t)*b+t*t*y)/(1+t*t)
                result=max(result,float(np.max(v.l)),float(np.max(-v.h)))
    return result

def main():
    p=argparse.ArgumentParser();p.add_argument('field',type=Path);p.add_argument('--reference',type=Path)
    p.add_argument('--rad',type=int,default=2048);p.add_argument('--angles',type=int,default=192);p.add_argument('--arc',type=int,default=32768)
    p.add_argument('--part',nargs=2,type=int);p.add_argument('--receipt',type=Path);o=p.parse_args()
    co=T.Coeff(o.field,o.arc);exact_at(co.arc)
    ref=T.Coeff(o.reference,o.arc) if o.reference else None
    if ref:
        exact_at(ref.arc);raw=np.load(o.reference);m=len(ref.ks);c=raw['c'].reshape(ref.n+ref.mult-2,2*m+1,3)
        if np.any(c[:,:m+1,1]!=0) or np.any(c[:,m+1:][:,:,[0,2]]!=0):raise ValueError('reference mixed mean not certified')
    n=o.angles;m=max(len(co.ks),len(ref.ks) if ref else 0,4);degree=2*m
    f=1-(S.D.PI*degree/n).square()/2
    if n<=degree or f.l<=0:raise ValueError('insufficient true angular degree coverage')
    tb=table(n,co.ks);tr=table(n,ref.ks) if ref else None;cn,sn=trig(n,3,True),trig(n,3,False)
    root=S.F.Bound();edges=sorted({Q(i,o.rad) for i in range(o.rad+1)}|{S.d,Q(1,10),Q(1,4),Q(1,2),Q(3,4)})
    whole=0.;lower=0.;worst=[];count=0;part=o.part or [0,1]
    for upper,flat in [(True,False),(False,False),(True,True),(False,True)]:
        for j in range(0,len(edges)-1,12):
            if j//12%part[1]!=part[0]:continue
            sub=list(zip(edges[j:j+12],edges[j+1:j+13]))
            for sub,early in [([x for x in sub if x[1]<=S.d],True),([x for x in sub if x[0]>=S.d],False)]:
                if not sub:continue
                mid=[((l+h)/2,(l+h)/2) for l,h in sub]
                vals=[]
                for ij,seq in enumerate((mid,sub)):
                    ph=parts(root,seq,upper,flat,early);a=T.jets(co.params(seq,ph,upper,flat),tb)
                    b=T.jets(ref.params(seq,ph,upper,flat),tr) if ref else None
                    vals.append(sheet(ph,cn,sn,a,b,ij==1))
                (cen,e0,g0),(dv,e,g)=vals
                width=S.rows([rat((h-l)/2) for l,h in sub]);dx=I(-width.h,width.h)
                lo=raylow(cen[0]/e0,cen[1]/(e0*g0).sqrt(),cen[2]/g0)
                a,b,c=[c0+dx*v for c0,v in zip(cen,dv)]
                a=a/e;b=b/(e*g).sqrt();c=c/g
                spec=((a+c).square().sqrt()+((a-c).square()+4*b.square()).sqrt())/(2*f)
                ub=float(np.max(spec.h));lower=max(lower,lo);count+=len(sub)*n
                if ub>whole:
                    whole=ub;worst=[upper,flat,str(sub[0][0]),str(sub[-1][1])]
    out=dict(field=co.sha,archive=hashlib.sha256(o.field.read_bytes()).hexdigest(),reference=(ref.sha if ref else None),
        angle_nodes=n,degree=degree,rad=o.rad,arc=o.arc,arc_length=[float(co.arc.L.l),float(co.arc.L.h)],evaluations=count,
        source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),part=part,whole=part==[0,1],upper=whole,lower=lower,worst=worst)
    print(json.dumps(out),flush=True)
    if o.receipt:o.receipt.write_text(json.dumps(out))
if __name__=='__main__':main()
