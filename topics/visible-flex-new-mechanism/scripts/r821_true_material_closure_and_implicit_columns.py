"""Compensated three-vector closure of the true material velocity on one complete ring."""
import numpy as np

import r817_world_screw_and_all_position_jets as screw


class ClosureUnavailable(ValueError):
    """The current perturbed field has no verified regular finite root in this evaluation."""


def supports(build):
    u=build.ring.LU
    return ((1.,.09),(3.+u,.09),(2.+u/2.,.06),(4.+1.5*u,.06))


def envelope(build,ell,s):
    out=np.zeros((len(s),4))
    for j,(center,radius) in enumerate(supports(build)):
        z=np.clip(1.-((s-center)/radius)**2,0.,1.)
        out[:,j]=z**3
    return screw.window(np.asarray([ell]))[0][0]*out


def trapezoid(s):
    ds=np.diff(s)
    if len(s)<4 or np.any(ds<=0.):raise ValueError('Non-increasing complete material ring.')
    return .5*(np.r_[0.,ds]+np.r_[ds,0.])


def angular_coefficients(w):
    a=np.linalg.norm(w,axis=1);a2=a*a
    b=.5*np.sinc(a/(2*np.pi))**2
    c=np.empty_like(a);small=a<.02
    c[small]=1./6.+a2[small]*(-1./120.+a2[small]*(1./5040.-a2[small]/362880.))
    c[~small]=(a[~small]-np.sin(a[~small]))/a[~small]**3
    return np.sinc(a/np.pi),b,c


def rotated_increment(w,v,sinc,b):
    # Both w and v end in three Cartesian coordinates, including batched directions.
    v1=np.cross(w,v)
    return sinc[...,None]*v1+b[...,None]*np.cross(w,v1)


def finite_input(build,ell,s,velocity,x):
    p=np.asarray(velocity,float);x=np.asarray(x,float);s=np.asarray(s,float)
    if p.shape!=(len(s),3) or x.shape!=(12,) or not np.isfinite(p).all() or not np.isfinite(x).all():
        raise ValueError('Twelve finite vector-rotation coordinates and all true angular velocities required.')
    h=np.linalg.norm(p,axis=1)
    if np.min(h)<=0.:raise ClosureUnavailable('Singular unmodified material velocity.')
    if s[0]!=0. or s[-1]!=build.ring.length:raise ValueError('Full circumference including both seam labels required.')
    weights=trapezoid(s);t=p/h[:,None];e=envelope(build,ell,s);w=e@x.reshape(4,3)
    a,b,c=angular_coefficients(w);dy=rotated_increment(w,t,a,b);y=t+dy
    mass=weights*h;mass/=mass.sum()
    return dict(s=s,p=p,h=h,t=t,envelope=e,w=w,sinc=a,b=b,c=c,dy=dy,y=y,
                weights=weights,mass=mass,zero=not np.any(w))


def metric(mass,v,coeff):
    ww=mass*coeff
    return np.eye(3)*ww.sum()-np.einsum('s,si,sj->ij',ww,v,v)


def solve(data):
    h,t,y,dy,m=(data[k] for k in ('h','t','y','dy','mass'))
    eps=float(np.max(np.linalg.norm(dy,axis=1)));mu=float(np.linalg.eigvalsh(metric(m,t,1.))[0])
    if not np.isfinite(mu) or mu<=0.:raise ClosureUnavailable('Degenerate source tangent distribution.')
    def at(A):
        v=y-A
        rho=np.linalg.norm(v,axis=1)
        if rho.min()<1.e-9:raise ClosureUnavailable('Pole in real closure root.')
        n=v/rho[:,None]
        dn=(dy-A+t*(1.-rho)[:,None])/rho[:,None]
        residual=np.einsum('s,si->i',m,dn)
        B=metric(m,n,1./rho)
        return rho,n,dn,residual,B
    A=np.zeros(3);history=[];accepted=[]
    if data['zero']:
        rho=np.ones(len(h));n=t;dn=np.zeros_like(t);residual=np.zeros(3);B=metric(m,t,1.)
    else:
        for iteration in range(33):
            rho,n,dn,residual,B=at(A)
            norm=float(np.linalg.norm(residual))
            history.append((norm,float(rho.min()),float(np.linalg.eigvalsh(B)[0])))
            if norm<=3.e-14 and iteration>=2:break
            if iteration==32 or history[-1][-1]<=1.e-12:
                raise ClosureUnavailable('Unresolved compensated closure or singular finite Hessian.')
            step=np.linalg.solve(B,residual)
            for backtrack in range(28):
                frac=2.**(-backtrack);trial=A+frac*step
                try:r=at(trial)[3]
                except ClosureUnavailable:continue
                if (np.linalg.norm(r)<(1.-.2*frac)*norm or
                        (norm<=3.e-14 and backtrack==0 and np.linalg.norm(r)<=3.e-14)):
                    accepted.append(dict(A=A.copy(),rho=rho,n=n,B=B,residual=residual,
                                         step=step,fraction=frac))
                    A=trial;break
            else:raise ClosureUnavailable('Finite closure backtracking exhausted.')
    spectrum=np.linalg.eigvalsh(B)
    if spectrum[0]<=1.e-12:raise ClosureUnavailable('No nonsingular control differential for this root.')
    return dict(A=A,rho=rho,n=n,E=h[:,None]*dn,B=B,spectrum=spectrum,normalized_residual=residual,
                actual_integral=np.einsum('s,si->i',data['weights'],h[:,None]*dn),
                original_velocity_integral=np.einsum('s,si->i',data['weights'],data['p']),
                mu=mu,epsilon=eps,small_branch=bool(eps<=mu**2/128.),
                min_distance=float(rho.min()),history=np.asarray(history).reshape(-1,3),accepted_steps=accepted)


def columns(data,root,dp,dx):
    """dp is s x 3 x k and dx is 12 x k. Return all compensation and displacement derivatives."""
    p,h,t,w,m=(data[k] for k in ('p','h','t','w','mass'))
    dp=np.asarray(dp);dx=np.asarray(dx)
    if dp.ndim!=3 or dp.shape[:2]!=p.shape or dx.shape!=(12,dp.shape[2]):
        raise ValueError('Incomplete material or rotation directions.')
    k=dp.shape[2];Ader=np.zeros((3,k));Eder=np.zeros_like(dp,dtype=float)
    active=(np.any(dx!=0.,axis=0) if data['zero'] else np.ones(k,bool))
    if not np.any(active):return dict(A=Ader,E=Eder,implicit_A=Ader.copy(),integral=np.zeros((3,k)))
    if data['zero']:
        dw=np.einsum('sj,jck->skc',data['envelope'],dx[:,active].reshape(4,3,-1))
        dY=np.cross(dw,t[:,None,:])
        dA=np.linalg.solve(root['B'],np.einsum('s,skc->ck',m,dY))
        projected=dA.T[None,:,:]-t[:,None,:]*np.einsum('si,ik->sk',t,dA)[:,:,None]
        Ader[:,active]=dA
        Eder[:,:,active]=(h[:,None,None]*(dY-projected)).transpose(0,2,1)
        return dict(A=Ader,E=Eder,implicit_A=Ader.copy(),integral=np.einsum('s,sck->ck',data['weights'],Eder))
    d=dp[:,:,active].transpose(0,2,1)
    dh=np.einsum('si,ski->sk',t,d)
    dt=(d-t[:,None,:]*dh[:,:,None])/h[:,None,None]
    dw=np.einsum('sj,jck->skc',data['envelope'],dx[:,active].reshape(4,3,-1))
    W=w[:,None,:];b=data['b'][:,None];c=data['c'][:,None]
    cross=np.cross(W,dw)
    body=dw-b[:,:,None]*cross+c[:,:,None]*np.cross(W,cross)
    pre=dt+np.cross(body,t[:,None,:])
    dY=pre+rotated_increment(W,pre,data['sinc'][:,None],b)
    wq=data['weights'];length=wq@h
    relative_length=(wq@dh)/length
    def differentiate(state,dA):
        n=state['n'];rho=state['rho']
        df=dY-dA.T
        drho=np.einsum('si,ski->sk',n,df)
        dn=(df-n[:,None,:]*drho[:,:,None])/rho[:,None,None]
        dE=dh[:,:,None]*n[:,None,:]+h[:,None,None]*dn-d
        dG=np.einsum('s,skc->ck',wq,dE)/length
        return dE,dG,dn,drho
    zero=np.zeros((3,d.shape[1]))
    ideal=np.linalg.solve(root['B'],differentiate(root,zero)[1])
    actual=zero.copy()
    for state in root['accepted_steps']:
        _,dG,dn,drho=differentiate(state,actual)
        n=state['n'];rho=state['rho'];eta=state['step']
        dG-=state['residual'][:,None]*relative_length
        proj_eta=eta-n*(n@eta)[:,None]
        weight=m/rho
        var=dh/h[:,None]-relative_length-drho/rho[:,None]
        deffective=np.einsum('s,sk,sc->ck',weight,var,proj_eta)
        deffective-=np.einsum('s,skc,s->ck',weight,dn,n@eta)
        deffective-=np.einsum('s,sc,sk->ck',weight,n,np.einsum('skc,c->sk',dn,eta))
        actual+=state['fraction']*np.linalg.solve(state['B'],dG-deffective)
    final=differentiate(root,actual)[0]
    ideal_all=Ader.copy();ideal_all[:,active]=ideal
    Ader[:,active]=actual;Eder[:,:,active]=final.transpose(0,2,1)
    return dict(A=Ader,E=Eder,implicit_A=ideal_all,integral=np.einsum('s,sck->ck',wq,Eder))
