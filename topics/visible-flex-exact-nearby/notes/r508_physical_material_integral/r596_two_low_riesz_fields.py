"""Locate the two complete low P6 adjoints in physical time and angle."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from r508_material_scalar import Ball
from r596_p6_low_adjoint_primitives import mass_matrices
from r596_selected_meridian_adjoint import digest

def energy(x,n,h):
    # x[element, seven C0 sextic coordinates, two whole tests].
    c=[Ball(x[:,k,:]) for k in range(7)]
    u=[(c[0]+c[1])/2,(c[1]-c[0])/2]+[Ball(np.zeros_like(c[0].c)) for _ in range(5)]
    dr=(c[1]-c[0])*(c[1]-c[0])
    for k in range(2,7):
        b=c[k]/(2*k-1)
        u[k]=u[k]+b;u[k-2]=u[k-2]-b
        dr=dr+4*c[k]*c[k]/(2*k-1)
    m=.5 if n else 1.
    value=sum([a*a/(2*k+1) for k,a in enumerate(u)],Ball(0.))*h*m
    return dr/h*m,value*(n*n),value

def run(root):
    p=next(root.rglob('p6-low-adjoints.npz'))
    if digest(p)!='dcc527d96a11ea84f5b54cb1b0874cc4700d171567fd81587d2ce0728ff818b1':
        raise ValueError('different signed full-wave material adjoints')
    with np.load(p) as data:
        nodes=data['nodes'];loads=data['p6'];rad=data['radii']
    n=len(nodes)-1
    if n!=4119 or loads.shape!=(4119,7,47,2):raise ValueError('invalid meridian data')
    h=np.diff(nodes);hh=(Ball(nodes[1:,None])-Ball(nodes[:-1,None]))
    idx=np.column_stack([6*np.arange(n),6*np.arange(1,n+1),*(6*np.arange(n)+k for k in range(1,6))])
    rows=np.broadcast_to(idx[:,:,None],(n,7,7)).reshape(-1)
    cols=np.broadcast_to(idx[:,None,:],(n,7,7)).reshape(-1)
    M,D=mass_matrices()
    trial=np.empty_like(loads)
    upper=np.empty((n,47,3,2));lower=np.empty_like(upper);err=np.empty((47,2))
    for j in range(47):
        mass=.5 if j else 1.
        om=1+9*j*j
        a=mass*om*h[:,None,None]/2*M;b=2*mass/h[:,None,None]*D
        G=coo_matrix(((a+b).reshape(-1),(rows,cols)),shape=(6*n+1,6*n+1)).tocsc()
        mag=coo_matrix(((abs(a)+abs(b)).reshape(-1),(rows,cols)),shape=G.shape).tocsr()
        f=np.zeros((6*n+1,2));e=np.zeros_like(f)
        np.add.at(f,idx,loads[:,:,j,:])
        np.add.at(e,idx,rad[:,:,j,:]+4e-16*abs(loads[:,:,j,:]))
        x=splu(G).solve(f);trial[:,:,j,:]=x[idx]
        defect=abs(f-G@x)+e+8e-14*(mag@abs(x)+abs(f))
        trace=defect[::6].sum(axis=0)/np.sqrt(mass*np.sqrt(om)*np.tanh(np.sqrt(om)*(nodes[-1]-nodes[0])))
        interior=sum(np.sum(defect[k::6]**2*(h[:,None]*(2*k+1)/(4*mass)),axis=0) for k in range(1,6))
        err[j]=(trace+np.sqrt(interior))*(1+1e-10)
        for k,z in enumerate(energy(x[idx],3*j,hh)):
            lo,hi=z.hull()
            lower[:,j,k]=np.maximum(0,lo)*(1-1e-12)
            upper[:,j,k]=np.maximum(0,hi)*(1+1e-12)+1e-155
    def norms(lo,hi,er):
        return [np.maximum(0,np.sqrt(np.maximum(lo,0))*(1-1e-10)-er).tolist(),
                ((np.sqrt(hi)*(1+1e-10)+er)*(1+1e-12)).tolist()]
    eall=np.sqrt(np.sum(err**2,axis=0))*(1+1e-10)
    byorderlo=lower.sum(axis=(0,2));byorderhi=upper.sum(axis=(0,2));bytime=upper.sum(axis=(1,2))
    total=norms(byorderlo.sum(axis=0),byorderhi.sum(axis=0),eall)
    summary=[]
    for i in range(2):
        top=np.argsort(-byorderhi[:,i])[:8]
        cell=np.argmax(bytime[:,i])
        items=[]
        for j in top:
            items.append([int(j),*norms(byorderlo[j,i],byorderhi[j,i],err[j,i])])
        # Choose the shortest span of consecutive original panels carrying 90% of
        # the nominal energy; independently price the true complement by its norm.
        cum=np.r_[0.,np.cumsum(bytime[:,i])]
        best=(np.inf,0,n)
        for l in range(n):
            r=int(np.searchsorted(cum,cum[l]+.9*cum[-1]))
            if r>n:break
            best=min(best,(nodes[r]-nodes[l],l,r))
        _,l,r=best
        outside=np.sum(bytime[:l,i])+np.sum(bytime[r:,i])
        summary.append(dict(modes=items,peakCell=int(cell),peakTime=nodes[cell:cell+2].tolist(),
                            span=nodes[[l,r]].tolist(),outside=norms(0.,outside,eall[i])[1]))
    dst=root/'full-adjoint-riesz-fields.npz'
    np.savez_compressed(dst,nodes=nodes,field=trial,lower=lower,upper=upper,dualError=err)
    print('LOCATED_COMPLETE_LOW_ADJOINTS',json.dumps(dict(total=total,tests=summary,
          error=eall.tolist(),sha=digest(dst))))
if __name__=='__main__':run(Path(sys.argv[1]))
