"""Physical Rayleigh quotient and independent finite two-jet tests on the certified tube."""
import json
import numpy as np
from scipy.linalg import eigh, null_space
from r940_solve_the_full_doubly_periodic_linear_gauss_codazzi_equations_and_both_spatial_holonomies_of_the_inflected_tube import fundamental, equations, recover, derivative

def derivs(X):
    return np.stack((derivative(X), derivative(X.swapaxes(0,1)).swapaxes(0,1)), axis=-2)

def symvec(S):
    return np.stack((S[...,0,0], np.sqrt(2)*S[...,0,1], S[...,1,1]), axis=-1)

def complexify(q):
    a,b=np.split(q,2)
    return a+1j*b

class Surface:
    def __init__(self,X):
        self.X=X
        self.dX=derivs(X)
        gram=self.dX@self.dX.swapaxes(-1,-2)
        self.invc=np.linalg.inv(np.linalg.cholesky(gram))
        area=np.sqrt(np.linalg.det(gram))
        self.weight=np.sqrt(area/area.sum())
        self.shape=X.shape
        translations=np.broadcast_to(np.eye(3),X.shape[:2]+(3,3))
        rotations=np.stack([np.cross(axis,X) for axis in np.eye(3)],axis=-1)
        self.rigid=np.concatenate((translations,rotations),axis=-1)
        self.rigid_flat=(self.rigid*self.weight[...,None,None]).reshape(-1,6)
        self.rigid_inv=np.linalg.pinv(self.rigid_flat)

    def gauge(self,V):
        coeff=self.rigid_inv@(V*self.weight[...,None]).ravel()
        return V-self.rigid@coeff,coeff

    def tensors(self,V):
        dV=derivs(V)
        m=self.dX@dV.swapaxes(-1,-2)
        G=self.invc@(m+m.swapaxes(-1,-2))@self.invc.swapaxes(-1,-2)
        d=self.invc@dV
        return G,d@d.swapaxes(-1,-2)

    def pack(self,S):
        return (symvec(S)*self.weight[...,None]).ravel()

    def price(self,V):
        P,_=self.gauge(V)
        S,Q=self.tensors(P)
        return dict(motion=float(np.linalg.norm(P*self.weight[...,None])),
                    rms=float(np.linalg.norm(self.pack(S))),
                    peak=float(abs(np.linalg.eigvalsh(S)).max()),
                    quadratic_peak=float(abs(np.linalg.eigvalsh(Q)).max()))

    def finite(self,Y,R=1.73):
        D=derivs(Y);d0=derivs(D[...,0,:]);d1=derivs(D[...,1,:])
        normal=np.cross(D[...,0,:],D[...,1,:])
        mag=np.linalg.norm(normal,axis=-1)
        N=normal/np.maximum(mag[...,None],1e-30)
        dot=lambda V:np.sum(V*N,axis=-1)
        B=np.stack([dot(d0[...,0,:]),dot(d0[...,1,:]),dot(d1[...,0,:]),dot(d1[...,1,:])],axis=-1).reshape(D.shape[:2]+(2,2))
        g=D@D.swapaxes(-1,-2)
        fac=np.linalg.inv(np.linalg.cholesky(g))
        curv=np.linalg.eigvalsh(fac@((B+B.swapaxes(-1,-2))/2)@fac.swapaxes(-1,-2))
        rel=np.linalg.eigvalsh(self.invc@g@self.invc.swapaxes(-1,-2))
        # Full cross test on this documented independent subgrid only.
        Yc=Y[::8,::4,:].reshape(-1,3);Nc=N[::8,::4,:].reshape(-1,3)
        Ic=Y[::8,::4,:]-self.X[::8,::4,:]
        from scipy.spatial import cKDTree
        out,inc=Yc+R*Nc,Yc-R*Nc
        cout=cKDTree(out);cin=cKDTree(inc);points=cKDTree(Yc)
        gap1=float(min(points.query(out)[0].min(),points.query(inc)[0].min())-R)
        gap2=float(cout.query(inc)[0].min()-2*R)
        old=self.X[::8,::4,:].reshape(-1,3)
        def diam(x):
            from scipy.spatial.distance import pdist
            return float(pdist(x).max())
        def fit(a,b):
            a=a-a.mean(axis=0);b=b-b.mean(axis=0);sv=np.linalg.svd(a.T@b,compute_uv=False)
            return float(np.sqrt(max(0,np.sum(a*a+b*b)-2*sum(sv))/len(a)))
        return dict(gram_min=float(rel.min()),gram_max=float(rel.max()),curvature=float(abs(curv).max()),
                    focal=float(1/R-abs(curv).max()),ordinary_ball=gap1,opposite_ball=gap2,
                    diameter=diam(Yc),rigid_quotient_rms=fit(old,Yc),min_area=float(mag.min()))

def raw(c,base,M,N,nx):
    return recover(complexify(c),base,M,N,nx)[1][1]

def level(M,N,nt,nx,save):
    base=fundamental(nt);held=fundamental(384)
    _,C,jj=equations(fundamental(1024),M,N)
    constraints=null_space(C,rcond=2e-12);n=constraints.shape[1]
    zeros=np.zeros(constraints.shape[0]//2)
    initial=recover(zeros,base,M,N,nx)[1][0]
    sh=Surface(initial);hsh=Surface(recover(zeros,held,M,N,96)[1][0])
    D=np.empty((3*nt*nx,n));U=np.empty_like(D)
    for col,cc in enumerate(constraints.T):
        V,k=sh.gauge(raw(cc,base,M,N,nx))
        D[:,col]=sh.pack(sh.tensors(V)[0])
        U[:,col]=(V*sh.weight[...,None]).ravel()
    B=U.T@U;A=D.T@D
    lam,Q=eigh(B,driver='evd');good=lam>lam[-1]*1e-11
    whitener=Q[:,good]/np.sqrt(lam[good])
    W=whitener.T@A@whitener; _,eig=eigh((W+W.T)/2,subset_by_index=(0,3),driver='evr')
    spec=[];finite=[];flat=constraints@whitener@eig
    for i,cc in enumerate(flat.T):
        V,c1=sh.gauge(raw(cc,base,M,N,nx));H0=raw(cc,held,M,N,96)-hsh.rigid@c1
        spec.append(dict(training=sh.price(V),held=hsh.price(H0),closure=float(abs(C@cc).max())))
        if i:continue
        # Complete second-order metric equation in this actual space.
        q=sh.pack(sh.tensors(V)[1]);target=-2*q
        ew,ek=eigh(A,driver='evd');active=ew>ew[-1]*2e-12
        y=ek[:,active]@((ek[:,active].T@(D.T@target))/ew[active])
        c2=constraints@y;V2,g2=sh.gauge(raw(c2,base,M,N,nx))
        H2=raw(c2,held,M,N,96)-hsh.rigid@g2
        F0,Q0=hsh.tensors(H0);F2,_=hsh.tensors(H2)
        second=dict(before=float(np.linalg.norm(hsh.pack(2*Q0))),after=float(np.linalg.norm(hsh.pack(2*Q0+F2))),
                    training_before=float(np.linalg.norm(target)),training_after=float(np.linalg.norm(D@y-target)),
                    motion=float(np.linalg.norm(H2*hsh.weight[...,None])),spectral_cutoff=2e-12)
        for a in (-.5,-.1,.1,.5):
            for use2 in (False,True):
                P=hsh.X+a*H0+(.5*a*a*H2 if use2 else 0.)
                finite.append(dict(amplitude=a,quadratic=use2,**hsh.finite(P)))
        for key,val in dict(coefficient=cc,second=c2,velocity=H0,acceleration=H2,
                            initial=hsh.X,rigid1=c1,rigid2=g2).items():save[f'{M}_{N}_{key}']=val
    return dict(M=M,N=N,dimensions=n,motion_rank=int(sum(good)),squared_cutoff=1e-11,
                field=spec,second=second,finite=finite)

def main():
    save={};allres=[]
    for args in ((5,4,64,32),(8,6,72,36),(12,8,80,40)):
        q=level(*args,save);allres.append(q)
        print('LEVEL '+json.dumps(q,separators=(',',':')),flush=True)
    np.savez_compressed('actual-physical-torus-velocities-accelerations-and-six-period-coefficients.npz',**save)
    with open('fixed-torus-physical-rayleigh-and-actual-quadratic-price.json','w') as f:json.dump(allres,f)
    print('RESULT '+json.dumps([dict(M=r['M'],N=r['N'],rank=r['motion_rank'],train=r['field'][0]['training'],held=r['field'][0]['held'],second=r['second'],finite=r['finite']) for r in allres],separators=(',',':')))
if __name__=='__main__':main()
