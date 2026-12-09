"""Update the entire material registration and then its single spatial SPD.

At every control time a minimax linearization prices both actual tensor
eigenvalues in one fixed reference tensor. The two shears are genuine
degree-one maps of the whole torus for every time by an integer
longitudinal coefficient check. Re-evaluate the nonlinear pullback and
the final single common tensor on separate material and time grids.
"""
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix,hstack,vstack,eye
from scipy.optimize import linprog
from flint import arb,ctx
from geometry import Basis
from registered_harmonic_balanced import points,mix
from direct_positive_harmonic_torus import SH,DEN,direct_diameter
from joint_true_area_material_torus import area_and_gradient
from verify_changed_exact_area_prefix import rebuilt
from fit_changed_start_positive_common_tensor import SIZE,Q,sym,fit
from certify_complete_areas_and_material_motion import gauss10,moments
from forward_bounds import I
from constant_area_parallel_repair import report
MS=(9,11);NC=int(np.prod(MS));MQ=2**30

def lift(q,M):
    a=Basis(q,*MS,1).jets(M[...,0:1])[:,:,0]
    y=q.copy();y[:,0]+=a[:,0]
    b=Basis(y,*MS,1).jets(M[...,1:2])[:,:,0]
    shape=(len(q),2,2);U=np.broadcast_to(np.eye(2),shape).copy();V=U.copy()
    U[:,:,0]+=a[:,1:];V[:,:,1]+=b[:,1:];y[:,1]+=b[:,0]
    return y,U@V

def roughness():
    base=np.arange(NC).reshape(MS);r=[];g=[]
    for comp in (0,1):
        for axis in (0,1):
            idx=(base+comp*NC).ravel();right=(np.roll(base,-1,axis)+comp*NC).ravel()
            rows=np.repeat(np.arange(NC),2);cc=np.stack((idx,right),axis=1).ravel()
            tag=csr_matrix((np.tile([1.,-1.],NC),(rows,cc)),shape=(NC,2*NC+1))
            r.extend([tag,-tag]);g.extend([np.full(NC,.012),np.full(NC,.012)])
    return vstack(r),np.concatenate(g)

def representation(q,K0,f,C):
    X=Basis(q+f['registered_shift'][0],*SH,1).jets(K0/DEN)[:,1:3]
    S=np.linalg.cholesky(X@X.swapaxes(1,2))
    J=sym(Basis(q,*SIZE,0).b[0]@C.reshape(-1,3))
    return S@J@S.swapaxes(1,2)

def gradient_step(P,t,f,q,N,Wref,area,rhs0,old,lim):
    beta=mix(f['shift_time'],t,f['registered_shift'])
    w=Basis(q+beta,*SH,2).jets(P)*area
    T=w[:,1:3];Acc=w[:,[3,4,4,5]].reshape(-1,2,2,3)
    g=T@T.swapaxes(1,2);z=Wref@g@Wref.swapaxes(1,2)
    E,u=np.linalg.eigh(z);u=Wref.swapaxes(1,2)@u
    rows=[];rhs=[]
    for j,sg in [(0,-1.),(1,1.)]:
        v=u[:,:,j];dv=(v[:,None,:]@T)[:,0]
        data=[]
        for k in (0,1):
            dx=2*np.einsum('ni,nij,nj->n',v,Acc[:,:,k],dv)
            ell=2*np.einsum('ni,ni->n',T[:,k],dv)
            data.append(N.b[0].multiply(dx[:,None])+N.b[1].multiply((ell*v[:,0])[:,None])
                       +N.b[2].multiply((ell*v[:,1])[:,None]))
        A=hstack([sg*data[0],sg*data[1],-np.ones((len(q),1))],format='csr')
        rows.append(A);rhs.append(-sg*(E[:,j]-1))
    rows.append(rhs0[0]);rhs.append(rhs0[1])
    c=np.r_[np.zeros(2*NC),1.]
    bounds=[(-lim,lim)]*(2*NC)+[(0.,None)]
    sol=linprog(c,A_ub=vstack(rows,format='csr'),b_ub=np.concatenate(rhs),
                bounds=bounds,method='highs-ipm',options={'time_limit':35})
    if sol.x is None:return np.zeros((*MS,2)),float(max(1-E[:,0].min(),E[:,1].max()-1)),False
    return sol.x[:-1].reshape(2,*MS).transpose(1,2,0),float(sol.x[-1]),bool(sol.success)

def normalized_grams(K,f,ts,kn,mc,tt,q):
    A0=Basis(q+f['registered_shift'][0],*SH,1).jets(K[0]/DEN)[:,1:3]
    W=np.linalg.inv(np.linalg.cholesky(A0@A0.swapaxes(1,2)))
    BA=Basis(points((73,83),.26),*SH,1);area0=area_and_gradient(K[0]/DEN,BA)
    data=[]
    for t in tt:
        P=mix(ts,t,K)/DEN;b=mix(f['shift_time'],t,f['registered_shift'])
        qq,J=lift(q,mix(kn,t,mc)/MQ)
        T=J@Basis(qq+b,*SH,1).jets(P)[:,1:3]
        d=W@T;data.append((area0/area_and_gradient(P,BA))*(d@d.swapaxes(1,2)))
    return np.asarray(data)
def price(data,q,C):
    J=sym(Basis(q,*SIZE,0).b[0]@C.reshape(-1,3))
    Qm=np.linalg.inv(np.linalg.cholesky(J));E=np.linalg.eigvalsh(Qm@data@Qm.swapaxes(1,2))
    return float(E[:,:,0].min()),float(E[:,:,1].max())
def jac_min(mc):
    return [int(MQ+MS[k]*np.diff(mc[...,k],axis=k+1,append=np.take(mc[...,k],[0],axis=k+1)).min()) for k in (0,1)]
def main():
    ctx.prec=160;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    f=np.load(p/'all_pair_compatible_physical_torus_and_one_material_translation_path_with_positive_density.npz')
    v=np.load(p/'full_direct_harmonic_world_simplex_with_same_certified_initial_surface_and_common_positive_tensor.npz')
    b=np.load(p/'released_initial_world_tori_and_their_exact_area_normalized_tails.npz')
    a=np.load(p/'all_world_mode_updates_of_the_changed_start_equal_area_movie_against_its_initial_metric.npz')
    c=np.load(p/'one_common_positive_dyadic_metric_per_actual_released_start_world_step.npz')
    ts=f['time'];baseline=f['world']+v['world_increment']
    baseline[:int(b['prefix'])+1]=rebuilt(f,v,b,int(a['initial_world']))
    n,d=direct_diameter(baseline[0]);gs=gauss10()
    initial=moments(I(baseline[0]/DEN),gs,2)
    tk=np.unique(np.r_[ts[:9],np.linspace(0,1,33),c['witness'][:,:,0].ravel()])
    q=points((25,29),.173);qh=points((39,43),.667);BA=Basis(points((71,83),.31),*SH,1)
    N=Basis(q,*MS,1);rough=roughness()
    short=np.unique(np.r_[tk,(np.arange(79)+.371)/79]);work=c['working_time'];held=c['held_time']
    records=[];coeff=[];charts=[];steps=[];global_reserve=[]
    for ix,world_step in enumerate(c['step']):
        K=baseline+(int(world_step)*a['increment']+128)//256;P0=K[0]/DEN
        C=c['C'][ix]/int(c['denominator']);G=representation(q,K[0],f,C);Wi=np.linalg.inv(np.linalg.cholesky(G))
        area0=area_and_gradient(P0,BA);ae=moments(I(K[-1]/DEN),gs,1)
        scale=(initial[1]/ae[0]).sqrt().upper()
        lip=[arb(3*SH[k]*int(abs(np.roll(K[-1],-1,axis=k)-K[-1]).max()))/DEN*scale for k in (0,1)]
        raw_motion=a['motion'][np.flatnonzero(a['steps']==world_step)[0]]
        cap=min(.022,max(.0002,float((min(raw_motion[:2])-.305)*n/d/(float(lip[0]+lip[1])+1.e-9))))
        M=[];margins=[];ok=0
        for j,t in enumerate(tk):
            if j==0:M.append(np.zeros((*MS,2)));margins.append(0.);continue
            P=mix(ts,t,K)/DEN;s=np.sqrt(area0/area_and_gradient(P,BA))
            m,ep,status=gradient_step(P,t,f,q,N,Wi,s,rough,C,cap if t==1 else .025)
            M.append(m);margins.append(ep);ok+=int(status)
        M=np.rint(MQ*np.stack(M)).astype(np.int64);trials=[]
        for den in (0,32,96,160,256):
            mc=(den*M+128)//256
            cert=jac_min(mc)
            if min(cert)<=0:raise ArithmeticError('two shears lost orientation')
            data=normalized_grams(K,f,ts,tk,mc,short,q)
            lo,hi=price(data,q,C)
            loss=sum(lip[k]*int(abs(mc[-1,...,k]).max())/MQ for k in (0,1))*d/n
            mot=[float((arb(float(raw_motion[k]))-arb('0.000000001')-loss).lower()) for k in (0,1)]
            er=max(1-lo,hi-1)
            trials.append((er+24*max(0.,.301-min(mot)),den,lo,hi,mot,cert))
        best=min(trials,key=lambda z:z[0]);mc=(best[1]*M+128)//256;data=normalized_grams(K,f,ts,tk,mc,work,q)
        oldval=price(data,q,C);J,hist=fit(data,q)
        ll,hh=price(data,q,J);CJ=np.rint(Q*.5*(ll+hh)*J).astype(np.int64)
        if np.min(np.minimum(CJ[:,0],CJ[:,2])-abs(CJ[:,1]))<=0:raise ArithmeticError('nonpositive target control')
        Af=normalized_grams(K,f,ts,tk,mc,held,qh)
        cand=[(price(data,q,X),price(Af,qh,X)) for X in (C,CJ/Q)]
        use=min(range(2),key=lambda j:max(1-cand[j][0][0],cand[j][0][1]-1,1-cand[j][1][0],cand[j][1][1]-1))
        pick=CJ.reshape(*SIZE,3) if use else c['C'][ix]
        print('true registered equal-area torus with a single material tensor',int(world_step),best,
            cand,use,ok,len(tk)-1,float(raw_motion[2]),flush=True)
        charts.append(mc);coeff.append(pick);steps.append(int(world_step));global_reserve.append(jac_min(mc))
        records.append(dict(world_step=int(world_step),material_step=best[1],work_and_held=cand,
                  target_choice=use,accepted_endpoint_motion=best[4],image_gap=float(raw_motion[2])-1.e-9,
                  multiplier_bounds=best[5],trials=trials,working_LP_completed=ok,working_LP_total=len(tk)-1,
                  time_control=tk.tolist()))
    np.savez_compressed(o/'two_positive_periodic_shears_and_one_fixed_tensor_on_each_released_start_physical_torus.npz',
                  chart=charts,target=coeff,steps=steps,time=tk,chart_denominator=MQ,target_denominator=Q,
                  chart_size=MS,target_size=SIZE,positive_integer_bounds=global_reserve)
    report(o,'true_two_shear_constantly_equal_area_torus_joint_metric_and_registered_motion.json',dict(records=records))
if __name__=='__main__':main()
