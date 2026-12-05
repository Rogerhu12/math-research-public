"""Redistribute physical center heights, translate a real receiver, and close the outer area."""
import argparse
import copy
import hashlib
import json
import time
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import brentq, linprog

import r939_rotate_the_whole_upper_wide_center_donor_and_fit_positive_horizontal_sections_to_the_two_true_principal_curvatures_area_and_registered_metric as yaw
import r939_redistribute_the_true_physical_height_of_each_rolling_center_section_using_the_signed_schur_window_and_an_exact_total_height as original

reg=yaw.reg
BEND=1/.599


class Law(original.Height):
    def __init__(self,source):
        self.source=source
        self.r=source.r
        self.zl,self.zr=source.zl,source.zr
        self.L=self.zr-self.zl
        inner=np.unique(np.r_[np.arange(1,25)/25,.001,.005,.014,.033,.064,.915,.946,.967,.981,.994,.999])
        self.spline_t=np.r_[[0.]*6,inner,[1.]*6]
        self.n=len(self.spline_t)-6
        self.basis=BSpline(self.spline_t,np.eye(self.n),5)
        self.integral=self.basis.antiderivative()
        self.mass=self.L*(self.spline_t[6:]-self.spline_t[:-6])/6.
        self.free=np.arange(6,self.n-6)
        self.c=np.ones(self.n)
        self.bump=np.zeros(self.n)
        self.bump[self.free]=1.
    def shift(self):
        return self.mass@(self.c-1.)
    def invert(self,z):
        z=np.asarray(z).ravel()
        d=self.shift();lo=self.zl;hi=self.zr+d;inside=(z>lo)&(z<hi)
        out=np.where(z>=hi,z-d,z)
        x=(z[inside]-lo)*self.L/(hi-lo)+lo
        low=np.full_like(x,lo);high=np.full_like(x,self.zr)
        for _ in range(50):
            if not len(x):break
            b,_,A=self.tables(x);err=lo+A@self.c-z[inside]
            if abs(err).max()<2e-13:break
            low=np.where(err<0,x,low);high=np.where(err>0,x,high)
            trial=x-err/(b@self.c);x=np.where((low<=trial)&(trial<=high),trial,(low+high)*.5)
        else:raise ArithmeticError('increasing height inverse did not resolve the requested orbit point')
        out[inside]=x
        return out
    def center(self,z,p):
        x=self.invert(z);b,d,_=self.tables(x)
        l=b@self.c;lp=d@self.c
        outside=(x<self.zl)|(x>self.zr)
        l[outside]=1.;lp[outside]=0.
        return self.transform(self.source.center(x,p),l,lp)


class Shifted:
    def __init__(self,donor,d):
        self.donor=donor;self.d=d
    def section(self,z,u):
        return self.donor.section(z-self.d,u)


class Surface:
    def __init__(self,law):
        s=law.source;d=law.shift()
        self.r=s.r;self.time=s.time;self.left=s.left
        self.right=Shifted(s.right,d);self.receiver=Shifted(s.receiver,d)
        self.zl=s.zl;self.zr=s.zr+d
        self.body=copy.copy(s.body);self.body.H=s.body.H+d
        self.center=law.center


class Quadrature:
    def __init__(self,law,order,angles,phase):
        src=law.source;old=src.src;self.r=src.r
        knots=np.unique(np.r_[old.curve.x,old.zl+src.L*src.knots,old.zl+src.L*old.spline.t,
                              old.zl+src.L*law.spline_t,old.zl+old.d,old.zr-old.d])
        t,weights=np.polynomial.legendre.leggauss(order)
        zz=(knots[:-1,None]+np.diff(knots)[:,None]*(1+t)/2).ravel()
        self.weights=(np.diff(knots)[:,None]*weights/2).ravel()
        phi=(np.arange(angles)+phase)*yaw.PER/angles
        Z,P=np.meshgrid(zz,phi,indexing='ij')
        self.H=src.center(Z.ravel(),P.ravel()).reshape(6,len(zz),angles)
        self.z=zz;self.phi=phi;self.B,self.D,_=law.tables(zz)
        self.fixed=yaw.fixed_area(src,1087 if order<4 else 1607,phase)
    def area(self,c,mode,gradient=False):
        h,p,_,v,b,rho=self.H;l=(self.B@c)[:,None]
        T=np.hypot(l,p);r=self.r
        if mode=='rho':
            val=rho*T+r*(l+p*np.arctan(p/l))
            der=rho*l/T+r*l*l/T**2
        else:
            val=h*T-v*p*b/T+r*(l+p*np.arctan(p/l))
            der=h*l/T+v*p*b*l/T**3+r*l*l/T**2
        val=self.fixed+yaw.PER*(self.weights@val.mean(axis=1))
        if not gradient:return float(val)
        return float(val),yaw.PER*((self.weights*der.mean(axis=1))@self.B)
    def curvature(self,c):
        l=(self.B@c)[:,None];lp=(self.D@c)[:,None]
        H=original.Height.transform(self.H,l,lp)
        h,k,E=yaw.spectra(H,self.r) if H.ndim==2 else yaw.spectra(H.reshape(6,-1),self.r)
        i=np.argmin(h);j,u=np.unravel_index(i,self.H.shape[1:])
        return dict(center=float(h[i]),outer=[float(k.min()),float(k.max())],
                    site=[float(self.z[j]),float(self.phi[u])],height=float(E.min()))
    def constraints(self,law,c):
        h,p,k,_,b,rho=self.H;l=(self.B@c)[:,None];lp=(self.D@c)[:,None]
        t=np.hypot(l,p);y=np.clip(b/(l/t+BEND*rho),-.90,.90)
        F=t**3-l*l*y*y/t+(2*b*y-BEND*rho*y*y)*l
        dF=3*l*t-y*y*l*(l*l+2*p*p)/t**3+2*b*y-BEND*rho*y*y
        gap=(k*l-p*lp-BEND*F)/t**3
        # Keep actual angular maxima at every height, and all previously missed near-bound cells.
        row=np.arange(len(self.z))[:,None]
        a=np.argsort(gap,axis=1)[:,-6:]
        ix=np.unique(np.r_[np.ravel_multi_index((np.broadcast_to(row,a.shape),a),gap.shape).ravel(),
                           np.flatnonzero(gap>gap.max()-.12)[::3],np.arange(gap.size)[::31]])
        j,u=np.unravel_index(ix,gap.shape);d=self.D[j][:,law.free];bb=self.B[j][:,law.free]
        return ((k[j,u]-BEND*dF[j,u])[:,None]*bb-p[j,u,None]*d)/t[j,u,None]**3,gap[j,u]


def close_area(law,q,c,target):
    free=law.free
    lo=.46-min(c[free]);hi=2.35-max(c[free])
    if lo>hi:return None
    def value(v):return q.area(c+v*law.bump,'parts')-target
    left,right=value(lo),value(hi)
    if left>0 or right<0:return None
    root=brentq(value,lo,hi,xtol=3e-14)
    new=c+root*law.bump
    if not (-.31<law.mass@(new-1.)<.34):return None
    return new,float(root)


def solve(law,work,fine,target,rounds):
    original_clock=law.c.copy()
    root=close_area(law,work,law.c,target)
    if root is None:return dict(issue='area target outside allowed physical height shift')
    law.c=root[0];history=[]
    for i in range(rounds):
        c=law.c.copy();rows=[];rhs=[]
        for q in (work,fine):
            jac,ex=q.constraints(law,c)
            rows.append(np.column_stack((jac,-np.ones(len(ex)),np.zeros(len(ex)))))
            rhs.append(-ex)
        def add(A,b,reg=False):
            rows.append(np.column_stack((A,np.zeros(len(A)),np.full(len(A),-1. if reg else 0.))))
            rhs.append(np.broadcast_to(b,len(A)))
        a=law.mass[law.free];d=law.mass@(c-1)
        add(a[None,:],.33-d);add(-a[None,:],.30+d)
        eye=np.eye(law.n)[:,law.free];add(eye,0.,True);add(-eye,0.,True)
        ad=np.diff(np.eye(law.n),n=2,axis=0)[:,law.free];curv=np.diff(c,n=2)
        add(ad,.48-curv);add(-ad,.48+curv)
        A,g=work.area(c,'parts',True)
        bound=[(max(-.35,.46-c[j]),min(.35,2.35-c[j])) for j in law.free]+[(0,None),(0,None)]
        sol=linprog(np.r_[np.zeros(len(law.free)),1.,.003],A_ub=np.vstack(rows),b_ub=np.concatenate(rhs),
                    A_eq=np.r_[g[law.free],0.,0.][None,:],b_eq=[target-A],bounds=bound,method='highs-ipm')
        if not sol.success:
            history.append(dict(issue=sol.message));break
        base=fine.curvature(c);best=base['center'];chosen=None;rec=dict(before=base,trials=[],lp=sol.x[-2:].tolist())
        for amp in (1.,.70,.42,.24,.12,.06):
            seed=c.copy();seed[law.free]+=amp*sol.x[:-2]
            result=close_area(law,work,seed,target)
            if result is None:continue
            trial,delta=result;y=fine.curvature(trial);k=y['center']
            rec['trials'].append([amp,k,delta,float(law.mass@(trial-1))])
            if k>best+2e-6:best=k;chosen=trial;rec['accepted']=amp
        history.append(rec)
        if chosen is None:break
        law.c=chosen
        if best>-1/.599+.001:break
    return dict(start=fine.curvature(original_clock),area_root=root[1],history=history,
                end=fine.curvature(law.c),height_shift=float(law.shift()),speed=[float(law.c.min()),float(law.c.max())])


def material(law,wide,coeff,x,u,need_columns=False):
    s=law.source;left,right,lo,hi=reg.donors(s.src,wide)
    d=law.shift()
    def hard(x,u):
        W=yaw.rotate(right(x,u),s.angle)
        W[0,:,2]+=d
        return W
    M=reg.mat.Material(left,hard,.18,lock=.001,stop=.0017,ramp=.0017)
    labels=reg.Labels();labels.co=coeff
    A,B,basis=labels.mapping(x.ravel(),u.ravel())
    w0,b0,_=M.labels(A[0],B[0]);w=reg.mat.pull(w0,A,B);b=reg.mat.pull(b0,A,B)
    O=yaw.Orbit(law.center,s.r,.18,lo,hi+d,34,61)
    orig,rep=O.evaluate(w[0],b[0]);Y=yaw.compose(orig,w,b)
    W=Y.reshape((6,)+x.shape+(3,))
    harddiff=[float(abs(W[:,j]-f(x[j],u[j])).max()) for j,f in ((0,left),(-1,hard))]
    T=W[1:3].transpose(1,2,0,3);G=T@T.swapaxes(-2,-1)
    if need_columns:
        plain=yaw.compose(orig,w0,b0);zero=np.zeros_like(basis[:3])
        DA=np.concatenate((basis[:3],zero),axis=2);DB=np.concatenate((zero,basis[:3]),axis=2)
        dW=reg.diff.material_columns(plain,A,B,np.zeros((3,x.size,3,labels.size)),DA,DB)
        return G.reshape(-1,2,2),reg.diff.metric_variation(Y,dW)
    return W,G,harddiff,rep['minimum_positive_flow_support']


def relax(law,wide,c,layouts,refs):
    hist=[]
    for _ in range(2):
        targets=[];rows=[]
        for j,(x,u) in enumerate(layouts):
            G,D=material(law,wide,c,x,u,True)
            mu,V=yaw.metric_row(refs[j].reshape(-1,2,2),G)
            for i in range(2):
                unit=V[:,:,i];v=np.einsum('ni,nijk,nj->nk',unit,D,unit)/mu[:,i,None]
                z=np.log(mu[:,i]);rows.extend((v,-v));targets.extend((-z,z))
        bb=np.concatenate(targets);A=np.vstack(rows);old=float(-bb.min())
        lp=linprog(np.r_[np.zeros(c.size),1.],A_ub=np.column_stack((A,-np.ones(len(A)))),
                   b_ub=bb,bounds=[(-.014,.014)]*c.size+[(0,None)],method='highs-ipm')
        if not lp.success:break
        step=lp.x[:-1].reshape(c.shape);rec=dict(before=old,line=[]);hist.append(rec)
        for alpha in (1.,.5,.22):
            candidate=c+alpha*step
            if reg.Labels().jac_bound(candidate).max()>=.82:continue
            loss=0.
            for j,(x,u) in enumerate(layouts):
                G=material(law,wide,candidate,x,u)[1]
                lo,hi=yaw.err(refs[j].reshape(-1,2,2),G.reshape(-1,2,2))
                loss=max(loss,abs(np.log(lo)),abs(np.log(hi)))
            rec['line'].append([alpha,loss])
            if loss<old-1.e-6:
                c=candidate.copy();rec['accepted']=alpha;break
        else:break
    return c,hist


def main():
    cli=argparse.ArgumentParser()
    for name in ('input','config','out'):cli.add_argument('--'+name,type=Path,required=True)
    a=cli.parse_args();cfg=json.loads(a.config.read_bytes());a.out.mkdir(exist_ok=True)
    A=yaw.outer.before.Archive(a.input/'enlarged_return');P=yaw.outer.before.Archive(a.input/'yaw_source')
    fam=A.summary['families'][2];par=fam['parameters']
    def read(k,n):return yaw.receiver.op.prior.before.read(a.input/k,cfg[k][n])
    n=read('native','samples');nets=[read('joint_return','net'+str(i)) for i in range(5)]
    amps=[read('moment_return','amp'+str(i))['amp'] for i in range(5)]
    F=yaw.receiver.op.physical.transport.Family(n,cfg['shifted']['ring'],nets,amps,cfg['moving_center_spectra'],.48,cfg['outer_transport'])
    F.schedule=dict(cfg['outer_transport'],initial_H=par['H0'],terminal_H=par['H1'])
    left=yaw.receiver.old.ports.Donor(F.wide,False,.30)
    bank=np.stack([A.member(f['file'])['weights'] for f in fam['anchors']])
    layouts=[yaw.nodes(22,41,.247),yaw.nodes(30,57,.571)]
    target=[];refs=[];doc=dict(status='running',frames=[]);start=time.perf_counter_ns()
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        (a.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def save(tag,**data):
        path=a.out/tag;np.savez_compressed(path,**data);raw=path.read_bytes()
        return dict(name=tag,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
    for f in P.summary['frames']:
        tau=f['time'];j=next(i for i,fr in enumerate(fam['frames']) if fr['time']==tau)
        fr=fam['frames'][j];old,_,_=F.field(tau);mirror=A.member(fr['mirror_curve']);co=P.member(f['coefficients'])
        base=yaw.receiver.Body(old.body,cfg['round_centers'],tau,par,left,mirror['z'][0],.30,cached=(mirror,fr['mirror_displacements']))
        base.weights=np.einsum('i,ijk->jk',yaw.outer.paid.audit.weights(tau),bank)
        src=yaw.Center(base,float(co['phases'][1]));src.co=co['weights'];law=Law(src)
        row=dict(time=tau);doc['frames'].append(row);write()
        work=Quadrature(law,3,85,.251);fine=Quadrature(law,5,137,.483)
        if j==0:target=[q.area(law.c,'parts') for q in (work,fine)]
        else:row['solve']=solve(law,work,fine,target[0],6)
        row['true_areas']=[[q.area(law.c,mode) for mode in ('parts','rho')] for q in (work,fine)]
        row['area_differences']=[x[0]-s for x,s in zip(row['true_areas'],target)]
        row['independent_peak']=fine.curvature(law.c)
        row['law']=save('true-height-lapse-'+str(j)+'.npz',coefficients=law.c,knots=law.spline_t)
        write()
        body=Surface(law);row['contacts'],data=yaw.outer.paid.measures(body,n,F.wide,tau,.3,61,109,.387)
        row['physical']=save('true-height-physical-'+str(j)+'.npz',**data);row['material']=[];labels=co['labels'].copy()
        if j and len(refs)==2:
            try:labels,row['label_updates']=relax(law,F.wide,labels,layouts,refs)
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:row['label_issue']=repr(exc)
        row['labels']=save('two-full-material-labels-'+str(j)+'.npz',coefficients=labels)
        for i,(x,u) in enumerate(layouts):
            try:
                W,G,hard,trans=material(law,F.wide,labels,x,u)
                if j==0:refs.append(G.copy())
                if i>=len(refs):raise ValueError('missing the initial new-grid metric')
                spec=yaw.err(refs[i].reshape(-1,2,2),G.reshape(-1,2,2))
                row['material'].append(dict(spectrum=spec,hard=hard,flow=trans,
                    file=save('true-height-material-'+str(j)+'-'+str(i)+'.npz',W=W,G=G,x=x,u=u)))
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:row['material'].append(dict(issue=repr(exc)))
        write()
    doc['status']='complete';write()
if __name__=='__main__':main()
