"""Actual full Enneper-to-lower-pole shoulder seeds with both complete boundary two-jets.

These are new geometric seeds, not isometric completions. Every reported
metric, curvature, diameter and ball comparison uses the actual full XYZ field.
"""
from pathlib import Path
import hashlib,json,sys,time
import numpy as np
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import cdist

def enneper(r,t):
    r,t=np.broadcast_arrays(np.asarray(r,float),np.asarray(t,float))
    z=np.exp(1j*t);v=np.exp(-3j*t)
    f=np.stack((r*z-r**3*v/3,z-r*r*v,1j*(r*z+r**3*v),
                -2*r*v,1j*(z+3*r*r*v),-r*z+3*r**3*v))
    h=np.stack((r*r*np.cos(2*t),2*r*np.cos(2*t),-2*r*r*np.sin(2*t),
                2*np.cos(2*t),-4*r*np.sin(2*t),-4*r*r*np.cos(2*t)))
    A=np.stack((f.real,f.imag,h),axis=-1)
    w=1+r*r
    B=A.copy();B[1]=A[1]/w[...,None]
    B[3]=A[3]/w[...,None]**2-2*r[...,None]*A[1]/w[...,None]**3
    B[4]=A[4]/w[...,None]
    N=np.stack((-2*r*np.cos(t),2*r*np.sin(t),1-r*r),axis=-1)/w[...,None]
    return B,N
def outer(a,H,t):
    e=np.stack((np.cos(t),np.sin(t),np.zeros_like(t)),axis=-1)
    v=np.stack((-np.sin(t),np.cos(t),np.zeros_like(t)),axis=-1)
    A=np.zeros((6,len(t),3));A[0]=a*e;A[0,:,2]=H
    A[1]=-e;A[2]=a*v;A[4]=-v;A[5]=-a*e
    return A
HP=np.array([[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],
             [0,0,.5,-1.5,1.5,-.5],[0,0,0,10,-15,6],
             [0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]],float)
def hermite(u,derivative):
    return np.column_stack([np.polynomial.Polynomial(p).deriv(derivative)(u) for p in HP])
def seed(u,t,L,q,a,H):
    inner,_=enneper(np.full(len(t),q),t);last=outer(a,H,t)
    traces=np.stack((inner[0],L*inner[1],L*L*inner[3],last[0],L*last[1],L*L*last[3]))
    trace_t=np.stack((inner[2],L*inner[4],np.zeros_like(inner[0]),last[2],L*last[4],np.zeros_like(last[0])))
    # The angular derivatives of inner F_ss are evaluated exactly from its trigonometric formula.
    w=1+q*q;z=np.exp(1j*t);v=np.exp(-3j*t)
    rrtheta=6j*q*v
    rtheta=1j*(z+3*q*q*v)
    ss_t_h=rrtheta/w**2-2*q*rtheta/w**3
    ss_t_z=(-4*np.sin(2*t))/w**2+8*q*q*np.sin(2*t)/w**3
    trace_t[2]=L*L*np.column_stack((ss_t_h.real,ss_t_h.imag,ss_t_z))
    trace_tt=np.stack((inner[5],np.zeros_like(inner[0]),np.zeros_like(inner[0]),last[5],np.zeros_like(last[0]),np.zeros_like(last[0])))
    rtth= -z+9*q*q*v
    rttz=-8*q*np.cos(2*t)
    trace_tt[1]=L*np.column_stack((rtth.real,rtth.imag,rttz))/w
    rrtth=18*q*v
    rrttz=-8*np.cos(2*t)
    sstth=rrtth/w**2-2*q*rtth/w**3
    ssttz=rrttz/w**2-2*q*rttz/w**3
    trace_tt[2]=L*L*np.column_stack((sstth.real,sstth.imag,ssttz))
    trace_tt[4]=-L*last[1]
    W=np.stack((np.einsum("uk,ktx->utx",hermite(u,0),traces),
                np.einsum("uk,ktx->utx",hermite(u,1)/L,traces),
                np.einsum("uk,ktx->utx",hermite(u,0),trace_t),
                np.einsum("uk,ktx->utx",hermite(u,2)/L**2,traces),
                np.einsum("uk,ktx->utx",hermite(u,1)/L,trace_t),
                np.einsum("uk,ktx->utx",hermite(u,0),trace_tt)),axis=2)
    return W
def metrics(W):
    T=W[:,:,1:3];G=T@T.swapaxes(-1,-2)
    cross=np.cross(T[:,:,0],T[:,:,1]);area=np.linalg.norm(cross,axis=-1);N=cross/area[...,None]
    B=np.einsum("utax,utx->uta",W[:,:,3:],N)
    II=np.empty_like(G);II[:,:,0,0]=B[:,:,0];II[:,:,0,1]=II[:,:,1,0]=B[:,:,1];II[:,:,1,1]=B[:,:,2]
    eig,Q=np.linalg.eigh(G)
    if eig.min()<=0:raise ArithmeticError("The actual seed loses immersion")
    inverse=(Q/np.sqrt(eig)[...,None,:])@Q.swapaxes(-1,-2)
    shape=inverse@II@inverse;k=np.linalg.eigvalsh(shape)
    mean=G.mean(axis=1);e,V=np.linalg.eigh(mean);m=(V/np.sqrt(e)[...,None,:])@V.swapaxes(-1,-2)
    error=m[:,None]@G@m[:,None]-np.eye(2)
    return G,N,k,area,np.linalg.eigvalsh(error)
def diameter(P):
    vertices=P[ConvexHull(P).vertices]
    best=0;pair=None
    for start in range(0,len(vertices),256):
        d=cdist(vertices[start:start+256],vertices)
        i,j=np.unravel_index(np.argmax(d),d.shape)
        if d[i,j]>best:best=float(d[i,j]);pair=[vertices[start+i].tolist(),vertices[j].tolist()]
    return best,pair,len(vertices)
def balls(P,N,r):
    tree=cKDTree(P);out=[]
    for sign in (-1,1):
        d,indices=tree.query(P+sign*r*N)
        i=int(np.argmin(d));j=int(indices[i])
        out.append(dict(sign=sign,minimum_distance=float(d[i]),deficit=float(r-d[i]),
                        source=i,target=j,source_position=P[i].tolist(),target_position=P[j].tolist()))
    return out
def main(cfg,out):
    start=time.perf_counter();out.mkdir(exist_ok=True)
    q=float(cfg["donor_radius"]);a=float(cfg["receiver_radius"]);H=float(cfg["receiver_height"]);r=float(cfg["test_normal_radius"])
    nt=int(cfg["angular_nodes"]);theta=2*np.pi*np.arange(nt)/nt
    u=np.unique(np.r_[np.linspace(0,1,int(cfg["radial_intervals"])+1),.001,.002,.005,.01,.02,.98,.99,.995,.998,.999])
    core_r=np.linspace(0,q,51);rr,tt=np.meshgrid(core_r,theta,indexing="ij");core,cn=enneper(rr,tt)
    dr,dt=np.meshgrid(np.linspace(0,a,13),theta,indexing="ij");disk=np.stack((dr*np.cos(dt),dr*np.sin(dt),H+0*dr),axis=-1)
    dn=np.zeros_like(disk);dn[:,:,2]=-1
    records=[]
    for index,L in enumerate(cfg["length_parameters"]):
        L=float(L);W=seed(u,theta,L,q,a,H)
        try:G,N,k,area,error=metrics(W)
        except (ArithmeticError,np.linalg.LinAlgError,ValueError) as failure:
            np.savez_compressed(out/("complete-actual-enneper-to-lower-pole-seed-"+str(index)+".npz"),u=u,theta=theta,L=L,shoulder_six=W,core_positions=core[0],core_normals=cn,disk_positions=disk,disk_normals=dn)
            rec=dict(length_parameter=L,error=repr(failure),actual_meridian_lengths=[0,0],scope="The newly constructed seed failed its actual immersion test; its complete physical field is retained.")
            records.append(rec);print("ENNEPER_FULL_SHOULDER_SEED",json.dumps(rec),flush=True)
            continue
        inn,_=enneper(np.full(len(theta),q),theta);outj=outer(a,H,theta)
        seam=max(float(np.max(abs(W[0].transpose(1,0,2)-inn))),float(np.max(abs(W[-1].transpose(1,0,2)-outj))))
        P=np.concatenate((core[0].reshape(-1,3),W[:,:,0].reshape(-1,3),disk.reshape(-1,3)))
        normals=np.concatenate((cn.reshape(-1,3),N.reshape(-1,3),dn.reshape(-1,3)))
        group=np.r_[np.zeros(len(core_r)*nt,int),np.ones(len(u)*nt,int),np.full(disk.shape[0]*nt,2,int)]
        D,pair,hull=diameter(P);bb=balls(P,normals,r)
        for item in bb:item["source_part"]=int(group[item["source"]]);item["target_part"]=int(group[item["target"]])
        rec=dict(length_parameter=L,full_boundary_six_error=seam,shoulder_points=len(u)*nt,total_points=len(P),
                 minimum_area_density=float(area.min()),minimum_metric_eigenvalue=float(np.linalg.eigvalsh(G).min()),
                 shoulder_curvature_maximum=float(abs(k).max()),relative_angle_metric_peak=float(abs(error).max()),
                 full_finite_diameter=D,diameter_pair=pair,convex_hull_vertices=hull,ordered_ball_checks=bb,
                 actual_meridian_lengths=np.trapezoid(np.sqrt(G[:,:,0,0]),u*L,axis=0).tolist(),
                 scope="New complete geometric seed only; finite tests neither prove all-time reach nor satisfy the complete common metric.")
        records.append(rec)
        np.savez_compressed(out/("complete-actual-enneper-to-lower-pole-seed-"+str(index)+".npz"),
                            u=u,theta=theta,L=L,shoulder_six=W,G=G,N=N,principal_curvatures=k,
                            core_positions=core[0],core_normals=cn,disk_positions=disk,disk_normals=dn)
        print("ENNEPER_FULL_SHOULDER_SEED",json.dumps({**rec,"actual_meridian_lengths":[min(rec["actual_meridian_lengths"]),max(rec["actual_meridian_lengths"])]}),flush=True)
        (out/"progress.json").write_text(json.dumps(records,indent=2)+"\n")
    result=dict(steps=records,source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                seconds=time.perf_counter()-start,new_input=True,old_shoulder_solves_repeated=0,
                fixed_metric_selected=False,whole_closed_isometry_claimed=False)
    (out/"summary.json").write_text(json.dumps(result,indent=2)+"\n")
    print("ENNEPER_FULL_SHOULDER_FINAL",json.dumps({**result,"steps":[{**x,"actual_meridian_lengths":[min(x["actual_meridian_lengths"]),max(x["actual_meridian_lengths"])]} for x in records]}),flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
