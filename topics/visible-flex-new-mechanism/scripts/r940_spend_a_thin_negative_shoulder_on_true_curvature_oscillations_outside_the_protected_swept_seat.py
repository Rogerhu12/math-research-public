"""Propagate a complete physical high-angular-frequency waist in its actual curvature material coordinate."""
from pathlib import Path
from math import comb
import numpy as np
import hashlib,json,sys
from scipy.integrate import solve_ivp
from r940_preserve_one_complete_swept_circle_and_all_four_marks_while_changing_the_opposite_beta_waist_with_two_sided_support_derivatives import Waists
def dot(x,y):return np.einsum('ij,ij->i',x,y)
def diff(x):
    n=len(x);k=np.fft.fftfreq(n)*n
    return np.fft.ifft(1j*k.reshape((n,)+(1,)*(x.ndim-1))*np.fft.fft(x,axis=0),axis=0).real

def seed(n,freq,par,fraction):
    W=Waists(n);t=W.a[:-1];u=np.asarray(par['weights']);g,f,h,j=np.einsum('i,ijn->jn',u,W.bank)
    dr=f+j;factor=par['amplitude']*min(.75/np.max(abs(dr)/W.rho),np.min(np.where(dr<0,(W.rho-.3005)/np.maximum(1e-40,-dr),1e30)))
    g,f,h,dr=[v[:-1]*factor for v in [g,f,h,dr]];rho=W.rho[:-1]+dr
    t0=np.column_stack([-np.sin(t),np.cos(t),0*t]);n0=np.column_stack([np.cos(t),np.sin(t),0*t]);v0=n0*0;v0[:,2]=1
    X=np.c_[W.x[:-1],W.y[:-1],0*t]+f[:,None]*n0+h[:,None]*t0
    arc=W.ds[:-1]+g+h;period=W.ds[-1]
    change=np.zeros((4,n));pieces=[]
    for center,width in [(x*np.pi/2+y*.73,.55) for x in [0,1,2,3] for y in [-1,1]]+[(1.5*np.pi-.116,.098),(1.5*np.pi+.116,.098)]:
        cc=(t-center+np.pi)%(2*np.pi)-np.pi;z=cc/width;mask=abs(z)<1
        if np.any(mask & (abs((t-np.pi/2+np.pi)%(2*np.pi)-np.pi)<.205)):continue
        # Overlapping bumps are accumulated with a conservative shared reserve.
        amp=.42*fraction*max(0.,float(rho[mask].min())-.296);z=np.clip(z,-1,1);v=np.maximum(0,1-z*z)
        b=[v**12,-24*z*v**11,528*z*z*v**10-24*v**11,1584*z*v**10-10560*z**3*v**9]
        for j in range(4):
            change[j]+=amp*sum(comb(j,k)*b[k]/width**k*freq**(j-k-3)*np.sin(freq*t+(j-k)*np.pi/2) for k in range(j+1))
        pieces.append(amp)
    G,F,H,J=change;rho=rho+F+J;X=X+F[:,None]*n0+H[:,None]*t0;arc=arc+G+H
    return rho,X,t0,v0,n0,arc,period,dict(amps=pieces,minrho=float(min(rho)),maxrho=float(max(rho)),
        four_mark_delta=float(np.max(abs(change[:3,::n//4]))),protected=float(np.max(abs(change[:,abs(t-np.pi/2)<.205]))))
def price(Z,sp,J,j,K,J0,base_s,r,H):
    rho,p,a,qoffset=Z[:,:4].T;k=1/rho;m=p/rho;X,T,V,N=np.split(Z[:,4:],4,axis=1)
    Xa=diff(X);Xaa=diff(Xa);Xv=V-p[:,None]*T;Xva=diff(Xv)
    true=np.cross(Xa,Xv);true/=np.linalg.norm(true,axis=1)[:,None]
    t11=-dot(Xaa,true);t12=-dot(Xva,true)
    beta=j/J;pv=K*diff(rho)/a-beta*p*(1+p*p+K*rho*rho)
    Xvv=(-p*beta-pv)[:,None]*T-(p*p*beta)[:,None]*V-K*rho[:,None]*N;t22=-dot(Xvv,true)
    g=dot(Xa,Xa);b=dot(Xa,Xv);c=dot(Xv,Xv);det=g*c-b*b
    tr=(t11*c+t22*g-2*t12*b)/det;kg=(t11*t22-t12*t12)/det
    peak=.5*(abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*kg)))
    # Use the material frame (X_alpha/a/rho, X_v+p X_alpha/a/rho); target is exactly I.
    Ut=Xa/(a*rho)[:,None];Uv=Xv+p[:,None]*Ut
    aa=dot(Ut,Ut)-1;bb=dot(Uv,Ut);cc=dot(Uv,Uv)-1
    gram=np.max(.5*(abs(aa+cc)+np.hypot(aa-cc,2*bb)))
    ww=J*(k[:,None]*V-m[:,None]*T)-j*N;tt=J*T-np.cross(ww,X);F=np.c_[ww,tt];dF=diff(F)
    M=np.pi/len(X)*(F.T@dF-dF.T@F);W=np.array([-M[1,2],M[0,2],-M[0,1]]);S=np.trace(M[:3,3:])/2;A=-M[3,4]
    foot=X[np.argmin(X[:,2])];room=H*S-A-foot@(H*W+M[2,3:]-np.array([0,0,S]))
    qc=sp+diff(qoffset)
    return dict(S=float(S),A=float(A),Hmin_origin=float(A/S) if S>1e-8 else None,
       translated_room=float(room),diam=float(2*np.linalg.norm(X,axis=1).max()),gram=float(gram),shape=float(r*peak.max()),
       nominal_focal=float(r*np.max(.5*(abs(k+(m*m+K)/k)+np.hypot(k-(m*m+K)/k,2*m)))),
       frame_error=float(np.max(np.linalg.norm(Ut-T,axis=1))),material_map_derivative=float(np.max(abs(J*qc-a*rho))),
       P=float(np.min(dot(N,(X-r*N)*np.array([1,1,.025])))),minimum_k=float(k.min()),z=float(max(X[:,2])))
def run(n,nu,c,par,cfg):
    rho,X,T,V,N,sraw,J0,meta=seed(n,nu,par,cfg['fraction'])
    u=2*np.pi*np.arange(n)/n;sp=rho.copy();L=c/nu;d=cfg['d']
    def K(s):
        v=min(1,max(0,s/L));return -d*d*(1-(max(0,v-.50)/.50)**2)
    js=solve_ivp(lambda s,z:[z[1],-K(s)*z[0]],[0,L],[1.,0.],rtol=1e-13,atol=1e-14,max_step=L/12,dense_output=True).sol
    Z=np.column_stack([rho,rho*0,rho*0+1,rho*0,X,T,V,N]);peak=0.;gpeak=0;geo=0.;mx=0.;logs=[]
    def rhs(s,Z):
        J,j=js(s);b=j/J;K0=K(s);rho,p,a,q=Z[:,:4].T;X,T,V,N=np.split(Z[:,4:],4,axis=1)
        ra,pa=diff(Z[:,:2]).T;H=p*p+K0*rho*rho
        return np.column_stack([-pa/a+b*rho*(1-H),K0*ra/a-b*p*(1+H),b*a*H,-p/J,V-p[:,None]*T,
            (p*b)[:,None]*V,-(p*b)[:,None]*T-(K0*rho)[:,None]*N,(K0*rho)[:,None]*V])
    steps=4*int(np.ceil(max(12,c*n/nu/3)));ds=L/steps
    for j in range(steps+1):
        s=j*ds
        if j%(steps//4)==0:
            J,jp=js(s);ss=price(Z,sp,J,jp,K(s),J0,sraw,cfg['r'],cfg['H']);logs.append(ss)
            peak=max(peak,ss['shape']);gpeak=max(gpeak,ss['gram']);geo=max(geo,ss['diam'])
        if j==steps:break
        aa=rhs(s,Z);bb=rhs(s+ds/2,Z+ds*aa/2);cc=rhs(s+ds/2,Z+ds*bb/2);dd=rhs(s+ds,Z+ds*cc);Z+=ds*(aa+2*bb+2*cc+dd)/6
    rec=dict(n=n,frequency=nu,c=c,length=L,seed=meta,initial=logs[0],end=logs[-1],peak_focal=peak,peak_gram=gpeak,
        diameter=geo,minimum_flow=min(v['P'] for v in logs))
    return rec,dict(state=Z,initial_speed=sp,initial_arclength=sraw,period=J0,d=d,length=L,J=js(L)[0],Jp=js(L)[1],frequency=nu,c=c)
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
    f=next(Path(sys.argv[3]).rglob(cfg['source']));assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sha']
    par=json.loads(str(np.load(f)['fixed_seed']));rows=[];best=None
    for nu in cfg['frequencies']:
        n=max(3072,cfg['points_per_wave']*nu)
        for c in cfg['scaled_depths']:
            row,z=run(n,nu,c,par,cfg);rows.append(row)
            key=(row['end']['translated_room']>0 and row['peak_focal']<.997 and row['diameter']<2.941,
                 -nu if row['end']['translated_room']>0 else row['end']['translated_room'])
            if best is None or key>best[0]:best=key,nu,c
    _,nu,c=best;row,z=run(max(6144,cfg['independent_points_per_wave']*nu),nu,c,par,cfg);rows.append(row)
    ff=out/'physical-thin-negative-shoulder-from-the-unmoved-protected-seat-and-the-actual-oscillating-waist.npz'
    np.savez_compressed(ff,**z,waist_definition=json.dumps(par));mem=hashlib.sha256(ff.read_bytes()).hexdigest()
    (out/'all-actual-waist-frequencies-and-shifted-boundary-areas.json').write_text(json.dumps(dict(rows=rows,member=mem)))
    print(json.dumps(dict(sampled=[[v['frequency'],v['c'],v['end']['S'],v['end']['A'],v['end']['translated_room'],v['peak_focal'],v['peak_gram']] for v in rows],fine=row,member=mem)),flush=True)
if __name__=='__main__':main()
