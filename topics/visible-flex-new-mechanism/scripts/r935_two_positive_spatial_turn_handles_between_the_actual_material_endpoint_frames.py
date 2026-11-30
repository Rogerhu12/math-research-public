"""Select two periodic real handles for consecutive bounded-curvature 3D turns with prescribed endpoint frames."""
import numpy as np
from scipy.optimize import least_squares
from r935_spatially_rounded_meridians_between_a_tilted_disk_and_a_round_rim import MeridianField,primitive,step


def modes(p,n):
    return np.stack([np.ones_like(p)]+[v for k in range(1,n+1) for v in (np.cos(k*p),np.sin(k*p))],axis=1)


class SpatialTurns(MeridianField):
    def __init__(self,body):
        super().__init__(body)
        n=body['handle_fit_angles'];p=np.arange(n)*2*np.pi/n
        _,_,T,U,delta=self.frames(p)
        sh,th=np.meshgrid(np.linspace(.15,body['handle_grid_limit'],body['handle_grid_count']),
                          np.linspace(.12,body['handle_grid_limit'],body['handle_grid_count']),indexing='ij')
        sh=sh.ravel();th=th.ravel();scores=[];selected=[]
        for j in range(len(p)):
            N=len(sh);t=np.broadcast_to(T[j],(N,3));u=np.broadcast_to(U[j],(N,3))
            rg=np.broadcast_to(delta[j],(N,3));res=self.slacks(t,u,rg,sh,th)
            score=np.min(res[:,:3],axis=1)-.011*(sh+th)
            k=int(np.argmax(score));selected.append([sh[k],th[k]]);scores.append(float(score[k]))
        chosen=np.asarray(selected)
        self.stats={'raw_grid_floor':min(scores),'fits':[]}
        fits=[]
        for degree in body['handle_degrees']:
            P=modes(p,degree);x=np.linalg.lstsq(P,chosen,rcond=None)[0]
            def residual(v):
                s,t=(P@v.reshape(-1,2)).T;sl=self.slacks(T,U,delta,s,t)[:,:3]
                return np.r_[np.maximum(0.,body['handle_goal']-sl).ravel(),
                             .002*(s-chosen[:,0]),.002*(t-chosen[:,1])]
            opt=least_squares(residual,x.ravel(),max_nfev=body['handle_fit_evaluations'],ftol=1e-8,xtol=1e-8)
            coef=opt.x.reshape(-1,2);check=(np.arange(4*n)+.37)*2*np.pi/(4*n)
            _,_,q,v,d=self.frames(check);sh0,th0=(modes(check,degree)@coef).T
            allsl=self.slacks(q,v,d,sh0,th0);val=float(np.min(allsl[:,:3]))
            self.stats['fits'].append(dict(degree=degree,independent_floor=val,minimum_turn_sine=float(np.min(allsl[:,3:])),
                                          coefficients=coef.tolist()))
            fits.append((val,degree,coef))
        self.floor,self.degree,self.coef=max(fits,key=lambda x:x[0])
    def frames(self,p):
        a,b=self.a,self.b;cs,sn=np.cos(p),np.sin(p);z=np.zeros_like(p)
        T=np.stack((np.cos(self.theta)*cs,sn,-np.sin(self.theta)*cs),axis=1);U=np.stack((cs,sn,z),axis=1)
        A=a*T+np.array([0.,0.,self.height]);B=b*U
        return A,B,T,U,B-A
    def weight(self,angle):
        # Composite Gauss for one symmetric turn, including both true curvature ramps.
        J=np.zeros_like(angle)
        for lo,hi in [(0.,self.ramp),(self.ramp,1-self.ramp),(1-self.ramp,1.)]:
            u=(hi+lo)/2+(hi-lo)/2*self.nodes
            from r935_spatially_rounded_meridians_between_a_tilted_disk_and_a_round_rim import angle_clock
            J+=(hi-lo)/2*(np.cos(angle[:,None]*(angle_clock(u,self.ramp)-.5))@self.weights)
        return self.rho*angle*J/(2*(1-self.ramp)*np.maximum(np.cos(angle/2),1e-10))
    def slacks(self,T,U,delta,s,t):
        raw=delta-s[:,None]*T-t[:,None]*U;L=np.linalg.norm(raw,axis=1)
        V=raw/np.maximum(1e-9,L)[:,None]
        a1=np.arccos(np.clip((T*V).sum(axis=1),-1.,1.));a2=np.arccos(np.clip((U*V).sum(axis=1),-1.,1.))
        w1=self.weight(a1);w2=self.weight(a2)
        return np.stack((s-w1-self.e*self.gap,t-w2-self.e*self.gap,L-w1-w2,np.sin(a1),np.sin(a2)),axis=1)
    def position(self,y,p,details=False):
        y,p=np.broadcast_arrays(y,p);shape=y.shape;y=y.ravel();p=p.ravel()
        A,B,T,U,delta=self.frames(p);s,t=(modes(p,self.degree)@self.coef).T
        raw=delta-s[:,None]*T-t[:,None]*U;L=np.linalg.norm(raw,axis=1);V=raw/L[:,None]
        a1=np.arccos(np.clip((T*V).sum(axis=1),-1.,1.));a2=np.arccos(np.clip((U*V).sum(axis=1),-1.,1.))
        w1=self.weight(a1);w2=self.weight(a2);first=s-w1;middle=L-w1-w2;last=t-w2
        minimum=min(float(first.min()-self.e*self.gap),float(last.min()-self.e*self.gap),float(middle.min()))
        if minimum<=0 or min(np.sin(a1).min(),np.sin(a2).min())<1e-7:raise ValueError('the retained 3D turn has a nonpositive segment or singular angle')
        g1=self.rho*a1/(1-self.ramp);g2=self.rho*a2/(1-self.ramp)
        S=first+g1+middle+g2+last
        arc=self.gap*y+(S-self.gap)*step((y-self.e)/(1-2*self.e))
        def turn(fr,to,ang,length,h):
            j=(to-fr*np.cos(ang)[:,None])/np.sin(ang)[:,None]
            P=primitive(np.clip(h/length,0.,1.),np.zeros_like(ang),ang,length,self.ramp,self.nodes,self.weights)
            return P.real[:,None]*fr+P.imag[:,None]*j
        X=A+np.minimum(arc,first)[:,None]*T+turn(T,V,a1,g1,arc-first)
        X+=np.clip(arc-first-g1,0.,middle)[:,None]*V+turn(V,U,a2,g2,arc-first-g1-middle)
        X+=np.clip(arc-first-g1-middle-g2,0.,last)[:,None]*U
        X=X.reshape(*shape,3)
        if details:return X,dict(minimum_segment_after_collar=minimum,shortest_s=float(S.min()),longest_s=float(S.max()))
        return X
