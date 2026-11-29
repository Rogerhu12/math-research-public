"""Full-column branch Gauss--Newton for the finite signed-area generator of R930."""
import numpy as np
from scipy.interpolate import PchipInterpolator
from r930_s_section_and_true_caps import START,U,L,EASE,radial_angle,step,phase
from r930_physical_normal_generator import Generator,W,YENDS,qbasis,wbasis,temporal,derivative_step


def radial_inverse():
    u=np.unique(np.r_[np.linspace(0.,U,1100),np.linspace(U,L,1500),U+EASE,L-EASE])
    a=radial_angle(u);a[0]=0.;a[-1]=np.pi/2
    keep=np.r_[True,np.diff(a)>2.e-16]
    return PchipInterpolator(a[keep],u[keep],extrapolate=False)


def radial_speed(u):
    a=radial_angle(u);v=u-U
    ease=np.where((v>0)&(L-u>0),step(np.minimum(v,L-u)/EASE)/1.02,0.)
    return np.cos(a)*(.008*derivative_step(u/L)/L+(1-2*.008/np.pi)*ease)


def extend(old,shape):
    word=np.zeros(shape)
    if old is not None:
        sl=tuple(slice(0,min(a,b)) for a,b in zip(word.shape,old.shape))
        word[sl]=old[sl]
    return word


class Branch:
    def __init__(self,geom,index,shape,phases,config):
        self.g=geom; self.index=index; self.shape=tuple(shape)
        nq,nw,nt=self.shape; seg=index%6;sign=1 if index<6 else -1
        corners=geom.orig.get(START[[seg,seg+1]])[:,1]
        xx=(np.arange(config['train_s'])+.5)/config['train_s']
        ss=sign*(corners[0]+np.diff(corners)[0]*xx)
        w=np.unique(np.r_[np.linspace(.0007,W-.0007,config['train_w']),.0018,.004,.025,W-.025,W-.004,W-.0018])
        S,V=np.meshgrid(ss,w,indexing='ij')
        self.v=V;self.inverse=radial_inverse()
        zeros=np.zeros((12,nq,nw,nt)); gg=Generator(geom,zeros,0.)
        q,self.k,si,sg,main=gg.branch(S)
        span=sg*(YENDS[seg+1]-YENDS[seg])
        x=(q-sg*YENDS[seg])/span
        a,az=qbasis(x,nq); da=az/span[...,None]; dw=2.e-5;dq=2.e-5
        daa=(qbasis(x+dq,nq)[1]-qbasis(x-dq,nq)[1])/(2*dq*span[...,None]**2)
        b,db=wbasis(V,nw)
        dbb=(wbasis(V+dw,nw)[1]-wbasis(V-dw,nw)[1])/(2*dw)
        def basis(aa,bb):
            return np.einsum('...i,...j->...ij',aa,bb).reshape(V.shape+(nq*nw,))
        self.rows=[basis(a,b),basis(da,b),basis(a,db),basis(daa,b),basis(da,db),basis(a,dbb)]
        self.base=[]
        self.config=config
        for t in phases:
            gen=Generator(geom,zeros,float(t))
            g,X,df,D=gen.terms(q,si,sg,V)
            dq_phys=np.minimum(2.e-5,abs(span)*np.minimum(x,1-x)/4)
            _,_,dlo,_=gen.terms(q-dq_phys,si,sg,V)
            _,_,dhi,_=gen.terms(q+dq_phys,si,sg,V)
            dl=-((dhi-dlo)/(2*dq_phys))
            xl=gen.terms(q,si,sg,V-dw)[1];xh=gen.terms(q,si,sg,V+dw)[1]
            qq=q[:,0]; kp=geom.sh+ss
            mout=geom.center(kp,np.zeros_like(ss)+.025,t)
            orig=geom.reference(kp,np.zeros_like(ss)+L,1)
            cap=geom.cap(orig[:,0],orig[:,2],1,t)
            # Complete physical trace at the two real radial boundaries.
            p,_=__import__('r930_s_section_and_true_caps').pulse(qq,main[:,0])
            phi=phase(t)*p
            axis=np.stack((np.cos(phi),np.sin(phi),np.zeros_like(phi)),axis=-1)
            ez=np.array([0.,0.,1.])
            tip=np.sin(qq)[:,None]*axis-np.cos(qq)[:,None]*ez
            self.base.append((temporal(t,nt),[g,1-df,X,dl,D,(xh-xl)/(2*dw)],cap-mout,tip))

    def residual(self,word,with_detail=False):
        c=word.reshape(self.shape)
        out=[]; worst=dict(scalar=0.,rim=0.,transported_gram=0.,min_density=np.inf)
        for timevec,base,chord,tip in self.base:
            coeff=np.tensordot(c,timevec,axes=(-1,0)).ravel()
            Q,y,X,l,D,n=[v+np.einsum('...i,i->...',r,coeff) for v,r in zip(base,self.rows)]
            if np.min(y)<=0 or np.max(y)>=1 or np.max(abs(X))>=1 or np.min(D)<=0:
                raise ValueError('word left the actual monotone normal-coordinate chart')
            u=self.inverse(np.arcsin(y))
            if not np.all(np.isfinite(u)) or np.min(np.diff(u,axis=1))<=0:
                raise ValueError('radial material inverse is nonincreasing')
            H=1+self.k*self.g.rad.get(u)[...,0]
            ar=radial_speed(u);Y=np.sqrt(1-X*X);co=np.cos(Q);sn=np.sin(Q)
            C=(-self.k*sn*(l*n-D*D)+self.k*Y*Y*co*l-H*ar*(co*n+Y*Y*sn))/(Y*D)
            sw=np.sin(self.v);cw=np.sin(W-self.v)
            N=np.stack((-X,Y*sw,Y*cw),axis=-1)
            U0=np.stack((Y,X*sw,X*cw),axis=-1)
            V0=np.stack((np.zeros_like(X),cw,-sw),axis=-1)
            T=co[...,None]*V0+sn[...,None]*U0; E=co[...,None]*U0-sn[...,None]*V0
            left=np.broadcast_to([0.,1.,0.],(len(chord),1,3));Tpad=np.concatenate((left,T,tip[:,None,:]),axis=1)
            du=np.diff(np.column_stack((0*u[:,0],u,0*u[:,0]+L)),axis=1)
            endpoint=.5*np.sum((Tpad[:,1:]+Tpad[:,:-1])*du[...,None],axis=1)-chord
            CN=C[...,None]*N
            inc=.5*(CN[:,1:]+CN[:,:-1])*np.diff(u,axis=1)[...,None]
            delta=np.concatenate((np.zeros_like(CN[:,:1]),np.cumsum(inc,axis=1)),axis=1)
            mixed=np.sum(T*delta,axis=-1)/H
            angular=2*np.sum(E*delta,axis=-1)/H+np.sum(delta*delta,axis=-1)/(H*H)
            out.extend([C.ravel(),self.config['rim_weight']*endpoint.ravel(),
                        self.config['transport_weight']*mixed.ravel(),self.config['transport_weight']*angular.ravel()])
            worst['scalar']=max(worst['scalar'],float(np.max(abs(C))))
            worst['rim']=max(worst['rim'],float(np.max(np.linalg.norm(endpoint,axis=-1))))
            worst['transported_gram']=max(worst['transported_gram'],float(max(np.max(abs(mixed)),np.max(abs(angular)))))
            worst['min_density']=min(worst['min_density'],float(np.min(D)))
        out.append(.002*word)
        arr=np.concatenate(out)
        if not np.all(np.isfinite(arr)): raise ArithmeticError('nonfinite physical residual')
        return (arr,worst) if with_detail else arr

    def solve(self,word):
        word=word.flatten().copy();stepn=0; costs=[]; rejected=0
        r=self.residual(word)
        for _ in range(int(self.config['iterations'])):
            J=np.empty((len(r),len(word)))
            for j in range(len(word)):
                h=self.config['column_step']*(1+abs(word[j]))
                for _retry in range(9):
                    v=word.copy();v[j]+=h
                    try:
                        J[:,j]=(self.residual(v)-r)/h
                        break
                    except ValueError:
                        h*=-.4
                else: raise ArithmeticError('no admissible perturbation for a real physical column')
            damping=self.config['damping']
            lhs=J.T@J+damping*np.eye(len(word))
            delta=np.linalg.solve(lhs,-J.T@r)
            length=np.linalg.norm(delta)
            if length>self.config['step_limit']:delta*=self.config['step_limit']/length
            before=float(r@r)
            for trial in range(13):
                proposed=word+delta*(.5**trial)
                try: nr=self.residual(proposed)
                except ValueError:
                    rejected+=1;continue
                if float(nr@nr)<before:
                    word=proposed;r=nr;stepn+=1;break
                rejected+=1
            else: break
            costs.append([before,float(r@r)])
        return word.reshape(self.shape),dict(branch=self.index,accepted=stepn,line_rejections=rejected,
                  costs=costs,complete_columns=len(word),full_residual=self.residual(word,True)[1])
