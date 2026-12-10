"""Paired physical jets and a positive full disk material map for the repaired 0.15 sphere."""
from pathlib import Path
import sys,json,hashlib
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.linalg import solve
from numpy.polynomial import chebyshev as ch
from r940_move_both_entire_caps_on_the_macro_preserving_convex_space_waist_using_actual_principal_curvature_rows import World,Waist,Cap,Bank,herm,xy,HALF,ROLL
TAU=2*np.pi
class Paired:
    def __init__(self,w,waist,coef,ns,mm):
        self.w=w;self.waist=waist;self.c=coef.reshape(-1,len(Bank(w,ns,mm).mode));self.bank=Bank(w,ns,mm)
        self.scale=np.array([TAU/waist.per,TAU/waist.per,1.]);self.p=len(w.mcoef)
        self.mc1=ch.chebder(w.mcoef.T,axis=0)*2*self.p;self.fixed={}
    def frame(self,y):
        r=np.sqrt((1-y)*(1+y+y*y+y**3));m=self.w.mass(y);D=y**6+r*r*m*m
        return 2*np.sqrt(D)/r,r
    def val(self,y,th,t=.15):
        y=np.asarray(y);th=np.asarray(th);w=self.w;b=self.bank
        s=(1-y)*(1+y+y*y+y**3);r=np.sqrt(s);ry=-2*y**3/r;ryy=-6*y*y/r-4*y**6/r**3;m=w.mass(y);i=np.minimum((self.p*y).astype(int),self.p-1);my=ch.chebval(2*(self.p*y-i)-1,self.mc1[:,i],tensor=False)
        e=np.exp(1j*np.outer(th,w.k));v=np.exp(1j*np.outer(th,w.vertical_k));h=herm(w.H,y);hy=herm(w.H,y,1);hyy=herm(w.H,y,2)
        comb=lambda a,z:np.einsum('ij,ij->i',a,z)
        E=np.exp(1j*th);A=E+comb(h,e);Ay=comb(hy,e);Ayy=comb(hyy,e);At=1j*E+comb(h,e*(1j*w.k));Att=-E+comb(h,e*(-w.k**2));Ayt=comb(hy,e*(1j*w.k))
        z=herm(w.Z,y);zy=herm(w.Z,y,1);zyy=herm(w.Z,y,2);B=comb(z[:,1:],v.real);By=comb(zy[:,1:],v.real);Byy=comb(zyy[:,1:],v.real)
        Bt=comb(z[:,1:],-v.imag*w.vertical_k);Byt=comb(zy[:,1:],-v.imag*w.vertical_k);Btt=comb(z[:,1:],-v.real*w.vertical_k**2)
        Z=z[:,0]+s*B;Zy=zy[:,0]-4*y**3*B+s*By;Zyy=zyy[:,0]-12*y*y*B-8*y**3*By+s*Byy
        make=lambda g,z:np.column_stack((g.real,g.imag,z))
        fy=make(ry*A+r*Ay,2*m+7*y**6*Z+y**7*Zy);fu=make(r*At,y**7*s*Bt)
        fyy=make(ryy*A+2*ry*Ay+r*Ayy,2*my+42*y**5*Z+14*y**6*Zy+y**7*Zyy)
        fyu=make(ry*At+r*Ayt,7*y**6*s*Bt+y**7*(-4*y**3*Bt+s*Byt));fuu=make(r*Att,y**7*s*Btt)
        if t:
            V,Vu,Vuu,*_=self.waist.jets(th,t);chi=(1-y**3)**3;cy=-9*y*y*(1-y**3)**2;cyy=-18*y*(1-y**3)**2+54*y**4*(1-y**3)
            fy+=cy[:,None]*V;fu+=chi[:,None]*Vu;fyy+=cyy[:,None]*V;fyu+=cy[:,None]*Vu;fuu+=chi[:,None]*Vuu
            k=b.q[None,:];R=r[:,None];u=R**k;uy=k*R**(k-1)*ry[:,None];uyy=k*(k-1)*R**(k-2)*ry[:,None]**2+k*R**(k-1)*ryy[:,None]
            ac=b.rad(y)[:,3:]@self.c;ay=b.rad(y,1)[:,3:]@self.c;ayy=b.rad(y,2)[:,3:]@self.c
            e=np.exp(1j*np.outer(th,b.mode))*np.where(b.cs,-1j,1);w0=e.real;w1=(1j*b.mode*e).real;w2=-b.mode*b.mode*w0
            for a in range(3):
                mask=b.ax==a;co=lambda z,g:comb(z[:,mask],g[:,mask])
                fy[:,a]+=co(ay*u+ac*uy,w0);fu[:,a]+=co(ac*u,w1);fyy[:,a]+=co(ayy*u+2*ay*uy+ac*uyy,w0);fyu[:,a]+=co(ay*u+ac*uy,w1);fuu[:,a]+=co(ac*u,w2)
        return tuple(z*self.scale for z in (fy,fu,fyy,fyu,fuu))
class Material:
    def __init__(self,n,m):
        self.n=n;self.mod=np.repeat(2*np.arange(m+1),2)[1:];self.sine=np.arange(len(self.mod))%2==0;self.sine[0]=False
        self.kn=np.r_[[0.]*5,np.linspace(0,1,n+1),[1.]*5];self.r=BSpline(self.kn,np.eye(len(self.kn)-6),5);self.nr=len(self.kn)-12;self.nk=self.nr*len(self.mod);self.nc=2*self.nk
    def fields(self,y,u):
        a=self.r(y)[:,3:-3];ap=self.r(y,1)[:,3:-3];e=np.exp(1j*np.outer(u,self.mod))*np.where(self.sine,-1j,1)
        full=lambda a,w:(a[:,:,None]*w[:,None,:]).reshape(len(y),-1)
        return full(a,e.real),full(ap,e.real),full(a,(1j*self.mod*e).real)
    def lip(self,x):
        C=np.pad(x.reshape(2,self.nr,len(self.mod)),((0,0),(3,3),(0,0)))
        dx=5*np.diff(C,axis=1)/(self.kn[6:-1]-self.kn[1:-6])[None,:,None]
        bound=float((np.abs(dx).sum(axis=2).max(axis=1)+TAU*(np.abs(C)*self.mod[None,None,:]).sum(axis=2).max(axis=1)).max())
        return float(np.nextafter(bound*(1+1e-11)+1e-13,np.inf))
def geometry(p,material,x,y,u,der=False):
    B,D,E=material.fields(y,u);n=len(y);k=material.nk;dr=x[:k];dt=x[k:];U=y+B@dr;v=u+TAU*(B@dt)
    UY=1+D@dr;UU=E@dr;vY=TAU*(D@dt);vU=1+TAU*(E@dt);aa,r=p.frame(y)
    if np.any(U<0) or np.any(U>=1):raise ArithmeticError('material outside polar chart')
    fy,fu,fyy,fyu,fuu=p.val(U,v)
    key=(y.tobytes(),u.tobytes())
    if key not in p.fixed:p.fixed[key]=p.val(y,u,0.)[:2]
    fy0,fu0=p.fixed[key]
    normal=lambda a,h:a/h[:,None]
    p0=normal(fy0,aa);q0=normal(fu0,r);ex=normal(fy*UY[:,None]+fu*vY[:,None],aa);et=normal(fy*UU[:,None]+fu*vU[:,None],r)
    g0=np.stack((p0,q0),axis=1);L=np.linalg.inv(np.linalg.cholesky(g0@g0.swapaxes(1,2)));z=L@np.stack((ex,et),axis=1);R=z@z.swapaxes(1,2)-np.eye(2)
    eg,V=np.linalg.eigh(R);peak=np.max(abs(eg),axis=1)
    if not der:return peak
    data=[]
    dot=lambda q,z:np.einsum('ij,ij->i',q,z)
    for sign,d0 in ((-1,0),(1,1)):
        d=V[:,:,d0];vp=np.einsum('nij,nj->ni',L.swapaxes(1,2),d)
        zbar=ex*vp[:,0,None]+et*vp[:,1,None]
        alpha=vp[:,0]/aa;beta=vp[:,1]/r
        curvy=dot(zbar,fyy*(alpha*UY+beta*UU)[:,None]+fyu*(alpha*vY+beta*vU)[:,None]);curvu=dot(zbar,fyu*(alpha*UY+beta*UU)[:,None]+fuu*(alpha*vY+beta*vU)[:,None])
        ddir=alpha[:,None]*D+beta[:,None]*E
        row=np.column_stack((curvy[:,None]*B+dot(zbar,fy)[:,None]*ddir,TAU*(curvu[:,None]*B+dot(zbar,fu)[:,None]*ddir)))*(2*sign)
        data.append((row,sign*eg[:,d0]))
    return peak,data

def price(p,m,x,ys,us,der=False):
    Y,U=np.meshgrid(ys,us,indexing='ij');y=Y.ravel();u=U.ravel();n=m.nc;H=np.zeros((n,n));q=np.zeros(n);active=[];pk=0.;rms=0.;worst=None
    for start in range(0,len(y),384):
        a=slice(start,start+384);v=geometry(p,m,x,y[a],u[a],der=der)
        z,rr=v if der else (v,None);j=int(np.argmax(z))
        if z[j]>pk:pk=float(z[j]);worst=[float(y[a][j]),float(u[a][j])]
        rms+=np.dot(z,z)
        if rr:
            for row,e in rr:
                H+=row.T@row;q+=row.T@e;jj=np.argsort(e)[-min(30,len(e)):];active.extend((float(e[j]),row[j].copy()) for j in jj)
    meta=dict(peak=pk,rms=float(np.sqrt(rms/len(y))),location=worst,count=int(len(y)))
    if der:return meta,H/len(y),q/len(y),sorted(active,key=lambda a:-a[0])[:1000]
    return meta
def direction(H,q,active,trust):
    import clarabel
    n=len(q);V=np.vstack([j for _,j in active]);e=np.array([v for v,_ in active]);s=trust/np.maximum(1,np.sqrt(np.diag(H)));D=sparse.diags(s);Q=D@sparse.csc_matrix(H)@D+5.e-5*sparse.eye(n)
    h=sparse.block_diag((Q,sparse.csc_matrix((1,1))),format='csc');c=np.r_[q*s,.8];E=sparse.eye(n,format='csc')
    M=sparse.vstack((sparse.hstack((sparse.csc_matrix(V)@D,-np.ones((len(e),1)))),sparse.hstack((E,np.zeros((n,1)))),sparse.hstack((-E,np.zeros((n,1))))),format='csc')
    opts=clarabel.DefaultSettings();opts.verbose=False
    z=clarabel.DefaultSolver(h,c,M,np.r_[-e,np.ones(2*n)],[clarabel.NonnegativeConeT(len(e)+2*n)],opts).solve()
    if str(z.status) not in ('Solved','AlmostSolved'):raise RuntimeError(z.status)
    return s*np.asarray(z.x[:-1]),float(z.x[-1])
def verify(p,m,x):
    y=np.linspace(.02,.973,49);u=(np.arange(49)*2.39996)%(2*np.pi)
    v=.001*np.sin(np.arange(m.nc)*.344+.3);v/=np.linalg.norm(v)
    h=1.e-7
    z,rows=geometry(p,m,x,y,u,True)
    pp,plus=geometry(p,m,x+h*v,y,u,True);pm,minus=geometry(p,m,x-h*v,y,u,True)
    errs=[]
    for e,a,b in zip(rows,plus,minus):
        fd=(a[1]-b[1])/(2*h);errs.append(float(np.max(abs(fd-e[0]@v))/(1+abs(fd).max())))
    same=0.
    for i in (1,9,23,47):
        c=Cap(p.w,p.waist,y[i:i+1],u[i:i+1],.15,p.bank.ns,p.bank.mm)
        _,_,_,e,_,_=c.station(0,p.c.ravel());same=max(same,float(abs(np.max(abs(e[0]-1))-z[i])))
    print('TRUE DISK MATERIAL DIFFERENTIAL',json.dumps(dict(fd=errs,independent_world_gram=same)),flush=True)
    if max(errs)>2e-5 or same>2e-9:raise ArithmeticError(('paired material derivative',errs,same))
def areas(p,qt,nt):
    nodes,weights=np.polynomial.legendre.leggauss(qt);th=TAU*np.arange(nt)/nt;tot=np.zeros(2)
    for start in range(0,p.p,8):
        y=(np.arange(start,min(p.p,start+8))[:,None]+(nodes[None,:]+1)/2).ravel()/p.p
        Y,U=np.meshgrid(y,th,indexing='ij');y0=Y.ravel();u=U.ravel();w=np.repeat(np.tile(weights,len(y)//qt),nt)
        for j,t in enumerate((0.,.15)):
            aa=0.
            for lo in range(0,len(y0),512):
                sl=slice(lo,lo+512);dy,du,*_=p.val(y0[sl],u[sl],t)
                aa+=np.dot(w[sl],np.linalg.norm(np.cross(dy,du),axis=1))
            tot[j]+=aa
    return (tot*(np.pi/(nt*p.p))).tolist()
def run(root,out):
    out.mkdir(exist_ok=True);f,=root.rglob('frozen-closed-polynomial-cap-and-mass.npz');d,=root.rglob('actual-015-closed-cap-with-geometric-margin.npz')
    if hashlib.sha256(d.read_bytes()).hexdigest()!='3eda42c19b4d09806f76c51734c09ee8d67272e0bc906ee24402c31175bfe8e6':raise ValueError('different physical candidate')
    w=World(f);s=np.load(d);p=Paired(w,Waist(w),s['world'],int(s['ns']),int(s['mm']));m=Material(18,7);x=np.zeros(m.nc);verify(p,m,x);trust=.009;hist=[]
    areas_work=areas(p,2,96);areas_held=areas(p,3,144);print("INDEPENDENT COMPLETE CAP PHYSICAL AREAS",json.dumps(dict(first=areas_work,second=areas_held)),flush=True)
    grids=[(np.r_[0.,(np.arange(64)+.228)/64,1-1.1e-6],TAU*(np.arange(123)+.389)/123),(np.r_[0.,(np.arange(109)+.679)/109,1-2.1e-7],TAU*(np.arange(179)+.277)/179)]
    prev=price(p,m,x,*grids[1]);print('ORIGINAL COMPLETE MACRO CAP REGISTRATION',json.dumps(prev),flush=True)
    for it in range(19):
        grid=grids[0] if it<6 else grids[1];start,H,q,r=price(p,m,x,*grid,True);dx,tau=direction(H,q,r,trust);accepted=False
        for j in range(9):
            a=2.**-j;v=x+a*dx;lip=m.lip(v)
            if lip>=.7:continue
            act=price(p,m,v,*grids[1])
            if act['peak']<prev['peak']*(1-2e-6):
                accepted=True;x=v;prev=act;trust=min(.014,1.2*trust);row=dict(iteration=it,alpha=a,price=act,analytical_Lip=float(lip),predicted=tau);hist.append(row);print('ACCEPTED TRUE MATERIAL MAP',json.dumps(row),flush=True)
                np.savez_compressed(out/'actual-015-positive-two-coordinate-map.npz',map=x,radial=m.n,angular=7,source_world=s['world'],ns=s['ns'],mm=s['mm'],coef_sha='3eda42c19b4d09806f76c51734c09ee8d67272e0bc906ee24402c31175bfe8e6');break
        if not accepted:
            trust*=.4
            if trust<.00005:break
    fine=price(p,m,x,np.r_[0.,(np.arange(159)+.213)/159,1-1.7e-7],TAU*(np.arange(239)+.719)/239);ret=dict(steps=len(hist),area_quadratures=[areas_work,areas_held],chart=hist,independent=fine,global_denominator_lower=1-m.lip(x))
    (out/'true-whole-material-map.json').write_text(json.dumps(ret,separators=(',',':')));print('FINAL PHYSICAL CAP TRUE MATERIAL MAP',json.dumps(dict(steps=len(hist),fine=fine,Lip=m.lip(x))),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
