"""Finite convex working constraints for a single changed radius on the complete fixed meridians."""
import math
import numpy as np
from scipy.optimize import minimize

ALPHA=np.pi/2
HALF=ALPHA/2


def length(z):
    return np.linalg.norm(z,axis=-1)


def spec(first,second):
    aa=np.sum(first*first,axis=1);bb=np.sum(second*second,axis=1)
    cc=np.sum(first*second,axis=1)
    return np.sqrt(np.maximum((aa+bb+np.hypot(aa-bb,2*cc))/2,0))


def matrices(ax,az,G):
    rate=np.hypot(ax,az);t=HALF*rate
    # Both entire quotients extend smoothly through zero.
    S=HALF*np.sinc(t/np.pi)
    C=(HALF**2/2)*np.sinc(t/(2*np.pi))**2
    osc=np.cos(t)
    Q=G['q'];T=G['T'];N=G['N'];e=np.array([-1.,1.,0.])
    A=S[:,None]*e+C[:,None]*(az[:,None]*T-ax[:,None]*N)
    ip=Q[:,0]*osc+S*(Q[:,1]*ax+Q[:,3]*az)
    return A,ip


def chord_error(beta):
    u=np.maximum(beta,0.);t=HALF*u/2
    small=(ALPHA**2/4)*u*np.sinc(t/(2*np.pi))**2
    # Saturated angle discrepancy gives a constant unit-vector distance 2.
    return np.where(t<=np.pi/2,small,4*(HALF+(2-np.pi)/np.maximum(u,1e-12)))


def world(axes,angles):
    def q(x):return np.array([float(v) for v in x])
    n=len(axes[0]);X=[];T=[];N=[];sign=[]
    for k in range(2):
        x=np.array([q(row[0]) for row in axes[k]])
        nn=np.array([q(row[1]) for row in axes[k]])
        t=np.zeros_like(nn);t[:,k]=-nn[:,2];t[:,2]=nn[:,k]
        X.append(x);T.append(t);N.append(nn)
        sign.append(np.sign([float(row[1]) for row in angles[k]]))
    a,b=(np.array([float(row[0]) for row in l])+np.pi/2 for l in angles)
    # q_y(a) q_z(-pi/2) q_y(-b) in the outward Cartesian body frame.
    diff=(a-b)/2;mid=(a+b)/2
    quat=np.column_stack((np.cos(diff),-np.sin(mid),np.sin(diff),-np.cos(mid)))/np.sqrt(2)
    return dict(D=X[1]-X[0],T=T[1]-T[0],N=N[1]-N[0],q=quat,sig=sign[0],
                eligible=(sign[0]*sign[1])>0)


def extract(g,ix):
    return {k:v[ix] for k,v in g.items()}


def parameters(st,B,g,positive):
    p,v,a=st.T
    ax=np.where(positive,g['sig']*(B*p-a/B)/2,0.)
    beta=np.where(positive,(B*p+a/B)/2,B*p)
    return p,v,a,ax,beta


NAMES=['all_K_joint_matrix','positive_joint_matrix','selected_quarter_spin',
       'registered_two_end_chord','whole_circle_odd_spin','curvature_budget','chosen_curvature_chamber']


def actual(st,B,g,mode=None):
    p,v,a=st.T;good=p>1e-9
    p=np.maximum(p,1e-9)
    pos=(a<0)&g['eligible'] if mode is None else mode
    _,_,_,ax,beta=parameters(np.column_stack((p,v,a)),B,g,pos)
    sec=p[:,None]*g['T']-v[:,None]*g['D']
    rhs=(ALPHA/2)*(B*p*p+p*a/B)
    un=spec(((p+a/B**2)/2)[:,None]*g['N'],sec)-rhs
    ps=spec(p[:,None]*g['N']+ax[:,None]*g['D'],sec)-rhs
    A,ip=matrices(ax,v,g)
    reg=np.cos(np.clip(HALF*beta,0,np.pi))-ip
    # At saturated cost the signed gate holds for every unit quaternion.
    reg=np.where(HALF*beta>=np.pi,-1.,reg)
    ch=length(g['D']-p[:,None]*A)-p*chord_error(beta)
    rate=np.hypot(ax,v);odd=2*np.rint((rate-1)/2)+1
    whole=abs(rate-odd)-beta
    curvature=abs(a)/(B*p)-B
    chamber=np.where(g['eligible'], -1.,-a)
    ans=np.column_stack((un,np.where(pos,ps,-1.),reg,ch,whole,curvature,chamber))
    ans[~good,:]=1e6
    return ans


class Model:
    def __init__(self,st,B,g,positive,limits):
        self.st=st;self.B=B;self.g=g;self.pos=positive;self.limits=np.asarray(limits)
        self.p,self.v,self.a,self.ax,self.beta=parameters(st,B,g,positive)
        self.A,self.ip=matrices(self.ax,self.v,g)
        self.P=self.p+limits[0]
        self.J=chord_error(self.beta);self.cos=np.cos(np.clip(HALF*self.beta,0,np.pi))
        t=HALF*self.beta
        self.dcos=np.where((t>0)&(t<np.pi),-HALF*np.sin(t),0.)
        rho=np.hypot(self.ax,self.v)
        t=HALF*rho;osc=np.cos(t);S=HALF*np.sinc(t/np.pi)
        C=(HALF**2/2)*np.sinc(t/(2*np.pi))**2
        safe=np.maximum(rho,1e-10)**2
        ss=np.where(abs(t)<1e-3,-HALF**3/3+HALF**5*rho**2/30,(HALF*osc-S)/safe)
        cs=np.where(abs(t)<1e-3,-HALF**4/12+HALF**6*rho**2/180,(HALF*S-2*C)/safe)
        e=np.array([-1.,1.,0.]);dt=g['T'];dn=g['N'];q=g['q']
        cross=self.v[:,None]*dt-self.ax[:,None]*dn
        linear=q[:,1]*self.ax+q[:,3]*self.v
        self.dA=[];self.dip=[]
        for z,dc,qi in ((self.ax,-dn,q[:,1]),(self.v,dt,q[:,3])):
            self.dA.append((ss*z)[:,None]*e+(cs*z)[:,None]*cross+C[:,None]*dc)
            self.dip.append(-q[:,0]*HALF*S*z+ss*z*linear+S*qi)
        be=np.maximum(self.beta,0.);u=ALPHA*be/8
        # J(b)=16*sin(u)^2/b until saturation. The series avoids cancellation
        # at the origin in its exact derivative.
        self.dJ=np.where(u<1.e-3,ALPHA**2/4*(1-u*u+2*u**4/9),
                         16*(2*u*np.sin(u)*np.cos(u)-np.sin(u)**2)/np.maximum(be,1e-12)**2)
        self.dJ=np.where(HALF*be>np.pi,4*(np.pi-2)/np.maximum(be,1e-12)**2,self.dJ)
        self.dirx=np.divide(self.ax,rho,out=np.ones_like(rho),where=rho>0)
        self.dirv=np.divide(self.v,rho,out=np.zeros_like(rho),where=rho>0)
        self.odd=2*np.rint((rho-1)/2)+1
        self.scale=np.maximum(1.,self.p)

    def residual(self,increment):
        g=self.g;B=self.B;st=self.st+increment;p,v,a,ax,beta=parameters(st,B,g,self.pos)
        dp,dv,da=increment.T;dx=ax-self.ax;db=beta-self.beta
        oldq=B*self.p**2+self.p*self.a/B
        dq=(2*B*self.p+self.a/B)*dp+self.p*da/B
        qlower=oldq+dq-da**2/(4*B**3)
        sec=p[:,None]*g['T']-v[:,None]*g['D']
        un=spec(((p+a/B**2)/2)[:,None]*g['N'],sec)-(ALPHA/2)*qlower
        pos=spec(p[:,None]*g['N']+ax[:,None]*g['D'],sec)-(ALPHA/2)*qlower
        ip=self.ip+self.dip[0]*dx+self.dip[1]*dv
        reg=self.cos+self.dcos*db-ip+.5*HALF**2*(dx*dx+dv*dv+db*db)
        Y=dx*dx+dv*dv
        FA=self.p[:,None]*self.A+dp[:,None]*self.A+self.p[:,None]*(dx[:,None]*self.dA[0]+dv[:,None]*self.dA[1])
        EJ=self.p*self.J+dp*self.J+self.p*self.dJ*db
        # Same physical coordinates in both endpoint frames. Gamma=1.
        RA=self.P*ALPHA**3*Y/24+ALPHA**2*(dp*dp+Y)/8
        RJ=self.P*ALPHA**3*db*db/48+ALPHA**2*(dp*dp+db*db)/8
        chord=length(g['D']-FA)+RA+RJ-EJ
        spin=np.maximum(np.hypot(ax,v)-self.odd-beta,self.odd-beta-self.dirx*ax-self.dirv*v)
        K=np.maximum(a-B*B*p,-a-B*B*p)/B
        # Positive-side surrogate may be imposed on both curvature signs;
        # negative-side sites are restricted to nonpositive K in this worker.
        mode=np.where(self.pos,-1.,-a)
        return np.column_stack((un,np.where(self.pos,pos,-1.),reg,chord,spin,K,mode))/self.scale[:,None]


def optimize(radius,g,B,op,checkpoint):
    y=np.zeros(radius.total_unknowns);st=radius.anchor.copy()
    lower=lambda M,r,v:r+M@v
    status=[];best=float(np.max(actual(st,B,g)))
    for iteration,limit in enumerate(op['trusts']):
        raw=actual(st,B,g)
        zero=st.copy();zero[:,2]=0.
        at0=actual(zero,B,g,mode=g['eligible'])
        # Two different sector choices are permitted. The final read uses
        # only the curvature and physical orientation of the new profile.
        pos=g['eligible'].copy()
        if iteration%3!=1:pos &= (np.max(at0[:,1:5],axis=1)<op['positive_window_budget'])
        high=actual(st,B,g,mode=pos)
        ix=set(range(0,len(st),op['stride']))
        for col in range(high.shape[1]):
            ix.update(np.argsort(high[:,col])[-op['peaks_per_gate']:])
            ix.update(np.argsort(raw[:,col])[-op['peaks_per_gate']:])
        ix=np.array(sorted(ix|{len(st)-1}),dtype=int)
        mdl=Model(st[ix],B,extract(g,ix),pos[ix],limit);M=radius.D[ix]
        def fields(z):return np.einsum('ijk,k->ij',M,z[:-1])
        def nonlinear(z):return (z[-1]-mdl.residual(fields(z))).ravel()
        def njac(z):
            x=fields(z);ds=[];h=2e-6
            for k in range(3):
                e=np.zeros_like(x);e[:,k]=h
                ds.append((mdl.residual(x+e)-mdl.residual(x-e))/(2*h))
            mat=-np.einsum('icj,ijk->ick',np.stack(ds,axis=2),M).reshape(-1,len(y))
            return np.c_[mat,np.ones(len(mat))]
        # Use full physical station trust. The excluded radius was checked
        # previously; no old LP, tuning pass or data generation is called.
        center=radius.hard0+radius.hardM@y
        active=np.argsort(center/np.maximum(np.linalg.norm(radius.hardM,axis=1),1e-10))[:op['reserved_hard_rows']]
        trust=radius.D.reshape(-1,len(y));marg=np.tile(limit,len(st))
        LM=np.vstack((radius.hardM[active],trust,-trust))
        lv=np.r_[center[active],marg,marg];LM=np.c_[LM,np.zeros(len(LM))]
        def lin(z):return lv+LM@z
        start=np.r_[np.zeros(len(y)),np.max(mdl.residual(np.zeros((len(ix),3))))+.001]
        rr=minimize(lambda z:z[-1]+op['regularization']*(z[:-1]@z[:-1]),start,
            jac=lambda z:np.r_[2*op['regularization']*z[:-1],1.],method='SLSQP',
            bounds=[(-op['coefficient_trust'],op['coefficient_trust'])]*len(y)+[(-1.,100.)],
            constraints=[dict(type='ineq',fun=lin,jac=lambda z:LM),dict(type='ineq',fun=nonlinear,jac=njac)],
            options=dict(ftol=2e-8,maxiter=op['iterations_per_step'],disp=False))
        trials=[]
        direction=rr.x[:-1] if np.isfinite(rr.x).all() else np.zeros(len(y))
        for frac in (1.,.625,.375,.1875,.0625,0.):
            yy=y+frac*direction;new=radius.anchor+np.einsum('ijk,k->ij',radius.D,yy)
            read=actual(new,B,g);peaks=np.max(read,axis=0)
            minhard=float(np.min(lower(radius.hardM,radius.hard0,yy)))
            score=float(np.max(peaks))
            trials.append(dict(fraction=frac,hard_min=minhard,peak=score,all_gate_max=peaks.tolist(),
                               worst_station_each=np.argmax(read,axis=0).tolist()))
        eligible=[t for t in trials if (t['fraction']==0. or t['hard_min']>=-1e-10) and t['peak']<=best+1e-10]
        chosen=min(eligible,key=lambda t:(t['peak'],-t['fraction'])) if eligible else trials[-1]
        if chosen['peak']<best-1.e-8:
            y+=chosen['fraction']*direction;best=chosen['peak']
            st=radius.anchor+np.einsum('ijk,k->ij',radius.D,y)
        else:chosen=trials[-1]
        record=dict(stage=iteration,sites=len(ix),positive_window_sites=int(pos.sum()),solver_status=int(rr.status),
                    solver_message=str(rr.message),solver_iterations=int(rr.nit),epigraph=float(rr.x[-1]),
                    actual_finite_work_deficit=float(-nonlinear(rr.x).min()),accepted=chosen['fraction'],trials=trials)
        status.append(record);checkpoint(iteration,y.copy(),direction.copy(),record)
        if best<-.001:break
    return y,status
