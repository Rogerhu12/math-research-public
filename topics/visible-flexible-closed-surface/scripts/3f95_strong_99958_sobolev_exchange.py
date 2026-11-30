"""Coordinated full-position Sobolev directions for an anchored physical strong bridge."""
import numpy as np
from scipy.linalg import cholesky_banded,cho_solve_banded


def dot(a,b):
    return np.einsum("...i,...i->...",a,b)


def sections(q,side):
    angle=.5*np.arctan2(2*q[:,1],q[:,0]-q[:,2])+np.where(side>0,0.,np.pi/2)
    return np.cos(angle),np.sin(angle)


def wall(q):
    return abs((q[:,0]+q[:,2])/2)+np.hypot((q[:,0]-q[:,2])/2,q[:,1])


class RadialRiesz:
    """All clamped physical coefficients share one positive band per Fourier index."""
    def __init__(self,F,smoothing):
        n=F.nw
        width=F.L*F.cap
        knots=np.linspace(0.,1.,n+1)
        z,w=np.polynomial.legendre.leggauss(6)
        t=(knots[:-1,None]+np.diff(knots)[:,None]*(z+1)/2).ravel()
        weights=(width*np.diff(knots)[:,None]*w/2).ravel()
        scalar=[F.br.radial(t,n,b)/width**b for b in range(3)]
        mass,grad,hess=[v.T@(weights[:,None]*v) for v in scalar]
        self.mode=np.asarray(F.desc)[:,1]
        self.chol={}
        self.norm_fixture=0.
        ell2=smoothing**2
        for k in np.unique(self.mode):
            power=(1.+float(k))**2
            H=(1+power+ell2*power**2)*mass+(1+2*ell2*power)*grad+ell2*hess
            band=np.zeros((6,len(H)))
            for i in range(6):
                band[i,:len(H)-i]=np.diag(H,-i)
            C=cholesky_banded(band,lower=True,check_finite=False)
            self.chol[k]=C
            rhs=np.cos(.31*np.arange(len(H))+.77)
            v=cho_solve_banded((C,True),rhs,check_finite=False)
            self.norm_fixture=max(self.norm_fixture,float(np.max(abs(H@v-rhs))))
        if self.norm_fixture>2e-7:
            raise ArithmeticError(("Full radial Riesz-band inverse differs",self.norm_fixture))

    def inverse_rows(self,rows):
        # rows=(sites,radial,channels), solve each SPD band with all of its
        # actual channel and site right-hand sides in a single operation.
        result=np.empty_like(rows)
        ns,nr,_=rows.shape
        for k,fac in self.chol.items():
            ids=np.flatnonzero(self.mode==k)
            rhs=rows[:,:,ids].transpose(1,0,2).reshape(nr,-1)
            sol=cho_solve_banded((fac,True),rhs,check_finite=False)
            result[:,:,ids]=sol.reshape(nr,ns,len(ids)).transpose(1,0,2)
        return result


def rows(D,q,cuts):
    ix=np.array([a[0] for a in cuts],dtype=np.int64)
    sign,c,s=np.asarray([r[1:] for r in cuts]).T
    m=len(ix)
    G=np.zeros((m,*D.F.W.shape))
    b=sign*(q[ix,0]*c*c+2*q[ix,1]*c*s+q[ix,2]*s*s)
    for z in range(0,m,96):
        sl=slice(z,min(z+96,m))
        j=ix[sl]
        pv,pu=D.covectors(j,sign[sl],c[sl],s[sl])
        r=np.einsum("ack,ac->ak",D.F.br.angular(D.F.desc,D.ph[j],0),pv)
        a=np.einsum("ack,ac->ak",D.F.br.angular(D.F.desc,D.ph[j],1),pu)
        for l in range(6):
            G[np.arange(z,z+len(j)),D.lo[j]+l,:]=D.dr[j,l,None]*r+D.r[j,l,None]*a
    return G,b


def pairwise_simplex(K,b,strength,max_iterations=8500):
    # The dual of min_h max_i (b_i + A_i h) + ||h||_H^2/(2*tau).
    # Transfer mass between the two most violated KKT sites on the simplex.
    n=len(b)
    x=np.zeros(n)
    i=int(np.argmax(b))
    x[i]=1.
    kx=K[:,i].copy()
    for it in range(max_iterations):
        g=strength*kx-b
        j=int(np.argmin(g))
        active=np.flatnonzero(x>0)
        i=int(active[np.argmax(g[active])])
        gap_away=g[i]-g[j]
        if gap_away<=6e-8:
            break
        curv=strength*(K[i,i]+K[j,j]-2*K[i,j])
        a=x[i] if curv<=1e-17 else min(x[i],gap_away/curv)
        if i==j or a<=0:
            break
        x[i]-=a
        x[j]+=a
        kx+=a*(K[:,j]-K[:,i])
        if it%512==511:
            kx=K@x
    g=strength*(K@x)-b
    if np.min(x)<0 or abs(x.sum()-1)>2e-11:
        raise ArithmeticError("Non-simplex optimization iterate")
    return x,dict(iterations=it+1,nonzero=int(np.count_nonzero(x)),
                  normalized_primal_dual_gap=float(x@g-np.min(g)))


def initial(D,q,cap):
    options=D.witnesses(q,max(130,cap))
    identified={}
    for i,sg in options:
        m=(q[i,0]+q[i,2])/2
        w=sg*m+np.hypot((q[i,0]-q[i,2])/2,q[i,1])
        if not np.any(D.r[i]) and not np.any(D.dr[i]):
            continue
        key=int(D.bins[i]),sg
        if key not in identified or identified[key][0]<w:
            identified[key]=(w,i,sg)
    pick=sorted(identified.values(),reverse=True)[:cap]
    if not pick:
        raise ArithmeticError("No active physical position rows")
    ids=np.asarray([item[1] for item in pick])
    sg=np.asarray([item[2] for item in pick])
    c,s=sections(q[ids],sg)
    return [(int(i),int(sign),float(x),float(y)) for i,sign,x,y in zip(ids,sg,c,s)]


def evaluate(D,q,ix,direction):
    v,u=D.delta(direction,ix)
    V,U=D.V[ix],D.U[ix]
    j=np.column_stack((2*dot(V,v),dot(v,U)+dot(V,u),2*dot(U,u)))
    h=np.column_stack((dot(v,v),dot(v,u),dot(u,u)))
    tries=[]
    for a in (.12,.3,.58,.85,1.):
        trial=wall(q[ix]+a*j+a*a*h)
        tries.append((float(trial.max()),a))
    _,a=min(tries)
    lin=q[ix]+a*j
    return min(tries),lin


def coordinated(D,q,base,emit,limit=240,probes=18000):
    if limit<20 or limit>640:
        raise ValueError("Unsupported full-position active count")
    cuts=initial(D,q,limit)
    initial_count=len(cuts)
    ix=np.unique(np.r_[np.arange(0,len(q),max(1,len(q)//probes)),[j for j,_ in D.witnesses(q,240)],
                       [j for j,_,_,_ in cuts],np.arange(D.bounds[-2],D.bounds[-1])]).astype(int)
    if len(ix)==0:
        raise ArithmeticError("Empty nonlinear verification set")
    before=float(wall(q[ix]).max())
    candidates=[]
    diag=[]
    for ell in (.018,.055):
        H=RadialRiesz(D.F,ell)
        current=list(cuts)
        for ex in range(2):
            G,b=rows(D,q,current)
            Z=H.inverse_rows(G)
            gs=G.reshape(len(G),-1)
            zs=Z.reshape(len(Z),-1)
            K=gs@zs.T
            symmetry=float(np.max(abs(K-K.T)))
            K=(K+K.T)/2
            scale=float(np.median(np.diag(K)[np.diag(K)>0]))
            if not scale>0 or symmetry>3e-9*max(np.diag(K)):
                raise ArithmeticError(("Invalid full physical reproducing Gram",scale,symmetry))
            K/=scale
            # Pay one true operator/Jacobian comparison including radial, angular,
            # normalized and shifted material directions, for each physical basis.
            x=np.cos(.47*np.arange(len(b))+.2)/len(b)
            h=np.tensordot(x,Z,axes=1)*base/scale
            i,sg,c,s=current[0]
            v,u=D.delta(h,np.array([i]))
            true=float(2*sg*dot(c*D.V[i]+s*D.U[i],c*v[0]+s*u[0]))
            adj=float(G[0].ravel()@h.ravel())
            if abs(true-adj)>2e-10*max(1e-4,abs(true)):
                raise ArithmeticError(("Coordinated actual-field adjoint differs",true,adj))
            trials=[]
            for trust in (.35,1.4,6.,24.):
                lam,info=pairwise_simplex(K,b/base,trust)
                P=-(trust*base/scale)*np.tensordot(lam,Z,axes=1)
                mag=float(abs(P).max())
                if mag>2e-4:
                    P*=2e-4/mag
                (peak,alpha),lin=evaluate(D,q,ix,P)
                trials.append((peak,alpha,P,lin,trust,info))
            trials.sort(key=lambda row:row[0])
            for peak,a,P,lin,trust,info in trials[:2]:
                candidates.append((peak,ell,ex,trust,a*P))
                diag.append(dict(smoothing=ell,exchange=ex,rows=len(b),rho=trust,probe_peak=peak,alpha=a,
                                 baseline=before,actual_Jacobian_error=abs(true-adj),radial_inverse_fixture=H.norm_fixture,**info))
            if ex==0:
                best_probe,a,P,_,trust,_=trials[0]
                dv,du=D.delta(a*P)
                j=np.column_stack((2*dot(D.V,dv),dot(dv,D.U)+dot(D.V,du),2*dot(D.U,du)))
                h=np.column_stack((dot(dv,dv),dot(dv,du),dot(du,du)))
                entire=q+j+h
                real,sites=D.scores(entire)
                options=D.witnesses(entire,100)
                ix_full=np.array([i for i,sg in options],dtype=np.int64)
                side=np.array([sg for i,sg in options])
                c,s=sections(entire[ix_full],side)
                w=side*(entire[ix_full,0]+entire[ix_full,2])/2+np.hypot((entire[ix_full,0]-entire[ix_full,2])/2,entire[ix_full,1])
                bins=set()
                for k in np.argsort(-w):
                    i=int(ix_full[k])
                    tag=(int(D.bins[i]),int(side[k]))
                    if tag in bins:
                        continue
                    bins.add(tag)
                    current.append((i,int(side[k]),float(c[k]),float(s[k])))
                    if len(bins)>=48:
                        break
                emit("actual-complete-Sobolev-separation",smoothing=ell,trust=trust,probe_peak=best_probe,
                     actual_peaks=real,sites=sites,new_supports=len(bins))
                del dv,du,j,h,entire
            del G,Z,gs,zs,K
    candidates.sort(key=lambda row:row[0])
    selected=candidates[:5]
    emit("full-physical-Sobolev-variations",initial_rows=initial_count,probe_sites=len(ix),diagnostics=diag,
         actual_candidate_count=len(selected),claim="proposals; nonlinear full grid and own complete geometry are still required")
    return [(dict(probe_peak=p,smoothing=ell,exchange=ex,trust=rho),C) for p,ell,ex,rho,C in selected]
