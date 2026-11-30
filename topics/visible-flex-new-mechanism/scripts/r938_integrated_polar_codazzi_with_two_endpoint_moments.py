"""Eliminate both polar Codazzi equations and both terminal curvature moments in the actual R924 metric."""
from functools import lru_cache
import numpy as np
from r938_registered_darboux_shooting_and_true_enneper_frames import EPS,L,SCALE,hard,smooth,gram_radius,hat,sinc_family
from r938_periodic_darboux_whole_first_bridge_and_physical_six import Model as FrameModel,Atlas as FrameAtlas,measure as prior_measure,blend
from r938_darboux_bridge_on_the_same_closed_marked_shell import World as FrameWorld,Candidate as FrameCandidate,LABELS as FRAME

VERSION='R938-integrated-two-Codazzi-equations-and-two-hard-end-moments-on-the-same-closed-shell-v1'
FREQ=6
SLOTS=[(j,n,k) for j in (0,1) for n in range(7) for k in range(1+(n>0))]
SLOTS.extend([(2,n,k) for n in range(5) for k in range(1+(n>0))]+[(2,5,0)])
LABELS=[('integrated_codazzi',j,n,k) for j,n,k in SLOTS]


def base_k(s):
    w=smooth((s-EPS)/(L-2*EPS))
    a=2/(1+hard(s,False)**2)**2
    b=2/(SCALE*(1+hard(s,True)**2)**2)
    return a+w*(b-a)


def profile(s):
    u=s/L;window=smooth((s-EPS)/.065)*smooth((L-s-EPS)/.065)
    z=np.column_stack((np.ones_like(s),2*u-1,6*u*(1-u)-1))
    A=np.zeros((len(s),FREQ+1,37),complex)
    A[:,2,0]=base_k(s)/2
    for i,(j,n,k) in enumerate(SLOTS):
        c=1. if n==0 else .5 if k==0 else -.5j
        # Three radial source functions are independent of the two global correcting moments.
        A[:,n,i+1]=c*window*z[:,j]*(1+.35*np.cos((j+2)*np.pi*u))
    return A,window


class Integrals:
    def __init__(self,edges,nquad=10):
        # All arclength endpoints and midpoints are split before quadrature.
        self.nodes=s=np.unique(np.r_[edges,(edges[1:]+edges[:-1])/2])
        x,w=np.polynomial.legendre.leggauss(nquad);half=np.diff(s)/2
        pts=s[:-1,None]+half[:,None]*(1+x)
        weights=half[:,None]*w;ds=weights.reshape(-1);p=pts.ravel()
        D,U,_,_=gram_radius(p);D0,U0,_,_=gram_radius(s)
        hn=np.r_[np.cumsum(np.sum(weights/(D.reshape(pts.shape)**2),axis=1)[::-1])[::-1],0.]
        part=(s[1:,None]-pts)/2;sub=pts[:,:,None]+part[:,:,None]*(1+x)
        dsub=gram_radius(sub.ravel())[0].reshape(sub.shape)
        H=(hn[1:,None]+part*np.sum(w/dsub**2,axis=2)).ravel()
        W0=hn[0];n=np.arange(FREQ+1);j=n[None,:]
        B,window=profile(p);Bn,wn=profile(s)
        v=U[:,None]/D[:,None]-j*j*H[:,None];vn=U0[:,None]/D0[:,None]-j*j*hn[:,None]
        M=ds@window
        mu=np.einsum('s,sn->n',ds*window,v)/M
        sig=np.sqrt(np.einsum('s,sn->n',ds*window,(v-mu[None,:])**2)/M)
        dz=ds@(window*U*U)
        if not min(M,dz,np.min(sig[1:]))>1.e-14:raise ArithmeticError('right moment dual is unresolved')
        hard0=base_k(s[:1])[0];hard1=base_k(s[-1:])[0]
        om0=np.zeros(FREQ+1,complex);om1=om0.copy();aa0=om0.copy();aa1=om0.copy()
        om0[2]=.5j*hard0;om1[2]=.5j*hard1;aa0[2]=-hard0/2;aa1[2]=-hard1/2
        desired_i=np.zeros((FREQ+1,37),complex);desired_j=desired_i.copy()
        desired_i[1:,0]=(D0[-1]**2*om1[1:]-D0[0]**2*om0[1:])/(1j*n[1:])
        desired_j[:,0]=D0[-1]*aa1-D0[0]*aa0-1j*n*D0[0]**2*om0*W0
        gap_i=desired_i-np.einsum('s,snc->nc',ds*D,B)
        gap_j=desired_j-np.einsum('s,sn,snc->nc',ds*D,v,B)
        ac=gap_i[1:]/M
        bc=(gap_j[1:]/M-mu[1:,None]*ac)/sig[1:,None]
        def corrected(pr,win,d,up,vv):
            t=pr.copy()
            t[:,0,:]+=(win*up/dz)[:,None]*gap_j[0]
            t[:,1:,:]+=(win/d)[:,None,None]*(ac[None,:,:]+((vv[:,1:]-mu[None,1:])/sig[None,1:])[:,:,None]*bc[None,:,:])
            return t
        K=corrected(B,window,D,U,v);kn=corrected(Bn,wn,D0,U0,vn)
        def prefix(f):
            mass=np.einsum('gq,gqnc->gnc',weights,f.reshape(len(s)-1,nquad,FREQ+1,37))
            return np.concatenate((np.zeros_like(mass[:1]),np.cumsum(mass,axis=0)),axis=0)
        I=prefix(D[:,None,None]*K);J=prefix((D[:,None]*v)[:,:,None]*K)
        omega=(1j*j[:,:,None])*I
        omega[:,:,0]+=D0[0]**2*om0[None,:]
        omega/=D0[:,None,None]**2
        A=J+j[:,:,None]**2*hn[:,None,None]*I
        A[:,:,0]+=D0[0]*aa0[None,:]+1j*j*D0[0]**2*om0[None,:]*(W0-hn[:,None])
        A/=D0[:,None,None]
        self.values=np.stack((kn,omega,A),axis=0)
        self.terminal=np.stack((I[-1]-desired_i,J[-1]-desired_j))
        self.terminal[0,0,:]=0. # There is no zeroth-mode omega moment involving k.
        self.details=dict(dual_mass=float(M),zeroth_dual=float(dz),dual_std=sig.tolist(),
                    maximum_numerical_terminal_curvature_moment_debit=float(np.max(abs(self.terminal))),
                    source_quadrature_count=len(p),nested_H_count=sub.size)
        if not np.isfinite(self.values).all() or self.details['maximum_numerical_terminal_curvature_moment_debit']>2.e-10:
            raise ArithmeticError('actual numerical right-end moments did not close')


@lru_cache(maxsize=5)
def table(edges):
    return Integrals(np.asarray(edges))


class Model(FrameModel):
    def __init__(self,n,m,nr,na,sign):
        super().__init__(n,m,nr,na,sign)
        self.table=table(tuple(self.edges))
        self.vec=np.exp(1j*np.outer(np.arange(FREQ+1),self.phi));self.vec[1:]*=2
        self.index={name:np.searchsorted(self.table.nodes,s) for name,s in [('center',self.s),('edge',self.edges)]}

    def fields(self,q,key):
        s=self.s if key=='center' else self.edges
        op=self.table.values[:,self.index[key]]
        f=np.einsum('bsnc,c,np->bsp',op,np.r_[1.,q],self.vec,optimize=True).real
        for i,z in enumerate(s):
            side=z>=L-EPS
            if z<=EPS or side:
                r=hard(z,side);a=2/((SCALE if side else 1.)*(1+r*r)**2)
                co=np.cos(2*self.phi);si=np.sin(2*self.phi)
                f[:,i]=np.stack((a*co,-a*si,-a*co))
        k,omega,A=f;tr=(k+A)/2;rad=np.hypot((k-A)/2,omega)
        return k,omega,A,tr+rad,tr-rad


class Atlas(FrameAtlas):
    def __init__(self,q,sign=1,nr=36,na=40):
        self.model=Model(6,1,nr,na,sign);self.q=np.asarray(q,float).reshape(36)
        y,t,tt,x,F,C=self.model.field(self.q);self.coeff=np.fft.rfft(np.stack((y,t,tt)),axis=2)/na
        self.freq=np.arange(self.coeff.shape[2]);self.mult=np.full(len(self.freq),2.);self.mult[[0,-1]]=1.
        self.edges=self.model.edges
        self.info=dict(self.model.table.details,maximum_right_raw_position=float(np.max(np.linalg.norm(x[-1]-self.model.p1,axis=1))),
                   maximum_right_raw_frame=float(np.max(np.linalg.norm(F[-1]-self.model.f1,axis=(1,2)))),
                   maximum_codazzi_gauss_samples=np.max(abs(C),axis=(0,1)).tolist(),
                   weighted_codazzi_integrals=np.max(np.sum(self.model.ds[:,None,None]*abs(C),axis=0),axis=0).tolist())
        self.raw=dict(q=self.q,phi=self.model.phi,radial=self.edges,raw_position=x,raw_frame=F,curvature_equations=C)
        mids=self.model.s;h=self.model.ds[:,None];g=C[:,:,2]
        # g stores D*(K-det S). These are explicit sampled quadrature costs, not certified suprema.
        I0=float(np.max(np.sum(h*abs(g),axis=0)))
        I1=float(np.max(np.sum(h*(L-mids[:,None])*abs(g),axis=0)))
        Q=self.model.f1@F[-1].transpose(0,2,1)
        frame=np.linalg.norm(Q-np.eye(3),ord=2,axis=(1,2))
        displacement=np.linalg.norm(self.model.p1-x[-1],axis=1)
        DL=float(self.model.meta['edge'][0][-1])
        qbound=float(frame[0]+np.pi*I0)
        self.info.update(sampled_scalar_L1=I0,sampled_scalar_weighted_L1=I1,
                  anchor_phase=float(self.model.phi[0]),anchor_frame=float(frame[0]),anchor_position=float(displacement[0]),
                  sampled_integral_pose_bounds=[qbound,float(displacement[0]+np.pi*(DL*qbound+I1))],
                  rigorous_angular_supremum_and_quadrature_bound=False)
        self.raw.update(raw_frame_discrepancy_by_phi=frame,raw_terminal_gap_by_phi=displacement,
                        integrated_D_Gauss_residual_by_phi=np.sum(h*g,axis=0))


    def derivative(self,direction):
        """One analytical variation of all physical Fourier/quintic jets at fixed material labels."""
        m=self.model;s=m.s;edges=m.edges;h=m.ds[:,None]
        def variation(key):
            op=m.table.values[:,m.index[key]]
            d=np.einsum('bsnc,c,np->bsp',op[:,:,:,1:],direction,m.vec,optimize=True).real
            marks=m.s if key=='center' else m.edges
            d[:,(marks<=EPS)|(marks>=L-EPS)]=0.
            return d
        k,o,aa,*_=m.fields(self.q,'center');dk,do,da=variation('center')
        v=np.stack((h*o,-h*k,np.zeros_like(k)),axis=-1)
        dv=np.stack((h*do,-h*dk,np.zeros_like(k)),axis=-1)
        S=hat(v);dS=hat(dv);ss=S@S;dss=S@dS+dS@S
        vr=np.sum(v*v,axis=-1);dr=2*np.sum(v*dv,axis=-1)
        f,df=sinc_family(vr,1);g,dg=sinc_family(vr,2);u,du=sinc_family(vr,3)
        mat=lambda z:z[:,:,None,None]
        vec=lambda z:z[:,:,None]
        R=np.eye(3)+mat(f)*S+mat(g)*ss
        dR=mat(dr)*(mat(df)*S+mat(dg)*ss)+mat(f)*dS+mat(g)*dss
        step=h[:,:,None]*(np.array([1.,0.,0.])+vec(g)*S[:,:,:,0]+vec(u)*ss[:,:,:,0])
        dstep=h[:,:,None]*(vec(dr)*(vec(dg)*S[:,:,:,0]+vec(du)*ss[:,:,:,0])+vec(g)*dS[:,:,:,0]+vec(u)*dss[:,:,:,0])
        for i,(rr,tt) in m.hard.items():R[i]=rr;step[i]=tt;dR[i]=0.;dstep[i]=0.
        F=self.raw['raw_frame'];X=self.raw['raw_position']
        df=np.zeros_like(F[0]);dx=np.zeros_like(X[0]);allF=[df.copy()];allX=[dx.copy()]
        apply=lambda A,x:np.einsum('...ij,...j->...i',A,x)
        for i in range(len(h)):
            dx=dx+apply(df,step[i])+apply(F[i],dstep[i])
            df=df@R[i]+F[i]@dR[i]
            allX.append(dx.copy());allF.append(df.copy())
        dX=np.array(allX);dF=np.array(allF)
        ke=m.fields(self.q,'edge')[0];dke=variation('edge')[0]
        Q=m.f1@F[-1].transpose(0,2,1);dQ=m.f1@dF[-1].transpose(0,2,1)
        ddelta=apply(dQ,X-X[-1])+apply(Q,dX-dX[-1])-dX
        T=F[:,:,:,0];N=F[:,:,:,2];dT=dF[:,:,:,0];dN=dF[:,:,:,2]
        Ts=ke[:,:,None]*N;dTs=dke[:,:,None]*N+ke[:,:,None]*dN
        dv=apply(dQ,T)+apply(Q-np.eye(3),dT);dvs=apply(dQ,Ts)+apply(Q-np.eye(3),dTs)
        w,wp,wpp=[z[:,None,None] for z in blend(edges)]
        yy=dX+w*ddelta;yt=dT+wp*ddelta+w*dv;ytt=dTs+wpp*ddelta+2*wp*dv+w*dvs
        left=(edges<=EPS)|(edges>=L-EPS)
        yy[left]=0;yt[left]=0;ytt[left]=0
        out=AngularVariation.__new__(AngularVariation);out.edges=edges;out.freq=self.freq;out.mult=self.mult
        out.coeff=np.fft.rfft(np.stack((yy,yt,ytt)),axis=2)/m.phi.size
        return out


class AngularVariation(FrameAtlas):
    def six(self,s,phi):
        # The derivative of every hard trace is zero. Subtract the same zero-data reference to
        # cancel the analytic hard endpoints in FrameAtlas.six, including their two adjacent cells.
        actual=super().six(s,phi)
        empty=FrameAtlas.__new__(FrameAtlas)
        empty.edges=self.edges;empty.freq=self.freq;empty.mult=self.mult;empty.coeff=np.zeros_like(self.coeff)
        return actual-empty.six(s,phi)

def measure(atlas,s,p,marks=None):
    rows,report=prior_measure(atlas,s,p,marks)
    C=atlas.raw['curvature_equations'][:,:,2]
    signed=np.cumsum(atlas.model.ds[:,None]*C,axis=0)
    k,o,A,p1,p2=atlas.model.fields(atlas.q,'center')
    excess=np.maximum(0.,.12*np.maximum(abs(p1),abs(p2))-1)
    rows=np.r_[rows,.17*signed.ravel()/np.sqrt(signed.size),.12*excess.ravel()/np.sqrt(excess.size)]
    report['raw_maximum_principal']=float(np.max(np.maximum(abs(p1),abs(p2))))
    report['raw_gauss_weighted_primitive_max']=float(np.max(abs(signed)))
    report['merit']=float(rows@rows)
    return rows,report


class World(FrameWorld):
    def cached(self,q):
        key=np.asarray(q,dtype='<f8').tobytes()
        if key in self.cache:
            self.cache.move_to_end(key);return self.cache[key]
        ans=Atlas(q);self.cache[key]=ans
        if len(self.cache)>40:self.cache.popitem(last=False)
        return ans
    def material(self,t,p,a,shape=(),values=(),direction=(),da=0.,certification=None):
        if list(shape[:36])!=LABELS:raise ValueError('different periodic curvature modes')
        from r859_material_two_jets_with_variations import variable
        from r917_tilted_annulus_and_exact_three_connector_material import EXTENSION,RING_START
        d=np.asarray(direction,dtype=float);d0=d.copy();d0[:36]=0.
        result=super().material(t,p,a,FRAME+list(shape[36:]),values,d0,da,certification)
        if np.any(d[:36]):
            sj=self.clock.at(variable(np.asarray(t)[:,None],(1,0,0)));coord=np.asarray(sj.value).reshape(-1)
            idx=(coord>=float(EXTENSION))&(coord<=float(RING_START))
            if np.any(idx):
                at=self.cached(np.asarray(values[:36]))
                delta=at.derivative(d[:36]);s=coord[idx]-float(EXTENSION)
                y,ys,yp,yss,ysp,ypp=delta.six(s,np.asarray(p))
                m=np.broadcast_to(sj.at(1,0),np.asarray(sj.value).shape).reshape(-1)[idx,None,None]
                mt=np.broadcast_to(sj.at(2,0),np.asarray(sj.value).shape).reshape(-1)[idx,None,None]
                result['column'][:,idx]=np.stack((y,ys*m,yp,yss*m*m+ys*mt,ysp*m,ypp))
        return result


class Candidate(FrameCandidate):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        old=self.world;self.world=World.__new__(World);self.world.__dict__.update(vars(old))
        self.names=LABELS+self.names[36:];self.port_id=[VERSION,self.port_id,self.names]
    def pack(self,q,old_a,old_b):
        v=super().pack(q,old_a,old_b);v[338:374]=0.
        # Seed a genuinely nonsymmetric periodic arc. The moment projection retains the entire two hard traces.
        v[338:344]=np.array([.15,.32,-.16,.20,-.12,.15]);return v
