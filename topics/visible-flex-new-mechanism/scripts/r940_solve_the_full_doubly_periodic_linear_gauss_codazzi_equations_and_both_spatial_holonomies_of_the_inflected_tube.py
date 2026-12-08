"""Doubly periodic Gauss--Codazzi linearization on the actual certified tube.
All transverse low modes removed by true circular SE(3) closure. Longitudinal
closure is imposed by an explicit nullspace; independently re-differentiate XYZ."""
import json
import numpy as np
from scipy.linalg import eigh,null_space
from r940_close_soft_nonround_normal_sections_with_exact_equal_material_perimeters_on_scaled_inflected_spines import spine
from r940_integrate_a_closed_inflected_asymptotic_spine_with_a_common_transverse_curvature_jet_and_true_periodic_physical_collars import derivative
from r940_price_two_complete_torus_families_around_the_closed_inflected_asymptotic_line_with_soft_periodic_transverse_curvature import geom
rho=1.76


def fundamental(nt):
    t,X,u,T,e,N,k,tau=spine(nt,.8,.15,.18)
    lam=rho*tau; den=1+lam**2;w=np.sqrt(den)
    E=(e+lam[:,None]*T)/w[:,None];J=np.cross(E,N);Et=derivative(E);Nt=derivative(N)
    dot=lambda A,B:np.einsum('ij,ij->i',A,B)
    alpha=rho*dot(Et,N);speed=u*w
    hc=-rho*dot(Nt,J);hs=rho*dot(Et,J)
    # dS(T,T), dS(T,e) in the fixed material Darboux frame at x=0.
    NA=2*lam**2/den;NB=2*lam/den
    MA=lam*(1-lam**2)/den;MB=(1-lam**2)/den
    Wa=(MA[:,None]*T-NA[:,None]*e)*u[:,None]
    Wb=(MB[:,None]*T-NB[:,None]*e)*u[:,None]
    arm=X[0]-X
    wrench=np.stack([np.column_stack((Z,np.cross(Z,arm)/6)) for Z in (Wa,Wb)])
    return t,X,T,e,N,E,J,alpha,speed,hc,hs,Wa,Wb,wrench


def equations(base,M,Nmax,extra=8):
    t,X,T,e,N,E,J,alpha,w,hc,hs,Wa,Wb,wrench=base
    nu=len(t); jj=np.arange(-M,M+1);oo=np.arange(-M-extra,M+extra+1)
    k=len(jj); ko=len(oo); bands=Nmax-1; bands_out=Nmax
    def conv(h):
        v=np.fft.fft(h)/nu
        return v[(oo[:,None]-jj[None,:])%nu]
    deriv=1j*rho*jj[None,:]*(oo[:,None]==jj[None,:])
    Al=conv(alpha);W=conv(w);Hp=conv((hc-1j*hs)/2);Hm=conv((hc+1j*hs)/2)
    L=np.zeros((2*bands_out*ko,2*bands*k),complex)
    def add(i,n,j,b,D):
        if b<2 or b>Nmax:return
        row=(i*bands_out+n-2)*ko; col=(j*bands+b-2)*k
        L[row:row+ko,col:col+k]+=D
    for n in range(2,Nmax+2):
        for field in (0,1):add(field,n,field,n,deriv-1j*n*Al)
        add(0,n,1,n,-1j*n*W)
        for f,b,F in ((n+1,n-1,Hp),(n-1,n+1,Hm)):
            add(0,n,1,b,-1j*f*F);add(1,n,0,b,1j*f*F)
    C=[]
    for F in range(2):
        c=2*np.pi*np.fft.fft(wrench[F],axis=0)[(-jj)%nu].T/nu
        C.append(np.tile(c,(1,bands)))
    c=np.concatenate(C,axis=1)
    return L,np.column_stack((c.real,-c.imag)),jj


def circle_primitive(q,axis):
    n=q.shape[axis];f=np.fft.fftfreq(n)*n;f[0]=1
    sh=[1]*q.ndim;sh[axis]=n
    hat=np.fft.fft(q,axis=axis)/(1j*f).reshape(sh)
    ind=[slice(None)]*q.ndim;ind[axis]=0;hat[tuple(ind)]=0
    out=np.fft.ifft(hat,axis=axis).real;return out-np.take(out,[0],axis=axis)


def recover(c,base,M,Nmax,nx):
    t,X,T,e,N,E,J,al,w,hc,hs,Wa,Wb,ww=base; nt=len(t)
    x=2*np.pi*np.arange(nx)/nx;freq=np.arange(-M,M+1)
    q=np.zeros((2,nt,nx));mx=np.arange(2,Nmax+1)
    for j,data in enumerate(c.reshape(2,len(mx),-1)):
        q[j]=(np.exp(1j*t[:,None]*freq)@data.T@np.exp(1j*mx[:,None]*x)).real
    A,B=q
    omega=A[:,0,None]*Wa+B[:,0,None]*Wb
    angle=circle_primitive(omega,0)
    VQ=np.cross(angle,derivative(X))
    dP=circle_primitive(VQ,0)
    U=E[:,None]*np.cos(x)[None,:,None]+N[:,None]*np.sin(x)[None,:,None]
    Z=X[:,None]+rho*(np.sin(x)[None,:,None]*E[:,None]+(1-np.cos(x))[None,:,None]*N[:,None])
    W=angle[:,None]+circle_primitive(rho*(-B[:,:,None]*U+A[:,:,None]*J[:,None]),1)
    dX=dP[:,None]+circle_primitive(rho*np.cross(W,U),1)
    Dt=lambda Y:derivative(Y)
    Du=lambda Y:derivative(Y.swapaxes(0,1)).swapaxes(0,1)
    Gs=np.stack([Dt(Z),Du(Z)],axis=2);dGs=np.stack([Dt(dX),Du(dX)],axis=2)
    g=np.einsum('...ki,...ji->...kj',Gs,Gs)
    dg=np.einsum('...ki,...ji->...kj',dGs,Gs);dg+=dg.swapaxes(-1,-2).copy()
    inv=np.linalg.inv(np.linalg.cholesky(g)); ev=np.linalg.eigvalsh(inv@dg@inv.swapaxes(-1,-2))
    XX=Z.reshape(-1,3);YY=dX.reshape(-1,3);XX=XX-XX.mean(axis=0);YY=YY-YY.mean(axis=0)
    RR=np.stack([np.cross(u,XX).ravel() for u in np.eye(3)],axis=1)
    YY=YY.ravel()-RR@np.linalg.lstsq(RR,YY.ravel(),rcond=None)[0]
    rms=float(np.sqrt(np.mean(np.sum(YY.reshape(-1,3)**2,axis=1))))
    ca=np.cos(x);sa=np.sin(x);H=hc[:,None]*ca+hs[:,None]*sa;Hx=-hc[:,None]*sa+hs[:,None]*ca
    EA=rho*Dt(A)-al[:,None]*Du(A)-(w[:,None]+H)*Du(B)-2*Hx*B
    EB=rho*Dt(B)-al[:,None]*Du(B)+H*Du(A)+2*Hx*A
    return dict(spatial_rms=rms,max_strain=float(abs(ev).max()),strain_per_rms=float(abs(ev).max()/max(rms,1e-16)),
        full_gc_rms=float(np.sqrt(np.mean(EA**2+EB**2))),
        full_gc_max=float(np.maximum(abs(EA),abs(EB)).max()),closure=float(np.linalg.norm(omega.mean(axis=0))*2*np.pi+
        np.linalg.norm(VQ.mean(axis=0))*2*np.pi)),(Z,dX,A,B)


def main():
    base=fundamental(1024);held=fundamental(384);res=[];saved={}
    for M,Nmax in ((7,5),(13,8),(21,12)):
        L,C,jj=equations(base,M,Nmax)
        K=null_space(C,rcond=2e-12)
        H=L.conj().T@L
        Hr=np.block([[H.real,-H.imag],[H.imag,H.real]])
        A=K.T@Hr@K
        vals,vec=eigh((A+A.T)/2,subset_by_index=[0,3],driver='evr')
        out=[]
        for z,v in zip(vals,vec.T):
            c=K@v;cl=float(abs(C@c).max())
            c=c[:len(c)//2]+1j*c[len(c)//2:]
            price,xyz=recover(c,held,M,Nmax,96)
            out.append(dict(sigma=float(np.linalg.norm(L@c)),raw_eigenvalue=float(z),linear_return=cl,**price))
            if len(out)==1:
                for val,name in zip(xyz,('initial','velocity','transverse_curvature','mixed_curvature')):
                    saved[f'{M}_{Nmax}_{name}']=val
                saved[f'{M}_{Nmax}_coefficient']=c
        res.append(dict(M=M,N=Nmax,records=out,return_rank=int(C.shape[1]-K.shape[1])))
    np.savez_compressed('whole-certified-initial-torus-gc-both-period-first-fields.npz',**saved)
    with open('whole-true-torus-gauss-codazzi-linear-spectrum.json','w') as f:json.dump(res,f)
    print('RESULT '+json.dumps(res,separators=(',',':')))


if __name__=='__main__':main()
