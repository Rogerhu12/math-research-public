"""An actual periodic C5 material rim and its possible multiple-maximum directions."""
from pathlib import Path
import math,sys,json,hashlib
import numpy as np
from flint import arb,ctx
from r940_use_a_compact_convex_maximum_and_a_translated_rolling_support_to_close_the_single_seat_positive_cap import Curve,TAU
ctx.prec=180
def ex(v):
    n,d=float(v).as_integer_ratio();return arb(n)/d
def hu(x,y):return x.union(y)
def mag(x):return abs(x).upper()
def hull(v):return hu(min(x.lower() for x in v),max(x.upper() for x in v))
def square_bound(a):
    lo=max(arb(0),a.lower(),-a.upper());hi=mag(a)
    return hu((lo*lo).lower(),(hi*hi).upper())
def norm(x):return sum((square_bound(a) for a in x),arb(0)).sqrt()
def mul(x,y):return [sum(x[j]*y[i-j] for j in range(i+1)) for i in range(min(len(x),len(y)))]
def inv(x):
    out=[1/x[0]]
    for i in range(1,len(x)):out.append(-sum(x[k]*out[i-k] for k in range(1,i+1))/x[0])
    return out
def root(x):
    a=[x[0].sqrt()]
    for i in range(1,len(x)):a.append((x[i]-sum(a[j]*a[i-j] for j in range(1,i)))/(2*a[0]))
    return a
def add(x,y):return [a+b for a,b in zip(x,y)]
def sub(x,y):return [a-b for a,b in zip(x,y)]
def summul(x,y):return list(map(sum,zip(*[mul(a,b) for a,b in zip(x,y)])))
def unit(x):
    sq=summul(x,x);sq[0]=sum((square_bound(v[0]) for v in x),arb(0))
    if not sq[0]>0:raise ArithmeticError("vanishing normalized vector")
    q=inv(root(sq));return [mul(a,q) for a in x]
def der(x):return [(i+1)*a for i,a in enumerate(x[1:])]
def cross(a,b):
    return [sub(mul(a[(i+1)%3],b[(i+2)%3]),mul(a[(i+2)%3],b[(i+1)%3])) for i in range(3)]
def quotient(x,y):return mul(x,inv(y))
def angle(x,y):
    pi=arb.pi()
    if x>0 and mag(y)<2*mag(x):return (y/x).atan()
    if y>0:return pi/2-(x/y).atan()
    if y<0:return -pi/2-(x/y).atan()
    if x<0:return pi+(y/x).atan()
    return None
def bins(a,n):
    if a is None:return range(n)
    s=a*n/(2*arb.pi())
    lo=math.floor(float(s.lower())-1e-8);hi=math.floor(float(s.upper())+1e-8)
    return {k%n for k in range(lo,hi+1)}
def split(a):
    L=[a[0]];R=[a[-1]]
    while len(a)>1:
        a=[[(x+y)/2 for x,y in zip(u,v)] for u,v in zip(a[:-1],a[1:])]
        L.append(a[0]);R.append(a[-1])
    return L,R[::-1]
def local(a,h,order=4):
    J=[]
    for k in range(order+1):
        J.append([hull([row[i] for row in a])/math.factorial(k) for i in range(6)])
        m=len(a)-1
        a=[[m*(x-y)/h for x,y in zip(v,u)] for u,v in zip(a[:-1],a[1:])]
    return [list(v) for v in zip(*J)]
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
    fs=[]
    for name,sha in cfg['members']:
        f=next(Path(sys.argv[3]).rglob(name));assert hashlib.sha256(f.read_bytes()).hexdigest()==sha;fs.append(np.load(f))
    raw,cap=fs;n=len(raw['k']);r=ex(cap['radius']);tau,sh,q0,delta,d0,donor=json.loads(str(cap['parameters']))
    tau,sh,q0,delta,d0=map(ex,[tau,sh,q0,delta,d0]);curve=Curve(raw,float(r));v=np.arange(n)*TAU/n
    jets=np.stack([curve.f(v,k) for k in range(6)],axis=1)
    degree=11;h=ex(TAU)/n;S=[[h**k/math.prod(range(degree-k+1,degree+1))*math.comb(i,k) for k in range(i+1)] for i in range(6)]
    def coefficients(a,sg):
        return [[sum(S[i][k]*sg**k*ex(a[k,j]) for k in range(i+1)) for j in range(6)] for i in range(6)]
    angles=cfg['bins'];unresolved_inflections=[];angle_mid=[];angle_width=arb(0);edge_ex=arb(1e5);local_ex=arb(1e5);edge_min=[None]*angles;curve_bad=[];critical=[];rough=[]
    speedmin=arb(1e5);phimin=arb(1e5);acc=arb(0);rad0=arb(0);radS=arb(0);min_bin=arb(1e5)
    coeffC=arb(0);coeffCp=arb(0);coeffCpp=arb(0);coeffCmin=arb(1e5)
    bpmax=arb(0);bppmax=arb(0);minB=arb(10);maxB=arb(-10)
    Kprime=2*ex(json.loads(str(raw['fixed_seed']))['radial'][2])**2*131072
    for i in range(n):
        ctr=coefficients(jets[i],1)+coefficients(jets[(i+1)%n],-1)[::-1];pieces=[ctr]
        for _ in range(cfg['subdivisions']):pieces=[v for a in pieces for v in split(a)]
        for a in pieces:
            ff=local(a,h/len(pieces));X=ff[:3];D=[der(x) for x in X]
            T=unit(D);proj=summul(T,ff[3:]);N=unit([sub(x,mul(proj,y)) for x,y in zip(ff[3:],T)])
            V=cross(N,T);Y=[sub(x,[r*z for z in nn]) for x,nn in zip(X,N)]
            Yt=[der(x) for x in Y];Ytt=[der(x) for x in Yt];Nt=[der(x) for x in N]
            bn=cross(Yt,Ytt);bnv=[a[0] for a in bn];bm=norm(bnv)
            min_bin=min(min_bin,bm.lower())
            if not bm>0:unresolved_inflections.append(i)
            else:
                bnval=[a/bm for a in bnv]
                for sig in [-1,1]:
                    x,y,z=[a*sig for a in bnval];curve_bad.append((list(bins(angle(x,y),angles)),z))
            x,y,z=[nn[0] for nn in N]
            theta=angle(x,y)
            if theta is None:raise ArithmeticError("missing normal azimuth")
            angle_mid.append(float(theta.mid()));angle_width=max(angle_width,(theta.upper()-theta.lower()).upper())
            YY=[a[0] for a in Y];normal=[x,y,z];DC=list(map(ex,donor))
            support=sum(v*w for v,w in zip(YY,normal))-DC[0]*z-norm([a*t for a,t in zip(DC[1:],normal)])
            edge_ex=min(edge_ex,support.lower());local_ex=min(local_ex,(-sum(t[0]*a for t,a in zip(Ytt,normal))).lower())
            for j in bins(theta,angles):
                edge_min[j]=z.lower() if edge_min[j] is None else min(edge_min[j],z.lower())
            cr=Yt[0][0];cr2=Ytt[0][0];critical.append((1 if cr>0 else -1 if cr<0 else 0,1 if cr2>0 else -1 if cr2<0 else 0))
            rr=[y[0] for y in Y];rad0=max(rad0,norm(rr).upper());rr[2]+=sh;radS=max(radS,norm(rr).upper())
            acc=max(acc,norm([z[0] for z in Ytt]).upper())
            v=root(summul(D,D));speedmin=min(speedmin,v[0].lower())
            xx,yy,zz=N;dx,dy,dz=Nt
            ph=quotient(sub(mul(xx,dy),mul(yy,dx)),add(mul(xx,xx),mul(yy,yy)))
            if not ph[0]>0:raise ArithmeticError(("normal longitude not regular",i,str(ph[0])))
            phimin=min(phimin,ph[0].lower());clat=root(sub([arb(1),arb(0),arb(0),arb(0)],mul(zz,zz)))
            B0=zz[0].asin();B=[B0]+[v/(j+1) for j,v in enumerate(quotient(dz,clat))]
            Lt=[arb.pi()/2-B[0]]+[-a for a in B[1:]]
            bp=quotient(der(B),ph);bpp=quotient(der(bp),ph)
            minB=min(minB,B0.lower());maxB=max(maxB,B0.upper());bpmax=max(bpmax,mag(bp[0]));bppmax=max(bppmax,mag(bpp[0]))
            kn=quotient(summul(Nt,T),v);mn=quotient(summul(Nt,V),v);ratio=quotient(mn,kn);eta=quotient(bp,clat)
            def addone(z):return [1+z[0]]+z[1:]
            E=addone(mul(ratio,ratio));Bfac=quotient(Lt,root(addone(mul(eta,eta))))
            if not (kn[0]>0 and Bfac[0]>0):raise ArithmeticError(("nonpositive cusp source",i,str(kn[0]),str(Bfac[0])))
            g=mul(mul(root(kn),root(mul(E,root(E)))),mul(Bfac,root(Bfac)))
            g=[2*arb(2).sqrt()/3*a/Kprime.sqrt() for a in g]
            gp=quotient(der(g),ph);gpp=quotient(der(gp),ph)
            coeffCmin=min(coeffCmin,g[0].lower());coeffC=max(coeffC,mag(g[0]));coeffCp=max(coeffCp,mag(gp[0]));coeffCpp=max(coeffCpp,mag(gpp[0]))
    if any(a is None for a in edge_min):raise ArithmeticError("incomplete angle bins")
    # A cyclic sign-changing interval with monotone derivative carries exactly one critical point.
    good_nonzero=next(i for i,v in enumerate(critical) if v[0]);t=critical[good_nonzero:]+critical[:good_nonzero+1]
    mono=[];i=0
    while i<len(t)-1:
        j=i+1
        while not t[j][0]:j+=1
        sigs={v[1] for v in t[i+1:j]}
        ok=len(sigs)==1 and 0 not in sigs
        if j>i+1:mono.append([i,j,t[i][0],t[j][0],ok])
        elif t[i][0]!=t[j][0]:raise ArithmeticError("opposite strict endpoint signs")
        i=j
    cut=(acc*(ex(TAU)/1024)**2/8+delta)/sh-q0
    unresolved=[(j,z) for j,z in curve_bad if not z.lower()>cut.upper() and any(not z.upper()<edge_min[k] for k in j)]
    B=hull([minB,maxB]);L=(arb.pi()/2-B).lower();cb=hull([minB,(33*maxB+67*arb.pi()/2)/100]).cos().lower()
    c=coeffC;cp=coeffCp;cpp=coeffCpp;wx=bpmax/L;wb=1/L;wxx=bppmax/L+2*wx**2;wxb=bpmax/L**2
    v0=arb(3)/2*d0.sqrt()*arb(67)/100;dv=arb(3)/2*d0.sqrt();cs=arb(2772)/1024*100/52;css=arb(13860)/256*(arb(100)/52)**2
    vp=dv+v0*cs;vpp=2*cs*dv+css*v0;hh=c*v0;hp=cp*v0+c*vp*wx;hb=c*vp*wb;orb=hh+hp/cb+hb
    aa=(cpp*v0+2*cp*vp*wx+c*vp*wxx+c*vpp*wx**2)/cb**2+hb/cb+hh
    ab=(cp*vp*wb+c*vpp*wx*wb+c*vp*wxb+hp/cb)/cb
    cc=c*vpp*wb**2+hh;loss=max((aa+ab).upper(),(cc+ab).upper())
    radius=r+min(arb(0),sh*q0)-loss
    dmax=2*(max(rad0,radS,mag(ex(donor[0])+sh)+max(ex(a) for a in donor[1:]))+r+max(arb(0),(tau*arb(1025).log()+sh*q0).upper())+delta/2+orb)
    unw=np.unwrap(np.r_[angle_mid,angle_mid[0]]);winding=(unw[-1]-unw[0])/(2*np.pi)
    rim_margin=-sh*(maxB.sin()+q0)-tau*arb(1025).log()+min(arb(0),edge_ex)-delta
    J=dict(cells=len(critical),normal_winding=float(winding),max_azimuth_width=str(angle_width),
        max_difference_consecutive_azimuth_midpoints=float(np.max(abs(np.diff(unw)))),true_rim_against_donor=str(edge_ex),strict_rim_branch_margin=str(rim_margin),
        true_rim_local_exposure=str(local_ex),possible_inflections=len(unresolved_inflections),possible_inflection_addresses=unresolved_inflections[:10],min_speed=str(speedmin),min_normal_longitude_derivative=str(phimin),min_cross=str(min_bin),upper_active_nz=str(cut),
        unresolved_binormal_boxes=len(unresolved),horizontal_root_components=mono,rolling_acceleration=str(acc),whole_cusp_radius_loss=str(loss),
        cusp_source_lower=str(coeffCmin),cusp_derivative_bounds=list(map(str,[coeffC,coeffCp,coeffCpp])),signed_radius_lower=str(radius),reflected_diameter_upper=str(dmax))
    f=out/'shared-five-jets-of-the-complete-swept-one-seat-rim.npz';np.savez_compressed(f,shared=jets,period=TAU)
    J['member']=hashlib.sha256(f.read_bytes()).hexdigest();J['caustic_examples']=[(j[:3],str(z)) for j,z in unresolved[:3]]
    (out/'periodic-rim-and-whole-spherical-binormal-coverage.json').write_text(json.dumps(J))
    print(json.dumps(J),flush=True)
if __name__=='__main__':main()
