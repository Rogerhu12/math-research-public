"""Compare actual transported transverse tangents on the whole mixed annulus and move the true upper cap rigidly within its unmarked displacement margin."""
import argparse
import copy
import json
import time
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
from scipy.spatial.transform import Rotation

import r939_fit_three_relative_second_forms_on_the_entire_actual_spindle_metric_with_its_two_moving_rim_frames_and_reconstruct_a_single_cartesian_annulus as form

arc=form.arc;g=form.g;TAU=form.TAU;sp=form.sp


class Shift:
    def __init__(self,body,t,R,center,d):
        self.body=body;self.t=t;self.R=R;self.center=center;self.d=d
    def get(self,right,t,x,u):
        W=self.body.get(right,t,x,u)
        if not right or t!=self.t:return W
        Y=W@self.R.T
        Y[0]+=self.center+self.d-self.center@self.R.T
        return Y


def choose_pose(G,res,limit):
    A=G.right[0];Y=A+res[:,:3];c=A.mean(axis=0);d=Y.mean(axis=0)-c
    R=G.R1@Rotation.from_rotvec(res[:,3:]).as_matrix()
    cov=(Y-Y.mean(axis=0)).T@(A-c)+.45**2*np.einsum('uij,ukj->ik',R,G.R1)
    u,s,v=np.linalg.svd(cov);u[:,-1]*=np.linalg.det(u@v)
    omega=Rotation.from_matrix(u@v).as_rotvec();theta=np.linalg.norm(omega)
    # Every retained cap point and every boundary anchor is within intrinsic
    # distance S*cut of the same pole. Its distance from their mean is at
    # most 2*S*cut, independently of the angular material spin.
    rad=2.*1.10*.83
    scale=min(1.,limit/max(1.e-14,np.linalg.norm(d)+rad*theta))
    b=scale*d;rot=Rotation.from_rotvec(scale*omega)
    upper=float(np.linalg.norm(b)+2*rad*np.sin(scale*theta/2))
    return rot.as_matrix(),c,b,dict(scale=float(scale),angle=float(scale*theta),
             center=c.tolist(),displacement=b.tolist(),rotation=rot.as_rotvec().tolist(),whole_cap_displacement_bound=upper)


def angle_difference(n):
    i=np.arange(n);step=TAU/n
    return sparse.coo_matrix((np.tile([1.,-8.,8.,-1.],n)/(12*step),
            (np.repeat(i,4),((i[:,None]+[-2,-1,1,2])%n).ravel())),shape=(n,n)).tocsr()


class Transverse:
    def __init__(self,dev):
        self.dev=dev;self.D=angle_difference(len(dev.u))
        left=dev.rims.hard.get(False,dev.rims.t,np.array([0.]),dev.u)[:,0]
        self.left=left-dev.W[:,0]
        self.chosen=set(np.searchsorted(dev.x,z) for z in (.01,.04,.09,.15,.23,.32,.43,.55,.68,.78,.88,.96,.99,1.))
        self.U=sp(dev.a)
    def equations(self,c,jac=False):
        G=self.dev;nR=G.r.shape[1];nu=len(G.u)
        per=np.einsum('ua,jra->urj',G.a,c.reshape(3,nR,G.n))
        hm=G.lift+np.einsum('xr,urj->xuj',G.r,per)
        R=G.R0.copy();Y=G.Y0.copy()
        if jac:yj=np.zeros((nu,3,2*nR));rj=yj.copy()
        errs=[];blocks=[];zero=sparse.csr_matrix((nu,nR*G.n))
        for i,dt in enumerate(np.diff(G.x)):
            spin=np.cross(G.dual[i],G.normal[i][:,None,:])
            v=dt*np.einsum('ui,uij->uj',hm[i,:,:2],spin)
            h=Rotation.from_rotvec(v/2).as_matrix();e=Rotation.from_rotvec(v).as_matrix()
            Q=R@h;d=G.W[0,i+1]-G.W[0,i]
            if jac:
                dq=dt*np.einsum('r,ujk->ukjr',G.r[i],spin).reshape(nu,3,2*nR)
                half=h.transpose(0,2,1)@rj+form.jr(v/2)@dq/2
                yj-=Q@form.skew(d)@half
                rj=e.transpose(0,2,1)@rj+form.jr(v)@dq
            Y+=form.apply(Q,d);R=R@e;s=i+1
            if s not in self.chosen:continue
            u0=G.W[2,s];speed=np.linalg.norm(u0,axis=1)
            true_u=u0+self.left[2]+self.D@(Y-G.W[0,s]-self.left[0])
            err=(true_u-form.apply(R,u0))/speed[:,None];errs.append(err.T.ravel())
            if jac:
                dr=R@form.skew(u0)@rj
                for j in range(3):
                    a=(self.D@form.basis_end(yj[:,j],self.U)+form.basis_end(dr[:,j],self.U))
                    blocks.append(sparse.hstack((form.diag(1/speed)@a,zero),format='csr'))
        val=np.concatenate(errs)
        return sparse.vstack(blocks,format='csr') if jac else None,val,dict(rms=float(np.sqrt(np.mean(val**2))),maximum=float(np.max(abs(val))))


def positioned(dev,hard,t,Q,c,d):
    body=Shift(hard,t,Q,c,d);G=copy.copy(dev)
    G.right=body.get(True,t,np.array([1.]),G.u)[:,0]
    G.R1=g.frame(G.right)@g.frame(G.W[:,-1]).transpose(0,2,1)
    return G,body


def run(a,c):
    then=time.perf_counter();cfg=c['form_boundary'];q=c['transverse'];hard=form.transport.CachedHard(a,c)
    src=form.Cache(form.collar.Native(form.collar.original.Source(a,c)))
    sites=np.asarray(cfg['radial_knots']);n=cfg['angular_controls'];cells=np.asarray(cfg['integration'])
    u=TAU*(np.arange(cfg['angular_nodes'])+.1833)/cfg['angular_nodes']
    ux=TAU*(np.arange(cfg['fit_angles'])+.113)/cfg['fit_angles']
    xs=np.unique(np.r_[sites[:-1]+.261*np.diff(sites),sites[:-1]+.72*np.diff(sites),np.linspace(.009,.991,34)])
    W=src.read(xs,ux)
    with np.load(a.input/'sweep_parent'/c['sweep_parent']['field']['name']) as f:xh,uh,Wh=f['x'],f['u'],f['W']
    xx=np.unique(np.r_[0.,1.,.00035,.00075,.0017,.00242,cells[:-1]+.419*np.diff(cells)])
    uu=TAU*(np.arange(123)+.437)/123;WW=src.read(xx,uu)
    out=dict(status='in progress',times=[])
    def save():
        out['seconds']=time.perf_counter()-then;(a.out/'summary.json').write_text(json.dumps(out,allow_nan=False)+'\n')
    save()
    for idx,item in enumerate(cfg['stages']):
        t=item['t'];rim=form.Rims(hard,t);H=form.Form(W,xs,ux,rim,sites,n);G=form.Develop(src,rim,cells,u,sites,n);tr=Transverse(G)
        with np.load(a.input/'form_parent'/q['controls'][idx]) as f:
            oldc,last=f['c'],f['last']
        def actual(C,G,donor):
            b=form.transport.World(donor,t,TAU*np.arange(640)/640,*item['quaternion_parameters'])
            z=[(x,v,w,b.eval(x,v,w)) for x,v,w in ((xh,uh,Wh),(xx,uu,WW))]
            return form.finite_development(G,C,b,z)
        # Recover the actual earlier selected body from the stored Cartesian
        # array. The earlier Hermite residual extended past both material ends.
        # Only those out-of-range points are replaced; the old solver stays paid.
        with np.load(a.input/'form_parent'/q['recover'][idx]) as f:
            assert np.array_equal(f['x'],xh) and np.array_equal(f['u'],uh);oldY=f['W']
        exterior=(xh<0.)|(xh>1.)
        for upper in (False,True):
            k=xh>1. if upper else xh<0.
            if np.any(k):oldY[:,k]=hard.get(upper,t,xh[k],uh)
        rec=form.transport.graph.full(oldY,Wh,xh,uh)
        rec['field']=arc.spec.save_npz(a.out/f'correctly-restricted-old-body-{t}.npz',x=xh,u=uh,W=oldY)
        rec['exterior_radial_stations']=int(np.sum(exterior))
        weight=cfg['weights'];aend=cfg['pose_weight']*np.sqrt(len(xs)*len(ux)/len(u))
        across=q['angular_weight']*np.sqrt(len(xs)*len(ux)/(len(u)*len(tr.chosen)))
        report=dict(t=t,previous_selection_recovered=rec,history=[])
        def evaluate(coef,jac=False):
            _,init,ep=G.integrate(coef);res=init.reshape(6,-1).T
            rot,c0,d,pose=choose_pose(G,res,q['pose_budget'])
            node,hard1=positioned(G,hard,t,rot,c0,d)
            A,e,stats=H.rows(coef,weight,jac);P,f,pstats=node.integrate(coef,jac);D,h,hstats=tr.equations(coef,jac)
            val=np.r_[e,aend*f,across*h]
            j=sparse.vstack((A,aend*P,across*D),format='csr') if jac else None
            return j,val,float(np.linalg.norm(val)/np.sqrt(len(xs)*len(ux))),node,hard1,dict(forms=stats,pose=pstats,transverse=hstats,cap=pose)
        coef=last.copy();J,r,cost,dev,bod,s=evaluate(coef,True)
        v=np.random.default_rng(62194).normal(size=len(coef))*.017;eps=2.e-6
        Dr,rr,_=tr.equations(coef,True);dy=(tr.equations(coef+eps*v)[1]-tr.equations(coef-eps*v)[1])/(2*eps)
        deriv=Dr@v;report['transverse_fd']=float(np.max(abs(deriv-dy)/(1+abs(deriv))))
        if report['transverse_fd']>3.e-5:raise ArithmeticError(('transverse first variation',report['transverse_fd']))
        best=None
        for step in range(q['steps']+1):
            yz,ctrl,gap=actual(coef,dev,bod)
            val=form.physical_rank(yz[:1])
            report['history'].append(dict(step=step,cost=cost,model=s,boundary_jet_correction=gap,
                 physical=[dict(mu=w['mu'],principal=w['principal'],normal_balls=[z['penetration'] for z in w['normal_balls']]) for _,w in yz]))
            if best is None or val<best[0]:best=(val,step,coef.copy(),s['cap'],ctrl,yz)
            if step==q['steps']:break
            d=J.power(2).sum(axis=0).A1
            direction=splu((J.T@J+form.diag(.0017*d+.02)).tocsc()).solve(-J.T@r)
            direction*=min(1.,2./max(2.,np.max(abs(direction))))
            pick=None
            for h in (1.,.55,.25,.11,.045,.018):
                v=coef+h*direction
                _,_,ss,ng,nb,st=evaluate(v)
                if ss<cost-1.e-7 and (pick is None or ss<pick[0]):pick=(ss,v,h)
            if pick is None:break
            cost,coef,h=pick;report['history'][-1]['accepted']=h
            J,r,cost,dev,bod,s=evaluate(coef,True)
        v,istep,bc,bp,ctrl,yz=best;report['physical_choice']=istep;report['pose']=bp
        report['coefficient']=arc.spec.save_npz(a.out/f'transverse-screw-form-controls-{t}.npz',c=bc,last=coef,x=cells,u=u,D=ctrl)
        report['actual']=[]
        for i,((x,v,w),(body,stats)) in enumerate(zip(((xh,uh,Wh),(xx,uu,WW)),yz)):
            stats['file']=arc.spec.save_npz(a.out/f'transverse-screw-form-world-{t}-{i}.npz',x=x,u=v,W=body)
            report['actual'].append(stats)
        out['times'].append(report);save()
    out['status']='complete';save()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('input','out','config'):p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);run(a,json.loads(a.config.read_bytes()))
