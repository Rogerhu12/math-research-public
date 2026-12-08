"""Construct an area-registered Gauss map over an entire positive cap and price its world coframe against the true parabolic shoulder."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import BPoly
from joined_material import member


def deriv(v):
    n=len(v);w=np.arange(n//2+1,dtype=float);w[-1]=0.
    return np.fft.irfft((1j*w).reshape((-1,)+(1,)*(v.ndim-1))*np.fft.rfft(v,axis=0),n=n,axis=0)


def primitive(v):
    n=len(v);h=np.fft.rfft(v-v.mean());h[0]=0.;h[-1]=0.
    h[1:-1]/=1j*np.arange(1,len(h)-1)
    f=np.fft.irfft(h,n=n);return f-f[0]


def smooth(x):
    x=np.clip(x,0.,1.)
    return x**3*(10+x*(-15+6*x))


def polar(N,A,B,orientation):
    m=A-orientation*np.cross(N,B)
    den=np.linalg.norm(m,axis=-1)
    if den.min()<1e-12:raise ArithmeticError('zero trace polar factor')
    T=m/den[...,None];V=orientation*np.cross(N,T)
    largest=.5*(den+np.linalg.norm(A+orientation*np.cross(N,B),axis=-1))
    return T,V,den,largest



def radial_base(p):
    x=np.clip((p-.10)/.72,0.,1.)
    s=x**3*(10+x*(-15+6*x))
    ds=30*x*x*(1-x)**2/.72
    d2=60*x*(1-x)*(1-2*x)/.72**2
    return p*s,s+p*ds,2*ds+p*d2


def coefficients(p,x,m,n):
    pm=p**m;pn=p**n
    k=-x*x*pm
    g1=pm-m*x*x*p**(m-1)
    g2=m*(2*p**(m-1)-(m-1)*x*x*p**(m-2))
    h=-(2/3)*x**3*pn
    h1=x*(pn-(2*n/3)*x*x*p**(n-1))
    xh2=-.5*pn+2*n*x*x*p**(n-1)-(2*n*(n-1)/3)*x**4*p**(n-2)
    return k,g1,g2,h,h1,xh2


class NormalHeightPrimitive:
    """Periodic exact primitive of a piecewise quintic height in the lifted Gauss angle."""
    def __init__(self,az,wu,du):
        self.base=az[0]
        daw=deriv(wu)/du
        dda=deriv(daw)/du
        knots=np.r_[az,az[0]+2*np.pi]
        jets=np.stack([wu,daw,dda],axis=1)
        self.height=BPoly.from_derivatives(knots,np.vstack([jets,jets[0]]))
        self.primitive=self.height.antiderivative()
        self.mass=float((self.primitive(knots[-1])-self.primitive(knots[0]))/(2*np.pi))

    def __call__(self,a,nu=0):
        d=np.remainder(a-self.base,2*np.pi)
        x=self.base+d
        if nu==0:return (self.primitive(x)-self.primitive(self.base))/self.mass-d
        if nu==1:return self.height(x)/self.mass-1
        if nu==2:return self.height(x,1)/self.mass
        raise ValueError(nu)


def load_rim(raw,saved,n,control):
    with np.load(raw) as z:
        R=float(z['period'])/(2*np.pi);J=float(z['cone_initial_J']);j=float(z['cone_initial_Jprime'])
        W=z['cone_initial_six'];N=z['world_outward'][-1];q=z['cone_q']
    u=np.arange(n)*2*np.pi/n;c=1+R*j;L=R*J/(1-7*c/15)
    if control:
        ap=np.ones(n);ab=u;mu=u;ca=c;sign=1.;ph=0.;q=np.zeros(n)
        sh=np.sqrt(c*(2-c));er=np.stack([np.cos(u),0*u,np.sin(u)],axis=-1)
        N=sh*er+np.array([0.,1-c,0.]);W=np.zeros_like(W)
        W[:,0]=R*J*er;W[:,1]=J*np.stack([-np.sin(u),0*u,np.cos(u)],axis=-1)
        W[:,2]=(c-1)*er+np.array([0.,sh,0.])
    else:
        with np.load(saved) as z:
            ab=z['curvature_normal_azimuth'];mu=z['weighted_inverse_mean']
            if np.max(abs(u-z['material_boundary_angle']))>1e-12:raise ValueError('wrong material map')
        ang=np.unwrap(np.arctan2(N[:,2],N[:,0]));sign=float(np.sign(np.median(np.diff(ang))));ph=ang[0]
        ap=1+deriv(ab-u);ca=float(np.mean(ap*(1-N[:,1])))
    g=NormalHeightPrimitive(ab,1-N[:,1],ap)
    ca=g.mass;mu=ab+g(ab)
    b=mu-u;dp=(1+g(ab,1))*ap
    if dp.min()<=0:raise ValueError('nonmonotone canonical rim map')
    j2=.5*dp**1.5*L*q/(R*J)
    data=dict(u=u,b=b,db=dp-1,ddb=deriv(dp),s=j2,ds=deriv(j2),dds=deriv(deriv(j2)),g=g,
              c=c,ca=ca,R=R,J=J,L=L,ph=ph,sign=sign,orient=np.sign(np.median(np.sum(np.cross(W[:,1],W[:,2])*N,axis=1))),
              W=W,N=N,raw_az=ab,ap=ap,q=q)
    return data


def widths(z,m):
    # Positive orientation is tested for all input angles, including the thin half-order shear layer.
    x=np.unique(np.r_[np.linspace(0,1,97),np.geomspace(1.e-7,1,177)])
    p=1-x*x
    a=z['db'];w=z['ds'];target=min(.003,.15*(1+a.min()))
    for n in (4,12,32,96,256,768,2048,8192,32768,131072,524288,2097152,8388608,33554432,134217728):
        _,k1,_,_,h1,_=coefficients(p,x,m,n)
        d=1+k1[:,None]*a+h1[:,None]*w
        if d.min()>target:return n,float(d.min())
    raise ValueError('whole angular family failed the orientation pretest')


def fields(z,m,n,t,ids):
    u,b,db,ddb,s,ds,dds=[z[key][ids] for key in ('u','b','db','ddb','s','ds','dds')]
    R,L,c,ca,sign,ph=[z[key] for key in ('R','L','c','ca','sign','ph')]
    g=z['g'];d0=(1-t)*(1+t)
    # Solve in x=sqrt(1-P); this remains regular for the required boundary shear.
    lo=np.zeros_like(u);hi=np.ones_like(u)
    if t==1:x=lo.copy()
    else:
        for _ in range(51):
            x=.5*(lo+hi);p=1-x*x
            br=1+p**m*db+(2/3)*x*p**n*ds
            choose=x*x*br<d0*d0
            lo=np.where(choose,x,lo);hi=np.where(choose,hi,x)
        x=.5*(lo+hi)
    p=1-x*x
    br=1+p**m*db+(2/3)*x*p**n*ds
    k,k1,k2,h,h1,xh2=coefficients(p,x,m,n)
    d=1+k1*db+h1*ds
    if d.min()<=0 or br.min()<=0:raise ArithmeticError(('unfolded source condition',m,n,t,d.min(),br.min()))
    a=u+k1*b+h1*s
    xP_t=4*t*np.sqrt(br)/d
    xP_u=x*(p**m*ddb+(2/3)*x*p**n*dds)/d
    pt=x*xP_t;pu=x*xP_u
    mix=x*k2*b+xh2*s
    at=mix*xP_t;au=d+mix*xP_u
    v,v1,v2=radial_base(p)
    al=a.copy()
    for _ in range(6):
        step=(al+v1*g(al)-a)/(1+v1*g(al,1));al-=step
        if abs(step).max()<4e-14:break
    d2=1+v1*g(al,1)
    if np.max(abs(al+v1*g(al)-a))>2.e-10 or d2.min()<=0:raise ArithmeticError('second area chart inversion')
    alt=(at-v2*g(al)*pt)/d2;alu=(au-v2*g(al)*pu)/d2
    height=ca*(p+v*g(al,1))
    ht=ca*(d2*pt+v*g(al,2)*alt);hu=ca*(d2*pu+v*g(al,2)*alu)
    if height.min()<=0 or height.max()>=2:raise ArithmeticError(('bad sphere height',t,height.min(),height.max()))
    sh=np.sqrt(height*(2-height));angle=ph+sign*al
    er=np.column_stack([np.cos(angle),0*al,np.sin(angle)]);ep=np.column_stack([-er[:,2],0*al,er[:,0]])
    ey=np.array([0.,1.,0.]);N=sh[:,None]*er+(1-height)[:,None]*ey
    nh=((1-height)/sh)[:,None]*er-ey
    nt=ht[:,None]*nh+(sh*sign*alt)[:,None]*ep
    nu=hu[:,None]*nh+(sh*sign*alu)[:,None]*ep
    jx=L/R*(t-(2/3)*c*t**3+(1/5)*c*t**5)
    A=nu/(R*jx);B=-nt/L;ori=z['orient']
    T,V,tr,curv=polar(N,A,B,ori)
    e0=sign*ep
    gamma=np.arctan2(np.sum(T*ori*np.cross(N,e0),axis=1),np.sum(T*e0,axis=1))
    # tau du-(height/ca)dalpha = d(S-U), by both exact generating identities.
    diff=p*(u-al)+k*b+h*s-v*g(al)
    psi=gamma+(al-u)+ca*diff
    k0=4*ca*(1-t*t)/(L**2*(1-(2/3)*c*t*t+(1/5)*c*t**4))
    gauss=np.sum(np.cross(A,B)*N,axis=1)*ori
    return psi,curv,T,V,N,jx,float(abs(gauss-k0).max()),al,height

def price(z,m,n,ts,ids,full):
    rr=[];kk=[];jj=[];T=[];V=[];N=[];err=0.
    for t in ts:
        phase,curv,et,ev,normal,jx,fg,al,ht=fields(z,m,n,float(t),ids)
        rr.append(phase);kk.append(curv);jj.append(jx);err=max(err,fg)
        if full:T.append(et);V.append(ev);N.append(normal)
    j=np.array(jj);p=np.unwrap(np.unwrap(rr,axis=1),axis=0);k=np.asarray(kk)
    weights=j*np.gradient(ts);w=weights[:,None]/(weights.sum()*len(ids))
    p=p-np.sum(w*p)
    rep=dict(m=m,shear=n,phase_rms=float(np.sqrt(np.sum(w*p*p))),phase_sup=float(abs(p).max()),
             kmax=float(k.max()),excess_rms=float(np.sqrt(np.sum(w*np.maximum(k-1/.941,0)**2))),
             gauss_determinant_error=err,observed_peak_at_t=float(ts[np.unravel_index(np.argmax(k),k.shape)[0]]))
    if not full:return rep
    W=z['W'][ids];V=np.array(V);T=np.array(T);N=np.array(N)
    # In these coordinates the material angle stays fixed on each meridian.
    x_t=-z['L']*V;x_u=(z['R']*j[:,None,None])*T
    integ=cumulative_trapezoid(x_t,ts,axis=0,initial=0)
    X=W[None,:,0,:]+integ-integ[-1]
    pole=X[0]-ts[0]*x_t[0];center=pole.mean(0)
    center[[0,2]]=0.
    rmspole=np.linalg.norm(pole-center,axis=1)
    dxerr=max(np.linalg.norm(deriv(x)-desired,axis=1).max() for x,desired in zip(X,x_u))
    rep.update(rim_normal_error=float(np.linalg.norm(N[-1]-z['N'][ids],axis=1).max()),
               rim_frame_error=float(max(np.linalg.norm(T[-1]-W[:,1]/z['J'],axis=1).max(),np.linalg.norm(V[-1]-W[:,2],axis=1).max())),
               raw_pole_radius=float(rmspole.max()),raw_pole_rms=float(np.sqrt(np.mean(rmspole**2))),
               actual_angular_primitive_error=float(dxerr),ca_over_c=float(z['ca']/z['c']),radial_count=len(ts),full_angle_count=len(ids))
    return rep,dict(angle=z['u'],radial_nodes=ts,raw_pole=pole,world_stride=X[::4,::8],
                    normals_stride=N[::4,::8],principal_trial_stride=k[::4,::8],connection_phase_stride=p[::4,::8],
                    radius=z['R'],meridian_length=z['L'],measured_normal_mass=z['ca'],intrinsic_mass=z['c'],
                    incoming_longitude=z['raw_az'],boundary_relabel=z['b'],parabolic_shear=z['s'])


def solve(raw,saved,n,control,out):
    z=load_rim(raw,saved,n,control)
    sample=np.arange(0,n,8);small=np.unique(np.r_[np.linspace(.0001,1,85),1-np.geomspace(1e-8,.20,67)])
    candidates=[]
    for m in ([4] if control else [21]):
        per,mind=widths(z,m)
        score=price(z,m,per,small,sample,False)
        score['sample_min_source_jac']=mind;candidates.append(score)
    best=min(candidates,key=lambda v:(v['kmax'],v['phase_rms']))
    ts=np.unique(np.r_[np.linspace(.0001,1,217 if n==2048 else 329),
                       1-np.geomspace(1e-8,.20,93 if n==2048 else 151)])
    report,arr=price(z,best['m'],best['shear'],ts,np.arange(n),True)
    report.update(control=control,grid=n,sampled_candidates=candidates)
    angle=z['raw_az'];ap=z['ap'];datum=z['N'];gg=z['g'];ca=z['ca']
    uy_error=np.max(abs(ca*gg(angle,2)*ap-deriv(1-datum[:,1])))
    height_error=np.max(abs(ca*(1+gg(angle,1))-(1-datum[:,1])))
    report['height_node_error']=float(height_error);report['angle_derivative_node_error']=float(uy_error)
    if max(uy_error,height_error)>3e-10:raise ValueError(('node trace recovery',uy_error,height_error))
    name=f"whole-direct-positive-cap-registration-{'round' if control else 'integrated'}-{n}"
    np.savez_compressed(out/(name+'.npz'),**arr)
    (out/(name+'.json')).write_text(json.dumps(report,indent=2))
    print('HERMITE_HEIGHT_NORMAL_PRIMITIVE_ON_THE_COMPLETE_DIRECT_GENERATING_CAP',json.dumps(report),flush=True)
    if control and (report['phase_rms']>1.e-7 or report['raw_pole_radius']>.0005 or report['rim_frame_error']>2.e-12):
        raise ArithmeticError('round control disagrees with its rotational cap')


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    for n in (2048,4096):
        raw=member(root/str(cfg['parent_archive']),f'complete-nonconstant-curvature-saddle-and-cone-{n}.npz')
        saved=member(root/str(cfg['original_positive_archive']),f'whole-positive-Gauss-cap-and-its-actual-primitive-integrated-{n}.npz')
        if n==2048:solve(raw,saved,n,True,out)
        solve(raw,saved,n,False,out)


if __name__=='__main__':main()
