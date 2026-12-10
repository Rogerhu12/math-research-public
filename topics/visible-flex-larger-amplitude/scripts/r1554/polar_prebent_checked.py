"""Finite Darboux continuation between known isometric, genuinely pre-bent polar endpoints.
The original polar_resonance.py module is required byte-for-byte. No call to its main().
"""
import json,os
from pathlib import Path
import numpy as np
from scipy.linalg import lstsq
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_simpson
from polar_resonance import F1,F2,R,omega,alpha,m,anorm,afield,rd,data,harmonic_slack,C

b=7/20
eps=5/4
separation=3/2
sigma=R*np.sqrt(C/harmonic_slack(b))/12
def dot(v,w):return np.sum(v*w,axis=-1)
def outer(v,w):return v[..., :,None]*w[...,None,:]
def stack(x,y):return np.stack((x,y),axis=-1)
def symmetric(a,b1,c):
    return np.stack((stack(a,b1),stack(b1,c)),axis=-2)
def adj(a):return symmetric(a[...,1,1],-a[...,0,1],a[...,0,0])
def contract(a,b1):return np.sum(a*b1,axis=(-2,-1))
def apot(r):
    x=np.log(r);h=alpha+1
    return sum(c*np.real(np.expm1((h+1j*k*omega)*x)/(h+1j*k*omega))
               for k,c in ((0,3/8),(2,-1/2),(4,1/8)))/anorm
class Chart:
    def __init__(self,rr,qq,jmax,kmax):
        self.r=rr;self.q=qq;self.shape=rr.shape
        r=rr.ravel();q=qq.ravel()
        f,fr,fq,l,n,h=data(r,q,b,sigma)
        a=apot(r);ar,arr=afield(r)
        self.grada=stack(ar,0*ar);self.hessa=symmetric(arr,0*ar,ar/r)
        self.gradf=stack(fr,fq);self.hessf=symmetric(l,n,h)
        self.hplus=f+eps*a;self.a=a
        self.dplus=self.gradf+eps*self.grada
        zz=0*r;vh=0j*r
        for j,fn,d in ((m,F1,sigma),(2*m,F2,sigma*b)):
            fv=d*fn(r);fp=d*fn(r,1)
            zz+=ar*fp*np.sin(j*q)/j
            fac=ar*(j*j*fv-r*fp)/(j*j-1)
            vh+=fac*(-np.cos(j*q)+1j*np.sin(j*q)/j)*np.exp(1j*q)
        self.realxy=r*np.exp(1j*q)+eps*vh
        self.otherxy=r*np.exp(1j*q)-eps*vh
        J=np.array([[0.,-1.],[1.,0.]])
        A=np.eye(2)+eps*zz[:,None,None]*J-eps*outer(self.grada,self.gradf)
        self.detA=np.linalg.det(A)
        if np.min(self.detA)<=1e-8:raise ValueError("Initial projected chart fails")
        self.inv=np.linalg.inv(A);at=A.transpose(0,2,1)
        self.gram=at@A+outer(self.dplus,self.dplus)
        self.pgh,self.phh=self.convert(self.dplus,self.hessf+eps*self.hessa)
        self.G=1+dot(self.pgh,self.pgh);self.D=np.linalg.det(self.phh);self.Cof=adj(self.phh)
        self.dg=[];self.H=[];self.material=[]
        self.add(-2*eps*self.grada,-2*eps*self.hessa)
        for j in range(jmax):
            val,dr,drr=rd(j,r)
            for k in range(kmax+1):
                n=m*k;co=np.cos(n*q);si=np.sin(n*q)
                self.add(stack(dr*co,-n*val*si/r),
                         symmetric(drr*co,-n*(dr-val/r)*si/r,(dr-n*n*val/r)*co/r))
        self.dg=np.array(self.dg);self.H=np.array(self.H);self.material=np.array(self.material)
        self.lin=np.einsum('pij,kpij->kp',self.Cof,self.H)
        self.U=np.einsum('pi,kpi->kp',self.pgh,self.dg)
    def convert(self,du,H):
        it=self.inv.transpose(0,2,1);v=np.einsum('pij,pj->pi',it,du)
        mid=H+eps*dot(v,self.grada)[:,None,None]*self.hessf+eps*dot(v,self.gradf)[:,None,None]*self.hessa
        return v,it@mid@self.inv
    def add(self,du,H):
        gp,hp=self.convert(du,H);self.dg.append(gp);self.H.append(hp);self.material.append(du)
    def residual(self,eta,coef,jac=False):
        c=np.r_[eta,coef]
        v=np.tensordot(c,self.dg,axes=1);H=np.tensordot(c,self.H,axes=1)
        l=c@self.lin;u=c@self.U
        residual=(1-u)*l+self.G*np.linalg.det(H)+self.D*dot(v,v)
        cone=1-u-np.sqrt(self.G*dot(v,v))
        if not jac:return residual,cone
        deriv=(1-u)*self.lin[1:]-l*self.U[1:]
        deriv+=self.G*np.einsum('pij,kpij->kp',adj(H),self.H[1:])
        deriv+=2*self.D*np.einsum('pi,kpi->kp',v,self.dg[1:])
        return residual,cone,deriv.T
    def curv(self):
        a=self.phh;v=self.pgh
        H=((1+v[:,1]**2)*a[:,0,0]-2*v[:,0]*v[:,1]*a[:,0,1]+(1+v[:,0]**2)*a[:,1,1])/(2*self.G**1.5)
        return float(np.max(abs(H)+np.sqrt(np.maximum(0.,H**2-self.D/self.G**2))))
    def develop(self,eta,coef):
        r=self.r[:,0];q=self.q[0];nr,nq=self.shape;c=np.r_[eta,coef]
        d=self.dplus+np.tensordot(c,self.material,axes=1)
        k=self.gram-outer(d,d)
        E=k[:,0,0].reshape(self.shape);B=(self.r.ravel()*k[:,0,1]).reshape(self.shape)
        dtk=np.linalg.det(k).reshape(self.shape)
        if min(float(E.min()),float(dtk.min()))<=1e-12:return dict(admissible=False,min_det=float(dtk.min()))
        sr=np.sqrt(E);re=B/sr;im=self.r*np.sqrt(dtk)/sr
        freq=np.fft.fftfreq(nq,1/nq)
        def dtheta(z):return np.fft.ifft(np.fft.fft(z,axis=1)*(1j*freq),axis=1)
        beta_r=(CubicSpline(r,re,axis=0)(r,1)-dtheta(sr).real)/im
        beta=q[None,:]+cumulative_simpson(beta_r,x=r,axis=0,initial=0.)
        ur=sr*np.exp(1j*beta)
        U=np.exp(1j*q)[None,:]+cumulative_simpson(ur.real,x=r,axis=0,initial=0.)+1j*cumulative_simpson(ur.imag,x=r,axis=0,initial=0.)
        uq=dtheta(U)/self.r
        d=d.reshape(nr,nq,2);target=self.gram.reshape(nr,nq,2,2)
        Rh=abs(ur)**2+d[:,:,0]**2;Sh=(ur.conj()*uq).real+d[:,:,0]*d[:,:,1]
        Th=abs(uq)**2+d[:,:,1]**2
        den=np.sqrt(target[:,:,0,0]*target[:,:,1,1])
        G=float(max(np.max(abs(Rh/target[:,:,0,0]-1)),np.max(abs(Sh-target[:,:,0,1])/den),np.max(abs(Th/target[:,:,1,1]-1))))
        endre=None
        if eta in (0.,1.):endre=float(np.max(abs(U-(self.realxy if eta==0 else self.otherxy).reshape(self.shape))))
        return dict(admissible=True,min_det=float(dtk.min()),true_three_Gram=G,right_rigid=float(np.max(abs(U[-1]-R*np.exp(1j*q)))),known_endpoint_xyz=endre)

def solve(instance,eta,start,budget):
    c=start.copy();acc=0
    for it in range(budget):
        y,cone,M=instance.residual(eta,c,True);cost=float(y@y)
        ns=np.maximum(np.linalg.norm(M,axis=0),1e-13)
        step=lstsq(M/ns,-y,cond=2e-10,lapack_driver='gelsd')[0]/ns
        accepted=False
        for fac in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
            cand=c+fac*step;z,cm=instance.residual(eta,cand)
            if cm.min()>2e-8 and z@z<cost*(1-2e-12):
                c=cand;acc+=1;accepted=True;break
        if not accepted:break
    return c,acc

def go(nr,nq,j,k):
    r=1+(R-1)*(1-np.cos(np.pi*(np.arange(nr)+.5)/nr))/2
    q=2*np.pi*(np.arange(nq)+.17)/nq
    tr=Chart(*np.meshgrid(r,q,indexing='ij'),j,k)
    r2=np.linspace(1,R,2*nr+1);q2=2*np.pi*np.arange(2*nq)/int(2*nq)
    held=Chart(*np.meshgrid(r2,q2,indexing='ij'),j,k)
    first=held.hplus.reshape(held.shape);rad=np.abs(held.realxy).max()
    out=dict(nr=nr,nq=nq,j=j,k=k,initial_graph_C=held.curv(),initial_det_xy=float(held.detA.min()),
             sampled_radial_max=float(rad),sampled_z_range=[float(first.min()),float(first.max())],phase=[])
    c=np.zeros(j*(k+1))
    for eta in [0.]+[i/8 for i in range(1,8)]+[1.]:
        if eta in (0.,1.):c=np.zeros_like(c);steps=0
        else:
            if min(tr.residual(eta,c)[1].min(),held.residual(eta,c)[1].min())<2e-8:
                c=np.zeros_like(c)
            c,steps=solve(tr,eta,c,9)
        raw,cone=held.residual(eta,c);diag=held.develop(eta,c)
        row=dict(eta=eta,steps=steps,held_pde=float(np.max(abs(raw))),min_cone=float(cone.min()),coef=float(np.linalg.norm(c)),**diag)
        if eta in (0.,1.) and (not diag.get('admissible') or diag['known_endpoint_xyz']>4e-4 or diag['true_three_Gram']>4e-3):
            raise ArithmeticError("Known exact endpoint horizontal development failed: "+str(diag))
        row['coefficients']=c.tolist()
        out['phase'].append(row)
    print('PREBENT',nr,nq,'C',out['initial_graph_C'],'det',out['initial_det_xy'],'PHASE',[(a['eta'],a.get('true_three_Gram'),a.get('right_rigid'),a['held_pde']) for a in out['phase']],flush=True)
    return out
def main():
    results=[go(*p) for p in ((28,40,6,3),(42,60,9,5))]
    out=dict(actual_input='F+=F+eps V, F-=F-eps V; fixed g_e, both known endpoints',
             eps=eps,copy_separation=separation,common_scale=sigma,b=b,omega=omega,alpha=alpha,R=R,
             original_periodic_module='4e776e0a657ed42cd43f32b61bba65f8a08c323c',runs=results)
    Path(os.environ['GLOBAL_RETURN']).write_text(json.dumps(out,separators=(',',':'),allow_nan=False)+'\n')

if __name__=='__main__':main()
