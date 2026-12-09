"""All meridians share one pole and an orthonormal two-frame. The sampled LP proposes a finite certificate; Arb validates the selected atoms."""
from pathlib import Path
from fractions import Fraction
from math import gcd
import json,sys
import numpy as np
from scipy.optimize import linprog
from flint import arb,acb,ctx
import r940_replace_the_frozen_gamma20_boundary_jet_by_exact_arclength_and_gauss_codazzi_compatible_circle_data as edge
ctx.prec=144
R=arb(101)/100
def ex(v):
    n,d=float(v).as_integer_ratio();return arb(n)/d
def dot(a,b):return sum((x*y for x,y in zip(a,b)),arb(0))
def cross(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def norm(x):return dot(x,x).sqrt()
def unit(x):
    l=norm(x);return [v/l for v in x]
def trigonometric_clock(C,n):
    m=n*192;k=np.arange(len(C));theta=2*arb.pi()/(2*m);sc=[]
    for j in range(2*m):
        a=acb(0,j*theta).exp()
        sc.append([float(a.real.mid()),float(a.imag.mid())])
        if abs(a.real-ex(sc[-1][0])).upper()>ex(3e-16) or abs(a.imag-ex(sc[-1][1])).upper()>ex(3e-16):raise ArithmeticError("angle enclosure")
    cs=np.array(sc);v=np.zeros((m,3));ids=2*np.arange(m)+1;size=arb(0);sb=arb(0);sc3=arb(0)
    for t,coef in enumerate(C[:,0]):
        ab=sum((abs(ex(x.real))+abs(ex(x.imag)) for x in coef),arb(0));size+=t*ab;sb+=t*t*ab;sc3+=t**3*ab
        h=cs[(t*ids)%(2*m)];v+=(-t*coef.imag)[None,:]*h[:,:1]-(t*coef.real)[None,:]*h[:,1:]
    speed=np.linalg.norm(v,axis=1);dh=2*arb.pi()/m;vr=size*ex((12*len(C)+100)*3e-16)+arb(1)/10**50
    slo=ex(speed.min())-vr-dh*sb/2
    if not slo>0:raise ArithmeticError("no speed lower bound")
    p=np.r_[0.,np.cumsum(speed)]*float(dh.mid())
    e=(vr+dh**2*(sc3+sb**2/slo)/24)*2*arb.pi()+ex((m+10)*8e-16)*(size+1)*2*arb.pi()
    total=ex(p[-1])+arb(0,e.upper());a=[2*arb.pi()*(ex(p[j*m//n])+arb(0,e.upper()))/total for j in range(n)];a[0]=arb(0)
    return a,dict(arclength_error=edge.dm(e),length=[edge.rm(total),edge.dm(total)])
def exact_rim(C,i,n):
    u=arb(2)*arb.pi()*i/n
    def value(l,du):
        z=[arb(0) for k in range(3)]
        for k,row in enumerate(C[:,l,:]):
            w=acb(0,k*u).exp()*acb(0,k)**du
            for j,v in enumerate(row):z[j]+=(w*acb(ex(v.real),ex(v.imag))).real
        return z
    x=value(0,0);v=value(0,1);a=value(0,2);old=value(1,0);speed=norm(v);t=unit(v);at=dot(a,t)
    cv=[(b-at*c)/speed**2 for b,c in zip(a,t)];k=norm(cv);nn=unit(cv);bb=cross(t,nn);b0=dot(old,bb)
    if not(b0>0 or b0<0):raise ArithmeticError("conormal sign")
    kg=edge.rat(edge.KG);co=kg/k;si=(1-co**2).sqrt()*(1 if b0>0 else -1)
    return x,[co*x+si*y for x,y in zip(nn,bb)]
def tangent(q,t,r=1.01):
    # D_t(q) >= a+b*q at every real q in [-1,1]. Here a,b are computed from a chosen interior tangency q.
    v=np.sqrt(1-q*q);phase=np.minimum(t/r,np.pi);active=np.arccos(q)<=phase
    d=np.where(active,r*(np.arccos(q)-v),t-r*((1-np.cos(phase))*v+q*np.sin(phase)))
    b=np.where(active,-r*(1-q)/v,r*((1-np.cos(phase))*q/v-np.sin(phase)))
    return d-b*q,b
def tangexact(q,t):
    q=ex(q);v=(1-q*q).sqrt();alpha=q.acos();a=t/R
    if alpha<=a:
        b=-R*(1-q)/v;return R*(alpha-v)-b*q,b
    if alpha>=a:
        b=R*((1-a.cos())*q/v-a.sin());return t-R*((1-a.cos())*v+q*a.sin())-b*q,b
    raise ArithmeticError("ambiguous tangency branch")
def dual(record,directions,angles,rim,lb):
    W=record['atoms'];weights=[ex(row[-1]) for row in W];weight=sum(weights);weights=[x/weight for x in weights]
    ctr=[arb(0)]*3;m=[[arb(0) for _ in range(3)] for _ in range(2)];c=arb(0)
    for row,lam in zip(W,weights):
        i,j,f,q0,q1,_=row;p,ef=rim(i);w=unit([arb(int(z)) for z in directions[j]])
        a0,b0=tangexact(q0,lb*f/8);a1,b1=tangexact(q1,lb*(8-f)/8)
        c+=lam*(a0+b0*dot(w,ef)+a1-dot(w,p))
        for j0,z in enumerate(w):
            ctr[j0]+=lam*z;m[0][j0]-=lam*b1*angles[i].cos()*z;m[1][j0]-=lam*b1*angles[i].sin()*z
    # A width upper enclosure stable when either vector is tiny.
    def hyp(x):return sum((abs(t).upper()**2 for t in x),arb(0)).sqrt()
    nuclear=(hyp(m[0])**2+hyp(m[1])**2+2*hyp(cross(m[0],m[1]))).sqrt();er=hyp(ctr);p0,_=rim(0)
    return (c-nuclear-er*norm(p0))/(1+er)
def propose(P,E,phi,vectors,lb):
    nd=len(vectors);n=len(P);W=vectors/np.linalg.norm(vectors,axis=1)[:,None];wP=P@W.T;wE=E@W.T
    co=np.cos(phi);si=np.sin(phi);A=[];b=[];rows=[]
    x=np.r_[P.mean(axis=0),[1.,0,0,0,0,1.],lb];keep=[];sv=[]
    for it in range(28):
        pole=x[:3];frame=x[3:9].reshape(2,3);w1=-(co[:,None]*frame[0]+si[:,None]*frame[1])@W.T
        t0=np.clip(wE,-.997,.997);t1=np.clip(w1,-.997,.997);c0= W@pole -wP;best=np.full((n,nd),-np.inf);bestf=np.zeros((n,nd),int)
        for f in range(9):
            g,h=tangent(t0,lb*f/8);a,d=tangent(t1,lb*(8-f)/8)
            val=c0+g+h*wE+a+d*w1;mask=val>best;best[mask]=val[mask];bestf[mask]=f
        flat=best.ravel();best_idx=np.unique(np.r_[np.argpartition(flat,-100)[-100:],np.arange(n)*nd+np.argmax(best,axis=1)])
        exerr=0.
        for j0 in best_idx:
            i,j=divmod(int(j0),nd);f=int(bestf[i,j]);q0=float(t0[i,j]);q1=float(t1[i,j]);a0,b0=tangent(q0,lb*f/8);a1,b1=tangent(q1,lb*(8-f)/8)
            row=np.r_[W[j],-b1*co[i]*W[j],-b1*si[i]*W[j],-1.];rhs=wP[i,j]-a0-b0*wE[i,j]-a1
            if it==0 or row@x-rhs>1e-8:
                A.append(row);b.append(rhs);rows.append((i,j,f,q0,q1));exerr=max(exerr,row@x-rhs)
        u,s,vh=np.linalg.svd(frame,full_matrices=False)
        if s[0]>1+1e-9:A.append(np.r_[[0]*3,np.outer(u[:,0],vh[0]).ravel(),0]);b.append(1.);rows.append(None)
        sol=linprog([0]*9+[1],A_ub=A,b_ub=b,bounds=[(-20,20)]*3+[(-1,1)]*6+[(0,None)],method='highs')
        if not sol.success:raise ArithmeticError(sol.message)
        x=sol.x;omega=-sol.ineqlin.marginals;keep=[[*z,float(w)] for z,w in zip(rows,omega) if z is not None and w>1e-10]
        if exerr<1e-7 and s[0]<1+1e-7 and it:break
    return dict(working_lower=float(x[-1]),iterations=it+1,relaxed_pole=x[:3].tolist(),relaxed_frame=x[3:9].reshape(2,3).tolist(),atoms=keep)
def main():
    root,out=map(Path,sys.argv[1:3]);out.mkdir(exist_ok=True);path,=root.rglob('*.npz');C=np.load(path)['hard'];n=96;theta=2*np.pi*np.arange(n)/n
    P=edge.raw(C,theta,0,0)[0];E=edge.data(C,theta)[0][0];phi,st=trigonometric_clock(C,n);form=np.array([float(x.mid()) for x in phi]);cache={}
    def rim(i):
        if i not in cache:cache[i]=exact_rim(C,i,n)
        return cache[i]
    dirs=[[i,j,k] for i in range(-4,5) for j in range(-4,5) for k in range(-4,5) if gcd(gcd(abs(i),abs(j)),abs(k))==1 and i*i+j*j+k*k<=25]
    dirs=np.array(dirs);d=np.sum((P[:,None]-P[None,:])**2,axis=2);i,j=np.unravel_index(np.argmax(d),d.shape)
    p,_=rim(int(i));q,_=rim(int(j));lb=norm([x-y for x,y in zip(p,q)])/2
    hist=[]
    for it in range(5):
        anchor=int(np.floor(edge.rm(lb)*1e5));fixed=arb(anchor)/100000
        prop=propose(P,E,form,dirs,anchor/1e5);raw=dual(prop,dirs,phi,rim,fixed);new=edge.rm(raw);prop.update(anchor=anchor/1e5,directed_bound=new)
        hist.append(prop);print('ONE COMMON POLAR FRAME',it,anchor/1e5,new,len(prop['atoms']),flush=True)
        if new<=edge.rm(lb)+.00003:break
        lb=raw.lower()
    stat=dict(geometry='same Gamma20 corrected rim',r=1.01,rows=n,direction_count=len(dirs),starting_diameter_labels=[int(i),int(j)],clock=st,minimum_complete_meridian_length=edge.rm(lb),history=hist,directions=dirs.tolist())
    (out/'one-common-polar-position-and-frame.json').write_text(json.dumps(stat,separators=(',',':'),allow_nan=False))
    print('COMPLETE RIM AND ONE NECESSARY POLE FRAME',json.dumps({k:v for k,v in stat.items() if k not in ('history','directions')},separators=(',',':')),flush=True)
if __name__=='__main__':main()