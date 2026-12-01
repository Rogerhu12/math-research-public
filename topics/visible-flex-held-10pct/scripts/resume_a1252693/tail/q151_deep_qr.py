"""Orthogonal elimination of the complete original finite-tail shooting Jacobian."""
import numpy as np
from scipy.linalg import solve_triangular


def solve_graph(batch,J,ev,*,tangent=False,save_full_tangent=False):
    n,m=batch.n,batch.m;k=2*m;ratio=batch.scale[1:]/batch.scale[:-1];q=np.empty((n+1,k,m));u=np.empty((n,m,m));g=batch.g
    q[-1]=np.linalg.qr(np.vstack([np.eye(m),np.diag(g)]),mode='reduced')[0]
    for i in range(n-1,-1,-1):q[i],u[i]=np.linalg.qr(ratio[i]*(J[i]@q[i+1]),mode='reduced')
    if tangent:
        # All interior and far tangent RHS vanish. Verify the 24/32 full
        # directions for every stage as they are recovered, without retaining
        # several additional deep-domain arrays of long double work vectors.
        coord=np.linalg.solve(q[0,:m],np.eye(m));y=q[0]@coord;G=y[m:].copy();largest=float(np.max(abs(y)));error=float(np.max(abs(y[:m]-np.eye(m))));normA=1.
        all_rows=np.empty((n+1,k,m)) if save_full_tangent else None
        if all_rows is not None:all_rows[0]=y
        for i in range(n):
            coord=solve_triangular(u[i],coord,check_finite=False);next_y=q[i+1]@coord
            residual=y.astype(np.longdouble)-np.longdouble(ratio[i])*(J[i].astype(np.longdouble)@next_y.astype(np.longdouble));error=max(error,float(np.max(abs(residual))));largest=max(largest,float(np.max(abs(next_y))));normA=max(normA,1+abs(ratio[i])*float(np.max(np.sum(abs(J[i]),axis=1))))
            if all_rows is not None:all_rows[i+1]=next_y*(batch.scale[i+1]/batch.scale[0])
            y=next_y
        error=max(error,float(np.max(abs(y[m:]-g[:,None]*y[:m]))));normA=max(normA,1+float(np.max(abs(g))));bw=error/(normA*largest+1);assert bw<1e-11 and np.isfinite(G).all()
        if all_rows is not None:
            assert np.isfinite(all_rows).all();np.savez_compressed(batch.out/'node-tangents.npz',state_tangent=all_rows,input_fingerprint=ev['input_fingerprint'],computational_radius=batch.zero,columns='cut_height_divided_by_working_radius_fourth_power')
        return G,bw
    count=m if tangent else 1;forcing=np.zeros((n+1,k,count))
    if tangent:forcing[-1,:m]=np.eye(m)
    else:
        forcing[:-1,:,0]=ev['r']/batch.scale[:-1,None];forcing[-1,:m,0]=ev['cut']/batch.scale[0];forcing[-1,m:,0]=-ev['end']/batch.scale[-1]
    def apply(target):
        part=np.zeros((n+1,k,count));source=np.zeros((n,m,count));part[-1,m:]=target[-1,m:];part[-1]-=q[-1]@(q[-1].T@part[-1]);zero_interior=not np.any(target[:-1]) and not np.any(target[-1,m:])
        if not zero_interior:
            for i in range(n-1,-1,-1):
                tmp=target[i]+ratio[i]*(J[i]@part[i+1]);source[i]=q[i].T@tmp;part[i]=tmp-q[i]@source[i]
        coords=np.linalg.solve(q[0,:m],target[-1,:m]-part[0,:m]);part[0]+=q[0]@coords
        for i in range(n):
            coords=solve_triangular(u[i],coords-source[i],check_finite=False);part[i+1]+=q[i+1]@coords
        return part
    def residual(z):
        d=np.empty(forcing.shape,dtype=np.longdouble)
        for i in range(n):d[i]=forcing[i].astype(np.longdouble)-z[i].astype(np.longdouble)+np.longdouble(ratio[i])*(J[i].astype(np.longdouble)@z[i+1].astype(np.longdouble))
        d[-1,:m]=forcing[-1,:m]-z[0,:m];d[-1,m:]=forcing[-1,m:]-z[-1,m:]+g[:,None]*z[-1,:m];return d
    x=apply(forcing);err=residual(x)
    for _ in range(2):
        trial=x+apply(np.asarray(err,float));e=residual(trial)
        if np.max(abs(e))>=np.max(abs(err)):break
        x,err=trial,e
    matrix_norm=max(1+float(np.max(np.abs(g))),max(1+float(np.max(np.sum(abs(a),axis=1)))*abs(b) for a,b in zip(J,ratio)));bw=float(np.max(abs(err)))/(matrix_norm*float(np.max(abs(x)))+float(np.max(abs(forcing))));assert bw<1e-11 and np.isfinite(x).all()
    return x[:,:,0]*batch.scale[:,None],bw
