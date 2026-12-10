"""Independent angularly integrated position of a reflected saddle with a true circular sweep. Reuse saved shape and frame fields and differentiate the same projected evolution."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from scipy.special import betainc
def der(x):
    n=len(x);fr=np.arange(n//2+1)*1j;fr[-1]=0;y=np.fft.rfft(x,axis=0)
    return np.fft.irfft(y*fr.reshape((-1,)+(1,)*(x.ndim-1)),n=n,axis=0)
def proj(x,b):
    n=len(x);v=np.fft.rfft(x,axis=0);v[int(n*b)+1:]=0;return np.fft.irfft(v,n=n,axis=0)
def integral(d,mean):
    n=len(d);y=np.fft.rfft(d,axis=0);y[0]=mean*n;y[-1]=0;y[1:-1]/=1j*np.arange(1,len(y)-1)[:,None]
    return np.fft.irfft(y,n=n,axis=0)
def evaluate(y,n,offset):
    newlen=n;old=len(y);a=np.fft.rfft(y,axis=0);a[-1]=0
    w=np.exp(1j*np.arange(len(a))*offset*2*np.pi/n)
    return np.fft.irfft(a*w.reshape((-1,)+(1,)*(y.ndim-1)),n=newlen,axis=0)*(newlen/old)
def rho_at(t,d):
    x=np.arcsin(np.clip(abs(np.cos(t)),0,1));u=np.clip((x-.205)/.04,0,1)
    return .315+d*(1+(betainc(55,5,np.sin(t)**2)-1)*u**4*(35-84*u+70*u*u-20*u**3))
def frame_position(D,frac,rho):
    Y=D['world'];J,Jp=D['J'];K=float(D['K']);k,m=Y[:,0],Y[:,1];n=(K+m*m)/k
    X,T,V,N=Y[:,2:5],Y[:,5:8],Y[:,8:11],Y[:,11:14]
    ze=lambda x:x[:,None];rho=ze(rho)
    Tz=proj(-ze(m)*N,frac);Nz=proj(ze(m)*T+ze(n)*V,frac);Vz=proj(-ze(n)*N,frac)
    mz=proj(der(n)/(J*rho[:,0])-2*Jp/J*m,frac);Tzz=proj(-ze(mz)*N-ze(m)*Nz,frac)
    H=rho*J*T;Hz=rho*(Jp*T+J*Tz);Hzz=rho*(-K*J*T+2*Jp*Tz+J*Tzz)
    def position(d,v):return integral(d,np.mean(v,axis=0))
    F=position(H,X);Z=position(Hz,V);A=position(Hzz,Vz)
    return np.asarray([F,der(F),Z,der(H),der(Z),A]),[np.linalg.norm(h.mean(axis=0)) for h in (H,Hz,Hzz)]
def diagnostics(X,J,rho,atol=.294):
    F,U,V,UU,UV,VV=X;W=np.cross(U,V);wl=np.linalg.norm(W,axis=1);N=W/wl[:,None];dot=lambda a,b:np.einsum('ij,ij->i',a,b)
    a=dot(V,V);b=dot(V,U);c=dot(U,U);D=a*c-b*b;k=-dot(N,VV);m=-dot(N,UV);n=-dot(N,UU)
    K=(k*n-m*m)/D;tr=(k*c+n*a-2*m*b)/D;focal=atol*(abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*K)))/2
    aa=a-1;cc=c/(rho*J)**2-1;bb=b/(rho*J);sp=(abs(aa+cc)+np.hypot(aa-cc,2*bb))/2
    return dict(rho=atol,relative_gram=float(sp.max()),r_kappa=float(focal.max()),curvature=[K.min(),K.max()],support=float(dot(F,N).min()),point_radius=float(np.linalg.norm(F,axis=1).max()),worst_gram=int(np.argmax(sp))/len(F),worst_focal=int(np.argmax(focal))/len(F))
def measure(cfg,src,out):
    files={hashlib.sha256(f.read_bytes()).hexdigest():f for f in Path(src).rglob('*.npz')};allrows=[];prev={};members=[]
    for n in cfg['angles']:
        for z,sha in sorted(cfg['members'][str(n)]):
            P=np.load(files[sha]);assert len(P['world'])==n;d=P['profile'][5];t=np.arange(n)*2*np.pi/n;rho=rho_at(t,d)
            X,means=frame_position(P,cfg['fraction'],rho);J=P['J'][0];K=float(P['K']);M=4*n
            Xg=np.array([evaluate(h,M,.347) for h in X]);t2=(np.arange(M)+.347)*2*np.pi/M
            report=dict(n=n,z=z,K=K,source=sha,gram_geometry=diagnostics(Xg,J,rho_at(t2,d)),removed_means=means,distance_from_previous_position=np.linalg.norm(X-P['six'],axis=2).max(axis=1).tolist())
            key=round(z,8)
            if key in prev:report['independent_six_jet_difference']=np.linalg.norm(X[:,::n//prev[key].shape[1]]-prev[key],axis=2).max(axis=1).tolist()
            prev[key]=X
            if n==max(cfg['angles']):
                name=out/f"angular-primitive-genuine-swept-beta-front-{n}-{z:.10f}.npz"
                np.savez_compressed(name,**{k:P[k] for k in ('world','J','depth','K','profile','waist')},six=X)
                report['member']=hashlib.sha256(name.read_bytes()).hexdigest();members.append([name.name,report['member']])
            allrows.append(report);print(json.dumps(report),flush=True)
    (out/'complete-angular-primitive-genuine-swept-beta-position.json').write_text(json.dumps(dict(records=allrows,members=members),allow_nan=False))
if __name__=='__main__':
    c=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True);measure(c,sys.argv[2],out)
