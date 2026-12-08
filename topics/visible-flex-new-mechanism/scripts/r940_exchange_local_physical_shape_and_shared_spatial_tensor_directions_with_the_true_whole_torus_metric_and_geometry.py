"""Exchange both material tensor inequalities with local world controls, a free initial diameter, and three period-area returns at every phase."""
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack,block_diag,eye,kron
from sparse_cartesian_world import SiteRows
from spatial_target import frame,matrix,exact_positive
from coupled_physical_world import CoupledPhysicalWorld
from canonical_joint_normal import report
from mode_quotient import FREQUENCIES
from scaled_waves import scale_at
from strip_minimax import price
import geometry as E


def pad(A,before,total):
    A=csr_matrix(A)
    return hstack([csr_matrix((A.shape[0],before)),A,csr_matrix((A.shape[0],total-before-A.shape[1]))],format='csr')


def fixed_constraints(data,phases,cap,world,nw,nc):
    n=len(phases);ng=n*nw+3*nc+4;off=n*nw
    dmcol=ng-2
    fixed=[];right=[];equality=[]
    for i,(station,prep,geo) in enumerate(phases):
        vv=prep['geometry'];nd=int(prep['diameter_rows'])
        coeff=vv.copy();upper=.9998-vv
        if nd:
            coeff[-nd:]=-1.;upper[-nd:]=1.-vv[-nd:]
        fixed.append(pad(geo,i*nw,ng)+pad(coeff[:,None],dmcol,ng));right.extend(upper)
        equality.append(pad(prep['eq'],i*nw,ng))
    epcols=np.r_[np.arange(nw),np.arange(off-nw,off)]

    def append(idx,vec,rhs):
        fixed.append(csr_matrix((vec,(np.zeros(len(idx),int),idx)),shape=(1,ng)))
        right.append(rhs)

    X=data['marks'];dX=data['mark_jacobian'];scores=[]
    for m in world.model.measures:
        ids=np.asarray(m['labels'],int);w=np.asarray(m['weights']);w=w/w.sum()
        P=X[0,ids]-w@X[0,ids];Q=X[1,ids]-w@X[1,ids]
        l,_,v=np.linalg.svd((P.T*w)@Q)
        rot=(l*np.array([1.,1.,m['sign']*np.linalg.det(l@v)]))@v
        dif=Q-P@rot;value=np.sqrt(w@(dif*dif).sum(1))
        f=w[:,None]*dif/(value*cap)
        a=np.einsum('pd,pdl->l',-f@rot.T,dX[0,ids]);b=np.einsum('pd,pdl->l',f,dX[1,ids])
        append(np.r_[epcols,dmcol],np.r_[-a,-b,.30005],value/cap-.30005)
        scores.append(float(value/cap))
    M=data['moment'];H=data['H'];k=data['k'];d=data['derivative']
    scale=scale_at(k,*H,0.);orig=price(k,M[1],M[0],scale);upper=orig['upper'];beta=orig['translation']
    ph=np.exp(2j*np.pi*(k@beta));delta=(ph*M[1]-M[0])/scale
    for i,frequency in enumerate(k):
        v=np.r_[-d[0,i],ph[i]*d[1,i],2j*np.pi*ph[i]*M[1,i]*frequency]/(scale[i]*upper)
        directions=np.exp(2j*np.pi*np.arange(8)/8)
        if abs(delta[i])>1e-14:directions=np.r_[directions,delta[i]/abs(delta[i])]
        for axis in directions:
            append(np.r_[epcols,ng-4,ng-3],np.real(axis.conjugate()*v),
                   1.-np.real(axis.conjugate()*delta[i])/upper)
    for tag in FREQUENCIES:
        i=np.flatnonzero(np.all(k==tag,axis=1)|np.all(k==-np.asarray(tag),axis=1))[0]
        a,b=M[:,i];sg=np.sign(abs(b)-abs(a))
        v=sg*np.real(np.r_[-d[0,i]*np.conj(a)/abs(a),d[1,i]*np.conj(b)/abs(b)])
        append(epcols,v,0.)
    return vstack(fixed,format='csr'),np.array(right),vstack(equality,format='csr'),scores,float(upper)


def cones(phases,spline,L,Q,A,rays,nw,ng,e0):
    blocks=[];rights=[];nt=len(phases);start=nw*nt
    for i,(world,prep,_) in enumerate(phases):
        for sign in (-1.,1.):
            group=[(p,v) for t,p,s,v in rays if t==i and s==sign]
            if not group:continue
            ids=np.array([p for p,_ in group],int);v=np.array([a for _,a in group])
            cov=np.einsum('pji,pj->pi',Q[ids],v)
            m=np.einsum('pij,pj->pi',prep['J'][ids],cov)
            physical=world.metric(ids,m)
            direction=np.einsum('pji,pj->pi',L[ids],cov)
            u,w=direction.T
            mat=hstack([spline[ids].multiply(z[:,None]) for z in (u*u,2*u*w,w*w)],format='csr')
            M=pad(sign*physical,i*nw,ng)+pad(-(sign+e0)*mat,start,ng)
            M+=pad(-np.ones((len(ids),1)),ng-1,ng)
            blocks.append(M);rights.extend(e0-sign*(np.einsum('pa,pab,pb->p',v,A[i,ids],v)-1.))
    return vstack(blocks,format='csr'),np.asarray(rights)


def missed(A,delta,target,e0,de,limit,tolerance):
    rays=[];count=0
    for sign in (-1.,1.):
        V=sign*(A+delta-np.eye(2))-(sign+e0)*target-(e0+de)*np.eye(2)
        w,U=np.linalg.eigh(V);worst=w[...,1]
        time=np.argmax(worst,axis=0);ids=np.arange(len(time))
        val=worst[time,ids];count+=int(np.sum(val>tolerance))
        for p in np.argsort(-val)[:limit]:
            if val[p]<=tolerance:break
            t=time[p];rays.append((float(val[p]),int(t),int(p),sign,U[t,p,:,1].copy()))
        for t in range(len(A)):
            p=int(np.argmax(worst[t]))
            if worst[t,p]>tolerance:rays.append((float(worst[t,p]),t,p,sign,U[t,p,:,1].copy()))
    rays.sort(key=lambda r:-r[0])
    return [r[1:] for r in rays],count,(rays[0][0] if rays else 0.)


def main(additional=None,warm=None):
    from scipy.sparse import load_npz
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    bank=np.load(p/'complete-sparse-cartesian-torus-stations-and-shared-positive-tensor.npz')
    z,ts,shape=bank['sites'],bank['times'],tuple(bank['shape'])
    cap=float(bank['cap']);world=CoupledPhysicalWorld(p,'verified_endpoint_compensation');phases=[]
    for j in range(len(ts)):
        s=p/f'sparse-actual-phase-{j:02d}'
        a=dict(np.load(str(s)+'-metric-frame-and-global-multipliers.npz'))
        station=SiteRows.restore(a['q'],a['Y'],shape,a['affine'])
        phases.append((station,a,load_npz(str(s)+'-focal-chord-diameter.npz')))
    spline=E.Basis(z,*bank['target_shape'],0).b[0];L=frame(spline,bank['frame']);C=bank['target']
    H=L@matrix(spline@C)@L.swapaxes(-1,-2);Q=np.linalg.inv(np.linalg.cholesky(H))
    A=Q@bank['gram']@Q.swapaxes(-1,-2);e0=float(np.max(abs(np.linalg.eigvalsh(A)-1)))
    nw=3*np.prod(shape)+3;nt=len(ts);nc=len(C);off=nw*nt;ng=off+3*nc+4
    endpoint=np.load(p/'two-actual-sparse-cartesian-endpoint-character-and-mark-rows.npz')
    M,rhs,eq,scores,wave=fixed_constraints(endpoint,phases,cap,world,nw,nc)
    if additional is not None:
        ext,limits=additional(p,ts,nw,ng)
        M=vstack([M,ext],format="csr");rhs=np.r_[rhs,limits]
    gate=abs(np.linalg.eigvalsh(matrix(C))[:,0]);bounds=[]
    for _ in ts:bounds.extend([(-.004,.004)]*(nw-3)+[(-.018,.018)]*3)
    bounds.extend([(-a,a) for a in np.tile(np.minimum(.055,.23*gate),3)])
    bounds.extend([(-.003,.003)]*2+[(-.0015,.002),(-.10,.01)])
    # Bound second differences of actual Cartesian coefficients in each cyclic
    # direction. The three affine return vertices and target increments are separate.
    I=np.arange(np.prod(shape)).reshape(shape)
    rows=[]
    for ax in (0,1):
        c=np.stack([np.roll(I,1,axis=ax),I,np.roll(I,-1,axis=ax)],axis=2).reshape(-1,3)
        ids=np.arange(c.size//3)
        rows.append(csr_matrix((np.tile([1.,-2.,1.],len(ids)),(np.repeat(ids,3),c.ravel())),shape=(len(ids),len(ids))))
    smooth=vstack(rows,format='csr')
    phase=hstack([block_diag([smooth]*3),csr_matrix((3*smooth.shape[0],3))])
    smooth=pad(kron(eye(nt),phase),0,ng)
    M=vstack([M,smooth,-smooth],format='csr');rhs=np.r_[rhs,np.full(2*smooth.shape[0],.0045)]
    rays,_,_=missed(A,0.,0.,e0,0.,175,-.031)
    if warm is not None:
        warm_coef,warm_target,warm_delta=warm
        dA=[]
        for (st,a,_),cc in zip(phases,warm_coef):
            dY=st.eval_coeff(cc);T=Q@a['J'].swapaxes(1,2)@a['Y'][:,1:3]
            dT=Q@a['J'].swapaxes(1,2)@dY[:,1:3]
            dA.append(dT@T.swapaxes(1,2)+T@dT.swapaxes(1,2))
        F=Q@L;dt=F@matrix(spline@warm_target)@F.swapaxes(1,2)
        old,_,_=missed(A,np.array(dA),dt,e0,warm_delta,260,-.018)
        rays.extend(old)
    extra=[];extra_rhs=[];history=[];retained=None
    for j in range(12):
        R,b=cones(phases,spline,L,Q,A,rays,nw,ng,e0)
        extra.append(R);extra_rhs.append(b)
        obj=np.zeros(ng);obj[-1]=1.
        sol=linprog(obj,A_ub=vstack([M,*extra],format='csr'),b_ub=np.r_[rhs,np.concatenate(extra_rhs)],
                    A_eq=eq,b_eq=np.zeros(eq.shape[0]),bounds=bounds,method='highs',
                    options={'primal_feasibility_tolerance':1e-8,'dual_feasibility_tolerance':1e-8})
        if not sol.success:raise ArithmeticError((sol.status,sol.message))
        x=sol.x;pc=x[:off].reshape(nt,nw);dc=x[off:off+3*nc].reshape(3,nc).T
        physical=[]
        for (st,a,_),coef in zip(phases,pc):
            dW=st.eval_coeff(coef);T=Q@a['J'].swapaxes(1,2)@a['Y'][:,1:3]
            dT=Q@a['J'].swapaxes(1,2)@dW[:,1:3]
            physical.append(dT@T.swapaxes(1,2)+T@dT.swapaxes(1,2))
        fd=Q@L;dH=fd@matrix(spline@dc)@fd.swapaxes(1,2)
        rays,count,worst=missed(A,np.array(physical),dH,e0,x[-1],95,4e-7)
        safe=x[-1]+max(0.,worst)
        record=dict(exchange=j,rows=sum(v.shape[0] for v in extra),delta=float(x[-1]),
                    remaining=count,maximum_violation=float(worst),actual_linear_upper=float(e0+safe),
                    geometry_slack=float(np.min(rhs-M@x)),period_residual=float(np.max(abs(eq@x))))
        history.append(record);print('coupled sparse whole torus exchange',record,flush=True)
        if retained is None or safe<retained[0]:
            retained=(safe,x.copy(),j)
            np.savez_compressed(out/'lowest-actual-linear-cone-exchange-so-far.npz',
                                direction=x,times=ts,shape=shape,e0=e0,upper=e0+safe,phase=j)
        report(out,'actual-linear-cone-exchange-progress.json',history)
        if count==0:break
    safe,x,it=retained;pc=x[:off].reshape(nt,nw);dc=x[off:off+3*nc].reshape(3,nc).T
    cert=exact_positive(C+dc)
    np.savez_compressed(out/'actual-local-cartesian-shape-direction-and-entire-spatial-comparison-target.npz',
                        times=ts,shape=shape,xyz=pc[:,:-3].reshape(nt,3,*shape).transpose(0,2,3,1),
                        return_derivative=pc[:,-3:],frame=bank['frame'],target=C,target_increment=dc,
                        target_shape=bank['target_shape'],cap=cap,relative_cap=x[-2],
                        endpoint_translation_increment=x[-4:-2],base=e0)
    report(out,'complete-sparse-local-torus-linear-exchange-with-shared-physical-diameter-and-target.json',
           dict(initial=e0,linear_upper=e0+safe,retained=it,positive_target=cert,history=history,
                original_signed=scores,original_endpoint_wave=wave,world_columns=off,target_columns=3*nc,
                relative_cap=float(x[-2]),site_count=len(z)))
    print('retained physical direction and complete compared spatial metric',it,e0,e0+safe,cert[1],x[-2],flush=True)


if __name__=='__main__':main()
