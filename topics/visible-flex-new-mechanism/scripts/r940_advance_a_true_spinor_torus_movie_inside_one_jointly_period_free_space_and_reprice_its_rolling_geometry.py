"""Construct an all-time period-canceling spin space and price its physical movie."""
import json
import pathlib
import time
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import pdist

import r940_construct_one_material_spinor_subspace_with_zero_torus_harmonic_periods_and_zero_integrals_on_two_real_generating_curves as periods
import r940_continue_quaternionic_dirac_eigenspaces_on_the_actual_periodic_torus_with_a_shared_density_and_six_world_periods as parent
spin,movie,lift=parent.spin,parent.movie,parent.lift
R=.9482


def cross_fields(q,orb):
    fields=[];ids=[]
    for i in range(q.shape[1]):
        for j in range(i+1):
            a=spin.mul(spin.mul(spin.conj(q[:,i,None]),spin.imag(orb.T)),q[:,j,None])[...,1:]
            # Its imaginary part already equals the symmetric polarization
            # because the reference coframe is purely imaginary.
            fields.append(orb.potential(a+orb.T))
            ids.append((i,j))
    return np.array(ids),np.asarray(fields)


def weights(a,ids):
    i,j=ids.T;scale=1.+(i!=j)
    v=scale*a[i]*a[j];v[0]-=1.
    b=np.eye(len(a))
    dv=scale[:,None]*(a[i,None]*b[j]+a[j,None]*b[i])
    return v,dv


def smat(v):return v[:,[0,1,1,2]].reshape(len(v),2,2,*v.shape[2:])


class Physical:
    def __init__(self,P,orb,coeff,ids,shape,shift):
        self.x=(lift.grid(*shape)+shift)%1
        self.base=lift.rational_six(P,self.x);self.mark0=lift.rational_six(P,movie.MARKS)[:,0]
        self.markfield=np.asarray([movie.direct_coefs(orb,c,movie.MARKS) for c in coeff])
        self.V=np.asarray([movie.dense(orb,c,shape,shift) for c in coeff])
        self.Z=lift.geom(self.base)[3];self.ids=ids;self.dim=ids[:,0].max()+1
    def world(self,a):
        b,db=weights(a,self.ids)
        return self.base+np.einsum('k,kpjd->pjd',b,self.V,optimize=True)
    def positions(self,a):
        b,db=weights(a,self.ids)
        return self.mark0+np.einsum('k,kpd->pd',b,self.markfield,optimize=True)
    def evaluate(self,a,target,mark_target,terminal,regular):
        b,db=weights(a,self.ids)
        W=self.base+np.einsum('k,kpjd->pjd',b,self.V,optimize=True)
        dW=np.einsum('kv,kpjd->pjvd',db,self.V,optimize=True)
        marks=self.mark0+np.einsum('k,kpd->pd',b,self.markfield,optimize=True)
        dm=np.einsum('kv,kpd->pvd',db,self.markfield,optimize=True)
        N=len(W);div=np.sqrt(N);T=W[:,1:3];DT=dW[:,1:3]
        zt=self.Z@T
        zd=np.einsum('pij,pjvd->pivd',self.Z,DT,optimize=True)
        G=zt@zt.swapaxes(1,2)
        dg=np.einsum('pivd,pjd->pijv',zd,zt,optimize=True);dg=dg+dg.swapaxes(1,2)
        us=[0,0,1];vs=[0,1,1];sw=np.array([1.,np.sqrt(2),1.])
        res=[((G-np.eye(2))[:,us,vs]*sw/div).ravel()]
        jac=[(dg[:,us,vs]*sw[None,:,None]/div).reshape(-1,len(a))]
        n=np.cross(T[:,0],T[:,1]);rho=np.linalg.norm(n,axis=1)
        if np.min(rho)<1e-9:raise ArithmeticError('collapsed true spatial tangent')
        n/=rho[:,None]
        dnormal=np.cross(DT[:,0],T[:,1,None])+np.cross(T[:,0,None],DT[:,1])
        dnormal=(dnormal-n[:,None,:]*np.einsum('pvd,pd->pv',dnormal,n)[:,:,None])/rho[:,None,None]
        ii=smat(np.einsum('pjd,pd->pj',W[:,3:],n))
        dii=smat(np.einsum('pjvd,pd->pjv',dW[:,3:],n)+np.einsum('pjd,pvd->pjv',W[:,3:],dnormal))
        ii=self.Z@ii@self.Z.swapaxes(1,2)
        dii=np.einsum('pia,pabv,pjb->pijv',self.Z,dii,self.Z,optimize=True)
        for sign in (-1,1):
            mat=G+sign*R*ii
            val,U=np.linalg.eigh(mat);v=U[:,:,0];delta=val[:,0]-.0004
            grad=np.einsum('pi,pijv,pj->pv',v,dg+sign*R*dii,v,optimize=True)
            res.append(regular*np.minimum(delta,0)/div)
            jac.append(regular*grad*(delta<0)[:,None]/div)
        pos=W[:,0];dp=dW[:,0];centers=[pos+R*n,pos-R*n];dc=[dp+R*dnormal,dp-R*dnormal]
        ix=np.arange(N)
        def ball(P,Q,dP,dQ,length):
            d,i=cKDTree(Q).query(P,k=2);j=np.where(i[:,0]!=ix,i[:,0],i[:,1])
            diff=P-Q[j];norm=np.linalg.norm(diff,axis=1);gap=norm-length
            g=np.einsum('pd,pvd->pv',diff/np.maximum(norm[:,None],1e-12),dP-dQ[j])
            res.append(regular*np.minimum(gap,0)/div)
            jac.append(regular*g*(gap<0)[:,None]/div)
        for k in range(2):ball(centers[k],pos,dc[k],dp,R)
        ball(centers[0],centers[1],dc[0],dc[1],2*R)
        mag=marks[0]-marks[1];dmag=dm[0]-dm[1]
        goal=mark_target[0]-mark_target[1]
        mark_scale=2.0 if terminal else .32
        res.append(mark_scale*(mag-goal));jac.append(mark_scale*dmag.T)
        # Physical displacement soft guidance prevents a collapse to the original image.
        dif=W[:,0]-target[:,0]
        res.append((.18*(dif-dif.mean(0))/div).ravel())
        jac.append((.18*(dp-dp.mean(0)).transpose(0,2,1)/div).reshape(-1,len(a)))
        return np.concatenate(res),np.vstack(jac)


def audit(P,orb,U,basis,ids,coeff,clock,coords):
    hshape=(107,65);off=np.array([.289/hshape[0],.319/hshape[1]])
    ev=Physical(P,orb,coeff,ids,hshape,off);sp=CubicSpline(clock,coords,axis=0)
    B,Bx,By=basis.evaluate(ev.x)
    vals=np.einsum('pb,bvk->pkv',B,U.reshape(basis.size,4,-1))
    qx=np.einsum('pb,bvk->pkv',Bx,U.reshape(basis.size,4,-1))
    qy=np.einsum('pb,bvk->pkv',By,U.reshape(basis.size,4,-1))
    phase=np.linspace(0,1,65);alls=[]
    for it,h in enumerate(phase):
        a=sp(h);W=ev.world(a);M=ev.positions(a)
        u=ev.Z@W[:,1:3];e=np.linalg.eigvalsh(u@u.swapaxes(1,2))
        n,dn,L,Z,k=lift.geom(W);p=W[:,0];vr=[p+R*n,p-R*n]
        tr=cKDTree(p);gaps=[tr.query(c)[0].min()-R for c in vr]
        gaps.append(cKDTree(vr[0]).query(vr[1])[0].min()-2*R)
        q=np.einsum('pkv,k->pv',vals,a);xx=np.einsum('pkv,k->pv',qx,a);yy=np.einsum('pkv,k->pv',qy,a)
        route=spin.mul(spin.imag(ev.base[:,2]),xx)-spin.mul(spin.imag(ev.base[:,1]),yy)
        curl=2*spin.mul(spin.conj(q),route)[:,1:]
        scale=np.linalg.norm(q,axis=1)**4
        area=np.linalg.norm(np.cross(ev.base[:,1],ev.base[:,2]),axis=1)
        diam=None
        if it in (0,len(phase)-1):diam=float(pdist(p[ConvexHull(p).vertices]).max())
        alls.append(dict(h=float(h),metric_rel=float(max(abs(e-1).ravel())),
            metric_log=float(max(abs(np.log(e)).ravel())),r_focal=float(1/max(abs(k).ravel())),
            three_balls=[float(g) for g in gaps],marked_chord=float(np.linalg.norm(M[0]-M[1])),
            diameter=diam,scale_range=[float(scale.min()),float(scale.max())],
            curl_rms=float(np.sqrt(np.mean((curl/area[:,None])**2)))))
    summary=dict(r_focal=min(v['r_focal'] for v in alls),three_balls=np.min([v['three_balls'] for v in alls],axis=0).tolist(),
       metric_rel=max(v['metric_rel'] for v in alls),metric_log=max(v['metric_log'] for v in alls),
       diameters=[alls[j]['diameter'] for j in (0,-1)],marked_half_change=abs(alls[0]['marked_chord']-alls[-1]['marked_chord'])/2,
       max_curl_rms=max(v['curl_rms'] for v in alls),lowest_scale=min(v['scale_range'][0] for v in alls))
    return summary,alls


def prior_differential(J,spinor,potential,clock):
    shape=(51,31);x=lift.grid(*shape);P=lift.body.control(J[0]);W=lift.rational_six(P,x)
    model=spin.Dirac(x,W,6,4);phi=spin.Waves(3,2).evaluate(x)[0][:,1:]
    orb=lift.Orbit(W,shape,x);m0=lift.rational_six(P,movie.MARKS);checks=[]
    for j in (1,4,7):
        phase=round(47*clock[j]);tar=lift.body.control(J[phase])
        Tg=lift.rational_six(tar,x)[:,1:3];mk=movie.tar(m0,lift.rational_six(tar,movie.MARKS))
        v=potential[j];saved=spinor[j];guide=model.B@saved
        c,info=model.spectrum(phi@v,guide,near=(saved,0.))
        dc=model.response(c,info,phi)
        u=np.cos(np.arange(len(v))*.7+.3);u/=np.linalg.norm(u)
        q=model.B@c;dq=np.einsum('pb,bdk->pkd',model.B,dc,optimize=True)
        _,A=spin.physical_rows(orb,Tg,mk,q,dq)
        expected=A@u
        station=model.B@np.einsum('bdk,k->bd',dc,u)
        errs=[]
        for eps in (1e-4,3e-5,1e-5,3e-6,1e-6,3e-7):
            vals=[];qval=[]
            for sgn in (-1.,1.):
                a,_=model.spectrum(phi@(v+sgn*eps*u),guide,near=(c,info['center']))
                qh=model.B@a;qval.append(qh)
                vals.append(spin.physical_rows(orb,Tg,mk,qh))
            qr=(qval[1]-qval[0])/(2*eps)
            d=(vals[1]-vals[0])/(2*eps)-expected
            errs.append([eps,float(np.max(abs(qr-station))),float(np.max(abs(d))),
                         float(np.linalg.norm(d)/(1+np.linalg.norm(expected)))])
        checks.append(dict(phase=j,replay=float(np.max(abs(c-saved))),gap=info['gap'],true_fd=errs))
    return checks


def main():
    start=time.monotonic()
    fn=lambda name:next(pathlib.Path('.').rglob(name))
    J=np.load(fn('rational-cropped-moving-torus-node-jets-and-all-unresolved-rank-cells.npz'))['J']
    saved=np.load(fn('quaternionic-eigenspinors-and-doubly-periodic-world-surfaces-on-the-real-torus.npz'))
    original=saved['order6_spinor'];clock=saved['time_knots'];P0=lift.body.control(J[0])
    prior_fd=prior_differential(J,original,saved['order6_potential'],clock)
    basis=spin.Waves(6,4)
    Q=periods.matrices(basis,P0,lift.body.D,6,4)
    original=original.reshape(len(original),-1)
    U,changes=periods.compatible_space(Q,original)
    sub=np.einsum('ia,lij,jb->lab',U,Q,U,optimize=True)
    space=np.max(np.abs(sub),axis=(1,2))
    print('ALL SPATIAL QUADRICS',U.shape,space.tolist(),flush=True)
    if U.shape[1]<2:raise ArithmeticError('only constant spin survived')
    size=(73,45);x=lift.grid(*size)
    W=lift.rational_six(P0,x);orb=lift.Orbit(W,size,x)
    q=np.einsum('pb,bvk->pkv',basis.evaluate(x)[0],U.reshape(basis.size,4,-1))
    ids,coeff=cross_fields(q,orb)
    ev=Physical(P0,orb,coeff,ids,(57,29),np.array([.153/57,.219/29]))
    coords=original@U;coords[0]=np.eye(U.shape[1])[0]
    first,check=audit(P0,orb,U,basis,ids,coeff,clock,coords)
    records=[];errors=[]
    for j,phase in enumerate(clock[1:],1):
        p=lift.body.control(J[round(47*phase)]);target=lift.rational_six(p,ev.x)
        mk=lift.rational_six(p,movie.MARKS)[:,0]
        a=coords[j].copy()
        for reg in (9.,35.,100.):
            cache={}
            def obj(v):
                if 'a' not in cache or not np.array_equal(v,cache['a']):
                    cache['a']=v.copy()
                    cache['f'],cache['J']=ev.evaluate(v,target,mk,j==len(clock)-1,reg)
                return cache['f']
            def jac(v):obj(v);return cache['J']
            if j in (1,7) and reg==9.:
                dr=np.cos(.17+np.arange(len(a)));dr/=np.linalg.norm(dr)
                jr=jac(a)@dr;difs=[]
                for eps in [1e-4,2e-5,4e-6]:
                    rr=(obj(a+eps*dr)-obj(a-eps*dr))/(2*eps)
                    difs.append([eps,float(max(abs(rr-jr)))])
                errors.append([j,difs])
            before=float(np.linalg.norm(obj(a)))
            fit=least_squares(obj,a,jac=jac,method='trf',max_nfev=34,ftol=1e-8,xtol=1e-8,gtol=1e-8)
            a=fit.x.copy()
            records.append(dict(j=j,weight=reg,before=before,after=float(np.linalg.norm(fit.fun)),evaluations=fit.nfev))
        coords[j]=a
    last,detail=audit(P0,orb,U,basis,ids,coeff,clock,coords)
    cps=CubicSpline(clock,coords,axis=0)
    d=cps(clock,1);step=np.diff(clock)[:,None]/3
    bc=np.stack([coords[:-1],coords[:-1]+step*d[:-1],coords[1:]-step*d[1:],coords[1:]],axis=1)
    l1=float(np.sum(abs(bc),axis=-1).max())
    # Space and cubic time interpolation are evaluated from the same coefficients.
    hgrid=lift.grid(121,75);Btest=basis.evaluate(hgrid)[0]
    fr=np.vstack((np.zeros(2),basis.freq,basis.freq));mag=np.r_[1.,np.full(len(fr)-1,np.sqrt(2))]
    spin_lo=np.inf;spin_hi=0.
    for t0,t1 in zip(np.linspace(0,1,43)[:-1],np.linspace(0,1,43)[1:]):
        # Insert every cubic knot inside this audit slab.
        splits=np.unique(np.r_[t0,clock[(clock>t0)&(clock<t1)],t1])
        for left,right in zip(splits[:-1],splits[1:]):
            v0,v1=cps(left),cps(right);dt=(right-left)/3.
            aa=np.stack((v0,v0+dt*cps(left,1),v1-dt*cps(right,1),v1))
            coef=(aa@U.T).reshape(4,basis.size,4)
            balls=np.einsum('pb,ibd->ipd',Btest,coef,optimize=True)
            anchor=balls.mean(0);rad=np.linalg.norm(balls-anchor[None],axis=2).max(axis=0)
            deriv=(np.linalg.norm(coef,axis=2)*mag)@np.abs(fr)
            rad+=np.max(deriv@np.array([.5/121,.5/75]))
            spin_lo=min(spin_lo,float(np.min(np.linalg.norm(anchor,axis=1)-rad)))
            spin_hi=max(spin_hi,float(np.max(np.linalg.norm(anchor,axis=1)+rad)))
    probe=periods.simultaneous_root_probe(Q,U)
    report=dict(dimension=U.shape[1],simultaneous_root_float=probe,full_returned_dirac_response=prior_fd,
        whole_spin_norm_float=[spin_lo,spin_hi],joint_matrix_residuals=space.tolist(),control_l1=l1,
        all_time_period_float_upper=(l1*l1*space).tolist(),projection_loss_per_guide=np.linalg.norm(original-original@U@U.T,axis=1).tolist(),
        sampled_initial=first,sampled_adjusted=last,marked_differential=errors,
        total_physical_evaluations=sum(k['evaluations'] for k in records),seconds=time.monotonic()-start)
    np.savez_compressed('one-all-time-period-neutral-spin-space-and-two-full-physical-torus-motions.npz',
        space=U,order=np.array([6,4]),quadrics=sub,clock=clock,coordinates=coords,original=original,
        fourier=coeff,frequency=orb.freq,mode_pairs=ids)
    with open('all-time-torus-period-space-and-physical-geometry.json','w') as fp:
        json.dump(dict(summary=report,construction=changes,stages=records,initial=check,physical=detail),fp)
    print('RESULT '+json.dumps(report,separators=(',',':')),flush=True)


if __name__=='__main__':main()
