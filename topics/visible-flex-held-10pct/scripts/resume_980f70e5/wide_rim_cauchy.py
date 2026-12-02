"""Advance the actual finite keep rim's fundamental forms and spatial frame in its own material angle."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from affine_macro_cartan import field_data
from affine_macro_model import SUPPORT
from annulus_lobatto import fl
from cartesian_band_domain import sha,read
from readback_closed_step import coeff_field

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('cap','field','geometry','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--inner',type=float,default=.25);p.add_argument('--modes',type=int,default=48)
    p.add_argument('--lab',type=int,default=88)
    p.add_argument('--angles',type=int,default=512);p.add_argument('--radial-sub',type=int,default=2)
    a=p.parse_args()
    meta=read(a.cap.with_suffix('.json'));f,_,ctrl,_,_,_,_=field_data(a.field,a.geometry)
    assert meta['arrays']==sha(a.cap) and meta['field']==sha(a.field) and meta['geometry']==sha(a.geometry) and meta['fixed_metric']==f['geometry'].item()
    with np.load(a.cap) as z:odd=z['odd'];even=z['even'];r=z['knots'];J=z['terminal_shoulder']/float(z['rs'])**np.arange(3)[:,None]
    def pad(jets):
        n=len(odd);m=a.lab
        assert m>=n
        wide=np.zeros((len(jets),3*m+1));wide[:,:n]=jets[:,:n];wide[:,m:m+n]=jets[:,n:2*n]
        wide[:,2*m:2*m+n+1]=jets[:,2*n:];return wide
    exact_jet=pad(J);outodd=np.arange(1,2*a.lab,2);outeven=np.arange(2,2*a.lab+1,2)
    R=r[-1];k0=np.searchsorted(r,a.inner);rgrid=r[k0:]
    rgrid=np.r_[((rgrid[:-1,None]+np.diff(rgrid)[:,None]*np.arange(a.radial_sub)/a.radial_sub).ravel()),R][::-1]
    M,N=a.modes,a.angles;assert N>=max(2*outeven[-1]+1,3*even[-1],6*M) and N%4==0
    th=np.arange(N)*2*np.pi/N
    at=lambda b,q:coeff_field(J[b,:,None],th,odd,even,False,q)[:,0]
    x0=at(0,0);v0=at(1,0);t0=at(0,1)
    normalize=lambda x:x/np.linalg.norm(x,axis=1)[:,None]
    e2=normalize(t0);nu=normalize(np.cross(v0,e2));e1=np.cross(e2,nu)
    dot=lambda x,y:np.sum(x*y,axis=1)
    n0=dot(at(0,2),nu)/R;m0=dot(at(1,1),nu)
    assert np.max(n0)<-.005
    # The global physical normalization uses the actual original radial macro background.
    windows=[(typ,float(l),float(u),float(c)) for c,(typ,l,u) in zip(f['coefficients'],SUPPORT)]
    def bg(rr):
        a2=(rr/R)**2;wb=float(fl.K)*rr*(1-2*a2/3+a2*a2/5);wpb=float(fl.K)*(1-a2)**2;w,wp=wb,wpb
        for typ,l,u,c in windows:
            if l<rr<u:
                t=(rr-l)/(u-l);b=64*t**3*(1-t)**3;d=192*t**2*(1-t)**2*(1-2*t)/(u-l)
                if typ=='relative':w-=c*wb*b;wp-=c*(wpb*b+wb*d)
                else:w+=c*b;wp+=c*d
        E=1+w*w;return E,rr*w*wp/E
    ids=np.arange(0,2*M+1,2)
    def project(x):return np.fft.rfft(x)[ids]/N
    def unpack(c,order=0):
        out=np.zeros(N//2+1,dtype=complex);out[ids]=c*(1j*ids)**order
        return np.fft.irfft(out,n=N)*N
    def join(l,v,e,j,n,d):return np.r_[l.real,l.imag,v.real,v.imag,e.ravel(),j.ravel(),n.ravel(),d.ravel()]
    def arrays(Y):
        c=Y[:4*(M+1)].reshape(4,M+1)
        return c[0]+1j*c[1],c[2]+1j*c[3],*Y[4*(M+1):].reshape(4,N,3)
    def rhs(u,Y):
        L,P,e,t,nu,dx=arrays(Y);ell,v,ep,vp=unpack(L),unpack(P),unpack(L,1),unpack(P,1)
        rr=R*np.exp(u);E,q=bg(rr);n=-np.exp(ell);m=n*v
        force=q/n**2;rate=(v*v+force)/E
        dl=project(v*ep+vp+rate);dp=project(v*vp-force*ep+(q-1)*v-v*rate)
        aa=(m*m+q)/(n*np.sqrt(E))
        return join(dl,dp,aa[:,None]*nu,m[:,None]*nu,-aa[:,None]*e-m[:,None]*t,rr*np.sqrt(E)*e)
    state=join(project(np.log(-n0)),project(m0/n0),e1,e2,nu,0*x0)
    # Stop at each true window edge. All stored radii are material Cartesian radial nodes.
    names=[];allr=[];jets=[];qc=[]
    cuts=sorted({float(rgrid[-1]),float(R),*(l for _,l,u,_ in windows if rgrid[-1]<l<R),*(u for _,l,u,_ in windows if rgrid[-1]<u<R)},reverse=True)
    def coeff(x):
        c=np.fft.rfft(x,axis=0)/N
        return np.r_[2*c[outodd,0].real,-2*c[outodd,1].imag,c[0,2].real,2*c[outeven,2].real]
    for high,low in zip(cuts,cuts[1:]):
        rr=np.array(sorted({high,low,*(q for q in rgrid if low<q<high)},reverse=True));xx=np.log(rr/R)
        sol=solve_ivp(rhs,[xx[0],xx[-1]],state,t_eval=xx,method='DOP853',rtol=3e-13,atol=1.5e-15,max_step=.0025)
        if not sol.success:print('partial',low,sol.message,flush=True)
        for i in range(sol.y.shape[1]):
            if len(allr) and rr[i]==allr[-1]:continue
            L,P,e,t,nu,dx=arrays(sol.y[:,i]);nn=-np.exp(unpack(L));mm=nn*unpack(P);E,q=bg(rr[i])
            X=exact_jet[0]+coeff(dx);Vr=np.sqrt(E)*e;Xr=exact_jet[1]+coeff(Vr-v0);Xrr=q/rr[i]*Vr+((mm**2+q)/(rr[i]*nn))[:,None]*nu
            jets.append([X,Xr,coeff(Xrr)]);allr.append(rr[i])
            dth=np.fft.irfft((1j*np.arange(N//2+1))[:,None]*np.fft.rfft(dx,axis=0),n=N,axis=0)
            err=np.max(np.linalg.norm(t0+dth-rr[i]*t,axis=1))/rr[i]
            qc.append([np.min(nn),np.max(nn),np.max(np.abs(mm)),err,np.max(abs(P[-4:]))])
        print('segment',M,high,allr[-1],qc[-1],sol.nfev,flush=True)
        if not sol.success:break
        state=sol.y[:,-1]
    file=a.out.with_suffix('.npz')
    np.savez_compressed(file,knots=np.array(allr)[::-1],jets=np.array(jets)[::-1].transpose((1,2,0)),qc=np.array(qc)[::-1],odd=outodd,even=outeven,modes=M,angles=N,cap=meta['arrays'])
    rec=dict(source=sha(Path(__file__)),arrays=sha(file),rim=meta['arrays'],fixed_metric=meta['fixed_metric'],field=meta['field'],geometry=meta['geometry'],radial_domain=[allr[-1],R],modes=M,angles=N,dimension=4*(M+1)+12*N,max_angular_frame_mismatch=max(v[-2] for v in qc),initial_finite_rim_error=max(abs(jets[0][1]-exact_jet[1])),initial_second_mismatch=max(abs(jets[0][2]-exact_jet[2])))
    a.out.write_text(json.dumps(rec,indent=2)+'\n')
if __name__=='__main__':main()
