"""Tight continuous diameter of the same initial graph and independent interior-time contact-spine and focal measurements."""
import json,math
from pathlib import Path
import numpy as np
from flint import arb
from scipy.optimize import minimize_scalar
from numpy.polynomial.legendre import leggauss
import certify as C
import balanced as B
import scalar_graph as G
import free_spine as F
from sections import local
TAU=2*np.pi

def osc(x):
    return (x.upper()-x.lower()).upper()
def primitive1(u,v,p,root,Sstar,L):
    f,d,e,g,w,wp,wpp,gauge,gp=y=C.features(u,p)
    S,Sp,Spp=C.vals(y,v*v);m=(d*d+w*w).sqrt();om=Sstar.sqrt();r=(f*f-v*v).sqrt()/om
    D=1-S/Sstar;lo=max(arb(0),D.lower());hi=min(arb(1),D.upper());eta=C.box(lo.sqrt(),hi.sqrt())
    asgn=(u-root).sin()
    eta=eta if asgn>0 else (-eta if asgn<0 else C.box(-eta.upper(),eta.upper()))
    limit=(L/(2*Sstar)).sqrt()
    if eta.contains(0):etap=C.box(-limit.upper(),limit.upper())
    else:
        k=-Sp/(2*Sstar*eta);etap=C.box(max(-limit.upper(),k.lower()),min(limit.upper(),k.upper()))
    md=(d*e+w*wp)/m;rd=f*d/(om*om*r)
    pu=v*m*eta/(f*r);zu=-om*r*m*eta/f
    pp=v*(md*eta+m*etap-m*eta*(d/f+rd/r))/(f*r)
    zp=-om*(rd*m*eta+r*md*eta+r*m*etap-r*m*eta*d/f)/f
    return pu,zu,pp,zp
def bounddiam(arr,Q):
    # Directed Euclidean upper from all complete true intervals. Each integer node box contains all descendants.
    b=np.asarray(arr,dtype=np.int64);n=len(b);assert n&(n-1)==0
    nodes=[b];current=b
    while len(current)>1:
        c=current.reshape(-1,2,3,2);current=np.stack([c[:,:,:,0].min(1),c[:,:,:,1].max(1)],axis=-1);nodes.append(current)
    sample=b[::max(1,n//256)]
    lo=np.maximum(0,np.maximum(sample[:,None,:,0]-sample[None,:,:,1],sample[None,:,:,0]-sample[:,None,:,1]))
    incumbent=int(np.max(np.sum(lo*lo,axis=-1)))
    upper=incumbent;N=len(nodes)-1;todo=[(N,0,N,0)];number=0
    while todo:
        h,i,k,j=todo.pop();number+=1
        a=nodes[h][i];c=nodes[k][j];d=np.maximum(a[:,1]-c[:,0],c[:,1]-a[:,0]);v=int(np.sum(d*d))
        if v<=incumbent:continue
        if h==k==0:
            upper=max(upper,v);continue
        if h>=k:
            todo.append((h-1,2*i,k,j));todo.append((h-1,2*i+1,k,j))
        else:
            todo.append((h,i,k-1,2*j));todo.append((h,i,k-1,2*j+1))
    return arb(upper).sqrt()/Q,number
def x2(a):
    if a<=0:return arb(0)
    if a>=1:return arb(1)/7+(a-1)/2+(a-1)**2/2
    return a**5*(arb('.5')-a/2+a*a/7)
def p2(a):
    return C.box(x2(a.lower()).lower(),x2(a.upper()).upper())
def initial(z,N):
    p=[C.rat(x) for x in z['par']];v=C.rat(z['pitches'][int(z['take_last_as_initial'])])
    root,Sstar,L,ct=C.check_root(p,v*v,True);step=2*C.pi/N
    prim=[arb(0),arb(0)];boxes=[];curv=0;err=[arb(0),arb(0)]
    for i in range(N):
        u0=i*step;u1=(i+1)*step;u=C.box(u0,u1);center=(u0+u1)/2
        pu,zu,dp,dz=primitive1(u,v,p,root,Sstar,L);pc,zc,_,_=primitive1(center,v,p,root,Sstar,L)
        range0=[a+C.box(arb(0),step)*b for a,b in zip(prim,[pu,zu])]
        Y,K=C.point(u,v,p,root,Sstar,L,range0,'whole');curv=max(curv,C.hi(K))
        boxes.append([[C.lo(k),C.hi(k)] for k in Y])
        for j,(f,df) in enumerate([(pc,dp),(zc,dz)]):
            e=step**2*osc(df)/8
            prim[j]+=step*f+C.box(-e,e);err[j]+=e
    diam,count=bounddiam(boxes,C.Q)
    R=p[9];K=arb(curv)/C.Q;a=arb(8)/100000;W=arb(62)/100;le=W-2*a;eta=arb('.055')
    m0=3*a/2;m1=m0*C.box(arb(0),2*a);j2=2*a*m0-m1
    b=1/arb(2).sqrt()-eta/2;c=1-eta-b
    right=(2*a*m0-m1)/le;c1=(b+eta)/2;c2=(b+1)/2
    af=(right+c2*m0)/(b*(c1-c2));bf=(-m0-af*b)/c
    mx=2*a*a
    for j in range(1024):
        x=C.box(arb(j)/1024,arb(j+1)/1024)
        y0=p2(x/eta);y1=p2((x-b)/eta);y2=p2((x-(1-eta))/eta)
        value=j2+le*x*m0+le*eta*eta*(af*(y0-y1)+bf*(y1-y2))
        mx=max(mx,abs(value).upper())
    ell=arb('.000055');assert K*ell<arb('.03') and (R-ell-2*R*K*ell)/(R+ell)**2*ell>2*a
    cmax=R+R**2*K;H=ell+cmax*(mx+2*a*a);D=diam+2*(R+H)
    row=dict(N=N,box_pairs=count,quadrature_error=[C.hi(e) for e in err],centerline_diam_Q=C.hi(diam),full_height_Q=C.hi(H),diam_Q=C.hi(D),q=C.Q)
    print('new directed initial diameter',row,flush=True);return row
def profile(z,v,n):
    p=np.asarray(z['par']);R=p[9];u=np.arange(n)*TAU/n;k=np.fft.fftfreq(n,1/n)
    y=F.data(u,p);f,d,e,_,w,wp,_=y;m=np.hypot(d,w)
    root=0.
    for _ in range(6):
        S,Sp,Spp=F.metric_speed(root,v,p,True);root-=Sp/Spp
    S=F.metric_speed(root,v,p);om=np.sqrt(S);r=np.sqrt(f*f-v*v)/om
    dr=f*d/(om*om*r);h=np.sign(np.sin(u-root))*np.sqrt(np.maximum(0,m*m-dr*dr))
    x=(u-root+np.pi/2)%np.pi-np.pi/2;idx=abs(x)<.06;nodes,ww=leggauss(12);la=(1+nodes)/2
    _,_,S2=F.metric_speed(root+x[idx,None]*la,v,p,True)
    h[idx]=np.sign(np.sin(u[idx]-root))*abs(x[idx])*m[idx]*np.sqrt(-((ww*(1-la)/2)*S2).sum(1)/S)
    gauge=sum(p[j]*np.sin((i+1)*u)+p[j2]*np.cos((i+1)*u) for i,(j,j2) in enumerate(zip((4,5,6,11,13),(7,8,10,12,14))))
    a=G.W.numericalperiodic(v*h/(f*r))+om*gauge;zz=G.W.numericalperiodic(-om*r*h/f)+v*gauge
    C0=np.column_stack([r*np.cos(a),r*np.sin(a),zz])
    nr=-h/m;na=v*d/(om**2*r*m);nz=-d/(om*m)
    normal=np.column_stack([nr*np.cos(a)-na*np.sin(a),nr*np.sin(a)+na*np.cos(a),nz]);G0=C0+R*normal
    ft=np.fft.fft(G0,axis=0);ft[abs(k)>180]=0
    d1=np.fft.ifft(ft*(1j*k[:,None]),axis=0).real;d2=np.fft.ifft(ft*(-k[:,None]**2),axis=0).real
    speed=G.W.norm(d1);T=d1/speed[:,None];kap=G.W.norm(np.cross(d1,d2))/speed**3;idx=int(kap.argmax());local=1/kap[idx]
    ii,jj=np.triu_indices(n//2,1);ii*=2;jj*=2
    delta=G0[ii]-G0[jj];cd=np.sum(delta**2,axis=1);cs=G.W.norm(np.cross(delta,T[ii]));cs2=G.W.norm(np.cross(delta,T[jj]))
    al=np.r_[0,np.cumsum(.5*TAU/n*(speed+np.roll(speed,-1)))];ar=abs(al[ii]-al[jj]);ar=np.minimum(ar,al[-1]-ar)
    radius=cd/(2*np.maximum(np.maximum(cs,cs2),1e-14));radius[ar<np.pi*.5355/2]=np.inf;j0=radius.argmin()
    return dict(v=float(v),curvature_radius=float(local),u_curvature=float(u[idx]),separated_pair_radius=float(radius[j0]),pair_u=[float(u[ii[j0]]),float(u[jj[j0]])],speedmin=float(speed.min()),speedmax=float(speed.max()))
def main():
    root=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    doc=json.loads((root/'all-balanced-physical-graphs.json').read_text());z=doc['z']
    first=initial(z,16384);D=first['diam_Q']/C.Q
    if D>2.6712:first=initial(z,65536);D=first['diam_Q']/C.Q
    vs=np.linspace(*z['pitches'],129);vs=(vs[:-1]+vs[1:])/2
    rows=[profile(z,float(v),1024) for v in vs]
    for name in ('curvature_radius','separated_pair_radius'):
        j=np.argmin([q[name] for q in rows]);print('new intervening physical radius',name,rows[j],flush=True)
    ids=set(np.linspace(0,len(vs)-1,15).astype(int))
    ids.add(int(np.argmin([q['curvature_radius'] for q in rows])));ids.add(int(np.argmin([q['separated_pair_radius'] for q in rows])))
    A=8e-5;w=.62;u=np.arange(160)*TAU/160
    qs=np.unique(np.r_[np.arange(128)*TAU/128-np.pi,np.geomspace(A/4,.65,42),-np.geomspace(A/4,.65,42),np.linspace(A,2*A,11),-np.linspace(A,2*A,11)])
    U,Q=np.meshgrid(u,qs,indexing='ij');ge=[]
    for k in sorted(ids):
        m=B.build(z,float(vs[k]),3072)
        W,_,_=G.field(m,U,Q,A,w,False);gr,N,kap,area=local(W)
        j=np.unravel_index(kap.argmax(),kap.shape)
        ge.append([float(vs[k]),float(kap[j]),float(u[j[0]]),float(qs[j[1]]),float(m['check']['hww_max'])])
    mx=max(ge,key=lambda q:q[1]);print('whole intervening physical focal',mx,'times',len(ge),'proved diameter bound',D,'focal product',mx[1]*D/10,flush=True)
    (out/'tight-initial-diameter-and-unrounded-intervening-physical-radii.json').write_text(json.dumps(dict(initial=first,raw=rows,whole=ge),indent=1))
if __name__=='__main__':main()
