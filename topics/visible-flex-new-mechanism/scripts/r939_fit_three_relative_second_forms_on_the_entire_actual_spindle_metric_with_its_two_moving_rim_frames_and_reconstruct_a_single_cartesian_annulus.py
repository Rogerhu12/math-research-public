"""Fit a symmetric second form on the mixed-curvature material annulus and develop its actual Cartesian surface between both supplied hard rims."""
import argparse
import json
import time
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.sparse.linalg import splu
from scipy.spatial.transform import Rotation

import r939_propagate_the_tapered_second_form_across_the_actual_material_interface_into_the_first_negative_gauss_curvature_part_of_the_shared_free_spindle as collar
import r939_transport_the_entire_true_spindle_by_a_nonzero_quaternion_blend_of_both_actual_rim_frames_and_correct_its_cartesian_boundary_jets as transport

arc=collar.arc
g=collar.g
TAU=2*np.pi
sc=lambda x:x[...,None]


def radial(x,sites,der=0):
    knots=np.r_[[sites[0]]*3,sites,[sites[-1]]*3]
    basis=BSpline(knots,np.eye(len(knots)-4),3)
    return basis(x,der)[:,1:-1]


def angle(u,n,der=0):
    # Periodic positive cubic partition; half-period wrapping is outside
    # the compact support because every configured n exceeds four.
    d=(u[:,None]/TAU*n-np.arange(n)+n/2)%n-n/2
    t=abs(d)
    if der==0:return np.where(t<1,2/3-t*t+t**3/2,np.maximum(2-t,0)**3/6)
    return np.sign(d)*np.where(t<1,-2*t+1.5*t*t,-.5*np.maximum(2-t,0)**2)*n/TAU


def diag(v):
    return sparse.diags(v,format='csr')


def sp(A):
    return sparse.csr_matrix(A)


def flatten(W):
    return g.geometric(W.reshape(6,-1,3))


def profile(x):
    d=x*x*(3-2*x)
    return np.stack((1-d,d),axis=1),np.stack((-6*x*(1-x),6*x*(1-x)),axis=1)


class Rims:
    def __init__(self,hard,t):
        self.hard=hard;self.t=t
        u=TAU*np.arange(1536)/1536;self.f=arc.spec.integ.Harmonic(u);self.change=[]
        for end in (0,1):
            before=hard.get(bool(end),0.,np.array([float(end)]),u)[:,0]
            after=hard.get(bool(end),t,np.array([float(end)]),u)[:,0]
            self.change.append((g.geometric(after)['II']-g.geometric(before)['II']).T)

    def lift(self,x,u,dx=0,du=0):
        P=profile(x)[dx]
        rows=np.stack([self.f.periodic(c,u,du) for c in self.change])
        return np.einsum('xe,euc->xuc',P,rows).reshape(-1,3)


class Form:
    def __init__(self,W,x,u,rim,sites,n):
        self.shape=(len(x),len(u));self.data=flatten(W);self.reference=W
        self.x=x;self.u=u;self.sites=sites;self.n=n
        R,Rx=radial(x,sites),radial(x,sites,1);U,Uu=angle(u,n),angle(u,n,1)
        B=sparse.kron(sp(R),sp(U),format='csr')
        Bx=sparse.kron(sp(Rx),sp(U),format='csr');Bu=sparse.kron(sp(R),sp(Uu),format='csr')
        self.B=B;self.nb=B.shape[1]
        self.p=rim.lift(x,u);px=rim.lift(x,u,dx=1);pu=rim.lift(x,u,du=1)
        G=self.data['G'];self.C=np.linalg.inv(np.linalg.cholesky(G));self.det=np.linalg.det(G)
        gam=self.data['ga'];self.h0=self.data['II'].T
        self.cod=[];self.src=[]
        for i,co in enumerate(((gam[1,0],gam[1,1]-gam[0,0],-gam[0,1]),
                               (gam[2,0],gam[2,1]-gam[1,0],-gam[1,1]))):
            mats=[diag(z)@B for z in co];mats[i]=mats[i]-Bu;mats[i+1]=mats[i+1]+Bx
            self.cod.append(sparse.hstack(mats,format='csr'))
            self.src.append(px[:,i+1]-pu[:,i]+np.sum(np.stack(co,axis=1)*self.p,axis=1))
        self.cd=[];self.cf=[]
        for i in (0,1):
            weights=self.C[:,i,:]/np.sqrt(self.det)[:,None]
            self.cd.append(diag(weights[:,0])@self.cod[0]+diag(weights[:,1])@self.cod[1])
            self.cf.append(weights[:,0]*self.src[0]+weights[:,1]*self.src[1])

    def read(self,c):
        return self.p+self.B@c.reshape(3,self.nb).T

    def rows(self,c,weight,need=True):
        q=self.read(c);h=self.h0+q;L,M,N=h.T
        ga=(self.h0[:,2]*q[:,0]+self.h0[:,0]*q[:,2]-2*self.h0[:,1]*q[:,1]+q[:,0]*q[:,2]-q[:,1]**2)/self.det
        I=np.stack((L,M,M,N),axis=1).reshape(-1,2,2)
        k,v=np.linalg.eigh(self.C@I@self.C.transpose(0,2,1))
        residuals=[(A@c+b)*weight[0] for A,b in zip(self.cd,self.cf)]+[ga*weight[1]]
        jac=[weight[0]*A for A in self.cd]
        if need:jac.append(weight[1]*sparse.hstack([diag(z/self.det)@self.B for z in (N,-2*M,L)],format='csr'))
        for j in (0,1):
            bound=1/.29628
            ki=k[:,j];excess=ki-np.clip(ki,-bound,bound)
            ray=np.einsum('nji,nj->ni',self.C,v[:,:,j])
            active=np.flatnonzero(excess)
            residuals.append(weight[2]*excess[active])
            if need:
                jac.append(weight[2]*sparse.hstack([diag(z[active])@self.B[active] for z in
                         (ray[:,0]**2,2*ray[:,0]*ray[:,1],ray[:,1]**2)],format='csr'))
        stats=dict(codazzi=[float(np.max(abs(A@c+b))) for A,b in zip(self.cd,self.cf)],
                   gauss=float(np.max(abs(ga))),principal=[float(k.min()),float(k.max())],
                   curvature_violation=float(np.max(np.maximum(abs(k)-1/.29628,0.))))
        rms=lambda v:np.linalg.norm(v)/np.sqrt(len(ga))
        stats['rms']=[float(rms(r)) for r in residuals]
        return (sparse.vstack(jac,format='csr') if need else None),np.concatenate(residuals),stats


def skew(q):
    x,y,z=q.T;a=0*x
    return np.stack((a,-z,y,z,a,-x,-y,x,a),axis=1).reshape(-1,3,3)


def jr(q):
    v=np.linalg.norm(q,axis=1);E=skew(q)
    # Stable series near the origin also covers a zero form and exact identity.
    z=v*v;large=v>1.e-3;A=.5-z/24+z*z/720;B=1/6-z/120+z*z/5040
    A[large]=(1-np.cos(v[large]))/z[large]
    B[large]=(v[large]-np.sin(v[large]))/(z[large]*v[large])
    return np.eye(3)-A[:,None,None]*E+B[:,None,None]*(E@E)


def apply(R,v):
    return np.einsum('nij,nj->ni',R,v)


def basis_end(M,U):
    # Three physical columns for each radial control, spread over periodic
    # angular controls with precisely the same local basis as the form.
    return sparse.hstack([diag(q)@U for q in M.T],format='csr')


class Develop:
    def __init__(self,src,rims,x,u,sites,n):
        self.x=x;self.u=u;self.sites=sites;self.n=n;self.rims=rims
        mid=(x[1:]+x[:-1])/2
        self.W=src.read(x,u);self.M=src.read(mid,u)
        self.dual=[];self.normal=[]
        for j in range(len(mid)):
            geo=g.geometric(self.M[:,j]);self.dual.append(geo['dual']);self.normal.append(geo['n'])
        self.r=radial(mid,sites);self.re=radial(x,sites);self.a=angle(u,n)
        self.lift=rims.lift(mid,u).reshape(len(mid),len(u),3)
        self.le=rims.lift(x,u).reshape(len(x),len(u),3)
        left=rims.hard.get(False,rims.t,np.array([0.]),u)[:,0]
        self.right=rims.hard.get(True,rims.t,np.array([1.]),u)[:,0]
        self.R0=g.frame(left)@g.frame(self.W[:,0]).transpose(0,2,1)
        self.R1=g.frame(self.right)@g.frame(self.W[:,-1]).transpose(0,2,1)
        self.Y0=left[0]
        self.U=sp(self.a)

    def integrate(self,c,jac=False,save=False):
        nR=self.r.shape[1];nr=len(self.u)
        # The meridional connection contains h_xx and h_xu. The third
        # component enters Gauss, Codazzi and principal bounds in Form.rows.
        coeff=c.reshape(3,nR,self.n);per=np.einsum('ua,jra->urj',self.a,coeff)
        hm=self.lift+np.einsum('xr,urj->xuj',self.r,per)
        R=self.R0.copy();Y=self.Y0.copy()
        if jac:yj=np.zeros((nr,3,2*nR));rj=yj.copy()
        records=[(Y.copy(),R.copy())] if save else None
        for j,dt in enumerate(np.diff(self.x)):
            spin=np.cross(self.dual[j],self.normal[j][:,None,:])
            vec=dt*np.einsum('ui,uij->uj',hm[j,:,:2],spin)
            h=Rotation.from_rotvec(vec/2).as_matrix();e=Rotation.from_rotvec(vec).as_matrix()
            delta=self.W[0,j+1]-self.W[0,j];Q=R@h
            if jac:
                dq=dt*np.einsum('r,ujk->ukjr',self.r[j],spin).reshape(nr,3,2*nR)
                half=h.transpose(0,2,1)@rj+jr(vec/2)@dq/2
                yj-=Q@skew(delta)@half
                rj=e.transpose(0,2,1)@rj+jr(vec)@dq
            Y+=apply(Q,delta);R=R@e
            if save:records.append((Y.copy(),R.copy()))
        pose=self.R1.transpose(0,2,1)@R
        log=Rotation.from_matrix(pose).as_rotvec()
        residual=np.column_stack((Y-self.right[0],log))
        if not save and np.max(np.linalg.norm(log,axis=1))>np.pi-1.e-6:raise ArithmeticError('rotation-log cut')
        if save:
            h=self.le+np.einsum('xr,urj->xuj',self.re,per);D=[]
            for j,(v,R) in enumerate(records):
                W=self.W[:,j];N=g.geometric(W)['n']
                D.append(np.stack((v,apply(R,W[1]),apply(R,W[3]+h[j,:,0,None]*N))))
            return np.asarray(D),residual
        A=None
        if jac:
            J=np.concatenate((yj,np.linalg.solve(jr(log),rj)),axis=1)
            zero=sparse.csr_matrix((nr,nR*self.n))
            A=sparse.vstack([sparse.hstack((basis_end(J[:,j],self.U),zero),format='csr') for j in range(6)],format='csr')
        return A,residual.T.ravel(),dict(position=float(np.linalg.norm(residual[:,:3],axis=1).max()),
                    frame=float(np.linalg.norm(residual[:,3:],axis=1).max()))


class Cache:
    def __init__(self,source):
        self.source=source;self.saved={}
    def read(self,x,u):
        k=(np.asarray(x).tobytes(),np.asarray(u).tobytes())
        if k not in self.saved:self.saved[k]=self.source.read(x,u)
        return self.saved[k]


def warm_start(rims,sites,n,W,Y,x,u):
    inside=(x>=0.)&(x<=1.)
    x=x[inside];W=W[:,inside];Y=Y[:,inside]
    old=flatten(W);new=flatten(Y)
    G=np.linalg.cholesky(old['G']);C=np.linalg.inv(np.linalg.cholesky(new['G']))
    def sym(z):
        l,m,p=z
        return np.stack((l,m,m,p),axis=1).reshape(-1,2,2)
    H=C@sym(new['II'])@C.transpose(0,2,1)
    val,V=np.linalg.eigh(H);H=(V*np.clip(val,-3.3,3.3)[:,None,:])@V.transpose(0,2,1)
    D=G@H@G.transpose(0,2,1)-sym(old['II'])
    target=D[:,[0,0,1],[0,1,1]]-rims.lift(x,u)
    B=sparse.kron(sp(radial(x,sites)),sp(angle(u,n)),format='csc')
    sol=splu((B.T@B+.001*sparse.eye(B.shape[1],format='csc')).tocsc()).solve(B.T@target)
    return sol.T.ravel()


def finite_development(dev,c,body,fields):
    grid=dev.x;angles=dev.u
    R,end=dev.integrate(c,save=True)
    raw=body.eval(grid,angles,dev.W)
    D=R-raw[[0,1,3]].transpose(1,0,2,3)
    card=arc.poly(np.array([0.,1.]),D[[0,-1]].swapaxes(0,1))
    mismatch=np.max(abs(D[[0,-1]]),axis=(0,2,3)).tolist()
    for j in range(3):D[:,j]-=card(grid,j)
    D[0]=0;D[-1]=0
    P=arc.poly(grid,D.swapaxes(0,1));rows=[]
    for x,u,W,B in fields:
        inside=(x>0.)&(x<1.)
        Y=B.copy()
        if np.any(inside):
            V=arc.project(np.stack([P(x[inside],j) for j in range(3)]),angles,u)
            Y[:,inside]+=V
        report=transport.graph.full(Y,W,x,u);rows.append((Y,report))
    return rows,D,mismatch


def physical_rank(rows):
    return max(max(abs(np.log(np.maximum(1.e-15,z['mu']))))+
        1.6*np.log1p(max(0.,.29628*max(abs(np.asarray(z['principal'])))-1))+
        4*max(v['penetration'] for v in z['normal_balls']) for y,z in rows)


def compute(a,c):
    start=time.perf_counter();cfg=c['form_boundary'];hard=transport.CachedHard(a,c)
    src=Cache(collar.Native(collar.original.Source(a,c)))
    sites=np.asarray(cfg['radial_knots']);n=cfg['angular_controls']
    cells=np.asarray(cfg['integration']);u=TAU*(np.arange(cfg['angular_nodes'])+.1833)/cfg['angular_nodes']
    ux=TAU*(np.arange(cfg['fit_angles'])+.113)/cfg['fit_angles']
    fit_x=np.unique(np.r_[sites[:-1]+.261*np.diff(sites),sites[:-1]+.72*np.diff(sites),np.linspace(.009,.991,34)])
    Wfit=src.read(fit_x,ux)
    with np.load(a.input/'saved_reference'/'clean-reference-0.npz') as z:
        xwarm=z['x'];uwarm=z['u'];Wwarm=arc.spec.warp(z['W'])
    with np.load(a.input/'sweep_parent'/c['sweep_parent']['field']['name']) as z:
        xhold=z['x'];uhold=z['u'];Whold=z['W']
    fresh_x=np.unique(np.r_[0.,1.,.00035,.00075,.0017,.00242,cells[:-1]+.419*np.diff(cells)])
    fresh_u=TAU*(np.arange(123)+.437)/123;fresh=src.read(fresh_x,fresh_u)
    out=dict(status='in progress',times=[])
    def save():
        out['seconds']=time.perf_counter()-start
        (a.out/'summary.json').write_text(json.dumps(out,allow_nan=False)+'\n')
    save()
    for item in cfg['stages']:
        t=item['t'];rims=Rims(hard,t);H=Form(Wfit,fit_x,ux,rims,sites,n)
        dev=Develop(src,rims,cells,u,sites,n)
        with np.load(a.input/'bridge_prior'/item['field']) as z:
            assert np.array_equal(z['x'],xwarm) and np.array_equal(z['u'],uwarm);prior=z['W']
        startfield=warm_start(rims,sites,n,Wwarm,prior,xwarm,uwarm)
        weight=cfg['weights'];factor=cfg['pose_weight']*np.sqrt(len(fit_x)*len(ux)/len(u))
        body=transport.World(hard,t,TAU*np.arange(640)/640,*item['quaternion_parameters'])
        fields=[(x,v,W,body.eval(x,v,W)) for x,v,W in ((xhold,uhold,Whold),(fresh_x,fresh_u,fresh))]
        def eval_at(v,jac=False):
            B,r,s=H.rows(v,weight,jac);A,f,ps=dev.integrate(v,jac)
            values=np.r_[r,factor*f];rank=np.linalg.norm(values)/np.sqrt(len(fit_x)*len(ux))
            return (sparse.vstack((B,factor*A),format='csr') if jac else None),values,float(rank),s,ps
        initial=[]
        for scale in (0.,.35,.7,1.):
            k=startfield*scale;_,_,cost,meas,pe=eval_at(k)
            initial.append((cost,scale,meas,pe))
        _,scale,_,_=min(initial,key=lambda s:s[0]);coef=scale*startfield
        eps=1.e-6;vtest=np.random.default_rng(735201).normal(size=len(coef))*.016
        J,r,cost,meas,pe=eval_at(coef,True)
        dL=dev.integrate(coef+eps*vtest)[1];dR=dev.integrate(coef-eps*vtest)[1]
        dA=dev.integrate(coef,jac=True)[0]@vtest
        fd_pose=float(np.max(abs((dL-dR)/(2*eps)-dA)/(1+abs(dA))))
        # Gauss and Codazzi always occupy the first three full-grid blocks;
        # changing active eigenvalue masks cannot corrupt this independent FD.
        hh=len(fit_x)*len(ux)*3
        E1=H.rows(coef+eps*vtest,weight,False)[1][:hh];E2=H.rows(coef-eps*vtest,weight,False)[1][:hh]
        dA=J[:hh]@vtest
        fd_forms=float(np.max(abs((E1-E2)/(2*eps)-dA)/(1+abs(dA))))
        if max(fd_pose,fd_forms)>2.e-5:raise ArithmeticError(('form/pose variation',fd_pose,fd_forms))
        best=None;history=[]
        def keep(step,coef):
            nonlocal best
            yz,D,gap=finite_development(dev,coef,body,fields)
            # Use the first comparison set for selection; the second distinct
            # set is reported for each retained full physical reconstruction.
            value=physical_rank(yz[:1])
            if best is None or value<best[0]:
                best=(value,step,coef.copy(),D,gap,yz)
            return dict(boundary_jet_correction=gap,physical=[dict(mu=k['mu'],principal=k['principal'],
                     ball=[b['penetration'] for b in k['normal_balls']]) for q,k in yz])
        hist=dict(step=0,cost=cost,codazzi_gauss_curvature=meas,end=pe);hist.update(keep(0,coef));history.append(hist)
        for step in range(1,cfg['steps']+1):
            J,r,cost,meas,pe=eval_at(coef,True);d=J.power(2).sum(axis=0).A1
            rhs=-J.T@r
            sol=splu((J.T@J+diag(.001*d+.018)).tocsc()).solve(rhs)
            trust=min(1.,2./max(2.,float(np.max(abs(sol)))));sol*=trust
            trials=[];pick=None
            for amp in (1.,.52,.23,.09,.033,.012):
                q=coef+amp*sol
                try:_,_,val,me,ep=eval_at(q)
                except ArithmeticError:continue
                trials.append([amp,val])
                if val<cost-1.e-7 and (pick is None or val<pick[0]):pick=(val,amp,q,me,ep)
            if pick is None:
                history.append(dict(step=step,stopped=trials));break
            cost,amp,coef,meas,pe=pick;hist=dict(step=step,cost=cost,amp=amp,trials=trials,codazzi_gauss_curvature=meas,end=pe)
            hist.update(keep(step,coef));history.append(hist)
        value,k,bestc,D,gap,yz=best
        result=dict(t=t,initial=initial,fd_pose=fd_pose,fd_forms=fd_forms,iterations=history,physical_selection=k,
             coefficients=arc.spec.save_npz(a.out/f'relative-full-form-{t}.npz',knots=sites,angles=np.array(n),c=bestc,last=coef,
                                             x=cells,u=u,cartesian_correction=D),actual=[])
        for i,((x,v,W,B),(Y,stat)) in enumerate(zip(fields,yz)):
            stat['file']=arc.spec.save_npz(a.out/f'actual-developed-full-form-{t}-{i}.npz',x=x,u=v,W=Y)
            result['actual'].append(stat)
        out['times'].append(result);save()
    out['status']='complete';save()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('input','out','config'):p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);compute(a,json.loads(a.config.read_bytes()))
