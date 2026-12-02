"""Full directed C3-sector tube for a projected and third-jet repaired fixed-target iterate."""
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

from forced_field_tube import correction_coefficients,mtimes
from outer_jet_bounds import bounds as boundary_fields
from released_tube_factors import factors

def calculate(raw,digest,ny,nu,block=8,save_prep=None,read_prep=None,model=None):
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
    assert digest=='253356d7346bfbe38f8d3fe4a37b6ac1c8b18e0603cb43f310f0e534aaaca630'
    yn=np.arange(ny+1)/ny
    proj,mask,fsc,cap=factors(I(yn[:-1,None],yn[1:,None]),model)
    normals,patch,basepatch=boundary_fields(raw,2048,fields=True)
    if not proj:patch=basepatch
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
        def restrict(x):
            if x.a.ndim==0:return x
            lows=[];highs=[];n=len(x.a)
            for kj in range(start,end):
                i=n*kj//nu;j=(n*(kj+1)+nu-1)//nu
                lows.append(x.a[i:j].min());highs.append(x.b[i:j].max())
            return I(np.array(lows)[None,:],np.array(highs)[None,:])
        N,Nu,Nuu=[[restrict(a) for a in row] for row in normals]
        Delta=[[restrict(a) for a in row] for row in patch]
        def j(d,h,add):
            base=[(r,z),(r1,z1),(r2,z2)][d]
            v=[base[0],I(0.),base[1]] if h==0 else [I(0.),I(0.),I(0.)]
            if add:v=[I(0.),I(0.),I(0.)]
            if not add:
                for bx in range(2):
                    m=3*(bx+1);p=(q if bx==0 else q*q)*m**h
                    for c in range(3):v[c]=v[c]+B[d][:,3*bx+c,None]*p*trig[m,h,int(c==1)][None,:]
                return tuple(v)
            for c in range(3):
                idx=np.where(desc[:,1]==c)[0]
                t=[trig[m,h,p]*int(m)**h for m,_,p in desc[idx]]
                angles=I(np.stack([x.a for x in t]),np.stack([x.b for x in t]))
                v[c]=v[c]+mtimes(addon[d][:,idx],angles)
            return tuple(v)
        def six(add):
            x=j(0,0,add);v=j(1,0,add);ju=j(0,1,add);w=plus(ju,rot(x))
            a=j(2,0,add);b=plus(j(1,1,add),rot(v));c=plus(plus(j(0,2,add),scale(rot(ju),2)),rot(rot(x)))
            return x,v,w,a,b,c
        base=six(False);cc=six(True)
        if proj:
            X,V,W,A,BB,C=cc
            P=dot(X,N);Py=dot(V,N);Pu=dot(W,N)+dot(X,Nu)
            Pyy=dot(A,N);Pyu=dot(BB,N)+dot(V,Nu);Puu=dot(C,N)+2*dot(W,Nu)+dot(X,Nuu)
            pc=[scale(N,P),scale(N,Py),plus(scale(N,Pu),scale(Nu,P)),scale(N,Pyy),
                plus(scale(N,Pyu),scale(Nu,Py)),plus(plus(scale(N,Puu),scale(Nu,2*Pu)),scale(Nuu,P))]
        else:pc=cc
        def mix(i,iy,iu):
            ans=plus(plus(base[i],cc[i]),plus(scale(pc[i],-mask[0]),scale(Delta[iu],fsc[iy])))
            if iy:
                idx={(1,0):0,(2,0):1,(1,1):2}[iy,iu]
                ans=plus(ans,scale(pc[idx],-iy*mask[1]))
            if iy==2:ans=plus(ans,scale(pc[0],-mask[2]))
            if cap is not None:
                q=list(ans);comp=1 if iu==1 else 0
                q[comp]=q[comp]+(-1 if iu==2 else 1)*cap[iy];ans=tuple(q)
            return ans
        x,v,w,a,b,c=[mix(i,d,h) for i,(d,h) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)))]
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
    p.add_argument('archive',type=Path);p.add_argument('coeff_sha');p.add_argument('model')
    p.add_argument('--save-prep',type=Path);p.add_argument('--read-prep',nargs=2);p.add_argument('--block',default=8,type=int);p.add_argument('--meridian',default=2048,type=int);p.add_argument('--angular',default=192,type=int)
    a=p.parse_args()
    calculate(np.load(a.archive),a.coeff_sha,a.meridian,a.angular,a.block,a.save_prep,a.read_prep,a.model)
