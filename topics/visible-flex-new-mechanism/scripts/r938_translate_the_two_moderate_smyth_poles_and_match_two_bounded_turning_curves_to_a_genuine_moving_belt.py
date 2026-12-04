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
    error=ar(F(12852,10**6))+ar(F(m,100))*ar(F(8509,10**6))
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

def pair_choice(rows,r):
    best=None
    for p in rows[0][:12]:
        for q in rows[1][:12]:
            data=[]
            for i,z in enumerate((p,q)):
                st=z['length']*np.linspace(0,1,101)
                sx,ph=path_at(np.array(z['X0']),z['heading'],z['arcs'],st)
                data.append(copies(*world_rows(sx,ph,i),i))
            (X,N),(Y,M)=data
            two=np.concatenate([X,Y]);nor=np.concatenate([N,M])
            both=penetration(two,nor,r,cKDTree(two))
            # Exact in this common normalized material gauge, conditional on its radial length mismatch separately recorded.
            dist=lambda u:np.linalg.norm(u[:,None,:]-u[None,:,:],axis=2)
            A=dist(X);B=dist(Y);shift=0.
            for x,y in ((A,B),(B,A)):
                mask=x<2*r
                if mask.any():shift=max(shift,float((y[mask]-1.000002*2*r*np.arcsin(np.minimum(1,x[mask]/(2*r)))).max()))
            da=max_width(two);ce=max_width(two-r*nor)+2*r;dl=abs(p['length']-q['length'])
            score=max(p['score'],q['score'],both,shift,dl,da-10*r,ce-10*r)
            if best is None or score<best['score']:best=dict(score=score,length_difference=dl,quarter_excess=shift,all_self=both,
                    candidate_Dlower=da,center_required_Dlower=ce,axes=[p,q])
    return best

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
            choose=pair_choice(paths,r)
            if choose:
                d=dict(H=H,r=r,a=a,counts=[len(q) for q in paths],best=choose)
                best_by_height.append(d)
                print('TRANSLATED_COMPLETE_MERIDIAN_PAIR',json.dumps(d,default=jsonable),flush=True)
    report=dict(windows=rows,pairs=best_by_height,macro_lower=str(macro.lower()),polar_integrations=0,previous_polygon_integrations=0,
                elapsed_ns=time.perf_counter_ns()-t0)
    (out/'summary.json').write_text(json.dumps(report,default=jsonable,indent=2)+'\n')
    print('TRANSLATED_MODERATE_SUMMARY',json.dumps(dict(windows=len(rows),heights=sorted(set(z['H'] for z in rows)),
          best=min(best_by_height,key=lambda q:q['best']['score']) if best_by_height else None,macro=str(macro.lower()),
          elapsed_ns=report['elapsed_ns']),default=jsonable),flush=True)
if __name__=='__main__':main()
