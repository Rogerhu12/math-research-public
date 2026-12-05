"""Fit the remaining two metric components of the shortened material annulus after matching the two complete latitude densities. Integrate the resulting actual spatial frame and recover six derivatives of the realized map."""
import argparse
import json
import time
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.integrate import solve_ivp
from scipy.interpolate import BSpline
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation

import r939_move_the_entire_intrinsically_positive_polar_disk_rigidly_and_rebuild_the_shortened_mixed_curvature_bridge_from_its_two_actual_material_frames as body
import r938_restore_the_prescribed_circumference_on_complete_physical_latitudes_using_positive_chord_densities_and_their_actual_radial_two_jets as circ

base=body.base;arc=body.arc;g=body.g;disk=body.disk;TAU=body.TAU
Jet=circ.Jet
unit=lambda q:q/np.maximum(1.e-12,np.linalg.norm(q,axis=-1))[...,None]
col=lambda q:q[...,None]
dot=lambda a,b:np.sum(a*b,axis=-1)

class Model:
    L=1.
    def p(self,x):return 1.,0.,0.


class Ring:
    def __init__(self,W,u):
        # An odd trigonometric interpolant of the physical position and its
        # two radial derivatives defines a single twice differentiable field.
        self.shift=u[0]
        self.k=np.arange(len(u)//2+1)
        self.coefficients=np.fft.rfft(W[[0,1,3]],axis=1)/len(u)
        self.center=np.mean(W[[0,1,3]],axis=1)
    def evaluate(self,x,u):
        phase=np.exp(1j*np.outer(u-self.shift,self.k));out=[]
        for k,m in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
            ft=self.coefficients[k]*(1j*self.k[:,None])**m
            out.append(2*np.real(phase@ft)-np.real(ft[0]))
        return np.stack(out)


def change(R0,R,x,u,amplitude):
    # Polygon uses the six jets of one smooth angular interpolant. Separate
    # material levels may have nonconstant speed on both true rim curves.
    m=len(R.k)*2-1;p0=circ.Polygon(R0,Model(),x,m);p=circ.Polygon(R,Model(),x,m)
    a=p0.angular(u,Jet(1.)).a
    a[0]%=TAU
    lo=np.zeros(len(u));hi=lo+TAU;v=u%TAU
    for it in range(30):
        z=p.angular(v,Jet(1.)).a;err=z[0]-a[0]
        if np.max(abs(err))<2.e-13:break
        if np.min(z[2])<=0:raise ArithmeticError('Source angular density is not positive')
        lo=np.where(err<0,v,lo);hi=np.where(err>0,v,hi);cand=v-err/z[2]
        v=np.where(abs(err)<1.e-13,v,np.where((cand>lo)&(cand<hi),cand,.5*(lo+hi)))
    z=p.angular(v,Jet(1.)).a
    if max(abs(z[0]-a[0]))>8.e-12:raise ArithmeticError('Unresolved angular density inverse')
    vx=(a[1]-z[1])/z[2];vu=a[2]/z[2]
    vxx=(a[3]-z[3]-2*z[4]*vx-z[5]*vx*vx)/z[2]
    vxu=(a[4]-(z[4]+z[5]*vx)*vu)/z[2];vuu=(a[5]-z[5]*vu*vu)/z[2]
    # Interpolate a positive degree-one label with the identity for finite
    # amplitudes, retaining its true x and u derivatives.
    inv=Jet(u,0.,1.)+amplitude*(Jet(v,vx,vu,vxx,vxu,vuu)-Jet(u,0.,1.))
    P=Jet(p.p[0],p.p[1],0.,p.p[2]);P0=Jet(p0.p[0],p0.p[1],0.,p0.p[2]);scale=1+amplitude*(P0/P-1)
    V=R.evaluate(x,inv.a[0]);v,vx,vu,vxx,vxu,vuu=inv.a
    for j in range(3):
        f,dx,du,xx,xu,uu=V[:,:,j].copy()
        g=Jet(f,dx+du*vx,du*vu,xx+2*xu*vx+uu*vx*vx+du*vxx,
              (xu+uu*vx)*vu+du*vxu,uu*vu*vu+du*vuu)
        center=Jet(np.full(len(u),R.center[0,j]),R.center[1,j],0.,R.center[2,j])
        V[:,:,j]=(center+scale*(g-center)).a
    return V,[min(vu),p.p[0]/p0.p[0]]


class Registered:
    def __init__(self,rims,world,source,angular,amplitude):
        self.rims=rims;self.world=world;self.src=source;self.u=TAU*(np.arange(angular)+.281)/angular
        assert angular%2==1
        self.amp=amplitude;self.cached={};self.logs=[]
    def read(self,x,u,W):
        X=self.rims.read(self.world,x,u,W)
        rows=(x>self.rims.lo)&(x<self.rims.hi)
        ids=np.flatnonzero(rows);xx=x[rows]
        xxneed=np.array([a for a in xx if float(a) not in self.cached])
        if len(xxneed):
            reference=self.src.read(xxneed,self.u);current=self.rims.read(self.world,xxneed,self.u,reference)
            for j,s in enumerate(xxneed):self.cached[float(s)]=[Ring(z[:,j],self.u) for z in (reference,current)]
        for i,s in zip(ids,xx):
            # The coherent interpolant is only used on the interior. The
            # window glues its full Cartesian two-jet back to the actual rims.
            span=self.rims.span
            a=self.rims.lo+.003*span;d=self.rims.hi-.003*span
            w=circ.gate(s,a,a+.10*span,d-.10*span,d,1.)
            if w.a[0]==0.:continue
            R0,R=self.cached[float(s)]
            Y,trace=change(R0,R,s,u,self.amp)
            self.logs.append(trace)
            for j in range(3):
                old=Jet.array(X[:,i,:,j].copy());new=Jet.array(Y[:,:,j])
                X[:,i,:,j]=(old+w*(new-old)).a
        return X

def matrix(omega):
    a,b,c=omega.T;n=0*a
    return np.stack((n,-c,b,c,n,-a,-b,a,n),axis=-1).reshape(-1,3,3)


class Velocity:
    def __init__(self,x,V,W,rims,count):
        self.lo,self.hi=rims.lo,rims.hi;kk=np.linspace(self.lo,self.hi,count)
        self.knots=np.r_[np.full(3,self.lo),kk,np.full(3,self.hi)]
        self.spline=BSpline(self.knots,np.eye(len(self.knots)-4),3)
        self.B=self.basis(x);self.X,self.T,self.U=V[:3];T,U=W[1:3]
        self.gxu=dot(T,U);self.gxx=dot(T,T)
        self.a=np.sqrt(self.gxx);self.b=np.linalg.norm(U,axis=2)
        self.history=[]
    def basis(self,x,k=0):
        return self.spline(np.clip(x,self.lo,self.hi),k)[:,2:-2]
    def rows(self,c,jac):
        C=c.reshape(-1,6);V=self.B@C;p=V[:,:3];w=V[:,3:]
        D=self.T+p[:,None]+np.cross(w[:,None],self.X)
        V1=(dot(D,self.U)-self.gxu)/(self.a*self.b)
        V2=(dot(D,D)-self.gxx)/self.gxx
        val=np.r_[V1.ravel(),.6*V2.ravel(),.028*C.ravel(),
                  .065*np.diff(C,axis=0).ravel()]
        if not jac:return val
        m=len(c)//6
        def block(A,scale):
            A=np.concatenate((A,np.cross(self.X,A)),axis=2)*scale[:,:,None]
            return sparse.csr_matrix(np.einsum('ij,iuk->iujk',self.B,A,optimize=True).reshape(self.T.shape[0]*self.T.shape[1],m*6))
        D2=sparse.kron(sparse.diags([-np.ones(m-1),np.ones(m-1)],[0,1],shape=(m-1,m)),sparse.eye(6))
        return sparse.vstack((block(self.U,1/(self.a*self.b)),block(D,1.2/self.gxx),.028*sparse.eye(m*6),.065*D2),format='csr')
    def fit(self):
        c=np.zeros(self.B.shape[1]*6);a=self.rows(c,False)
        fit=least_squares(lambda z:self.rows(z,False),c,jac=lambda z:self.rows(z,True),bounds=(-5.,5.),max_nfev=32,
                          ftol=2.e-9,xtol=2.e-9,gtol=2.e-8,tr_solver='lsmr')
        self.c=fit.x.reshape(-1,6);z=np.linspace(-.2,.2,len(c));h=1.e-6
        d=(self.rows(fit.x+h*z,False)-self.rows(fit.x-h*z,False))/(2*h)
        self.fd=float(max(abs(d-self.rows(fit.x,True)@z)/(1+abs(d))))
        return dict(initial_cost=float(np.linalg.norm(a)),final_cost=float(np.linalg.norm(fit.fun)),
                    solver_calls=int(fit.nfev),derivative_error=self.fd)

def rotate_field(V,x,model):
    def right(t,Y):
        R=Y[:9].reshape(3,3);v=model.basis(np.array([t]))@model.c
        return np.r_[(R@matrix(v[:,3:])[0]).ravel(),R@v[0,:3]]
    sol=solve_ivp(right,[model.lo,model.hi],np.r_[np.eye(3).ravel(),np.zeros(3)],method='DOP853',
                  dense_output=True,rtol=2.e-11,atol=6.e-13,max_step=(model.hi-model.lo)/85)
    if not sol.success:raise ArithmeticError(sol.message)
    states=sol.sol(np.clip(x,model.lo,model.hi)).T
    R=states[:,:9].reshape(-1,3,3);pos=states[:,9:]
    gap=float(np.max(abs(R.transpose(0,2,1)@R-np.eye(3))))
    if gap>2.e-8:raise ArithmeticError(('Rotation frame lost orthogonality',gap))
    R=Rotation.from_matrix(R).as_matrix()
    q=model.basis(x)@model.c;dq=model.basis(x,1)@model.c
    p,omega=q[:,:3],q[:,3:];dp,dw=dq[:,:3],dq[:,3:]
    X,T,U,TT,TU,UU=V
    wx=np.cross(omega[:,None],X)
    A=T+wx+p[:,None]
    B=TT+2*np.cross(omega[:,None],T)+np.cross(dw[:,None],X)+np.cross(omega[:,None],wx+p[:,None])+dp[:,None]
    apply=lambda v:np.einsum('ijk,iuk->iuj',R,v,optimize=True)
    out=np.stack((apply(X)+pos[:,None],apply(A),apply(U),apply(B),apply(TU+np.cross(omega[:,None],U)),apply(UU)))
    return out,dict(rotation_defect=gap,end_R=R[-1].tolist(),end_translation=pos[-1].tolist())


def main(a,c):
    start=time.perf_counter();cfg=c['whole_latitudes'];src=base.Cache(base.collar.Native(base.collar.original.Source(a,c)));hard=base.transport.CachedHard(a,c)
    with np.load(a.input/'sweep_parent'/c['sweep_parent']['field']['name']) as f:x,u,W=f['x'],f['u'],f['W']
    data=dict(cut=cfg['cut'],times=[])
    def save():
        data['seconds']=time.perf_counter()-start;(a.out/'summary.json').write_text(json.dumps(data,allow_nan=False)+'\n')
    for row in cfg['cases']:
        t=row['t'];rims=body.Rims(src,hard,a,c,t,cfg['cut'],np.array(row['parameters']))
        blend=base.transport.World(rims,t,TAU*(np.arange(640)+.281)/640,0.,*row['widths'])
        w2=np.unique(np.r_[rims.lo,(rims.hi-rims.lo)*(np.arange(43)+.237)/43+rims.lo,rims.hi])
        u2=TAU*(np.arange(73)+.317)/73;ref=src.read(w2,u2)
        w3=np.unique(np.r_[rims.lo,(rims.hi-rims.lo)*(np.arange(59)+.623)/59+rims.lo,rims.hi])
        u3=TAU*(np.arange(101)+.517)/101;ref3=src.read(w3,u3)
        rec=dict(t=t,models=[]);data['times'].append(rec);save()
        for amp in (.5,1.):
            reg=Registered(rims,blend,src,161,amp);X=reg.read(w2,u2,ref)
            frame=Velocity(w2,X,ref,rims,13);fit=frame.fit()
            if fit['derivative_error']>8.e-7:raise ArithmeticError(fit)
            rec['active_fit']=dict(amplitude=amp,fit=fit,controls=arc.spec.save_npz(a.out/f'active-integrated-latitude-velocity-{t}-{amp}.npz',knots=frame.knots,coefficients=frame.c));save()
            rd=[]
            for j,(wx,uu,orig,current) in enumerate(((w2,u2,ref,X),(w3,u3,ref3,None),(x,u,W,None))):
                if current is None:current=reg.read(wx,uu,orig)
                Y,rig=rotate_field(current,wx,frame)
                raw=base.transport.graph.full(Y,orig,wx,uu)
                vv=np.sum(orig[2]**2,axis=-1)
                raw['angular_relative_peak']=float(np.max(abs(dot(Y[2],Y[2])/vv-1)))
                raw['normalized_mixed_peak']=float(np.max(abs(dot(Y[1],Y[2])-dot(orig[1],orig[2]))/(np.linalg.norm(orig[1],axis=-1)*np.sqrt(vv))))
                raw['unrotated_registered_spectrum']=g.report(np.stack((orig,current)))
                if j==2:
                    raw['field']=arc.spec.save_npz(a.out/f'closed-real-spindle-with-six-integrated-latitude-rates-{t}-{amp}.npz',x=wx,u=uu,W=Y)
                    cap=wx>=rims.hi
                    raw['exact_positive_disk_sample']=g.report(np.stack((orig[:,cap],Y[:,cap])))
                    raw['candidate_support_width']=body.hull_width(np.concatenate((Y[0,0],Y[0,np.flatnonzero(cap)[::3]].reshape(-1,3))))
                rd.append(raw)
            data_ang=np.array(reg.logs)
            rec['models'].append(dict(amplitude=amp,fit=fit,rigid=rig,minimum_angular_derivative=float(data_ang[:,0].min()),
                       circumference_ratio=[float(data_ang[:,1].min()),float(data_ang[:,1].max())],readings=rd,
                       controls=arc.spec.save_npz(a.out/f'six-latitude-rates-{t}-{amp}.npz',knots=frame.knots,coefficients=frame.c)))
            save()
    data['status']='complete';save()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('input','out','config'):p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);main(a,json.loads(a.config.read_bytes()))
