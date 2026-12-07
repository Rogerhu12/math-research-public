"""Develop both sides of the closed periodic material strip with the same rising negative curvature."""
import importlib.util
import json
import sys
from pathlib import Path
import numpy as np
from scipy.fft import irfft, rfft
from scipy.integrate import solve_ivp
from scipy.spatial.distance import cdist

cfg=json.loads(Path(sys.argv[1]).read_text())
out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
spec=importlib.util.spec_from_file_location('base',cfg['geometry_source'])
base=importlib.util.module_from_spec(spec);spec.loader.exec_module(base)
geom=json.loads(Path(cfg['geometry_config']).read_text())
length=.5
slope=.055
sol=solve_ivp(lambda v,y:[y[1],(slope*v)**2*y[0]],(0.,length),[1.,0.],
              method='DOP853',rtol=2.3e-14,atol=2e-16,dense_output=True)

def spectral(x,mode):
    sh=(len(mode),)+(1,)*(x.ndim-1)
    return irfft(rfft(x,axis=0)*mode.reshape(sh),n=len(x),axis=0)

def initial(t,n):
    P=base.meridian(np.zeros(1),0,geom)[-1]
    s=np.arange(n)*P/n
    pos,normal,tan,k,_,_,_=base.meridian(s+t*P/4,t,geom)
    xy,nc,tt,*_=base.centerline(np.array([2*geom['half_long']]),geom)
    origin=base.combine(np.array([0.]),xy)[0]
    B=base.combine(np.array([0.]),tt)[0]
    R=base.combine(np.array([0.]),nc)[0]
    ex=np.array([1.,0.,0.])
    X=origin+pos[:,0,None]*ex+pos[:,1,None]*R
    E=tan[:,0,None]*ex+tan[:,1,None]*R
    V=np.broadcast_to(B,X.shape).copy()
    N=-normal[:,0,None]*ex-normal[:,1,None]*R
    data=np.column_stack([k,0*k,X,E,V,N])
    mode=1j*np.arange(n//2+1)*2*np.pi/P;mode[-1]=0.
    return s,origin,B,data,mode


def solve(t,n,steps):
    s,o,B,y,mode=initial(t,n); y0=y.copy()
    dv=length/steps
    q=np.arange(2*steps+1)*dv/2
    ps=sol.sol(q)
    def rhs(a,h):
        k,m=a[:,0],a[:,1];P,Pv=ps[:,h]
        d=slope*q[h];nv=(m*m-d*d)/k
        der=spectral(np.column_stack([m,nv]),mode)
        ans=np.empty_like(a)
        ans[:,0]=der[:,0]/P+Pv/P*(nv-k)
        ans[:,1]=der[:,1]/P-2*Pv/P*m
        E,V,N=a[:,5:8],a[:,8:11],a[:,11:14]
        ans[:,2:5]=V
        ans[:,5:8]=m[:,None]*N
        ans[:,8:11]=nv[:,None]*N
        ans[:,11:14]=-m[:,None]*E-nv[:,None]*V
        return ans
    stats=[]; layers=[]; normals=[]; shapes=[]
    for it in range(steps+1):
        if it%(steps//10)==0:
            P,Pv=ps[:,2*it];v=q[2*it];d=slope*v
            k,m=y[:,0],y[:,1];nv=(m*m-d*d)/k
            X,E,V,N=np.split(y[:,2:],4,axis=1)
            Fs=P*E
            Fss=P*P*k[:,None]*N-P*Pv*V
            Fsv=Pv*E+P*m[:,None]*N
            W=np.stack([X,Fs,V,Fss,Fsv,nv[:,None]*N],axis=1)
            orient=-N.copy()
            dX=spectral(X,mode)
            dE=spectral(E,mode)
            gram=np.stack([np.sum(dX*dX,axis=1)/P**2-1,
                           np.sum(dX*V,axis=1)/P,np.sum(V*V,axis=1)-1],axis=1)
            tr=k+nv;delta=np.sqrt(tr*tr+4*d*d)
            principal=np.stack([(tr+delta)/2,(tr-delta)/2],axis=1)
            ray=y0[:,2:5]+v*B
            stats.append(dict(v=v,max_angular_frame_error=np.linalg.norm(dX-Fs,axis=1).max(),
                              max_independent_gram=abs(gram).max(),max_angular_curvature_error=np.linalg.norm(dE-(P*k[:,None]*N-Pv*V),axis=1).max(),
                              max_curvature=abs(principal).max(),min_k=k.min(),max_extrusion_error=np.linalg.norm(X-ray,axis=1).max()))
            layers.append(W.copy());normals.append(orient);shapes.append(principal)
        if it==steps:break
        h=2*it
        a=rhs(y,h); b=rhs(y+.5*dv*a,h+1);c=rhs(y+.5*dv*b,h+1);e=rhs(y+dv*c,h+2)
        y+=dv*(a+2*b+2*c+e)/6
        if not np.isfinite(y).all() or y[:,0].min()<=0:
            raise ValueError(f'nonpositive numerical angular curvature t={t},v={dv*it},n={n}')
    W=np.asarray(layers);N=np.asarray(normals);K=np.asarray(shapes)
    reflection=np.eye(3)-2*np.outer(B,B)
    Wleft=W@reflection.T
    Wleft[:,:,0]+=o-o@reflection.T-2*geom['half_long']*B
    Nleft=N@reflection.T
    spacing=max(1,n//64)
    pts=np.r_[W[:,::spacing,0].reshape(-1,3),Wleft[:,::spacing,0].reshape(-1,3)]
    norm=np.r_[N[:,::spacing].reshape(-1,3),Nleft[:,::spacing].reshape(-1,3)]
    # Include actual material from the middle of the original flat strip.
    z=W[0,::spacing,0]-.5*geom['half_long']*2*B
    pts=np.r_[pts,z];norm=np.r_[norm,N[0,::spacing]]
    gap=(cdist(pts+.978*norm,pts-.978*norm)-1.956).min()
    return dict(s=s,depth=np.linspace(0,.5,11),right_six=W,left_six=Wleft,right_outward=N,left_outward=Nleft,
                principal=K,state=y,stats=stats,sampled_opposite_gap=gap)


report=[]
for i,t in enumerate(np.linspace(0,1,cfg['phases'])):
    prior=None
    for n,steps in cfg['levels']:
        data=solve(t,n,steps)
        sts=data.pop('stats');gap=data.pop('sampled_opposite_gap')
        item=dict(phase=t,n=n,steps=steps,opposite_gap=gap,
                  max_gram=max(x['max_independent_gram'] for x in sts),
                  max_six_residual=max(x['max_angular_curvature_error'] for x in sts),
                  max_curvature=max(x['max_curvature'] for x in sts),max_extrusion_error=max(x['max_extrusion_error'] for x in sts))
        if prior is not None:
            W=data['right_six'][:,::n//len(prior['s'])]
            item['coarse_fine_world']=np.max(np.linalg.norm(W[:,:,0]-prior['right_six'][:,:,0],axis=-1))
            item['coarse_fine_six']=np.max(np.linalg.norm(W-prior['right_six'],axis=-1))
        prior=data;report.append(item)
        print('developed actual entire shoulders',item,flush=True)
        (out/'complete-two-side-checks.json').write_text(json.dumps(report,indent=2))
    np.savez_compressed(out/f'genuine-two-full-meridional-shoulders-at-phase-{i}.npz',**prior)
