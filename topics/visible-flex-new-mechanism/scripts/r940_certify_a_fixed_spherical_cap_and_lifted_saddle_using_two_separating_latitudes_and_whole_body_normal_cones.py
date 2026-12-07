"""A complete fixed spherical cap, a rising translation saddle, and the whole initial distance test."""
from pathlib import Path
import json,sys,math
import numpy as np
from flint import arb
import deep,base,chart
from deep import rat,box,sq,dot,norm
from chart import J,j,ds,sn,cs,rt,at,arrays,add,scale,ell,slerp,sky,raw_sky
from scipy.special import ellipeinc
out=Path('latitude');out.mkdir(exist_ok=True)
R=rat(93,200);S=rat(23,25);E=rat(3,50);b=rat(37,20);cz=rat(-28,25);rs=b+R
nu=rat(57,200);edge=rat(-59,100);Q=10**6
def params(t):return arb(1),10-rat(99,10)*t,rat(323,100)-rat(205,100)*t,cz,b
def spin(t):return arb.pi()/8+2*t
deep.parms=params;deep.spin=spin;base.parms=params
def exactgeom(t,x,y,whole=False):
    _,m,h,_,_=params(t)
    if not (m>0 and m*E<1 and E/m<1):return False
    F,N,_=base.sadd(t,x,y,12 if whole else 0)
    A=[v-R*n-(cz if i==2 else 0) for i,(v,n) in enumerate(zip(F,N))]
    rad=sum(sq(v) for v in A)
    if not whole:return b*b-rad>rat(1,25)
    if rad>b*b:return True
    B=list(A);B[2]-=rat(7,10)*t
    # Relative to the ball center allow a mildly negative support only at the intersection.
    # The independent interior center at c+.70t e_z gives strict star support throughout.
    return dot(B,N)>rat(1,500) and (rad<b*b or dot(A,N)>rat(-61,50))
def gate():
    a=base.sweep(exactgeom,'square');c=base.sweep(exactgeom,'star')
    # Uniform upper height of the reflected-parallel graph, using z <= -h+S E m+R.
    def hi(t):_,m,h,_,_=params(arb(t));return -h+S*E*m+R
    assert max(float(hi(t).upper()) for t in (0,1))<float((cz+b*nu).lower())
    assert hi(0)<cz+b*edge
    return dict(hard_rectangle=a,whole_saddle_fan=c,full_lower_ceiling=[str(hi(0)),str(hi(1))],
        star_vertical_shift='.70*t',mixed_edge_support='> -1.22',shoulder_ball_radius='.465')
def circle(z,k,n):
    h=2*arb.pi()*rat(k,n);r=rs*(1-z*z).sqrt()
    return [r*h.cos(),r*h.sin(),cz+rs*z]
def magnitude():
    u=17*arb.pi()/32
    p=[rs*(1-nu*nu).sqrt()*u.cos(),rs*(1-nu*nu).sqrt()*u.sin(),cz+rs*nu]
    v=[deep.neg(arb(t),rat(18,25),rat(-3,4),128)[0] for t in (0,1)]
    w=[rat(29,100),rat(71,100)];X=[p,v[0]];Y=[p,v[1]]
    cv=lambda a,b:sum(q*x[a]*y[b] for q,x,y in zip(w,X,Y))
    A,B,C,D=[cv(i,j) for i,j in [(0,0),(0,1),(1,0),(1,1)]]
    mx,my=[sum(v*p[2] for v,p in zip(w,s)) for s in (X,Y)]
    v=(sum(q*(dot(x,x)+dot(y,y)) for q,x,y in zip(w,X,Y))-mx**2-my**2-2*((A*A+B*B+C*C+D*D+2*abs(A*D-B*C)).sqrt()+abs(cv(2,2)-mx*my))).sqrt()
    assert v>rat(143,100)
    return str(v)
def round_point(row,err):
    z=[]
    for x in row:
        y=int(round(float(x.mid())*Q))
        if not abs(x-rat(y,Q))<err:raise ValueError(('Cartesian round',x,y,str(err)))
        z.append(y)
    return z
def introot(x):
    a=np.sqrt(x.astype(float)).astype(np.int64)
    a-=a*a>x;a+=((a+1)*(a+1)<=x)
    if np.any(a*a>x) or np.any((a+1)*(a+1)<=x):raise ArithmeticError('integer square root')
    return a
def length(p,q):
    delta=p-q
    return introot(np.sum(delta*delta,axis=-1))
def lower(t,i,n):
    side,k=divmod(i,n//4);f=rat(8*k,n)-1;a=rat(18,25);b0=rat(3,4)
    x,y=[(a*f,-b0),(a,b0*f),(-a*f,b0),(-a,-b0*f)][side]
    return deep.neg(t,x,y,32)[0]
def times():
    den=16384;q=[(0,den)];chosen=set()
    while q:
        a,b=q.pop();l,r=rat(a,den),rat(b,den);ma,mb=params(l)[1],params(r)[1]
        # Each of the two partial derivatives in separate parameters m and 1/m has norm < .05.
        # Translation and rotation together contribute < 4.10 per unit time.
        price=(ma-mb+1/mb-1/ma)/20+rat(41,10)*(r-l)
        if price<rat(19,1000):chosen.add(a);chosen.add(b);continue
        if b-a<=1:raise ValueError('time mesh')
        mid=(a+b)//2;q.extend([(a,mid),(mid,b)])
    return [rat(i,den) for i in sorted(chosen)]
def prices(band):
    n=768;nb=512
    indexes=np.arange(band*64,(band+1)*64);N=np.arange(n)
    U=np.array([round_point(circle(nu,i,n),rat(1,1000000)) for i in range(n)],dtype=np.int64)
    C=np.array([round_point(circle(edge,i,n),rat(1,1000000)) for i in range(n)],dtype=np.int64)
    arc=[]
    for i in range(n):
        a=rs*(edge*nu+(1-edge*edge).sqrt()*(1-nu*nu).sqrt()*(2*arb.pi()*rat(i,n)).cos()).acos()
        v=int(float(a.lower())*Q)-1
        if not a>rat(v,Q):raise ValueError('enclosing spherical arc')
        arc.append(v)
    arc=np.array(arc,dtype=np.int64)
    end=length(U[0],U)-5
    # Integer lower costs for last intermediate longitude b, using rotation invariance
    # of both the spherical great circle and the upper latitude Euclidean chord.
    tail=np.min(arc[(N[:,None]-N[None,:])%n]+end[None,:],axis=1)
    def lowerrows(t):return np.array([round_point(lower(t,int(i),nb),rat(75,1000000)) for i in indexes],dtype=np.int64)
    G=length(lowerrows(arb(0))[:,None],C[None,:])-135
    lb=np.empty((len(indexes),n),dtype=np.int64)
    for i in range(len(indexes)):lb[i]=np.min(G[i,:,None]+tail[(N[None,:]-N[:,None])%n],axis=0)
    peak=np.zeros_like(lb);tt=times()
    for t in tt:peak=np.maximum(peak,length(lowerrows(t)[:,None],U[None,:])+136)
    # Two independent unknown longitude gaps enter *both* adjacent path pieces.
    # Both endpoint angular gaps enter initial distance and future chord.
    guard=2*rs*arb.pi()/n*((1-edge**2).sqrt()+(1-nu**2).sqrt())+2*rs*arb.pi()/n*(1-nu**2).sqrt()+rat(3,2)*S*(1+E**2).sqrt()/(nb//4)+rat(19,1000)
    guard_int=math.ceil(float(guard.upper())*Q)+1
    assert rat(guard_int,Q)>guard and guard_int<90000
    ans=lb-peak-guard_int;row,col=np.unravel_index(np.argmin(ans),ans.shape)
    assert int(ans[row,col])>5000,(int(ans[row,col]),int(indexes[row]),int(col),str(guard))
    np.savez_compressed(out/'all-directed-marked-chord-and-separating-latitude-costs.npz',lower_material=indexes,upper_material=N,
        initial_lb_units=lb,full_time_node_chord_upper_units=peak,continuum_allowance_units=guard_int,units=Q)
    return dict(rectangles=int(ans.size),time_stations=len(tt),barrier_stations_each=n,all_removed_allowances=str(guard),net_margin=int(ans.min())/Q,
        weakest_indices=[int(indexes[row]),int(col)],whole_cone_box_numerical_edges=False)
def bottom(t,x,y):
    m=10-9.9*t;h=3.23-2.05*t;v=np.pi/8+2*t;s=.92;e=.06
    p=e*sn(2*x);q=-e*sn(2*y);a=rt(1-m*m*p*p);b=rt(1-q*q/(m*m));d=rt(1-p*p*q*q)
    def rotate(z):return [np.cos(v)*z[0]-np.sin(v)*z[1],np.sin(v)*z[0]+np.cos(v)*z[1],z[2]]
    F=[s*ell(x,m*e),s*ell(y,e/m),s*e/2*(m*(1-cs(2*x))-(1-cs(2*y))/m)-h]
    N=[m*p*b/d,a*q/(m*d),-a*b/d]
    return rotate(F),rotate(N)
def lo_raw(t,rr,v):
    F,N=bottom(t,rr*cs(v),rr*sn(v));C=add(F,N,-.465);C[2]=C[2]-(-1.12)
    return C,ds(C,C)-1.85**2
def low(t,u):
    ofs=(u.v/(2*np.pi)+3/8)%1*4;side=np.floor(ofs).astype(int);z=J(2*(ofs-side)-1,4*u.x/np.pi,4*u.u/np.pi,4*u.xx/np.pi,4*u.xu/np.pi,4*u.uu/np.pi)
    def choose(vals):return J(*[np.choose(side,np.broadcast_arrays(*[j(p).all()[a] for p in vals],side)[:4]) for a in range(6)])
    x=choose([.72*z,.72,-.72*z,-.72]);y=choose([-.75,.75*z,.75,-.75*z]);v=at(y,x);r0=rt(x*x+y*y)
    a=r0.v.copy();b=np.full_like(a,3.0)
    for _ in range(44):
        md=(a+b)/2
        # Bisection uses the original actual graph formula with vectorized elliptic integrals.
        phase=10-9.9*t;h=3.23-2.05*t
        rx=md*np.cos(v.v);ry=md*np.sin(v.v);p=.06*np.sin(2*rx);q=-.06*np.sin(2*ry)
        aa=np.sqrt(1-(phase*p)**2);bb=np.sqrt(1-(q/phase)**2);dd=np.sqrt(1-(p*q)**2)
        ax=.46*ellipeinc(2*rx,(phase*.06)**2)-.465*phase*p*bb/dd
        ay=.46*ellipeinc(2*ry,(.06/phase)**2)-.465*aa*q/(phase*dd)
        az=.92*.03*(phase*(1-np.cos(2*rx))-(1-np.cos(2*ry))/phase)-h+.465*aa*bb/dd-(-1.12)
        inside=ax*ax+ay*ay+az*az<1.85**2;a=np.where(inside,md,a);b=np.where(inside,b,md)
    rr=J((a+b)/2);cp,g=lo_raw(t,J(rr.v,1),J(v.v));slope=g.x
    if np.min(slope)<.15:raise ValueError('lower intersection transversality')
    for _ in range(3):
        cp,g=lo_raw(t,rr,v);rr=rr-g/slope
    cp,g=lo_raw(t,rr,v);F,N=bottom(t,rr*cs(v),rr*sn(v));B=scale(cp,1/1.85);cp[2]=cp[2]+(-1.12)
    return v,r0,rr,cp,B,N,slope

def geom(t,n=48,m=384):
    u=J(np.arange(m)[None,:]*2*np.pi/m,u=np.ones((1,m)))
    x=J(np.linspace(0,1,n+1)[:,None],x=np.ones((n+1,1)))
    v,r0,rr,Q0,B,N2,sl=low(t,u);v2,t2=raw_sky(B);h=float(nu.mid());angle=np.arccos(h);cc=-1.12
    init=u;v2.v+=2*np.pi*round(float((np.pi/8+2*t-(v2.v[0,0]-init.v[0,0]))/(2*np.pi)))
    mid=(angle+float(np.min(t2.v)))/2
    def sphere(a,b):
        nn=sky(a,b);X=scale(nn,2.315);X[2]=X[2]+cc;return X,nn
    outer=slerp(x,B,N2)
    patches=[sphere(init,x*angle),sphere((1-x)*init+x*v2,(1-x)*angle+x*mid),sphere(v2,(1-x)*mid+x*t2),
             (add(Q0,outer,.465),outer),bottom(t,((1-x)*rr+x*r0)*cs(v),((1-x)*rr+x*r0)*sn(v)),
             bottom(t,(1-x)*r0*cs(v),(1-x)*r0*sn(v))]
    W=np.stack([arrays(Y,(n+1,m)) for Y,nn in patches]);N=np.stack([arrays(nn,(n+1,m))[...,0,:] for Y,nn in patches])
    T=W[...,1:3,:];G=T@T.swapaxes(-1,-2);b0=np.stack([np.sum(W[...,j,:]*N,axis=-1) for j in (3,4,5)],axis=-1)
    II=np.stack((b0[...,[0,1]],b0[...,[1,2]]),axis=-2)
    kk=max(float(np.abs(np.linalg.eigvals(np.linalg.solve(G[i,1:-1],II[i,1:-1]))).max()) for i in range(len(W)))
    X=np.concatenate([W[0,:,:,0]]+[z[1:,:,0] for z in W[1:]]);NN=np.concatenate([N[0]]+[z[1:] for z in N[1:]])
    X=np.vstack([X[0,0],X[1:-1].reshape(-1,3),X[-1,0]]);NN=np.vstack([NN[0,0],NN[1:-1].reshape(-1,3),NN[-1,0]])
    ids=1+np.arange((6*n-1)*m).reshape(-1,m);sh=np.roll(ids,-1,axis=1)
    a,b,c,d=[z.ravel() for z in (ids[:-1],ids[1:],sh[:-1],sh[1:])]
    faces=np.vstack((np.c_[np.zeros(m,dtype=int),ids[0],sh[0]],np.c_[a,b,c],np.c_[b,d,c],np.c_[ids[-1],np.full(m,len(X)-1),sh[-1]]))
    d=np.einsum('...i,...i->...',np.cross(X[faces[:,1]]-X[faces[:,0]],X[faces[:,2]]-X[faces[:,0]]),NN[faces].sum(axis=1))
    faces[d<0]=faces[d<0,::-1]
    seam=np.max(np.abs(W[:-1,-1,:,0]-W[1:,0,:,0]));nseam=np.max(np.abs(N[:-1,-1]-N[1:,0]))
    assert seam<1e-9 and nseam<1e-9 and kk<1/.464 and np.min(v2.u)>0 and np.min(t2.v)>angle and d.size==2*len(X)-4
    np.savez_compressed(out/'entire-surface-all-six-charts-with-the-fixed-spherical-cap-and-moving-saddle.npz',W=W,N=N,G=G,II=II,
        world=X,world_normal=NN,faces=faces,phase=t)
    return dict(phase=t,complete_world_points=len(X),faces=len(faces),world_seam=float(seam),normal_seam=float(nseam),curvature_peak=kk,
        initial_spherical_annulus_material_boundary=h,spherical_zone_colatitude_gap=float(np.min(t2.v)-angle),star_support=float(np.sum((X-[0,0,-1.12+.70*t])*NN,axis=1).min()))
if __name__=='__main__':
    case=sys.argv[1]
    if case=='geometry':res=gate();res['O3_four_mark_RMS']=magnitude()
    elif case.startswith('path'):res=prices(int(case[4:]))
    elif case=='curves':
        chart.parms=params;res=base.sweep(chart.lower_certificate,'top')
    else:res=geom(float(case))
    print(json.dumps(res,indent=2));(out/'result.json').write_text(json.dumps(res,indent=2))
