"""Fit both scalar two-jets using the Gauss equation on a moving plane of actual Cartesian differences."""
import numpy as np
from r940c_two_independent_physical_differences_and_their_integrable_material_weights import value_near

PAIRS=((0,0),(0,1),(1,1))
ANGLES=2*np.pi*np.arange(5)/5.
FOURIER=np.stack((np.ones(5),2*np.cos(ANGLES),2*np.sin(ANGLES),
                  2*np.cos(2*ANGLES),2*np.sin(2*ANGLES)))/5.


def half_angle_roots(q):
    a,b,c,d,e=q
    co=np.array([a+b+d,2*c+4*e,2*a-6*d,2*c-4*e,a-b+d])
    scale=float(np.max(abs(co)))
    if scale<1.e-13:return []
    co=co/scale
    while len(co)>1 and abs(co[-1])<1.e-12:co=co[:-1]
    roots=np.roots(co[::-1]) if len(co)>1 else []
    return [2*np.arctan(float(v.real)) for v in roots if abs(v.imag)<1.e-6*(1.+abs(v.real))]


def scalar_basis(direction,columns):
    # The columns are the true six products phi_j V. Recover all six entries of phi_j.
    d=direction;n=d[0]/(d[0]@d[0])
    Q=np.empty((6,columns.shape[-1]));Q[0]=n@columns[0]
    for i in range(2):Q[i+1]=n@columns[i+1]-(n@d[i+1])*Q[0]
    for k,(i,j) in enumerate(PAIRS,3):
        Q[k]=n@columns[k]-(n@d[k])*Q[0]-(n@d[i+1])*Q[j+1]-(n@d[j+1])*Q[i+1]
    return Q


def normalized(field,L,Gamma):
    rows=np.asarray(field)
    gradient=L@rows[1:3]
    covariant=rows[3:]-Gamma@rows[1:3]
    H=np.stack((covariant[[0,1]],covariant[[1,2]]))
    white=np.einsum('ai,ijk,bj->abk',L,H,L)
    return np.vstack((rows[0],gradient,white[0,0],np.sqrt(2.)*white[0,1],white[1,1]))


def plane_targets(y,v1,v2,cols,ref,g,priority,parity,tau):
    V=np.stack((v1,v2),axis=-1)
    base=V[0]
    left,sv,right=np.linalg.svd(base,full_matrices=False)
    if sv[-1]<max(2.e-5,5.e-4*sv[0]):return None
    u=v1[0]/np.linalg.norm(v1[0]);e=np.cross(v1[0],v2[0]);e/=np.linalg.norm(e)
    U=np.column_stack((u,np.cross(e,u)));K=U.T@base
    inv=(right.T/sv)@left.T
    L=np.linalg.inv(np.linalg.cholesky(g))
    aa=L@y[1:3]@e;hh=L@np.einsum('ijk,j->ik',V[1:3],e)
    w=value_near(aa/.985,hh/.985,priority)
    B=y[1:3]+V[1:3]@w
    white=L@B;n=white@e;slack=1.-n@n
    if slack<1.e-5:return None
    # Principal square root of I - n n^T, including n=0.
    root=np.eye(2)-np.outer(n,n)/(1.+np.sqrt(slack))
    sign=np.diag([1.,float(parity)])
    Gamma=np.linalg.solve(g,ref[1:3]@ref[3:].T).T
    refnormal=np.cross(*ref[1:3]);refnormal/=np.linalg.norm(refnormal)
    b0=ref[3:]@refnormal;detg=float(np.linalg.det(g));kref=(b0[0]*b0[2]-b0[1]**2)/detg
    nominal=y[3:]+V[3:]@w
    abs_b=np.sqrt(slack)
    pre=white@U
    def assemble(angle,all_data=False):
        co,si=np.cos(angle),np.sin(angle)
        O=np.array([[co,-si],[si,co]])@sign
        plane=root@O
        wn=np.linalg.solve(K,(plane-pre).T).T
        dw=np.linalg.solve(L,wn)
        T=B+dw@base.T
        R=nominal.copy()
        for k,(i,j) in enumerate(PAIRS):
            R[k]+=V[1+i]@dw[j]+V[1+j]@dw[i]
        h=((R-Gamma@T)@e)/(float(parity)*abs_b)
        gauss=(h[0]*h[2]-h[1]**2)/detg-kref
        if not all_data:return gauss
        N=np.cross(T[0],T[1]);N/=np.linalg.norm(N)
        d2w=(Gamma@T+h[:,None]*N-R)@inv.T
        wh=L@h[[0,1,1,2]].reshape(2,2)@L.T
        k=float(np.max(abs(np.linalg.eigvalsh(wh))))
        tcost=float(np.linalg.norm((L@(T-y[1:3]))))
        return np.vstack((w,dw,d2w)),gauss,k,tcost
    samples=np.array([assemble(p) for p in ANGLES])
    q=FOURIER@samples
    # Read both roots and extrema. The latter include tangencies and candidates when no real root exists.
    angles=[0.,np.pi,*ANGLES,*half_angle_roots(q),
            *half_angle_roots(np.array([0.,q[2],-q[1],2*q[4],-2*q[3]]))]
    best=None
    for p in angles:
        wanted,res,k,dist=assemble(p,True)
        residual=abs(res)*tau*tau
        score=3.*residual+max(0.,tau*k-1.)+.08*dist
        if best is None or score<best[0]:
            best=(score,wanted,residual,k,float(p))
    _,wanted,residual,curv,phase=best
    A=normalized(scalar_basis(v1,cols),L,Gamma)
    return A,normalized(wanted,L,Gamma),residual,tau*curv,phase,float(slack)


def gauss_offers(family,c,data,D,first):
    # All directions are full functions in this body's existing dictionary even when
    # the accepted baseline has already acquired arbitrary physical XYZ coefficients.
    other=1-first;one=family.inherited(other)-family.inherited(first)
    variants=[j for j,(i,op) in enumerate(family.variants) if i==first] or list(range(len(family.variants)))
    if not variants:return [],[]
    results=[];stats=[]
    for j,prio in ((variants[0],(.20,.38)),(variants[-1],(.53,.26))):
        col=len(family.sources)+j
        two=np.zeros_like(c);two[:family.cut].reshape(family.count,30)[col,:10]=1.
        systems={sign:[.00012*np.eye(30),np.zeros((30,2)),[]] for sign in (1,-1)}
        for y,J,ref,g,pairs in data:
            v1=J@one;v2=J@two
            block=J[:,:,:,other*30:(other+1)*30]-J[:,:,:,first*30:(first+1)*30]
            chosen=np.unique(np.r_[np.linspace(0,len(y)-1,min(12,len(y)),dtype=int),pairs.ravel()[:14]])
            for k in chosen:
                for sign,(M,B,obs) in systems.items():
                    out=plane_targets(y[k],v1[k],v2[k],block[k],ref[k],g[k],np.array(prio),sign,.1*D)
                    if out is None:continue
                    A,target,err,curv,angle,slack=out
                    factors=np.array([1.,.20*D,.20*D,.032*D*D,.032*D*D,.032*D*D])
                    factors/=np.maximum(1.,factors*np.linalg.norm(target,axis=1)/3.)
                    factors/=np.sqrt(len(chosen)*(1.+min(err,15.)+max(0.,min(curv,15.)-1.)))
                    weighted=factors[:,None]*A
                    M+=weighted.T@weighted;B+=weighted.T@(factors[:,None]*target)
                    obs.append((err,curv,angle,slack))
        for sign,(M,B,obs) in systems.items():
            if not obs:continue
            coeff=np.linalg.solve(M,B);coeff/=max(1.,np.max(abs(coeff))/2.)
            move=np.zeros_like(c);co=move[:family.cut].reshape(family.count,30)
            co[other]+=coeff[:,0];co[first]-=coeff[:,0];co[col]+=coeff[:,1]
            key='moving_plane_two_jet_'+str(j)+'_'+str(sign)
            results.append((key,move))
            stats.append(dict(name=key,finite_target_count=len(obs),dimensionless_Gauss_error_curvature_phase_and_slack_quantiles=np.quantile(obs,[0.,.5,1.],axis=0),
                assigned_weight_coefficients=coeff,choices_are_floating_proposals=True))
    return results,stats
