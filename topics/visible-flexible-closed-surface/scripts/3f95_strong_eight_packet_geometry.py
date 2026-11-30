"""Directed whole geometry of the shaped four-pair packet sphere, including its literal envelope."""
from fractions import Fraction as Q
from math import comb,isqrt
from pathlib import Path
import importlib.util,json
HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location('J',HERE/'3f95_strong_packet_successor_gram.py');J=importlib.util.module_from_spec(sp);sp.loader.exec_module(J)
P=J.P;C=J.C;I=P.I
T=Q(83,2000);W=Q(1,100);L=Q(133,500)
H=list(map(Q.from_float,[.025,.039,.114,.158,.264,.147,.16]))
def minq(z):return Q(z.l,P.D)
def maxq(z):return Q(z.h,P.D)
def phases():
    c=(I(1)+I(5).sqrt())/4
    for i in range(3):c=((1+c)/2).sqrt()
    s=(I(1)-c**2).sqrt();c3=c*(4*c**2-3);s3=s*(3-4*s**2)
    return [(I(1),I(0)),(-s3,c3),(I(0),I(-1)),(-c3,-s3)]
def base(s):
    e=Q(1,25);j=Q(2877,12500);v=z=Q(0)
    for a,b,p in [(0,e,[0,0,3/e**2,-2/e**3]),(e,Q(1,2)-e,[1]),(Q(1,2)-e,Q(1,2)+e,[1,0,-Q(3,2)/e**2,Q(1,2)/e**3]),(Q(1,2)+e,1-e,[-1]),(1-e,1,[-1,0,3/e**2,-2/e**3])]:
        q=P.integral(list(map(Q,p)));q[0]=v;w=P.integral(q);w[0]=z
        if a<=s<=b:
            a0=1-P.at(w,s-a)/j;a1=-P.at(q,s-a)/(L*j);a2=-P.at(p,s-a)/(L**2*j)
            dp=[i*h for i,h in enumerate(p) if i];a3=-P.at(dp,s-a)/(L**3*j)
            return [a0,a1,a2,a3]
        v,z=P.at(q,b-a),P.at(w,b-a)
def jets(s):
    ans=base(s);k=7;t=[Q(0)]*8+[Q(i,8) for i in range(1,8)]+[Q(1)]*8;c=[Q(0)]*4+H+[Q(0)]*4
    for d in range(4):
        i,w=J.local_basis(t,s,k)
        ans[d]+=sum(v*y for v,y in zip(w,c[i:i+k+1]))/L**d
        c=[k*(b-a)/(t[j+k+1]-t[j+1]) for j,(a,b) in enumerate(zip(c,c[1:]))]
        t=t[1:-1];k-=1
    return ans
def invert(d):
    m=[]
    for i in range(d+1):
        x=Q(i,d)
        m.append([comb(d,j)*x**j*(1-x)**(d-j) for j in range(d+1)]+[Q(int(i==j)) for j in range(d+1)])
    for i in range(d+1):
        p=m[i][i];m[i]=[v/p for v in m[i]]
        for j in range(d+1):
            if i!=j:
                b=m[j][i];m[j]=[v-b*w for v,w in zip(m[j],m[i])]
    return [row[d+1:] for row in m]
def enclosure(split=4):
    edges=sorted({Q(i,8) for i in range(9)}|{Q(1,25),Q(23,50),Q(27,50),Q(24,25)})
    inv=[invert(7-j) for j in range(4)];floor=[1,0,0,0];ceil=[0,0,0,0];boxes=[]
    for a,b in zip(edges,edges[1:]):
        for i in range(split):
            lo=a+(b-a)*i/split;hi=a+(b-a)*(i+1)/split;q=[]
            for j in range(4):
                d=7-j;v=[jets(lo+(hi-lo)*Q(k,d))[j] for k in range(d+1)]
                c=[sum(y*z for y,z in zip(row,v)) for row in inv[j]]
                floor[j]=min(floor[j],min(c));ceil[j]=max(ceil[j],max(c));q.append((min(c),max(c)))
            boxes.append((lo,hi,q))
    return floor,ceil,boxes
def proof():
    lo,hi,boxes=enclosure()
    if lo[0]<0 or hi[0]>1 or hi[1]>0:raise ArithmeticError(('envelope is not monotone',[float(v) for v in lo],[float(v) for v in hi]))
    a1,a2,a3=[max(abs(lo[j]),abs(hi[j])) for j in (1,2,3)]
    z=phases();sr=si=I(0);amax=Q(0)
    for r,i in reversed(z):
        sr+=r;si+=i;amax=max(amax,maxq((sr**2+si**2).sqrt()))
    co=1-T**2/2;mm,qq=P.moments(10);q0=minq(qq[0]);m1=maxq(mm[1]);m2=maxq(mm[2]);m4=maxq(mm[4])
    q1=maxq(qq[1]);q2=maxq(qq[2]);m3=maxq(mm[3]);d=q0*co
    # In each orthogonal pair the mean cosine square is exactly 1/2.
    N=[T*T*m2/4,T*T*m2/2,T*T*m2/2,T**4*m4/2]
    dd=T*T*q2/(2*d);ddd=T**4*maxq(qq[4])/(2*d)
    b=N[0]/d;b1=N[1]/d+b*dd;b2=N[2]/d+(2*b1+b)*dd;b3=N[3]/d+3*(b2+b1)*dd+b*ddd
    lam=1+b;Nw=4*W;avg=Q(71,100)
    y1=Nw*(b1*maxq(qq[0])+T*T*(m2+b*q2)/2)
    y2=Nw*(b2*maxq(qq[0])+T*T*(2*b1*q2+m2+b*q2)/2)
    y3=Nw*(b3*maxq(qq[0])+3*(b2+b1)*T*T*q2/2+lam*T**4*m4/2)
    z1=amax*T*W*m1+Nw*((b1+b)*T*avg*q1+T**3*m3/4)
    z2=Nw*((b2+2*b1)*T*avg*q1+T**3*(m3+b*maxq(qq[3]))/2)
    z3=Nw*((b3+3*b2)*T*avg*q1+(3*b1+lam)*T**3*m3/2)
    cy=b1+lam*T**2;cz=(b1+lam)*T;cy2=b2+(2*b1+lam)*T**2;cz2=(b2+2*b1)*T+lam*T**3
    qy=lam*(y1+T*z1);qay=lam*(y2+T*z2)+y1*cy+z1*cz
    qaay=lam*(y3+T*z3)+2*(y2*cy+z2*cz)+y1*cy2+z1*cz2
    U=Nw*qy;Ua=Nw*qay;Uaa=Nw*qaay
    slope=1/(Q(47,100)*Q(24,25)*W);curl=T*slope
    qyy=lam*b1+4*b*slope*(y1+T*z1)+lam*curl*(T*y1+z1)
    dx=a2*U+a1*a1*Ua;dy=a1*qy;xmin=1-dx;det=xmin*co-dy*a1*y1
    nx=a1*lam*(T*y1+z1)/det;ny=(T+nx*dy)/co
    xxx=a3*U+3*a1*a2*Ua+a1**3*Uaa;xxy=a2*qy+a1*a1*qay
    hxx=nx*xxx+ny*(a2*y1+a1*a1*y2)+a2*z1+a1*a1*z2
    hxy=nx*xxy+a1*(b1*dy*nx+lam*T)
    kyy=curl+nx*a1*qyy+4*b*slope*dy*nx
    hyy=kyy*(lam**2+dy**2);F=dx*dy;vmin=xmin-F*dy
    kxx=(hxx+2*F*hxy+F**2*hyy)/vmin**2;kxy=(hxy+F*hyy)/vmin
    K=Q(9345,1000)
    if not ((K-kxx)*(K-kyy)>kxy**2 and min(K-kxx,K-kyy)>0):raise ValueError(('curvature',list(map(float,(kxx,kxy,kyy)))))
    # Top lies over the vertex hull, and every shell point lies in the
    # corresponding tube of the static plane convex body about height -h.
    height=Nw*T*avg*(m1+b*q1);hhi=Q('.11402823673215');hlo=Q('.11394034610710')
    radius=max(Q('.11501479516'),hhi+height)
    diam=maxq(I(Q('.38')**2+Q('.71')**2).sqrt())+Q('.024')+2*radius
    supp=(1-nx**2-ny**2)*(hlo-height)-Q('.38')*nx-Q('.04')*ny
    if not (det>0 and Q('.374')+a1*U<Q('.38') and supp>Q('.107') and Q('.107')>diam/10):raise ValueError('reach/diameter')
    # At t=0 the four positive packets have c=(1,-sin(3pi/40),0,-cos(3pi/40)).
    # sum of the full positive signed vertical increments is negative; the graph
    # rises on the first, then is nonincreasing, reaching zero at the right.
    unit=maxq(z[1][0]+z[3][0]+I(1))
    sign_margin=-unit-(4*(T*T/6+b))
    if sign_margin<=0:raise ValueError('volume difference')
    yh=W*(1+b)/2
    zh=W*T*m1*(max(-minq(z[0][0]+z[1][0]+z[3][0]),Q(0))+Q(1,2)+Q(9,2)*(T*T/6+b))
    held=(Q('.67')-yh)*(2*T-(2*T)**3/6)-2*hhi*(2*T)**2/2-2*zh
    if not (held>diam/20 and Q('.2159998')>diam/5):raise ValueError('held/frame')
    vals=dict(a1=a1,a2=a2,a3=a3,amax=amax,curv=K,kxx=kxx,kxy=kxy,kyy=kyy,nx=nx,ny=ny,
       height=height,minimum_support=supp,min_projection=det,D=diam,reach=Q('.107'),reach_over_D=Q('.107')/diam,held=held,held_ratio=held/diam,fixed=Q('.2159998')/diam,volume_sign=sign_margin)
    return dict(count=len(boxes),values={k:float(v) for k,v in vals.items()},directed={k:[I(v).l,I(v).h] for k,v in vals.items()},units=P.D)
if __name__=='__main__':print(json.dumps(proof()))

