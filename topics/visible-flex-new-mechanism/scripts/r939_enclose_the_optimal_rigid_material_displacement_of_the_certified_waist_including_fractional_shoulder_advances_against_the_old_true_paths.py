"""Planar antipodal differences, independent of translations in space, and full O(3) certificates."""
from fractions import Fraction as Q
import numpy as np
from scipy.optimize import linprog

import r939_bound_the_material_motion_of_the_complete_certified_waist_and_all_rigidly_registered_polar_caps_at_smaller_shoulder_advances as old

v=old.v;I=old.I


def controls(w,ring):
    p,d,k=[I(w.table[ring,:,0,j]) for j in (0,1,2)]
    pi=v.ar.arbI(2*old.arb.pi()/w.count)
    du=I(min(w.du,pi.l),max(w.du,pi.h))
    roll=lambda a:old.waist.roll(a,-1)
    a,b,c=roll(p),roll(d),roll(k)
    return [p,p+d*du/5,p+2*d*du/5+k*du.sq()/20,
            a-2*b*du/5+c*du.sq()/20,a-b*du/5,a]


def shifted(curve,advance):
    j=advance.numerator//advance.denominator;x=v.f.wrap(advance-j)
    a=[old.waist.roll(b,-j) for b in curve]
    for _ in range(5):a=[(1-x)*l+x*r for l,r in zip(a,a[1:])]
    return a[0]


def lower(X,Y):
    n=len(X.l)//2
    A=(X[:n,:2]-X[n:,:2])/2;B=(Y[:n,:2]-Y[n:,:2])/2
    energy=old.waist.dot2(A,A)+old.waist.dot2(B,B)
    aa,bb=A[:,0]*B[:,0],A[:,1]*B[:,1];ab,ba=A[:,0]*B[:,1],A[:,1]*B[:,0]
    terms=[v.stack([aa+bb,ab-ba]),v.stack([aa-bb,ab+ba])]
    E=energy.mid();mom=[t.mid() for t in terms]
    rows=[]
    for x in mom:
        for phi in np.arange(16)*np.pi/8:rows.append(np.r_[x@np.array([np.cos(phi),np.sin(phi)]),-1.])
    for step in range(80):
        lp=linprog(np.r_[-E,2.],A_ub=np.stack(rows),b_ub=np.zeros(len(rows)),
                   A_eq=np.r_[np.ones(n),0][None,:],b_eq=[1.],bounds=[(0,1)]*n+[(0,None)],method='highs')
        if not lp.success:raise ArithmeticError(lp.message)
        w=np.maximum(0.,lp.x[:-1]);w/=w.sum();t=lp.x[-1];gap=0.
        for data in mom:
            m=w@data;size=np.linalg.norm(m);gap=max(gap,size-t)
            if size>t+1.e-11:rows.append(np.r_[data@(m/max(size,1.e-30)),-1.])
        if gap<2.e-9:break
    wt=old.normalized_weights(w)
    cov=[old.weighted(a,wt) for a in terms]
    support=max(old.waist.dot2(q,q).sqrt().h for q in cov)
    result=(old.weighted(energy,wt)-2*I(support)).sqrt()
    return float(result.l),[int(j) for j in np.flatnonzero(wt.h>0)],np.rint(wt.h*2**36).astype(np.int64),step+1


def entire_upper(curve,node):
    X=curve[0].mid()[:,:2];Y=np.roll(X,-node,axis=0)
    def fun(a):
        s,c=np.sin(a),np.cos(a);R=np.array([[c,-s],[s,c]])
        return np.linalg.norm(X@R.T-Y,axis=1).max()
    opt=old.minimize_scalar(fun,bounds=(.92,1.055),method='bounded',options={'xatol':2.e-14})
    s=v.ar.arbI(old.arb(float(opt.x)).sin());c=v.ar.arbI(old.arb(float(opt.x)).cos())
    upper=0.
    for P in curve:
        Z=old.waist.roll(P,-node)
        delta=v.stack([c*P[:,0]-s*P[:,1]-Z[:,0],s*P[:,0]+c*P[:,1]-Z[:,1]])
        upper=max(upper,float(old.waist.dot2(delta,delta).sqrt().h.max()))
    return upper,float(opt.x)


def examine(wide,pathdata):
    m=wide.count;assert m==960
    C=controls(wide,0);D=controls(wide,23);U=I(pathdata['upper'])/int(pathdata['scale'])
    rows=[];save={}
    for j in range(8):
        n=Q(180)+Q(j,4);Z=shifted(D,n)[::20]
        margin=old.waist.distance(Z,Z,3).sq()-v.f.wrap(Q(1000001,999999))*U[:48,:48].sq()
        np.fill_diagonal(margin.l,-np.inf)
        i,k=np.unravel_index(np.argmax(margin.l),margin.l.shape)
        lo,ix,w,steps=lower(C[0],shifted(C,n));save['dyadic_'+str(j)]=w
        row=dict(node=str(n),lower=lo,lower_support=len(ix),dual_rounds=steps,
                 pair=[int(i),int(k)],native_squared_excess=float(margin.l[i,k]))
        if n.denominator==1:
            row['whole_upper'],row['yaw']=entire_upper(C,int(n))
        rows.append(row)
    return rows,save
