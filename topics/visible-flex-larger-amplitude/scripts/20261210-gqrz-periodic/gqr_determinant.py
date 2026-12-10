"""Periodic curvature and second-order tests on the q=12 GQRZ spherical word.
This changes the positive speed explicitly, and does not identify the authors'
unspecified cutoff with a numerical function. The procedure is a numerical
search, with independently evaluated full-period compatibility quantities.
"""
import os
import json
from pathlib import Path
import numpy as np
from scipy.optimize import brentq

Q=12

def charts(N):
    t=2*np.pi*np.arange(N)/N; c=np.cos(t); y=np.sin(t); r=1+y/Q
    h=1+r*r; p=1+2*c
    den=c*c+r*r*h*p*p; ds=np.sqrt(den)/(Q*h)
    numer=2*c*c*p+r*Q*y+r*r*p**3
    kap=(h/den)**1.5*numer
    wv=1-c+.25*np.cos(2*t)
    base=h*wv/r**2; a0=1/np.sqrt(base)
    freq=np.fft.fftfreq(N,1/N)
    def deriv(f):return np.fft.ifft(1j*freq*np.fft.fft(f)).real
    kp=deriv(kap)
    return t,c,y,r,h,p,ds,kap,wv,base,a0,freq,deriv,kp

def compatible_line(ch,n):
    t,c,y,r,h,p,ds,k,wv,base,a0,freq,deriv,kp=ch
    U=kp*a0; B=np.array([np.mean(U*np.cos(n*t)),np.mean(U*np.sin(n*t))])
    m=np.linalg.norm(B)
    if m<1e-13:return None
    off=-np.mean(U)*B/(m*m); vec=np.array([-B[1],B[0]])/m
    if off@off>=1:return None
    return off,vec,np.sqrt(1-off@off)

def roots(ch,n):
    line=compatible_line(ch,n)
    if line is None:return []
    off,vec,rad=line;t,c,y,r,h,p,ds,k,wv,base,a0,freq,deriv,kp=ch
    U=np.cos(n*t);V=np.sin(n*t)
    def closure(z):
        x,y=off+z*vec
        return np.mean(wv*p/(1+x*U+y*V)**2)
    samples=rad*.999*np.cos(np.pi*np.arange(129)/128)[::-1]
    vals=[closure(z) for z in samples];out=[]
    for i in range(128):
        if vals[i]*vals[i+1]<0:
            z=brentq(closure,samples[i],samples[i+1],xtol=8e-15)
            out.append((off+z*vec).tolist())
    return out

def audit(ch,n,xy):
    t,c,y,r,h,p,ds,k,wv,base,a0,freq,deriv,kp=ch
    x,yy=xy;mul=1+x*np.cos(n*t)+yy*np.sin(n*t)
    a=a0*mul;v=1/a**2
    pi=float(np.mean(.5*kp*a)*2*np.pi)
    lam=float(np.mean(wv*p/mul**2)*2*np.pi/Q)
    # Primitive with zero mean, periodic-solvability error reported separately.
    dh=.5*kp*a;g=np.fft.fft(dh);primitive=np.zeros_like(g)
    nonzero=freq!=0;primitive[nonzero]=g[nonzero]/(1j*freq[nonzero])
    omega=np.fft.ifft(primitive).real
    z=a*k-omega
    J=[a+z*z/a,-2*z/a,1/a]
    # L_c=(a(c+omega))_ss+(1+k^2)a(c+omega)-k(c+omega)^2.
    # Integrate the second derivatives by parts; columns encode 1,m,m²+sigma.
    b=[(1+k*k)*a*omega-k*omega**2,(1+k*k)*a-2*k*omega,-k]
    aa=[a*omega,a,np.zeros_like(t)]
    M=np.array([[np.sum(ds*(bi*fj-(deriv(ai)/ds)*(deriv(fj)/ds)))*2*np.pi/len(t)
                 for fj in J] for bi,ai in zip(b,aa)])
    # Onset polynomial 4P(c)=sum_i c^i sum_j Mij (1,c,c²)_j
    poly=np.zeros(5)
    for i in range(3):poly[i:i+3]+=M[i]
    onset=np.roots(poly[::-1])
    normalized=M/np.linalg.norm(M,axis=1)[:,None]
    normalized/=np.linalg.norm(normalized,axis=0)[None,:]
    sing=np.linalg.svd(normalized,compute_uv=False)
    # In the unperturbed ruled chart X(s,0)=alpha(s), principal radii=v.
    theta=t/Q; polar=theta+2*y/Q
    beta=r*np.exp(1j*polar)
    bp=(c+1j*r*p)*np.exp(1j*polar)
    xyvel=-1j*bp*v/(Q*h);zvel=-r*r*p*v/(Q*h)
    arc=np.cumsum((xyvel+np.roll(xyvel,1))/2)*2*np.pi/len(t)
    step=2*np.pi/Q
    displacement=np.mean(xyvel)*2*np.pi
    origin=displacement/(np.exp(1j*step)-1)
    radial=np.abs(origin+arc-arc[0])
    return dict(xy=xy,period_error=pi,vertical_closure_error=lam,
                min_speed=float(np.min(v)),max_speed=float(np.max(v)),
                sampled_center_diameter=float(2*np.max(radial)),
                signed_matrix=M.tolist(),normalized_singular=sing.tolist(),
                determinant=float(np.linalg.det(normalized)),polynomial=poly.tolist(),
                onset_roots=[[float(o.real),float(o.imag)] for o in onset])


def matrix_at(ch,n,xy):
    t,c,y,r,h,p,ds,k,wv,base,a0,freq,deriv,kp=ch
    mul=1+xy[0]*np.cos(n*t)+xy[1]*np.sin(n*t)
    a=a0*mul
    omega_d=.5*kp*a
    prim=np.zeros(len(t),complex)
    nz=freq!=0
    prim[nz]=np.fft.fft(omega_d)[nz]/(1j*freq[nz])
    omega=np.fft.ifft(prim).real; z=a*k-omega
    cols=np.array([a+z*z/a,-2*z/a,1/a])
    aa=np.array([a*omega,a,np.zeros(len(t))])
    parts=np.array([(1+k*k)*a*omega-k*omega**2,(1+k*k)*a-2*k*omega,-k])
    M=(parts*ds)@cols.T-(np.array([deriv(u) for u in aa])/ds)@np.array([deriv(v) for v in cols]).T
    M*=2*np.pi/len(t)
    row=np.linalg.norm(M,axis=1)
    normalized=M/row[:,None]; col=np.linalg.norm(normalized,axis=0)
    return M,normalized/col[None,:],col,omega,a

def roots_det(ch,n):
    line=compatible_line(ch,n)
    if line is None: return [],[]
    off,vec,rad=line
    def det(z):
        return np.linalg.det(matrix_at(ch,n,off+z*rad*vec)[1])
    grid=np.cos(np.pi*np.arange(81)/80)[::-1]*.975
    vals=[det(z) for z in grid];res=[]
    for lo,hi,p,q in zip(grid[:-1],grid[1:],vals[:-1],vals[1:]):
        if p*q<0:
            zr=brentq(det,lo,hi,xtol=1e-13)
            res.append(dict(z=float(zr),b=(off+zr*rad*vec).tolist(),
                            bracket=[float(lo),float(hi)],values=[float(p),float(q)]))
    return res,[float(min(vals)),float(max(vals))]

def char_report(ch,n,point):
    M,A,col,omega,a=matrix_at(ch,n,point)
    u,sig,vt=np.linalg.svd(A)
    vn=vt[-1]/col; pinit=float(vn[0])
    out=dict(singular=sig.tolist(),normalized_det=float(np.linalg.det(A)),linear_null_0=pinit,
             min_omega=float(omega.min()),max_omega=float(omega.max()),
             min_speed=float(np.min(1/a**2)),max_speed=float(np.max(1/a**2)),
             Pi=float(np.mean(ch[-1]*a)*2*np.pi),
             Lambda_vertical=float(np.mean(ch[8]*ch[5]/(1+point[0]*np.cos(n*ch[0])+point[1]*np.sin(n*ch[0]))**2)*2*np.pi/Q))
    if pinit!=0:
        vn/=pinit
        m=float(vn[1]);sigma=float(vn[2]-m*m)
        out.update(m=m,sigma=sigma)
    poly=np.zeros(5)
    for i in range(3):poly[i:i+3]+=M[i]
    zeros=np.roots(poly[::-1]);crit=np.roots(np.polyder(poly[::-1]))
    out.update(poly=poly.tolist(),zeros=[[float(x.real),float(x.imag)] for x in zeros],
               critical=[[float(x.real),float(x.imag),float(abs(np.polyval(poly[::-1],x))/
                    max(1e-100,np.polyval(np.abs(poly[::-1]),abs(x))))] for x in crit])
    return out

def main():
    cases={'first':[4,5,6],'second':[7,8,9],'third':[10,11,12]}[os.environ['TEST_MODE']]
    c0=charts(2048);c1=charts(4096);c2=charts(8192);c3=charts(16384)
    out=[];dest=Path(os.environ["GLOBAL_RETURN"])
    for n in cases:
        low,d0=roots_det(c0,n);fine,d1=roots_det(c1,n);best,d2=roots_det(c2,n)
        rows=[]
        for v in best:
            h=char_report(c3,n,v['b'])
            rows.append(dict(input=v,held=h))
        item=dict(mode=n,closure_exact="vertical zero throughout positivity disk by Fourier degree 3",
                  coarse=low,medium=fine,fine=best,det_ranges=[d0,d1,d2],final=rows)
        out.append(item)
        print('SPECTRUM',n,len(low),len(fine),len(rows),flush=True)
        for j,r in enumerate(rows):
            h=r['held'];print('MOMENT',n,j,r['input']['z'],h.get('m'),h.get('sigma'),
                              h['singular'][-1],min(v[2] for v in h['critical']),
                              h['min_omega'],h['max_omega'],flush=True)
        dest.write_text(json.dumps(out,separators=(',',':'))+'\n')
if __name__=='__main__':main()
