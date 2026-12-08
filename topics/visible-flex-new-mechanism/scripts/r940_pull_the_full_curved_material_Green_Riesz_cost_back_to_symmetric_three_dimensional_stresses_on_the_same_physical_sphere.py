"""Actual ambient shape derivatives of the curved-material, finite, closed-sphere weak Green objective."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree

from complete_frozen_world import CompoundedCarrier
from curved_material_quadratic import (Atlas,ReciprocalDerivatives,angular_mesh,radial_mesh,make_rows,
                                       stiffness,solve,add_work)
from joined_material import member
from open_orbit_green import OrbitFields,gate
from whole_round_green import stable_sech


def cov(B,field,ids):
    delta=field[ids]-field[ids][:,:1]
    return np.einsum('nqik,ni->nqk',B,delta,optimize=True)


def apply(A,v):
    return np.einsum('nqij,nqj->nqi',A,v,optimize=True)


def dot(a,b):
    return np.einsum('...i,...i->...',a,b,optimize=True)


def tensor(a,b):
    return a[..., :,None]*b[...,None,:]


def independent_adjoint(rows,n,waist,v,p):
    K=stiffness(rows,n);rhs=np.zeros(n);ell=0.;energy=0.
    for ids,V,B,w,A,area in rows:
        uv=v[ids]@V.T;g=cov(B,v,ids);h=cov(B,p,ids)
        Ag=apply(A,g)
        sp=np.sqrt(dot(g,Ag)/area);m=g[:,:,0]*h[:,:,1]-g[:,:,1]*h[:,:,0]
        f=stable_sech(uv);df=-f*np.tanh(uv)
        hp=np.stack((h[:,:,1],-h[:,:,0]),axis=2)
        vpart=(f/sp)[:,:,None]*hp-(f*m/(area*sp**3))[:,:,None]*Ag
        add_work(rhs,ids,B,w,2*vpart)
        vzero=np.einsum('nq,qi->ni',2*w*df*m/sp,V,optimize=True)
        np.add.at(rhs,ids.ravel(),vzero.ravel())
        ell+=float(np.sum(w*f*m/sp))
        energy+=float(np.sum(w*dot(h,apply(A,h))))
    lam=solve(K,rhs,waist)
    if abs(energy-ell)>2e-8*max(1.,abs(ell)):raise ArithmeticError(('restored Riesz work mismatch',ell,energy))
    return lam,energy


def physical_stress(rows,stations,v,p,lam,theta):
    XX=[];MM=[];labels=[];hard=[];gauges=[]
    for row,reg in zip(rows,stations):
        ids,V,B,w,A,area=row
        kind,x,t,physical_six,Ds=reg
        X=physical_six[:,0]
        E=Ds.reshape(*w.shape,2,3)
        inv=A/area[:,:,None,None]
        gv=cov(B,v,ids);gp=cov(B,p,ids);gq=cov(B,lam,ids)
        def physical(a):
            return np.einsum('nqki,nqk->nqi',E,apply(inv,a),optimize=True)
        nv=physical(gv);np_=physical(gp);nq=physical(gq)
        projector=np.einsum('nqki,nqkl,nqlj->nqij',E,inv,E,optimize=True)
        sp=np.sqrt(dot(nv,nv));f=stable_sech(v[ids]@V.T)
        det=gv[:,:,0]*gp[:,:,1]-gv[:,:,1]*gp[:,:,0]
        direct=(2*f*det/sp**3)[:,:,None,None]*tensor(nv,nv)
        riesz=2*tensor(np_,np_)-dot(np_,np_)[:,:,None,None]*projector
        green=tensor(nv,nq)+tensor(nq,nv)-dot(nv,nq)[:,:,None,None]*projector
        M=w[:,:,None,None]*(direct+area[:,:,None,None]*(riesz+green))
        dh=cov(B,theta,ids);dh[:,:,0]+=1.
        nh=physical(dh);aa=dot(nh,nh);bb=dot(nv,nv);ab=dot(nh,nv)
        top=.5*(aa+bb+np.hypot(aa-bb,2*ab));jac=dh[:,:,0]*gv[:,:,1]-dh[:,:,1]*gv[:,:,0]
        bot=(jac/area)**2/top
        ur=v[ids]@V.T
        gauges.append(np.column_stack((ur.ravel(),jac.ravel(),(f*f*bot).ravel(),(f*f*top).ravel())))
        XX.append(X);MM.append(M.reshape(-1,3,3))
        labels.append(np.column_stack((x,np.full(len(x),t),np.full(len(x),kind))))
        hard.append(np.full(len(X),kind in (0,5),dtype=bool))
    return np.vstack(XX),np.vstack(MM),np.vstack(labels),np.concatenate(hard),np.vstack(gauges)


def physical_gate(X,L):
    D=np.zeros((len(X),6,3));D[:,0]=X;D[:,1,0]=1;D[:,2,1]=1
    t=gate(D,L)
    v=t[:,0].copy();jac=np.zeros_like(X);jac[:,:2]=t[:,1:3]
    D[:,1]=[0.,0.,1.];D[:,2]=0
    jac[:,2]=gate(D,L)[:,1]
    return v,jac


def field_derivatives(bank,j,X,tree,mask,dm):
    hj=np.zeros(len(X));grad=np.zeros_like(X);r=bank.radii[j]
    for c,sign in bank.orbits[j]:
        i=np.asarray(tree.query_ball_point(c,r),dtype=int)
        if not len(i):continue
        delta=X[i]-c
        e=np.maximum(0.,1-dot(delta,delta)/r**2)
        value=sign*e**6;hj[i]+=mask[i]*value
        grad[i]+=value[:,None]*dm[i]-(12*sign/r**2*mask[i]*e**5)[:,None]*delta
    return hj,grad


def adjusted_rows(rows,points,field_gradient,axis,epsilon):
    result=[];pos=0
    for row,rr in zip(rows,points):
        ids,V,B,w,base,ab=row
        E=rr[-1].copy()
        grad=field_gradient[pos:pos+len(E)];pos+=len(E)
        E[:,:,axis]+=epsilon*np.einsum('nki,ni->nk',E,grad)
        a=E[:,0];b=E[:,1];ar=np.linalg.norm(np.cross(a,b),axis=1)
        A=np.empty((len(ar),2,2));A[:,0,0]=dot(b,b)/ar;A[:,1,1]=dot(a,a)/ar
        A[:,0,1]=A[:,1,0]=-dot(a,b)/ar
        result.append((ids,V,B,w,A.reshape(*w.shape,2,2),ar.reshape(w.shape)))
    return result


def new_price(rows,n,waist,tail):
    K=stiffness(rows,n);b=np.zeros(n);b[tail]=2*np.pi
    v=solve(K,b,waist);r=np.zeros(n)
    for ids,V,B,w,A,area in rows:
        g=cov(B,v,ids)
        sp=np.sqrt(dot(g,apply(A,g))/area)
        Jg=np.stack((-g[:,:,1],g[:,:,0]),axis=2)
        add_work(r,ids,B,w,(stable_sech(v[ids]@V.T)/sp)[:,:,None]*Jg)
    p=solve(K,r,[tail])
    return float(p@r)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    with np.load(member(root,cfg['parent_member'])) as data:base={k:data[k] for k in data.files}
    model=CompoundedCarrier(base,base)
    model.base.waist.inverse_k=ReciprocalDerivatives(model.base.waist)
    names=['waist','strip','side','outer_top','inner_top','pole']
    bank=None
    for j,nx in enumerate(cfg['angular_intervals']):
        atlas=Atlas(model);stations=[]
        def observe(kind,x,t,physical_six,Xs,Xt):
            stations.append((names.index(kind),x.copy(),t,physical_six.copy(),np.stack([Xs,Xt],axis=1)))
        atlas.observer=observe
        angles=angular_mesh(atlas.P,nx);radial=radial_mesh(j>0)
        with np.load(member(root,f'curved-material-Q2-green-flux-stream-and-closed-test-{j}.npz')) as f:
            if not np.array_equal(angles,f['angles']) or any(not np.array_equal(rr,f[key]) for key,rr in radial):
                raise ArithmeticError('not the same quadratic material grid')
            v,p,theta=f['green'],f['test'],f['theta']
        rows,n,waist,tail,summary=make_rows(atlas,angles,radial,3)
        if len(rows)!=len(stations) or len(v)!=n:raise ArithmeticError('quadrature world registry')
        lam,J=independent_adjoint(rows,n,waist,v,p)
        X,M,labels,hard,gauge=physical_stress(rows,stations,v,p,lam,theta)
        identity=float(np.trace(M,axis1=1,axis2=2).sum())
        skew=float(np.max(abs(M-M.swapaxes(1,2))))
        if abs(identity-2*J)>3e-8*(1+J) or skew>1e-9:
            raise ArithmeticError(('ambient scaling or rigid rotation derivative',identity,2*J,skew))
        np.savez_compressed(out/f'actual-curved-material-sphere-world-stress-{j}.npz',
            X=X,stress=M,material_x_t_chart=labels,hard=hard,J=J,green_metric_adjoint=lam,
            physical_raw_six=np.concatenate([entry[-2] for entry in stations]),
            material_x_t_world_tangents=np.concatenate([entry[-1] for entry in stations]),\n            illustrative_fixed_registration_v_jac_lambda_min_max=gauge)
        print('TRUE_Q2_WORLD_STRESS',j,J,identity,skew,flush=True)
        tree=cKDTree(X);mask,dm=physical_gate(X,float(base['L']))
        rawhard=float(max(np.max(abs(mask[hard])),np.max(abs(dm[hard]))))
        if rawhard>2e-8:raise ArithmeticError(('sampled hard world field not zero',rawhard))
        mask[hard]=0.;dm[hard]=0.
        if bank is None:bank=OrbitFields.cover(dict(V=X,L=base['L']),cfg['centers'])
        works=[]
        for k,ax in enumerate(bank.components):
            _,du=field_derivatives(bank,k,X,tree,mask,dm)
            works.append(float(np.einsum('ni,ni->',M[:,ax,:],du)))
        works=np.array(works)
        idx=int(np.argmax(abs(works))) if j==0 else selected
        if j==0:selected=idx
        value,du=field_derivatives(bank,idx,X,tree,mask,dm)
        eps=cfg['epsilon'];forward=[]
        for t in (-eps,eps):
            changed=adjusted_rows(rows,stations,du,bank.components[idx],t)
            forward.append(new_price(changed,n,waist,tail))
            del changed
        fd=(forward[1]-forward[0])/(2*eps)
        rel=abs(fd-works[idx])/max(1.,abs(works[idx]))
        if rel>1e-6:raise ArithmeticError(('actual two forward solves',fd,works[idx],rel))
        record=dict(J=float(J),scope='curved physical coordinates, finite trial and quadrature',
                    physical_stress_samples=len(X),rigid_dilation_work=identity,rotation_error=skew,
                    true_hard_mask_and_derivatives_roundoff=rawhard,field=idx,field_axis=int(bank.components[idx]),
                    predicted=float(works[idx]),sampled_registered_orientation_min=float(np.min(gauge[:,1])),\n                    fixed_quadratic_gauge_pointwise_shear_half_log_max=float(.5*np.max(np.log(gauge[:,3]/gauge[:,2]))),\n                    two_new_world_prices=forward,epsilon=float(eps),
                    derivative_fd=float(fd),derivative_error=float(rel),sampled_geometry=summary)
        np.savez_compressed(out/f'registered-curved-material-sphere-control-works-{j}.npz',
                            c=bank.centers,r=bank.radii,axis=bank.components,works=works,J=J)
        (out/f'curved-sphere-world-derivative-result-{j}.json').write_text(json.dumps(record,indent=2))
        print('CURVED_CLOSED_SPHERE_ACTUAL_AMBIENT_FD',j,json.dumps(record),flush=True)


if __name__=='__main__':
    main()
