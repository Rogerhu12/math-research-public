"""Directed radial-pose integration for the two full new hard component windows."""
from fractions import Fraction
import json,math,sys
from pathlib import Path
from flint import arb,ctx
import radial
ctx.prec=120
rat=radial.num;hull=radial.hull;zero=arb(0);one=arb(1);pi=arb.pi()
C=rat('.40');d=rat('.25');B=rat('2.415662')
G=rat('1.002');tau=rat('.0003');side=rat('.001');ecc=rat('.035');sm=rat('.0001')
cases=[['1.2402592404322312','2.5151701053012676','4.615744093951264','2.0060486146134133'],
       ['1.25','2.5198036025709607','4.6029509614521595','2.006083777284908']]
pairs=((-1,0,1),(1,0,1),(0,-1,1),(0,1,1),(-1,1,2),(1,-1,2))
def sq(x):
    lo=x.lower();hi=x.upper()
    a=lo*lo if lo>0 else hi*hi if hi<0 else zero
    return hull(a,max(lo*lo,hi*hi))
def norm(*v):
    x=sum(sq(z) for z in v);a=x.lower();b=x.upper()
    return hull(a.sqrt() if a>0 else zero,b.sqrt() if b>0 else zero)
def qmul(a,b):
    x,y,z,w=a;f,g,h,k=b
    return (w*f+x*k+y*h-z*g,w*g-x*h+y*k+z*f,w*h+x*g-y*f+z*k,w*k-x*f-y*g-z*h)
def frame(q):
    x,y,z,w=q
    return (1-2*(y*y+z*z),2*(x*y+w*z),2*(x*z-w*y)),(2*(x*z+w*y),2*(y*z-w*x),1-2*(x*x+y*y))
def distance(rho,z,a,ell,j):
    top=norm((a-rho).max(0).max(rho-ell),z-j)
    bot=norm((rho-ell).max(0),z+2*G+j)
    x=rho-ell;v=z+G
    circ=abs(norm(x,v)-(G+j));edge=norm(x,abs(v)-(G+j))
    if x<0:circ=edge
    elif not x>0:circ=circ.min(edge)
    return top.min(bot).min(circ)-(ecc+sm+2*tau+side)
def axial_extent():
    # g-rs differs by at most tau; all lower-coordinate witnesses use the narrower exact interval.
    g=zero
    for i in range(512):
        x=hull(arb(i)/512,arb(i+1)/512);theta=tau/G*(x**3-x**4/2)
        g+=tau*(theta.cos()+theta.sin())/512
    return g+G*((tau/(2*G)).cos()-(tau/(2*G)).sin())
SPAN=axial_extent()
def test(X,N,rx,rn,l,H,a):
    ell=a+rat('.004');rho=[];z=[]
    for i in (-1,0,1):
        rho.append(norm(l*X[0]-i*N[0],l*X[1]-i*N[1]));z.append(H-l*X[2]+i*N[2])
    vals=[distance(rho[i+1],z[i+1],a,ell,j)-k-rx-abs(i)*rn for i,j,k in pairs]
    # Combined enclosing diameter below 9.999. Each sphere around a true cap center has radius one.
    L=ell+ecc+sm+G-1+tau
    zz=abs(z[0]+1).max(abs(z[0]+2*(G+tau)+side-1))
    vals+=[rat('9.999')-2-norm(rho[0]+L,zz)-rx-rn,
           rat('9.999')-2-2*(norm(rho[0],z[0]-H+rat('.65'))+rx+rn)]
    # A positive direct distance from the upper disk to the entire lower component
    # above two removes every bare all-phase cross chord below twice the unit radius.
    vals.append(distance(rho[1],z[1],a,ell,0)-rx-2)
    return vals
def grid(target,n=8000,group=5):
    h=arb(1)/n;span=hull(zero,h);p0=rat('.001')
    Z,c,s,_,_,_,B0=radial.center(C,d,p0)
    P=hull(zero,p0);w=1/(1-d*sq(P)).sqrt();cbox=hull(rat('.99998'),rat('1.00002'))
    V=1/(1+sq(P)*hull(1-C*C-rat('.00006'),1-C*C+rat('.00006'))).sqrt()
    blocks=[(zero,p0,(V*cbox,V*C*w**3,V*w*cbox,V))]
    first=n//1000;beg=first;box=None
    for i in range(first,4*n):
        x=arb(i)/n;P=hull(x,arb(i+1)/n)
        _,V0,dZ0,dc0,_,_,_,_,_,_=radial.derivatives(x,Z,c,C,d)
        for pad in (2,4,8,16,32,64,128,256):
            Zb=Z+hull(-h*pad,h*pad);cb=c+hull(-h*pad,h*pad)
            if not Zb>0:continue
            rd=radial.derivatives(P,Zb,cb,C,d)
            if radial.subset(Z+span*rd[2],Zb) and radial.subset(c+span*rd[3],cb):break
        else:raise ArithmeticError(('radial enclosure',i))
        for _ in range(2):
            Zb=Z+span*rd[2];cb=c+span*rd[3];rd=radial.derivatives(P,Zb,cb,C,d)
        w,V,dZ,dc,Z2,c2,Vp,_,_,_=rd
        ds=(V*cb,V*C*w**3,V*w*cb,V)
        box=ds if box is None else tuple(hull(a,b) for a,b in zip(box,ds))
        Z+=h*dZ0+h*h/2*Z2;c+=h*dc0+h*h/2*c2;s+=h*V0+h*h/2*Vp
        if (i-beg+1==group) or s>target:
            blocks.append((arb(beg)/n,arb(i+1)/n,box));beg=i+1;box=None
        if s>target:return blocks
    raise ArithmeticError('positive rim not reached')
def calc(k,slab,out):
    end,l,H,a=map(rat,cases[k]);steps=grid(end);nphi=384
    lo=None;openrows=[];count=0;max_x=0.;max_n=0.
    for idx in range(slab,nphi,8):
        th=(arb(idx)+arb(1)/2)*pi/(2*nphi)
        # Starting azimuth zero in the radial frame preserves the horizontal radii and z.
        si=(2*th).sin();co=(2*th).cos()
        q=(zero,zero,zero,one);X=[zero,zero,zero];rot=zero;err=zero
        for j,(left,right,ds) in enumerate(steps):
            dp=right-left;A,J,K,V=ds
            am,jm,km,vm=[v.mid() for v in ds]
            gx=am*si;gy=km*co-jm
            ed=abs(A-am)+abs(J-jm)+abs(K-km)
            ang=norm(gx,gy)
            et,N=frame(q)
            # Columns and vectors remain narrow Arb enclosures of the exact rational Cayley history.
            # Movement to any intermediate radius is at most dp*V; angular displacement is P*du.
            dd=dp*V.upper()+right*pi/(4*nphi)
            rx=(err+dd)*l;rn=rot+B*dd
            v=test(X,N,rx,rn,l,H,a)
            count+=1
            if not all(t>0 for t in v):openrows.append((idx,j,[float(t.lower()) for t in v]))
            lowers=[math.nextafter(float(t.lower()),-math.inf) for t in v]
            lo=lowers if lo is None else list(map(min,zip(lo,lowers)))
            max_x=max(max_x,float(rx.upper()));max_n=max(max_n,float(rn.upper()))
            # Compare the true frame to the frozen body angular velocity by bi-invariance of SO(3).
            # The unit Cayley increment rotates through 4 atan(h*|omega|/4).
            z1=dp*gx/4;z2=dp*gy/4;rr=z1*z1+z2*z2
            inc=(2*z1/(1+rr),2*z2/(1+rr),zero,(1-rr)/(1+rr))
            err+=dp*(abs(V-vm)+V.upper()*(rot+dp*(ang+ed))).upper()
            rot+=(dp*ed+(dp*ang)**3/48).upper()
            X=[x+dp*vm*y for x,y in zip(X,et)]
            q=qmul(q,inc)
        assert all(x.is_finite() for x in X+list(q))
    out.mkdir(parents=True,exist_ok=True)
    result=dict(case=k,slab=slab,nphi=nphi,step_count=len(steps),passed=count-len(openrows),unresolved=len(openrows),
                lower=lo,rx=max_x,rn=max_n,open_rows=openrows)
    (out/'cover.json').write_text(json.dumps(result,separators=(',',':')))
    print('DIRECTED_POSITIVE_EXIT_LID',k,slab,count,len(openrows),lo,max_x,max_n,flush=True)
if __name__=='__main__':calc(int(sys.argv[1]),int(sys.argv[2]),Path(sys.argv[3]))
