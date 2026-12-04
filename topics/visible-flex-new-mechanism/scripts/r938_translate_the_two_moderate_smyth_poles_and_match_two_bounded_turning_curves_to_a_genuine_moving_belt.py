"""Translate both certified disks, retain the finite moving belt, and construct meridians without a height-monotonicity restriction."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import hashlib
import json
import math
import sys
import time

import numpy as np
from flint import arb,ctx
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.spatial.distance import cdist
from scipy.spatial import cKDTree
from r938_enclose_the_true_early_moderate_smyth_meridians_and_the_full_rounded_square_marking_belt import ar,belt,highq

PI=np.pi
J=np.array([[0.,-1.],[1.,0.]])
Q=np.array([[0.,1.,0.],[-1.,0.,0.],[0.,0.,-1.]])
def jsonable(v):
    if isinstance(v,np.ndarray):return v.tolist()
    if isinstance(v,np.generic):return v.item()
    raise TypeError(type(v).__name__)

def signed_width_data(X,C,scale,m):
    # For each direction store the maximum on the upper hard set for all signs
    # of z and both x/y permutations. Translation later adds an exact scalar.
    n=18
    dirs=np.array([d for d in product(range(n+1),repeat=3) if max(d)==n],dtype=np.int64)
    pts=(29-m)*X+m*C
    assert pts.dtype==np.int64 and max(np.max(np.abs(pts)),1)*54<2**62
    pts=pts.copy();pts[:,:2]=np.abs(pts[:,:2])
    supports=[]
    for sw,sg in product((0,1),(1,-1)):
        D=dirs[:,[1,0,2]] if sw else dirs.copy()
        D=D.copy();D[:,2]*=sg
        supports.append(np.concatenate([(pts@d.T).max(axis=0) for d in np.array_split(D,40)]))
    return dirs,np.array(supports),29*scale

def translated_width(data,shift,m):
    d,s,scale=data
    increment=shift*scale;assert increment.denominator==1
    z=d[:,2]*int(increment)
    hi=np.maximum(s[0]+z,s[3]-z)
    back=np.maximum(s[1]-z,s[2]+z)
    error=ar(F(12855,10**6))+ar(F(m,100))*ar(F(8509,10**6))
    widths=[(ar(int(w))/ar(scale)/(ar(int(v@v)).sqrt())+2*error)/(1-ar(F(1,324))) for w,v in zip(hi+back,d)]
    return max(v.upper() for v in widths)+ar(F(2*m,100))

def circle_axis(a):
    # Outward normal at the positive x axis of the smoothed square. The
    # convolution is even; the radius below is only used for finite curves.
    beta=.004
    def weight(u): return math.exp(-1/(1-u*u)) if abs(u)<1 else 0.
    norm=quad(weight,0,1,epsabs=2e-13)[0]
    moment=quad(lambda u:weight(u)*(math.cos(beta*u)+math.sin(beta*u)),0,1,epsabs=2e-13)[0]/norm
    return a+.004*moment

def turn(from_heading,to_heading,sign):
    ang=(sign*(to_heading-from_heading))%(2*PI)
    return 0. if ang>2*PI-1e-12 else ang

def heading(t):return math.atan2(t[1],t[0])
def unit(a):return np.array([math.cos(a),math.sin(a)])
def path_list(X0,phi0,X1,phi1,rs,re,rm):
    out=[]
    for sa,sb in product((-1,1),repeat=2):
        Cs=X0+sa*rs*J@unit(phi0);Ce=X1+sb*re*J@unit(phi1)
        D=Ce-Cs;d=np.linalg.norm(D);q=sb*re-sa*rs
        if d>abs(q)+1e-12:
            a=heading(D)-math.asin(q/d)
            out.append(('CSC',sa,sb,[(sa/rs,rs*turn(phi0,a,sa)),(0.,math.sqrt(d*d-q*q)),(sb/re,re*turn(a,phi1,sb))]))
        if sa!=sb or d==0:continue
        l0=rs+rm;l1=re+rm
        if not abs(l0-l1)<d<l0+l1:continue
        z=(l0*l0-l1*l1+d*d)/(2*d);w=math.sqrt(max(0,l0*l0-z*z))
        for side in (-1,1):
            mid=Cs+(z*D+side*w*J@D)/d
            ta=heading(sa*J@((mid-Cs)/l0));tb=heading(sb*J@((mid-Ce)/l1))
            out.append(('CCC'+str(side),sa,sb,[(sa/rs,rs*turn(phi0,ta,sa)),(-sa/rm,rm*turn(ta,tb,-sa)),(sb/re,re*turn(tb,phi1,sb))]))
    return out

def path_at(X0,phi0,arcs,s):
    x=np.broadcast_to(X0,(len(s),2)).copy();phi=np.full(len(s),phi0);s0=0.
    for k,l in arcs:
        ds=np.clip(s-s0,0,l);z=phi+k*ds
        if k:x+=np.stack((np.sin(z)-np.sin(phi),np.cos(phi)-np.cos(z)),axis=-1)/k
        else:x+=ds[:,None]*np.stack((np.cos(phi),np.sin(phi)),axis=-1)
        phi=z;s0+=l
    return x,phi

def world_rows(q,phi,axis):
    X=np.zeros((len(q),3));N=X.copy();X[:,axis]=q[:,0];X[:,2]=q[:,1]
    N[:,axis]=-np.sin(phi);N[:,2]=np.cos(phi)
    return X,N

def copies(X,N,axis):
    x=X.copy();n=N.copy();x[:,axis]*=-1;n[:,axis]*=-1
    A=np.concatenate((X,x));B=np.concatenate((N,n))
    return np.concatenate((A,A@Q.T)),np.concatenate((B,B@Q.T))

def penetration(X,N,r,tree):
    return max(float(r-tree.query(X+sg*r*N,k=1)[0].min()) for sg in (-1,1))

def hard_samples(X,C,scale,delta,r,a):
    I=np.r_[0:129:3,128];ub=[]
    for i in I:
        for j in I:ub.append(i*129+j)
    x=X[ub]/scale;x[:,2]+=delta
    n=(X[ub]-C[ub])/(scale*.29);n/=np.linalg.norm(n,axis=1,keepdims=True)
    items=[]
    for ex,ey in product((-1,1),repeat=2):
        e=np.array([ex,ey,1]);items.extend([(x*e,n*e),(x*e@Q.T,n*e@Q.T)])
    th=np.arange(192)*2*PI/192
    # Use a subsample from the truly circular sectors only, omitting transition angles.
    th=th[(np.abs(np.sin(2*th))>.012)]
    m=quad(lambda u:math.exp(-1/(1-u*u))*math.cos(.004*u),0,1)[0]/quad(lambda u:math.exp(-1/(1-u*u)),0,1)[0]
    nh=np.column_stack((np.cos(th),np.sin(th),np.zeros(len(th))))
    center=.004*m*np.sign(nh);u0=center+a*nh
    for ht in (-.006,0,.006):
        xc=u0.copy();xc[:,2]=ht;items.append((xc,nh))
    xx=np.concatenate([e for e,n in items]);nn=np.concatenate([n for e,n in items])
    return xx,nn,cKDTree(xx),[cKDTree(xx+sg*r*nn) for sg in (-1,1)]

def individual(axis,ports,H,r,a,hard):
    x0,phi0=ports[axis];x0=x0.copy();x0[1]+=H-1.06
    end=np.array([circle_axis(a),.006]);rows=[]
    for f0,f1,fm in product((1.,1.15,1.40),(1.,1.22),(1.,1.30)):
        for typ,sa,sb,arcs in path_list(x0,phi0,end,-PI/2,r*f0,r*f1,r*fm):
            if typ=='CSC' and fm!=1.:continue
            L=sum(l for k,l in arcs)
            if L>4.8:continue
            s=np.linspace(0,L,max(49,math.ceil(L/.022)))
            x,phi=path_at(x0,phi0,arcs,s)
            if np.linalg.norm(x[-1]-end)>1e-8 or np.linalg.norm(unit(phi[-1])-unit(-PI/2))>1e-8:raise ValueError('arc family endpoint mismatch')
            X,N=world_rows(x,phi,axis);Y,M=copies(X,N,axis);tree=cKDTree(Y)
            own=penetration(Y,M,r,tree)
            rim=max(penetration(Y,M,r,hard[2]),max(r-t.query(Y)[0].min() for t in hard[3]))
            # Include both the positional diameter and the diameters required by interior balls for this axis.
            diam=max_width(Y);cent=max_width(Y-r*M)+2*r
            qrad=np.sqrt(2*x[:,0]**2+4*x[:,1]**2)
            early=s<=.47
            weak0=(.9966-1.000002*s[early]);weakz=(.9924+H-1.06-1.000002*s[early])
            phase=0.
            if axis==0:
                for c,w in ((2*np.abs(x[early,0]),2*weak0),(qrad[early],np.sqrt(2*weak0**2+4*weakz**2))):
                    take=c<2*r
                    if np.any(take):phase=max(phase,float(np.max(w[take]-1.000002*2*r*np.arcsin(c[take]/(2*r)))))
            sc=max(own,rim,phase,max(0,diam-10*r),max(0,cent-10*r))
            row=dict(typ=typ,signs=[sa,sb],radii=[r*f0,r*f1,r*fm],length=L,arcs=arcs,X0=x0.tolist(),heading=phi0,
                     diameter_lower=diam,required_center_diameter_lower=cent,self_penetration=own,hard_penetration=rim,early_shift=phase,score=sc)
            rows.append(row)
    return sorted(rows,key=lambda z:z['score'])

def max_width(X):
    dirs=np.array([[i,j,k] for i,j,k in product((-1,0,1),repeat=3) if max(abs(i),abs(j),abs(k))])
    d=dirs/np.linalg.norm(dirs,axis=1)[:,None]
    return float(np.max(np.ptp(X@d.T,axis=0)))

def length_match(row,length,r,a):
    # Vary the three steering radii by one common dilation. Keep the
    # same continuous CSC/CCC branch, then check the actual terminal
    # position, angle and length independently of the root solver.
    x0=np.array(row['X0']);phi=row['heading'];end=np.array([circle_axis(a),.006]);base=np.array(row['radii'])
    target=(row['typ'],*row['signs'])
    def at(t):
        for typ,sa,sb,arcs in path_list(x0,phi,end,-PI/2,*(t*base)):
            if (typ,sa,sb)==target:return arcs
        return None
    pts=np.unique(np.r_[np.linspace(max(r/min(base),.58),1.55,14),1.])
    prev=None
    for t in pts:
        z=at(t)
        if z is None:prev=None;continue
        value=sum(l for _,l in z)-length
        if prev is not None and prev[1]*value<=0:
            def fun(a0):
                q=at(a0)
                if q is None:raise ValueError('branch ends inside a bracket')
                return sum(l for _,l in q)-length
            try:rate=brentq(fun,prev[0],t,xtol=3e-14)
            except ValueError:prev=(t,value);continue
            arcs=at(rate)
            if abs(sum(l for _,l in arcs)-length)>2e-9:prev=(t,value);continue
            X,theta=path_at(x0,phi,arcs,np.array([length]))
            if np.linalg.norm(X[0]-end)>1e-7 or np.linalg.norm(unit(theta[0])-unit(-PI/2))>1e-7:continue
            return {**row,'length':length,'radii':list(rate*base),'arcs':arcs,'resized':rate}
        prev=(t,value)
    return None

def axis_read(row,i,ct):
    sx,ph=path_at(np.array(row['X0']),row['heading'],row['arcs'],row['length']*np.linspace(0,1,ct))
    return copies(*world_rows(sx,ph,i),i)

def pair_value(p,q,r,hard,ct):
    (X,N),(Y,M)=(axis_read(row,i,ct) for i,row in enumerate((p,q)))
    two=np.concatenate([X,Y]);nor=np.concatenate([N,M])
    both=penetration(two,nor,r,cKDTree(two))
    cross=max(penetration(two,nor,r,hard[2]),max(r-t.query(two)[0].min() for t in hard[3]))
    perm=np.concatenate([Y,X.reshape(4,ct,3)[[1,0,3,2]].reshape(-1,3)])
    d=cdist(two,two);m=d<2*r
    ds=cdist(perm,perm)
    shift=float(np.max(ds[m]-1.000002*2*r*np.arcsin(np.minimum(1,d[m]/(2*r)))))
    da=float(d.max());ce=float(cdist(two-r*nor,two-r*nor).max())+2*r
    # Complete sampled hard-to-axis diameters in both position and inward centers.
    cmax=0.;xmax=0.
    for block in np.array_split(np.arange(len(hard[0])),32):
        xmax=max(xmax,float(cdist(two,hard[0][block]).max()))
        cmax=max(cmax,float(cdist(two-r*nor,hard[0][block]-r*hard[1][block]).max()))
    da=max(da,xmax);ce=max(ce,cmax+2*r)
    dl=abs(p['length']-q['length'])
    score=max(both,cross,shift,dl,da-10*r,ce-10*r)
    return dict(score=score,length_difference=dl,quarter_excess=shift,all_self=both,hard_penetration=cross,
                candidate_Dlower=da,center_required_Dlower=ce,axes=[p,q])

def pair_choice(rows,r,a,hard):
    ranked=[]
    for p in rows[0][:14]:
        for q in rows[1][:14]:
            ranked.append((max(p['score'],q['score'],abs(p['length']-q['length'])),p,q))
    ranked.sort(key=lambda z:z[0]);best=None;common=None;count=0;matched=0
    for _,p,q in ranked[:12]:
        v=pair_value(p,q,r,hard,29);count+=1
        if best is None or v['score']<best['score']:best=v
        for i in (0,1):
            z=[p,q]
            z[i]=length_match(z[i],z[1-i]['length'],r,a)
            if z[i] is None:continue
            g=pair_value(*z,r,hard,29);count+=1;matched+=1
            if common is None or g['score']<common['score']:common=g
    if best:best=pair_value(*best['axes'],r,hard,113)
    if common:common=pair_value(*common['axes'],r,hard,113)
    return best,common,count,matched

def main():
    ctx.prec=100;t0=time.perf_counter_ns()
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2])
    for file,key in [('restored-true-center-net.npz','net'),('restored-fine.npz','fine')]:
        raw=Path(file).read_bytes();assert len(raw)==cfg[key+'_bytes'] and hashlib.sha256(raw).hexdigest()==cfg[key+'_sha256']
    z=np.load('restored-true-center-net.npz');X,C=z['X'],z['C'];scale=int(z['scale'])
    f=np.load('restored-fine.npz');ports=[]
    for axis,j in enumerate((0,len(f['u'])//4)):
        x=f['X'][j];T=f['F'][j,:,0];ports.append((x[[axis,2]],math.atan2(T[2],T[axis])))
    # Use the earlier directed physical endpoint enclosures, independent of the finite outlet.
    macro=(ar(F(99669,100000)-F(365549,1000000))**2+ar(F(9924547,10**7)-F(341536,10**6))**2).sqrt()-(arb.pi()/2-ar(F(155,100)))
    rows=[];best_by_height=[]
    circle=lambda q:ar(F(55,10000))+ar(F(155,100))*(q+4*ar(F(1,250))/arb.pi())/q+ar(F(35,100000))
    budgets={m:signed_width_data(X,C,scale,m) for m in (0,*cfg['centimeters'])}
    for nd in cfg['height_steps']:
        delta=F(nd,64);H=F(53,50)+delta
        axis_D=translated_width(budgets[0],delta,0)
        for m in cfg['centimeters']:
            rr=F(m,100);r=float(rr);CD=translated_width(budgets[m],delta,m);Dtarget=min(10*ar(rr),macro/ar(F(3,10))).lower()
            if max(axis_D,CD)>=Dtarget:continue
            insert=np.array([0,0,int(delta*scale)],dtype=np.int64)
            assert F(int(insert[2]),scale)==delta
            for anum in cfg['belt_centimeters']:
                af=F(anum,100);a=float(af)
                arc_ok=circle(ar(af))<arb.pi()/2-ar(F(1,250))
                if not arc_ok:continue
                receipt=belt(X+insert,C+insert,scale,af,rr)
                covered=max(arb(receipt['hard_belt_D']).upper(),arb(receipt['hard_belt_center_plus_diameter']).upper(),
                            2*(ar(af)+ar(2).sqrt()*ar(F(1,250))+ar(F(3,500))))
                if not receipt['all_four_strict'] or covered>=Dtarget:continue
                rows.append(dict(step=nd,H=str(H),r=str(rr),a=str(af),hard_D_upper=highq(axis_D),
                      center_plus_2r_upper=highq(CD),hard_belt_max_upper=highq(covered),belt=receipt,
                      radius_budget=float(Dtarget),marker_phase_max=str(circle(ar(af))),sweep=1.55,macro_lower=str(macro.lower())))
    # Limit only the finite path study. Keep every continuous hard/belt window.
    for nd in cfg['path_steps']:
        options=[z for z in rows if z['step']==nd]
        if not options:continue
        for aa in cfg['path_belts']:
            select=[z for z in options if F(z['a'])==F(aa,100)]
            if not select:continue
            win=min(select,key=lambda z:F(z['r']))
            r,a,H=map(lambda q:float(F(q)),(win['r'],win['a'],win['H']))
            hard=hard_samples(X,C,scale,H-1.06,r,a)
            paths=[individual(i,ports,H,r,a,hard) for i in (0,1)]
            choose,same,nread,nmatch=pair_choice(paths,r,a,hard)
            if choose:
                d=dict(H=H,r=r,a=a,counts=[len(q) for q in paths],pair_reads=nread,matched=nmatch,best=choose,common_length=same)
                best_by_height.append(d)
                print('TRANSLATED_COMPLETE_MERIDIAN_PAIR',json.dumps(d,default=jsonable),flush=True)
    report=dict(windows=rows,pairs=best_by_height,macro_lower=str(macro.lower()),polar_integrations=0,previous_polygon_integrations=0,
                elapsed_ns=time.perf_counter_ns()-t0)
    (out/'summary.json').write_text(json.dumps(report,default=jsonable,indent=2)+'\n')
    print('TRANSLATED_MODERATE_SUMMARY',json.dumps(dict(windows=len(rows),heights=sorted(set(z['H'] for z in rows)),
          best=min(best_by_height,key=lambda q:q['best']['score']) if best_by_height else None,macro=str(macro.lower()),
          elapsed_ns=report['elapsed_ns']),default=jsonable),flush=True)
if __name__=='__main__':main()
