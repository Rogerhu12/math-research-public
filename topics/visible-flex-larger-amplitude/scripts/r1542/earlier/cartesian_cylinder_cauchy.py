"""Develop the actual finite cylindrical disk through a radial negative-K pocket.

The x-axis Cauchy data outside the disk are a chosen input. The whole-width
trial continues with a compensating signed pocket and a flat circular metric.
Its terminal geometry and regularity are outputs, independent of that metric.
"""
import json
import numpy as np
from scipy.interpolate import BPoly, RectBivariateSpline
from scipy.special import erf
from cylindrical_hard_gate import RY, sw, collar, low, diameter

ELL = .075
HARDWARE = [[2.290738455820829,0.890353552531451,0.3458233474195004,0.36264387059956793,0.031146894851699473,5.325467840551485,1.7265289361868055,-0.02199214417487383,-0.04228553861379625],[2.2695034870877864,0.9253118334710598,0.31635234847664834,0.35838837224990133,0.024389312950894238,5.674119506332819,1.8304111687652767,0.029709122702479385,0.09055620789527893]]

class Radial:
    def __init__(self, c, end, rc):
        self.c,self.end = c,end
        self.join = .28
        rr,pp,aa,bb=self.negative(np.array([1+self.join]))
        self.bridge=BPoly.from_derivatives([1+self.join,1+end],
             [[float(z[0]) for z in (rr,pp,aa,bb)],[rc,1.,0.,0.]])
        self.rc=rc

    def negative(self,r):
        v=np.maximum(0.,r-1)
        z=np.exp(-(v/ELL)**2)
        t=np.sqrt(np.pi)*ELL/2*erf(v/ELL)
        return (r+self.c*(v*v/2-v*t+ELL**2/2*(1-z)), 1+self.c*(v-t),
                self.c*(1-z), self.c*2*v/ELL**2*z)

    def at(self,s):
        r,p,a,_=self.negative(s)
        if self.end is not None:
            mid=(s>1+self.join)&(s<=1+self.end)
            if np.any(mid):
                for i,row in enumerate((r,p,a)):
                    row[mid]=self.bridge(s[mid],nu=i)
            ext=s>1+self.end
            r[ext]=self.rc+s[ext]-1-self.end
            p[ext]=1
            a[ext]=0
        return r,p,a

def chart(x,y,profile):
    s=np.hypot(x,y)
    ss=np.where(s>0,s,1.)
    er=x/ss; ey=y/ss
    er=np.where(s>0,er,1.)
    R,p,dd=profile.at(s)
    h=np.where(s>0,R/ss,1.)
    if h.min()<=.02:raise ArithmeticError('radial metric lost positivity')
    hi=1/(h*h)
    gxx=er*er+hi*ey*ey
    gxy=(1-hi)*er*ey
    gyy=ey*ey+hi*er*er
    rn=np.where(s>1,R,1.)
    A=np.where(s>1,(s-R*p)/ss**2,0.)
    B=np.where(s>1,p/rn-1/ss,0.)
    KD=np.where(s>1,-dd/rn*h*h,0.)
    def gamma(vr,vt,wr,wt):
        re=A*vt*wt
        ta=B*(vr*wt+vt*wr)
        return re*er-ta*ey,re*ey+ta*er
    return (gxx,gxy,gyy,KD,h,gamma(er,-ey,er,-ey),
                     gamma(er,-ey,ey,er),gamma(ey,er,ey,er))

def Dx(z,dx):
    a=np.empty_like(z)
    a[2:-2]=(z[:-4]-8*z[1:-3]+8*z[3:-1]-z[4:])/(12*dx)
    a[:2]=np.gradient(z[:5],dx,axis=0,edge_order=2)[:2]
    a[-2:]=np.gradient(z[-5:],dx,axis=0,edge_order=2)[-2:]
    return a

def initial(x,prof,A):
    g=chart(x,0.,prof)
    co=np.cos(A*x);si=np.sin(A*x);j=np.ones_like(x);z=0*x
    return np.column_stack((-A*j,z,si/A,z,(co-1)/A,co,z,-si,z,g[4],z,si,z,co))

def rhs(z,geo,dx):
    gxx,gxy,gyy,D,h,(xx,xy),(yx,yy),(zx,zy)=geo
    l,m=z[:,0],z[:,1]
    if not np.all(np.isfinite(z)) or np.min(np.abs(l))<.08 or np.max(np.abs(z))>200:
        raise ArithmeticError('Cartesian Cauchy field guard')
    b=(D+m*m)/l
    C0=Dx(np.column_stack((m,b)),dx)
    L=C0[:,0]+yx*l+(yy-xx)*m-xy*b
    M=C0[:,1]+zx*l+(zy-yx)*m-yy*b
    U,V,N=z[:,5:8],z[:,8:11],z[:,11:14]
    k=lambda x:x[:,None]
    return np.column_stack((L,M,V,k(yx)*U+k(yy)*V+k(m)*N,
                              k(zx)*U+k(zy)*V+k(b)*N,
                              -k(gxx*m+gxy*b)*U-k(gxy*m+gyy*b)*V))

def audit(x,ys,Z,prof,word,radii):
    o=np.array(word);A,R,b,bl,de,psi,H,shift,tilt=o; Q=192
    q=2*np.pi*np.arange(Q)/Q
    co,si=np.cos(q),np.sin(q); rot=RY(tilt)
    spl=[RectBivariateSpline(x,ys,Z[:,:,j].T,kx=3,ky=3,s=0) for j in range(2,5)]
    def val(xx,yy,i,j):
        a=np.column_stack([f.ev(xx,np.abs(yy),dx=i,dy=j) for f in spl])
        sgn=np.where(yy<0,-1.,1.)
        a[:,1]*=sgn
        return a*sgn[:,None]**j
    side,sn,w,zr=collar(R,b,1,18,64)
    lowPts,ln,cl,center=low(w,de,psi,18,64,bl)
    fixed=np.vstack((side,lowPts,center))
    fixedN=np.vstack((sn,ln,[0,0,-1]))
    out=[]
    for outer in radii:
        if ys[-1]<outer+1e-11:continue
        maxg=maxc=0.; pts=[]; normals=[]; last=None; gauge=0.
        ri=np.unique(np.r_[np.linspace(.03125,1.,17),np.linspace(1.,outer,17)])
        for r in ri:
            xx=r*co;yy=r*si
            P=val(xx,yy,0,0);U=val(xx,yy,1,0);V=val(xx,yy,0,1)
            J11=val(xx,yy,2,0);J12=val(xx,yy,1,1);J22=val(xx,yy,0,2)
            Rp=prof.at(np.array([r]))[0][0]
            E=U*co[:,None]+V*si[:,None]
            F=(-U*si[:,None]+V*co[:,None])*(r/Rp)
            dot=lambda a,b:np.sum(a*b,axis=1)
            ee=dot(E,E);ff=dot(E,F);gg=dot(F,F)
            maxg=max(maxg,np.max(np.abs(ee-1)),np.max(np.abs(ff)),np.max(np.abs(gg-1)))
            N=np.cross(U,V);N/=np.linalg.norm(N,axis=1)[:,None]
            det=dot(U,U)*dot(V,V)-dot(U,V)**2
            aa=dot(N,J11);ab=dot(N,J12);ac=dot(N,J22)
            H2=(dot(V,V)*aa+dot(U,U)*ac-2*dot(U,V)*ab)/det
            K=(aa*ac-ab*ab)/det
            maxc=max(maxc,np.max((np.abs(H2)+np.sqrt(np.maximum(0,H2*H2-4*K)))/2))
            if r<=1.:
                exact=np.column_stack((np.sin(A*xx)/A,yy,(np.cos(A*xx)-1)/A))
                gauge=max(gauge,np.max(np.linalg.norm(P-exact,axis=1)))
            Pw=P@rot.T+[shift,0,H]
            pts.extend(Pw[::6]);normals.extend((N@rot.T)[::6])
            last=[float(np.max(np.linalg.norm(Pw-(R*sw(q)+[0,0,zr]),axis=1))),
                  float(np.max(np.linalg.norm(E@rot.T-sw(q),axis=1)))]
        allP=np.vstack((fixed,pts));allN=np.vstack((fixedN,normals))
        d0=diameter(allP)
        for z in range(5):
            d0=max(d0,diameter(allP-.1*d0*allN)+.2*d0)
        out.append(dict(r=float(outer),G=float(maxg),C=float(maxc),DnecessaryCloud=float(d0),
                        rimPoseError=last,innerCylinderXYZ=float(gauge),
                        capMark=1-np.sin(A)/A,C_Dnecessary=float(maxc*d0)))
    return out

def run(word,idx,c,dx,dy,whole):
    A,R=word[:2]
    end=1.45
    prof=Radial(c,end,R)
    if not whole:prof.end=None
    target=1+(end if whole else .32)
    ymax=target+.02
    Xlim=target+.90
    x=np.arange(-np.ceil(Xlim/dx),np.ceil(Xlim/dx)+1)*dx
    steps=int(np.ceil(ymax/dy)); dy=ymax/steps
    z=initial(x,prof,A)
    Z=[z.copy()]; ys=[0.]; status='complete'
    for k in range(steps):
        y=k*dy; g=chart(x,y,prof)
        try:
            a=rhs(z,g,dx)
            gmid=chart(x,y+dy/2,prof)
            b=rhs(z+dy*a/2,gmid,dx);cc=rhs(z+dy*b/2,gmid,dx)
            d=rhs(z+dy*cc,chart(x,y+dy,prof),dx)
            z=z+dy/6*(a+2*b+2*cc+d)
            if not np.all(np.isfinite(z)):raise ArithmeticError('nonfinite field')
        except ArithmeticError as exc:
            status=str(exc);break
        Z.append(z.copy());ys.append(y+dy)
    radii=[1.,1.04,1.12,1.2,1.28,1.32]+([1.45,1.70,2.,2.25,2.45] if whole else [])
    rows=audit(x,np.array(ys),np.array(Z),prof,word,radii) if len(ys)>4 else []
    return dict(parent=idx,curvatureRate=c,dx=dx,dy=dy,fullWidth=whole,status=status,
                finalY=ys[-1],stepsDone=len(ys)-1,stepsAvailable=steps,
                Rmin=float(prof.at(np.linspace(1.,target,601))[0].min()),audit=rows)

def main():
    results=[]
    for i,w in enumerate(HARDWARE):
        for c in (.30,.70,1.10):
            for dx,dy in ((.028,.007),(.014,.0035)):
                results.append(run(w,i,c,dx,dy,False))
        for dx,dy in ((.028,.007),(.014,.0035)):
            results.append(run(w,i,.70,dx,dy,True))
    json.dump(results,open('cartesian_cylinder_cauchy_full.json','w'),allow_nan=False)
    for z in results:
        p={k:v for k,v in z.items() if k!='audit'};p['last']=z['audit'][-1:] or None
        print('CYLINDER_GC '+json.dumps(p,allow_nan=False),flush=True)

if __name__=='__main__':main()
