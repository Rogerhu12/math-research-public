"""Construct a genuinely periodic physical rim and its exact Frenet normal at prescribed constant geodesic curvature."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline

def dot(x,y):return np.sum(x*y,axis=1)
def norm(x):return np.linalg.norm(x,axis=1)
def field(curve,u,c,r):
    X,T0,D2,D3=(curve(u,i) for i in range(4));v=norm(T0);T=T0/v[:,None];ds=dot(T,D2)
    A=D2-ds[:,None]*T;Ta=A/v[:,None];a=norm(A);NF=A/a[:,None];bf=np.cross(T,NF)
    Ap=D3-(dot(D3,T)+dot(D2,Ta))[:,None]*T-ds[:,None]*Ta;ap=dot(NF,Ap)
    Nf1=(Ap-ap[:,None]*NF)/a[:,None];bf1=np.cross(Ta,NF)+np.cross(T,Nf1)
    ke=a/v**2;ke1=ap/v**2-2*ke*ds/v
    b=c/ke
    if abs(b).max()>=1:raise ValueError('incompatible geodesic curvature')
    aa=-np.sqrt(1-b*b);b1=-b*ke1/ke;a1=-b*b1/aa
    N=aa[:,None]*NF+b[:,None]*bf;N1=aa[:,None]*Nf1+a1[:,None]*NF+b[:,None]*bf1+b1[:,None]*bf;V=np.cross(N,T)
    Y=X-r*N;Y1=T0-r*N1
    return dict(X=X,T=T,V=V,N=N,N1=N1,Y=Y,v=v,k=-aa*ke,kg=dot(D2,V)/v**2,
        tangent=dot(Y1,N1)/v**2,rate=(N[:,0]*N1[:,1]-N[:,1]*N1[:,0])/v)

def periodic(original,n,width):
    base=original(2*np.pi*np.arange(n)/n);f=np.fft.rfft(base,axis=0);m=np.arange(len(f))
    # Exact output object uses binary control points and dyadic knots on the unit circle.
    # Rotate controls so the central cardinal knot of control i is (i-4)/n.
    data=np.fft.irfft(f*np.exp(-.5*(width*m)**2)[:,None],n=n,axis=0)
    base=np.roll(data,4,axis=0);control=np.vstack((base,base[:9]));t=np.arange(-9,n+10)/n
    return BSpline(t,control,9,extrapolate='periodic')

def far(f):
    Y=f['Y'];N=f['N'];n=len(Y);nz=(-1e20,0,0);minimum=1e9;seen=0
    for k in range(0,n,48):
        ii=np.arange(k,min(k+48,n));P=(Y[None,:,:]-Y[ii,None,:])*N[ii,None,:];D=P.sum(axis=2)
        dist=np.minimum((ii[:,None]-np.arange(n))%n,(np.arange(n)-ii[:,None])%n)
        D=np.where(dist>=9,D,-1e40);j=np.unravel_index(D.argmax(),D.shape)
        if D[j]>nz[0]:nz=(float(D[j]),int(ii[j[0]]),int(j[1]))
    return nz

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    fn=next(root.rglob('true-horizontal-maximum-test-binary-spline-input.npz'));assert hashlib.sha256(fn.read_bytes()).hexdigest()==cfg['input']
    raw=np.load(fn);orig=BSpline(raw['knots'],raw['position_controls'],9,extrapolate='periodic');r=cfg['rolling']
    oldn=BSpline(raw['knots'],raw['raw_normal_controls'],9,extrapolate='periodic');u=(np.arange(cfg['n'])+.367)/cfg['n']
    xo=orig(2*np.pi*u);tt=orig(2*np.pi*u,1);tt/=norm(tt)[:,None];old=oldn(2*np.pi*u);old-=dot(old,tt)[:,None]*tt;old/=norm(old)[:,None]
    results=[];best=None
    for nx in cfg['knots']:
        for wd in cfg['width']:
            curve=periodic(orig,nx,wd)
            for c in cfg['curv']:
                try:f=field(curve,u,c,r)
                except ValueError:continue
                ng=float(f['N'][:,2].max());tan=float(f['tangent'].min());az=float(f['rate'].min());diff=float(norm(f['X']-xo).max());dn=float(norm(f['N']-old).max())
                rec=dict(n=nx,width=wd,c=c,max_z_normal=ng,k_min=float(f['k'].min()),rolling_local_min=tan,az_min=az,delta_X=diff,delta_N=dn,
                    sampled_constant_identity=float(abs(f['kg']-c).max()),length=float(f['v'].mean()),radius_upper=float(norm(f['Y']).max()+r))
                feasible=ng<-.018 and tan>.04 and az>.04 and rec['radius_upper']<1.419
                if feasible:
                    rr=field(curve,(np.arange(768)+.231)/768,c,r);worst=far(rr)
                    rec['far_witness']=worst;feasible=worst[0]<-5e-6
                if feasible:
                    score=diff+.03*dn+.001/(.01+tan)+.0001/(.01+az)
                    if best is None or score<best[0]:best=(score,rec,curve)
                results.append(rec)
    (out/'all-constant-orbit-curvature-candidates.json').write_text(json.dumps(results,separators=(',',':')))
    if not best:
        print(json.dumps(dict(accepted=False,trials=len(results),near=sorted(results,key=lambda v:-min(-v['max_z_normal'],v['rolling_local_min'],v['az_min']))[:3])),flush=True);return
    _,rec,curve=best;u0=np.arange(8192)/8192;whole=field(curve,u0,rec['c'],r)
    output=out/'exact-rational-knot-chiral-rim-with-the-frenet-orbit-normal.npz'
    np.savez_compressed(output,knots=curve.t,position_controls=curve.c,degree=curve.k,c=rec['c'],r=r,seed=cfg['input'],angular_period=1.)
    short=dict(accepted=True,trials=len(results),parameters=rec,rim_sha=hashlib.sha256(output.read_bytes()).hexdigest(),
        grid8192_far=far(whole),arc_period=float(whole['v'].mean()),J=float(whole['v'].mean()/(2*np.pi)))
    print(json.dumps(short),flush=True);(out/'selected-new-constant-curvature-rim.json').write_text(json.dumps(short))
if __name__=='__main__':main()
