"""One closed inflected asymptotic line, a periodic transverse jet family,
and independent position derivatives on the resulting physical collars."""
import json
import math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.spatial import cKDTree


def unit(x):
    return x/np.linalg.norm(x,axis=-1,keepdims=True)


def derivative(x):
    freq=np.fft.fftfreq(len(x))*len(x)
    return np.fft.ifft((1j*freq).reshape((-1,)+(1,)*(x.ndim-1))*np.fft.fft(x,axis=0),axis=0).real


def primitive(d):
    f=np.fft.fftfreq(len(d))*len(d); f[0]=1
    h=np.fft.fft(d)/(1j*f); h[0]=0
    return np.fft.ifft(h).real


def skeleton(n):
    t=np.arange(n)*2*np.pi/n; c=np.cos(2*t); s=np.sin(2*t)
    def world(a,b,z):
        return np.column_stack([a*np.cos(t)-b*np.sin(t),a*np.sin(t)+b*np.cos(t),z])
    X=world(5+c,0*t,s); speed=np.sqrt(29+10*c+c*c)
    T=world(-2*s,5+c,2*c)/speed[:,None]
    R=world(-8*np.sin(t)*(5-c),-4*np.cos(t)*(4+c),6*np.cos(t)*(11-c))
    N=unit(R); E=np.cross(N,T)
    k=np.cos(t)*np.linalg.norm(R,axis=1)/speed**3
    tau=-6*(40-31*c+c*c)/(1553+427*c+23*c*c-3*c**3)
    return t,X,speed,T,E,N,k,tau


class ClosedJet:
    def __init__(self,n):
        t,X,w,T,E,N,k,tau=skeleton(n)
        self.t,self.X,self.w,self.T,self.E,self.N=t,X,w,T,E,N
        self.k,self.tau=k,tau
        self.ds=lambda u: derivative(u)/w.reshape((-1,)+(1,)*(u.ndim-1))
        f=-k
        self.f=f; self.fv=tau*tau-f*f
        ts=self.ds(tau); fs=self.ds(f)
        A=ts/(2*tau)
        self.A=A
        self.B=f/(2*tau)
        # J is the exact half-antiperiodic gauge up to Fourier quadrature.
        J=primitive(w*f*np.sqrt(abs(tau))/(2*tau))
        self.J=J
        self.scale=np.max(abs(J))
        u=J/self.scale
        base=(4*self.fv-16*f*f)*tau*tau
        r1=3*f*ts-2*tau*fs
        r2=self.ds(A)-A*A+self.fv+6*f*f
        r3=-r1/(4*tau*tau)
        self.R=[base,r1,r2,r3]
        # D=1-beta*u; l0=beta*sqrt(abs(tau))/(scale*D).
        # At each beta the source is a degree-three polynomial after multiplying by D^3.
        beta=np.array([-1.,-.35,.35,1.])
        basis=np.stack([u**j for j in range(4)],axis=1)
        cols=[]
        rhs=[]
        for b in beta:
            D=1-b*u
            a=b*np.sqrt(abs(tau))/self.scale
            numerator=r1*a*D**2+r2*a*a*D+r3*a**3
            cols.append(np.mean((w*D**3/tau**2)[:,None]*basis,axis=0))
            rhs.append(np.mean(w*numerator/tau**2))
        self.coeff=np.linalg.solve(cols,rhs)
        self.K2=base+basis@self.coeff
        self.cond=np.linalg.cond(cols)
        self.frame_errors=[float(np.max(abs(self.ds(T)-k[:,None]*E))),
                           float(np.max(abs(self.ds(E)+k[:,None]*T-tau[:,None]*N))),
                           float(np.max(abs(self.ds(N)+tau[:,None]*E))),
                           abs(float(np.sum(w*f/np.sqrt(abs(tau)))*2*np.pi/n))]

    def transverse(self,beta):
        tau=self.tau; f=self.f
        D=1-beta*self.J/self.scale
        l=(beta/self.scale)*np.sqrt(abs(tau))/D
        ls=self.A*l+self.B*l*l
        m1=ls-2*f*tau
        n1=self.ds(tau)+f*l
        R=self.R[0]+l*(self.R[1]+l*(self.R[2]+l*self.R[3]))
        density=self.w*D**3*(R-self.K2)/(2*tau**2)
        # Constant of the next transverse datum chosen zero in mean-primitive gauge.
        l1=tau/D**3*primitive(density)
        l1s=self.ds(l1)
        m2=-f*ls+l1s-2*self.fv*tau-2*f*m1
        r1=2*tau*self.ds(l)-(tau*0+self.ds(tau))*l-f*l*l
        r2=2*tau*l1s-(2*self.ds(tau)+3*f*l)*l1-R+self.K2
        # Reflection t -> pi-t interchanges signs of all odd transverse jets.
        # Its next compatibility condition is an odd integral for every beta.
        t_s=self.ds(tau); fv=self.fv; f2=2*f**3-6*f*tau*tau
        n2=self.ds(m1)-f*t_s+f*(l1-n1)+fv*l
        m3base=-2*f*l1s+(2*f*f-tau*tau)*ls-2*f*m2-4*fv*m1-2*f2*tau
        n3base=self.ds(m2)-2*f*self.ds(m1)+(2*f*f-tau*tau)*t_s-f*n2+2*fv*(l1-n1)+f2*l
        residual=l*n3base+3*l1*n2-2*tau*m3base-6*m1*m2
        H2=abs(tau)**1.5/D**4
        density2=self.w*residual/(2*tau*H2)
        l2=H2*primitive(density2)
        m3=m3base+self.ds(l2)
        n3=n3base+f*l2
        gauss3=l*n3+3*l1*n2+3*l2*n1-2*tau*m3-6*m1*m2
        return l,l1,l2,m1,m2,m3,[float(np.max(abs(r1))),float(np.max(abs(r2))),
                                 float(np.mean(density)*2*np.pi),
                                 float(np.max(abs(gauss3))),float(np.mean(density2)*2*np.pi)]

    def fourth_gauss(self,beta,l2_shift):
        # This is a new periodic solvability test, not a claim of exact
        # extension: the previously free homogeneous l_vv coefficient is
        # allowed to respond while the common curvature fourth derivative is zero.
        ts=self.tau; f=self.f; D=1-beta*self.J/self.scale
        l0,l1,l2,*_=self.transverse(beta)
        l2=l2+l2_shift*abs(ts)**1.5/D**4
        l=[l0,l1,l2,0*f,0*f]; M=[ts]; N=[0*f]
        P=[1+0*f,f,ts**2,-3*f*ts**2,ts**4-8*f*f*ts**2-self.K2]
        Q=[1+0*f]
        for j in range(1,4):
            Q.append(-sum(math.comb(j,i)*P[i]*Q[j-i] for i in range(1,j+1)))
        F=[sum(math.comb(j,i)*P[i+1]*Q[j-i] for i in range(j+1)) for j in range(4)]
        for j in range(4):
            M.append(sum(math.comb(j,i)*(Q[i]*self.ds(l[j-i])-2*F[i]*M[j-i]) for i in range(j+1)))
            N.append(sum(math.comb(j,i)*(Q[i]*self.ds(M[j-i])+F[i]*(l[j-i]-N[j-i])) for i in range(j+1)))
        G4=sum(math.comb(4,i)*(l[i]*N[4-i]-M[i]*M[4-i]) for i in range(5))
        H3=ts*ts/D**5
        return float(2*np.pi*np.mean(self.w*G4/(2*ts*H3)))

    def physical(self,beta,vgrid):
        u=self.t; tau=self.tau; l,l1,l2,m1,m2,m3,errs=self.transverse(beta)
        init=np.stack([self.X,self.E,self.T,self.N])
        def ode(v,packed):
            _,E,T,N=packed.reshape(init.shape)
            A=(l+v*l1+v*v*l2/2)[:,None]
            B=(tau+v*m1+v*v*m2/2+v**3*m3/6)[:,None]
            return np.stack([E,A*N,B*N,-A*E-B*T]).ravel()
        midpoint=len(vgrid)//2
        sols=[]
        for grid in (vgrid[midpoint::-1],vgrid[midpoint:]):
            sol=solve_ivp(ode,(0,grid[-1]),init.ravel(),t_eval=grid,method='DOP853',
                          atol=4e-12,rtol=1e-11)
            if not sol.success: raise ArithmeticError(sol.message)
            sols.append(sol.y.T.reshape((-1,)+init.shape))
        y=np.concatenate([sols[0][:0:-1],sols[1]])
        X=y[:,0]; V=y[:,1]; frameN=y[:,3]; dv=vgrid[:,None,None]
        vv=(l[None,:,None]+dv*l1[None,:,None]+dv**2*l2[None,:,None]/2)*frameN
        xs=np.stack([self.ds(v) for v in X])
        xss=np.stack([self.ds(v) for v in xs])
        xvs=np.stack([self.ds(v) for v in V])
        W=np.stack([X,V,xs,vv,xvs,xss],axis=2)
        # Positive at v=0 because T cross E is N.
        normal=unit(np.cross(xs,V))
        P=(1+self.f[None,:]*dv[:,:,0]+tau[None,:]**2*dv[:,:,0]**2/2
           -self.f[None,:]*tau[None,:]**2*dv[:,:,0]**3/2
           +(tau**4-8*self.f**2*tau**2-self.K2)[None,:]*dv[:,:,0]**4/24
           +(-3*self.f*self.K2-15*self.f*tau**4)[None,:]*dv[:,:,0]**5/120)
        G=np.einsum('...ki,...ji->...kj',W[:,:,1:3],W[:,:,1:3])
        Grel=G.copy();Grel[:,:,0,1]/=P;Grel[:,:,1,0]/=P;Grel[:,:,1,1]/=P*P
        ev=np.linalg.eigvalsh(Grel)
        ng=np.einsum('...qi,...i->...q',W[:,:,3:],normal)
        detg=G[:,:,0,0]*G[:,:,1,1]-G[:,:,0,1]**2
        H=(ng[:,:,0]*G[:,:,1,1]-2*ng[:,:,1]*G[:,:,0,1]+ng[:,:,2]*G[:,:,0,0])/(2*detg)
        K=(ng[:,:,0]*ng[:,:,2]-ng[:,:,1]**2)/detg
        rad=np.sqrt(np.maximum(0,H*H-K))
        return W,normal,P,ev,H,rad,errs


def global_samples(X,N,r):
    Y=X.reshape(-1,3); n=N.reshape(-1,3)
    C=Y+r*n; D=Y-r*n
    ty=cKDTree(Y); td=cKDTree(D)
    # Includes the touching foot of each analytic comparison sphere.
    vals=[float(np.min(ty.query(C)[0])-r),float(np.min(ty.query(D)[0])-r),
          float(np.min(td.query(C)[0])-2*r)]
    return vals


def main():
    widths=[.10,.30,.60,1.2,1.8]
    vgrid=np.linspace(-1.8,1.8,73)
    betas=[-.68,-.35,0.,.35,.68]
    retained={}
    records=[]
    for n in (128,256):
        j=ClosedJet(n)
        rows=[]; fields={}
        for b in betas:
            fields[b]=j.physical(b,vgrid)
        for b in betas:
            W,N,P,ev,H,R,err=fields[b]
            stat=[]
            for width in widths:
                ind=abs(vgrid)<width+1e-7; Y=W[ind,:,0]; nn=N[ind]
                y0=fields[0.][0][ind,:,0]; Dsafe=2*np.max(np.linalg.norm(y0,axis=2))
                pos=np.linalg.norm(Y-y0,axis=2)
                stat.append(dict(width=width,Gram=[float(np.min(ev[ind])),float(np.max(ev[ind]))],
                                 abs_curvature=float(np.max(abs(H[ind])+R[ind])),
                                 fixed_g_minP=float(np.min(P[ind])),initial_enclosing_D=float(Dsafe),
                                 registered_max=float(np.max(pos)),true_sampled_balls=global_samples(Y,nn,Dsafe/10)))
            rows.append(dict(beta=b,closed_equations=err,measurements=stat))
            if n==256:
                retained['W_'+str(b)]=W
                retained['N_'+str(b)]=N
        rec=dict(n=n,period=float(np.mean(j.w)*2*np.pi),Jscale=float(j.scale),
                 K2coeff=j.coeff.tolist(),moment_cond=float(j.cond),frame_errors=j.frame_errors,
                 signed_k=[float(j.k.min()),float(j.k.max())],tau=[float(j.tau.min()),float(j.tau.max())],rows=rows)
        next_moments=[]
        for b in np.linspace(-.70,.70,15):
            v0=j.fourth_gauss(b,0.)
            v1=j.fourth_gauss(b,1.)
            response=v1-v0
            correction=-v0/response if abs(response)>1e-8*max(1,abs(v0)) else None
            next_moments.append(dict(beta=float(b),zero_shift=v0,response=response,
                 correction=correction,independent_after=(j.fourth_gauss(b,correction) if correction is not None else None)))
        rec['next_common_K4_zero_periods']=next_moments
        records.append(rec)
    retained['v']=vgrid; retained['t']=j.t; retained['P']=fields[0.][2]
    retained['J']=j.J;retained['Kvv']=j.K2
    np.savez_compressed('whole-inflected-spine-and-five-actual-collar-six-jets.npz',**retained)
    with open('whole-periodic-characteristic-data-and-physical-windows.json','w') as f:
        json.dump(records,f,indent=2)
    print(json.dumps(records,indent=2))


if __name__=='__main__': main()
