"""Resolve the new area-law shoulder on the actual nineteenth waist using concentrated reciprocal angles and independent fixed-material variations."""
import ast,hashlib,json,math,sys
from pathlib import Path
import numpy as np
from scipy.fft import rfft,irfft
from scipy.interpolate import PchipInterpolator,CubicSpline
from scipy.special import hyp2f1



def pinned(parts,file,env):
    text=Path(__file__).with_name(file).read_text()
    nodes=[n for n in ast.parse(text).body if getattr(n,'name',None) in parts]
    if set(n.name for n in nodes)!=set(parts):raise ValueError('missing pinned definitions')
    exec(compile(ast.Module(body=nodes,type_ignores=[]),file,'exec'),env)
    return tuple(env[p] for p in parts)


def norm(a):
    return float(np.linalg.norm(a,axis=-1).max())


def evolve(curve,config,n,out):
    interpolate,angle_map=pinned(('interpolate','angle_map'),'old_reciprocal.py',dict(np=np,ANGLE_RATIO=.065))
    R=curve.period/(2*np.pi);lam=.12
    size=config['material_angles']
    u=np.arange(size)*2*np.pi/size
    s=R*u
    X0,E0,Gss=curve(s)
    k0=np.linalg.norm(Gss,axis=1);N0=Gss/k0[:,None]
    V0=np.zeros_like(X0);V0[:,1]=1
    X0=X0+config['height']*V0
    def angles(N):
        return np.unwrap(np.arctan2(-N[:,2],-N[:,0]))
    mat=angles(N0)
    if abs(mat[0])>1.e-8 or mat[-1]<=6.:raise ValueError(('initial real normal phase',mat[0],mat[-1]))
    xi=np.arange(n)*2*np.pi/n
    x=np.mod(np.arctan2(np.sin(xi),.065*np.cos(xi)),2*np.pi)
    jmap=1/angle_map(x,True)
    wave=1j*np.arange(n//2+1);wave[-1]=0
    inv=np.zeros(len(wave),complex);inv[1:-1]=1/wave[1:-1]
    filt=np.exp(-20*np.maximum(0.,(np.arange(len(wave))/(n/2)-.7)/.3)**8)
    sx=np.linspace(0,curve.period,100001)
    _,_,Nx=curve(sx)
    theta=angles(Nx);theta[0]=0.;theta[-1]=2*np.pi
    if np.diff(theta).min()<=0:raise ValueError('initial Gauss angle not increasing')
    xp=PchipInterpolator(theta,sx)(x)
    for _ in range(3):
        _,_,NN=curve(xp);here=np.arctan2(-NN[:,2],-NN[:,0])
        diff=np.arctan2(np.sin(here-x),np.cos(here-x))
        xp=np.clip(xp-diff/np.linalg.norm(NN,axis=1),0,curve.period)
    pp=1/np.linalg.norm(curve(xp)[2],axis=1)
    rays=np.column_stack((mat,X0,E0,V0,N0,E0,k0[:,None]*N0,np.zeros_like(N0),-k0[:,None]*E0))
    state=np.r_[pp,np.zeros(n),1.,rays.ravel()]
    ref_end=config['z_end'];period=curve.period
    nodes=np.unique(np.r_[np.linspace(0,ref_end,config['radial_intervals']+1),.43,ref_end])
    nodes=nodes[nodes<=ref_end]
    def split(y):
        return y[:n],y[n:2*n],y[2*n],y[2*n+1:].reshape(size,25)
    def radial(z):
        J=np.sqrt(1+lam**2*z**4/6)
        return J,lam**2*z**3/3,lam*z
    def fields(z,y):
        p,q,L,rays=split(y);J,j,d=radial(z)
        C=q*q-(d*p)**2
        avg=(C*jmap).mean()
        prim=irfft(rfft((C-avg)*jmap)*inv,n=n)
        B=j/J*(prim-prim[0])
        return p,q,L,rays,J,j,d,C,avg,B
    def rhs(z,y):
        p,q,L,rr,J,j,d,C,avg,B=fields(z,y)
        flux=np.stack((B*p+q/L,B*q+d*d*p/L))
        div=irfft(rfft(flux,axis=1)*wave,n=n,axis=1)/jmap
        fp=-div[0]+j/J*p*(1-avg)
        fq=-div[1]-j/J*q*(1+avg)
        m=q/p;nn=q*m-d*d*p
        ms,ns=irfft(rfft(np.stack((m,nn)),axis=1)*wave,n=n,axis=1)*J/(L*p*jmap)
        pr,qr,br,ms,ns=interpolate(np.column_stack((p,q,B,ms,ns)),angle_map(rr[:,0])).T
        m=qr/pr;nn=qr*m-d*d*pr
        m=m[:,None];nn=nn[:,None]
        _,E,V,N,_,Es,Vs,Ns=np.split(rr[:,1:],8,axis=1)
        ray=np.column_stack((br+qr/(L*pr),V,m*N,nn*N,-m*E-nn*V,Vs,
                              ms[:,None]*N+m*Ns,ns[:,None]*N+nn*Ns,
                              -ms[:,None]*E-m*Es-ns[:,None]*V-nn*Vs))
        return np.r_[fp,fq,j/J*L*avg,ray.ravel()]/J
    def snapshot(z,y):
        p,q,L,rr,J,j,d,C,avg,B=fields(z,y)
        pr,qr=interpolate(np.column_stack((p,q)),angle_map(rr[:,0])).T
        k=1/pr;m=qr/pr;nn=qr*m-d*d*pr
        X,E,V,N,Xs,Es,Vs,Ns=np.split(rr[:,1:],8,axis=1)
        Fss=J*J*k[:,None]*N-J*j*V;Fsl=j*E+(J*m)[:,None]*N
        Z=V/J;ZZ=(nn[:,None]*N)/J**2-j*V/J**3
        W=np.stack((X,R*J*E,Z,R*R*Fss,R*Fsl/J,ZZ))
        terms=[norm(Xs-J*E),norm(J*Es-Fss),norm(Vs-Fsl),norm(Ns+J*k[:,None]*E+J*m[:,None]*V)]
        dd=1j*np.arange(size//2+1)/R;dd[-1]=0
        D=irfft(rfft(np.stack((X-X0,J*E-E0,V-V0)),axis=1)*dd[None,:,None],n=size,axis=1)
        raw=[norm(D[0]-(J*E-E0)),norm(D[1]-(Fss-k0[:,None]*N0)),norm(D[2]-Fsl)]
        return W,dict(z=z,period_defect=float(2*np.pi*L*(p*jmap).mean()/J-period),
                      independent_material_variations=terms,Fourier_material_derivatives=raw)
    saved=[];reports=[];steps=0;z=0.
    for stop in nodes:
        while z<stop-1.e-14:
            p,q,L,rr,J,j,d,C,avg,B=fields(z,state)
            speed=max(.001,np.max((abs(B)+d/L)/(J*jmap)))
            h=min(.002,.58*(2*np.pi/n)/speed,stop-z)
            a=rhs(z,state);b=rhs(z+h/2,state+h*a/2)
            c=rhs(z+h/2,state+h*b/2);e=rhs(z+h,state+h*c)
            state+=h*(a+2*b+2*c+e)/6
            y=state[:2*n].reshape(2,n)*jmap
            state[:2*n]=(irfft(rfft(y,axis=1)*filt,n=n,axis=1)/jmap).ravel()
            z+=h;steps+=1
            if steps%20==0 and (not np.isfinite(state).all() or state[:n].min()<.25):
                raise ArithmeticError(('positive reciprocal coordinate lost',n,z,float(state[:n].min())))
        W,rep=snapshot(stop,state)
        saved.append(W);reports.append(rep)
        if len(saved)%16==1 or stop==nodes[-1]:
            print('ACTUAL_TARGET_AREA_LAW_WITH_REAL_WAIST_AND_ANGULAR_VARIATIONS',n,json.dumps(rep),flush=True)
            np.savez_compressed(out/f'actual-nineteenth-waist-concentrated-area-law-{n}.npz',z=nodes[:len(saved)],
                    physical_l=nodes[:len(saved)]*hyp2f1(.25,.5,1.25,-lam**2*nodes[:len(saved)]**4/6),
                    material_angle=u,material_s=s,six_u_z=np.array(saved),period=period,R=R,lambda_area=lam)
    return np.asarray(saved),dict(n=n,steps=steps,period_error=max(abs(r['period_defect']) for r in reports),
          maximal_material_variations=np.max([r['independent_material_variations'] for r in reports],axis=0).tolist(),
          maximal_Fourier_material_derivatives=np.max([r['Fourier_material_derivatives'] for r in reports],axis=0).tolist())


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    hits=list((inp/str(cfg['parent_archive'])).rglob(cfg['parent_member']))
    if len(hits)!=1:raise ValueError(('primitive member count',len(hits)))
    path=hits[0]
    if hashlib.sha256(Path(path).read_bytes()).hexdigest()!=cfg['primitive_sha256']:raise ValueError('root waist primitive hash')
    ctor,=pinned(('ExactPrimitiveGamma',),'actual_local_world.py',dict(math=math,np=np))
    gamma=ctor(path)
    old=None;history=[]
    for n in cfg['gauss_angles']:
        data,rep=evolve(gamma,cfg,n,out)
        if old is not None:rep['refinement_by_jet']=np.linalg.norm(data-old,axis=-1).max(axis=(0,2)).tolist()
        old=data;history.append(rep)
        print('WHOLE_NINETEENTH_WAIST_QUARTIC_CONCENTRATED_RESOLUTION',json.dumps(rep),flush=True)
        (out/'actual-nineteenth-waist-concentrated-error-and-independent-variations.json').write_text(json.dumps(history))


if __name__=='__main__':main()
