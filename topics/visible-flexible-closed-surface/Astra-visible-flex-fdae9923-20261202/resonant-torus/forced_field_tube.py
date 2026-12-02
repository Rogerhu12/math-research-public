"""Full directed C3-sector tube test for a physical fixed-metric iterate."""
from fractions import Fraction as F
from math import factorial
from hashlib import sha256
from pathlib import Path
import argparse
import numpy as np
from mpmath import iv
from finite_window_tube_interval import I,lo,hi,pack,dyad,beziers,meridian,plus,scale,rot,cross,norm2,dot
from finite_twojet import splines
from finite_tube_sections import section
from inner_window_control_bounds import check

def correction_coefficients(raw,n,pad=True):
    k=5
    knots=[F(float(t)) for t in raw['knots']]
    coeff=np.pad(raw['coeff'],((3,3),(0,0))) if pad else raw['coeff']
    assert len(knots)==coeff.shape[0]+k+1 and knots[:6]==[0]*6 and knots[-6:]==[1]*6
    unique=knots[5:-5];assert all(a<b for a,b in zip(unique,unique[1:]))
    nodal=np.arange(n+1)/n
    assert all(F(float(x))==F(i,n) for i,x in enumerate(nodal))
    lower=np.full((3,n,coeff.shape[1]),np.inf);upper=-lower.copy()
    derivative_data=[]
    for col in range(coeff.shape[1]):
        ctrl=[F(float(x)) for x in coeff[:,col]];kn=knots;orders=[]
        for deg in range(5,-1,-1):
            orders.append((kn,ctrl))
            if deg:
                ctrl=[deg*(b-a)/(kn[j+deg+1]-kn[j+1]) for j,(a,b) in enumerate(zip(ctrl,ctrl[1:]))]
                kn=kn[1:-1]
        derivative_data.append(orders)
    for i,(left,right) in enumerate(zip(unique,unique[1:])):
        mid=(left+right)/2;H=right-left
        ids=np.where((nodal[:-1]<=float(right))&(nodal[1:]>=float(left)))[0]
        ys=I(np.maximum(nodal[ids],float(left)),np.minimum(nodal[ids+1],float(right)))
        t=(ys-dyad(mid))/dyad(H)
        # Actual B-spline derivatives at midpoint of this native span, computed
        # from binary64 archive entries treated as rationals, no resampling.
        for col in range(coeff.shape[1]):
            der=[]
            for deg in range(5,-1,-1):
                kn,ctrl=derivative_data[col][5-deg]
                s=i+deg;v=ctrl[s-deg:s+1]
                for b in range(1,deg+1):
                    for j in range(deg,b-1,-1):
                        a=(mid-kn[j+s-deg])/(kn[j+1+s-b]-kn[j+s-deg])
                        v[j]=(1-a)*v[j-1]+a*v[j]
                der.append(v[-1])
            for d in range(3):
                v=I(0.)
                for j in range(5-d,-1,-1):
                    v=v*t+dyad(der[d+j]*H**j/factorial(j))
                lower[d,ids,col]=np.minimum(lower[d,ids,col],v.a)
                upper[d,ids,col]=np.maximum(upper[d,ids,col],v.b)
    assert np.all(np.isfinite(lower)) and np.all(np.isfinite(upper))
    return [I(lower[d],upper[d]) for d in range(3)]

def mtimes(A,B):
    # Midpoint-radius matrix product. Pad the scalar dot operations by a
    # conservative binary64 gamma bound, including the three bound sums.
    # All arrays here have <=500 contracted components and magnitude <1e20.
    assert A.a.shape[1]==B.a.shape[0] and A.a.shape[1]<=500
    def center(x):
        c=(x.a+x.b)*.5
        rd=hi(np.maximum(c-x.a,x.b-c))
        return c,rd
    a,ar=center(A);b,br=center(B)
    center_result=a@b
    rad=abs(a)@br+ar@(abs(b)+br)
    absolute=abs(a)@abs(b)+rad
    assert np.max(absolute)<1e20
    # gamma_500 < 6e-14 per dot even without FMA. 1e-12 covers all
    # nonnegative operations in the center- and radius-error expressions.
    pad=hi(hi(rad+hi(absolute*1e-12))+1e-300)
    return I(lo(center_result-pad),hi(center_result+pad))

def calculate(raw,digest,ny,nu,block=8,save_prep=None,read_prep=None):
    assert sha256(raw['coeff'].astype('<f8').tobytes()).hexdigest()==digest
    desc=raw['desc'];assert all(m%3==0 and m>=0 and c in (0,1,2) and p in (0,1) for m,c,p in desc)
    ny=int(ny);assert ny%256==0 and ny&(ny-1)==0
    print('load',digest,'grid',ny,nu,flush=True)
    # Optional scratch checkpoints save exact-interval preparation across
    # adaptive angular restarts. Default replay reconstructs all enclosures.
    if read_prep is None:
        sp=splines(256)
        assert sha256(sp.c.astype('<f8').tobytes()).hexdigest()=='bf907effff343d74276e74c146cfea325de240a675f7303fdaa92d027fbe6411'
        B=correction_coefficients({'knots':sp.t,'coeff':sp.c},ny,False)
        print('base rational polynomial boxes done',flush=True)
        addon=correction_coefficients(raw,ny);print('correction jets done',flush=True)
        geometry=meridian(ny);print('meridian done',flush=True)
        if save_prep is not None:
            vals={}
            for idx,k in enumerate(B+addon+geometry):
                vals[f'a{idx}']=k.a;vals[f'b{idx}']=k.b
            np.savez(save_prep,digest=digest,ny=ny,**vals)
            print('saved preparation',sha256(Path(save_prep).read_bytes()).hexdigest(),flush=True)
    else:
        path,hash_expected=read_prep
        assert sha256(Path(path).read_bytes()).hexdigest()==hash_expected
        with np.load(path) as stored:
            assert str(stored['digest'])==digest and int(stored['ny'])==ny
            vals=[I(stored[f'a{idx}'],stored[f'b{idx}']) for idx in range(12)]
        B,addon,geometry=vals[:3],vals[3:6],vals[6:]
    r,z,r1,z1,r2,z2=geometry
    cut=check();q=dyad(F(9,20000));T=dyad(F(253,2000));iv.dps=30
    # Full 2*pi/3, including both polarizations. Reduce memory by working
    # on angular blocks, then aggregate all bounds before sectional testing.
    boxes={s:[] for s in [-1,1]};stats={s:[] for s in [-1,1]}
    maxD=0.
    for start in range(0,nu,block):
        end=min(nu,start+block); th=[iv.mpf([i,i+1])*2*iv.pi/(3*nu) for i in range(start,end)]
        trig={}
        for m in np.unique(np.r_[desc[:,0],3,6]):
            for h in range(3):
                arg=[int(m)*x+h*iv.pi/2 for x in th]
                trig[m,h,0]=pack([iv.cos(x) for x in arg]);trig[m,h,1]=pack([iv.sin(x) for x in arg])
        def j(d,h):
            base=[(r,z),(r1,z1),(r2,z2)][d]
            v=[base[0],I(0.),base[1]] if h==0 else [I(0.),I(0.),I(0.)]
            for bx in range(2):
                m=3*(bx+1);p=(q if bx==0 else q*q)*m**h
                for c in range(3):v[c]=v[c]+B[d][:,3*bx+c,None]*p*trig[m,h,int(c==1)][None,:]
            for c in range(3):
                idx=np.where(desc[:,1]==c)[0]
                t=[trig[m,h,p]*int(m)**h for m,_,p in desc[idx]]
                angles=I(np.stack([x.a for x in t]),np.stack([x.b for x in t]))
                v[c]=v[c]+mtimes(addon[d][:,idx],angles)
            return tuple(v)
        x=j(0,0);v=j(1,0);ju=j(0,1);w=plus(ju,rot(x))
        a=j(2,0);b=plus(j(1,1),rot(v));c=plus(plus(j(0,2),scale(rot(ju),2)),rot(rot(x)))
        active=(np.arange(ny)<(2*ny+4)//5)[:,None]
        def pad(j,d):
            e=np.where(active,hi(float(d)),0.);add=I(-e,e)
            return j[0]+add,j[1]+add,j[2]
        x,v,w,a,b,c=[pad(p,d) for p,d in zip((x,v,w,a,b,c),cut)]
        cr=cross(v,w); ar=norm2(cr);area=ar.sqrt();n=tuple(t/area for t in cr)
        E=norm2(v);FF=dot(v,w);G=norm2(w);A=dot(n,a);C=dot(n,c);BB=dot(n,b)
        assert F(float(x[2].a.min()))>F(1,250) and F(float(x[0].a[-1].min()))>F(18,100)
        maxD=max(maxD,float(norm2(x).b.max()))
        al=(G*BB-FF*C)/ar;be=(E*C-FF*BB)/ar
        for sign in [-1,1]:
            s=sign*T;Qa=plus(x,scale(n,s));Wu=plus(scale(w,1-s*be),scale(v,-s*al))
            dd=ar-s*(E*C+G*A-2*FF*BB)+s.sq()*(A*C-BB.sq())
            eta=Qa[0]*Wu[1]-Qa[1]*Wu[0];R=norm2(Qa[:2]).sqrt();Z=Qa[2]
            sr=n[2];sz=-dot(n[:2],Qa[:2]);could=(sz.a<=0)&(sz.b>=0)
            row=[float(Qa[0].a.min()),float(Z.a.min()),float(eta.a.min()),float((E-s*A).a.min()),float(dd.a.min()),float(sr.a[could].min()) if could.any() else 1.]
            stats[sign].append(row)
            if min(row)<=0:
                fail=np.unravel_index(np.argmin(dd.a),dd.a.shape)
                raise AssertionError((start,sign,row,'det cell',fail[0],start+fail[1],ny,nu))
            bounds=lambda x:I(x.a.min(1)[:,None],x.b.max(1)[:,None])
            boxes[sign].append([bounds(z) for z in (R,Z,sr,sz,eta)])
        if start%(4*block)==0:print('angular cells complete',end,nu,flush=True)
    # Compare directly with the full marked ten-percent bound. This introduces
    # no artificial requirement that a new iterate retain an older diameter.
    r,a,b,eps=F(253,2000),F(3,1000000),F(45,10000),F(1,10**9)
    transferred=r*(1-a)**2/(1+a+b*r)
    print('unmarked D upper',2*np.sqrt(maxD),'marked reach lower',float(transferred),flush=True)
    assert F(maxD)<((10*transferred-2*eps)/2)**2
    for sign in [-1,1]:
        merged=[I(np.column_stack([x[j].a[:,0] for x in boxes[sign]]),np.column_stack([x[j].b[:,0] for x in boxes[sign]])) for j in range(5)]
        print('end',sign,'min of radial, height, longitude Jacobian, first minor, determinant, turn normal',np.min(stats[sign],axis=0),flush=True)
        section(sign,*merged)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('archive',type=Path);p.add_argument('coeff_sha')
    p.add_argument('--save-prep',type=Path);p.add_argument('--read-prep',nargs=2);p.add_argument('--block',default=8,type=int);p.add_argument('--meridian',default=2048,type=int);p.add_argument('--angular',default=192,type=int)
    a=p.parse_args()
    calculate(np.load(a.archive),a.coeff_sha,a.meridian,a.angular,a.block,a.save_prep,a.read_prep)
