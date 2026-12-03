"""Eliminate sampled whole-shoulder Codazzi and its genuine cap/waist moments before fitting the one remaining Gauss equation."""
import numpy as np
from scipy.interpolate import BSpline

def convolution(y,degree,r,ry,reverse):
    """Affine nodal map with exact integration of the piecewise linear forcing in conformal latitude."""
    N=len(y);T=np.zeros((N,N));P=np.zeros(N);order=np.arange(N)
    if reverse:order=order[::-1]
    P[order[0]]=1.;n=degree
    coefficient=(2 if reverse else -2)*r*(ry+(-n if reverse else n)*r)
    for i,j in zip(order[:-1],order[1:]):
        step=abs(y[j]-y[i]);z=n*step
        if z<1.e-4:
            c=1-z/2+z*z/6-z**3/24
            b=.5-z/6+z*z/24-z**3/120
        else:c=-np.expm1(-z)/z;b=(1-c)/z
        decay=np.exp(-z);T[j]=decay*T[i];P[j]=decay*P[i]
        T[j,i]+=(c-b)*step*coefficient[i];T[j,j]+=b*step*coefficient[j]
    return T,P

class Half:
    def __init__(self,data,order=16,splines=12):
        self.data=data;H=data['H'];D=data['d'];b=data['b'];r=data['r'];y=data['y'];r2=r*r
        nr,N=H.shape;self.u=2*np.pi*np.arange(N)/N;self.pars=[]
        f=lambda m:np.fft.fft(m,axis=1)/N
        h=f(H);V=f(r2[:,None]*(D+1j*b-H));self.input_parity=float(max(np.max(abs(h.imag)),np.max(abs(V.imag))))
        self.base=np.zeros((3,nr,N));self.terms=[];self.n=0;self.moment=0.;self.least_singular=1.
        self.angular_tail=float(max(abs(h[:,N//2]).max(),abs(V[:,N//2]).max()))
        kn=np.r_[np.zeros(4),np.linspace(0,1,splines-2)[1:-1],np.ones(4)]
        yy=y/y[-1];R=BSpline(kn,np.eye(len(kn)-4),3)(yy)[:,1:-1]
        # The physical metric pastes only its radial two-jet. H is allowed distinct one-sided slopes.
        for cut in [.325,.45]:
            if data['t'][0]<cut<data['t'][-1]:
                loc=np.interp(cut,data['t'],yy)
                R=np.column_stack((R,np.maximum(0.,yy-loc)*(1-yy)))
        chi=np.sin(np.pi*y/y[-1])**2;chi[[0,-1]]=0.
        dy=np.gradient(y);ry=r*data['rprime']
        self.endpoint=[]
        for n in range(0,N//2,2):
            hn=h[:,n].real.copy();vp,pp=convolution(y,n,r,ry,False)
            offp=pp*V[0,n].real
            row=[vp[-1]];right=[V[-1,n].real-offp[-1]]
            if n:
                vm,pm=convolution(y,n,r,ry,True);offm=pm*V[-1,-n].real
                row.append(vm[0]);right.append(V[0,-n].real-offm[0])
            row=np.array(row);right=np.array(right);row_norm=np.linalg.norm(row,axis=1)
            if np.min(row_norm)<1.e-15:raise ArithmeticError('degenerate cap moment')
            mat=row/row_norm[:,None];rhs=right/row_norm
            shape=(chi/dy)[:,None]*mat.T
            scale=np.sqrt(np.diag(mat@shape));shape/=scale[None,:];mat/=scale[:,None];rhs/=scale
            mass=mat@shape;sigma=np.linalg.svd(mass,compute_uv=False)[-1]
            self.least_singular=min(self.least_singular,float(sigma))
            if sigma<1.e-9:raise ArithmeticError('unresolved two-end moments in mode '+str(n))
            add=shape@np.linalg.solve(mass,rhs-mat@hn);hn+=add
            B=R-shape@np.linalg.solve(mass,mat@R)
            self.moment=max(self.moment,float(max(abs(row@hn-right))),float(np.max(abs(row@B))))
            rP=(vp@hn+offp)/r2
            P=(vp@B)/r2[:,None]
            ca=np.cos(n*self.u);sa=np.sin(n*self.u)
            if n:
                rM=(vm@hn+offm)/r2;M=(vm@B)/r2[:,None]
                self.base[0]+=2*hn[:,None]*ca
                self.base[1]+=(2*hn+rP+rM)[:,None]*ca
                self.base[2]+=(rP-rM)[:,None]*sa
                hdir=2*B;ddir=2*B+P+M;bdir=P-M
            else:
                self.base[0]+=hn[:,None];self.base[1]+=(hn+rP)[:,None]
                hdir=B;ddir=B+P;bdir=0*B
            if n<=order:
                idx=slice(self.n,self.n+B.shape[1]);self.n=idx.stop
                self.terms.append((idx,ca,sa,hdir,ddir,bdir))
            self.endpoint.append((n,float(max(abs(add)))))
        self.nu=N;self.active=np.arange(N//4+1);self.w=np.full(len(self.active),np.sqrt(2.));self.w[[0,-1]]=1.
        self.sw=np.sqrt(np.gradient(data['s'])/np.mean(np.diff(data['s'])))
        self.sw[[0,-1]]/=np.sqrt(2.)
    def fields(self,x):
        H,d,b=self.base.copy()
        for i,cs,sn,A,B,C in self.terms:
            H+=(A@x[i])[:,None]*cs;d+=(B@x[i])[:,None]*cs;b+=(C@x[i])[:,None]*sn
        return H,d,b
    def residual(self,x,jac=False):
        full=self.fields(x);H,d,b=[u[:,self.active] for u in full];K=self.data['K'][:,None]
        q=np.hypot(d,b);g=H*H-d*d-b*b-K;p=abs(H)+q;on=p>3.84
        weight=self.sw[:,None]*self.w[None,:];fac=.55
        if not jac:return np.r_[(weight*g).ravel(),(fac*weight*np.maximum(0,p-3.84)).ravel(),.0001*x]
        J=np.zeros((2,*g.shape,self.n))
        for idx,cs,sn,A,B,C in self.terms:
            u=cs[self.active][None,:,None];v=sn[self.active][None,:,None]
            a=A[:,None,:]*u;bb=B[:,None,:]*u;cc=C[:,None,:]*v
            gd=2*(H[:,:,None]*a-d[:,:,None]*bb-b[:,:,None]*cc)
            pd=np.sign(H)[:,:,None]*a+(d[:,:,None]*bb+b[:,:,None]*cc)/np.maximum(q,1.e-13)[:,:,None]
            J[0,:,:,idx]=weight[:,:,None]*gd;J[1,:,:,idx]=(fac*weight*on)[:,:,None]*pd
        return np.vstack((J.reshape(-1,self.n),.0001*np.eye(self.n)))
    def diagnostics(self,x):
        H,d,b=self.fields(x);g=H*H-d*d-b*b-self.data['K'][:,None]
        peak=np.unravel_index(abs(g).argmax(),g.shape);a=H+d;c=H-d
        E=np.stack((a,b,c),axis=1)
        return dict(Gauss_max=float(np.max(abs(g))),Gauss_rms=float(np.sqrt(np.mean(g*g))),peak_t=float(self.data['t'][peak[0]]),
                    peak_v=float(self.u[peak[1]]),kappa_peak=float((abs(H)+np.hypot(d,b)).max()),
                    two_end_moment=self.moment,moment_min_singular=self.least_singular,input_D2_parity=self.input_parity,
                    omitted_nyquist=self.angular_tail,waist_II_error=float(np.max(abs(E[0]-self.data['II0']))),
                    cap_II_error=float(np.max(abs(E[-1]-self.data['capII']))),parameters=self.n,
                    gaussian_target_step_difference=self.data['max_radial_Gauss_FD_change'],
                    optional_one_sided_waist_Hy_difference=(float(np.max(abs(np.gradient(H,self.data['y'],axis=0,edge_order=2)[0]-
                        self.data['expected_one_sided_Hy']))) if 'expected_one_sided_Hy' in self.data else None),
                    physical_radius_third_derivative_at_waist=self.data.get('rthird_waist'))
