"""Polar tangent-plane and bounded principal-curvature corrections on the actual joined position."""
import numpy as np


def physical_frames(models, observations, q, blend, tau, limit):
    cuts=[]
    counter=0
    for row in observations:
        net,e,h=row['grid'],row['edge'],float(row['fraction'])
        block=models[net][1][e];block.q=q;block.coefficients=blend[e:e+2]
        Y,_=block.evaluate(h,None,None)
        B=block.basis.full;difference=block.fields(h)[4]
        points=[row['gram_peak'][0],row['minimum'][0],row['curvature'][1],*row['balls'][1:3]]
        ids=list(dict.fromkeys(block.index[tuple(p)] for p in points))[:limit]
        for i in ids:
            T=Y[i,1:3];H=Y[i,3:];U=block.mesh.W[i];Z=U@T
            l,s,rt=np.linalg.svd(Z,full_matrices=False)
            # The polar factor is the nearest orthonormal pair in this actual
            # whitened frame. Freeze that target during a single local proposal.
            pole=l@rt
            A=U@B[i,1:3];d=U@difference[i,1:3]
            for ax in range(2):
                for k,direction in enumerate(np.eye(3)):
                    J=np.r_[np.outer(A[ax],direction).ravel(),d[ax,k]]
                    for sg in (-1.,1.):
                        cuts.append((6,sg*(Z[ax,k]-pole[ax,k]),e,sg*J,h))
            G=T@T.T;normal=np.cross(T[0],T[1]);normal/=np.linalg.norm(normal)
            V=np.linalg.inv(np.linalg.cholesky(G))
            II=(H@normal)[[0,1,1,2]].reshape(2,2)
            kval,uv=np.linalg.eigh(V@II@V.T)
            gamma=H@np.linalg.solve(G,T).T
            fixed=B[i,3:]-gamma@B[i,1:3]
            mix=difference[i,3:]-gamma@difference[i,1:3]
            for j,k in enumerate(kval):
                v=V.T@uv[:,j];w=np.array([v[0]**2,2*v[0]*v[1],v[1]**2])
                J=np.outer(w@fixed,normal)-2*k*np.outer(v@B[i,1:3],v@T)
                jb=(w@mix)@normal-2*k*(v@difference[i,1:3])@(v@T)
                derivative=tau*np.r_[J.ravel(),jb]
                target=np.clip(tau*k,-.93,.93)
                for sg in (-1.,1.):
                    cuts.append((7,float(sg*(tau*k-target)),e,sg*derivative,h))
            counter+=1
    return cuts,dict(real_material_frames=counter,polar_and_principal_rows=len(cuts))
