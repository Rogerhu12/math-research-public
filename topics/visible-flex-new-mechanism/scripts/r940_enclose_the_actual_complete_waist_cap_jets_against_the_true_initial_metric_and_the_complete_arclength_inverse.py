"""Directed complete-position jets for the 0.15 cap, including the true arclength-defined waist."""
from pathlib import Path
from fractions import Fraction
from functools import lru_cache
import argparse,hashlib,sys,json
import numpy as np
from r940_bound_the_true_arclength_inverse_of_the_fixed_macro_waist_on_its_entire_quadrant_and_all_material_seams import I,box,pi,down,up,q,trig,circle_lookup,sym,ell,dot,det
def fr(v):
    v=Fraction(v);m=float(v);z=Fraction.from_float(m)
    return I(down(m) if v<z else m,up(m) if v>z else m)
def pw(x,k):
    z=I(1)
    for i in range(k):z=z*x
    return z
def poly(c,x): 
    s=I(0)
    for a in c[::-1]:s=s*x+a
    return s
def pd(c):return [c[j]*j for j in range(1,len(c))]
def hpoly(a,b,inv):
    z=q(1,inv);aa=[I(float(x)) for x in a];bb=[I(float(x)) for x in b]
    p,p1,p2=aa[0],aa[1]*z,aa[2]*z*z*.5;A=bb[0]-p-p1-p2;B=bb[1]*z-p1-2*p2;C=bb[2]*z*z-2*p2
    return [p,p1,p2,10*A-4*B+C*.5,-15*A+7*B-C,6*A-3*B+C*.5]
def values(c,t,inv):
    return poly(c,t),inv*poly(pd(c),t),inv*inv*poly(pd(pd(c)),t)
def prod(a,b):return a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]
def recip(a):
    v=I(1)/a[0];return v,-a[1]*v*v,2*a[1].square()*v*v*v-a[2]*v*v
def mag2(v):return sum((x.square() for x in v),I(0))
def bpower(kn,l,r):
    from functools import lru_cache
    def add(a,b):
        c=[Fraction(0)]*max(len(a),len(b))
        for i,v in enumerate(a):c[i]+=v
        for i,v in enumerate(b):c[i]+=v
        return c
    def lin(p,a,b):return add([a*x for x in p],[Fraction(0)]+[b*x for x in p])
    @lru_cache(None)
    def basis(i,k):
        if k==0:return [Fraction(kn[i]<=l and r<=kn[i+1])]
        a=[];b=[]
        if kn[i+k]>kn[i]:a=lin(basis(i,k-1),(l-kn[i])/(kn[i+k]-kn[i]),(r-l)/(kn[i+k]-kn[i]))
        if kn[i+k+1]>kn[i+1]:b=lin(basis(i+1,k-1),(kn[i+k+1]-l)/(kn[i+k+1]-kn[i+1]),-(r-l)/(kn[i+k+1]-kn[i+1]))
        return add(a,b)
    return [basis(i,5) for i in range(3,len(kn)-6)]
def angsin(k,ix,er,n,tab):
    a,b=trig(ix*k,n,tab);eps=(abs(k)*er).mag()
    def widen(x):return I(np.maximum(-1,down(x.l-eps)),np.minimum(1,up(x.h+eps)))
    return widen(a),widen(b)
class Audit:
    def __init__(self,base,marks,coeff):
        self.z=np.load(base);z=self.z;self.H=z['H'];self.Z=z['Z'];self.mc=z['mass'];self.P=len(self.mc);self.ks=z['horizontal_modes']
        if hashlib.sha256(base.read_bytes()).hexdigest()!='6294025bcd79e5f60379490a225512f5602a152249345c412e8a860c510470ae':raise ValueError('different initial world')
        if hashlib.sha256(marks.read_bytes()).hexdigest()!='2ab9b038108b63ffb259eea1aa3f46ecbedb2b04f8fbb6333d1bbc35c05dcf29':raise ValueError('unverified angular table')
        w=np.load(marks);self.n=int(w['n']);self.L=w['phiL'];self.U=w['phiH'];self.aa=I(*w['a']);self.scale=2*pi/I(*w['P'])
        ss=np.load(coeff);self.ns=int(ss['ns']);mm=int(ss['mm']);self.ax=[(axis,m,j) for axis in range(3) for m in range(mm+1) if ((m%2==1)==(axis<2)) for j in range(1 if m==0 else 2)];self.ctl=ss['world'].reshape(-1,len(self.ax))
        self.br=[Fraction.from_float(v) for v in np.linspace(0,1,self.ns+1)];self.kn=([Fraction(0)]*5)+self.br+([Fraction(1)]*5)
        self.tab=circle_lookup(self.n);self.step=pi/(2*self.n);self.soft={};self.hard={};self.arc_cache={};self.mint=[q(1,40)]
        for c in self.mc:
            mean=I(float(c[0]))
            for k in range(2,len(c),2):mean=mean-I(float(c[k]))/(k*k-1)
            self.mint.append(self.mint[-1]+2*mean/self.P)
        self.rm=[(int(k),float(v)) for k,v in zip(self.ks,self.H[0,0]) if v!=0]+[(1,1.)]
    def waves(self,k,ix,er):return angsin(k,ix,er,self.n,self.tab)
    def waistcurve(self,ix,er):
        jets=[[I(0),I(0)] for _ in range(3)]
        for k,b in self.rm:
            z,h=self.waves(k,ix,er)
            for d in range(3):
                jets[d][0]=jets[d][0]+b*z;jets[d][1]=jets[d][1]+b*h;z,h=-k*h,k*z
        return jets
    def angular(self,lo,hi):
        # lo and hi are integer grid nodes in the full 4n-period angular chart, without crossing a quadrant seam.
        n=self.n;ix=lo+hi;er=(hi-lo)*self.step*.5
        j=lo//n;a=lo-j*n;b=hi-j*n
        il=np.where(j%2==0,a,n-b);ih=np.where(j%2==0,b,n-a)
        zl=I(j)*n*self.step;zr=I(j+1)*n*self.step
        lp=self.L[il];hp=self.U[ih]
        lower=np.where(j%2==0,(zl+I(lp)).l,(zr-I(hp)).l)
        upper=np.where(j%2==0,(zl+I(hp)).h,(zr-I(lp)).h)
        ip=np.rint((lower+upper)/(float(self.step.h))).astype(int)
        dc=I(lower,upper)-(I(ip)*self.step*.5);ep=I(dc.mag())
        def info(cr):
            x,v,a=cr;l=(v[0].square()+v[1].square()).root()
            return x,v,a,l,dot(v,a)/l,(v[1]/l,-v[0]/l),det(v,a)/(l*l*l)
        x,v,a,l,lp,nu,k=info(self.waistcurve(ix,er));xo,vo,ao,los,_,nn,ko=info(self.waistcurve(ip,ep))
        d=q(2,100);R=q(225,1000);bb=q(110,1000);t=q(3,20);c,s=nn;f,u,_,_=ell(c,s,d,self.aa);g,vv,_,_=ell(s,c,d,bb)
        h=R+self.aa*f+bb*g;dh=(1-d.square())*s*c*(-self.aa/f+bb/g)
        T=(-s,c);rhot=(1-t)/ko+t*(R+u+vv)
        V=[(1-t)*xo[i]+t*(h*nn[i]+dh*T[i])-x[i] for i in range(2)]
        Vu=[T[i]*l-v[i] for i in range(2)];Vuu=[T[i]*lp-nn[i]*l*l/rhot-a[i] for i in range(2)]
        modes=set(map(int,self.ks))|set(2*np.arange(self.Z.shape[-1]))|{z[1] for z in self.ax}|{1}
        return (V,Vu,Vuu),{int(k):self.waves(int(k),ix,er) for k in modes}
    @lru_cache(maxsize=48)
    def material(self,lo,hi):
        """Here lo,hi are exact rational endpoints within a single original Hermite and a single soft spline span."""
        mid=(lo+hi)/2;iy=min(self.P-1,int(mid*self.P));yl,yr=Fraction(iy,self.P),Fraction(iy+1,self.P);ic=min(self.ns-1,np.searchsorted(self.br,mid,side='right')-1)
        if lo<yl or hi>yr or lo<self.br[ic] or hi>self.br[ic+1]:raise ValueError('crossed material seam')
        y=I(fr(lo).l,fr(hi).h);p2=pw(y,2);p3=p2*y;s=I(1)-pw(y,4);s=I(np.maximum(0.,s.l),s.h)
        r=I(np.maximum(0.,down(np.sqrt(s.l))),up(np.sqrt(s.h)));r2=s;rm=I(fr(mid).l,fr(mid).h);qmid=2*(rm*self.P-iy)-1;dt=2*q(self.P)*fr((hi-lo)/2)
        T0=I(1);T1=qmid;U0=I(0);U1=I(1);c=self.mc[iy];m=I(c[0]);my=I(0);rad=I(0);dr=I(0)
        for k in range(1,len(c)):
            m=m+c[k]*T1;my=my+c[k]*U1;rad=rad+k*k*abs(c[k])*dt;dr=dr+abs(c[k])*k*k*(k*k-1)*dt/3
            T2=2*qmid*T1-T0;U2=2*T1+2*qmid*U1-U0;T0,T1=T1,I(np.maximum(-1.,T2.l),np.minimum(1.,T2.h));U0,U1=U1,I(np.maximum(-(k+1)**2,U2.l),np.minimum((k+1)**2,U2.h))
        m=m+sym(rad.mag());my=2*self.P*(my+sym(dr.mag()))
        # The complete-cell lower/upper bounds also cover the primitive from the left cell endpoint to y.
        massall=I(c[0])
        for v0 in c[1:]:massall=massall+sym(abs(v0))
        h=self.mint[iy]+2*(y-fr(yl))*massall
        D=pw(y,6)+s*m.square();Dy=6*pw(y,5)-4*p3*m.square()+2*s*m*my;sq=D.root();u=r/(2*sq);v=-p3/sq
        ul=(-4*p3*D-s*Dy)/(8*D.square());vl=u*(-3*p2/sq+p3*Dy/(2*D*sq))
        chi0=(I(1)+y+p2,I(1)+2*y,I(2));chi1=(chi0[0]+p3,chi0[1]+3*p2,I(2)+6*y)
        e=prod(chi0,recip(chi1));chi=prod(e,prod(e,e))
        if iy not in self.hard:
            cache={}
            for kind,src in [('H',self.H),('Z',self.Z)]:
                for j in range(src.shape[-1]):
                    a=src[iy,:,j];b=src[iy+1,:,j];c0=hpoly(a,b,self.P)
                    back=None
                    if iy==self.P-1 and kind=='H' and abs(self.ks[j])!=1:
                        if b[0]!=0.:raise ValueError(('nonregular finite pole',j,b[0]))
                        back=hpoly(b*np.array([1,-1,1]),a*np.array([1,-1,1]),self.P)[1:]
                    cache[kind,j]=(c0,back)
            self.hard[iy]=cache
        if ic not in self.soft:
            l0,l1=self.br[ic:ic+2];bas=bpower(self.kn,l0,l1);table=[]
            for j in range(len(self.ax)):
                c0=[Fraction(0)]*6
                for i,b0 in enumerate(bas):
                    for k,c1 in enumerate(b0):c0[k]+=c1*Fraction.from_float(self.ctl[i,j])
                table.append([fr(z) for z in c0])
            self.soft[ic]=table
        t=(y*self.P)-iy;t=I(np.maximum(0.,t.l),np.minimum(1.,t.h));bt=(1-y)*self.P
        ta=(y-fr(self.br[ic]))/fr(self.br[ic+1]-self.br[ic]);ta=I(np.maximum(0.,ta.l),np.minimum(1.,ta.h));inv=I(1)/fr(self.br[ic+1]-self.br[ic])
        rad={}
        for key,(c0,back) in self.hard[iy].items():
            rad[key]=(values(c0,t,self.P),None if back is None else self.P*poly(back,bt)*r/chi1[0])
        soft=[values(b,ta,inv) for b in self.soft[ic]];zz=(pw(y,7),7*pw(y,6),42*pw(y,5))
        return y,r,s,m,my,D,sq,u,v,ul,vl,chi,h,rad,soft,zz
    def alljets(self,lo,hi,angles):
        y,r,s,m,my,D,root,u,v,ul,vl,chi,h,rad,soft,zz=self.material(lo,hi);three,w=angles
        base=[[I(0) for a in range(3)] for _ in range(6)];change=[[I(0) for a in range(3)] for _ in range(6)]
        def setterm(dst,ax,k,mm,f,C,S,S2,ratio=None):
            z,dy,dyy=f
            rr=pw(r,k);r1=pw(r,k-1) if k>=1 else I(0);r2=pw(r,k-2) if k>=2 else I(0)
            A=z*rr;B=u*dy*rr+k*v*z*r1
            cc=(u*u*dyy+ul*dy)*rr+(2*k*u*v*dy+k*vl*z)*r1+k*(k-1)*v*v*z*r2
            dd=dy*rr/(2*root)+(k-1)*v*z*r2
            # u*r^(k-1)=r^k/(2 sqrt(D)), valid also for k=0.
            if k==0:ang=I(0);t2=I(0);cross=I(0)
            elif k==1:
                ang=z*S;cross=dd*S
                if abs(mm)==1:t2=-r*m.square()*z*C/D
                else:
                    zz1=ratio if ratio is not None else z/r
                    t2=(v.square()-mm*mm)*zz1*C
            else:
                ang=z*r1*S;cross=dd*S;t2=z*r2*(S2+k*v.square()*C)
            data=(A*C,B*C,ang,cc*C,cross,v*dy*rr*C/(2*root)+t2)
            for j,d in enumerate(data):dst[j][ax]=dst[j][ax]+d
        for j,k in enumerate(self.ks):
            k=int(k);co,si=w[k];f,quot=rad['H',j]
            for ax,ww,du in ((0,co,-k*si),(1,si,k*co)):setterm(base,ax,1,k,f,ww,du,-k*k*ww,quot)
        for ax,ww,du in ((0,w[1][0],-w[1][1]),(1,w[1][1],w[1][0])):setterm(base,ax,1,1,(I(1),I(0),I(0)),ww,du,-ww)
        setterm(base,2,0,0,(h,2*m,2*my),I(1),I(0),I(0))
        for j in range(self.Z.shape[-1]):
            k=2*j;f=prod(zz,rad['Z',j][0]);co,si=w[k];setterm(base,2,2 if j else 0,k,f,co,-k*si,-k*k*co)
        for (ax,mm,j),f in zip(self.ax,soft):
            co,si=w[mm];ww,du=(si,mm*co) if j else (co,-mm*si)
            setterm(change,ax,min(3,mm),mm,f,ww,du,-mm*mm*ww)
        for ax in range(2):setterm(change,ax,6,None,chi,three[0][ax],three[1][ax],three[2][ax])
        for j in range(6):
            for ax in (0,1):base[j][ax]=base[j][ax]*self.scale;change[j][ax]=change[j][ax]*self.scale
        return base,change

def scalarabs(a):
    return I(np.maximum(0.,np.maximum(a.l,-a.h)),a.mag())
def sqrt0(a):
    return I(np.maximum(0.,down(np.sqrt(np.maximum(0.,a.l)))),up(np.sqrt(np.maximum(0.,a.h))))
def spectral(x):
    a,b,c=x;return scalarabs((a+c)*.5)+sqrt0(((a-c)*.5).square()+b.square())
def dot3(a,b):return sum((u*v for u,v in zip(a,b)),I(0))
def gram(e):return mag2(e[0]),dot3(e[0],e[1]),mag2(e[1])
def white(u,g):
    e,f,h=u;a,b,c=g;l=a.root();d=b/l;z=(c-d.square()).root();s=I(1)/l;p=I(1)/z;t=-d*s*p
    return s.square()*e,s*t*e+s*p*f,t.square()*e+2*t*p*f+p.square()*h
def evaluate(A,lo,hi,omega):
    base,dx=A.alljets(lo,hi,omega);full=[[v+w for v,w in zip(row,drow)] for row,drow in zip(base,dx)]
    p,q0=base[1:3];a,b=dx[1:3];g0=gram((p,q0));de=(2*dot3(p,a)+mag2(a),dot3(p,b)+dot3(a,q0)+dot3(a,b),2*dot3(q0,b)+mag2(b));G=tuple(v+w for v,w in zip(g0,de))
    rho=spectral(white(de,g0));P,Q=full[1:3];normal=[Q[1]*P[2]-Q[2]*P[1],Q[2]*P[0]-Q[0]*P[2],Q[0]*P[1]-Q[1]*P[0]];length=mag2(normal).root()
    cur=spectral(white(tuple(dot3(v,normal)/length for v in full[3:6]),G));support=dot3(full[0],normal)/length
    return rho,q(207808,1000000)*cur,support
def bounds(q):return [float(np.min(q.l)),float(np.max(q.h))]
def run(args):
    base,=args.root.rglob('frozen-closed-polynomial-cap-and-mass.npz');arc,=args.root.rglob('true-015-material-waist-angular-brackets.npz');coef,=args.root.rglob(args.member)
    if hashlib.sha256(coef.read_bytes()).hexdigest()!=args.sha:raise ValueError('unspecified actual coefficient input')
    a=Audit(base,arc,coef);args.out.mkdir(exist_ok=True)
    if args.mode=='witness':
        from r940_move_both_entire_caps_on_the_macro_preserving_convex_space_waist_using_actual_principal_curvature_rows import World,Waist,Cap,ROLL
        w=World(base);ss=np.load(coef);waist=Waist(w);x=ss['world'];sites=[]
        for ny,nt,dy,du in ((183,307,.211,.467),(137,241,.177,.479)):
            y=np.r_[0.,(np.arange(ny)+dy)/ny,1-1.2e-7];u=2*np.pi*(np.arange(nt)+du)/nt
            c=Cap(w,waist,y,u,.15,int(ss['ns']),int(ss['mm']));best=[[],[]]
            for i in range(len(y)):
                X,N,K,ev,*_=c.station(i,x)
                for j,metric in enumerate((ROLL*abs(K).max(axis=1),abs(ev-1).max(axis=1))):
                    k=int(np.argmax(metric));best[j].append((float(metric[k]),float(y[i]),float(u[k])))
            for j in range(2):sites.extend(sorted(best[j],reverse=True)[:5])
        rows=[]
        for v,y,u in sites:
            yy=Fraction.from_float(y);k=int(round(u/(2*np.pi)*4*a.n))%(4*a.n);ang=a.angular(np.array([k]),np.array([k]))
            rho,cur,sup=evaluate(a,yy,yy,ang);rows.append(dict(raw_y=[yy.numerator,yy.denominator],angular_node=k,focal=bounds(cur),metric=bounds(rho),support=bounds(sup)))
        ret=dict(coef_sha=args.sha,exact_time='3/20',rows=rows,maximum_focal_lower=max(z['focal'][0] for z in rows),maximum_metric_lower=max(z['metric'][0] for z in rows))
    else:
        seams=sorted(set(a.br)|{Fraction(j,a.P) for j in range(a.P+1)});counts=[0,0];maxf=0.;maxg=0.;mins=1e50;bad=[];start,stop=args.part*(len(seams)-1)//args.parts,(args.part+1)*(len(seams)-1)//args.parts
        for j in range(start,stop):
            ix=np.arange(0,4*a.n,args.angle_step,dtype=np.int64)
            if a.n%args.angle_step:raise ValueError('crossed a quadrant edge')
            todo=[(seams[j],seams[j+1],ix,ix+args.angle_step,0)]
            while todo:
                yl,yr,il,ir,depth=todo.pop();angle=a.angular(il,ir)
                try:
                    rho,cur,sup=evaluate(a,yl,yr,angle);ok=(rho.h<args.metric)&(cur.h<.999985)&(sup.l>.207809)
                except ValueError:
                    ok=np.zeros(len(il),dtype=bool)
                if np.any(ok):
                    counts[0]+=int(np.sum(ok));maxf=max(maxf,float(np.max(cur.h[ok])));maxg=max(maxg,float(np.max(rho.h[ok])));mins=min(mins,float(np.min(sup.l[ok])))
                il=il[~ok];ir=ir[~ok]
                if not len(il):continue
                if depth>=args.depth:
                    counts[1]+=len(il);bad.extend([[str(yl),str(yr),int(k),int(h)] for k,h in zip(il,ir)]);continue
                if depth%2==0 and np.all(ir-il>=2):
                    im=(il+ir)//2;todo.append((yl,yr,np.r_[il,im],np.r_[im,ir],depth+1))
                else:
                    mid=(yl+yr)/2;todo.append((yl,mid,il,ir,depth+1));todo.append((mid,yr,il,ir,depth+1))
        ret=dict(coef_sha=args.sha,part=args.part,parts=args.parts,accepted=counts[0],unresolved=counts[1],focal_upper_accepted=maxf,metric_upper_accepted=maxg,support_lower_accepted=mins)
        if bad:(args.out/'unresolved.json').write_text(json.dumps(bad,separators=(',',':')))
    (args.out/('directed-015-'+args.mode+'.json')).write_text(json.dumps(ret,separators=(',',':')));print('TRUE ENTIRE MOVING CAP JETS',json.dumps(ret,separators=(',',':')),flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('out',type=Path);p.add_argument('mode',choices=['witness','cover']);p.add_argument('member');p.add_argument('sha');p.add_argument('--part',type=int,default=0);p.add_argument('--parts',type=int,default=1);p.add_argument('--angle-step',type=int,default=256);p.add_argument('--depth',type=int,default=16);p.add_argument('--metric',type=float,default=.12);run(p.parse_args())
