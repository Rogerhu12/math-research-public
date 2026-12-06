"""Develop a complete angle-dependent curvature transition and its ensuing rectifying cone strip."""
from pathlib import Path
from fractions import Fraction
from zipfile import ZipFile
import json
import sys

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.signal import resample
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation
import cap

C=.4
scale=2.5198036025709607
H=4.6029509614521595
hole=2.006083777284908

def edge_box():
    # Independently require that the unique source cell containing the actual
    # outer arclength is inside the final radial block used for its normal rim.
    directed=cap.radial.integrate(cap.C,cap.d,cap.rat('1.25'),8000)
    steps=cap.grid(cap.rat('1.25'))
    lo,hi,params=steps[-1]
    P=cap.hull(lo,hi);A,J,K,V=params
    a=cap.C/(1-cap.d*P**2).sqrt()
    c=A/V;b=c*(1-cap.d*P**2).sqrt();p=1/V
    if directed['active_end_cells']!=1 or not float(lo.mid())-2e-11<=directed['P'][0] or not directed['P'][1]<=float(hi.mid())+2e-11:
        raise ValueError(('actual exit block',directed['P'],lo,hi))
    # The preceding endpoints differ only by the recorded outward decimal
    # conversion. Derive specific bounds for the entrance, independently wider.
    r=cap.rat
    guards=[P-r('1.45'),r('1.46')-P,p-r('1.35'),r('1.37')-p,
            a-r('.580'),r('.584')-a,b-r('.559'),r('.564')-b,
            c-r('.813'),r('.820')-c,a-b-r('.017'),a-b*r('1.009')-r('.01'),
            r('1.43')-2*c/(a+b),r('.05')-(a**4/cap.C**2-c**2)]
    # k^2(A+.09) is concave in x=cos2u. Check endpoints only.
    t=r('.09');coef=(p+t)*b**2-p*c**2
    qa=(p+t)*(a+b)**2-2*c*(a+b)
    qb=(p+t)*(a-b)**2+2*c*(a-b)
    # 2.05k-k^2-m^2 has a positive explicit minimum over all real x.
    aa=c**2-b**2;bb=(r('2.05')-2*a)*b
    dd=r('2.05')*a-a**2-c**2-bb**2/(4*aa)
    guards += [-coef,qa-r('.01'),qb-r('.01'),aa,dd-r('.001')]
    if not all(x.is_finite() and x>0 for x in guards):
        raise ArithmeticError(('real collar bounds',[str(v) for v in guards],a,b,c,p))
    print('DIRECTED_OUTLET',*[cap.radial.limits(j) for j in (P,p,c,a,b,qa,qb,dd)],flush=True)
    return dict(P=cap.radial.limits(P),p=cap.radial.limits(p),a=cap.radial.limits(a),b=cap.radial.limits(b),
                c=cap.radial.limits(c),A_numerator=cap.radial.limits(qa.min(qb)),curvature_numerator=cap.radial.limits(dd))

def periodic(u,v):
    return CubicSpline(np.r_[u,2*np.pi],np.concatenate([v,v[:1]]),axis=0,bc_type='periodic')
def angle_derivative(v):
    n=len(v)
    freq=np.fft.fftfreq(n,1/n)
    freq[n//2]=0.
    return np.fft.ifft(np.fft.fft(v,axis=0)*((1j*freq).reshape((-1,)+(1,)*(v.ndim-1))),axis=0).real
def unpack(y,n):
    return y[0],y[1],y[2:n+2],y[n+2:2*n+2],y[2*n+2:].reshape(n,4,3)
def twotwist(n,m,k,G,P,Ps):
    E,T,N=G[:,1],G[:,2],G[:,3]
    return np.stack([E,n[:,None]*N,m[:,None]*N,-n[:,None]*E-m[:,None]*T],axis=1)
def shear_pde(rim,nphi,ds):
    u=np.arange(nphi)*2*np.pi/nphi
    P,p,c,w,K0=[float(rim[j]) for j in ('P','Ps','c','w','K')]
    frame=resample(rim['frame'],nphi,axis=0)
    F=resample(rim['six'][0],nphi,axis=0)
    G=np.concatenate([F[:,None,:],np.swapaxes(frame,1,2)],axis=1)
    m0=c*np.sin(2*u);k0=C*w+c*np.cos(2*u)/w
    y=np.r_[P,p,m0,k0,G.flatten()]
    def rhs(t,y):
        P,p,m,k,G=unpack(y,nphi)
        K=K0*(1-t)**2*(1+2*t)
        if np.min(k)<.001 or not np.isfinite(y).all():raise ArithmeticError('lost positive angular shape coefficient')
        b=(K+m*m)/k
        return ds*np.r_[p,-K*P,(angle_derivative(b)-2*p*m)/P,
                        (angle_derivative(m)+p*(b-k))/P,twotwist(b,m,k,G,P,p).flatten()]
    ts=np.linspace(0,1,17)
    sol=solve_ivp(rhs,(0.,1.),y,method='DOP853',t_eval=ts,rtol=5e-12,atol=2e-13,max_step=1/24)
    if not sol.success:raise ArithmeticError(sol.message)
    fields=[six_fields(*unpack(y,nphi),K0*(1-t)**2*(1+2*t)) for t,y in zip(ts,sol.y.T)]
    P,p,m,k,G=unpack(sol.y[:,-1],nphi)
    b=m/k;bp=angle_derivative(b);A=p*(1+b*b)-bp
    return u,ts,fields,(P,p,m,k,G,b,bp,A)

def six_fields(P,p,m,k,G,K):
    X,E,T,N=[G[:,i] for i in range(4)]
    n=(K+m*m)/k
    six=np.stack([X,E,P*T,n[:,None]*N,p*T+P*m[:,None]*N,
                  (-P*p)*E+(P*P*k)[:,None]*N],axis=0)
    return dict(six=six,frame=np.stack([E,T,N],axis=2),S=np.stack([n,m,k],axis=1),P=P,p=p)
def strip(u,data,want):
    P,p,m,k,G,b,bp,A=data
    # Given actual material arclength z, exactly solve its circular angular
    # registration on the flat cone.  The geometry is evaluated in that same material chart.
    r0=P/p
    inputs=periodic(u,np.column_stack([b,bp,A,k,G.reshape(len(u),12)]))
    result=[]
    for z in want:
        target=r0+z;u0=u.copy()
        for it in range(32):
            B=inputs(u0);beta=B[:,0];betap=B[:,1]
            delta=target**2-r0**2
            ell=delta/(np.sqrt(r0**2+(1+beta*beta)*delta)+r0)
            der=-ell**2*beta*betap/(r0+ell*(1+beta*beta))
            den=(r0+ell)**2+(ell*beta)**2
            dangle=((r0+ell)*ell*betap+r0*der*beta)/den
            raw=np.arctan2(ell*beta,r0+ell)
            err=u0-raw/p-u
            if np.max(abs(err))<4e-14:break
            update=err/(1-dangle/p)
            u0-=np.clip(update,-.18,.18)
        else:raise ArithmeticError(('unclosed cone label',z,float(abs(err).max())))
        angle=-raw
        A0,k0=B[:,2],B[:,3];geom=B[:,4:].reshape(len(u),4,3)
        F,E,T,N=[geom[:,i] for i in range(4)]
        X=F+ell[:,None]*(E-beta[:,None]*T)
        co=np.cos(angle)[:,None];si=np.sin(angle)[:,None]
        E1=co*E+si*T;T1=-si*E+co*T
        dens=P+ell*A0
        if dens.min()<=0:raise ArithmeticError(('ruling crossed',z,dens.min()))
        h=k0*P/dens
        br=beta*np.cos(angle)+np.sin(angle)
        bt=-beta*np.sin(angle)+np.cos(angle)
        n1,m1,k1=h*br**2,h*br*bt,h*bt**2
        P1=P+p*z
        six=np.stack([X,E1,P1*T1,n1[:,None]*N,p*T1+(P1*m1)[:,None]*N,
                      -P1*p*E1+(P1*P1*k1)[:,None]*N],axis=0)
        result.append(dict(six=six,frame=np.stack([E1,T1,N],axis=2),S=np.stack([n1,m1,k1],axis=1),
                           P=P1,p=p,foot=u0,ell=ell,jac=dens))
    return result
def measures(fields):
    ks=[];compat=0.;gram=0.
    for f in fields:
        X=f['six'];S=f['S']
        spectra=np.linalg.eigvalsh(np.stack([S[:,0],S[:,1],S[:,1],S[:,2]],axis=-1).reshape(-1,2,2))
        ks.extend([abs(spectra).max()])
        compat=max(compat,np.linalg.norm(angle_derivative(X[0])-X[2],axis=-1).max())
        diff=np.stack([X[1],X[2]/f['P']],axis=-1)
        gram=max(gram,abs((diff.swapaxes(-1,-2)@diff)-np.eye(2)).max())
    return dict(curvature=float(max(ks)),position_angular_error=float(compat),frame_gram_error=float(gram))
def lower_screen(X,N):
    G=1.002;tau=.0003;side=.001;ecc=.035;sm=.0001
    ell=hole+.004
    def dist(rho,z,j):
        top=np.hypot(np.maximum.reduce([hole-rho,rho-ell,0*rho]),z-j)
        bot=np.hypot(np.maximum(rho-ell,0),z+2*G+j)
        x=rho-ell;v=z+G
        circ=np.where(x<0,np.hypot(x,abs(v)-G-j),abs(np.hypot(x,v)-G-j))
        return np.minimum.reduce([top,bot,circ])-(ecc+sm+2*tau+side)
    rho={};height={}
    for i in [-1,0,1]:
        rho[i]=np.linalg.norm(scale*X[:,:2]-i*N[:,:2],axis=1)
        height[i]=H-scale*X[:,2]+i*N[:,2]
    ball=min((dist(rho[i],height[i],j)-w).min() for i,j,w in cap.pairs)
    L=ell+ecc+sm+G-1+tau
    zz=np.maximum(abs(height[-1]+1),abs(height[-1]+2*(G+tau)+side-1))
    diam=max((2+np.hypot(rho[-1]+L,zz)).max(),(2+2*np.hypot(rho[-1],height[-1]-(H-.65))).max())
    return float(ball),float(diam)
def evaluate(src,out):
    src=Path(src);out=Path(out);out.mkdir(exist_ok=True,parents=True)
    boxes=edge_box()
    rim=np.load(src/'d025-c040-circle-3.npz')
    saved=np.load(src/'d025-c040-disk-and-jets.npz')
    old=saved['six'][::8,0].reshape(-1,3);oldN=saved['frame'][::8,...,2].reshape(-1,3)
    zgrid=np.array([0.,.005,.01,.025,.05,.10,.20,.35,.5,.75,1.])
    reports=[]
    for width in (.0005,.003,.012,.03):
        prev=None
        for nphi in (192,384,768):
            try:
                u,t,thin,data=shear_pde(rim,nphi,width)
                wide=strip(u,data,zgrid)
                thin_check=measures(thin)
                rows=[]
                for z,wf in zip(zgrid,wide):
                    X=wf['six'][0];N=wf['frame'][...,2]
                    s0,d0=lower_screen(X,N)
                    one=measures([wf])
                    selfdist=float(cKDTree(old-.399*oldN).query(X+.399*N)[0].min()-2*.399)
                    selfdist=min(selfdist,float(cKDTree(old+.399*oldN).query(X-.399*N)[0].min()-2*.399))
                    rows.append(dict(z=float(z),jac=float(wf['jac'].min()),new_old_opposite=selfdist,
                                     lower=s0,diameter=d0,**one))
                delta=None if prev is None else max(np.linalg.norm(w['six'][0,::2]-oldx,axis=1).max() for w,oldx in zip(wide,prev))
                prev=[w['six'][0].copy() for w in wide]
                P,p,m,k,G,b,bp,A=data
                record=dict(width=width,n=nphi,thin=thin_check,P=P,p=p,minA=float(A.min()),
                            end_min_k=float(k.min()),refined_X_error=None if delta is None else float(delta),stations=rows)
                print('TRUE_COMPLETE_TRANSITION',width,nphi,thin_check,'A',A.min(),'refine',delta,'width1',rows[-1],flush=True)
                if nphi==768:
                    dst=out/f'complete-width-{width}.npz'
                    np.savez_compressed(dst,thin_t=t,z=zgrid,u=u,
                                        thin_six=np.stack([w['six'] for w in thin]),thin_frame=np.stack([w['frame'] for w in thin]),
                                        thin_S=np.stack([w['S'] for w in thin]),thin_P=np.array([w['P'] for w in thin]),
                                        strip_six=np.stack([w['six'] for w in wide]),strip_frame=np.stack([w['frame'] for w in wide]),
                                        strip_S=np.stack([w['S'] for w in wide]),strip_P=np.array([w['P'] for w in wide]),
                                        strip_foot=np.stack([w['foot'] for w in wide]),strip_length=np.stack([w['ell'] for w in wide]),
                                        seam_beta=b,seam_beta_u=bp,seam_A=A)
            except (ArithmeticError,ValueError,FloatingPointError) as e:
                record=dict(width=width,n=nphi,error=str(e))
                print('TRANSITION_GUARD',record,flush=True)
            reports.append(record)
    (out/'physical-exits-and-flat-annuli.json').write_text(json.dumps(dict(radial=boxes,reports=reports),allow_nan=False,indent=2))
    if not any(j['n']==768 and 'stations' in j for j in reports):raise ArithmeticError('no complete finer field')
if __name__=='__main__':evaluate(*sys.argv[1:])
