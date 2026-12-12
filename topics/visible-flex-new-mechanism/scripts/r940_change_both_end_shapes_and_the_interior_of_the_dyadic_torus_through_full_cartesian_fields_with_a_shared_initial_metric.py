"""Fit a shared initial world deformation and two independent temporal fields on a saved biquintic torus."""
from pathlib import Path
from fractions import Fraction
import json
import numpy as np
from scipy.sparse.linalg import cg,LinearOperator
from scipy.optimize import linprog
from flint import ctx
import corrected_control_fields_on_the_explicit_second_torus as repair
import actual_periodic_harmonic_stresses_for_the_three_world_fields as harmonic
from recovered_coupled_contact_torus_before_releasing_both_end_shapes import ID,ZIP

parent=repair.parent
SH,DEN=repair.SH,repair.DEN
TIME_DEN=2**20
NF=3
OUT='two_free_endpoint_shapes_and_an_interior_field_on_the_explicit_focal_repair_torus.json'
PAR='the_selected_biquintic_world_after_releasing_its_initial_and_final_shapes.npz'


def weight(t):
    return np.rint(TIME_DEN*np.array([1.,np.sin(np.pi*t),t])).astype(np.int64)


def restore(p):
    binding=json.loads((p/'bound_complete_physical_parent.json').read_text())
    rec=json.loads((p/repair.OUT).read_text());old,oldzip=repair.ID,repair.ZIP
    if (binding['run'],binding['sha256'])!=(ID,ZIP) or not rec['finished'] or rec['parent']!=old:
        raise ValueError('different physical contact repair')
    try:
        repair.ID,repair.ZIP=ID,ZIP
        W,cfg,marks,report,oldK,delta,tk,alt=repair.restore(p)
    finally:repair.ID,repair.ZIP=old,oldzip
    choice=rec['selected'] if rec['selected'] is not None else rec['closest_geometry']
    name=repair.PAR if rec['selected'] is not None else 'closest_full_contact_repair_with_its_own_stored_coordinates.npz'
    if choice is None:return W,cfg,marks,report,oldK,tk,rec['branches']['0']['endpoint'],None
    with np.load(p/name,allow_pickle=False) as z:
        if int(z['source'])!=old or int(z['denominator'])!=DEN or z['choice'].tolist()!=choice or not np.array_equal(z['times'],tk):
            raise ArithmeticError('different retained control field')
        K=z['controls'].copy()
    source=oldK if choice[0]==0 else oldK+delta
    if not np.array_equal(K[[0,-1]],source[[0,-1]]):raise ValueError('contact correction changed a protected end')
    return W,cfg,marks,report,K,tk,rec['branches'][str(choice[0])]['endpoint'],choice


def packed(V,B):
    controls=V.reshape(NF,-1,3).transpose(1,0,2).reshape(B.n*B.m,3*NF)
    du=(B.b[1]@controls).reshape(-1,NF,3);dv=(B.b[2]@controls).reshape(-1,NF,3)
    return np.stack((du,dv),axis=2).reshape(len(du),6*NF)


def adjoint(q,B):
    p=q.reshape(len(B.x),NF,2,3)
    v=B.b[1].T@p[:,:,0].reshape(len(p),3*NF)+B.b[2].T@p[:,:,1].reshape(len(p),3*NF)
    return v.reshape(*SH,NF,3).transpose(2,0,1,3)


def raw_stresses(T,shape):
    values,S=harmonic.PeriodicForms(T.reshape(*shape,2,3)).rows((1.,0.))
    A=2*np.einsum('kpij,pja->kpia',S.reshape(5,len(T),2,2),T)/len(T)
    return values,A


def local_moments(K,tk,B,mask):
    n=len(B.x);freq=6*NF
    H=np.zeros((n,freq,freq));b=np.zeros((n,freq));cost=0.
    T0=B.jets(K[0].astype(float)/DEN)[:,1:3];G0=T0@T0.swapaxes(1,2)
    L=np.linalg.inv(np.linalg.cholesky(G0));order=np.unique(np.r_[np.arange(len(tk))[::2],len(tk)-1,0])
    all_weights=[]
    for j in order:
        t=float(tk[j]);w=weight(t)/TIME_DEN;T=B.jets(K[j].astype(float)/DEN)[:,1:3]
        Et=L@T;e,Q=np.linalg.eigh(Et@Et.swapaxes(1,2))
        u0=Q[:,:,0];u1=Q[:,:,1]
        for u in (u0,u1,(u0+u1)*2**-.5,(u0-u1)*2**-.5):
            v=np.einsum('pi,pij->pj',u,L)
            d0=np.einsum('pi,pia->pa',v,T0);dt=np.einsum('pi,pia->pa',v,T)
            residual=(dt*dt).sum(1)-1.
            coeff=(.055+np.minimum(2.,abs(residual)/.7)**4)/(4*len(order))
            B0=2*v[:,:,None]*(dt-d0)[:,None,:];B1=2*v[:,:,None]*dt[:,None,:]
            row=np.stack((B0,w[1]*B1,w[2]*B1),axis=1).reshape(n,freq)
            H+=np.einsum('p,pi,pj->pij',coeff,row,row)
            b+=(coeff*residual)[:,None]*row;cost+=float(np.mean(coeff*residual**2))
        all_weights.append(float(np.max(abs(e-1))))
    rhs=-adjoint(b/n,B)
    # The five genuine integral rows also move when the initial embedding moves.
    small=(27,31);Ba=parent.geom.Basis(parent.points(small,.171),*SH,1)
    initial,origin=raw_stresses(Ba.jets(K[0].astype(float)/DEN)[:,1:3],small)
    scal=np.r_[1/initial[0],1/max(.1,initial[1]),1/np.sqrt(initial[1]*initial[3]),1/max(.1,initial[3]),1.]
    tests={}
    probe=np.zeros((NF,*SH,3))
    points=parent.points(SH)
    for i in range(NF):
        for j in range(3):probe[i,:,:,j]=.0007*np.cos(2*np.pi*((i+1)*points[:,0]+(j+1)*points[:,1])+.3*j).reshape(SH)
    probe*=mask
    dq=packed(probe,B);left=np.sum(b*dq);right=-np.sum(rhs*probe)*n
    tests['collocation_adjoint']=float(abs(left-right)/max(1.,abs(left),abs(right)))
    if tests['collocation_adjoint']>5e-11:raise ValueError('periodic material row adjoint mismatch')
    hrows=[];res=[];law=[]
    for j in np.unique(np.r_[order[::7],len(tk)-1]):
        T=Ba.jets(K[j].astype(float)/DEN)[:,1:3];values,stress=raw_stresses(T,small);w=weight(tk[j])/TIME_DEN
        if j==order[::7][len(order[::7])//2]:
            dp=packed(probe,Ba).reshape(len(T),NF,2,3)
            d0=dp[:,0];dt=np.einsum('k,pkic->pic',w,dp)
            exact=np.einsum('kpic,pic->k',stress,dt)-np.einsum('kpic,pic->k',origin,d0)
            Tfirst=Ba.jets(K[0].astype(float)/DEN)[:,1:3];size=2**-15
            va=lambda z:harmonic.PeriodicForms(z.reshape(*small,2,3)).rows((1.,0.))[0]
            fd=(va(T+size*dt)-va(T-size*dt)-va(Tfirst+size*d0)+va(Tfirst-size*d0))/(2*size)
            tests['both_end_area_period_and_affinity']=float(max(abs(fd-exact)/np.maximum(1.,abs(exact))))
            if tests['both_end_area_period_and_affinity']>2e-6:raise ArithmeticError(('initial and later harmonic shape variation',tests))
        for i in range(5):
            R=np.stack((stress[i]-origin[i],w[1]*stress[i],w[2]*stress[i]),axis=1)
            hrows.append((adjoint(R.reshape(len(T),18),Ba)*mask).ravel()*scal[i]);res.append((values[i]-initial[i])*scal[i])
        law.append([float(tk[j]),*(values-initial).tolist()])
    return H/n,rhs,np.asarray(hrows),np.array(res),dict(training_times=len(order),intrinsic_times=len(law),mean_square=cost,
        maximum=max(all_weights),intrinsic_difference=law,derivative_audits=tests)


def lap(V):
    x=np.zeros_like(V)
    for axis in (1,2):x+=(2*V-np.roll(V,1,axis)-np.roll(V,-1,axis))*SH[axis-1]**2
    return x


def solve(H,rhs,hs,rl,B,mask,reg,law,shared):
    n=rhs.size;use=mask.copy();use=np.broadcast_to(use,rhs.shape).copy()
    if shared:use[1:]=False
    hs=hs*use.ravel();r=(rhs.ravel()-law*(hs.T@rl)/max(1.,len(rl)))*use.ravel()
    f2=np.fft.fftfreq(SH[0]);f3=np.fft.fftfreq(SH[1])
    eig=(2*SH[0]*np.sin(np.pi*f2))[:,None]**2+(2*SH[1]*np.sin(np.pi*f3))[None,:]**2
    trace=float(np.mean(H.diagonal(axis1=1,axis2=2))*len(B.x));mu=reg*(.008**2)
    den=.00003+(max(.0002,trace)+reg)*eig/len(B.x)+mu*eig**2/len(B.x)
    def op(flat):
        V=flat.reshape(rhs.shape)*use;q=packed(V,B);v=np.einsum('pij,pj->pi',H,q)
        L=lap(V);ans=adjoint(v,B)+(.00003*V+(reg*L+mu*lap(L))/len(B.x))
        out=ans.ravel()+law*(hs.T@(hs@V.ravel()))/max(1.,len(rl))
        return out*use.ravel()+flat*(~use.ravel())
    def pre(flat):
        V=flat.reshape(rhs.shape)*use;y=np.fft.ifft2(np.fft.fft2(V,axes=(1,2))/den[None,:,:,None],axes=(1,2)).real
        return (y*use).ravel()+flat*(~use.ravel())
    A=LinearOperator((n,n),matvec=op,dtype=float);M=LinearOperator((n,n),matvec=pre,dtype=float)
    x,status=cg(A,r,M=M,rtol=1.e-5,maxiter=120)
    V=x.reshape(rhs.shape)*use
    bound=np.max(np.linalg.norm(V[0],axis=-1)+np.linalg.norm(V[1],axis=-1)+np.linalg.norm(V[2],axis=-1))
    V*=min(1.,.038/max(bound,1.e-20));v=np.rint(DEN*V).astype(np.int64)
    return v,dict(conjugate_gradient=int(status),relative_residual=float(np.linalg.norm(op(x)-r)/max(1.e-20,np.linalg.norm(r))),
                  maximum_unscaled=float(bound),full_normal_prediction=float(x@(A@x)-2*x@r))


def increments(V,tk,c):
    # Rounding the final combined displacement at each true knot defines the stored physical world.
    return np.stack([np.rint(np.einsum('f,fijk->ijk',weight(t)/TIME_DEN,V)*c).astype(np.int64) for t in tk])

def finite_rows(K,tk,V,metric,geom,r):
    bm=parent.geom.Basis(metric,*SH,1);bg=parent.geom.Basis(geom,*SH,2)
    times=np.unique(np.r_[tk[::9],tk[-1],(np.arange(43)+.617)/43]);Qs=[];cuts=[];cr=[]
    T0=bm.jets(K[0].astype(float)/DEN)[:,1:3];W=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(1,2)))
    U0=np.array([bm.jets(z[0].astype(float)/DEN)[:,1:3] for z in V]);cache={}
    for t in times:
        X=repair.packet(K,t,tk,bm,cache);Z=repair.packet(K,t,tk,bg,cache);T=X[:,1:3]
        full=np.einsum('f,kfijc->kijc',weight(t)/TIME_DEN,V)/DEN
        U=np.array([bm.jets(k)[:,1:3] for k in full]);tt=W@T;e,E=np.linalg.eigh(tt@tt.swapaxes(1,2))
        for j,sg in ((0,-1.),(1,1.)):
            ix=repair.top(sg*(e[:,j]-1),12);u=E[ix,:,j];v=np.einsum('pi,pij->pj',u,W[ix])
            x=np.einsum('pi,pic->pc',v,T0[ix]);y=np.einsum('pi,pic->pc',v,T[ix])
            dx=np.einsum('pi,kpic->pkc',v,U0[:,ix]);dy=np.einsum('pi,kpic->pkc',v,U[:,ix])
            Qs.append((x,y,dx,dy))
        A,b,typ=repair.cuts(Z,bg,X,bm,W,r,.92);keep=np.array(typ)!='spectrum'
        columns=full.transpose(0,3,1,2).reshape(len(V),-1)
        cuts.append(A[keep]@columns.T);cr.append(np.maximum(0.,b[keep]))
    return [np.concatenate(xs) for xs in zip(*Qs)],np.vstack(cuts),np.concatenate(cr)


def try_eps(data,A,b,eps,limit):
    x,y,dx,dy=data;n=A.shape[1]
    old=(x*x).sum(-1);now=(y*y).sum(-1)
    d0=2*np.einsum('pi,pki->pk',x,dx);dt=2*np.einsum('pi,pki->pk',y,dy)
    Q0=dx@dx.swapaxes(1,2);Qt=dy@dy.swapaxes(1,2)
    J=np.vstack((dt-(1+eps)*d0,(1-eps)*d0-dt));Q=np.concatenate((Qt,(1-eps)*Q0))
    rhs=np.r_[(1+eps)*old-now,now-(1-eps)*old]
    mats=[A,J];bounds=[b,rhs]
    for _ in range(16):
        M=np.vstack(mats);rhs2=np.concatenate(bounds);eye=np.eye(n)
        rows=np.vstack((np.column_stack((M,np.zeros_like(M))),np.column_stack((eye,-eye)),np.column_stack((-eye,-eye))))
        opt=linprog(np.r_[np.zeros(n),np.ones(n)],A_ub=rows,b_ub=np.r_[rhs2,np.zeros(2*n)],
                    bounds=[(-limit,limit)]*n+[(0,None)]*n,method='highs')
        if not opt.success:return None
        z=opt.x[:n];qz=Q@z;f=J@z+qz@z-rhs;bad=f>2e-8
        if not bad.any():return z
        take=np.flatnonzero(bad);take=take[np.argsort(f[take])[-60:]]
        tangent=J[take]+2*qz[take];mats.append(tangent);bounds.append(tangent@z-f[take])
    return None

def main():
    ctx.prec=184;parent.cert.DEN=DEN
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    W,cfg,marks,report,K,tk,ep,parent_choice=restore(p);ref=W.raw[4]
    qg,qm,fg,fm=repair.choose_sites(W,cfg,report)
    q=parent.points(SH);B=parent.geom.Basis(q,*SH,1)
    labels=np.unique(np.concatenate([v['labels'] for v in W.raw[5]['signed']]))
    fixed=np.vstack((marks[labels],ep['terminal_pair']));basis=parent.geom.Basis(fixed,*SH,0)
    mask=np.ones((*SH,1),bool);mask.reshape(-1)[np.unique(basis.b[0].indices)]=False
    if not mask.any():raise ValueError('marked controls occupy the entire torus')
    protected=~mask.reshape(SH)
    H,b,hrows,rl,info=local_moments(K,tk,B,mask);bank=[];checks=[]
    for shared,reg,hweight in ((True,.0012,.06),(False,.0008,.17),(False,.006,.44)):
        U,rec=solve(H,b,hrows,rl,B,mask,reg,hweight,shared)
        if np.any(U[:,protected]):raise ValueError('a true witness control stencil was released')
        bank.append(U);checks.append(rec)
    bank=np.array(bank)
    np.savez_compressed(o/'common_and_two_independent_time_fields_in_actual_biquintic_control_coordinates.npz',
                        fields=bank,knots=tk,source=ID,denominator=DEN,time_denominator=TIME_DEN)
    r=np.nextafter(float(Fraction(*ep['D_rational'])/10),np.inf)
    dims,inc,rhs=finite_rows(K,tk,bank,qm[::2],qg[::2],r)
    x,y,dx,dy=dims;start=float(np.max(abs((y*y).sum(1)/(x*x).sum(1)-1)))
    trials=[np.zeros(len(bank))];pred=[]
    for limit in (.4,1.,1.5):
        low=0.;high=min(start,.99999);last=None
        for _ in range(14):
            eps=(low+high)/2;z=try_eps(dims,inc,rhs,eps,limit)
            if z is None:low=eps
            else:high=eps;last=z
        pred.append([limit,low,high,None if last is None else last.tolist()])
        if last is not None:trials.extend([last,last/2])
    for i in range(len(bank)):
        for a in (1.,.25):trials.append(np.eye(len(bank))[i]*a)
    keys=[]
    for v in trials:
        h=np.rint(v*2**16).astype(np.int64).tolist()
        if h not in keys:keys.append(h)
    ft=W.raw[7];gt=W.raw[8];times=np.unique(np.r_[tk,(tk[1:]+tk[:-1])/2,ft[::4],(np.arange(131)+.321)/131])
    geot=np.unique(np.r_[tk,(tk[1:]+tk[:-1])/2,gt[::3],(np.arange(139)+.637)/139])
    Bm=parent.geom.Basis(fm,*SH,1);Bg=parent.geom.Basis(fg,*SH,2)
    S=dict(finished=False,source=ID,source_zip=ZIP,parent=parent_choice,reference=ref.sha,thresholds=pred,keys=keys,
           fixed_labels=labels.tolist(),protected_control_count=int(protected.sum()),solver=info,checks=checks,
           grid=[len(times),len(fm),len(geot),len(fg)],trials=[]);save=lambda:(o/OUT).write_text(json.dumps(S));save()
    parent.cert.prepare();best=None;selected=None;fallback=None;bestg=np.inf;baseval=None
    for i,key in enumerate(keys):
        V=np.einsum('k,kfijc->fijc',np.asarray(key)/2**16,bank)
        incs=increments(V,tk,1.)
        if np.any(incs[:,protected]):raise ValueError('protected polynomial values changed')
        C=K+incs
        if i:
            cap=parent.cert.diameter(C[0]);end=parent.cert.endpoints(C[0],C[-1],marks,W.raw[5]['signed'],cap)
            low,points=parent.cert.diameter_lower(C[0]);end['D_lower_rational']=[low.numerator,low.denominator];end['D_lower_witness']=points
        else:end=ep
        trial=dict(key=key,endpoint=end)
        if not end['valid']:
            S['trials'].append(trial);save();continue
        value=repair.actual_prices(C,tk,ref,Bm,Bg,times,geot,end);trial.update(value)
        S['trials'].append(trial);save();g=max(value['geometry']);peak=max(value['spectrum'][1])
        if i==0:baseval=peak;continue
        if g<bestg:
            bestg=g;fallback=i
            np.savez_compressed(o/'closest_geometric_world_with_both_real_end_surfaces_changed.npz',controls=C,times=tk,
                                denominator=DEN,source=ID,choice=i,ref=ref.sha)
        if g<1. and peak<baseval-1.e-9 and (best is None or peak<best):
            best=peak;selected=i
            np.savez_compressed(o/PAR,controls=C,times=tk,denominator=DEN,source=ID,choice=i,ref=ref.sha)
    S.update(finished=True,selected=selected,closest_geometry=fallback);save()
    print('common physical field and free endpoints on actual dyadic torus',parent_choice,S['grid'],selected,fallback,
          [(i,x.get('spectrum'),x.get('geometry'),x['endpoint']['valid']) for i,x in enumerate(S['trials'])],flush=True)

if __name__=='__main__':main()
