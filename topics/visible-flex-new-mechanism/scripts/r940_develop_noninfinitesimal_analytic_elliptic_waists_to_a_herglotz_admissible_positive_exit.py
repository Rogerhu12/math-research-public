"""Develop a new closed analytic waist across a finite saddle and a positive terminal ring. Audit actual position jets and finite-shift Herglotz signs."""
import json,sys,hashlib
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import ellipeinc,ellipe
def dot(a,b):return (a*b).sum(axis=-1)
def normalize(a):return a/np.linalg.norm(a,axis=-1,keepdims=True)
def start(N):
    theta=np.arange(N)*2*np.pi/N;co=np.cos(theta);si=np.sin(theta);a=.29*3.65;b=.29*.6;c=.29*1.04
    v=np.hypot(a*si,b*co);sp=v+c*a*b/(v*v);curv=a*b/(v**3+c*a*b)
    T=np.stack([-a*si/v,b*co/v,np.zeros(N)],axis=1);N0=np.stack([b*co/v,a*si/v,np.zeros(N)],axis=1);V=np.zeros_like(T);V[:,2]=1.
    X=np.stack([a*co,b*si,np.zeros(N)],axis=1)+c*N0
    m=1-(b/a)**2
    elliptic=a*(ellipeinc(theta+np.pi/2,m)-ellipe(m))
    phi=np.unwrap(np.arctan2(a*si,b*co));arcl=elliptic+c*phi
    P=4*a*ellipe(m)+2*np.pi*c
    return X,T,V,N0,curv,sp,arcl,P
def dth(x):
    n=x.shape[0];freq=np.fft.rfftfreq(n,1/n);freq[-1]=0.;z=np.fft.rfft(x,axis=0)
    return np.fft.irfft(z*(1j*freq.reshape((-1,)+(1,)*(z.ndim-1))),n=n,axis=0)
def calc(N,eps,mag,L):
    X,T,V,N0,k,sp,ss,P=start(N);u=np.arange(N)*P/N
    Y=np.concatenate((k[:,None],np.zeros((N,1)),X,T,V,N0),axis=1);j=np.array([1.,0.])
    def rhs(z,y,s):
        K=mag*((z/eps)**2-1);kk=y[:,0];mm=y[:,1];nn=(K+mm*mm)/kk;J,Jp=s
        T=y[:,5:8];V=y[:,8:11];N0=y[:,11:14];beta=Jp/J
        D=dth(np.stack((mm,nn),axis=1))/(J*sp[:,None])
        return np.concatenate(((D[:,0]+beta*(nn-kk))[:,None],(D[:,1]-2*beta*mm)[:,None],V,-mm[:,None]*N0,-nn[:,None]*N0,mm[:,None]*T+nn[:,None]*V),axis=1),np.array([Jp,-K*J])
    def audit(z,y,s,terminal=False):
        C,Cp=s;K=mag*((z/eps)**2-1);F=y[:,2:5];tv=y[:,5:8];v=y[:,8:11];nf=y[:,11:14]
        Fu=dth(F);Fuu=dth(Fu);Fuz=dth(v);rat=np.linalg.norm(Fu,axis=1)/(C*sp);Ttrue=normalize(Fu);Ntrue=normalize(np.cross(Fu,v));Vtrue=np.cross(Ntrue,Ttrue)
        k,mm=y[:,0],y[:,1];nn=(K+mm**2)/k;Fzz=-nn[:,None]*nf;E=dot(v,v);G=dot(Fu,Fu);H=dot(v,Fu);det=E*G-H*H
        IIzz=-dot(Ntrue,Fzz);IIuu=-dot(Ntrue,Fuu);IIuz=-dot(Ntrue,Fuz)
        tr=(G*IIzz+E*IIuu-2*H*IIuz)/det;realK=(IIzz*IIuu-IIuz**2)/det
        sqrt=np.sqrt(np.maximum(0,tr*tr-4*realK));foc=.286*.5*(abs(tr)+sqrt)
        r=dict(z=float(z),targetK=float(K),J=float(C),Jp=float(Cp),gram=float(max(abs(E-1).max(),abs(rat*rat-1).max(),abs(H/(C*sp)).max())),focal=float(foc.max()),actual_K=[float(realK.min()),float(realK.max())],frame_error=float(np.linalg.norm(Fu/(C*sp[:,None])-tv,axis=1).max()),support=float(np.min(dot(F,Ntrue))-.286))
        if terminal:
            Q=F-.31*Ntrue;M=min(N,512);ids=np.arange(M)*N//M
            dg=dot(Q[ids],Ntrue[ids])[:,None]-Ntrue[ids]@Q[ids].T
            jump=np.arange(M);den=4*np.sin(np.pi*(jump[:,None]-jump[None,:])/M)**2;pick=den>1e-15
            r['circle_exposure_normalized']=float((dg[pick]/den[pick]).min())
            r['center_ball_upper']=float(np.linalg.norm(Q,axis=1).max()+.31)
            r['zlim']=[float(F[:,2].min()),float(F[:,2].max())]
            # Actual boundary normal derivative is taken from the single physical position and second jets.
            kk=IIuu/G;mo=-(IIuz-H*IIuu/G)/np.sqrt(det)
            Vout=-Vtrue
            def eq(qq):return CubicSpline(np.r_[ss,P],np.concatenate((qq,qq[:1])),bc_type='periodic')(u)
            k0,m0=eq(kk),eq(mo);X0=eq(F);v0=eq(Vout);T0=eq(Ttrue)
            rows=[]
            for kphase in range(1,25):
                shift=int(round(kphase*N/48));kd=k0-np.roll(k0,-shift);md=m0-np.roll(m0,-shift)
                A=kd[:,None]*v0-md[:,None]*T0;B=float(np.mean(dot(X0,A))*P*C);Vsum=A.mean(axis=0)*P*C
                vals=B-X0@Vsum;rows.append([shift/N,float(vals.min()),float(vals.max())])
            r['min_sample_herglotz']=float(np.min(np.array(rows)[:,1]));r['quarter_herglotz']=rows[11]
        return r
    nstep=max(96,int(np.ceil(eps*L*N*1.25)));step=eps*L/nstep;z=0.;honest=True;reason='arrived';hist=[]
    for i in range(nstep):
        a,b=rhs(z,Y,j);c,d=rhs(z+step/2,Y+step*a/2,j+step*b/2);e,f=rhs(z+step/2,Y+step*c/2,j+step*d/2);g,h=rhs(z+step,Y+step*e,j+step*f)
        Y+=step*(a+2*c+2*e+g)/6;j+=step*(b+2*d+2*f+h)/6;z=(i+1)*step
        if not np.all(np.isfinite(Y)) or np.min(Y[:,0])<.015 or np.max(abs(Y[:,:2]))>20:
            honest=False;reason='shape evolution lost positive angular entry';break
        if (i+1)%max(1,nstep//8)==0:hist.append(audit(z,Y,j))
    last=audit(z,Y,j,terminal=honest) if np.all(np.isfinite(Y)) else {}
    return dict(N=N,eps=eps,mag=mag,L=L,steps=i+1,complete=honest,reason=reason,history=hist,last=last),Y,j
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True);rows=[];saved=[]
    for le,m,L in cfg['inputs']:
        for N in cfg['angles']:
            r,y,j=calc(N,le,m,L);rows.append(r)
            if r['complete']:
                name=f'actual-analytic-elliptic-exit-{le}-{m}-{L}-{N}.npz';np.savez_compressed(out/name,world=y,j=j,input=np.array([le,m,L,N]));saved.append([name,hashlib.sha256((out/name).read_bytes()).hexdigest()])
            print(json.dumps({k:v for k,v in r.items() if k!='history'}),flush=True)
    (out/'actual-elliptic-exits.json').write_text(json.dumps(dict(rows=rows,members=saved)))
if __name__=='__main__':main()
