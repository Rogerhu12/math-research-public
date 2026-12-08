"""Directed few-ball chain on the changed wing-passage geometry."""
import json,pathlib
import numpy as np
from scipy.special import ellipe
from flint import arb,ctx
ctx.prec=100
pi=arb.pi()
def rat(n,d):return arb(n)/d
R=rat(11,5);za=rat(9,50);c=rat(17,25);d=rat(3,25);k=rat(63,100)
def sc(q):return q.sin(),q.cos()
def vecadd(x,y):return [a+b for a,b in zip(x,y)]
def scale(q,x):return [q*a for a in x]
def sub(x,y):return [a-b for a,b in zip(x,y)]
def norm(x):return sum((a**2 for a in x),arb(0)).sqrt()
def bend(X):
    x,y,z=X;s,co=sc(k*x)
    return [(1/k-z)*s,y,1/k-(1/k-z)*co]
def angles(i,n):return 2*pi*i/n
def enclosing_ellipse():
    n=2**14
    val=arb(0)
    for i in range(n):
        s,co=sc(arb(2*i+1,1)*pi/n)
        val+=(s**2+(d*co)**2).sqrt()
    return (1-c)*n/val
a=enclosing_ellipse();b=d*a
def support(s,co):
    H=((a*co)**2+(b*s)**2).sqrt()
    return co*(c+a*a/H),s*(c+b*b/H),c+a*a*b*b/H**3
def frame(i,nt):
    sn,co=sc(angles(i,nt));v=-4*za*sn*co;speed=(R*R+v*v).sqrt()
    return [R*co,R*sn,za*(co*co-sn*sn)],[co,sn,arb(0)],[v*sn/speed,-v*co/speed,R/speed]
def nodes():
    p=next(pathlib.Path('.').rglob('full-nonplanar-torus-initial-and-selected-large-folds.npz'))
    z=np.load(p);route=z['path_3'];nt,nu=z['end_3'].shape[:2]
    den=2**20
    nang=4096;u=np.linspace(0,2*np.pi,nang+1);co=np.cos(u);sn=np.sin(u)
    af=np.pi*.32/(2*ellipe(1-.12**2));bf=.12*af;hs=np.hypot(af*co,bf*sn)
    p0=co*(.68+af*af/hs);p1=sn*(.68+bf*bf/hs);q=.68+af*af*bf*bf/hs**3
    table=[];cache={}
    for index in route:
        i,j=divmod(int(index),nu)
        if i not in cache:
            t=2*np.pi*i/nt;st=np.sin(t);ct=np.cos(t);v=-.72*st*ct;vs=np.hypot(2.2,v)
            E=np.array([ct,st,0]);H=np.array([v*st/vs,-v*ct/vs,2.2/vs])
            xyz=np.array([2.2*ct,2.2*st,.18*(ct*ct-st*st)])+p0[:,None]*E+p1[:,None]*H
            tangent=-sn[:,None]*E+co[:,None]*H;tangent[:,0]*=(1-.63*xyz[:,2])
            speed=q*np.linalg.norm(tangent,axis=1)
            ar=np.r_[0,np.cumsum((speed[:-1]+speed[1:])*(np.pi/nang))]
            cache[i]=ar/ar[-1]
        v=np.interp(j/nu,cache[i],u)/(2*np.pi)
        table.append((i,round(v*den)%den))
    return table,nt,den
def ballpoints(lab,nt,den):
    n=8192;box=[]
    for j in range(n):
        sn,co=sc(arb(2*j+1,1)*pi/n)
        x,z,q=support(sn,co)
        box.append((sn,co,z,q))
    out=[];frames={}
    for i,j in lab:
        if i not in frames:
            A,E,H=frame(i,nt);length=arb(0)
            for sn,co,p1,q in box:
                # E has zero vertical coordinate. In the bending frame only x changes speed.
                ax=1-k*(A[2]+p1*H[2])
                vx=-sn*E[0]+co*H[0];vy=-sn*E[1]+co*H[1];vz=co*H[2]
                length+=q*norm([ax*vx,vy,vz])
            factor=n/length
            frames[i]=(A,E,H,factor,bend(A))
        A,E,H,factor,O=frames[i];sn,co=sc(angles(j,den));p0,p1,q=support(sn,co)
        P=bend(vecadd(A,vecadd(scale(p0,E),scale(p1,H))))
        out.append(vecadd(O,scale(factor,sub(P,O))))
    return out
def best_chain(chords,delta,threshold):
    n=len(chords);rad=.64
    x=(chords+2*delta)/(2*rad)
    weight=np.full_like(x,np.inf);good=x<1
    weight[good]=2*rad*np.arcsin(x[good])
    dist=np.full(n,np.inf);dist[0]=0;backs=[]
    for m in range(1,n):
        q=dist[:,None]+weight
        parent=np.argmin(q,axis=0);dist=q[parent,np.arange(n)];backs.append(parent)
        if dist[-1]<threshold:
            j=n-1;route=[j]
            for row in reversed(backs):j=int(row[j]);route.append(j)
            return route[::-1]
    return None
def main():
    labels,nt,den=nodes();pts=ballpoints(labels,nt,den);n=len(pts)
    cs=np.full((n,n),np.inf)
    for i in range(n):
        for j in range(i+1,n):cs[i,j]=float(norm(sub(pts[i],pts[j])).upper())
    lim=rat(32,5)*(rat(999999,1000001)).sqrt()
    lo=0.;hi=.075
    for _ in range(17):
        delta=(lo+hi)/2
        if best_chain(cs,delta,float(lim.lower())-2e-7):lo=delta
        else:hi=delta
    certificates=[]
    for dd in sorted(set([0,int(np.floor(10000*lo))]),reverse=True):
        delta=rat(dd,10000);ids=best_chain(cs,dd/10000,float(lim.lower())-2e-7)
        if ids is None:continue
        arcs=[];rad=rat(16,25)
        for i,j in zip(ids[:-1],ids[1:]):
            chord=norm(sub(pts[i],pts[j]))+2*delta
            assert chord<2*rad
            arcs.append(2*rad*(chord/(2*rad)).asin())
        total=sum(arcs,arb(0));assert total<lim
        certificates.append(dict(near=dd/10000,sites=len(ids),labels=[labels[i] for i in ids],
                    world=[[str(b) for b in pts[i]] for i in ids],arc_upper=[float(a.upper()) for a in arcs],
                    length_upper=float(total.upper()),margin_lower=float((lim-total).lower())))
    if not certificates:raise ArithmeticError('interval path did not exclude the near family')
    out=dict(route_nodes=n,axis_denominator=nt,support_angle_denominator=den,
              ellipse_major=str(a),fixed_initial_chord=6.4,rolling_radius=.64,certificates=certificates)
    with open('directed-unregistered-wing-passage-chain-and-complete-surface-obstruction.json','w') as f:json.dump(out,f)
    print('RESULT '+json.dumps({**out,'certificates':[{k:v for k,v in g.items() if k not in ('world','arc_upper')} for g in certificates]},separators=(',',':')))
if __name__=='__main__':main()
