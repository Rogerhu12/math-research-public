"""Enclose the remote double-critical distances on the full regular spine
family with rational time intervals, interval turning clocks and integer tests."""
from flint import arb,ctx
import numpy as np
import bisect,json,time
from functools import lru_cache
ctx.prec=104
A=arb; PI=A.pi(); S=A(20)/7; BALL=A('0 +/- 1')
Q=10**7; ANG=10**5; POS=10**6; DX=10**10
def endpoints(x,scale):
    if not x.is_finite():raise ArithmeticError('unresolved interval evaluation')
    lo=int(np.floor(float(x.lower())*scale))-3;hi=int(np.ceil(float(x.upper())*scale))+3
    assert A(lo)/scale<x and A(hi)/scale>x
    return lo,hi
def trig(t):
    return t.sin(),t.cos(),(2*t).sin(),(2*t).cos(),(3*t).sin(),(3*t).cos(),(6*t).sin(),(6*t).cos()
def wave(z,h):
    st,ct,s2,c2,s3,c3,s6,c6=z;a=3*(1-h)/10;b=-99*h/200;g=4*(A(3)/10).sqrt()*(1-h)
    w=(-st-3*a*s3,ct-3*a*c3,g*c2+b*c6);v=(-ct-9*a*c3,-st+9*a*s3,-2*g*s2-6*b*s6)
    n=sum(x**2 for x in w).sqrt()
    c=(w[1]*v[2]-w[2]*v[1],w[2]*v[0]-w[0]*v[2],w[0]*v[1]-w[1]*v[0])
    sp=sum(x**2 for x in c).sqrt()/n**2
    return n,sp,[x/n for x in w]
@lru_cache(None)
def initial(n):
    d=PI/(4*n);tab=[trig((i+A(1)/2+BALL/2)*d) for i in range(n)]
    arc=[];turn=[]
    for z in tab:
        w,sp,_=wave(z,A(0));arc.append(endpoints(S*w*d,DX));turn.append(endpoints(sp,Q))
    turn=np.asarray(turn,dtype=np.int64);assert turn.min()>0
    return tab,np.asarray(arc,dtype=np.int64),np.vstack((np.zeros((1,2),dtype=np.int64),turn.cumsum(axis=0)))
def bounds(h,n,per_octant):
    tr,arc,i0=initial(n);dt=[];rt=[]
    for z in tr:
        _,sp,t=wave(z,h);dt.append(endpoints(sp,Q));rt.append([endpoints(x,Q) for x in t])
    dt=np.asarray(dt,dtype=np.int64);rt=np.maximum(-Q,np.minimum(Q,np.asarray(rt,dtype=np.int64)))
    if dt.min()<=0:raise ArithmeticError('inconclusive spherical speed')
    wh=np.vstack((np.zeros((1,2),dtype=np.int64),dt.cumsum(axis=0)))
    fl=wh[:,0].tolist();fu=wh[:,1].tolist();bl,bu=map(int,i0[-1]);hl,hu=fl[-1],fu[-1]
    tl=[];tu=[]
    for i in range(n):
        low=int(i0[i,0])*hl//bu;up=-(-int(i0[i+1,1])*hu//bl)
        a=max(0,bisect.bisect_left(fu,low)-1);b=min(n,bisect.bisect_right(fl,up))
        if b<=a:raise ArithmeticError('empty inverse angle bracket')
        tl.append(rt[a:b,:,0].min(axis=0));tu.append(rt[a:b,:,1].max(axis=0))
    tl=np.asarray(tl);tu=np.asarray(tu)
    dl=np.minimum(arc[:,0,None]*tl,arc[:,1,None]*tl)//Q
    du=-(-np.maximum(arc[:,0,None]*tu,arc[:,1,None]*tu)//Q)
    z3=np.zeros((1,3),dtype=np.int64)
    pl=np.vstack((z3,dl.cumsum(axis=0)));pu=np.vstack((z3,du.cumsum(axis=0)))
    yl=pl[:-1].copy();yu=pu[:-1].copy()
    yl[:,0]=pl[-1,1]-(pu[-1,0]-pu[:-1,0]);yu[:,0]=pu[-1,1]-(pl[-1,0]-pl[:-1,0])
    yl+=np.minimum(0,dl);yu+=np.maximum(0,du)
    stride=n//per_octant;assert stride*per_octant==n
    fold=lambda a,fun:fun(a.reshape(per_octant,stride,3),axis=1)
    yl=fold(yl,np.min)//(DX//POS);yu=-(-fold(yu,np.max)//(DX//POS))
    tl=fold(tl,np.min);tu=fold(tu,np.max)
    s0=(i0[:-1:stride,0]*ANG)//bu;s1=-(-i0[stride::stride,1]*ANG//bl)
    return yl,yu,tl,tu,s0,s1,hu
def transform(l,u,swap,k,vector):
    # X(pi/2-t)=(X_y,X_x,X_z); tangent has the extra minus on that reflected octant.
    if swap:
        l=l[:,[1,0,2]];u=u[:,[1,0,2]]
        if vector:l,u=-u,-l
    for _ in range(k):
        l,u=np.column_stack((-u[:,1],l[:,0],-u[:,2])),np.column_stack((-l[:,1],u[:,0],-l[:,2]))
    return l,u
def cover(j,den,n,count):
    h=(A(j)+A(1)/2+BALL/2)*7/(10*den)
    xl,xu,tl,tu,p0,p1,turn=bounds(h,n,count);xlo=[];xhi=[];tlo=[];thi=[];al=[];au=[]
    for k in range(4):
        for rev in (False,True):
            l,u=transform(xl,xu,rev,k,False);xlo.append(l);xhi.append(u)
            l,u=transform(tl,tu,rev,k,True);tlo.append(l);thi.append(u)
            al.append((2*k+2)*ANG-p1 if rev else 2*k*ANG+p0)
            au.append((2*k+2)*ANG-p0 if rev else 2*k*ANG+p1)
    xlo,xhi,tlo,thi=map(np.concatenate,(xlo,xhi,tlo,thi));al,au=map(np.concatenate,(al,au))
    dlow=al[None]-p1[:,None];dhigh=au[None]-p0[:,None]
    amin=np.maximum(0,np.maximum(dlow,-dhigh));amax=np.maximum(dhigh,-dlow)
    # An arc joining a double-critical pair turns through at least pi on both complementary paths.
    active=np.minimum(amax,8*ANG-amin)*turn>=4*n*ANG*Q
    dl=xlo[None]-xu[:,None];du=xhi[None]-xl[:,None]
    gap=np.maximum(0,np.maximum(dl,-du));threshold=39*POS//10
    active&=(gap*gap).sum(2)<=threshold**2
    def orth(l,u):
        a,b,c,d=dl*l,dl*u,du*l,du*u
        lo=np.minimum(np.minimum(a,b),np.minimum(c,d)).sum(2)
        hi=np.maximum(np.maximum(a,b),np.maximum(c,d)).sum(2)
        return (lo<=0)&(hi>=0)
    active&=orth(tl[:,None],tu[:,None]);active&=orth(tlo[None],thi[None])
    idx=np.argwhere(active)
    return len(idx),idx[:5].tolist()
def main():
    # Expire in time to save the exact remaining dyadic intervals on a slow host.
    start=time.monotonic();budget=920
    queue=[(j,16,1024,128) for j in range(16)];closed=[];remaining=[];history=[]
    while queue and time.monotonic()-start<budget:
        j,den,n,c=queue.pop()
        try:count,examples=cover(j,den,n,c)
        except ArithmeticError:count,examples=-1,[]
        history.append([j,den,n,c,count])
        if count==0:closed.append([j,den,n,c])
        elif den<256:
            nn=2048 if den>=64 else n;cc=256 if den>=64 else c
            queue.extend([(2*j,2*den,nn,cc),(2*j+1,2*den,nn,cc)])
        elif n<4096:
            queue.append((j,den,4096,256))
        else:remaining.append([j,den,n,c,count,examples])
        if len(history)%32==0:print('COVER',len(history),len(closed),len(queue),len(remaining),flush=True)
    from fractions import Fraction
    residual=remaining+[[*t,None,[]] for t in queue]
    total=sum((Fraction(1,q[1]) for q in closed+residual),Fraction())
    assert total==1
    out=dict(radius='39/20',whole_time='0 <= h <= 7/10',closed_time_intervals=closed,
             remaining_time_intervals=residual,history=history,elapsed=time.monotonic()-start)
    with open('whole-continuous-remote-normal-chord-cover-for-the-regular-spine.json','w') as f:json.dump(out,f)
    print('RESULT '+json.dumps(dict(closed=len(closed),remaining=len(residual),history=len(history),
          time_fraction=str(sum((Fraction(1,q[1]) for q in closed),Fraction())),first=residual[:8],
          elapsed=out['elapsed']),separators=(',',':')))
if __name__=='__main__':main()
