"""New boundary-energy prices and exact discrete shape loads on the actual 2e7 cap.

The pure P1 energy and vertex-load algebra is retained from source a820e543771e07fd000057c8307ccec8ec9b14d2.
No position or Gauss-domain formula from that retired branch is imported.
Every mesh vertex comes from the actual 6047883f/2e7b42d1 position field.
"""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from scipy.linalg import eigh
import r940_price_the_actual_complete_angular_mean_as_a_new_rotational_initial_reference as mean

class DiskEnergy:
    """faces uses a,b,c local coordinates, boundary lists the prescribed nodes. Each column of traces is one boundary function."""
    def __init__(self,faces,boundary,traces):
        self.f=np.asarray(faces,int);self.b=np.asarray(boundary,int);self.traces=np.asarray(traces)
    def solve(self,X):
        f=self.f;nv=len(X);P=X[f[:,1:]]-X[f[:,:1]]
        g=P@P.transpose(0,2,1);gi=np.linalg.inv(g);a=.5*np.sqrt(np.linalg.det(g))
        D=np.array([[-1.,1.,0.],[-1.,0.,1.]])
        Ke=(a[:,None,None]*D.T)@gi@D
        rows=np.broadcast_to(f[:,:,None],Ke.shape);cols=np.broadcast_to(f[:,None,:],Ke.shape)
        K=coo_matrix((Ke.ravel(),(rows.ravel(),cols.ravel())),shape=(nv,nv)).tocsc()
        i=np.setdiff1d(np.arange(nv),self.b)
        W=np.empty((nv,self.traces.shape[1]));W[self.b]=self.traces
        W[i]=splu(K[i][:,i]).solve(-K[i][:,self.b]@self.traces)
        E=self.traces.T@(K[self.b]@W)
        return (E+E.T)/2,(W,gi,a,P)
    def bilinear_vertex_load(self,state,u,v):
        """Return the exact derivative of u.T E v with respect to all vertex positions."""
        W,gi,a,P=state;f=self.f
        f0=W@u;f1=W@v;d0=f0[f[:,1:]]-f0[f[:,:1]];d1=f1[f[:,1:]]-f1[f[:,:1]]
        b0=np.einsum('nij,nj->ni',gi,d0);b1=np.einsum('nij,nj->ni',gi,d1)
        c=np.sum(b0*d1,axis=1);stress=c[:,None,None]*gi-b0[:,:,None]*b1[:,None,:]-b1[:,:,None]*b0[:,None,:]
        m=a[:,None,None]*(stress@P)
        out=np.zeros((len(W),P.shape[-1]))
        np.add.at(out,f[:,0],-m.sum(axis=1));np.add.at(out,f[:,1],m[:,0]);np.add.at(out,f[:,2],m[:,1])
        return out

def mesh(actual,nr,nu,phase):
    u=2*np.pi*(np.arange(nu)+phase)/nu
    rad=1-np.arange(nr)/nr
    t=np.repeat(np.pi*rad/2,nu);ang=np.tile(u,nr)
    pole=actual.jets(np.zeros(5),np.arange(5)*2*np.pi/5)[0]
    if not np.isfinite(pole).all() or abs(pole-pole[0]).max()>2e-12:
        raise ArithmeticError("the actual pole is not a unique finite position")
    X=np.vstack((actual.jets(t,ang)[0],pole[:1]))
    flat=np.column_stack((np.repeat(rad,nu)*np.cos(ang),np.repeat(rad,nu)*np.sin(ang),np.zeros(len(t))))
    flat=np.vstack((flat,np.zeros((1,3))))
    f=[]
    for ring in range(nr-1):
        for j in range(nu):
            a=ring*nu+j;b=ring*nu+(j+1)%nu;c=a+nu;d=b+nu
            f.extend(((a,c,b),(b,c,d)))
    for j in range(nu):f.append(((nr-1)*nu+j,nr*nu,(nr-1)*nu+(j+1)%nu))
    traces=np.stack([fun(k*u)/np.sqrt(np.pi*k) for k in range(1,7) for fun in (np.cos,np.sin)],axis=1)
    return X,flat,np.asarray(f,dtype=np.int32),traces,np.r_[t,0.],np.r_[ang,0.]

def position_increment(d,t,u,c):
    answer=np.zeros((len(t),3))
    for start in range(0,len(t),192):
        sl=slice(start,start+192);B=d.basis(t[sl],u[sl])[0]
        for a in range(3):
            ids=np.flatnonzero(d.axes==a);answer[sl,a]=B[:,ids]@c[ids]
    return answer

def project_loads(d,t,u,loads):
    J=np.zeros((len(loads),len(d.axes)))
    for start in range(0,len(t),192):
        sl=slice(start,start+192);B=d.basis(t[sl],u[sl])[0]
        for a in range(3):
            ids=np.flatnonzero(d.axes==a);J[:,ids]+=loads[:,sl,a]@B[:,ids]
    return J

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    began=time.monotonic();seed,plain,m,layers,identity=mean.restore(cfg,root)
    actual=mean.material.parent.World(seed,plain.d,plain.z)
    d=mean.material.parent.Directions(seed.b,cfg["energy_gradient_basis"][0],cfg["energy_gradient_basis"][1],5)
    prices=[];gradient_record=None
    for index,(nr,nu,phase) in enumerate(cfg["energy_shapes"]):
        X,flat,faces,traces,t,u=mesh(actual,int(nr),int(nu),phase)
        operator=DiskEnergy(faces,np.arange(int(nu)),traces)
        reference,_=operator.solve(flat);E,state=operator.solve(X)
        val,V=eigh(E,reference);raw=np.linalg.eigvalsh(E)
        if val.min()<=0:raise ArithmeticError("nonpositive actual discrete energy")
        log=np.log(val)
        price={"rings":nr,"angles":nu,"phase":phase,"vertices":len(X),"faces":len(faces),
               "energy_spectrum_relative_to_flat_same_mesh":[float(val[0]),float(val[-1])],
               "normalized_energy_spectrum_relative_to_continuum_identity":[float(raw[0]),float(raw[-1])],
               "flat_discretization_error":float(np.linalg.norm(reference-np.eye(12),2)),
               "max_abs_log":float(abs(log).max()),
               "nominal_discrete_metric_distortion":float((abs(val*val-1)/(val*val+1)).max()),
               "scope":"P1 energy on the actual-vertex triangulation; neither a certified smooth-metric energy bound nor a smooth cap"}
        if index==cfg["energy_gradient_grid"]:
            loads=np.stack([operator.bilinear_vertex_load(state,V[:,k],V[:,k])/val[k] for k in range(12)])
            J=project_loads(d,t,u,loads)
            direction=np.cos(.371*np.arange(len(d.axes))+.219);direction/=np.linalg.norm(direction)
            delta=position_increment(d,t,u,direction);h=2e-5
            plus,_=operator.solve(X+h*delta);minus,_=operator.solve(X-h*delta)
            expected=J@direction
            measured=np.diag(V.T@((plus-minus)/(2*h))@V)/val
            err=float(abs(measured-expected).max()/max(1.,abs(expected).max()))
            if err>2e-6:raise ArithmeticError(("true vertex energy derivative",err))
            q=out/"actual-full-boundary-energy-and-1180-physical-loads.npz"
            np.savez_compressed(q,energy=E,flat_reference=reference,eigenvalues=val,eigenvectors=V,
                logarithmic_shape_rows=J,physical_basis=np.array(cfg["energy_gradient_basis"]),degree=5,
                actual_parent=cfg["physical_parent_member"],core=cfg["new_core_member_sha"],
                scope="complete finite Dirichlet eigenvalue derivative with respect to literal zero-seam C2 Cartesian fields")
            gradient_record={"file":q.name,"bytes":q.stat().st_size,"sha256":hashlib.sha256(q.read_bytes()).hexdigest(),
                             "physical_columns":len(d.axes),"complete_directional_relative_error":err,
                             "largest_log_gradient_norm":float(np.linalg.norm(J,axis=1).max())}
            price["shape_loads"]=gradient_record
        q=out/("actual-fixed-cap-energy-grid-"+str(index)+".npz")
        np.savez_compressed(q,xyz=X,faces=faces,material_t=t,material_u=u,energy=E,flat_reference=reference,
                            eigenvalues=val,source_parent=cfg["physical_parent_member"])
        size=q.stat().st_size
        if size>=5000000:raise ArithmeticError(("actual mesh exceeds five megabytes",size))
        price["mesh"]={"file":q.name,"bytes":size,"sha256":hashlib.sha256(q.read_bytes()).hexdigest()}
        prices.append(price);mean.emit("ACTUAL_CHIRAL_BOUNDARY_ENERGY",price)
    result={"input":identity,"fixed_physical_parent":cfg["physical_parent_member"],"prices":prices,
            "gradient":gradient_record,"elapsed_seconds":time.monotonic()-began,
            "scope":"new nonlocal physical diagnostic and shape derivative; no repeated optimization, material map cannot change the continuum energy, continuous bounds and common-g full-time completion still outstanding"}
    (out/"actual-full-boundary-energy.json").write_text(json.dumps(result,indent=2)+"\n")
    mean.emit("ACTUAL_CHIRAL_BOUNDARY_ENERGY_FINAL",result)

if __name__=="__main__":main()
