"""Whole closed Cartesian corrections in one fixed material chart and one fixed radial metric."""
import argparse
import hashlib
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BSpline
from scipy.linalg import solve
from monotone_closed import P, PARS, physical_spline, shell_row, waves, J, true_waist, profile

Q=.0006
HEIGHT=.18
B=1e-5
EXPECTED='2590c2f2910616d82a3b7b2c98e8c29a4dd2680b297fd9970d012c25f85f2fd5'


def digest(c):
    return hashlib.sha256(c.astype('<f8').tobytes()).hexdigest()


def gate(y):
    t=np.clip((y-.32)/.14,0,1)
    return t**3*(10-15*t+6*t*t),30*t*t*(1-t)**2/.14


def basis(u,modes):
    a=[]
    b=[]
    c=[]
    for m in range(0,3*modes+1,3):
        for j in range(3):
            if m==0 and j==1:
                continue
            jets=[]
            az=int(j==1)
            for d in range(3):
                v=np.zeros((len(u),3))
                phase=m*u+d*np.pi/2
                v[:,j]=(np.sin(phase) if az else np.cos(phase))*m**d
                jets.append(v)
            A,H,D=jets
            a.append(A)
            b.append(H+J(A))
            c.append(D+2*J(H)+J(J(A)))
    return [np.stack(v,axis=-1) for v in (a,b,c)]


class FixedChart:
    def __init__(self,sp,refnu):
        self.sp=sp
        self.n=refnu
        self.u=2*np.pi*np.arange(refnu)/refnu
        self.win=self.window(self.u)
        self.k=np.arange(refnu//2+1)
        def tangent(y,unused):
            ph,ell,_=profile(y,PARS)
            return ell*np.array([np.sin(ph),np.cos(ph)])
        self.rz=solve_ivp(tangent,(0,1),[P,HEIGHT],method='DOP853',rtol=4e-14,
                          atol=1e-14,max_step=1/512,dense_output=True).sol

    def window(self,u):
        cf=self.sp(0)*np.array([Q]*3+[Q*Q]*3)
        x,v=waves(cf,u,0),waves(cf,u,1)
        x[:,0]+=P
        old=(x,v+J(x),waves(cf,u,2)+2*J(v)+J(J(x)))
        return [a-b for a,b in zip(true_waist(u,B),old)]

    def reference(self,y,u,W,eva):
        r,z=self.rz(y)
        field=lambda v,b:shell_row(self.sp,PARS,Q,y,v,r,z,b)
        xr,xy,xu,_,xyu,_=field(self.u,self.win)
        speed=np.linalg.norm(xu,axis=1)
        vy=np.sum(xyu*xu,axis=1)/speed
        vals=np.column_stack((speed,vy))
        coeff=np.fft.rfft(vals,axis=0)/self.n
        a,ap=coeff[0].real
        ip=coeff.copy()
        ip[0]=0
        ip[1:]/=(1j*self.k[1:,None])
        primitive=np.fft.irfft(ip*self.n,n=self.n,axis=0)
        primitive-=primitive[0].copy()
        ur=self.u+primitive[:,0]/a
        uyr=(ap*self.u+primitive[:,1]-ap*ur)/a
        material=xy-(uyr*a/speed)[:,None]*xu
        ebar=np.mean(np.sum(material*material,axis=1)*speed/a)
        w,wp=gate(y)
        sv=(eva@coeff).real
        primitive=(eva@ip).real
        source=np.sum(ip[1:-1]*2,axis=0).real+ip[-1].real
        primitive-=source
        vv=u+primitive[:,0]/a
        vy=(ap*u+primitive[:,1]-ap*vv)/a
        uv=1+w*(sv[:,0]/a-1)
        uy=wp*(vv-u)+w*vy
        ell=profile(y,PARS)[1]
        E=(1-w)*ell**2+w*ebar
        G=(1-w)*r*r+w*a*a
        return field(u,W),E,G,uy/uv,1/uv


class Grid:
    def __init__(self,field,spline,spans,modes,ny,nu,sy,su):
        u=2*np.pi*(np.arange(nu)+su)/nu
        self.y=np.unique(np.r_[(np.arange(ny)+sy)/ny,0,.32,.4,.46,.5,301/384,1])
        self.w=basis(u,modes)
        self.rad=[spline(self.y,nu=j)[:,3:-3] for j in range(3)]
        self.shape=(self.rad[0].shape[1],self.w[0].shape[-1])
        W=field.window(u)
        eva=np.exp(1j*u[:,None]*field.k[None,:])
        eva[:,1:-1]*=2
        self.data=[field.reference(y,u,W,eva) for y in self.y]
        self.u=u

    def evaluate(self,ctrl,jac=False):
        wa,wb,wc=self.w
        curve=0.
        worst=(0.,0.,0.)
        inner=0.
        uncurved=0.
        residual=[]
        rows=[]
        localnorm=[]
        for i,(physical,E,G,hy,hu) in enumerate(self.data):
            y=self.y[i]
            R,R1,R2=[z[i] for z in self.rad]
            x0,xy,xu,xyy,xyu,xuu=physical
            p,p1,p2=[a@ctrl for a in (R,R1,R2)]
            x0=x0+wa@p
            xy=xy+wa@p1
            xu=xu+wb@p
            xyy=xyy+wa@p2
            xyu=xyu+wb@p1
            xuu=xuu+wc@p
            A,Bw=xy-hy[:,None]*xu,hu[:,None]*xu
            dot=lambda q,w:np.sum(q*w,axis=1)
            e=dot(A,A)/E-1
            f=dot(A,Bw)/np.sqrt(E*G)
            g=dot(Bw,Bw)/G-1
            v=(np.abs(e+g)+np.hypot(e-g,2*f))/2
            j=np.argmax(v)
            if v[j]>worst[0]:
                worst=(v[j],y,self.u[j])
            if y<.4:
                inner=max(inner,v.max())
            if y<=.32:
                uncurved=max(uncurved,v.max())
            v1,v2,v3=dot(xy,xy),dot(xy,xu),dot(xu,xu)
            det=v1*v3-v2*v2
            normal=np.cross(xy,xu)/np.sqrt(det)[:,None]
            l,m,n=(dot(normal,z) for z in (xyy,xyu,xuu))
            tr=(v3*l+v1*n-2*v2*m)/det
            kp=(abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*(l*n-m*m)/det)))/2
            curve=max(curve,kp.max())
            residual.append(np.stack([e,np.sqrt(2)*f,g],axis=1).ravel())
            localnorm.append(v)
            if jac:
                aw,ad,bw,bd=[np.einsum('uc,uck->uk',a,b) for a,b in ((A,wa),(A,wb),(Bw,wa),(Bw,wb))]
                rad=R[None,:,None]
                der=R1[None,:,None]
                J0=2/E*(der*aw[:,None,:]-rad*(hy[:,None]*ad)[:,None,:])
                J1=np.sqrt(2/(E*G))*(der*bw[:,None,:]+rad*(hu[:,None]*ad-hy[:,None]*bd)[:,None,:])
                J2=2/G*rad*(hu[:,None]*bd)[:,None,:]
                rows.append(np.stack([J0,J1,J2],axis=1).reshape(-1,ctrl.size))
        return worst,inner,uncurved,curve,np.concatenate(residual),np.concatenate(localnorm),np.vstack(rows) if jac else None


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--spans',type=int,default=32)
    p.add_argument('--modes',type=int,default=6)
    p.add_argument('--iters',type=int,default=4)
    p.add_argument('--refnu',type=int,default=768)
    p.add_argument('--output')
    args=p.parse_args()
    sp,ends=physical_spline(PARS,output=True)
    assert digest(sp.c)==EXPECTED
    field=FixedChart(sp,args.refnu)
    knots=np.r_[np.zeros(6),np.arange(1,args.spans)/args.spans,np.ones(6)]
    spline=BSpline(knots,np.eye(len(knots)-6),5)
    fit=Grid(field,spline,args.spans,args.modes,89,47,.41,.23)
    audit=Grid(field,spline,args.spans,args.modes,157,71,.317,.731)
    ctrl=np.zeros(fit.shape)
    for it in range(args.iters+1):
        A=fit.evaluate(ctrl,jac=it<args.iters)
        C=audit.evaluate(ctrl)
        print('step',it,'ctrl',digest(ctrl),'fit',A[:4],'check',C[:4],flush=True)
        if it==args.iters:
            break
        peak=max(A[0][0],C[0][0])
        J0=A[-1]
        accepted=False
        for base,lambda0 in ((.15,.001),(.035,.002),(.35,.006)):
            weight=np.sqrt(base+(A[5]/peak)**2)
            ww=np.repeat(weight,3)
            Jw=J0*ww[:,None]
            resid=A[4]*ww
            norm=np.maximum(np.linalg.norm(Jw,axis=0),1e-9)
            Jw/=norm[None,:]
            H=Jw.T@Jw
            H.flat[::H.shape[0]+1]+=lambda0**2
            direction=solve(H,-Jw.T@resid,assume_a='pos')/norm
            direction=direction.reshape(ctrl.shape)
            direction*=min(1.,.0015/max(np.max(abs(direction)),1e-30))
            for frac in (1.,.5,.25,.125,.0625,.03125):
                tmp=ctrl+frac*direction
                aa=fit.evaluate(tmp)
                cc=audit.evaluate(tmp)
                if max(aa[0][0],cc[0][0])<peak*(1-1e-6) and max(aa[3],cc[3])<7.45:
                    print('accepted',base,lambda0,frac,'max XYZ controls',np.max(abs(tmp)),flush=True)
                    ctrl=tmp
                    accepted=True
                    break
            if accepted:
                break
        if not accepted:
            print('no admissible descent',flush=True)
            break
    if args.output:
        np.savez(args.output,control=ctrl,knots=knots,modes=args.modes,source=EXPECTED)


if __name__=='__main__':
    main()
