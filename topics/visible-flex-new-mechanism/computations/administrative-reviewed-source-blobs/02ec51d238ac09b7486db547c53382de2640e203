"""Fit a positive homogeneous quaternion correction to the actual polar frames, material curl and closed-sphere position."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from r940b_fit_the_actual_material_exterior_derivative_of_the_entire_rotation_word import actual_curl
from r940b_complete_positions_from_the_high_order_rotation_words_of_a_projective_sphere import temporal_factors
from r940b_project_the_full_rotation_word_and_change_the_actual_material_axes import pseudoinverse


def frame(tangent):
    a,_,b=np.linalg.svd(tangent,full_matrices=False)
    v=a@b
    return np.concatenate((v,np.cross(v[:,0],v[:,1])[:,None]),axis=1)


def quaternion_projector(R):
    trace=np.trace(R,axis1=1,axis2=2)
    P=np.empty((len(R),4,4))
    P[:,0,0]=.25*(1.+trace)
    P[:,0,1:]=.25*np.column_stack((R[:,2,1]-R[:,1,2],R[:,0,2]-R[:,2,0],R[:,1,0]-R[:,0,1]))
    P[:,1:,0]=P[:,0,1:]
    P[:,1:,1:]=.25*(R+R.swapaxes(1,2)+(1.-trace)[:,None,None]*np.eye(3))
    return P


def clocks(theta):
    return np.array([1.-np.cos(theta),np.sin(theta),1.-np.cos(2*theta),np.sin(2*theta)])


def physical_rotation(u,T):
    """Two native covectors acted on by the rotation of the always nonzero (1,u)."""
    usq=np.einsum('ij,ij->i',u,u)
    v=u[:,None,:]
    return ((1.-usq[:,None,None])*T+2*np.sum(v*T,axis=2,keepdims=True)*v+2*np.cross(v,T))/(1.+usq[:,None,None])


def rotation_and_curl(U,A,C):
    u=U[:,0];p=U[:,1];q=U[:,2]
    den=1.+np.einsum('ij,ij->i',u,u)
    numer=(den[:,None]*C+2*np.cross(p-np.cross(u,p),A[:,1])
           -2*np.cross(q-np.cross(u,q),A[:,0]))
    return physical_rotation(u,A),np.linalg.norm(numer,axis=1)/den


def source_data(sources,parents,words,ders,ids,theta,with_target):
    records=[]
    for (ch,seq,end),parent,axes,da in zip(sources,parents,words,ders,strict=True):
        w=ch.weights/(len(sources)*np.sum(ch.weights))
        psi=ch.P[:,:3,ids]
        X=ch.X[:,1:3]
        oldframe=frame(ch.L@X)
        chart=[]
        for t in theta:
            A,C=actual_curl(axes,da,t,X)
            if with_target:
                # The analytic donor's native length coordinate is sampled in [0,1].
                # This smooth periodic observation clock leaves both physical ends unchanged.
                target=parent.six(.5*np.pi*(1.-np.cos(t)))
                Z=frame(ch.L@target[:,1:3])
                R=Z.swapaxes(1,2)@oldframe
                B=frame(ch.L@A).swapaxes(1,2)@oldframe
                P=quaternion_projector(R@B.swapaxes(1,2))
            else:P=None
            chart.append((A,C,P))
        records.append((ch,psi,w,np.linalg.det(ch.L),chart))
    return records


def direction(records,theta,curl_weight,reg):
    n=records[0][1].shape[2];N=3*n
    H=np.zeros((4,N,4,N));rhs=np.zeros((4,N));ss=np.eye(3)
    for ch,psi,w,det,seq in records:
        A0=psi[:,0];p,q=psi[:,1],psi[:,2]
        for t,(A,C,P) in zip(theta,seq,strict=True):
            f=clocks(t);eye=ss-P[:,1:,1:]
            # [n,mode,Cartesian] blocks of the real, sign-independent variance normal matrix.
            h=np.einsum('ni,nj,nab->iajb',A0,w[:,None]*A0,eye,optimize=True).reshape(N,N)
            target=np.einsum('ni,nj,n->ij',A0,P[:,1:,0],w,optimize=True).ravel()
            # dG=2[(du_1)xA_2-(du_2)xA_1] at u=0. Both native components are retained.
            b1=np.cross(ss[None,:,:],A[:,1,None,:]);b2=np.cross(ss[None,:,:],A[:,0,None,:])
            d=2.*(p[:,:,None,None]*b1[:,None,:,:]-q[:,:,None,None]*b2[:,None,:,:])
            d=d.reshape(len(C),N,3).transpose(0,2,1)
            wc=curl_weight*w*det*det
            h+=np.einsum('nck,ncl,n->kl',d,d,wc,optimize=True)
            target-=np.einsum('nck,nc,n->k',d,C,wc,optimize=True)
            H+=np.einsum('i,j,kl->ikjl',f,f,h);rhs+=f[:,None]*target
    H=H.reshape(4*N,4*N)/len(theta);rhs=rhs.ravel()/len(theta)
    scale=np.maximum(.012,np.sqrt(np.maximum(0.,H.diagonal())))
    normal=H/scale[:,None]/scale[None,:]+reg*reg*np.eye(len(scale))
    c=cho_solve(cho_factor(normal,lower=True),rhs/scale)/scale
    return c.reshape(4,n,3)


def position(solver,records,theta,co_u,read_co=None):
    degree=solver.degree;k=solver.k
    pend=np.zeros(2*degree);pend[::2]=(-1.)**np.arange(1,degree+1)-1.
    factors=[temporal_factors(t,k,degree) for t in theta]
    tm=np.stack([d-g*pend if solver.fixed_end else d for f,d,g in factors])
    objectives=[];cur=0.;alignment=0.;worst=0.;umax=0.
    for idx,(ch,psi,w,det,rows) in enumerate(records):
        _,seq,end=solver.sources[idx]
        wh=solver.weights[idx];start=ch.X[:,1:3]
        low=(np.stack([solver.scale**j*z[:,1:3] for j,z in enumerate(seq[1:],1)]) if k else
             np.empty((0,)+start.shape))
        gap=end[:,1:3]-start if end is not None else 0.
        block=[]
        for theta0,(A,C,P),(f,unused,g) in zip(theta,rows,factors,strict=True):
            coef=np.einsum('i,ilc->lc',clocks(theta0),co_u)
            U=np.einsum('nil,lc->nic',psi,coef)
            Y,res=rotation_and_curl(U,A,C)
            usq=np.einsum('ni,ni->n',U[:,0],U[:,0])
            q=np.column_stack((np.ones(len(U)),U[:,0]))
            pole=np.einsum('na,nab,nb->n',q,P,q,optimize=True)/(1.+usq)
            alignment+=float(w@(1.-pole))
            cur+=float(w@((det*res)**2));worst=max(worst,float(np.max(det*res)))
            umax=max(umax,float(np.sqrt(usq.max())))
            goal=wh@(Y-start-np.einsum('j,jnic->nic',f,low)-g*gap)
            block.append(goal.reshape(-1,3))
        objectives.append(np.stack(block))
    rhs=np.concatenate(objectives,axis=1)
    if read_co is None:
        ti,_=pseudoinverse(tm)
        tmp=np.einsum('kt,tnc->knc',ti,rhs,optimize=True)
        co=np.einsum('an,knc->kac',solver.space_inverse,tmp,optimize=True)
    else:co=read_co
    loss=0.
    for A,rhs0 in zip(solver.designs,objectives,strict=True):
        residual=np.einsum('tk,na,kac->tnc',tm,A,co,optimize=True)-rhs0
        loss+=float(np.sum(residual*residual))/(2*len(theta))
    return co,dict(integrable_position_residual=loss,sampled_squared_half_rotation_sine=alignment/len(theta),
        sampled_curl_squared=cur/len(theta),maximum_sampled_curl=worst,maximum_sampled_Cayley_norm=umax,
        analytic_relative_quaternion_squared_norm_lower=1.,angles=len(theta))


def solve(solver,parents,words,ders,ids,weight=.12):
    n=solver.degree
    train=2*np.pi*np.arange(2*n+3)/(2*n+3)
    validation=2*np.pi*(np.arange(4*n+5)+.317)/(4*n+5)
    sets=source_data(solver.sources,parents,words,ders,ids,train,True)
    u=direction(sets,train,weight,.04)
    tests=[];choices=[]
    for step in (0.,.16,.52,1.):
        co,info=position(solver,sets,train,step*u)
        info['gain']=step;tests.append(info)
        value=info['integrable_position_residual']+.25*info['sampled_squared_half_rotation_sine']+weight*info['sampled_curl_squared']
        choices.append((value,step,co))
    top=min(choices,key=lambda a:a[0]);old=choices[0]
    del sets
    held=source_data(solver.sources,parents,words,ders,ids,validation,True)
    independent=[]
    for item in ((old,top) if top[1] else (old,)):
        _,step,co=item
        _,info=position(solver,held,validation,step*u,co)
        info['gain']=step
        val=info['integrable_position_residual']+.25*info['sampled_squared_half_rotation_sine']+weight*info['sampled_curl_squared']
        independent.append((val,item,info))
    val,choice,report=min(independent,key=lambda b:b[0])
    return choice[2],choice[1]*u,dict(training=tests,held=[a[2] for a in independent],chosen_step=choice[1],
        independent_objective=val,spatial_modes=list(map(int,ids)),branch='free relative projective quaternion and actual Cartesian Fourier position',
        rational_target_time_quadrature_certified=False,actual_physical_position_degree=n)
