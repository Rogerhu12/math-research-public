"""Jointly fit the true two cylinder edges and both whole cap fields.

The cap reference, both shoulder profiles, all metric coefficients and the
entire intervening cylinder length are fixed at all deformation amplitudes.
"""
from pathlib import Path
import argparse,json
import numpy as np
from scipy.linalg import lstsq
from scipy.interpolate import CubicSpline
import r940_fit_both_complete_unequal_positive_caps_to_the_actual_edges_of_the_finite_developable_cylinder as old

def tangent(cap,s,t):
    """Values and all six derivatives of the complete known linear mode."""
    r=cap.scale;x=s/r;side=cap.side;sgn=1-2*side;mult=cap.ref.multiplier[side]
    cp=x<=np.pi/2;S=cap.ref.pieces[side]
    V=np.empty((len(x),3,2))
    f=x[cp];j=np.sin(f);c=np.cos(f);a=np.tan(f/2);ap=(1+a*a)/2
    u=a*a;up=2*a*ap;upp=2*ap**2+2*a*a*ap
    V[cp,:,0]=np.stack([j*u,c*u+j*up,-j*u+2*c*up+j*upp],axis=1)
    V[cp,:,1]=-sgn*np.stack([(1+2*c)*u,(1+2*c)*up-2*j*u,
                               (1+2*c)*upp-4*j*up-2*c*u],axis=1)
    if np.any(~cp):
        f=x[~cp]-np.pi/2
        al,n=S.angle(f);sn=np.sin(al);c=np.cos(al);cot=c/sn
        tr=np.pi*f/S.L;j=np.sin(tr);ct=np.cos(tr)
        np_=np.pi/S.L*(-j*(1+4*ct)/2+3*S.a*(2*j*ct**2-j**3))
        p,u,w,_=S.solve(f)
        up=2*p*n*w/sn**2;wp=2*sn*u/p**2
        upp=2*((c*n+p*np_)*w+p*n*wp-2*p*n*w*cot*n)/sn**2
        wpp=2*((c*n*u+sn*up)/p**2-2*sn*u*c/p**3)
        b=p*w;bp=c*w+p*wp;bpp=-sn*n*w+2*c*wp+p*wpp
        cotp=-n/sn**2;cotpp=(-np_+2*n*n*cot)/sn**2
        V[~cp,:,0]=np.stack([b,bp,bpp],axis=1)
        V[~cp,:,1]=-sgn*np.stack([u+2*b*cot,up+2*(bp*cot+b*cotp),
                                  upp+2*(bpp*cot+2*bp*cotp+b*cotpp)],axis=1)
    V*=mult/(r**np.arange(3))[None,:,None]
    er=np.column_stack([np.cos(t),np.sin(t),np.zeros_like(t)])
    et=np.column_stack([-np.sin(t),np.cos(t),np.zeros_like(t)])
    ez=np.zeros_like(er);ez[:,2]=1
    C=np.cos(2*t)[:,None];s2=np.sin(2*t)[:,None]
    # H(theta)=-2cos(2theta)er+sin(2theta)et.
    H=[-2*C*er+s2*et,3*s2*er,6*C*er+3*s2*et]
    Z=[C*ez,-2*s2*ez,-4*C*ez]
    return [V[:,j,0,None,None]*H[k]+V[:,j,1,None,None]*Z[k]
            for j,k in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]]

class Curve(old.Cylinder):
    def __init__(self,ref,a,z,n=1024):
        self.r=ref;self.spectral_n=n;t=np.arange(n)*2*np.pi/n;p=ref.p
        h=-a*ref.U*np.cos(2*t);hp=2*a*ref.U*np.sin(2*t)
        d=-3*ref.W*(a/(1+4096*a*a))*np.sin(2*t)
        # z[:3] changes true heights. z[3:] changes horizontal directions.
        for j in range(3):
            m=2*(j+2)
            h+=a*z[j]*np.cos(m*t)/m**2
            hp-=a*z[j]*np.sin(m*t)/m
        for j in range(4):
            m=2*(j+1);d+=a*z[3+j]*np.sin(m*t)/(j+1)
        hp/=p
        if np.max(abs(hp))>.88:raise ValueError('vertical tangent')
        f=np.sqrt(1-hp*hp);T=np.column_stack([-f*np.sin(t+d),f*np.cos(t+d),hp])
        freq=np.fft.fftfreq(n,1/n).reshape(-1,1);coeff=np.fft.fft(T,axis=0)
        primitive=np.zeros_like(coeff);primitive[1:]=p*coeff[1:]/(1j*freq[1:])
        G=np.fft.ifft(primitive,axis=0).real;G[:,2]=h+ref.ell/2-ref.center
        t1=np.fft.ifft(coeff*(1j*freq),axis=0).real/p
        t2=np.fft.ifft(coeff*(1j*freq)**2,axis=0).real/p**2
        k=np.linalg.norm(t1,axis=1)
        if k.min()<.08:raise ValueError('curve inflection')
        N=t1/k[:,None];B=np.cross(T,N);q=old.dot(np.cross(T,t1),t2)/k**3
        qp=np.fft.ifft(np.fft.fft(q)*(1j*freq[:,0])).real/p
        J=1-ref.ell*qp;self.minimum_J=min(1.,float(J.min()))
        self.maximum_k=float(np.max(k*(1+q*q)/np.minimum(1.,J)))
        if self.minimum_J<.12:raise ValueError('focal lower edge')
        self.table=np.c_[G,T,N,B,k,q,qp]
        self.map=CubicSpline(np.r_[t,2*np.pi],np.r_[q,q[:1]],bc_type='periodic')

class Grid:
    def __init__(self,cap,s,t,a,baseN=1024):
        self.cap=cap;self.s=s;self.t=t;self.a=a
        base,self.p,_=cap.ref.data(cap.side,s,t)
        self.anchor=[y+a*v for y,v in zip(base,tangent(cap,s,t))]
        self.B=cap.basis(s,t)
        theta=np.arange(baseN)*2*np.pi/baseN
        init=cap.ref.data(cap.side,np.array([cap.T]),theta)[0]
        v=tangent(cap,np.array([cap.T]),theta)
        self.edge0=np.stack([init[k][0]+a*v[k][0] for k in [0,1,3]],axis=1)
        self.freq=np.fft.fftfreq(baseN,1/baseN);self.ret=np.abs(self.freq)<=160
        self.e=np.exp(1j*self.freq[self.ret,None]*t)
        width=.77*cap.T
        eta=np.clip((s-cap.T+width)/width,0,1)
        pol=np.array([[0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]])*np.array([1.,width,width**2])[:,None]
        self.rad=[np.stack([np.polynomial.polynomial.polyval(eta,np.polynomial.polynomial.polyder(c,j)) for c in pol],axis=1)/width**j for j in range(3)]
        ct=np.cos(np.minimum(s/cap.scale,np.pi/2));sh=s>cap.sphere
        ct[sh]=np.cos(cap.ref.pieces[cap.side].angle((s[sh]-cap.sphere)/cap.scale)[0]);self.pp=ct
        self.nd=self.B[0].shape[-1]
        self.db=self.reduced(self.B)

    def lifting(self,edge):
        spec=np.fft.fft(edge-self.edge0,axis=0)/len(edge);spec=spec[self.ret];freq=self.freq[self.ret]
        A=[np.einsum('hu,hqc,h->uqc',self.e,spec,(1j*freq)**j,optimize=True).real for j in range(3)]
        return [y+np.einsum('sq,uqc->suc',self.rad[i],A[j]) for y,(i,j) in zip(self.anchor,[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)])]

    def reduced(self,X):
        if X[0].ndim==4:p=self.p[:,None,None,None];pr=self.pp[:,None,None,None]
        else:p=self.p[:,None,None];pr=self.pp[:,None,None]
        a,b,aa,ab,bb=X[1],X[2]/p,X[3],(X[4]-pr*X[2]/p)/p,(X[5]+p*pr*X[1])/p**2
        return [x.reshape((-1,)+x.shape[2:]) for x in [a,b,aa,ab,bb]]

    def value(self,base,c,gradient=False):
        ref=self.reduced(base)
        a,b,*xx=[x+d@c for x,d in zip(ref,self.db)]
        D,C,*cc=self.db;e=old.dot(a,a);f=old.dot(a,b);g=old.dot(b,b)
        n=np.cross(a,b);det=old.dot(n,n);n/=np.sqrt(det)[:,None]
        G=np.column_stack([e,f,g]);H=np.column_stack([old.dot(n,x) for x in xx])
        residual=[e-1,f,g-1]
        if gradient:
            dG=np.stack([2*np.einsum('ai,ain->an',a,D),np.einsum('ai,ain->an',a,C)+np.einsum('ai,ain->an',b,D),
                         2*np.einsum('ai,ain->an',b,C)],axis=1)
            ns=np.einsum('ai,ain->an',n,D);nu=np.einsum('ai,ain->an',n,C)
            dH=np.stack([np.einsum('ai,ain->an',n,d)
                   -((g*old.dot(a,x)-f*old.dot(b,x))/det)[:,None]*ns
                   -((e*old.dot(b,x)-f*old.dot(a,x))/det)[:,None]*nu for d,x in zip(cc,xx)],axis=1)
            jac=[dG[:,0],dG[:,1],dG[:,2]]
        for sign in [-1,1]:
            ex,exy,ey=(sign*H-G/.35).T;di=(ex-ey)/2;ro=np.hypot(di,exy);ev=(ex+ey)/2+ro
            residual.append(.08*np.maximum(ev,0))
            if gradient:
                frac=di/np.maximum(ro,1e-20)
                w=np.stack([.5*(1+frac),exy/np.maximum(ro,1e-20),.5*(1-frac)],axis=1)
                jac.append(.08*(ev>0)[:,None]*np.einsum('ai,ain->an',w,sign*dH-dG/.35))
        return np.concatenate(residual),np.vstack(jac) if gradient else None

def test(ref,amp,deg,sec,out):
    caps=[old.Cap(ref,side,deg,sec) for side in [0,1]]
    work=[Grid(c,*old.coordinates(c),amp) for c in caps];N=work[0].nd
    X=np.zeros(2*N+7)
    def run(v,gradient):
        cy=Curve(ref,amp,v[-7:]);edges=[cy.edges(i) for i in [0,1]]
        base=[q.lifting(edge) for q,edge in zip(work,edges)]
        values=[q.value(b,v[i*N:(i+1)*N],gradient) for i,(q,b) in enumerate(zip(work,base))]
        result=np.concatenate([v[0] for v in values])
        if not gradient:return result,None,cy
        J=np.zeros((len(result),len(v)));nr=len(values[0][0]);J[:nr,:N]=values[0][1];J[nr:,N:2*N]=values[1][1]
        # One perturbation changes both boundary circles and both physical
        # fields, with the whole material inverse rebuilt at that perturbation.
        h=2e-5
        for j in range(7):
            vals=[]
            for sg in [-1,1]:
                z=v[-7:].copy();z[j]+=sg*h
                c2=Curve(ref,amp,z)
                vals.append(np.concatenate([q.value(q.lifting(c2.edges(i)),v[i*N:(i+1)*N],False)[0] for i,q in enumerate(work)]))
            J[:,2*N+j]=(vals[1]-vals[0])/(2*h)
        return result,J,cy
    history=[];damping=1e-6
    for it in range(15):
        r,J,cy=run(X,True);base=r@r;sc=np.linalg.norm(J,axis=0);sc=np.maximum(sc,1e-5)
        update=lstsq(np.vstack([J/sc,np.sqrt(damping)*np.eye(len(X))]),np.r_[-r,np.zeros(len(X))],cond=1e-11)[0]/sc
        accepted=False
        for mult in 2.**(-np.arange(12)):
            cand=X+mult*update
            if np.max(abs(cand[-7:]))>7:continue
            try:
                rr,_,trial=run(cand,False)
                if trial.maximum_k>4.:continue
            except (ValueError,ArithmeticError):continue
            if rr@rr<base*(1-1e-12):
                X=cand;accepted=True;break
        history.append([it,np.sqrt(base),np.max(abs(r)),cy.minimum_J,cy.maximum_k,float(mult),accepted])
        if not accepted:
            damping*=15
            if damping>.1:break
        else:damping=max(damping*.5,1e-8)
    cy=Curve(ref,amp,X[-7:])
    allstats=[]
    for i,cap in enumerate(caps):
        s,t=old.coordinates(cap,True);stats=[];sixes=[];edge=cy.edges(i)
        c=X[i*N:(i+1)*N]
        for ss in np.array_split(s,6):
            grid=Grid(cap,ss,t,amp);orig=grid.lifting(edge)
            Y=[y+b@c for y,b in zip(orig,grid.B)]
            stats.append(old.measured(Y,grid.p,i));sixes.append(np.stack(Y,axis=2))
        record={k:(min if k in ['support','area'] else max)(v[k] for v in stats) for k in stats[0]}
        allstats.append(record)
        np.savez_compressed(out/f'joint-h{amp:.5f}-d{deg}-side{i}.npz',amplitude=amp,s=s,theta=t,
                  six=np.concatenate(sixes),rim=edge,curve_controls=X[-7:],c=c,radial_knots=cap.radial.t,blocks=cap.blocks)
    row=dict(amplitude=amp,degrees=deg,sections=sec,cap_fields=allstats,curve=X[-7:].tolist(),
             cylinder=[cy.minimum_J,cy.maximum_k],history=history)
    print('JOINT_TWO_CAPS',json.dumps(row),flush=True)
    (out/f'joint-h{amp:.5f}-d{deg}.json').write_text(json.dumps(row,indent=2))
def main(out):
    out.mkdir(parents=True,exist_ok=True)
    ref=old.Reference()
    for a in [.0005,.002,.008,.016,.035,.060]:
        for deg,sec in [(2,2),(3,3)]:test(ref,a,deg,sec,out)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);main(p.parse_args().out)
