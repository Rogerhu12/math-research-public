"""Reassemble both computed Cauchy wings across one complete arclength return.

The reflection version changes the physical normal bending on both marked rims.
On each entire protected upper/lower annulus it is a rigid reflection in that
rim's original plane.  The same target material tensor is retained.
"""
import argparse
from functools import lru_cache
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly
from numpy.polynomial.legendre import leggauss

def load(name):
    s=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    return m

D=load('3f95_strong_waist_inner_codazzi_positions')
Q,R,S,W,C=D.Q,D.R,D.S,D.W,D.C
sg=np.array([1.,1.,-1.])

times=D.R.B.times
R0=D.R.B.R0

class Bracketed(R.B.Extended):
    """Use the directed positive-Jacobian polar branch when clipped Newton stalls."""
    def bare(self,r,u):
        rr,angle=np.meshgrid(np.asarray(r),np.asarray(u),indexing='ij')
        if np.min(rr)<.99999999999998 or np.max(rr)>1.054:
            raise ValueError('R451 ruling radius outside the defined evaluation domain')
        delta=(rr-R0)*(rr+R0)
        def evaluate(a,radial_delta,angular):
            beta,bp=self.frame(a,False)
            v=radial_delta/(R0+np.sqrt(R0**2+(1+beta**2)*radial_delta))
            den=R0+v*(1-bp+beta**2)
            return a+np.arctan2(-beta*v,R0+v)-angular,v,den,beta
        a=angle.copy()
        for step in range(28):
            res,v,den,beta=evaluate(a,delta,angle)
            if np.max(abs(res))<9e-15:break
            a-=np.clip(res*(R0+v*(1+beta**2))/den,-.05,.05)
        res,v,den,beta=evaluate(a,delta,angle)
        bad=abs(res)>=9e-15
        if bad.any():
            ang=angle[bad];dr=delta[bad]
            left=ang-np.pi/2;right=ang+np.pi/2
            if np.any(evaluate(left,dr,ang)[0]>0) or np.any(evaluate(right,dr,ang)[0]<0):
                raise ArithmeticError('ruling inverse lost enclosing interval')
            for _ in range(55):
                mid=(left+right)/2
                val=evaluate(mid,dr,ang)[0]
                left=np.where(val<=0,mid,left);right=np.where(val>0,mid,right)
            a[bad]=(left+right)/2
            res,v,den,beta=evaluate(a,delta,angle)
            if np.max(abs(res))>5e-14 or np.min(den)<=0:
                raise ArithmeticError(('ruling inverse residual or Jacobian',np.max(abs(res)),np.min(den)))
        p,t,tu,e,n,b,la,eu,nu,euu,nuu=self.all_data(a)
        st,ct=np.sin(angle-a),np.cos(angle-a)
        er,et=times(ct,e)+times(st,t),-times(st,e)+times(ct,t)
        gr,gu=b.x*ct+st,rr*(ct-b.x*st)
        cur=la.x/den
        bare=[p+times(v,e-times(b.x,t)),er,times(rr,et),times(cur*gr**2,n),
              et+times(cur*gr*gu,n),-times(rr,er)+times(cur*gu**2,n)]
        def inverse(dx,dy):
            d=(b.x*dx+dy)/den
            return d,dx-v*b.x*d
        ar,vr=inverse(ct,st)
        au,vu=inverse(-rr*st,rr*ct)
        qxx=-R0+v*(2*b.d-1);qxy=v*(b.x-b.dd)
        def second(dx,dy,ai,vi,aj,vj):
            h=ai*aj
            cross=ai*vj+vi*aj
            return inverse(dx-qxx*h-b.x*cross,dy-qxy*h-(1-b.d)*cross)[0]
        arr=second(0.,0.,ar,vr,ar,vr)
        aru=second(-st,ct,ar,vr,au,vu)
        auu=second(-rr*ct,-rr*st,au,vu,au,vu)
        norm=[n,times(ar,nu),times(au,nu),times(ar*ar,nuu)+times(arr,nu),
              times(ar*au,nuu)+times(aru,nu),times(au*au,nuu)+times(auu,nu)]
        return bare,norm


@lru_cache(maxsize=96)
def accurate_state(h):
    return Bracketed(float(np.clip(h/(np.pi/3),0,1)))

R.B.state=accurate_state
R.motion.cache_clear()

def smoothstep(v,width):
    t=np.clip(v/width,0,1)
    return np.stack((1-t**3*(10-15*t+6*t*t),-30*t*t*(1-t)**2/width,
                     -60*t*(1-t)*(1-2*t)/width**2))

def zbase(f,j,x):
    _,z,_,_,_,zp,_,_,_,zpp,*_=f.original.old._data(j,x)
    return np.stack((z,zp,zpp))

def reflection(f,j,x,z,width):
    # Mirror the z departure from the old rotational immersion.  Its z is
    # constant on the flat material annuli. Outside the rims use a C² gate.
    if j in (0,5):
        v=1-x if j==0 else x
        w=smoothstep(v,width)
        if j==0:w[1]*=-1
    else:w=np.stack((np.ones_like(x),np.zeros_like(x),np.zeros_like(x)))
    delta=z.copy()
    old=zbase(f,j,x)
    for i,k in ((0,0),(1,1),(3,2)):delta[i,:,:,2]-=old[k,:,None]
    delta[...,:2]=0.
    return z-2*S.multiply(delta,w)

@lru_cache(maxsize=8192)
def arclength(v,n=32):
    if v==0:return 0.
    nodes,weights=quadrature(n)
    cuts=[0.,v] if v<=.045 else [0.,.045,v]
    val=0.
    for l,r in zip(cuts,cuts[1:]):
        x=(l+r)/2+(r-l)/2*nodes
        val+=(r-l)/2*sum(w*D.metric(y)[1] for w,y in zip(weights,x))
    return val

@lru_cache(maxsize=4)
def quadrature(n):return leggauss(n)

class Family(D.Family):
    def __init__(self,parent,path,cut,flip,width=.52):
        super().__init__(parent,path,cut)
        self.flip=bool(flip);self.fade_width=width;self.H=parent.base.e.collar.height
        self.identity.update(reflect_marked_annulus=self.flip,arc='fixed true meridian length',
                             registration_source=C.sha(__file__),fade=width.hex())
        self.physical=S.identity(self.identity)
    def coord(self,j,x):
        v=x if j==2 else 1-x
        par=np.array([D.metric(k)[1:3] for k in v])
        s=np.array([arclength(float(k))-arclength(1.) for k in v])
        return (s,par[:,0],par[:,1]) if j==2 else (-s,par[:,0],-par[:,1])
    def six(self,j,x,u,h=0.):
        x=np.asarray(x);u=np.asarray(u);h=float(h)
        if j not in (2,3):
            z=self.base.six(j,x,u,h)
            return reflection(self,j,x,z,self.fade_width) if self.flip else z
        neutral=self.base.base.six(j,x,u,h)
        z=reflection(self,j,x,neutral,self.fade_width) if self.flip else neutral.copy()
        v=x if j==2 else 1-x
        keep=v<=self.cut+2e-15
        pose=self.pose(h)*(sg if self.flip else np.ones(3))
        if np.any(keep):
            vv=v[keep]
            d=self.fourier(h,vv,u)
            if self.flip:
                d*=sg
                zd=zbase(self,2,vv)
                for i,k in ((0,0),(1,1),(3,2)):
                    d[i,:,:,2]+=2*((self.H if k==0 else 0.)-zd[k,:,None])
            if j==3:
                d*=sg;d[[1,4]]*=-1
            d[0]+=pose if j==2 else -pose
            z[:,keep]+=d
        if np.all(keep):return z
        edge=np.array([self.cut])
        lo,dlo,d2lo=[a[0] for a in self.coord(2,edge)]
        s,ds,dss=self.coord(j,x[~keep])
        p=self.spl(h);ck=[p(self.cut,i) for i in range(3)]
        angle=np.exp(1j*np.outer(u-h,self.freq));weights=np.ones(len(self.freq))*2;weights[0]=1.
        zn=zbase(self,2,edge)[:,0]
        vals={}
        for aa in range(3):
            a=angle*(weights*(1j*self.freq)**aa)
            y=np.stack([np.einsum('kc,uk->uc',c,a).real@R.rotation(h).T for c in ck])
            if self.flip:
                y*=sg
                if aa==0:y[:,:,2]+=2*(np.array([self.H,0.,0.])-zn)[:,None]
            e=np.stack((y[0],y[1]/dlo,(y[2]-y[1]*d2lo/dlo)/dlo**2))
            f=e*sg;f[1]*=-1
            if aa==0:e[0]+=pose;f[0]-=pose
            poly=BPoly.from_derivatives([lo,-lo],[e,f])
            for i in range(3-aa):vals[i,aa]=poly(s,i)
        z[:,~keep]+=S.apply_radial(np.stack([vals[k] for k in D.pairs]),ds,dss)
        return z

def load_family(exterior,opening,field,cut=.25,flip=True):
    return Family(R.load_family(exterior,opening),field,float(cut),flip)

def observe(fam):
    scores=[]
    for h in np.linspace(0,np.pi/3,9):
        v=np.unique(np.r_[np.linspace(0,1,79),.045,fam.cut-1e-6,fam.cut,fam.cut+1e-6])
        u=2*np.pi*(np.arange(139)+.413)/139
        one=[]
        for j in (2,3):
            x=v if j==2 else 1-v
            p,V,U,A,B,Y=fam.six(j,x,u,h);g,_,_=fam.original.geometry(j,x,u)
            X=np.stack((V,U),axis=-2);I=X@X.swapaxes(-1,-2)
            n=np.cross(V,U);area=np.linalg.norm(n,axis=-1)
            if area.min()<1e-10:
                one.append([1e3]*4);continue
            n/=area[...,None]
            II=np.stack([np.sum(z*n,axis=-1) for z in (A,B,B,Y)],axis=-1).reshape(I.shape)
            inv=np.linalg.inv(np.linalg.cholesky(g))
            val=np.max(abs(np.linalg.eigvalsh(inv@I@inv.swapaxes(-1,-2)-np.eye(2))),axis=-1)
            inv=np.linalg.inv(np.linalg.cholesky(I))
            K=np.max(abs(np.linalg.eigvalsh(inv@II@inv.swapaxes(-1,-2))),axis=-1)
            a=v<=fam.cut;one.append([val[a].max(),val[~a].max(),K[a].max(),K[~a].max()])
        scores.append(np.max(one,axis=0))
    result=np.max(scores,axis=0)
    print(json.dumps(dict(stage='signed-Cauchy-rim-comparison',cut=fam.cut,flip=fam.flip,
                          physical=fam.physical,wing_bridge_gram_K=result.tolist())),flush=True)
    return result

if __name__=='__main__':
    a=argparse.ArgumentParser()
    for v in ('exterior','opening','field'):a.add_argument(v,type=Path)
    opt=a.parse_args();parent=R.load_family(opt.exterior,opt.opening)
    print(json.dumps(dict(stage='arclength-convergence',length=arclength(1.),
                          maximum24_40=max(abs(arclength(float(x),24)-arclength(float(x),40)) for x in np.linspace(0,1,101)))),flush=True)
    candidates=[]
    for flip in (False,True):
        for cut in (.055,.08,.12,.18,.25,.38,.54,.70,.82):
            fam=Family(parent,opt.field,cut,flip);s=observe(fam)
            candidates.append((max(s[:2])+max(0.,max(s[2:])-2.703),fam))
    for flip in (False,True):
        fam=min((a for a in candidates if a[1].flip==flip),key=lambda a:a[0])[1]
        print(json.dumps(dict(stage='seam-before-global-observer',flip=flip,cut=fam.cut,seams=C.H.H.checks(fam))),flush=True)
        C.complete(fam,83,167,17)
        print(json.dumps(dict(stage='arc-closed-Cauchy-terminal',physical=fam.physical,selected_cut=fam.cut,
                              flip=flip,material=W.material(*W.witnesses(fam)),identity=fam.identity)),flush=True)
