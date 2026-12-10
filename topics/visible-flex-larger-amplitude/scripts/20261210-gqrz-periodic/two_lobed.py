"""One prescribed two-lobed planar indicatrix, finite spherical scale and edge audit."""
import os,json,hashlib
from pathlib import Path
import numpy as np
from scipy.optimize import root
from scipy.interpolate import CubicSpline

h=1/20
half_neck=2/5
theta=np.arccos((1+h)/2)
half=2*half_neck+np.pi+4*theta
period=2*half
smooth_order=96

def planar(N):
    x=period*np.arange(N)/N
    frac=2*np.pi*x/half
    starts=np.cumsum([0,half_neck,theta,np.pi+2*theta,theta])
    stops=starts+np.array([half_neck,theta,np.pi+2*theta,theta,half_neck])
    jump=np.array([0.,-1.,1.,-1.,0.])
    angular=np.pi*x/half;curv=np.full(N,np.pi/half)
    for n in range(1,smooth_order+1):
        freq=2*np.pi*n/half
        coeff=np.sum(jump*(np.exp(-1j*freq*starts)-np.exp(-1j*freq*stops)))/(1j*freq*half)
        coeff*=1-n/(smooth_order+1)
        xx=np.exp(1j*n*frac)
        curv+=2*np.real(coeff*xx)
        angular+=2*np.real(coeff*(xx-1)/(1j*freq))
    tang=np.exp(1j*angular)
    freq=np.fft.fftfreq(N,period/N)*2*np.pi
    def deriv(f):
        shape=(-1,)+(1,)*(f.ndim-1)
        return np.fft.ifft(1j*freq.reshape(shape)*np.fft.fft(f,axis=0),axis=0).real
    def primitive(f):
        out=np.zeros(N,dtype=complex);nz=freq!=0
        out[nz]=np.fft.fft(f)[nz]/(1j*freq[nz])
        return np.fft.ifft(out)
    gamma=primitive(tang);area=np.sum((gamma.conj()*tang).imag)*period/(2*N)
    return x,gamma,tang,curv,area,deriv,primitive

def spherical(ch,lam):
    x,g,t,K,A,dx,primitive=ch
    beta=lam*g
    h0=np.sqrt(1+np.abs(beta)**2)
    B=np.column_stack((beta.real,beta.imag,np.ones(len(x))))/h0[:,None]
    Bx=dx(B);Bx2=dx(Bx)
    ds=np.linalg.norm(Bx,axis=1)
    N=Bx/ds[:,None];T=np.cross(N,B)
    kappa=np.sum(B*np.cross(Bx,Bx2),axis=1)/ds**3
    U=kappa*B[:,2]-T[:,2]
    weights=ds*T[:,2]/B[:,2]**2
    k=float(np.sum(U*weights)/np.sum(weights))
    return B,N,T,ds,kappa,U,k

def audit(ch,lam):
    x,g,t,K,area,dx,primitive=ch
    B,N,T,ds,kap,U,k=spherical(ch,lam)
    margin=k-U;nn=len(x)
    out=dict(N=nn,scale=lam,k=k,min_margin=float(margin.min()),area=float(area),
             normalized_margin=float(margin.min()/k),planar_K=float(K.max()),
             planar_r=float(2*area/period))
    if margin.min()<=0:return out
    d=np.sqrt(margin);v=margin/B[:,2]**2;a=1/np.sqrt(v);om=-d
    w=x[1]-x[0];weights=w*ds
    pp=T[:,:2]; vv=B[:,:2]/B[:,2,None]
    sp=-pp+(k+T[:,2,None])*vv
    xy=np.column_stack((sp[:,1],-sp[:,0]))
    z=primitive(v*T[:,2]*ds).real
    X=np.column_stack((xy,z))
    def dsder(f):return dx(f)/ds.reshape((-1,)+(1,)*(f.ndim-1))
    out.update(vmin=float(v.min()),vmax=float(v.max()),
               center_period=float(np.linalg.norm(np.sum(v[:,None]*T*weights[:,None],axis=0))),
               first_screw_error=float(np.max(abs(k*N[:,2]+np.cross(X,N)[:,2]))),
               sampled_center_diameter=float(max(np.linalg.norm(X-X[j],axis=1).max() for j in range(0,nn,max(1,nn//256)))),
               sampled_center_intrinsic_focal=float(v.min()),vertical=float(np.ptp(z)))
    zeta=a*kap-om
    cols=np.array([a+zeta**2/a,-2*zeta/a,1/a]).T
    base=np.array([a*om,a,np.zeros(nn)]).T
    ell=np.array([(1+kap**2)*a*om-kap*om**2,(1+kap**2)*a-2*kap*om,-kap]).T
    M=(ell*weights[:,None]).T@cols-(dsder(base)*weights[:,None]).T@dsder(cols)
    poly=np.zeros(5)
    for i in range(3):poly[i:i+3]+=M[i]
    scale=1+float(d.max());zeros=np.roots((poly*scale**np.arange(5))[::-1])*scale
    out.update(M=M.tolist(),quartic=poly.tolist(),leaf_gap=[float(d.min()),float(d.max())],
               roots=[[float(c.real),float(c.imag)] for c in zeros]);edges=[]
    for c in zeros:
        if abs(c.imag)>1e-8*scale:continue
        c=c.real
        if d.min()<=c<=d.max():continue
        xx=c+om;u=1/(a*xx);bb=c-zeta
        V=-u[:,None]*(a[:,None]*T+bb[:,None]*B)/2
        energy=np.sum((dsder(V)/u[:,None])**2,axis=1)
        Lc=dsder(dsder(a*xx))+(1+kap**2)*a*xx-kap*xx**2
        boundary=-a*(1+kap**2)/(4*xx)+3*kap/4-xx/(2*a)
        Qpp=np.sum(weights*(energy+Lc*boundary))
        rv=np.array([1,c,c*c]);dv=np.array([0,1,2*c])
        a10=dv@M@rv;a01=rv@M@dv
        ind=[a10+a01,8*Qpp-2*a10-2.5*a01,-12*Qpp+a10+1.5*a01]
        powers=np.roots(ind)
        edges.append(dict(c=float(c),u=[float(u.min()),float(u.max())],Qpp=float(Qpp),
                          a10=float(a10),a01=float(a01),powers=[[float(z.real),float(z.imag)] for z in powers]))
    out['eligible_edges']=edges
    # Identify actual transverse XY crossings with periodic cubic interpolation.
    step=max(1,nn//1536); ii=np.arange(0,nn,step); pos=xy[ii];n=len(ii)
    spl=CubicSpline(np.r_[x,period],np.vstack((X,X[0])),bc_type='periodic')
    sB=CubicSpline(np.r_[x,period],np.r_[B[:,2],B[0,2]],bc_type='periodic')
    crossing=[]
    def cross(a,b):return a[...,0]*b[...,1]-a[...,1]*b[...,0]
    for j in range(n):
        kk=np.arange(j+2,n-(j==0))
        if not kk.size:continue
        d1=pos[(j+1)%n]-pos[j];d2=pos[(kk+1)%n]-pos[kk]
        denom=cross(d1,d2); good=abs(denom)>1e-16
        if not good.any():continue
        kk=kk[good];d2=d2[good];denom=denom[good]
        dif=pos[kk]-pos[j]
        aa=cross(dif,d2)/denom;bb=cross(dif,d1)/denom
        for m in np.flatnonzero((aa>0)&(aa<1)&(bb>0)&(bb<1)):
            t0=x[ii[j]]+aa[m]*period/n;t1=x[ii[kk[m]]]+bb[m]*period/n
            def eq(t):return spl(t[0])[:2]-spl(t[1])[:2]
            def jac(t):return np.column_stack((spl(t[0],1)[:2],-spl(t[1],1)[:2]))
            sol=root(eq,[t0,t1],jac=jac,tol=3e-12)
            if np.linalg.norm(eq(sol.x))>1e-8:continue
            t0,t1=sol.x;dz=float(abs(spl(t0)[2]-spl(t1)[2]))
            crossing.append(dict(s=[float(t0),float(t1)],dz=dz,
                    normal_chord=float(dz/(2*max(float(sB(t0)),float(sB(t1)))))))
    out['crossings']=crossing
    return out

def main():
    plan=planar(2048);rows=[]
    for j in range(1,65):
        lam=j/128;*_,U,k=spherical(plan,lam)
        rows.append([j,k,float(np.min(k-U)),float(np.min(k-U)/max(k,1e-30))])
    admissible=[]
    for j,k,marg,ratio in rows:
        if k<=1 or marg<=0 or ratio<.06:break
        admissible.append(j)
    if not admissible:raise ValueError("No initial positive-margin scale")
    fixed=max(admissible)/128
    records=[]
    for n in (2048,4096,8192):
        q=audit(planar(n),fixed);records.append(q)
        print('AXIAL',n,fixed,q['k'],q['normalized_margin'],q['leaf_gap'],q['roots'],
              'EXPONENTS',[(e['c'],e['powers']) for e in q['eligible_edges']],
              'CROSS',[(e['normal_chord'],e['dz']) for e in q['crossings']],
              'D',q['sampled_center_diameter'],flush=True)
    out=dict(problem='two-lobed Fejer-smoothed arclength curvature, real prescribed relative screw',
             h=h,half_neck=half_neck,fejer=smooth_order,scale_search=rows,selected=fixed,
             records=records)
    Path(os.environ["GLOBAL_RETURN"]).write_text(json.dumps(out,separators=(',',':'))+'\n')
if __name__=='__main__':main()
