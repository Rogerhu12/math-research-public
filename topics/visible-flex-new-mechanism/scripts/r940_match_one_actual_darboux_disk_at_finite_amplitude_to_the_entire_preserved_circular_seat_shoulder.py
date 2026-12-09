"""One finite physical disk, free exterior target, full Cauchy trace at a certified waist."""
import argparse,json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BSpline,make_interp_spline
from scipy.linalg import orthogonal_procrustes
from scipy.optimize import lsq_linear
from r940_develop_a_complete_polar_to_polar_position_on_the_seventh_order_reflection_meridian import FiniteShape


def shoulder(data,z):
    i=int(np.argmin(abs(data['z']-z)))
    if abs(data['z'][i]-z)>1.e-12:raise ArithmeticError('requested true depth missing')
    X,T,V,TT,TV,VV=data['six_u_z'][i]
    N=np.cross(T,V);N/=np.linalg.norm(N,axis=1)[:,None]
    R=float(data['R']);L=float(data['lambda_area']);J=np.sqrt(1+L*L*z**4/6)
    # True shoulder stores the inward frame. Cap convention -N_out Fij is the
    # same scalar. Only the transverse coordinate changes direction at the join.
    k=np.einsum('ij,ij->i',TT,N)/(R*J)**2
    m=-np.einsum('ij,ij->i',TV,N)/R
    n=np.einsum('ij,ij->i',VV,N)*J**2
    K=-(L*z)**2
    if abs(k*n-m*m-K).max()>.005 or k.min()<=0:raise ArithmeticError('true shoulder sign/jet audit')
    return dict(X=X,T=T/(R*J),V=-V*J,N=-N,k=k,m=m,n=n,R=R,z=z,f=R*J,fd=-R*L**2*z**3/3,K=K)


class Meridian:
    def __init__(self,cfg,match,scale,knots):
        q=np.array(cfg['q']);d=np.array(cfg['d']);a=cfg['a']
        R0=cfg['R'];h0=(1-3*a*a)/(2*a*np.sqrt(1-2*a*a))
        sol=solve_ivp(lambda x,y:[y[1],np.interp(x,d,q)*y[0]],(0,d[-1]),[R0,h0],
                      rtol=2e-12,atol=2e-13,method='DOP853',dense_output=True)
        factor=match['f']/sol.y[0,-1]
        self.a=a;self.R=R0*factor;self.B=2*a*(1-a*a)/self.R
        self.D=d[-1]*factor*scale
        h1=match['fd']/np.sqrt(1-match['fd']**2)
        k0=-q[0]/(1+h0*h0)**2/factor**2
        fpp0=-k0*self.R*(1+h0*h0)**2
        fpp1=-match['K']*match['f']*(1+h1*h1)**2
        s=np.linspace(0,1,knots)
        vals=factor*sol.sol(s*d[-1])[0];vals[-1]=match['f']
        fit=make_interp_spline(s,vals,k=5,bc_type=([(1,self.D*h0),(2,self.D**2*fpp0)],
                                                  [(1,self.D*h1),(2,self.D**2*fpp1)]))
        self.spline=fit;self.count=len(fit.c)-6
        self.basis=BSpline(fit.t,np.eye(len(fit.c))[:,3:-3],5,axis=0)
        self.V=self.D  # FiniteShape's polar initialization only uses a, R and B.

    def table(self,pars,steps):
        knots=np.unique(self.spline.t)
        x=np.r_[0.,np.concatenate([np.linspace(l,r,2*steps+1)[1:] for l,r in zip(knots[:-1],knots[1:])])]
        A,B,C=[self.basis(x,nu=j)/self.D**j for j in range(3)]
        ff,h,fpp=[self.spline(x,nu=j)/self.D**j+G@pars for j,G in enumerate([A,B,C])]
        if ff.min()<=.4:raise ArithmeticError('physical radial function changes sign')
        w=np.hypot(1.,h);W=w/ff;H=h/ff;K=-fpp/(ff*w**4)
        dw=h[:,None]*B/w[:,None]
        dW=dw/ff[:,None]-(W/ff)[:,None]*A;dH=B/ff[:,None]-(H/ff)[:,None]*A
        dK=-C/(ff*w**4)[:,None]-K[:,None]*(A/ff[:,None]+4*dw/w[:,None])
        return x*self.D,ff,W,H,K,dW,dH,dK,w


class Problem:
    def __init__(self,mer,mat,N,nm,order,steps,radius):
        # The polar PDE part is independent of the as-yet variable mixed shell.
        from r940_price_finite_phases_and_the_seventh_reflection_load_on_the_fifth_order_closed_meridian import Metric
        dummy=object.__new__(Metric)
        dummy.a=mer.a;dummy.B=mer.B;dummy.R=mer.R;dummy.V=1.;dummy.starts=np.array([0.,1.])
        dummy.at=lambda v:(mer.R,0.,0.)
        self.polar=FiniteShape(dummy,N,1,nm,order)
        self.mer=mer;self.mat=mat;self.N=N;self.nm=nm;self.steps=steps;self.rad=radius
        self.theta=self.polar.th;self.dm=1+len(self.polar.free);self.nr=mer.count
        if len(mat['k'])%N:raise ArithmeticError('use common real shoulder angles')
        ii=np.arange(0,len(mat['k']),len(mat['k'])//N)
        self.k=mat['k'][ii];self.m=mat['m'][ii]
        self.ii=ii

    def run(self,x,jac=False,world=False):
        t=x[0];h=x[1:self.dm];v=x[self.dm:]
        p=self.polar;Dtheta=p.derivative;proj=p.truncate
        if not jac:Y=p.initial(t,h,False)
        else:
            ini=p.initial(t,h,True);eps=2e-6
            dt=(p.initial(t+eps,h,False)-p.initial(t-eps,h,False))/(2*eps)
            H=len(h);Z=np.zeros((self.N,self.nr));Y=np.c_[ini[:,:2],dt[:,0],ini[:,2:2+H],Z,dt[:,1],ini[:,2+H:],Z]
        nm=len(x)
        depth,f,W,H,K,dW,dH,dK,w=self.mer.table(v,self.steps)
        peaks=[];dpeaks=[]
        saved=[]
        def rhs(y,i):
            k,m=y[:,0],y[:,1]
            if k.min()<.0006 or not np.isfinite(y).all() or abs(m).max()>6:
                raise ArithmeticError('mixed boundary propagation left its regular chart')
            n=(K[i]+m*m)/k;pn=proj(n);mt=Dtheta(m);nt=Dtheta(pn)
            base=np.c_[W[i]*mt+H[i]*(pn-k),W[i]*nt-2*H[i]*m]
            if not jac:return base
            dk,dm=y[:,2:2+nm],y[:,2+nm:]
            dn=(2*m[:,None]*dm-n[:,None]*dk)/k[:,None]
            dn[:,self.dm:]+=dK[i]/k[:,None]
            dn=proj(dn)
            ek=W[i]*Dtheta(dm)+H[i]*(dn-dk);em=W[i]*Dtheta(dn)-2*H[i]*dm
            ek[:,self.dm:]+=mt[:,None]*dW[i]+(pn-k)[:,None]*dH[i]
            em[:,self.dm:]+=nt[:,None]*dW[i]-2*m[:,None]*dH[i]
            return np.c_[base,ek,em]
        def focal(y,i):
            k,m=y[:,0],y[:,1];n=(K[i]+m*m)/k
            gap=np.maximum(np.hypot(k-n,2*m),1e-12)
            for sign in [1,-1]:
                eig=.5*(sign*(k+n)+gap);idx=int(np.argmax(eig));peaks.append(self.rad*eig[idx])
                if jac:
                    dk=y[idx,2:2+nm];dm=y[idx,2+nm:]
                    dn=(2*m[idx]*dm-n[idx]*dk)/k[idx];dn[self.dm:]+=dK[i]/k[idx]
                    dpeaks.append(.5*self.rad*(sign*(dk+dn)+((k[idx]-n[idx])*(dk-dn)+4*m[idx]*dm)/gap[idx]))
        for j,ds in enumerate(np.diff(depth[::2])):
            i=2*j;b=rhs(Y,i);u=Y+b*ds/2;c=rhs(u,i+1);v1=Y+c*ds/2
            d=rhs(v1,i+1);v2=Y+d*ds;e=rhs(v2,i+2)
            if world:saved.append([y[:,:2].copy() for y in (Y,u,v1,v2)])
            if j%max(1,self.steps//3)==0:focal(Y,i)
            Y=Y+ds*(b+2*c+2*d+e)/6
        focal(Y,len(K)-1)
        # All target samples contribute. The L-infinity diagnostics are independent
        # of the RMS normalization used for continuous-variable least squares.
        peaks=np.array(peaks);alpha=1/np.sqrt(self.N);beta=.28/np.sqrt(len(peaks))
        vector=np.r_[alpha*(Y[:,0]-self.k),2*alpha*(Y[:,1]-self.m),beta*np.maximum(peaks-.993,0)]
        info=dict(shape_error=float(abs(Y[:,0]-self.k).max()),mixed_error=float(abs(Y[:,1]-self.m).max()),
                  end_min_k=float(Y[:,0].min()),sampled_r_kappa=float(peaks.max()),ma=float(p.ma),
                  target_k_range=[float(self.k.min()),float(self.k.max())],target_m_peak=float(abs(self.m).max()),
                  rms=float(np.linalg.norm(vector)),intrinsic_end=[float(f[-1]),float(H[-1]*f[-1]),float(K[-1])])
        if jac:
            dend=np.array(dpeaks)*(peaks>.993)[:,None]
            return vector,np.vstack([alpha*Y[:,2:2+nm],2*alpha*Y[:,2+nm:],beta*dend]),info
        if world:return vector,info,(depth,f,W,H,K,w,saved,Y)
        return vector,info


def actual_world(pb,x,record):
    from r940_develop_a_complete_polar_to_polar_position_on_the_seventh_order_reflection_meridian import BoundaryBasis
    p=pb.polar;mer=pb.mer;t=x[0];h=x[1:pb.dm];p.initial(t,h,False)
    N=pb.N;B=mer.B
    P=np.zeros((N,3));E=np.c_[p.er,np.zeros(N)];T=np.c_[p.et,np.zeros(N)]
    normal=np.tile([0.,0.,1.],(N,1));frame=np.stack([P,E,T,normal],axis=1)
    rows=[P.copy()];velocities=[E.copy()];lengths=[0.];accelerations=[]
    def polar_rhs(y,r):
        b=BoundaryBasis(mer.a,r*p.er,p.modes,p.order)
        _,M,mu,_=b.evaluate(p.c,t,B)
        speed=2/B*(1-r*r)
        mat=-M[:,[0,1,1,2]].reshape(N,2,2)/(speed**2*np.sqrt(mu))[:,None,None]
        k=np.einsum('ni,nij,nj->n',p.er,mat,p.er)[:,None]
        m=np.einsum('ni,nij,nj->n',p.er,mat,p.et)[:,None]
        e,et,n=y[:,1],y[:,2],y[:,3]
        return speed*np.stack([e,-k*n,-m*n,k*e+m*et],axis=1),-k*n,float(abs(np.linalg.eigvalsh(mat)).max())
    nr=64;dr=mer.a/nr;peak=0.;cap_integrability=0.
    for i in range(nr):
        rr=i*dr;a,ac,curv=polar_rhs(frame,rr);accelerations.append(ac);peak=max(peak,curv)
        b,_,_=polar_rhs(frame+dr*a/2,rr+dr/2);c,_,_=polar_rhs(frame+dr*b/2,rr+dr/2)
        e,_,_=polar_rhs(frame+dr*c,rr+dr)
        frame+=dr/6*(a+2*b+2*c+e)
        v=rr+dr;lengths.append(2/B*(v-v**3/3));rows.append(frame[:,0].copy());velocities.append(frame[:,1].copy())
        cap_integrability=max(cap_integrability,float(np.linalg.norm(p.derivative(frame[:,0])-2/B*(1-v*v)*v*frame[:,2],axis=1).max()))
    _,ac,curv=polar_rhs(frame,mer.a);accelerations.append(ac);peak=max(peak,curv)
    frame=frame[:,[0,2,1,3]].copy()
    d,f,W,H,K,w,hist,endpoint=record;la=lengths[-1]
    def rhs(y,km,i):
        k,m=km.T;n=(K[i]+m*m)/k
        et,v,nor=y[:,1],y[:,2],y[:,3]
        return w[i]*np.stack([v,-m[:,None]*nor,-n[:,None]*nor,m[:,None]*et+n[:,None]*v],axis=1)
    for j,stages in enumerate(hist):
        i=2*j;ds=d[i+2]-d[i]
        a=rhs(frame,stages[0],i);b=rhs(frame+ds*a/2,stages[1],i+1)
        c=rhs(frame+ds*b/2,stages[2],i+1);e=rhs(frame+ds*c,stages[3],i+2)
        frame+=ds/6*(a+2*b+2*c+e)
        lengths.append(lengths[-1]+ds*(w[i]+4*w[i+1]+w[i+2])/6)
        k,m=(hist[j+1][0] if j+1<len(hist) else endpoint).T
        nn=(K[i+2]+m*m)/k
        rows.append(frame[:,0].copy());velocities.append(frame[:,2].copy());accelerations.append(-nn[:,None]*frame[:,3])
    ids=pb.ii
    XP,TT,VV,NN=[pb.mat[z][ids] for z in ('X','T','V','N')]
    P=frame[:,0];ctr=P.mean(axis=0);dst=XP.mean(axis=0)
    A=np.vstack([P-ctr,frame[:,1],frame[:,2],frame[:,3]])
    Bfit=np.vstack([XP-dst,TT,VV,NN])
    rot,_=orthogonal_procrustes(A,Bfit)
    rows=(np.asarray(rows)-ctr)@rot+dst;vel=np.asarray(velocities)@rot;acc=np.asarray(accelerations)@rot
    d0=XP-rows[-1];d1=VV-vel[-1];d2=-pb.mat['n'][ids,None]*NN-acc[-1]
    # Actual periodic single-position interpolation, with polar center Taylor data
    # and two shared radial jets. Attach to the measured entire shoulder through
    # one quintic positional correction. It is re-priced independently from k,m.
    from scipy.interpolate import BPoly
    from numpy.polynomial import Polynomial
    ll=np.asarray(lengths);curve=BPoly.from_derivatives(ll,[[a,b,c] for a,b,c in zip(rows,vel,acc)])
    test=np.unique(np.r_[ll,(ll[1:]+ll[:-1])/2]);test=test[test>0]
    Y=curve(test);Yv=curve(test,1);Yvv=curve(test,2)
    radius=np.interp(test,ll,np.r_[2/mer.B*(1-(mer.a*np.arange(nr+1)/nr)**2)*(mer.a*np.arange(nr+1)/nr),f[2::2]])
    # The reference radius is evaluated from the actual smooth radial law at each
    # station. At polar off-nodes solve the monotone physical arclength exactly.
    polar=test<=la
    rr=np.interp(test[polar],ll[:nr+1],mer.a*np.arange(nr+1)/nr)
    for j in range(4):rr-=(2/mer.B*(rr-rr**3/3)-test[polar])/(2/mer.B*(1-rr**2))
    radius[polar]=2/mer.B*(1-rr**2)*rr
    if np.any(~polar):
        from scipy.interpolate import CubicHermiteSpline
        inv=CubicHermiteSpline(ll[nr:],d[::2],1/w[::2])
        xx=inv(test[~polar])/mer.D
        radius[~polar]=mer.spline(xx)+mer.basis(xx)@x[pb.dm:]
    ang=lambda y,j:np.moveaxis(p.derivative(np.moveaxis(y,1,0),j),0,1)
    base=[Y,Yv,Yvv];answer={};end=ll[-1]
    rlimit=min(end-la,.90)
    for width in [min(.28,rlimit),min(.62,rlimit),rlimit]:
        Y,Yv,Yvv=[z.copy() for z in base];active=test>=end-width;arg=(end-test[active])/width
        T=Polynomial([0,1]);Z=1-T
        Hs=[1-10*T**3+15*T**4-6*T**5,-width*T*(1+3*T)*Z**3,width**2*T**2*Z**3/2]
        for HH,delta in zip(Hs,[d0,d1,d2]):
            Y[active]+=HH(arg)[:,None,None]*delta
            Yv[active]-=HH.deriv()(arg)[:,None,None]*delta/width
            Yvv[active]+=HH.deriv(2)(arg)[:,None,None]*delta/width**2
        yt=ang(Y,1)/radius[:,None,None];yv=Yv
        ytt=ang(Y,2)/radius[:,None,None]**2;ytv=ang(Yv,1)/radius[:,None,None]
        nn=np.cross(yt,yv);lenN=np.linalg.norm(nn,axis=2);nn/=np.maximum(lenN[:,:,None],1e-50)
        dot=lambda a,b:np.einsum('...i,...i->...',a,b)
        G=np.empty((*Y.shape[:2],2,2));II=np.empty_like(G)
        G[:,:,0,0]=dot(yt,yt);G[:,:,0,1]=G[:,:,1,0]=dot(yt,yv);G[:,:,1,1]=dot(yv,yv)
        II[:,:,0,0]=dot(nn,ytt);II[:,:,0,1]=II[:,:,1,0]=dot(nn,ytv);II[:,:,1,1]=dot(nn,Yvv)
        invG=np.linalg.inv(np.linalg.cholesky(G));Kc=np.linalg.eigvalsh(invG@II@np.swapaxes(invG,-1,-2))
        answer[str(width)]=dict(gram=float(abs(np.linalg.eigvalsh(G)-1).max()),maxcurv=float(abs(Kc).max()),
                                minimum_rank_area=float(lenN.min()),centered_diameter_upper_sample=float(2*np.linalg.norm(Y,axis=2).max()))
    world=dict(position_trace=float(np.linalg.norm(d0,axis=1).max()),tangent_trace=float(np.linalg.norm(d1,axis=1).max()),
               acceleration_trace=float(np.linalg.norm(d2,axis=1).max()),O3_determinant=float(np.linalg.det(rot)),
               polar_curvature=float(peak),polar_Xtheta_error=cap_integrability,actual_splices=answer)
    fields=dict(knots=ll,world_position=rows,world_velocity=vel,world_acceleration=acc,
                end_deltas=np.stack([d0,d1,d2]),theta=p.th)
    return world,fields


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('cfg');ap.add_argument('out',type=Path);ap.add_argument('case',type=int)
    args=ap.parse_args();cfg=json.loads(Path(args.cfg).read_text());case=cfg['cases'][args.case]
    args.out.mkdir(parents=True,exist_ok=True)
    prev=[np.load(x) for x in cfg['shoulders']]
    co,mat=[shoulder(z,cfg['depth']) for z in prev]
    print('RESTORED_FULL_SHOULDER',float(abs(mat['k']-co['k']).max()),float(abs(mat['m']-co['m']).max()),flush=True)
    mer=Meridian(cfg,mat,case['length'],case['knots'])
    out=[];last=None;oldm=0
    for stage,(N,nm,order,step,iters) in enumerate(case['grids']):
        pb=Problem(mer,mat,N,nm,order,step,cfg['r'])
        x=np.zeros(pb.dm+pb.nr);x[0]=case['start']
        if last is not None:
            x[0]=last[0];x[1:oldm]=last[1:oldm];x[pb.dm:]=last[oldm:]
        def save(it,x,info):
            row=dict(case=case['length'],stage=stage,N=N,maximum_mode=nm,iteration=it,
                     parameters=x.tolist(),R=mer.R,D_depth=mer.D,common_match_depth=cfg['depth'],**info)
            out.append(row);(args.out/'summary.json').write_text(json.dumps(out,indent=2))
            print('ONE_STATIC_FULL_CAUCHY_INTERFACE',json.dumps(row),flush=True)
        try:
            y,info=pb.run(x);save(-1,x,info)
            for it in range(iters):
                y,J,info=pb.run(x,jac=True)
                sc=np.maximum(np.linalg.norm(J,axis=0),1e-9)
                A=J/sc;Jreg=.003*np.eye(len(x))
                # Trust is in actual parameters as well as the world-response
                # column scale. Each accepted trial evaluates the entire interface.
                jump=np.r_[.08,np.full(pb.dm-1,.035),np.full(pb.nr,.07)]
                lo=-jump;up=jump.copy();lo[0]=max(lo[0],-.47-x[0]);up[0]=min(up[0],.47-x[0])
                ls=lsq_linear(np.vstack([A,Jreg]),np.r_[-y,np.zeros(len(x))],
                              bounds=(lo*sc,up*sc),lsmr_tol='auto',max_iter=100)
                dx=ls.x/sc
                for alpha in [1,.5,.25,.125,.0625,.03125,.015625,.0078125]:
                    xx=x+alpha*dx
                    try:new,ii=pb.run(xx)
                    except (ArithmeticError,ValueError,np.linalg.LinAlgError):continue
                    if np.linalg.norm(new)<np.linalg.norm(y)*(1-4e-7):
                        x=xx;save(it,x,ii);break
                else:break
            y,info,record=pb.run(x,world=True)
            world,fields=actual_world(pb,x,record)
            save('world',x,dict(**info,**world))
            np.savez_compressed(args.out/f'physical-full-disk-{stage}.npz',**fields)
            np.savez_compressed(args.out/f'physical-interface-{stage}.npz',parameters=x,depth=record[0],radius=record[1],
                                angular_rate=record[2],logradius_rate=record[3],intrinsic_K=record[4],
                                speed=record[5],propagated_km=np.asarray(record[6]),last_km=record[7],
                                polar_height=pb.polar.c,material_angles=pb.theta,shoulder_ids=pb.ii)
            last=x.copy();oldm=pb.dm
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
            out.append(dict(stage=stage,failure=str(err)));(args.out/'summary.json').write_text(json.dumps(out,indent=2))
            print('STATIC_INTERFACE_NUMERICAL_FAILURE',stage,str(err),flush=True)


if __name__=='__main__':main()
