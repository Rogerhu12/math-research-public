"""Directed material displacement, physical image change and both endpoint diameter bounds of the balanced screw graph."""
from fractions import Fraction
from pathlib import Path
import json,math
import numpy as np
from flint import arb,ctx
ctx.prec=128
TWO=arb(2);pi=arb.pi();Q=10**7
def rat(x):
    n,d=float(x).as_integer_ratio();return arb(n)/d
def box(a,b):
    return arb((a+b)/2,((b-a)/2).upper())
def hi(z):
    v=math.ceil(float(z.upper())*Q)+2
    assert arb(v)/Q>z
    return v
def lo(z):
    v=math.floor(float(z.lower())*Q)-2
    assert arb(v)/Q<z
    return v
def features(u,p):
    ss=[(k*u).sin() for k in range(1,6)];cc=[(k*u).cos() for k in range(1,6)]
    F,b,j,h=p[:4]
    f=F+b*ss[1]+j*ss[3];d=2*b*cc[1]+4*j*cc[3];e=-4*b*ss[1]-16*j*ss[3];g=-8*b*cc[1]-64*j*cc[3]
    w=-ss[0]-3*h*ss[2];wp=-cc[0]-9*h*cc[2];wpp=ss[0]+27*h*ss[2]
    ars=[p[i] for i in (4,5,6,11,13)];brs=[p[i] for i in (7,8,10,12,14)]
    gauge=sum(a*s+b*c for a,b,s,c in zip(ars,brs,ss,cc))
    gp=sum((k+1)*(a*cc[k]-b*ss[k]) for k,(a,b) in enumerate(zip(ars,brs)))
    return f,d,e,g,w,wp,wpp,gauge,gp
def vals(y,v2):
    f,d,e,g,w,wp,wpp,_,_=y
    M=d*d+w*w;T=f*f-v2;den=M*T
    a=d*f;ap=e*f+d*d;app=g*f+3*d*e
    m1=2*(d*e+w*wp);m2=2*(e*e+d*g+wp*wp+w*wpp)
    t1=2*f*d;t2=2*(d*d+f*e)
    D1=m1*T+M*t1;D2=m2*T+2*m1*t1+M*t2
    S=a*a/den;S1=(2*a*ap-S*D1)/den;S2=(2*ap*ap+2*a*app-S*D2-2*S1*D1)/den
    return S,S1,S2
def base_peak(vv,p):
    u=0.
    for _ in range(7):
        f,g,h=vals(features(arb(str(u)),p),vv.mid())
        u-=float(g.mid())/float(h.mid())
    return u
def check_root(p,vv,physical=False):
    mid=base_peak(vv,p);a=arb(str(mid))-.085;b=arb(str(mid))+.085;root_ref=arb(str(mid));Sl=vals(features(root_ref,p),vv)[0].lower()
    assert vals(features(a,p),vv)[1]>0 and vals(features(b,p),vv)[1]<0
    intervals=[(-pi/2,a,False),(a,b,True),(b,pi/2,False)]
    pending=[]
    for left,right,peak in intervals:
        for j in range(48):
            pending.append((left+j*(right-left)/48,left+(j+1)*(right-left)/48,peak,0))
    count=0;S2max=0
    while pending:
        x,y,peak,dep=pending.pop();count+=1
        u=box(x,y);S,Sp,Spp=vals(features(u,p),vv)
        if (peak and Spp<0) or (not peak and S<Sl):
            S2max=max(S2max,hi(abs(Spp)));continue
        if dep>16:raise ArithmeticError(('root intervals',str(vv),float(x.mid()),float(y.mid()),peak,str(S),str(Spp),str(Sl)))
        h=(x+y)/2;pending.extend([(x,h,peak,dep+1),(h,y,peak,dep+1)])
    if not physical:return count
    for _ in range(75):
        t=(a+b)/2;sp=vals(features(t,p),vv)[1]
        if sp>0:a=t
        elif sp<0:b=t
        else:break
    u=box(a,b);sv=vals(features(u,p),vv)[0];assert u.rad()<arb('1e-15')
    return u,sv,arb(S2max)/Q,count
def unit(w):
    l=sum(t*t for t in w).sqrt();assert l>0;return [y/l for y in w]
def cross(x,y):
    return [x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]]
def polar(a,b,c,co,si):
    return [co*a-si*b,si*a+co*b,c]
def point(u,v,p,root,Sstar,L,prim,mode):
    f,d,e,g,w,wp,wpp,gauge,gp=y=features(u,p)
    S,Sp,Spp=vals(y,v*v);M=d*d+w*w;m=M.sqrt();om=Sstar.sqrt();r=(f*f-v*v).sqrt()/om
    D=1-S/Sstar;bottom=max(arb(0),D.lower());top=min(arb(1),D.upper())
    assert top>=0
    mag=box(bottom,top).sqrt() if bottom>0 else box(arb(0),top.sqrt())
    angsign=(u-root).sin()
    eta=mag if angsign>0 else (-mag if angsign<0 else box(-mag.upper(),mag.upper()))
    pu=v*m*eta/(f*r);zu=-om*r*m*eta/f
    if mode=='primitive':return pu,zu
    pa,z=prim;th=pa+om*gauge;co=th.cos();si=th.sin();R=p[9]
    t=v*d/(om*om*r*m);nz=-d/(om*m)
    C=polar(r,arb(0),z+v*gauge,co,si)
    outward=polar(-eta,t,nz,co,si)
    G=[a+R*b for a,b in zip(C,outward)]
    md=(d*e+w*wp)/m;rd=f*d/(om*om*r)
    tp=v*(e-d*(md/m+rd/r))/(om*om*r*m)
    nzp=-(e-d*md/m)/(om*m)
    eta_bound=(L/(2*Sstar)).sqrt()
    if not eta.contains(0):
        etad=-Sp/(2*Sstar*eta)
        lo1=max(-eta_bound.upper(),etad.lower());hi1=min(eta_bound.upper(),etad.upper())
        assert hi1>=lo1;etad=box(lo1,hi1)
    else:etad=box(-eta_bound.upper(),eta_bound.upper())
    # The derivative along the orthonormal second direction removes the known material shear.
    kn=abs(om)/f+(abs(etad)+abs(tp)+abs(nzp)+abs(pu)*(abs(t)+abs(eta)))/m
    if mode=='whole':return G,kn
    a0=r-R*eta;b0=R*t;th1=pu+om*gp
    Gp=polar(rd-R*etad-th1*b0,R*tp+th1*a0,zu+v*gp+R*nzp,co,si)
    T=unit(Gp);n=[-x for x in outward];B=[-a for a in cross(T,n)]
    return G,n,B
def physical_endpoint(p,v,stations,N):
    r,ss,L,count=check_root(p,v*v,True);step=2*pi/N;prim=[arb(0),arb(0)]
    boxes=[];marks={};curv=0
    for i in range(N):
        left=i*step;u=box(left,(i+1)*step)
        if i in stations:
            G,n,B=point(left,v,p,r,ss,L,prim,'mark')
            for j in stations[i]:
                q=2*pi*j/16;c=q.cos();s=q.sin()
                marks[(i,j)]=[g+p[9]*(c*k+s*l) for g,k,l in zip(G,n,B)]
        pu,zu=point(u,v,p,r,ss,L,None,'primitive')
        add=[step*pu,step*zu]
        at=[x+box(arb(0),arb(1))*y for x,y in zip(prim,add)]
        G,kn=point(u,v,p,r,ss,L,at,'whole');curv=max(curv,hi(kn))
        boxes.append([[lo(z),hi(z)] for z in G])
        prim=[a+b for a,b in zip(prim,add)]
    b=np.array(boxes,dtype=np.int64);dmax=0
    for k in range(0,N,64):
        d=np.maximum(b[k:k+64,None,:,1]-b[None,:,:,0],b[None,:,:,1]-b[k:k+64,None,:,0])
        dmax=max(dmax,int(np.max(np.sum(d*d,axis=-1))))
    assert curv<100*Q
    # Initial diameters for the actual scalar graphs. Width a remains 8e-5 in all phases.
    K=arb(curv)/Q;R=p[9];a=arb(8)/100000;W=arb(62)/100
    hww=R+R*R*K
    # J'' has positive core mass <=2a and two tails. With split b=.7071-.0275, eta=.055,
    # the integral of the absolute tail plus the core is <10 times the positive core mass.
    # The exact moment solve and all inequalities below apply equally to the two signs of w.
    ell=W-2*a;b=1/arb(2).sqrt()-arb('.055')/2;b2=1-arb('.055')-b
    moment1=box(arb(0),2*a) # ratio M1/M0
    right=(2*a-moment1)/ell
    c1=(b+arb('.055'))/2;c2=(b+1)/2
    massA=(right+c2)/(c1-c2);massB=-1-massA
    total=1+abs(massA)+abs(massB)
    assert total<10
    Jbound=2*a*W*total
    # The exact hard plane slice has initial unit tangent B. On ell0 its turning is bounded by 2K ell0.
    ell0=arb('.00020')
    assert K*ell0<arb('.03')
    assert (R-ell0-2*R*K*ell0)/((R+ell0)**2)*ell0>2*a
    maxheight=ell0+hww*(Jbound+2*a*a)
    diameter=arb(dmax).sqrt()/Q+2*(R+maxheight)
    return marks,dict(spine_diameter_upper_Q=hi(arb(dmax).sqrt()/Q),actual_entire_diameter_upper_Q=hi(diameter),hard_K_upper_Q=curv,physical_height_upper_Q=hi(maxheight),root=str(r),omega=str(ss.sqrt()),shape_integrals_at_period=[str(a) for a in prim],root_boxes=count)
def determinant(M):
    if len(M)==1:return M[0][0]
    return sum((-1)**j*M[0][j]*determinant([[a for k,a in enumerate(row) if k!=j] for row in M[1:]]) for j in range(len(M)))
def arbf(q):
    return arb(q.numerator)/q.denominator
def certificate(X,Y,w,sign):
    # Quantize the interval centers, then account for movement of both endpoint lists by their true enclosing balls.
    A=[];B=[];error=arb(0)
    for xs,ys in zip(X,Y):
        px=[round(float(x.mid())*Q) for x in xs];py=[round(float(x.mid())*Q) for x in ys]
        ex=sum((x-arb(z)/Q)**2 for x,z in zip(xs,px))
        ey=sum((x-arb(z)/Q)**2 for x,z in zip(ys,py))
        error=max(error,(abs(ex).upper().sqrt()+abs(ey).upper().sqrt()).upper())
        py[0]*=sign;A.append([Fraction(z,Q) for z in px]);B.append([Fraction(z,Q) for z in py])
    wei=[round(max(0.,a)*10**8) for a in w];re=sum(wei);wei=[Fraction(x,re) for x in wei]
    u=[sum(wi*y[j] for wi,y in zip(wei,A)) for j in range(3)]
    v=[sum(wi*y[j] for wi,y in zip(wei,B)) for j in range(3)]
    C=[[sum(wi*(x[i]-u[i])*(y[j]-v[j]) for x,y,wi in zip(A,B,wei)) for j in range(3)] for i in range(3)]
    sc=sum(wi*sum((x[i]-u[i])**2+(y[i]-v[i])**2 for i in range(3)) for x,y,wi in zip(A,B,wei))
    tr=sum(C[i][i] for i in range(3));a=[C[1][2]-C[2][1],C[2][0]-C[0][2],C[0][1]-C[1][0]]
    K=[[tr]+a]+[[a[i]]+[C[i][j]+C[j][i]-(tr if i==j else 0) for j in range(3)] for i in range(3)]
    hi0=Fraction(math.ceil(np.linalg.eigvalsh(np.asarray(K,float))[-1]*10**9)+2,10**9)
    M=[[hi0*(i==j)-K[i][j] for j in range(4)] for i in range(4)]
    minors=[determinant([row[:n] for row in M[:n]]) for n in range(1,5)]
    assert min(minors)>0
    lower=arbf(sc-2*hi0).sqrt()-error
    return lower,dict(orientation=sign,sites=len(w),rounded_weights=[int(ww*re) for ww in wei],weight_den=re,upper_Davenport=str(hi0),positive_minors=[str(s) for s in minors],position_error_Q=hi(error),strict_marked_lower_Q=lo(lower))
def main():
    src=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    doc=json.loads((src/'all-balanced-physical-graphs.json').read_text());z=doc['z'];p=[rat(a) for a in z['par']]
    last=doc['results'][-1];vv=[rat(x) for x in z['pitches']]
    if z['take_last_as_initial']:vv=vv[::-1]
    v2=max(abs(v) for v in vv)**2
    # Certify the unique signed extremum of the hard generator on the whole time interval.
    checks=sum(check_root(p,box(v2*j/36,v2*(j+1)/36)) for j in range(36))
    print('continued signs',checks,flush=True)
    N=8192
    qs=[round(q/float(2*np.pi)*16)%16 for q in last['q_witness']]
    us=[round(q/float(2*np.pi)*N)%N for q in last['u_witness']]
    assert min(abs(float(2*np.pi)*j/16) for j in qs if j)>0
    labels=[(i,j) for i in us for j in qs];stations={i:qs for i in us}
    (X,xbound),(Y,ybound)=[physical_endpoint(p,v,stations,N) for v in vv]
    rows=[]
    for row in last['signed_weights']:
        ids=row['labels'];low1,k=certificate([X[labels[i]] for i in ids],[Y[labels[i]] for i in ids],row['weights'],int(row['sign']))
        k['material_labels']=[labels[i] for i in ids];rows.append(k)
    lo0=min(k['strict_marked_lower_Q'] for k in rows)
    # Lower diameter from any actual two far marks on the terminal body; upper from the entire initial surface.
    mark=np.asarray([[float(a.mid()) for a in Y[l]] for l in labels])
    from scipy.spatial.distance import cdist
    ii,jj=np.unravel_index(np.argmax(cdist(mark,mark)),(len(mark),len(mark)))
    d=sum((x-y)**2 for x,y in zip(Y[labels[ii]],Y[labels[jj]])).sqrt()
    ratio=arb(lo0)/xbound['actual_entire_diameter_upper_Q']
    image=(d-arb(xbound['actual_entire_diameter_upper_Q'])/Q)/2
    print('directed-endpoints',xbound,ybound,'movement',str(ratio),'image lower',str(image),flush=True)
    rec=dict(Q=Q,full_pitch_root_boxes=checks,initial=xbound,terminal=ybound,branches=rows,marked_ratio_lower_Q=lo(ratio),terminal_labels=[labels[ii],labels[jj]],terminal_diameter_lower_Q=lo(d),image_displacement_lower_Q=lo(image))
    (out/'actual-balanced-scalar-graph-two-directed-rigid-branches.json').write_text(json.dumps(rec,indent=1))
if __name__=='__main__':main()
