"""Whole physical support planes on a saved cubic endpoint and rigid fits of unpaired source points."""
from itertools import combinations
from fractions import Fraction
import time
import numpy as np
from scipy.optimize import linprog
from r938_outward_binary_intervals_for_the_actual_registered_strip import Box,up,down,total
from r938_outward_endpoint_images_and_moving_material_chords_of_the_complete_helical_time_field import (
    packed,material_label,cylindrical,unit_directions,dot,R)


def plan_directions():
    # Every selected integer triple is 16 times an original retained raw direction.
    full,_,cosine=unit_directions(16)
    ids=np.arange(len(full)).reshape(3,16,16)
    ids=ids[:,1::2,1::2].ravel()
    one=np.rint(16*full[ids]).astype(int)
    return np.concatenate((one,-one)),ids,cosine


def whole_supports(model,coefficients,sample,receipt,budget,seconds):
    normals,ids,cosine=plan_directions()
    centers=np.asarray(receipt['slab_centers'])[ids]*16
    width=Fraction(receipt['target'])
    exact=Box(down(float(width)),up(float(width)))
    norm_hi=up(np.sqrt((normals*normals).sum(axis=1)))
    inherited=(Box(np.r_[centers,-centers])+exact*Box(norm_hi)*float(cosine)/2).hi
    # Centers and inward arithmetic in the old test prove these absolute upper
    # supports on every already-contained material cell, even if their names were coalesced.
    desired=np.maximum(inherited,(sample@normals.T).max(axis=0)+.013*norm_hi)
    pending=[list(x) for x in receipt['frontier']]
    if len(pending)!=receipt['pending']:raise ValueError('terminal covering frontier mismatch')
    upper=None;complete_rounds=visited=0
    fixed=inherited.copy();pos=np.maximum(normals,0);neg=np.minimum(normals,0)
    start=time.monotonic()
    while pending and visited<budget and time.monotonic()-start<seconds:
        next_cells=[];round_upper=fixed.copy()
        next_fixed=fixed.copy();processed=0
        for offset in range(0,len(pending),96):
            if visited>=budget or time.monotonic()-start>=seconds:break
            group=pending[offset:offset+min(96,budget-visited)]
            box=np.array(group)
            material=cylindrical(Box(box[:,0],box[:,1]),Box(box[:,2],box[:,3]))
            _,end,B=model.values(material)
            X=packed([a+dot(B,coefficients[:,j]) for j,a in enumerate(end)])
            scale=up(16*np.max(np.maximum(abs(X.lo),abs(X.hi)),axis=1))
            pad=up(256*np.finfo(float).eps*scale+1.e-279)
            bound=up(X.hi@pos.T+X.lo@neg.T+pad[:,None])
            round_upper=np.maximum(round_upper,bound.max(axis=0))
            ok=np.all(bound<=desired,axis=1)
            if ok.any():next_fixed=np.maximum(next_fixed,bound[ok].max(axis=0))
            for keep,(l,r,a,b,d) in zip(ok,group,strict=True):
                if keep:continue
                if r-l>=R*(b-a):
                    m=(l+r)/2
                    ch=[(l,m,a,b,d+1),(m,r,a,b,d+1)] if l<m<r else [(l,r,a,b,d)]
                else:
                    m=(a+b)/2
                    ch=[(l,r,a,m,d+1),(l,r,m,b,d+1)] if a<m<b else [(l,r,a,b,d)]
                next_cells.extend(ch)
            visited+=len(group);processed+=len(group)
        if processed!=len(pending):
            # Keep the true complete previous-round bound. Also save all unfinished
            # or newly split cells and the support of the removed region.
            pending=next_cells+pending[processed:];fixed=next_fixed
            break
        upper=round_upper if upper is None else np.minimum(upper,round_upper)
        fixed=next_fixed;pending=next_cells;complete_rounds+=1
    if not pending:upper=fixed if upper is None else np.minimum(upper,fixed)
    return dict(normals=normals.tolist(),support_upper=None if upper is None else upper.tolist(),
                desired=desired.tolist(),established_on_removed=fixed.tolist(),frontier=pending,
                inherited_contained=receipt['contained'],inherited_pending=receipt['pending'],
                rounds=complete_rounds,visited=visited,pending=len(pending))


def balance(normals):
    # Integral 3 by k minors identify an exact positive dependence (k<=4).
    n=np.asarray(normals,dtype=np.int64);k=len(n)
    if k==2:
        if np.all(n[0]==-n[1]):return [1,1]
        return None
    if k==3:
        w=None
        for i,j in combinations(range(3),2):
            v=np.cross(n[:,i],n[:,j])
            if np.any(v):w=v;break
        if w is None:return None
    elif k==4:
        w=np.array([(-1)**i*np.dot(np.cross(*np.delete(n,i,axis=0)[:2]),np.delete(n,i,axis=0)[2])
                    for i in range(4)],dtype=np.int64)
    else:return None
    if np.all(w<0):w=-w
    return w.tolist() if np.all(w>0) and np.all(w@n==0) else None


def rotor(q):
    a,b,c,d=q
    return [[a*a+b*b-c*c-d*d,2*(b*c-a*d),2*(b*d+a*c)],
            [2*(b*c+a*d),a*a-b*b+c*c-d*d,2*(c*d-a*b)],
            [2*(b*d-a*c),2*(c*d+a*b),a*a-b*b-c*c+d*d]]


def plane_cell(point,site,normal,upper,parity,pivot,lo,hi,threshold):
    others=[i for i in range(4) if i!=pivot]
    q=np.ones(4);q[others]=(lo+hi)/2
    Q=np.asarray(rotor(q))/(q@q);Q[:,0]*=parity
    midpoint=(point.lo+point.hi)/2
    best=np.argmax(midpoint@Q.T@normal.T,axis=0)
    scores=np.sum((midpoint[best]@Q.T)*normal,axis=1)-upper
    lp=linprog([0.,0.,0.,1.],A_ub=np.column_stack((normal,-np.ones(len(normal)))),b_ub=-scores,
               bounds=[(None,None)]*4,method='highs')
    if not lp.success:return None
    active=np.flatnonzero(-lp.ineqlin.marginals>1.e-8)
    for k in range(min(4,len(active)),1,-1):
        for choice in combinations(active,k):
            j=np.array(choice,dtype=int)
            weights=balance(normal[j])
            if weights is None:continue
            # Evaluate the numerator as an exact quadratic about the chart midpoint.
            # Off-diagonal polarization and linear terms use the same center even
            # when a coefficient was enclosed, without subtracting endpoint images.
            C=[]
            for h in range(3):
                C.append([sum(int(w)*int(normal[i,h])*point[best[i],a]*(parity if a==0 else 1)
                              for i,w in zip(j,weights,strict=True)) for a in range(3)])
            target=sum(int(w)*(Box(upper[i])+Box(threshold)*up(np.sqrt(sum(int(z)**2 for z in normal[i]))))
                       for i,w in zip(j,weights,strict=True))
            def form(z):
                m=rotor(z)
                return sum(C[h][a]*m[h][a] for h in range(3) for a in range(3))-target*sum(v*v for v in z)
            eye=np.eye(4);diag=[form(v) for v in eye]
            H=[[None]*4 for i in range(4)]
            for i in range(4):
                H[i][i]=diag[i]
                for a in range(i):
                    H[i][a]=H[a][i]=(form(eye[i]+eye[a])-diag[i]-diag[a])/2
            radii=np.zeros(4);radii[others]=(hi-lo)/2
            loss=Box(0.)
            for i in others:
                derivative=sum(H[i][a]*q[a] for a in range(4))
                loss+=2*derivative.abs()*radii[i]
                for a in others:loss+=H[i][a].abs()*radii[i]*radii[a]
            lower=float((form(q)-loss).lo)
            if lower>0.:
                return dict(face=j.tolist(),labels=[site[best[i]] for i in j],weights=weights,
                            chart=pivot,parity=parity,lo=lo.tolist(),hi=hi.tolist(),numerator_lower=lower)
    return None


def rigid_cells(model,labels,support,threshold,budget,seconds):
    if support['support_upper'] is None:
        return dict(complete=False,reason='no complete terminal support round',lower='0')
    normals=np.array(support['normals'],dtype=int);upper=np.array(support['support_upper'])
    points=[packed(model.values(material_label(l))[0]) for l in labels]
    point=Box(np.array([v.lo for v in points]),np.array([v.hi for v in points]))
    sites=[list(l) for l in labels]
    pending=[(hand,k,np.full(3,-1.),np.ones(3),0) for hand in (-1,1) for k in range(4)]
    from collections import deque
    todo=deque(pending);kept=[];unresolved=[];visited=0;start=time.monotonic()
    while todo and visited<budget and time.monotonic()-start<seconds:
        hand,k,lo,hi,level=todo.popleft();visited+=1
        cert=plane_cell(point,sites,normals,upper,hand,k,lo,hi,threshold)
        if cert is not None:
            kept.append(cert);continue
        a=int(np.argmax(hi-lo));m=(lo[a]+hi[a])/2
        if not lo[a]<m<hi[a] or level>=35:
            unresolved.append((hand,k,lo,hi,level));continue
        h=hi.copy();h[a]=m;l=lo.copy();l[a]=m
        todo.extend(((hand,k,lo,h,level+1),(hand,k,l,hi,level+1)))
    unvisited=unresolved+list(todo)
    return dict(complete=not unvisited,threshold=str(Fraction(threshold)),lower='0' if unvisited else str(Fraction(threshold)),
                visited=visited,positive=kept,frontier=[(h,k,a.tolist(),b.tolist(),l) for h,k,a,b,l in unvisited])
