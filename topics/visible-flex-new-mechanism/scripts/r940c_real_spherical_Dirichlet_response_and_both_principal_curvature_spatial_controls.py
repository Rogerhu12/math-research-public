"""Couple the true Dirichlet angular responses and physical radial displacements on the same fixed C body."""
import numpy as np
from scipy.optimize import linprog
from r940c_complete_free_disk_Dirichlet_angles_and_their_physical_radius_response import from_world,to_world
from r940c_exact_spherical_latitude_twists_and_principal_curvature_rate_intervals import eig,scalar
from r940c_quadratic_darboux_residual_and_consistent_spherical_direction_two_jets import power,times,dotjets
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def shape_derivative(R,U,r,du,E):
    d=dotjets(U,U);s=d.copy();s[:,0]+=1.;ir=power(s,-1.);num=d.copy();num[:,0]-=1.
    a=np.concatenate((2.*U,num[:,:,None]),axis=2);P=times(ir,a)
    dr=2.*dotjets(U,du)
    derivative=times(ir,np.concatenate((2*du,dr[:,:,None]),axis=2)-times(dr,P))
    return (times(r,P)+times(R,derivative))@E


def spectra(y,g,tau):
    T=y[:,1:3];A=T@T.swapaxes(1,2);cross=np.cross(T[:,0],T[:,1]);area=np.linalg.norm(cross,axis=1);N=cross/area[:,None]
    H=y[:,3:];b=scalar(H,N[:,None])[:,[0,1,1,2]].reshape(-1,2,2);k,z=eig(b,A)
    m=np.zeros((len(y),2,2));m[:,0,0]=g[:,0];m[:,1,1]=g[:,1];v,q=eig(A,m)
    return np.column_stack((-tau*k[:,0],tau*k[:,1],1-v[:,0],v[:,1]-1)),(T,H,N,k,z,q,area)


def gradients(d,ref,tau):
    T,H,N,k,z,q,area=ref;T1=d[:,1:3]
    a=T@T1.swapaxes(1,2)+T1@T.swapaxes(1,2)
    dc=np.cross(T[:,0],T1[:,1])+np.cross(T1[:,0],T[:,1]);dn=(dc-scalar(dc,N)[:,None]*N)/area[:,None]
    h=(scalar(d[:,3:],N[:,None])+scalar(H,dn[:,None]))[:,[0,1,1,2]].reshape(-1,2,2)
    def quad(e,M):return np.einsum('ni,nij,nj->n',e,M,e)
    return np.column_stack((-tau*quad(z[:,:,0],h-k[:,0,None,None]*a),tau*quad(z[:,:,1],h-k[:,1,None,None]*a),
                            -quad(q[:,:,0],a),quad(q[:,:,1],a)))


@measured('C_true_spherical_inverse_projection_derivatives_and_coupled_radius_angular_cartesian_step')
def control(world,mer,disk,opts,groups,tau,eta,kpeak):
    if not opts:return [],{}
    cc=[];description=[]
    S0=opts[0][0]
    def add(a,label):
        if np.linalg.norm(a)<1e-9 or any(np.max(abs(a-b))<1e-8 for b in cc):return
        cc.append(a.copy());description.append(label)
    for S,data in opts:
        label=data['radial'];r=S.copy();r[:,1:]=0.;w=S.copy();w[:,0]=0.
        add(S,'combined '+label);add(r,'radius '+label)
        if label=='original admissible':add(w,'complete angular')
        else:
            w[:,1:]-=S0[:,1:];add(w,'angular response '+label)
    if not cc:return [],{}
    blocks=[];partials=[];checks=[];models=[]
    for group in groups:
        for k,t,p,g in group:
            v=np.flatnonzero(t>=1.13) if k=='upper-flat' else np.arange(len(t))
            if not len(v):continue
            t,p,g=t[v],p[v],g[v];Y=world.six(k,t,p);val,_=spectra(Y,g,tau)
            pick=np.unique(np.r_[np.argsort(val[:,:2].max(axis=1))[-40:],np.argsort(val[:,2:].max(axis=1))[-50:],
                                 np.linspace(0,len(t)-1,min(35,len(t)),dtype=int)])
            t,p,Y,g=t[pick],p[pick],Y[pick],g[pick];val,ref=spectra(Y,g,tau)
            R,U=from_world(Y,disk.c,disk.E);x,dx,dxx=mer.chart(k,t);C=disk.modes.read(x,p,True)
            C[3]=C[3]*dx[:,None]**2+C[1]*dxx[:,None];C[1]*=dx[:,None];C[4]*=dx[:,None]
            one=[]
            for j,q in enumerate(cc):
                delta=np.stack([a@q for a in C],axis=1)
                Z=shape_derivative(R,U,delta[:,:,0],delta[:,:,1:],disk.E);J=gradients(Z,ref,tau)
                if not j:
                    h=1e-5
                    yp=to_world(R+h*delta[:,:,0],U+h*delta[:,:,1:],disk.c,disk.E)
                    ym=to_world(R-h*delta[:,:,0],U-h*delta[:,:,1:],disk.c,disk.E)
                    fd=(yp-ym)/(2*h);err=float(np.max(abs(fd-Z)/np.maximum(1.,abs(Z))))
                    checks.append(dict(patch=k,signed_physical_six=err))
                    if err>6e-5:raise ArithmeticError('inverse stereographic physical two-jet derivative mismatch')
                one.append(J)
            blocks.append(val);partials.append(np.stack(one,axis=-1));models.append(dict(patch=k,count=len(t)))
    V=np.vstack(blocks);J=np.concatenate(partials);n=len(cc);offers=[]
    for hold,goal in ((.996,.96),(.988,1.004),(.999,.85),(.973,1.012)):
        threshold=np.array([hold*kpeak]*2+[goal*eta]*2)
        cuts=[set(np.argsort(V[:,j])[-56:].tolist()) for j in range(4)];last=None
        for it in range(5):
            rows=[];rhs=[]
            for j in range(4):
                ids=np.array(sorted(cuts[j]));rows.append(np.column_stack((J[ids,j],np.zeros((len(ids),n)),-np.ones(len(ids)))))
                rhs.extend(threshold[j]-V[ids,j])
            I=np.eye(n);zeros=np.zeros(n);rows.extend((np.column_stack((I,-I,zeros)),np.column_stack((-I,-I,zeros))))
            rhs.extend(np.zeros(2*n));lp=linprog(np.r_[np.zeros(n),np.full(n,.0015),1.],A_ub=np.vstack(rows),b_ub=rhs,
                bounds=[(-.75,.75)]*n+[(0,.75)]*n+[(0,None)],method='highs',options={'time_limit':4.})
            if not lp.success:break
            v=lp.x[:n];result=V+np.einsum('nij,j->ni',J,v);last=v
            if np.max(result-threshold)<=lp.x[-1]+1.e-6:break
            for j in range(4):cuts[j].update(np.argsort(result[:,j])[-25:].tolist())
        if last is not None:
            final=sum(a*b for a,b in zip(cc,last,strict=True));offers.append((final,dict(radius_and_angle_coupled=True,
                    curvature_factor=hold,Gram_factor=goal,coefficients=last,active_targets=description)))
    # Include a pure conformal proposal and the complete density response even when the linear cone was restrictive.
    for a,rep in opts:
        if rep['radial'] in ('original admissible','complete spherical density','complete Dirichlet three Gram'):offers.append((a,dict(direct=rep)))
    return offers,dict(signed_physical_checks=checks,model_sites=models,directions=description)
