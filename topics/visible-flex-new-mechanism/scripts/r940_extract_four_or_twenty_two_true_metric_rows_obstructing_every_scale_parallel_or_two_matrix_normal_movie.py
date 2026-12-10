"""Find sparse dual witnesses for all physical parallel and affine-Gauss increments of one returned torus."""
import hashlib,json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from flint import arb,arb_mat,ctx
from actual_offset_elimination import Source
from joint_period_physical_torus_step import unique_rows,points,report

RESULT='four_and_twenty_two_actual_material_rows_of_the_retained_parallel_torus_with_parameter_independent_metric_obstructions.json'
PARAM='protected_physical_rows_and_fixed_material_directions_of_the_scalar_and_full_matrix_normal_family.npz'


def columns(x,y,kind):
    if kind==3:return np.column_stack(((x*x).sum(1),2*(x*y).sum(1),(y*y).sum(1)))
    z=x if kind==6 else np.column_stack((x,y));n=z.shape[1]
    return np.column_stack([(1 if i==j else 2)*z[:,i]*z[:,j] for i in range(n) for j in range(i,n)])


def exact_float(x):
    n,d=float(x).as_integer_ratio();return arb(n)/d


def interval(v,w):
    x=exact_float(v);return x+arb(0,w*(1+abs(x)))


def witness(A,t,q,vec,indices,m):
    ids=[int(x) for x in indices];p=q[ids];v=vec[ids];_,T,_,N=A.frame(t,p);H=A.ref.at(p)
    result=[]
    for err in ('0','1e-10','1e-8','1e-7','1e-6','1e-5','1e-4','1e-3'):
        ww=arb(err);rows=[];gg=[]
        for k,V in enumerate(v):
            V=list(map(exact_float,V))
            def contract(P):
                return [sum((V[i]*interval(P[i,j],ww) for i in range(2)),arb(0)) for j in range(3)]
            x=contract(T[k]);y=[z*exact_float(A.r) for z in contract(N[k])]
            g=sum((V[i]*V[j]*interval(H[k,i,j],ww) for i in range(2) for j in range(2)),arb(0));gg.append(g)
            if m==3:
                a=[sum(z*z for z in x),2*sum(a*b for a,b in zip(x,y)),sum(z*z for z in y)]
            else:
                z=x+y;a=[(1 if i==j else 2)*z[i]*z[j] for i in range(6) for j in range(i,6)]
            rows.append(a)
        if any(not x>0 for x in gg):break
        adj=[(-1)**i*arb_mat(rows[:i]+rows[i+1:]).det() for i in range(len(rows))]
        d=sum((abs(x)*y for x,y in zip(adj,gg)),arb(0));n=abs(sum((x*y for x,y in zip(adj,gg)),arb(0)))
        if not d>0 or not n>0:break
        z=(n/d).lower();result.append([err,str(z)])
        if z<=arb('0.000001'):break
    return result


def find(A,t,points0,kind):
    _,T,_,N=A.frame(t,points0);H=A.ref.at(points0);R=np.linalg.inv(np.linalg.cholesky(H))
    angles=np.arange(12)*np.pi/12
    unit=np.column_stack((np.cos(angles),np.sin(angles)))
    v=(unit@R).reshape(-1,2);q=np.repeat(points0,len(unit),axis=0)
    x=np.einsum('nki,nij->nkj',v.reshape(-1,len(unit),2),T).reshape(-1,3);y=A.r*np.einsum('nki,nij->nkj',v.reshape(-1,len(unit),2),N).reshape(-1,3)
    denom=np.einsum('nki,nij,nkj->nk',v.reshape(-1,len(unit),2),H,v.reshape(-1,len(unit),2)).ravel()
    M=columns(x,y,kind)/denom[:,None];s=np.maximum(abs(M).max(0),1e-12);M=M/s
    ids=np.arange(0,len(q),max(1,len(q)//1400));sol=None
    for rep in range(30):
        active=ids.copy();a=M[active];b=np.r_[np.ones(len(a)),-np.ones(len(a))]
        c=np.column_stack((np.vstack((a,-a)),-np.ones(2*len(a))))
        sol=linprog(np.r_[np.zeros(kind),1.],A_ub=c,b_ub=b,bounds=[(None,None)]*kind+[(0.,None)],method='highs-ds')
        if not sol.success:return dict(status=int(sol.status)),None
        residual=M@sol.x[:-1]-1.;j=np.argsort(-abs(residual))[:30]
        if abs(residual[j[0]])<=sol.fun+1e-8:break
        ids=np.unique(np.r_[ids,j])
    a=abs(sol.ineqlin.marginals);order=np.argsort(-a);sel=[]
    for j in order:
        ix=int(active[j%len(active)])
        if ix not in sel:sel.append(ix)
        if len(sel)==kind+1:break
    sel=np.array(sel,dtype=int)
    result=witness(A,t,q,v,sel,kind)
    # Reconstruct a numerical material stress for a subsequent spatially varying physical step.
    # The independent cofactor calculation above is the lower bound.
    _,_,VV=np.linalg.svd(M[sel].T,full_matrices=True);w=VV[-1]
    if w.sum()<0:w=-w
    w/=max(abs(w).sum(),1.e-30)
    modes={}
    for a,j in zip(w,sel):
        key=tuple(q[j]);tensor=np.outer(x[j],x[j])*a/denom[j]
        modes[key]=modes.get(key,np.zeros((3,3)))+tensor
    gain=2*sum((z*z).sum() for z in modes.values())
    record=dict(approximate=float(sol.fun),time=float(t),tolerance_and_binary_jet_lower_bounds=result,
                mark=q[sel].tolist(),material_direction=v[sel].tolist(),sites=len(q),signed_weights=w.tolist(),world_jet_pressure=[(list(p),S.tolist()) for p,S in modes.items()],response_if_installed=float(gain))
    return record,np.column_stack((q[sel],v[sel]))


def main(source=None):
    ctx.prec=300;A=source if source is not None else Source(Path('previous'));out=Path('world');out.mkdir(exist_ok=True)
    q=unique_rows(np.vstack((A.missed[:,1:],np.asarray(A.A.source)[:,1:],A.A.raw.qh[::5],points((35,39),.398))))
    ts=np.unique(np.r_[A.missed[:,0],.373,.671,1.,A.A.raw.ts[[140,164,194,315,328]]])
    params={};res=[];mx={3:0.,21:0.}
    for t in ts:
        for k in (3,21):
            info,pair=find(A,t,q,k);res.append([k,info])
            if pair is not None:
                params['rows_'+str(len(res))]=pair
                z=info['tolerance_and_binary_jet_lower_bounds']
                if z:mx[k]=max(mx[k],float(arb(z[0][1]).lower()))
    report(out,RESULT,dict(source=A.world,target=A.ref.sha,world_radius=A.r,max_binary_support_lower=mx,rows=res))
    np.savez_compressed(out/PARAM,world=A.world,target=A.ref.sha,times=ts,**params)
    print('sparse complete scalar and two-matrix physical world obstructions',dict(source=A.world,lower=mx,
          best=[max((v for j,v in res if j==k and v.get('tolerance_and_binary_jet_lower_bounds')),key=lambda v:float(arb(v['tolerance_and_binary_jet_lower_bounds'][0][1])),default=None) for k in (3,21)]),flush=True)


if __name__=='__main__':main()
