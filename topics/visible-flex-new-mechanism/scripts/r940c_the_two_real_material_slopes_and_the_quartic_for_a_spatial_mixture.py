"""Recover a scalar mixture and its two physical material slopes from two measured C position fields."""
import numpy as np
from scipy.optimize import minimize_scalar
from numpy.polynomial.polynomial import polymul,polysub,polyroots

SECOND=((3,4),(4,5))


def cof(R):
    return np.array([[R[1,1],-R[1,0]],[-R[0,1],R[0,0]]])


def point(X,Y,ref,g,W,priority):
    displacement=Y-X;length=np.linalg.norm(displacement[0])
    if length<1.e-7:return None
    e=displacement[0]/length
    projection=np.eye(3)-np.outer(e,e)
    L=np.linalg.inv(np.linalg.cholesky(g));delta=displacement[1:3];T=X[1:3]
    a0=L@T@projection;dA=L@delta@projection
    R=np.stack((np.eye(2)-a0@a0.T,-(a0@dA.T+dA@a0.T),-dA@dA.T))
    poly=polysub(polymul(R[:,0,0],R[:,1,1]),polymul(R[:,0,1],R[:,1,0]))
    norm=float(np.max(abs(poly)));roots=[]
    if norm>1.e-13:
        for x in polyroots(poly/norm):
            if abs(x.imag)<2.e-6 and -1.e-7<=x.real<=1.+1.e-7:
                roots.append(float(np.clip(x.real,0.,1.)))
    def large(w):
        a=a0+w*dA
        return np.linalg.eigvalsh(a@a.T)[-1]
    if not roots:
        minimum=minimize_scalar(large,bounds=(0.,1.),method='bounded',options={'xatol':1.e-7})
        roots=[0.,1.,float(minimum.x)]
    roots.extend([priority])
    # W consists of the positions and two material derivatives of the exact
    # products of each scalar design column with the vector displacement.
    value=e@W[0]/length
    first=(np.einsum('c,ick->ik',e,W[1:3])-(delta@e)[:,None]*value)/length
    A=np.vstack((value,L@first))
    opts=[]
    for w in roots:
        B=T+w*delta;Ap=B@projection;aa=L@Ap
        ev,axes=np.linalg.eigh(aa@aa.T)
        if ev[-1]<0.:continue
        lower=abs(ev[-1]-1.)
        R0=L@g@L.T-aa@aa.T;C=cof(R0)
        Fw=float(np.sum(C*(-dA@aa.T-aa@dA.T)))
        local=None
        if abs(Fw)>1.e-7*max(1.,norm) and abs(np.linalg.det(R0))<5.e-6 and ev[-1]<=1.+1.e-5:
            dg=[]
            for i,(xx,xy) in enumerate(SECOND):
                de=projection@delta[i]/length;dP=-np.outer(de,e)-np.outer(e,de)
                H=(X+w*displacement)[[xx,xy]]
                dM=L@(H@projection+B@dP)
                gh=ref[[xx,xy]]@ref[1:3].T
                row=L@(gh+gh.T)@L.T-dM@aa.T-aa@dM.T
                dg.append(-np.sum(C*row)/Fw)
            local=np.asarray(dg)
        target=np.sqrt(max(0.,1.-ev[0]))*axes[:,0]
        best=None
        for sign in (1.,-1.):
            grad=(np.linalg.solve(L,sign*target)-B@e)/length
            diff=np.linalg.norm(L@(grad-(local if local is not None else np.zeros(2))))
            val=(diff,grad)
            if best is None or diff<best[0]:best=val
        grad=best[1]
        root_err=best[0]*length if local is not None else None
        if local is not None and root_err<.22:
            grad=local
        b=np.r_[w,L@grad]
        grade=lower+.12*abs(w-priority)+.17*min(3.,root_err if root_err is not None else lower)
        opts.append((grade,b,lower,root_err))
    if not opts:return None
    grade,b,lower,root_err=min(opts,key=lambda x:x[0])
    return A,b,lower,root_err


def mixture_seeds(family,c,records):
    first=next((i for i in range(len(family.sources)) if np.array_equal(c,family.inherited(i))),None)
    if first is None or len(family.sources)!=2:return [],[]
    other=1-first;difference=family.inherited(other)-c
    results=[];stats=[]
    for priority in (.22,.7):
        M=np.eye(30)*1.e-4;rhs=np.zeros(30)
        values=[];consistency=[]
        for y,J,ref,g,pair in records:
            new=y+J@difference
            mix=J[:,:,:,other*30:(other+1)*30]-J[:,:,:,first*30:(first+1)*30]
            # Retain several distinct material sites per actual phase. The entire
            # measured grids and every old partner return in the physical decision.
            which=np.unique(np.r_[np.linspace(0,len(y)-1,min(28,len(y)),dtype=int),
                                   np.asarray(pair,dtype=int).ravel()[:26]])
            for i in which:
                z=point(y[i],new[i],ref[i],g[i],mix[i],priority)
                if z is None:continue
                A,b,defect,cons=z
                row=np.array([1.,.12,.12])
                if np.max(abs(b[1:]))>8.:row[1:]*=8./np.max(abs(b[1:]))
                row*=1./np.sqrt(len(which)*(1.+defect))
                design=row[:,None]*A
                M+=design.T@design;rhs+=design.T@(b*row);values.append(defect)
                if cons is not None:consistency.append(cons)
        if not values:continue
        x=np.linalg.solve(M,rhs)
        if not np.isfinite(x).all():continue
        x/=max(1.,np.max(abs(x))/2.)
        move=np.zeros_like(c);co=move[:family.cut].reshape(family.count,30)
        co[first]-=x;co[other]+=x
        results.append(('coupled_quartic_integrable_material_weight_'+str(priority),move))
        stats.append(dict(preference=priority,finite_sites=len(values),least_attainable_spectral_errors=np.quantile(values,[0,.5,1.]),
             simple_root_slope_discrepancies=np.quantile(consistency,[0,.5,1.]) if consistency else None,
             coefficients=x,complete_material_bound=False))
    return results,stats
