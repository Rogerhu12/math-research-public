"""Directed radial Bernstein/angle Taylor enclosure for the genuine native hard cylinder."""
from math import comb,factorial
from fractions import Fraction as Q
import numpy as np
from c9e73f4a_mobile_embedding import I,rounded
from c9e73f4a_native_collar import pull,deriv


def table(K,N,ids):
    k=np.arange(K+1)[:,None];j=np.asarray(ids)[None,:]
    p=k*(2*j+1);turn=(p+N)//(2*N);remainder=p-2*N*turn
    pi=I(np.nextafter(np.pi,-np.inf),np.nextafter(np.pi,np.inf))
    y=pi*remainder*rounded(Q(1,4*N));s=y.square()
    def series(start):
        v=rounded(Q((-1)**10,factorial(20+start)))
        for i in reversed(range(10)):v=rounded(Q((-1)**i,factorial(2*i+start)))+s*v
        if start:v=y*v
        return v+I(-1e-18,1e-18)
    co,si=series(0),series(1)
    def select(vs):
        idx=turn%4;lo=np.choose(idx,[v.lo for v in vs]);hi=np.choose(idx,[v.hi for v in vs])
        return I(lo,hi)
    return select((co,-si,-co,si)),select((si,co,-si,-co)),pi*rounded(Q(1,4*N))


def bernstein(p):
    n=len(p)-1
    a=np.array([sum(Q(comb(i,k),comb(n,k))*p[k] for k in range(i+1)) for i in range(n+1)],dtype=float)
    return I(np.nextafter(a,-np.inf),np.nextafter(a,np.inf))


def spectrum(c,j,co,si,half):
    k=np.arange(co.lo.shape[0])[:,None];T=[co,-si,-co,si];U=[si,co,-si,-co]
    out=[]
    # A 49-term binary64 dot (including the integer frequency factor)
    # has forward absolute error below 128 unit roundoffs times the
    # absolute term sum. Include both outward input intervals and the
    # directed second angular Taylor remainder before rounding outward.
    eps=np.finfo(float).eps
    for axis,ph in enumerate((T,U,T)):
        a=c.lo[:,axis,:];diam=c.hi[:,axis,:]-a
        mag=np.maximum(abs(a),abs(c.hi[:,axis,:]))
        def loss(power):
            return (mag@(k[:,0]**power))*(1.+512*eps)+1e-280
        def midpoint(power):
            trig=ph[power%4]
            calc=(a*(k[:,0]**power))@trig.lo
            err0=(diam@(k[:,0]**power))*(1.+512*eps)+1e-280
            error=err0+loss(power)*(float((trig.hi-trig.lo).max())+256*eps)
            return calc,error[:,None]*(1.+32*eps)
        val,err=midpoint(j);slope,se=midpoint(j+1)
        radius=(err+half.hi*(abs(slope)+se)+(.5*half.hi**2)*loss(j+2)[:,None])*(1.+32*eps)+1e-280
        out.append(I(np.nextafter(val-radius,-np.inf),np.nextafter(val+radius,np.inf)))
    return out


def certify(data,N=256,sub=2,depth=6,chunk=128):
    C=rounded(Q('3.89666'));D=rounded(Q(2566299,2000000)).square()
    A=I(float.fromhex('0x1.398cfc3eb92fcp-2'));R=rounded(Q('.25663'));eps=rounded(Q('.0023'))
    def hull(x):return I(x.lo.min(0),x.hi.max(0))
    def vector(v):return list(map(hull,v))
    dot=lambda a,b:sum(x*y for x,y in zip(a,b))
    norm=lambda a:sum(x.square() for x in a)
    k=data[0][2].shape[-1]-1;minimum=np.full(8,np.inf)
    checked=leaves=unresolved=0;core_upper=-np.inf;maxlevel=0;history=[]
    for pi,(lo,hi,p) in enumerate(data):
        groups=[(Q(j,sub),Q(j+1,sub),np.arange(N)) for j in range(sub)]
        for level in range(depth+1):
            nextgroups=[];circles=N*4**level
            for left,right,ids in groups:
                width=(hi-lo)*(right-left)
                a=pull(p,left,right-left);a1=[x/width for x in deriv(a)];a2=[x/width for x in deriv(a1)]
                z,zt,ztt=map(bernstein,(a,a1,a2));again=[]
                for h in range(0,len(ids),chunk):
                    ii=ids[h:h+chunk];tir=table(k,circles,ii)
                    X,T,U=[vector(spectrum(c,jj,*tir)) for c,jj in ((z,0),(zt,0),(z,1))]
                    n=[U[(i+1)%3]*T[(i+2)%3]-U[(i+2)%3]*T[(i+1)%3] for i in range(3)]
                    n2=norm(n);length=n2.sqrt()
                    E=C*length*norm(T);F=C*length*dot(T,U);G=C*length*norm(U)
                    # Each second jet is a convex combination of Cartesian
                    # Bernstein vectors. Project before hulling the vectors.
                    e,f,g=[hull(dot(n,spectrum(c,jj,*tir))) for c,jj in ((ztt,0),(zt,1),(z,2))]
                    support=length*dot([A*X[0],X[1],X[2]],n)-R*(A*n[0].square()+n[1].square()+n[2].square())-eps*n2
                    rows=[E+e,(E+e)*(G+g)-(F+f).square(),E-e,(E-e)*(G-g)-(F-f).square(),D-norm(X),support,T[0],n2]
                    if any(not (np.isfinite(v.lo).all() and np.isfinite(v.hi).all() and (v.lo<=v.hi).all()) for v in rows):
                        raise ArithmeticError('invalid interval')
                    base=np.array([v.lo for v in rows]);passed=(base>0).all(0)
                    if any(passed):
                        minimum=np.minimum(minimum,base[:,passed].min(axis=1));leaves+=int(passed.sum())
                        if pi==0:core_upper=max(core_upper,float(T[0].hi[passed].max()))
                    checked+=len(ii);again.extend(ii[~passed])
                if again:
                    if level==depth:unresolved+=len(again)
                    else:
                        children=(4*np.array(again)[:,None]+np.arange(4)).ravel()
                        mid=(left+right)/2
                        nextgroups.extend([(left,mid,children),(mid,right,children)])
            history.append([pi,level,checked,leaves,unresolved,len(nextgroups)])
            maxlevel=max(maxlevel,level);groups=nextgroups
            if not groups:break
    return dict(complete=not unresolved and leaves>0,angular_base=N,radial_base=sub,checked=checked,
                certified_leaves=leaves,unresolved=unresolved,max_level=maxlevel,history=history,
                strict_lower=minimum.tolist(),core_axial_derivative_upper=core_upper,
                physical_halfwidth_lower=float((rounded(data[0][1])*I(minimum[6])).lo))


def main():
    import argparse,hashlib,json
    from pathlib import Path
    from c9e73f4a_native_collar import H,W,collar
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('source','warm','out'):p.add_argument(name,type=Path)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True);data=collar(a.source,a.warm,H,W)
    obj=dict(native_H=str(H),native_w=str(W),power_coordinate='(t-left)/(right-left)',
             angular_basis=['cos(k*u)','sin(k*u)','cos(k*u)'],pieces=[
                 dict(left=str(l),right=str(r),coefficients=np.vectorize(str)(c).tolist()) for l,r,c in data])
    payload=(json.dumps(obj,separators=(',',':'))+'\n').encode()
    sha=hashlib.sha256(payload).hexdigest()
    if sha!='10f7c47a9aa767fee2e32ff3d6d15bbb9ca6daa513f2af03a38dff38cdfc136f':
        raise ValueError('the genuine physical output differs')
    (a.out/'collar.json').write_bytes(payload)
    rec=certify(data);rec.update(geometry_sha256=sha,bytes=len(payload),native_H=str(H),native_w=str(W))
    result=(json.dumps(rec,sort_keys=True)+'\n').encode();(a.out/'enclosure.json').write_bytes(result)
    print(result.decode(),end='',flush=True)
    if not rec['complete']:raise SystemExit(1)


if __name__=='__main__':main()
