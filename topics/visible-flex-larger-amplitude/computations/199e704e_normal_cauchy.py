"""Generate a periodic real C2 shoulder in the fixed R1324 target from one recorded Cauchy circle.

The seed consists of the normalized complex Fourier coefficients of the mirror
circle extracted at material latitude .26 of R1330. The final surface uses the
explicit parity projection defined by its exact rational Gram verifier.
"""
import argparse,importlib,json
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly
from c9e73f4a_native_cartesian import Frame
Collar=importlib.import_module('199e704e_construction_collar').Collar
TARGET='8bb6da01458089261021c35f78fbfdc18a8f4dc8ad5a19db40aa565eb49a356a'
CORE='da28d692e102e939ff0e6f91b24a28fd03e4912e4b338ebd67e063b7ecb189ab'
dot=lambda a,b:np.einsum('...i,...i->...',a,b)
SEED=np.array([
    [(0.4018895140122791+0j), (-1.1220433694040903e-17+0j), (1.5449033924971184e-17+0j)],
    [(-2.535208927564865e-18+4.282014492451089e-20j), (1.4750951993410423e-17+0.4543912811052543j), (0.5512392456910774-3.4704758326325656e-17j)],
    [(0.03097531989573752+4.369753479075964e-19j), (7.274415855206669e-18-7.577296184722582e-18j), (8.77874825598362e-18+1.1498303932241322e-17j)],
    [(1.3298517588384122e-18+4.7757948008075776e-18j), (-1.7348990233451377e-17+0.014582506563023472j), (0.016638040255373278-9.757999487908592e-18j)],
    [(0.002612527284185297-5.259618912171612e-18j), (-6.489166077236617e-18-5.072218942288424e-18j), (7.042084671121838e-18-2.5422084739555276e-17j)],
    [(6.576360835222272e-19-7.124885905210513e-18j), (-2.268253017495401e-18+0.0015131506062189663j), (0.001989616577455039-1.529296893913558e-17j)],
    [(0.00036766541493243985-1.755662175401059e-18j), (3.8634735005539937e-19-1.645078482593561e-17j), (1.2684883249751324e-17-5.2374896927717475e-18j)],
],complex)


class Strip:
    def __init__(self,model):
        N=128
        self.model=model;self.lat=.26;self.N=N
        self.k=np.arange(N//2+1)
        A,r,Av,rp,K=self.pr(self.lat)
        H=np.zeros((len(self.k),3),complex)
        H[:7]=SEED
        self.H=H
        def angle(H,d=0):return np.fft.irfft(H*(1j*self.k[:,None])**d,n=N,axis=0)*N
        Y=angle(H);Yp=angle(H,1);Ypp=angle(H,2)
        speed=np.linalg.norm(Yp,axis=-1);self.w=speed/r
        T=Yp/speed[:,None]
        Tq=(Ypp-dot(Ypp,T)[:,None]*T)/(speed*self.w)[:,None]
        mag=dot(Tq,Tq);disc=mag-rp*rp
        if min(disc)<=0:raise ArithmeticError(('non-real start',min(disc)))
        a=np.cross(T,Tq);sg=-1.
        B=(-rp*Tq+sg*np.sqrt(disc)[:,None]*a)/mag[:,None]
        n=np.cross(B,T);nn=dot(Tq,n)/r;mm=dot(self.der(B)/self.w[:,None],n)/r
        self.initial=np.column_stack((nn,mm,Y,B,T,n));ell=(K+mm*mm)/nn
        prin=np.abs((ell+nn)/2)+np.hypot((ell-nn)/2,mm)
    def der(self,f):
        h=np.fft.rfft(f,axis=0);k=self.k if f.ndim==1 else self.k[:,None]
        return np.fft.irfft(1j*k*h,n=self.N,axis=0)

    def pr(self,v):
        x=np.array([v]); A,r,Av,rv=[q[0] for q in self.model.newprofiles(x)]
        h=2e-7
        rv2=(self.model.newprofiles(x+h)[3][0]-self.model.newprofiles(x-h)[3][0])/(2*h)
        return A,r,Av,-rv/A,-(rv2/A**2-rv*Av/A**3)/r

    def rhs(self,v,z):
        A,r,Av,rp,K=self.pr(v)
        nn,mm=z[:,0],z[:,1]; X,B,T,n=[z[:,j:j+3] for j in (2,5,8,11)]
        ell=(K+mm*mm)/nn
        dq=lambda f:self.der(f)/self.w
        dn=dq(mm)/r+(rp/r)*(ell-nn);dm=dq(ell)/r-2*rp*mm/r
        return -A*np.column_stack((dn,dm,B,ell[:,None]*n,mm[:,None]*n,-ell[:,None]*B-mm[:,None]*T))

    def evolve(self,v,z,d):
        a=self.rhs(v,z);b=self.rhs(v+d/2,z+d*a/2);c=self.rhs(v+d/2,z+d*b/2);e=self.rhs(v+d,z+d*c)
        z=z+d*(a+2*b+2*c+e)/6
        if np.any(~np.isfinite(z)) or min(abs(z[:,0]))<.07:raise ArithmeticError('lost Cauchy regularity')
        return z

    def nodes(self,left,right):
        rows=[(self.lat,self.initial)]
        for sign,steps in ((-1,left),(1,right)):
            d=sign*.00025;z=self.initial.copy()
            for i in range(steps):
                v=self.lat+i*d;z=self.evolve(v,z,d)
                rows.append((v+d,z.copy()))
        rows.sort(key=lambda x:x[0]);coeff=[]
        for v,z in rows:
            A,r,Av,rp,K=self.pr(v);nn,mm=z[:,0],z[:,1]
            X,B,n=[z[:,j:j+3] for j in (2,5,11)]
            a=np.stack((X,-A*B,-Av*B+A**2*((K+mm*mm)/nn)[:,None]*n))
            coeff.append(np.fft.rfft(a,axis=1)/self.N)
        return np.array([v for v,z in rows]),np.array(coeff)

    def audit(self,knots,coeff,offset,angles):
        vals=np.linspace(knots[0],knots[-1],len(knots)*2+7)
        p=2*np.pi*(np.arange(angles)+offset)/angles;k=self.k
        P=np.exp(1j*k[:,None]*p[None,:])
        P[1:-1]*=2
        def evalp(c,o=0):return np.einsum('...kc,kp,k->...pc',c,P,(1j*k)**o,optimize=True).real
        c=BPoly.from_derivatives(knots,[[*s] for s in coeff]);w=np.linalg.norm(evalp(self.H,1),axis=-1)/self.pr(self.lat)[1]
        peak=0.;cur=0.;rad=0.
        A,r,Av,rv=self.model.newprofiles(vals)
        for j in range(0,len(vals),9):
            v=vals[j:j+9];a=A[j:j+9,None];b=r[j:j+9,None]*w
            Z=c(v);Zv=c(v,1);Zvv=c(v,2);X,T,U=evalp(Z),evalp(Zv),evalp(Z,1)
            XP=np.stack((X,T,U,evalp(Zvv),evalp(Zv,1),evalp(Z,2)));W=np.zeros((len(v),len(p),2,2));W[...,0,0]=1/a;W[...,1,1]=1/b
            ev,K,R=Frame.values(XP,W)
            peak=max(peak,float(np.max(abs(ev))));cur=max(cur,float(K.max()));rad=max(rad,float(R.max()))
        return dict(v=[float(knots[0]),float(knots[-1])],radial=len(vals),angular=angles,offset=offset,peak=peak,curvature=cur,radius=rad)


def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('inputs',type=Path);ap.add_argument('out',type=Path)
    ap.add_argument('--left',type=int,default=12);ap.add_argument('--right',type=int,default=12)
    a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    if not (0<a.left<300 and 0<a.right<300):raise ValueError('unsupported step count')
    p=Strip(Collar(a.inputs))
    knots,c=p.nodes(a.left,a.right)
    np.savez_compressed(a.out/'strip.npz',knots=knots,jet_coefficients=c,initial_fourier=p.H,
                        seed_v=p.lat,target=TARGET,core=CORE)
    for offset,angles in ((0.,487),(.267,512)):
        print(json.dumps(p.audit(knots,c,offset,angles)),flush=True)


if __name__=='__main__':main()
