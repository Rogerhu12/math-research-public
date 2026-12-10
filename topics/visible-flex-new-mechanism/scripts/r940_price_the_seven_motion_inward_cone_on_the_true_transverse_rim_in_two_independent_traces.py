"""Test the seven-coordinate inward cone on two actual angular traces and all retained shifts."""
import sys,json,hashlib
from collections import Counter
from pathlib import Path
import numpy as np
from scipy.special import betainc
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_simpson
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def clock(d):
    t=np.linspace(0,2*np.pi,262145)
    q=np.clip((np.arcsin(np.abs(np.cos(t)))-.205)/.04,0,1)
    S=q**4*(35-84*q+70*q*q-20*q**3)
    rho=.315+d*(1+(betainc(55,5,np.sin(t)**2)-1)*S)
    u=cumulative_simpson(rho,x=t,initial=0.)
    return CubicSpline(t,u),float(u[-1])
def sample(b,off,arc,P,n):
    s=arc(2*np.pi*(np.arange(len(b))+off)/len(b))
    return CubicSpline(np.r_[s,s[0]+P],np.r_[b,b[:1]],bc_type='periodic')((np.arange(n)*P/n-s[0])%P+s[0])
def phys(rim):
    X,U,V,H,M,L=rim
    dot=lambda a,b:(a*b).sum(axis=1)
    E,F,G=dot(U,U),dot(U,V),dot(V,V)
    N=np.cross(U,V);N/=np.linalg.norm(N,axis=1)[:,None]
    k=-dot(H,N)/E
    m=(-dot(M,N)-k*F)/np.sqrt(E*G-F**2)
    normal=(-dot(L,N)+2*F*dot(M,N)/E+k*F**2/E)/(G-F*F/E)
    return k+1j*m,dict(min_k=float(k.min()),max_abs_gauss=float(abs(k*normal-m*m).max()))

from scipy.integrate import solve_ivp
from scipy.optimize import linprog
def spline(a,off=0):
    n=len(a);t=np.arange(n+1)*(2*np.pi/n)
    return CubicSpline(t+off*(2*np.pi/n),np.concatenate([a,a[:1]]),bc_type='periodic')
def col(a):return a[:,None]
def nrm(a):return np.linalg.norm(a,axis=-1)
def unit(a):return a/col(nrm(a))
def ext(w,X,W):return np.c_[w,-np.cross(w,X),(w*W).sum(axis=1)]
def dataset(A,R,off,arc,P,jet,from_pos):
    n=len(A);t=np.arange(n)*(2*np.pi/n)
    X=spline(R[0],off)(t)
    k,m=A[:,0],A[:,1]
    T,V,N=A[:,2:5],A[:,5:8],A[:,8:11]
    if from_pos:
        b=spline(jet,off)(t);k,m=b.real,b.imag
        T=unit(spline(R[1],off)(t));N=unit(np.cross(T,spline(R[2],off)(t)));V=np.cross(N,T)
    cosh=np.cosh(.21);sinh=.5*np.sinh(.21)
    sol=solve_ivp(lambda z,v:[v[1],.25*(1-(8192*z)**4)*v[0]],(0.,1/8192),[cosh,sinh],rtol=3e-14,atol=1e-15,method='DOP853')
    assert sol.success
    L,Ld=sol.y[:,-1]*(P/(2*np.pi))
    Y=L*(col(k)*V-col(m)*T)-Ld*N;W=L*T
    U=np.c_[Y,W-np.cross(Y,X),-L*L*m]
    kt,mt=spline(k)(t,1),spline(m)(t,1)
    r=col(kt)*T+col(mt)*V
    R7=ext(r,X,W);D7=L*ext(col(kt)*V-col(mt)*T,X,W)
    Du=spline(U)(t,1)
    shape=np.c_[k,m,kt,mt,(mt-m*kt/k)**2,arc(t)*2*np.pi/P]
    return U,R7,D7,Du,shape,X,T,V,N,W

def price(dataset,i):
    U,R,D,Du,shape,*_=dataset;n=len(U)
    sep=np.arange(1,n)
    j=(i+sep)%n;t=2*np.pi*sep/n
    denom=2*(np.sin(t/2)**2)
    # The sine correction is perpendicular to a fitted supporting multiplier.
    h=(U[i]-U[j]+col(np.sin(t))*Du[i])/col(denom)
    tan=Du[i]/max(1e-14,nrm(Du[i]))
    rows=np.r_[h,R[i:i+1]/max(1e-14,nrm(R[i,:3]))]
    piv=np.unique(np.r_[np.arange(0,n,n//256),np.arange(6),np.arange(n-7,n)])
    for it in range(16):
        A=rows[piv]
        a=linprog(np.r_[np.zeros(7),-1.],np.c_[-A,np.ones(len(A))],np.zeros(len(A)),
                  np.array([np.r_[tan,0.]]),np.zeros(1),bounds=[(-1,1)]*7+[(None,None)],method='highs')
        if not a.success:raise ArithmeticError(a.message)
        w=a.x[:7];vals=rows@w
        if vals.min()>=-a.fun-1e-7:break
        piv=np.unique(np.r_[piv,np.argpartition(vals,12)[:12]])
    q=h@w
    gap=(U[i]-U[j])@w/denom
    return np.r_[i,2*np.pi*i/n,shape[i],gap.min(),q.min(),vals[-1],min(gap.min(),vals[-1]),D[i]@w,Du[i]@w,it,w]
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    p=Path(cfg['input']);assert sha(p)==cfg['sha256']
    f=np.load(p,allow_pickle=False);A=f['terminal_state'];R=f['rim_sample'];off=float(f['offset'])
    n=len(A);assert A.shape==(8192,11) and R.shape==(6,16384,3)
    jet,extra=phys(R);arc,P=clock(float(f['waist_constants'][3]))
    arrays={};result=dict(parent=sha(p),period=P,jet=extra,tests=[])

    for tag,b in [('frame',False),('position',True)]:
        data=dataset(A,R,off,arc,P,jet,b)
        U,R7,D7,Du,shape,X,T,V,N,W=data
        pairs=[price(data,i) for i in range(1,n//4,4) if nrm(Du[i])>1e-7 and nrm(R7[i])>1e-7]
        pvar=np.stack(pairs)
        assert pvar.shape[1]==22
        good=pvar[(pvar[:,6]>1.e-8)&(pvar[:,11]>1.e-6)]
        strongest=lambda q: q[np.argmax(q[:,11])].tolist() if len(q) else None
        summary=dict(tag=tag,count=len(pairs),strict=int(len(good)),winner=strongest(good),
            best=strongest(pvar),largest_tangent_gap=float(nrm(D7-Du).max()),
            quantiles=np.quantile(pvar[:,11],[0,.1,.5,.9,1]).tolist())
        if len(good):
            row=np.asarray(summary['winner']);i=int(row[0]);a=row[-7:-4];b0=row[-4:-1];lam=row[-1]
            k,m,kt,mt=shape[:,:4].T
            Z=a+np.cross(b0,X)+lam*W
            p=m/k;nt=2*p*mt-p*p*kt
            inward=(Z*(col(mt)*V-col(nt)*T)).sum(axis=1)
            h=U@row[-7:];idx=np.arange(n);dist=np.minimum((idx-i)%n,(i-idx)%n)
            audit=[]
            for radius in [1,2,4,8,16,32,64,128,256,512,1024]:
                audit.append([radius,float(h[i]-h[dist>=radius].max()),float(inward[dist<=radius].min())])
            summary['closed_arc_price']=audit
            arrays[tag+'height_and_inward']=np.c_[h,inward]
        for label,X0 in zip(['U','direction','tangent','fit','shape','X','T','V','N','W','LP'],(*data,pvar)):arrays[tag+label]=X0
        print('ACTUAL_EDGE_PRICES',json.dumps(summary),flush=True);result['tests'].append(summary)
    g=out/'actual-beta-inward-cone-tables.npz';np.savez_compressed(g,**arrays)
    result.update(member=g.name,member_sha256=sha(g),bytes=g.stat().st_size,
        columns="i,theta,k,m,k_theta,m_theta,Delta_theta,phi,min_gap,min_corrected,dot_direction,min_test,exact_tangent_fit_error,fitted_tangent_fit_error,iteration,7 multipliers",
        scope='All 8192 opposing knots priced per sampled contact. No claim on true rim or quadratic gap between knots.')
    (out/'beta-actual-cone-diagnostics.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print('ACTUAL_BETA_CONE_FINAL',json.dumps(result,allow_nan=False),flush=True)
if __name__=='__main__':main()
