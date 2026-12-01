"""Finite-step spectral supports and tangent-plane contact cones of the joined physical sphere.

At fixed local time the complete position and both short-moment tables are affine in the
shared Cartesian controls and the two joining weights. Every row returned here is expressed
at the current controls with the derivatives evaluated at a proposed finite displacement.
"""
import numpy as np
from r938_shared_rational_junction_positions_and_the_two_actual_control_time_extrema import weights
from r938_whole_cartesian_grafting_of_the_returned_shared_helical_junctions_and_cubic_endpoint import scalar_mix

def separation_observations(observations,edges,count):
    metrics=(lambda row:row['operator'],lambda row:row['curvature'][0],lambda row:row['balls'][0],lambda row:-row['minimum'][1])
    selected={}
    for grid in (0,1):
        rr=[r for r in observations if r['grid']==grid and r['edge'] in edges]
        for fn in metrics:
            for r in sorted(rr,key=fn,reverse=True)[:count]:
                selected[(grid,r['edge'],r['fraction'])]=r
        for e in edges:
            local=[r for r in rr if r['edge']==e]
            if local:
                r=max(local,key=metrics[0]);selected[(grid,e,r['fraction'])]=r
    return selected.values()

def separate(models,q,beta,dq,db,sites,current,tau,count):
    rows=[];worst=np.zeros(3);scount=[0,0]
    for r in sites:
        grid,e,h=r['grid'],r['edge'],float(r['fraction']);block=models[grid][1][e];m=block.mesh
        block.q=q;block.coefficients=beta[e:e+2]
        Y,M=block.evaluate(h,None,None);Dy=block.fields(h)[4];Dm=block.fields(h)[5]
        B=block.basis.full;d=weights(h)@dq[2*e:2*e+3].reshape(3,-1);d=d.reshape(q.shape[1:])
        b=scalar_mix(db[e],db[e+1],h);step=np.r_[d.ravel(),b]
        W=m.W;T0=W@Y[:,1:3];T=T0+W@(B[:,1:3]@d+b*Dy[:,1:3])
        up,V=np.linalg.eigh(T@T.swapaxes(1,2))
        # This affine lower support is <= the true prospective Gram in Loewner order.
        cross=T0@T.swapaxes(1,2)
        low,U=np.linalg.eigh(cross+cross.swapaxes(1,2)-T0@T0.swapaxes(1,2))
        worst[0]=max(worst[0],up[:,-1].max()-1.)
        worst[1]=max(worst[1],1.-low[:,0].min())
        for upper,idx in ((True,np.argsort(-up[:,-1])[:count]),(False,np.argsort(low[:,0])[:count])):
            for i in idx:
                v=V[i,:,-1] if upper else U[i,:,0]
                a=v@W[i];u=v@(T[i] if upper else T0[i]);sign=1. if upper else -1.
                value=up[i,-1]-1. if upper else 1.-low[i,0]
                J=np.r_[(2*sign*np.outer(a@B[i,1:3],u)).ravel(),2*sign*((a@Dy[i,1:3])@u)]
                intercept=value-J@step
                rows.append((0,float(intercept),e,J,h))
                if not upper:rows.append((3,float(intercept),e,J,h))
        il,jl=map(tuple,r['balls'][1:3]);first,last=block.index[il],block.index[jl]
        for i,j in ((first,last),(last,first)):
            if (i,j) in m.short.same or (j,i) in m.short.same:continue
            info=m.short.index.get((i,j))
            if info is None:
                difference=Y[j,0]-Y[i,0];far_B=B[j,0]-B[i,0];far_D=Dy[j,0]-Dy[i,0]
                partners=[(difference,difference,far_B,far_B,far_D,far_D)];scount[0]+=1
            else:
                k,side=info
                partners=[(z[k,0],z[k,side],K[k,0],K[k,side],Dz[k,0],Dz[k,side])
                          for z,K,Dz in zip(M,block.basis.short,Dm,strict=True)]
                scount[1]+=len(partners)
            tangents=Y[i,1:3];G=tangents@tangents.T
            guard=max(.9,float(current[2])*.997)
            for U0,F0,BU,BF,Du,Df in partners:
                den=U0@U0
                if den<=0.:continue
                coeff=np.linalg.solve(G,tangents@F0)
                nb=BF-coeff@B[i,1:3];nd=Df-coeff@Dy[i,1:3]
                residual=F0-coeff@tangents+nb@d+b*nd
                norm=np.linalg.norm(residual)
                normal=residual/norm if norm>0 else np.zeros(3)
                chord=U0+BU@d+b*Du
                # Convex sufficient inequality at this fixed guard, for both signs.
                excess=(2*tau*norm-guard*(2*(U0@chord)-den))/den
                score=guard+excess;worst[2]=max(worst[2],score)
                J=np.r_[((2*tau*np.outer(nb,normal)-2*guard*np.outer(BU,U0))/den).ravel(),
                        (2*tau*(nd@normal)-2*guard*(Du@U0))/den]
                rows.append((2,float(score-J@step),e,J,h))
    return rows,dict(finite_convex_support_values=worst.tolist(),far_pairs=scount[0],two_rule_near_rows=scount[1],
                     count=len(rows),sites=len(sites),scope='supporting cuts at these actual times and material labels')
