"""Compare exact relative tensor inequalities in every tangent direction on a finite point/time grid."""
import numpy as np
from scipy.optimize import linprog


def direction_envelopes(raw,angle):
    shape=raw.shape[2:]
    n=len(angle)
    hi=np.full((n,*shape),-np.inf);lo=np.full_like(hi,np.inf)
    ca=np.cos(2*angle)[:,None,None];sa=np.sin(2*angle)[:,None,None]
    for m,d,c in raw:
        values=m[None]+ca*d[None]+sa*c[None]
        np.maximum(hi,values,out=hi);np.minimum(lo,values,out=lo)
    return hi.reshape(n,-1),lo.reshape(n,-1)


def cover(raw,ang,W):
    # Eta is 10^6 (q-1)/2 for the exact ratio q=(1+eps)/(1-eps).
    # The seven small roundoff guards serve numerical comparisons on these data.
    mu=1.e-6
    hi,lo=direction_envelopes(raw,ang);n=len(ang)
    A=np.column_stack((np.ones(n),np.cos(2*ang),np.sin(2*ang)))
    center=np.linalg.pinv(A)@(.5*(hi+lo))
    fit=A@center
    sec=1./np.cos(np.pi/n)
    maxabs=sec*np.maximum(abs(hi).max(0),abs(lo).max(0))
    cmin=np.minimum(1.,1.-2*mu*maxabs);cmax=np.maximum(1.,1.+2*mu*maxabs)
    assert cmin.min()>.98
    upper=np.maximum((hi-fit).max(0),(fit-lo).max(0))*sec/cmin
    lower=(.5*(hi-lo)/(1+mu*lo)).max(0)
    ids=np.flatnonzero(upper>=lower.max()-.03)
    winners=np.full(len(lower),-1,np.int32)
    coeffs=W[:,n:]
    for start in range(0,len(ids),64):
        visit=ids[start:start+64]
        num=W@np.vstack((hi[:,visit],-lo[:,visit]))
        den=1.+2*mu*(coeffs@lo[:,visit])
        score=num/den
        idx=score.argmax(0)
        winners[visit]=idx
        lower[visit]=score[idx,np.arange(len(visit))]
        upper[visit]=np.minimum(upper[visit],lower[visit]*sec*cmax[visit]/cmin[visit]+1.e-7)
    # Four independent contacts also determine the comparison tensor itself.
    chosen=ids[winners[ids]>=n]
    if len(chosen):
        byrow=np.array([W.indices[W.indptr[k]:W.indptr[k+1]] for k in winners[chosen]])
        sign=np.where(byrow<n,1.,-1.)
        val=np.where(byrow<n,hi[byrow%n,chosen[:,None]],lo[byrow%n,chosen[:,None]])
        coeff=np.where(byrow<n,1.,1.+2*mu*val)
        row=sign[:,:,None]*A[byrow%n]
        rhs=sign*val-coeff*lower[chosen,None]
        # Every geometric support here uses four distinct circle directions.
        normal=np.swapaxes(row,1,2)
        hs=np.linalg.solve(normal@row,(normal@rhs[:,:,None]))[:,:,0].T
        for i in range(0,len(chosen),192):
            vec=chosen[i:i+192]
            g=raw.reshape(raw.shape[0],3,-1)[:,:,vec]
            h=hs[:,i:i+len(vec)]
            eta=lower[vec];dd=1+2*mu*eta
            ur=(g[:,0]-h[0])+np.hypot(g[:,1]-h[1],g[:,2]-h[2])-eta
            lr=(h[0]-dd*g[:,0])+np.hypot(h[1]-dd*g[:,1],h[2]-dd*g[:,2])-eta
            upper[vec]=np.minimum(upper[vec],eta+np.maximum(0.,np.maximum(ur.max(0),lr.max(0)/cmin[vec]))+1.e-7)
    assert np.max(lower-upper)<2.e-6
    return hi,lo,A,lower,upper


def single(raw,angle,A,hi,lo,tolerance):
    mu=1.e-6
    m,d,c=raw.T
    args=list(np.vstack((A,-A)));shifts=list(np.r_[hi,-lo])
    coef=list(np.r_[np.ones(len(A)),1+2*mu*lo])
    cmin=min(1.,float(np.min(1+2*mu*(m-np.hypot(d,c)))))
    seen=set();witness=[]
    for it in range(60):
        matrix=np.column_stack((np.asarray(args),np.asarray(coef)))
        sol=linprog([0.,0.,0.,1.],A_ub=-matrix,b_ub=-np.asarray(shifts),
                    bounds=[(None,None)]*3+[(0,None)],method='highs',
                    options={'dual_feasibility_tolerance':1.e-9,'primal_feasibility_tolerance':1.e-9})
        if not sol.success:
            # Nearly repeated contact directions can defeat the simplex
            # feasibility test. Solve the same four-variable LP by interior point.
            sol=linprog([0.,0.,0.,1.],A_ub=-matrix,b_ub=-np.asarray(shifts),
                        bounds=[(None,None)]*3+[(0,None)],method='highs-ipm',
                        options={'presolve':False,'primal_feasibility_tolerance':2.e-7,
                                 'dual_feasibility_tolerance':2.e-7})
        assert sol.success,sol.message
        h0,h1,h2,eta=sol.x
        scale=1+2*mu*eta
        ax=d-h1;ay=c-h2;bx=h1-scale*d;by=h2-scale*c
        f=m-h0+np.hypot(ax,ay)-eta
        g=h0-scale*m+np.hypot(bx,by)-eta
        ub=eta+max(0.,float(f.max()),float(g.max()/cmin))
        if ub-eta<tolerance:break
        n_added=0
        for sign,score,dx,dy in ((1,f,ax,ay),(-1,g,bx,by)):
            for j in np.argsort(-score)[:4]:
                if score[j]<.05*tolerance:continue
                t=np.arctan2(dy[j],dx[j]);key=(int(j),sign,round(t,11))
                if key in seen:continue
                seen.add(key)
                x=np.cos(t);y=np.sin(t);v=m[j]+x*d[j]+y*c[j]
                args.append([sign,sign*x,sign*y]);shifts.append(sign*v)
                coef.append(1 if sign>0 else 1.+2*mu*v)
                n_added+=1
        if n_added==0:break
    multipliers=-sol.ineqlin.marginals
    for i in np.flatnonzero(multipliers>1.e-7):
        a=np.asarray(args[i]);sgn=int(a[0]);u,v=sgn*a[1:]
        values=m+u*d+v*c;j=np.argmax(sgn*values)
        witness.append([sgn,int(j),float(.5*np.arctan2(v,u)),float(multipliers[i])])
    return float(eta),float(ub),witness


def all_tangent_price(raw,angles,W,tol=.003):
    hi,lo,A,lower,upper=cover(raw,angles,W)
    flattened=raw.reshape(raw.shape[0],3,-1)
    best=float(lower.max());point=int(lower.argmax());witness=[];count=0;biggest=0.
    for j in np.argsort(-upper):
        if upper[j]<best+.0001 and (witness or j!=point):break
        low,up,w=single(flattened[:,:,j],angles,A,hi[:,j],lo[:,j],tol)
        count+=1;biggest=max(biggest,up-low);upper[j]=min(upper[j],up+1.e-7)
        if low>best-1.e-7:
            if low>=best-1.e-7:point=int(j);witness=w
            best=max(best,low)
    if not witness:
        aa,bb,witness=single(flattened[:,:,point],angles,A,hi[:,point],lo[:,point],tol)
        best=max(aa,best);upper[point]=min(upper[point],bb+1.e-7)
    result=float(upper.max())
    ppm=lambda x: x/(1+1.e-6*x)
    return {'minimax_ppm': [ppm(best),ppm(max(best,result))],
            'solved_material_points':count,'max_local_gap_ppm':float(biggest),
            'point':[int(i) for i in np.unravel_index(point,raw.shape[2:])],
            'active_signed_rays':witness}
