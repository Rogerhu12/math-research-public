"""Fixed-tolerance convex feasibility for sF+y*n with both matrix inequalities and signed contacts."""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

from joint_parallel_singular_support import whiten,principal
from full_normal_chord_prices import chords


class Slice:
    def __init__(self,registered,target,physical,r):
        _,T,_,N=registered
        X,TX,n,NX=physical
        C,E=whiten(T,N,target)
        self.a=C@C.swapaxes(1,2)
        cross=C@E.swapaxes(1,2)
        self.b=cross+cross.swapaxes(1,2);self.c=E@E.swapaxes(1,2)
        K=np.r_[principal(T,N).ravel(),principal(TX,NX).ravel()]
        self.curv=np.array([K.min(),K.max()])
        _,pair=chords(X,n,r)
        self.X,self.n,self.r=X,n,r
        self.contacts={}
        self.add_pairs(pair,1.,0.)

    def add_pairs(self,pairs,s,y):
        for i,j in pairs:
            key=tuple(sorted((int(i),int(j))))
            if key in self.contacts:continue
            i,j=key;X=self.X;n=self.n;r=self.r
            d=X[j]-X[i];e=n[j]-n[i];z=s*d+y*e
            den=z@z
            if den<=1e-24:raise ArithmeticError('coincident physical contact')
            rows=[]
            for normal,radius in ((n[i],r),(n[j],r),(n[i]+n[j],2*r)):
                for sign in (-1,1):
                    c=z+sign*r*normal;length=np.linalg.norm(c)
                    if length<1e-14:continue
                    v=c/length
                    correction=(-r*r*(e@e) if radius==2*r else 0.)
                    margin=(den+2*sign*r*(z@normal)+correction)/(length+radius)
                    k=2*radius/den
                    # Values are <= 0 when the fixed separating plane clears the ball.
                    a=-k*np.array([v@d,v@e])
                    rows.append((float(-k*margin-a@np.array([s-1,y])),a))
            self.contacts[key]=rows

    def exact(self,x,epsilon):
        ds,y=x;s=1.+ds
        gram=s*s*self.a+s*y*self.b+y*y*self.c
        trace=gram[:,0,0]+gram[:,1,1]
        radius=np.hypot(gram[:,0,0]-gram[:,1,1],2*gram[:,0,1])
        lo=.5*(trace-radius);hi=.5*(trace+radius)
        if lo.min()<=0 or (s-y*self.curv).min()<=0:
            raise ArithmeticError('left orientation-preserving parallel family')
        out=[]
        for k,i,want,sign,lam in ((0,int(lo.argmin()),np.sqrt(1-epsilon),-1.,lo.min()),
                                  (1,int(hi.argmax()),np.sqrt(1+epsilon),1.,hi.max())):
            _,V=np.linalg.eigh(gram[i]);v=V[:,k];sig=np.sqrt(lam)
            row=sign*np.array([v@(2*s*self.a[i]+y*self.b[i])@v,
                               v@(s*self.b[i]+2*y*self.c[i])@v])/(2*sig)
            val=sign*(sig-want)
            out.append((float(val-row@x),row))
        return out

    def geometry(self):
        result=[(float(self.r*abs(k)-1),np.array([-1.,k])) for k in self.curv]
        for rows in self.contacts.values():result.extend(rows)
        return result


def coefficients(t,clock):
    k=int(np.clip(np.searchsorted(clock,t,side='right')-1,0,len(clock)-2))
    u=(t-clock[k])/(clock[k+1]-clock[k])
    return k,np.array([1-u,u])


def solve(times,slices,clock,eps,terminal_ranges,seed=None,period_rows=(),max_iter=17):
    # Every sample is constrained by the same two continuous time functions.
    n=len(clock);m=2*n+1
    limits=[(-.065,.065),(-.031,.031)]*n+[(-.25,2.)]
    limits[0:2]=[(0.,0.),(0.,0.)]
    limits[-3:-1]=terminal_ranges
    pos=[coefficients(t,clock) for t in times]
    entries=[];rhs=[]
    def add(k,weights,offset,row,elastic):
        ir=len(rhs)
        for j,f in enumerate(weights):
            for u,val in enumerate(row):
                if f*val:entries.append((ir,2*(k+j)+u,float(f*val)))
        if elastic:entries.append((ir,m-1,-1.))
        rhs.append(-float(offset))
    for obj,(k,w) in zip(slices,pos):
        for off,row in obj.geometry():add(k,w,off,row,False)
    for t,off,row in period_rows:
        k,w=coefficients(t,clock);add(k,w,off,row,False)
    x=np.zeros((n,2)) if seed is None else seed.copy()
    c=np.zeros(m);c[-1]=1.
    log=[];pair_count=0
    for it in range(max_iter):
        for obj,(k,w) in zip(slices,pos):
            p=w@x[k:k+2]
            for off,row in obj.exact(p,eps):add(k,w,off,row,True)
        indices=np.array(entries);A=coo_matrix((indices[:,2],(indices[:,0].astype(int),indices[:,1].astype(int))),shape=(len(rhs),m)).tocsr()
        lp=linprog(c,A_ub=A,b_ub=rhs,bounds=limits,method='highs')
        if not lp.success:return None,log+[dict(status=int(lp.status))]
        x=lp.x[:-1].reshape(n,2);val=float(lp.fun)
        peak=-np.inf
        for obj,(k,w) in zip(slices,pos):
            p=w@x[k:k+2]
            for off,row in obj.exact(p,eps):peak=max(peak,off+row@p)
        # Exchange missing full finite physical chords only after the exact tensor cuts settle.
        new=0
        if peak-val<1e-7:
            for obj,(k,w) in zip(slices,pos):
                p=w@x[k:k+2];s=1+p[0];y=p[1]
                measured,pairs=chords(s*obj.X+y*obj.n,obj.n,obj.r)
                for j in np.flatnonzero(measured[:2]>1+1e-7):
                    key=tuple(sorted(map(int,pairs[j])))
                    if key in obj.contacts:continue
                    # A plane at the old feasible surface includes its known center. It cuts the new violation.
                    obj.add_pairs([key],1.,0.)
                    for off,row in obj.contacts[key]:add(k,w,off,row,False)
                    new+=1
        log.append(dict(iteration=it+1,linear=val,true=float(peak),new_pairs=new))
        pair_count+=new
        if peak-val<1e-7 and not new:break
    return x,log
