"""R827 weighted closure at the fixed R743 material speed, including actual Newton columns."""
import numpy as np

import r775_true_annulus_data as source
from r821_true_material_closure_and_implicit_columns import ClosureUnavailable, metric, trapezoid

FOOT=.050069
CENTRAL_LEFT=.052
CENTRAL_RIGHT=.598
END=.602


def window(ell):
    x=np.array([ell],float)
    c=source.scaled_step(x,FOOT,CENTRAL_LEFT)[0][0]*(1.-source.scaled_step(x,CENTRAL_RIGHT,END)[0][0])
    entrance=source.scaled_step(x,.045,.050)[0][0]*(1.-source.scaled_step(x,.052,.053)[0][0])
    return c,entrance


def reference_operand(ell,source_speed,ref_velocity,angular_gap):
    """angular_gap is the compensated fixed squared speed minus the R775 squared speed."""
    c,e=window(ell)
    h=np.linalg.norm(ref_velocity,axis=-1)
    if np.min(h)<=0. or np.min(source_speed)<=0.:raise ClosureUnavailable('Nonregular fixed source or phase reference.')
    if ell<=FOOT or ell>=.053 or e==0.:
        entrance=np.zeros_like(ref_velocity)
    else:
        gain=e*angular_gap/(source_speed+h)
        entrance=(gain/h)[:,None]*ref_velocity
    return dict(a=source_speed,entrance=entrance,c=c,reference_speed=h,
                compensated_source_squared_reference_difference=angular_gap)


def input_data(s,p,t,fixed):
    s,p=np.asarray(s,float),np.asarray(p,float)
    a,E0,c=fixed['a'],fixed['entrance'],fixed['c']
    if p.shape!=(len(s),3) or E0.shape!=p.shape or a.shape!=(len(s),):
        raise ValueError('Missing full material circumference or fixed-source data.')
    b=p+t*E0;v=np.linalg.norm(b,axis=1)
    if not np.isfinite(v).all() or v.min()<=1.e-12:raise ClosureUnavailable('Singular precorrected angular velocity.')
    T=b/v[:,None];add=t*c*(a-v);j=v+add
    if not np.isfinite(j).all() or j.min()<=1.e-12:raise ClosureUnavailable('Nonpositive target angular speed.')
    weight=trapezoid(s);length=weight@j;mass=weight*j/length
    return dict(s=s,p=p,t=t,E0=E0,c=c,a=a,v=v,T=T,j=j,added=add,weight=weight,length=length,mass=mass)


def solve(z):
    T,j,t,E0,m,qw,L=(z[k] for k in ('T','j','t','E0','mass','weight','length'))
    avg=m@T;center=T-avg
    cov=np.einsum('s,si,sj->ij',m,center,center);sv=np.linalg.eigvalsh(cov)
    mu=float(sv[0]+sv[1]);base=z['added'][:,None]*T+t*E0
    m0=float(np.linalg.norm(qw@base)/L)
    def at(A):
        dif=T-A;rho=np.linalg.norm(dif,axis=1)
        if np.min(rho)<=1.e-9:raise ClosureUnavailable('Pole in the weighted closure chart.')
        n=dif/rho[:,None]
        # (1-rho) computed from the unit-vector normalization identity.
        one_minus=(2.*(T@A)-A@A)/(1.+rho)
        change=(-A+T*one_minus[:,None])/rho[:,None]
        E=base+j[:,None]*change
        return dict(A=A.copy(),rho=rho,n=n,E=E,G=(qw@E)/L,B=metric(m,n,1./rho))
    A=np.zeros(3);steps=[];history=[]
    if t==0.:
        rec=dict(A=A.copy(),rho=np.ones(len(T)),n=T,E=np.zeros_like(T),G=np.zeros(3),B=metric(m,T,1.))
    else:
        for it in range(33):
            rec=at(A);G=rec['G'];err=float(np.linalg.norm(G))
            low=float(np.linalg.eigvalsh(rec['B'])[0])
            history.append((err,float(rec['rho'].min()),low))
            if low<=1.e-12:raise ClosureUnavailable('Singular fixed-source period matrix.')
            if err<=3.e-14 and it>=2:break
            if it==32:raise ClosureUnavailable('Weighted physical-period root unresolved.')
            move=np.linalg.solve(rec['B'],G)
            for back in range(28):
                f=2.**(-back);trial=A+f*move
                try:err2=np.linalg.norm(at(trial)['G'])
                except ClosureUnavailable:continue
                if err2<(1.-.2*f)*err or (err<=3.e-14 and back==0 and err2<=3.e-14):
                    steps.append(dict(**rec,move=move,fraction=f));A=trial;break
            else:raise ClosureUnavailable('Weighted period root did not accept a physical trial.')
    spectrum=np.linalg.eigvalsh(rec['B'])
    if spectrum[0]<=1.e-12:raise ClosureUnavailable('Unavailable derivative at retained root.')
    certain=bool(mu>0. and m0<3.*mu/8.)
    return dict(**rec,accepted_steps=steps,history=np.array(history).reshape(-1,3),
                covariance=cov,covariance_spectrum=sv,mu=mu,initial_residual=m0,wide_sufficient=certain,
                certified_radius=(1./np.sqrt(1.-2*m0/mu)-1.) if certain else None,
                spectrum=spectrum,actual_compensated_integral=qw@rec['E'],original_integral=qw@z['p'])


def columns(z,root,dp,dt):
    """All parameter derivatives of the actual accepted finite map and an independent implicit comparison."""
    T,v,j,t,a,c,E0,w,L,m=(z[k] for k in ('T','v','j','t','a','c','E0','weight','length','mass'))
    dp=np.asarray(dp);dt=np.asarray(dt)
    if dp.ndim!=3 or dp.shape[:2]!=T.shape or dt.shape!=(dp.shape[2],):
        raise ValueError('Incomplete material or amplitude derivative batch.')
    db=dp+E0[:,:,None]*dt
    dv=np.einsum('si,sik->sk',T,db)
    dT=(db-T[:,:,None]*dv[:,None,:])/v[:,None,None]
    dj=(1.-t*c)*dv+c*(a-v)[:,None]*dt
    normalized_length=(w@dj)/L
    def diff(rec,dA):
        n=rec['n'];rho=rec['rho'];df=dT-dA[None,:,:]
        dr=np.einsum('si,sik->sk',n,df)
        dn=(df-n[:,:,None]*dr[:,None,:])/rho[:,None,None]
        dE=n[:,:,None]*dj[:,None,:]+j[:,None,None]*dn-dp
        dG=np.einsum('s,sik->ik',w,dE)/L-rec['G'][:,None]*normalized_length
        return dE,dG,dr,dn
    zero=np.zeros((3,len(dt)))
    implicit=np.linalg.solve(root['B'],diff(root,zero)[1])
    if t==0.:
        actual=implicit
        v0=E0+c*(a-v)[:,None]*T
        gain=v0[:,:,None]*dt
        dA=np.linalg.solve(root['B'],np.einsum('s,sik->ik',w,gain)/L)
        E=gain-j[:,None,None]*(dA[None,:,:]-T[:,:,None]*np.einsum('si,ik->sk',T,dA)[:,None,:])
        actual=dA
    else:
        actual=zero.copy()
        for rec in root['accepted_steps']:
            _,dG,dr,dn=diff(rec,actual)
            n,rho,step=rec['n'],rec['rho'],rec['move']
            pr=step-n*(n@step)[:,None];mass=m/rho
            dm=mass[:,None]*(dj/j[:,None]-normalized_length-dr/rho[:,None])
            dB=np.einsum('sk,si->ik',dm,pr)
            dB-=np.einsum('s,sik,s->ik',mass,dn,n@step)
            dB-=np.einsum('s,si,sk->ik',mass,n,np.einsum('sik,i->sk',dn,step))
            actual+=rec['fraction']*np.linalg.solve(rec['B'],dG-dB)
        E=diff(root,actual)[0]
    return dict(A=actual,ideal_implicit_A=implicit,E=E,
                all_compensated_integral_directions=np.einsum('s,sik->ik',w,E))
