"""Outward proof of the full deep region for a physical field from deep_xyz.py.

Curve metadata and B-spline coefficients are exact rationals. Each box uses
closed radial and angle ranges. The last matrix norm is an upper row-sum bound.
"""
import argparse
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json
import subprocess
import mpmath as mp
import numpy as np
from deep_xyz import EXPECTED_G,EXPECTED_CONTROL,digest,macro_terms

mp.iv.dps=55
def down(x):return np.nextafter(x,-np.inf)
def up(x):return np.nextafter(x,np.inf)

class I:
    def __init__(self,lo,hi=None):
        self.l=lo
        self.h=lo if hi is None else hi
    def __add__(self,b):
        b=iv(b);return I(down(self.l+b.l),up(self.h+b.h))
    __radd__=__add__
    def __neg__(self):return I(-self.h,-self.l)
    def __sub__(self,b):return self+(-iv(b))
    def __rsub__(self,b):return iv(b)+(-self)
    def __mul__(self,b):
        b=iv(b);a=self.l*b.l;c=self.l*b.h;d=self.h*b.l;e=self.h*b.h
        return I(down(np.minimum(np.minimum(a,c),np.minimum(d,e))),up(np.maximum(np.maximum(a,c),np.maximum(d,e))))
    __rmul__=__mul__
    def mag(self):return np.maximum(abs(self.l),abs(self.h))
    def pow(self,n):
        p=I(1.)
        for _ in range(n):p=p*self
        return p
    def col(self):return I(self.l[:,None],self.h[:,None])
    def row(self):return I(self.l[None,:],self.h[None,:])
def iv(b):return b if isinstance(b,I) else I(b)
def rat(x):
    v=float(x);return I(down(v),up(v))
def ivmp(q):return mp.iv.mpf(q.numerator)/q.denominator
def boxmp(x):return I(down(float(x.a)),up(float(x.b)))
def join(xs):return I(np.array([v.l for v in xs]),np.array([v.h for v in xs]))
def seqsum(row):return sum(row,I(0.))
def angular(x,k,which):
    a=x*mp.iv.pi*k
    return boxmp((mp.iv.sin if which else mp.iv.cos)(a))

def deriv(poly):
    n=len(poly)-1
    return [n*(b-a) for a,b in zip(poly,poly[1:])]
def split(c,t):
    left=[c[0]];right=[c[-1]]
    while len(c)>1:
        c=[(1-t)*a+t*b for a,b in zip(c,c[1:])]
        left.append(c[0]);right.append(c[-1])
    return left,right[::-1]
def restricted(c,u,v):
    if u==1:return [c[-1]]*len(c)
    return split(split(c,u)[1],(v-u)/(1-u))[0]
def power_to_bez(power):
    n=len(power)-1
    return [sum(power[j]*F(comb(i,j),comb(n,j)) for j in range(i+1)) for i in range(n+1)]

def bernstein_pieces(knots,raw):
    # Insert each internal knot to multiplicity five (one shared position).
    t=list(map(F,knots));c=np.array([[F(float(v)) for v in row] for row in raw],dtype=object)
    for u in sorted(set(t))[1:-1]:
        while t.count(u)<5:
            k=max(i for i,v in enumerate(t) if v<=u);k0=k-5
            d=list(c[:k0+1])
            for j in range(k0+1,k+1):
                alpha=(u-t[j])/(t[j+5]-t[j]);d.append(c[j-1]*(1-alpha)+c[j]*alpha)
            d.extend(c[k:]);c=np.array(d,dtype=object);t.insert(k+1,u)
    cuts=sorted(set(t))
    return cuts,[c[5*i:5*i+6] for i in range(len(cuts)-1)]

def rational_terms(repo,work):
    macro_terms(repo,work)
    code="""const fs=require('fs');const text=fs.readFileSync('./keep_extended_taylor_port.cjs','utf8');
    const y=new Function('require',text+"\nreturn function(v){const a=v.map(binary);const p=build(a[3],a[4],lambda.add(a[0]),p2.add(a[1]),p3.add(a[2]));return p.X.map(t=>Array.from(t,([k,c])=>[...two(k),c.toString()]));}")(require);
    process.stdout.write(JSON.stringify(y(JSON.parse(process.argv[1]))));"""
    # Put newline escape into the JavaScript string literal.
    code=code.replace('text+"\nreturn', 'text+"\\nreturn')
    name='topics/visible-flex-held-10pct/scripts/resume_980f70e5/parameters/common-lobatto48-raw128-r64-full/keep-shared-cap/joint-full72-axis-return-cap.json'
    blob=subprocess.check_output(['git','-C',str(repo),'show','37dd8d5d35c1c86c6c84d56f72a76c214d27987a:'+name])
    assert digest(blob)==EXPECTED_CONTROL
    q=json.loads(blob);step=[float.fromhex(z) for z in q['polar_delta_hex']]
    vals=json.loads(subprocess.check_output(['node','-e',code,json.dumps(step)],cwd=work))
    terms=[[(a,b,F(c)) for a,b,c in ax] for ax in vals]
    for axis,(ix,iy) in zip(terms,((1,0),(0,1),(0,0)),strict=True):
        assert all((a%2,b%2)==(ix,iy) for a,b,c in axis if c)
    return terms

def poly_angular(i,j):
    p={(i,j):1};out=[]
    for d in range(3):
        out.append(p);q={}
        for (a,b),c in p.items():
            if a:q[a-1,b+1]=q.get((a-1,b+1),0)-a*c
            if b:q[a+1,b-1]=q.get((a+1,b-1),0)+b*c
        p=q
    return out

def main(args):
    terms=rational_terms(args.repo.resolve(),args.work.resolve())
    geom=args.geometry.read_bytes();assert digest(geom)==EXPECTED_G
    B=F(6651308478187641903,10**17); K=F(2304076008151647,5668530730983664);R=F(5314247560297185,18014398509481984)
    cells=[(F(l)-B,F(h)-B,list(map(F,v))) for l,h,v in json.loads(geom)['log_bernstein']]
    field=np.load(args.field);cc=field['c'];knots=field['knots'];nm=int(field['modes'])+1
    arr=np.pad(cc.reshape(3,-1,nm).transpose(1,0,2).reshape(-1,3*nm),((3,3),(0,0)))
    spline,pieces=bernstein_pieces(knots,arr)
    al=spline[0];rh=F(1,100000)
    assert al== -12 and spline[-1]==0 and len(cells)==59
    # [H=0,H=1] and H=1 below support have the same uniform bound from
    # |r H'|<=5/16, the true w(0)=0, and |w'|<=3.015.
    # On this smaller disk the input is X_rot(actual)+H(X_macro-X_rot(macro)).
    rot=[(2,0,-K/2),(0,2,-K/2),(4,0,K/(6*R**2)),(2,2,K/(3*R**2)),(0,4,K/(6*R**2))]
    for j in range(4):rot.append((6-2*j,2*j,-K*comb(3,j)/(30*R**4)))
    diff=[dict(((i,j),c) for i,j,c in row) for row in terms]
    for a in range(2):diff[a].pop((1-a,a))
    for i,j,c in rot:diff[2][i,j]=diff[2].get((i,j),0)-c
    rc=F(615,10**13);assert boxmp(mp.iv.exp(-12)*ivmp(rh)).h<float(rc)
    def first_bound(axis,p):
        return sum(abs(v)*(2*(i+j)+F(5,16))*rc**(i+j-p) for (i,j),v in diff[axis].items())
    A=first_bound(0,3)+first_bound(1,3);T=first_bound(2,2)
    small=(2*A+2*F(3015,1000)*T+T*T+A*A*rc**2)*rc**2
    # Macro polynomial's signed residual coefficient bound is R293's
    # absolute homogeneous sum through radius 9/500 and therefore holds for
    # every smaller radius also when the analytic target is extended inward.
    macro=F(6296195,10**27)
    # Convert op(g_macro) to the orthonormal Euclidean polar frame (g_deep >= I).
    macro*=1+(K*rh)**2
    nu=args.angles
    phi=[mp.iv.mpf([j,j+1])/(2*nu) for j in range(nu)]
    ac,asi=[join([angular(p,1,z) for p in phi]).row() for z in (0,1)]
    deg=max(i+j for row in terms for i,j,c in row)
    cp=[ac.pow(i) for i in range(deg+1)];sp=[asi.pow(i) for i in range(deg+1)]
    ang={(i,j):[seqsum((cp[a]*sp[b])*float(v) for (a,b),v in pp.items()) for pp in poly_angular(i,j)]
        for row in terms for i,j,c in row}
    harmonic=[]
    for axis in range(3):
        freq=[2*j+(axis<2) for j in range(nm)]
        v=[join([angular(p,k,axis==1) for p in phi]).row() for k in freq]
        dv=[join([angular(p,k,axis!=1) for p in phi]).row()*(k if axis==1 else -k) for k in freq]
        harmonic.append((v,dv,[vv*(-k*k) for vv,k in zip(v,freq)]))
    bounds=sorted(set(spline+[x for l,h,_ in cells for x in (l,h) if al<x<0]))
    worst=0.;kmax=0.;source_lower=0.;old_peak_at=-1
    box_count=0;posmax=0.;slope_peak=0.
    for left,right in zip(bounds,bounds[1:]):
        start=next(i for i in range(len(spline)-1) if spline[i]<=left<spline[i+1])
        sl,sh=spline[start:start+2];sw=sh-sl
        ml,mh,mc=next(t for t in cells if t[0]<=left<t[1])
        n=args.radial
        radii=[left+(right-left)*j/n for j in range(n+1)]
        rtab=[boxmp(mp.iv.exp(ivmp(v))*ivmp(rh)) for v in radii]
        r=I(np.array([v.l for v in rtab[:-1]]),np.array([v.h for v in rtab[1:]])).col()
        rp=[r.pow(i) for i in range(deg+3)]; rs=r*r
        def bboxes(ctrl,l,h):
            # Subdivide exactly on first call, then use edge hulls over n
            # equal pieces by direct outward-rounded de Casteljau at each center
            # and add a derivative range valid on the complete parent.
            raw=list(ctrl);L=[]
            for d in range(3):
                loc=restricted(raw,(left-l)/(h-l),(right-l)/(h-l))
                x=I((np.arange(n,dtype=float)+.5)/n)
                x=I(down(x.l),up(x.h))
                vals=[rat(t) for t in loc]
                m=len(vals)-1
                for _ in range(m):
                    vals=[(1-x)*a+x*b for a,b in zip(vals,vals[1:])]
                rr=rat(max(map(abs,deriv(loc)),default=F(0))/(2*n)).h
                L.append(I(down(vals[0].l-rr),up(vals[0].h+rr)).col())
                raw=[v/(h-l) for v in deriv(raw)]
            return L
        azo=bboxes(mc,ml,mh);a,ax=azo[:2]
        # Analytically collect the macro contribution with the identity
        # subtracted before forming intervals in the three Gram entries.
        base=[];zplus=None
        n2=K*F(-2,3)/R**2;n4=K/F(5)/R**4
        wm=rat(K)+rat(n2)*rs+rat(n4)*rp[4]
        wd=wm-a
        for axis,p in enumerate((3,3,2)):
            q=[I(np.zeros((n,nu))) for _ in range(5)]
            for i,j,c in terms[axis]:
                m=i+j
                if m<p:continue
                t,t1,t2=ang[i,j]
                h=rat(c)*rp[m-p]
                for d,g in enumerate((m*t,t1,m*(m-1)*t,(m-1)*t1,t2+m*t)):
                    q[d]=q[d]+h*g
            if axis==2:
                zplus=q[0]+wm
                q[0]+=wd
                q[2]+=wd+2*rat(n2)*rs+4*rat(n4)*rp[4]-ax
                q[4]+=wd
            base.append(q)
        # hatted derivatives of the actual X,Y,Z displacement, using true
        # B-spline polynomials and both radial endpoints clamped through C2.
        corr=[]
        for axis,p in enumerate((3,3,2)):
            val,du,ddu=harmonic[axis];fs=[];fp=[];fpp=[];ft=[];fpt=[];ftt=[]
            for k in range(nm):
                b,bp,bpp=bboxes(pieces[start][:,axis*nm+k],sl,sh)
                fs.append(b*val[k]);fp.append(bp*val[k]);fpp.append(bpp*val[k])
                ft.append(b*du[k]);fpt.append(bp*du[k]);ftt.append(b*ddu[k])
            f,fp,fpp,ft,fpt,ftt=map(seqsum,(fs,fp,fpp,ft,fpt,ftt))
            corr.append([p*f+fp,ft,p*(p-1)*f+(2*p-1)*fp+fpp,(p-1)*ft+fpt,p*f+fp+ftt])
            posmax=max(posmax,float(np.max((rp[p]*f).mag())))
            slope_peak=max(slope_peak,float(np.max((rp[p-1]*up(corr[-1][0].mag()+ft.mag())).mag())))
        # Corrections' exact linear and quadratic terms relative to the
        # previous tensor. Division by sqrt(E_deep)>=1 can be omitted in bounds.
        X,Y,Z=base;A0,A1,A2=corr
        ev=[ac+rs*X[0],asi+rs*Y[0],Z[0]]
        ew=[-asi+rs*X[1],ac+rs*Y[1],Z[1]]
        qd=[A0,A1,A2];scale=[rs,rs,I(1.)]
        err=[2*wd*zplus,wd*Z[1],I(0.)]
        for k in range(3):
            dr,dt=qd[k][:2]
            err[0]+=2*ev[k]*dr+scale[k]*dr*dr
            err[1]+=ev[k]*dt+ew[k]*dr+scale[k]*dr*dt
            err[2]+=2*ew[k]*dt+scale[k]*dt*dt
        gram=rs*up(np.maximum(err[0].mag(),err[2].mag())+err[1].mag())
        worst=max(worst,float(np.max(up(gram.h+rat(macro).h))))
        # For the spectral curvature the horizontal Hessian is O(r).
        H=[]
        for d in (2,3,4):
            def hnorm(x):
                return (r*(base[x][d]+corr[x][d])).mag()
            H.append((Z[d]+A2[d],up(hnorm(0)+hnorm(1))))
        zrr,zrt,ztt=[v for v,_ in H]
        # Eigenvalue radius via center/diagonal difference avoids row-sum
        # wastage. Supremum over the normal's common z-component is <=1.
        norm=up(((zrr+ztt)*.5).mag()+up(np.sqrt(up(up((((zrr-ztt)*.5).mag())**2)+up(zrt.mag()**2)))))
        hxy=up(np.maximum(H[0][1],H[2][1])+H[1][1])
        kmax=max(kmax,float(np.max(up(up(norm+hxy)/down(1-worst)))))
        # An old actual mixed/radial value at a rational log and material axis
        # suffices to separate the old true sup from the new full-area upper.
        if left <= F(-27,20) <= right:
            s=F(-27,20);r1=boxmp(mp.iv.exp(ivmp(s))*ivmp(rh));rr=r1*r1
            am=rat(restricted(mc,(s-ml)/(mh-ml),(s-ml)/(mh-ml))[0])
            wm1=rat(K)+rat(n2)*rr+rat(n4)*rr*rr
            zp=wm1+seqsum(rat(c*j)*r1.pow(j-2) for i,j,c in terms[2] if i==0 and j>=2)
            e=2*rr*(wm1-am)*zp
            lo=max(0.,e.l,-e.h)
            source_lower=max(source_lower,down(down(lo-rat(macro).h)/up(1+up((r1*am).mag()**2))))
        box_count+=n*nu
    print(json.dumps(dict(field=digest(cc.astype('<f8').tobytes()),angles=nu,proof_boxes=box_count,
          corrected_gram=worst,unchanged_inner_upper=rat(small).h,old_witness_lower=source_lower,
          corrected_curvature=kmax,coordinate_displacement_upper=posmax,
          axis_differential_row_one_norm_upper=slope_peak,source_strict_gain=bool(max(worst,rat(small).h)<source_lower))),flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ['repo','work','geometry','field']:p.add_argument('--'+k,required=True,type=Path)
    p.add_argument('--radial',type=int,default=32);p.add_argument('--angles',type=int,default=64)
    main(p.parse_args())
