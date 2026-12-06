"""Physical upper-disk evaluations for the two enlarged material point clouds."""
import pathlib,subprocess,tempfile
import numpy as np
from scipy.spatial.transform import Rotation
import develop

Q=.8352;CUT=.03;H=2.0048;RAD=.463;TARGET=2.12
MODES=np.array([(.12,.15),(.22,.18),(.33,.18),(.44,.15),(.53,.15),(.60,.18),(.69,.13),(.76,.075),
                (.03,.12),(.07,.13),(.265,.09),(.485,.09)])
MC=MODES.size*2
P0=np.r_[0.,np.repeat(Q*np.array([.35,.67,1.]),24)]
P1=np.repeat(np.linspace(.12,Q,7),64)
P=np.r_[P0,P1]
IX=np.r_[0,np.tile(np.arange(24)*8,3),np.tile(np.arange(64)*3,7)].astype(int)
PHASE=Rotation.from_rotvec([0,0,-np.pi/4]).as_matrix()
KR,KU=np.meshgrid(np.r_[np.linspace(CUT,Q,41),[.12,.22,.33,.44,.53,.60,.69,.76]],
                  (np.arange(96)+.31)*2*np.pi/96,indexing='ij')
AR=KR.ravel();AU=KU.ravel();K0=2/(1+AR**2)**2
HLIM=(TARGET**2-K0**2)/(2*TARGET)

class MissingSector(ValueError):
    def __init__(self, sector, message):
        super().__init__(sector, message)
        self.sector = sector

class CheckedChart(develop.PhysicalChart):
    def values(self, alpha, beta):
        try:
            return super().values(alpha, beta)
        except (ValueError, IndexError) as exc:
            for sx, sy in self.quadrants:
                select = ((alpha >= 0) == (sx > 0)) & ((beta >= 0) == (sy > 0))
                if not np.any(select):
                    continue
                try:
                    super().values(alpha[select], beta[select])
                except (ValueError, IndexError) as local:
                    raise MissingSector((sx, sy), str(local)) from exc
            raise

def field(x,n,nr,out=None,save=False,cover=None):
    with tempfile.TemporaryDirectory() as tmp:
        d=pathlib.Path(tmp);pre=d/'chart';src=d/'profiles'
        np.savetxt(src,np.c_[MODES,x.reshape(-1,4)],header=str(len(MODES)),comments='',fmt='%.17g')
        for i in (-1,1):
            for j in (-1,1):
                subprocess.run(['./axis_model',str(pre)+f'-{i}-{j}',str(CUT),str(Q-CUT),'0',str(n),str(i),str(j),'0',str(1.09 if cover is None else cover[i,j]),str(src)],check=True,capture_output=True)
        develop.prior.Q=CUT;develop.prior.WIDTH=Q-CUT
        chart=CheckedChart(pre,n)
        u=np.arange(192)*2*np.pi/192+np.pi/4
        p=np.unique(np.r_[np.linspace(CUT,Q,nr+1),P[P>CUT]])
        frame=np.tile(np.eye(3),(192,1,1));dx=np.zeros((192,3))
        xyz=np.zeros((len(P),3));N=np.zeros_like(xyz);N[0,2]=1.
        for i,r in enumerate(p):
            take=np.flatnonzero(P==r)
            if len(take):
                old,ef=develop.analytical(r,u[IX[take]],0.)
                xyz[take]=(old+dx[IX[take]])@PHASE.T
                N[take]=(frame[IX[take]]@ef)[:,:,2]@PHASE.T
            if i==len(p)-1:break
            h=p[i+1]-r;mid=r+h/2;lam=1+mid*mid
            ef=develop.analytical(mid,u,0.)[1]
            ds,dt=develop.matrix(chart,mid,u)[:2]
            axis=(ef@np.stack([dt,-ds,np.zeros(len(u))],axis=-1)[:,:,None])[:,:,0]*(lam*h)
            half=frame@Rotation.from_rotvec(axis/2).as_matrix()
            dx+=h*lam*((half-np.eye(3))@ef[:,:,0,None])[:,:,0]
            frame=frame@Rotation.from_rotvec(axis).as_matrix()
        ss,_,uu=develop.matrix(chart,AR,AU)[2:5];mean=(ss+uu)/2
        assert np.max(abs(np.linalg.norm(N,axis=1)-1))<1e-10
        if save:
            disc=develop.world(chart,dict(square=CUT,outer=Q,height=H),224,576)
            np.savez_compressed(out/'complete-selected-static-disk.npz',**disc)
            np.savetxt(out/'selected-axis.txt',np.c_[MODES,x.reshape(-1,4)],header=str(len(MODES)),comments='',fmt='%.17g')
        return xyz,N,mean

def flat(y):return np.r_[y[0].ravel(),y[1].ravel(),y[2]]
def unflat(d):
    k=len(P)*3
    return d[:k].reshape(len(P),3,-1),d[k:2*k].reshape(len(P),3,-1),d[2*k:]


def unit(a):return a/np.maximum(1e-15,np.linalg.norm(a,axis=-1,keepdims=True))
def loss(t):
    t=np.minimum(1.,abs(t));return RAD*(np.arcsin(t)-t)

SIGNS=[(0,0,1),(0,0,-1),(-1,1,-1),(1,-1,-1),(-1,0,-1),(1,0,-1),(0,-1,-1),(0,1,-1)]
class Cloud:
    def __init__(self,data,offset):
        self.y=data['Y'];self.m=unit(data['M']);self.U=data['U']
        self.need=data['lower_threshold'];self.ids=offset+np.arange(len(data['P']))
        j=np.arange(96);c=1-2*(j+.5)/96;s=np.sqrt(1-c*c);q=j*np.pi*(3-np.sqrt(5))
        self.rays=np.vstack(([0,0,1.],[0,0,-1.],np.stack([s*np.cos(q),s*np.sin(q),c],axis=-1)))
        self.lower_ray=loss(self.m@self.rays.T)-self.y@self.rays.T

    def scores(self,xyz,N,A,b,count=195):
        x=xyz[self.ids]@A.T+b;n=unit(N[self.ids]@A.T)
        d=x[:,None]-self.y[None];g=[];rows=[];raw=[];rays=[];maxima=[]
        def register(v,gate,direction=None):
            maxima.append(float(v.max()))
            ids=np.argpartition(v.ravel(),-count)[-count:];i,j=np.unravel_index(ids,v.shape)
            rows.append(np.column_stack((np.full(count,gate),i,j)))
            raw.append(v[i,j]);rays.append(np.zeros((count,3)) if direction is None else direction[i,j])
        dist=np.linalg.norm(d,axis=-1);register(dist-self.U,0);register(self.need-dist,1)
        for gnum,(s,t,sg) in enumerate(SIGNS[2:],2):
            register((2 if gnum<4 else 1)*RAD-np.linalg.norm(d+RAD*(s*n[:,None]-t*self.m[None]),axis=-1),gnum)
        v=unit(d);peak=np.full(self.U.shape,-np.inf);direction=np.zeros(d.shape)
        def consider(w,value):
            good=value>peak
            peak[good]=value[good]
            direction[good]=np.broadcast_to(w,d.shape)[good]
        opts=(v,unit(v+.3*np.sign(np.sum(v*n[:,None],axis=-1))[...,None]*n[:,None]),
              unit(v+.3*np.sign(np.sum(v*self.m[None],axis=-1))[...,None]*self.m[None]))
        for w in opts:
            consider(w,np.sum(w*d,axis=-1)+loss(np.sum(w*n[:,None],axis=-1))+loss(np.sum(w*self.m[None],axis=-1))-self.U)
        # Preserve all original 96+2 directions, and test the normal cusps explicitly.
        upper_ray=x@self.rays.T+loss(n@self.rays.T)
        for i,w in enumerate(self.rays):
            consider(w,upper_ray[:,i,None]+self.lower_ray[None,:,i]-self.U)
        for w in (n[:,None],-n[:,None],self.m[None],-self.m[None]):
            consider(w,np.sum(w*d,axis=-1)+loss(np.sum(w*n[:,None],axis=-1))+loss(np.sum(w*self.m[None],axis=-1))-self.U)
        register(peak,8,direction)
        return np.vstack(rows),np.concatenate(raw),np.vstack(rays),maxima

    def gradient(self,state,A,b,report,D):
        xyz,N,_=state;dp,dn,_=unflat(D)
        rows,raw,rays,_=report
        gg,i,j=rows.T;id=self.ids[i]
        move=xyz[id]@A.T;normal=unit(N[id]@A.T)
        delta=move+b-self.y[j];gx=np.zeros_like(move);gn=gx.copy()
        for g,(s,t,sign) in enumerate(SIGNS):
            ok=gg==g
            if not np.any(ok):continue
            rr=delta[ok]+RAD*(s*normal[ok]-t*self.m[j[ok]])
            gx[ok]=sign*unit(rr)
            gn[ok]=s*RAD*gx[ok]
        ok=gg==8
        w=rays[ok];ns=normal[ok];z=np.sum(w*ns,axis=1)
        tangent=w-z[:,None]*ns;sine=np.linalg.norm(tangent,axis=1)
        gn[ok]=RAD*(np.sign(z)*(1-sine))[:,None]*unit(tangent)
        gx[ok]=w
        gn-=np.sum(gn*normal,axis=1)[:,None]*normal
        angular=np.cross(move,gx)+np.cross(normal,gn)
        jshape=np.einsum('id,idk->ik',gx@A,dp[id])+np.einsum('id,idk->ik',gn@A,dn[id])
        return np.c_[jshape,angular,gx]
