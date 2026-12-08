"""Full moving marked spine, six actual closure equations, and genuine closed
three-dimensional material meridians on the certified initial thick torus."""
import json
import numpy as np
from scipy.spatial.transform import Rotation
from r940_close_soft_nonround_normal_sections_with_exact_equal_material_perimeters_on_scaled_inflected_spines import spine
from r940_price_two_complete_torus_families_around_the_closed_inflected_asymptotic_line_with_soft_periodic_transverse_curvature import geom

RHO=1.76


def basis(t):
    return np.column_stack([np.ones_like(t)]+[f(j*t) for j in range(1,6) for f in (np.cos,np.sin)])


class Rod:
    def __init__(self,n):
        self.n=n
        tw,X,w,T,e,N,k,tau=spine(2*n,.8,.15,.18)
        self.X=X[::2];self.T=T[::2];self.e=e[::2];self.N=N[::2];self.ta=tau[::2]
        self.step=np.roll(self.X,-1,axis=0)-self.X
        self.t=tw[::2];self.mid=(T[1::2],e[1::2],tau[1::2],w[1::2]*2*np.pi/n)
        self.B=basis(self.t);self.Bm=basis(tw[1::2])
        self.p=14
    def material(self,c,mid=False):
        c=np.atleast_2d(c)
        t=self.t+np.pi/self.n if mid else self.t
        u=self.mid[2] if mid else self.ta
        B=self.Bm if mid else self.B
        z=.018*np.tanh(c[:,11,None]+c[:,12,None]*np.cos(2*t)+c[:,13,None]*np.sin(2*t))
        phi=c[:,:11]@B.T
        sn=np.sin(phi);cs=np.cos(phi)
        plus=1/RHO;minus=-RHO*u*u
        pm=-minus/(plus-minus);qm=u/(plus-minus);im=1-pm
        p00=pm*cs**2+2*qm*sn*cs+im*sn**2
        p01=qm*(cs**2-sn**2)+(im-pm)*sn*cs
        lp=plus*np.exp(z);lm=minus*np.exp(-z)
        return lm+(lp-lm)*p00,(lp-lm)*p01,lp-(lp-lm)*p00
    def pose(self,c,retain=False):
        c=np.asarray(c);c=np.atleast_2d(c);batch=len(c)
        n,m,l=self.material(c,True);T,e,tau,ds=self.mid
        v=((m-tau)[:,:,None]*T[None]-n[:,:,None]*e[None])*ds[None,:,None]
        full=Rotation.from_rotvec(v.reshape(-1,3)).as_matrix().reshape(batch,self.n,3,3)
        half=Rotation.from_rotvec(v.reshape(-1,3)/2).as_matrix().reshape(batch,self.n,3,3)
        increments=np.einsum('bnij,nj->bni',half,self.step)
        Q=np.broadcast_to(np.eye(3),(batch,3,3)).copy()
        P=np.broadcast_to(self.X[0],(batch,3)).copy()
        savedP=[];savedQ=[]
        for j in range(self.n):
            if retain:savedP.append(P.copy());savedQ.append(Q.copy())
            P+=np.einsum('bij,bj->bi',Q,increments[:,j])
            Q=Q@full[:,j]
        err=np.column_stack([(P-self.X[0])/6,Rotation.from_matrix(Q).as_rotvec()])
        if not retain:return err
        return err,np.swapaxes(savedP,0,1),np.swapaxes(savedQ,0,1)
    def jac(self,c):
        eps=2e-6
        walk=np.concatenate([c[None],c+eps*np.eye(self.p),c-eps*np.eye(self.p)])
        f=self.pose(walk)
        return f[0],((f[1:1+self.p]-f[1+self.p:])/(2*eps)).T
    def correct(self,c,v,a):
        for it in range(24):
            f,J=self.jac(c);r=np.r_[f,v@c-a]
            if max(abs(r))<2e-10:return c,it,max(abs(r))
            A=np.vstack([J,v]);d=np.linalg.lstsq(A,-r,rcond=5e-9)[0]
            d/=max(1,np.linalg.norm(d)/.8)
            alpha=2.**-np.arange(9);cc=c+alpha[:,None]*d
            F=self.pose(cc);new=np.column_stack([F,cc@v-a])
            good=np.flatnonzero(np.linalg.norm(new,axis=1)<np.linalg.norm(r)*(1-1e-5))
            if not len(good):break
            c=cc[good[0]]
        return c,it,float(max(abs(np.r_[self.pose(c)[0],v@c-a])))
    def targets(self):
        f,J=self.jac(np.zeros(self.p));U,sv,V=np.linalg.svd(J,full_matrices=True)
        rank=int(np.sum(sv>1e-7));K=V[rank:].T
        h=1e-5;c=np.vstack([np.zeros(self.p),h*K.T,-h*K.T])
        _,P,Q=self.pose(c,True);sel=np.arange(0,self.n,max(1,self.n//24))
        E=(self.e+RHO*self.ta[:,None]*self.T)/np.sqrt(1+(RHO*self.ta)**2)[:,None]
        # Four true transported stations on every selected angular section.
        raw=np.stack([P[:,sel]+RHO*np.einsum('bnij,nj->bni',Q[:,sel],
                   np.sin(u)*E[sel]+(1-np.cos(u))*self.N[sel]) for u in np.arange(4)*np.pi/2],axis=2)
        raw=raw.reshape(len(c),-1,3);base=raw[0];X=base-base.mean(axis=0)
        zero=np.zeros_like(X);Jrig=[]
        for j in range(3):
            e=np.eye(3)[j];Jrig.extend([zero+e,np.cross(e,X)])
        Z=np.stack(Jrig,axis=-1).reshape(-1,6)
        DF=((raw[1:1+K.shape[1]]-raw[1+K.shape[1]:])/(2*h)).reshape(K.shape[1],-1).T
        DF-=Z@np.linalg.lstsq(Z,DF,rcond=None)[0]
        _,s,v=np.linalg.svd(DF,full_matrices=False)
        return K@v[:3].T,sv,s
    def surface(self,c,nt=96):
        f,P,Q=self.pose(c,True);P=P[0];Q=Q[0]
        T=np.einsum('nij,nj->ni',Q,self.T);e=np.einsum('nij,nj->ni',Q,self.e)
        N=np.einsum('nij,nj->ni',Q,self.N)
        n,m,l=(x[0] for x in self.material(c))
        lam=RHO*self.ta;w=np.sqrt(1+lam*lam)
        E=(e+lam[:,None]*T)/w[:,None];B=np.cross(E,N)
        alpha=lam/w; b=(l+2*lam*m+lam**2*n)/(w*w);om=(m+lam*n)/w
        phi2=(alpha*b*b-om*b)*w
        x=2*np.pi*np.arange(nt)/nt
        theta=x[None]+(RHO*b[:,None]-1)*np.sin(2*x)[None]/2
        phi=RHO**2*phi2[:,None]*(np.cos(x)-np.cos(3*x))[None]/8
        U=np.cos(phi)[:,:,None]*(np.cos(theta)[:,:,None]*E[:,None]+np.sin(theta)[:,:,None]*N[:,None])+np.sin(phi)[:,:,None]*B[:,None]
        dF=RHO*U;freq=np.fft.fftfreq(nt)*nt;freq[0]=1
        hat=np.fft.fft(dF,axis=1)/(1j*freq[None,:,None]);hat[:,0]=0
        ant=np.fft.ifft(hat,axis=1).real
        Y=P[:,None]+ant-ant[:,0:1];return Y,dict(rod_position=float(np.linalg.norm(f[0,:3])*6),
                rod_rotation=float(np.linalg.norm(f[0,3:])),transverse_closure=float(np.max(abs(dF.mean(axis=1))*2*np.pi)),
                max_n=float(np.max(abs(n))),gauss=float(np.max(abs(n*l-m*m+self.ta**2))))


def rms(A,B):
    P=A.reshape(-1,3);Q=B.reshape(-1,3);P=P-P.mean(axis=0);Q=Q-Q.mean(axis=0)
    u,_,v=np.linalg.svd(Q.T@P)
    return float(np.sqrt(np.mean(np.sum((P-Q@(u@v))**2,axis=1))))


def main():
    rod=Rod(216); fine=Rod(640);v,sv,s=rod.targets()
    geom0={}
    for R in (rod,fine):
        Y,_=R.surface(np.zeros(R.p));row,G,W,N=geom(Y)
        geom0[R.n]=(Y,G,row['D']/10)
    routes=[];saved={}
    def observed(R,c,tag,save=False):
        Y,g=R.surface(c);base,G0,r=geom0[R.n];row,G,W,N=geom(Y,r)
        u=np.linalg.inv(np.linalg.cholesky(G0));spec=np.linalg.eigvalsh(u@G@u.swapaxes(-1,-2))
        if save:saved[tag]=W
        return dict(report=g,geometry=row,gram=[float(spec.min()),float(spec.max())],
                  rms=rms(Y,base),max_registered=float(np.linalg.norm(Y-base,axis=-1).max()))
    for j in range(3):
        for sign in (-1,1):
            direction=v[:,j]*sign;c=np.zeros(rod.p);history=[];last=None
            for a in (.10,.24,.44,.72,1.05,1.45,1.95,2.6):
                c,it,error=rod.correct(c+(a-c@direction)*direction,direction,a)
                if error>2e-8:
                    history.append(dict(a=a,error=error,iterations=it));break
                history.append(dict(a=a,iterations=it,error=error,coeff=c.tolist(),actual=observed(rod,c,'')))
                last=(a,c.copy())
            detail=None
            if last:
                a,c=last;raw=fine.pose(c)[0];cf,it,error=fine.correct(c.copy(),direction,a)
                detail=dict(a=a,fine_raw=float(np.max(abs(raw))),fine_error=error,
                         correction=float(np.linalg.norm(c-cf)),coeff=cf.tolist(),actual=observed(fine,cf,f'W_{j}_{sign}',True))
            routes.append(dict(j=j,sign=sign,dir=direction.tolist(),history=history,fine=detail))
    results=dict(singular_values=sv.tolist(),marker_directions=s.tolist(),routes=routes)
    with open('whole-moving-darboux-torus-price.json','w') as f:json.dump(results,f)
    np.savez_compressed('whole-moving-darboux-torus-fine-six.npz',**saved)
    print('RESULT '+json.dumps(dict(closure=sv.tolist(),
        routes=[dict(j=u['j'],sign=u['sign'],steps=len([z for z in u['history'] if 'actual' in z]),
                     fine=u['fine']) for u in routes]),separators=(',',':')))


if __name__=='__main__':main()
