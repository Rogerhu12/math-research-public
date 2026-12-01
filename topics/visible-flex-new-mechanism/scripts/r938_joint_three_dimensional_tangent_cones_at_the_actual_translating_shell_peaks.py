"""Finite convex steps of a single spatial and temporal field on the translating sphere.

The ordered-ball cones use the measured tangent projection in R935, section 4.
Their slacks, and the independent shell observations after each proposed step, are
reported separately. Every time derivative in this solver is a coefficient weight
of the existing seventeen physical time fields.
"""
import numpy as np
from scipy.optimize import linprog
from r938_two_jet_neighborhood_and_full_space_corrections_on_the_retained_translating_time_field import (
    active_block, spatial_at, weights,
)

def functional(b, a):
    return np.outer(b, a).ravel()

def fit_cones(meshes, nodes, q, cell, times, tau, trust, sweep):
    block = active_block(nodes, cell, False)
    packets = []
    influence = np.zeros(q.shape[1])
    for mesh in meshes:
        for t in times:
            mesh.select(t)
            c = spatial_at(nodes, q, t)
            row, pack = mesh.sample(np.stack((c, np.zeros_like(c))), 1., tau)
            Y, normals, gram, _, eig, axes, k, pairs, P, _ = pack
            large = np.argsort(-eig[:, 1])[:5]
            small = np.argsort(eig[:, 0])[:5]
            bend = np.argsort(-abs(k).max(axis=1))[:7]
            ordered = {(int(i), int(j)) for _, i, j, _ in pairs[:8]}
            ordered |= {(j, i) for i, j in ordered}
            sites = np.unique(np.r_[large, small, bend, [i for i, _ in ordered]]).astype(int)
            basis = mesh.b[sites].copy()
            relative = np.einsum('nst,nth->nsh',mesh.op[sites,:2],basis)
            influence += np.linalg.norm(relative,axis=(0,1))
            index = {j: n for n, j in enumerate(sites)}
            packets.append((mesh, t, Y[sites], eig[sites], axes[sites], k[sites],
                basis, relative, index, large, small, bend, ordered, row))
    local = meshes[0].new_cartesian_indices
    ranked = np.argsort(-influence)
    keep = np.unique(np.r_[ranked[:14],local[np.argsort(-influence[local])[:10]],
                      np.roll(ranked[14:],-9*sweep)[:6]])
    width = len(block)*len(keep)
    def lift(b, w):
        return (w[:,None]*b).ravel()
    metric=[]; soft=[]; positive=[]; balls=[]; worst_sites=[]
    for mesh,t,Y,eig,axes,k,basis,relative,index,large,small,bend,ordered,row in packets:
        w = weights(nodes,t)[block]
        for j in np.unique(np.r_[large,small]):
            i=index[j]
            T=mesh.op[j,:2]@Y[i]
            b=np.stack([lift(x[keep],w) for x in relative[i]])
            u,s,v=np.linalg.svd(T,full_matrices=False)
            metric.append((T,b,u@v))
        for j in bend:
            i=index[j]; T=Y[i,1:3]
            coord=axes[i].T
            tang=coord@T
            B=basis[i][:,keep]
            bt=coord@B[1:3]
            tangent_change=np.stack([lift(x,w) for x in bt])
            floor=.93
            positive.append((tang,tangent_change,tang,floor))
            g=Y[i,3:]@np.linalg.solve(T@T.T,T).T
            H=Y[i,3:]-g@T
            J=B[3:]-g@B[1:3]
            def carry(z):
                return np.einsum('ai,bj,ijk->abk',coord,coord,z[[0,1,1,2]].reshape(2,2,-1))
            H=carry(H); J=carry(J)
            for axis in (0,1):
                for sign in (-1,1):
                    soft.append((tau/floor**2*(H[axis,axis]+sign*H[0,1]),
                        tau/floor**2*lift(J[axis,axis]+sign*J[0,1],w)))
        for a,b in sorted(ordered):
            i,j=index[a],index[b]
            d=Y[j,0]-Y[i,0]; d2=d@d
            if a==b or d2<=1.e-12:
                continue
            T=Y[i,1:3]
            v=np.linalg.solve(T@T.T,T@d)
            delta=basis[j,0,keep]-basis[i,0,keep]
            db=basis[i][:,keep]
            balls.append((2*tau*(d-v@T)/d2,
                2*tau*lift(delta-v@db[1:3],w)/d2,
                2*functional(lift(delta,w),d)/d2))
        if t in (.781,.799):
            for j in (large[0],small[0],bend[0]):
                i=index[j]
                worst_sites.append(dict(time=float(t),material=mesh.label(j),relative_gram=eig[i].tolist(),
                    principal_curvatures=k[i].tolist(),squared_area=float(np.linalg.det(Y[i,1:3]@Y[i,1:3].T)),
                    six_traces=Y[i].tolist(),ordered_contact=row['balls']))
    dim=3*width
    rows=[];rhs=[]
    def add(values,group,limit):
        row=np.zeros(dim+3);row[:dim]=values
        if group is not None:row[dim+group]=-1.
        rows.append(row);rhs.append(float(limit))
    def separate(x,start=False):
        Z=x[:dim].reshape(width,3);slacks=x[dim:];gap=0.
        tol=8.e-7
        for a,b in soft:
            v=a+b@Z;length=np.linalg.norm(v)
            err=length-1.-slacks[1];gap=max(gap,err)
            if length>0 and (start or err>tol):
                u=v/length;add(functional(b,u),1,1.-a@u)
        for a,b,g in balls:
            v=a+b@Z;length=np.linalg.norm(v);support=1.+g@x[:dim]
            err=length-support-slacks[2];gap=max(gap,err,.82-support)
            if length>0 and (start or err>tol):
                u=v/length;add(functional(b,u)-g,2,1.-a@u)
            if start or support<.82-tol:add(-g,None,.18)
        for a,b,Q in metric:
            V=a+b@Z
            u,s,v=np.linalg.svd(V,full_matrices=False)
            err=s[0]-1.-slacks[0];gap=max(gap,err)
            if start or err>tol:
                e,f=u[:,0],v[0];add(functional(e@b,f),0,1.-(e@a)@f)
            sym=V@Q.T;ev,vec=np.linalg.eigh((sym+sym.T)/2)
            err=1.-ev[0]-slacks[0];gap=max(gap,err)
            if start or err>tol:
                e=vec[:,0];f=e@Q;add(-functional(e@b,f),0,(e@a)@f-1.)
        for a,b,Q,rho in positive:
            sym=(a+b@Z)@Q.T;ev,vec=np.linalg.eigh((sym+sym.T)/2)
            err=rho-ev[0];gap=max(gap,err)
            if start or err>tol:
                e=vec[:,0];f=e@Q;add(-functional(e@b,f),None,(e@a)@f-rho)
        return float(gap)
    x=np.zeros(dim+3);separate(x,True)
    # The three independent slacks retain separate dimensions. Zero slack
    # gives the corresponding original finite norm inequality at its sites.
    scales=np.array([max(0.18,max(np.linalg.norm(a,ord=2)-1. for a,_,_ in metric)),
                     max(0.35,max(np.linalg.norm(a)-1. for a,_ in soft)),
                     max(0.35,max((np.linalg.norm(a)-1. for a,_,_ in balls),default=0.))])
    objective=np.r_[np.zeros(dim),np.array([1.2,1.,1.45])/scales]
    limits=[(-trust/np.sqrt(3.),trust/np.sqrt(3.))]*dim+[(0.,None)]*3
    gaps=[]
    for _ in range(10):
        lp=linprog(objective,A_ub=np.asarray(rows),b_ub=np.asarray(rhs),bounds=limits,method='highs')
        if not lp.success:raise ArithmeticError(lp.message)
        x=lp.x;gap=separate(x);gaps.append(gap)
        if gap<=8.e-7:break
    dz=np.zeros_like(q)
    for i,j in enumerate(block):dz[j,keep]=x[:dim].reshape(len(block),len(keep),3)[i]
    return dz,dict(material_times=times,temporal_rows=block,spatial_rows=keep.tolist(),peak_material_sites=worst_sites,
        metric_matrices=len(metric),frozen_principal_four_cones=len(soft),immersion_matrices=len(positive),
        two_ordered_tangent_projections=len(balls),slacks=x[dim:].tolist(),largest_cone_violations=gaps,
        finite_sampled_direction=True,continuous_certificate=False)
