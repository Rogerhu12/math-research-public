"""Compute shared whole-body directions from both principal curvatures, both metric eigenvalues and physical material loads."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import linprog
from r940_two_direction_material_contractions_and_both_moving_spatial_endpoints import MaterialSupport
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940b_full_homogeneous_quaternion_pose_controls_on_both_physical_clocks import combined
from r940b_true_two_jet_and_finite_step_polynomials_for_homogeneous_spatial_poses import BodyLine,cuts_on_unit_step


def true_rows(Y,J,h,radius,pairs):
    T=Y[:,1:3];H=Y[:,3:];U=J[:,1:3];V=J[:,3:]
    I=T@T.swapaxes(1,2)
    L=np.linalg.inv(np.linalg.cholesky(h));wh=L@T
    ev,axes=np.linalg.eigh(wh@wh.swapaxes(1,2));Z=np.einsum('nai,nick->nack',L,U)
    # The generalized metric eigenvectors are columns in the whitened chart.
    tangent=axes.swapaxes(1,2)@wh
    delta=np.einsum('nai,nack->nick',axes,Z)
    dG=2*np.einsum('nic,nick->nik',tangent,delta)
    _,K,E,_,N=spectra(Y,h)
    # Contract the physical normal variation with the tangential part of H.
    Gamma=np.linalg.solve(I,T@H.swapaxes(1,2)).swapaxes(1,2)
    dH=np.einsum('nc,nick->nik',N,V-np.einsum('nri,nick->nrck',Gamma,U))
    p=E.swapaxes(1,2);t=p@T;u=np.einsum('nai,nick->nack',p,U)
    w=np.stack((p[:,:,0]**2,2*p[:,:,0]*p[:,:,1],p[:,:,1]**2),axis=2)
    dK=radius*(np.einsum('nai,nik->nak',w,dH)-2*K[:,:,None]*np.einsum('nac,nack->nak',t,u))
    i,j=np.asarray(pairs,int).reshape(-1,2).T
    d=Y[j,0]-Y[i,0];D=J[j,0]-J[i,0]
    coeff=np.linalg.solve(I[i],(T[i]@d[:,:,None]))[:,:,0]
    projection=np.einsum('ic,ic->i',N[i],d);delta_proj=np.einsum('ic,ick->ik',N[i],D-np.einsum('ni,nick->nck',coeff,U[i]))
    length=np.einsum('ic,ic->i',d,d)
    scale=np.maximum(length,1.e-8*radius**2)
    ball=(2*radius*abs(projection)-length)/scale
    db=(2*radius*np.sign(projection)[:,None]*delta_proj-2*np.einsum('nc,nck->nk',d,D))/scale[:,None]
    return ev-1.,dG,radius*K,dK,ball,db


def subset(v,d,group,rows,largest):
    v=np.asarray(v).reshape(-1)
    if len(v):
        d=np.asarray(d).reshape(len(v),-1)
        for i in np.argsort(v)[-largest:]:rows.append((group,float(v[i]),d[i].copy()))


def directions(bank,model,S,reference,h,rows,times,pairs,loads,wide,old_cart):
    W=bank.bank.field(S);F=model.field(S);n=bank.pose_columns+3*model.count
    c=np.zeros(n);D=bank.D;radius=.1*D
    norm=.0001*np.eye(n);rhs=np.zeros(n);active=[];hot=[];base=[];objective=[]
    for j,(t,input_y) in enumerate(zip(times,rows,strict=True)):
        if not t:
            initial=input_y[:,0]
            base.append(input_y)
            continue
        y,J=combined(bank,model,input_y,W,F,t,c,old_cart,True)
        base.append(y);e,dg,k,dk,b,db=true_rows(y,J,h,radius,pairs)
        for x,A,group,factor,threshold in ((e,dg,0,1.,0.),(k,dk,1,.35,1.)):
            v=x.ravel();H=A.reshape(-1,n)
            debt=np.sign(v)*np.maximum(abs(v)-threshold,0.)
            w=(factor/np.sqrt(len(v)))/(1.+np.abs(v)/6.)
            K=w[:,None]*H;norm+=K.T@K;rhs-=K.T@(w*debt)
            subset(v,A,group,active,5);subset(-v,-A,group,active,5)
        if len(b):subset(b,db,2,active,6)
        if len(b):pi=int(np.argmax(b))
        else:pi=None
        hot.append(dict(t_index=j,gi=int(np.argmax(np.max(abs(e),axis=1))),ei=float(np.max(abs(e))),
                        ki=int(np.argmax(np.max(abs(k),axis=1))),kv=float(np.max(abs(k))),bi=pi,
                        bv=(float(b[pi]) if pi is not None else None)))
        if t==1.:
            Y1=y[:,0];J1=J[:,0]
            supports=[MaterialSupport(w,back,initial,Y1,np.zeros_like(J1),J1) for back,w in loads]
            for k in supports:
                value,deriv=k.value(c);objective.append((value/D,deriv/D))
            target=np.einsum('nik,ni->k',J1,wide-Y1)/(D*D*len(y))
    s=np.maximum(np.sqrt(norm.diagonal()),.01)
    fac=cho_factor(norm/s[:,None]/s[None,:]+.03**2*np.eye(n),lower=True)
    def inverse(v):return cho_solve(fac,v/s)/s
    bankdir=[inverse(rhs),inverse(target)]
    bankdir.extend(inverse(g) for _,g in objective)
    for group in (0,1,2):
        own=[v for v in active if v[0]==group]
        for _,_,a in sorted(own,key=lambda v:-v[1])[:4]:bankdir.append(inverse(-a))
    basis=[u/np.max(abs(u)) for u in bankdir if np.max(abs(u))>1.e-15]
    if not basis:return [],dict(rank=0)
    B,sv,_=np.linalg.svd(np.stack(basis,axis=1),full_matrices=False)
    B=B[:,:max(1,int(np.count_nonzero(sv>sv[0]*1.e-9)))];B/=np.max(abs(B),axis=0)
    r=B.shape[1];A=[];b=[]
    for group,val,grad in active:
        z=np.zeros(r+4);z[:r]=grad@B;z[r+group]=-1.;A.append(z);b.append((1. if group==1 else 0.)-val)
    note=[];choices=[]
    for i,(value,grad) in enumerate(objective):
        for goal,price in ((max(value,.02),.7),(max(value,.3),5.)):
            z=np.zeros(r+4);z[:r]=-grad@B;z[-1]=-1.
            fit=linprog(np.r_[np.zeros(r),1.,3.,2.,price],A_ub=np.vstack([*A,z]),b_ub=np.r_[b,value-goal],
                        bounds=[(-.48,.48)]*r+[(0,None)]*4,method='highs')
            note.append(dict(load=i,goal=goal,success=bool(fit.success)))
            if fit.success and np.max(abs(fit.x[:r]))>0:choices.append(('envelope_'+str(i)+'_'+str(price),B@fit.x[:r]))
    u=inverse(rhs)
    if np.max(abs(u))>0:choices.append(('least_squares',u/max(1.,np.max(abs(u)))))
    return choices,dict(rank=r,actual_sites=hot,shared_singular_values=sv,lp=note)


def finite_step(bank,model,S,rows,times,h,pairs,old_cart,v,info):
    W=bank.bank.field(S);F=model.field(S);tau=.1*bank.D;c=np.zeros_like(v)
    lines=[BodyLine(bank,model,Y,W,F,t,c,v,old_cart) for Y,t in zip(rows,times,strict=True)]
    records=info['actual_sites'];r1=max(records,key=lambda p:p['ei']);r2=max(records,key=lambda p:p['kv'])
    selected={}
    def at(record,i):
        key=(record['t_index'],int(i))
        if key not in selected:selected[key]=lines[key[0]].site(key[1])
        return selected[key]
    A=at(r1,r1['gi']);B=at(r2,r2['ki'])
    inequalities=[*A.metric(h[r1['gi']],min(.999,.96*r1['ei'])),*B.curvature(tau/max(1.,.96*r2['kv']))]
    balls=[p for p in records if p['bi'] is not None]
    if balls:
        r=max(balls,key=lambda p:p['bv']);i,j=pairs[r['bi']]
        a,b=at(r,i),at(r,j)
        inequalities.extend((a.ball(b,tau),b.ball(a,tau)))
    gains,report=cuts_on_unit_step(inequalities)
    return lines,sorted(set([.015,.12,.45,1.,*gains])),report
