"""Construct the complete fixed-metric McShane Cartesian extension and enclose its point evaluations."""
import itertools,json,math,sys,time
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse.csgraph import dijkstra
from r940_price_real_material_routes_across_the_complete_continuous_donor_cap_with_integer_chord_costs_and_enclosed_surface_vertices import Q,read,root,cdiv,prices,graph
from r940_shorten_the_actual_continuous_cap_routes_between_all_cropped_rim_stations_with_directed_terminal_chord_and_true_surface_prices import smooth_rim

def dirs():
    rows=[]
    for v in itertools.product((-1,0,1),repeat=3):
        if any(v) and next(a for a in v if a)!=-1:rows.append(v)
    a=np.asarray(rows,np.int64);m=np.sum(a*a,axis=1);w=np.choose(m-1,[16,5,3])
    if not np.array_equal(a.T@(w[:,None]*a),48*np.eye(3)):raise ArithmeticError("not an exact Cartesian reconstruction")
    return a,m,w
def blw(d,tab):
    scale,y=tab
    if d.max()>=scale-4:raise ArithmeticError("new attachment outside reach chord window")
    k,r=np.divmod(d*(len(y)-1),scale)
    return cdiv(y[k]*(scale-r)+y[k+1]*r,scale)
def distance_enclosures(mesh,cap,X,E,nanchor):
    take=np.arange(0,len(X),len(X)//nanchor);B=X[take];BE=E[take]
    V=np.rint(mesh["V"]*Q).astype(np.int64)
    if not np.array_equal(V/Q,mesh["V"]):raise ArithmeticError("wrong original mesh lattice")
    VE=np.ceil(mesh["continuous_zero_distance_upper"]*Q).astype(np.int64)+2
    query=np.rint(cap["V"]*Q).astype(np.int64)
    QE=np.ceil(cap["continuous_zero_distance_upper"]*Q).astype(np.int64)+3
    tab=prices();cloud=np.vstack([B,V]);ce=np.r_[BE,VE];net=graph(cloud,ce,tab)
    near=cKDTree(cloud/Q).query(query/Q,k=5)[1]
    d=cloud[near]-query[:,None,:]
    attach=blw(root(np.sum(d*d,axis=2),True)+ce[near]+QE[:,None],tab)
    lo=np.empty((len(query),nanchor),dtype=np.int64);hi=np.empty_like(lo)
    for j in range(0,nanchor,16):
        sel=np.arange(j,min(j+16,nanchor))
        d=dijkstra(net,indices=sel,directed=False)
        if not np.isfinite(d).all() or d.max()>=2**45 or not np.all(d==np.rint(d)):raise ArithmeticError("invalid whole-surface BLW route")
        dd=d[:,near].astype(np.int64)+attach[None,:,:];hi[:,sel]=dd.min(axis=2).T
        dv=query[:,None,:]-B[None,sel,:]
        lo[:,sel]=np.maximum(0,root(np.sum(dv*dv,axis=2),False)-QE[:,None]-BE[None,sel])
    diam=np.zeros((nanchor,nanchor),dtype=np.int64)
    for shift in range(129):
        ind=(take+shift)%len(X);b=X[ind];e=E[ind];dv=b[:,None]-b[None,:]
        diam=np.maximum(diam,root(np.sum(dv**2,axis=2),False)-e[:,None]-e[None,:])
    # The independently proved global hard-length test turns each row into a
    # lower bound on distances in the WHOLE initial surface.
    for k in range(0,nanchor,2):
        lo=np.maximum(lo,diam[None,k,:]-hi[:,k,None])
    if np.any(lo>hi):raise ArithmeticError("inverted true-distance enclosures")
    return query,QE,lo.astype(np.int32),hi.astype(np.int32),take,net.nnz//2
def med(a,b,c):
    return np.maximum(np.minimum(a,b),np.minimum(np.maximum(a,b),c))
def envelopes(query,QE,X,E,lo,hi,take,phase,ad,m,w):
    n=len(query);metric=10**6;npnt=len(take)
    calc={};V=np.zeros((len(phase),n,3),dtype=np.int64);xmin=np.zeros_like(V);xmax=np.zeros_like(V)
    for m0 in (1,2,3):
        fl=math.isqrt(m0*metric**2);ce=fl+int(fl*fl<m0*metric**2)
        calc[m0]=(fl,ce)
    for k,(a,m0,ww) in enumerate(zip(ad,m,w)):
        fl,ce=calc[int(m0)];ref=query@a;er=cdiv(QE*ce,metric)
        # All intrinsic lengths in the archive are integer lattice enclosures.
        L=lo.astype(np.int64)*fl//metric;U=cdiv(hi.astype(np.int64)*ce,metric)
        # Suprema or infima gain at most two boundary arclengths between an
        # arbitrary boundary point and its nearest prescribed sample.
        angular=math.ceil(2*Fraction(ce,metric)*Fraction(3999,1000)*Fraction(355,113)*Q/npnt)
        for t,j in enumerate(phase):
            ind=(take+j)%len(X);src=X[ind]@a;srcerr=cdiv(E[ind]*ce,metric)
            boundlo=src-srcerr;boundhi=src+srcerr
            for left in range(0,n,1024):
                sl=slice(left,left+1024)
                llo=(boundlo[None,:]-U[sl]).max(axis=1)
                lhi=(boundhi[None,:]-L[sl]).max(axis=1)+angular
                ulo=(boundlo[None,:]+L[sl]).min(axis=1)-angular
                uhi=(boundhi[None,:]+U[sl]).min(axis=1)
                val=med(llo,ref[sl],uhi)
                base=med(llo,ref[sl]-er[sl],ulo);end=med(lhi,ref[sl]+er[sl],uhi)
                if np.any(base>val) or np.any(val>end):raise ArithmeticError("scalar coordinate enclosure")
                V[t,sl]+=ww*val[:,None]*a
                xmin[t,sl]+=ww*np.where(a[None,:]>=0,base[:,None]*a,end[:,None]*a)
                xmax[t,sl]+=ww*np.where(a[None,:]>=0,end[:,None]*a,base[:,None]*a)
    # In the exact model, every projection interval contains v.F0 at t=0.
    V[0]=48*query;xmin[0]=48*(query-QE[:,None]);xmax[0]=48*(query+QE[:,None])
    return V,xmin,xmax
def attach_disk(cap,bank,X,E,phase,V,xmin,xmax):
    loop=cap["boundary"].astype(np.int64);surf=cap["faces"].astype(np.int64)
    u=cap["material_u"];n0=len(loop);raw=(u%(2*np.pi))*1024/(2*np.pi);left=np.floor(raw).astype(np.int64)%1024;f=raw-np.floor(raw)
    def interp(row,j):
        a=(left+j)%1024;b=(a+1)%1024
        return row[a]*(1-f[:,None])+row[b]*f[:,None]
    # The seam is prescribed by the true orbit. Linear table entries at
    # the irregular UV seam approximate it; the position derivative bound
    # covers interpolation, including the initial interpolation discrepancy.
    B=int(bank["cell_derivative_upper"][-1,3]);seam_err=math.ceil(Fraction(B*Q,10**8)*(2*Fraction(355,113)/1024)**2/8)+int(E.max())+5
    seam_raw=np.stack([interp(X,j) for j in phase])
    seam=np.rint(seam_raw).astype(np.int64)
    old=V[:,loop].astype(float)/(48*Q)
    seam_override=np.max(np.linalg.norm(old-seam/Q,axis=-1),axis=1)
    V[:,loop]=48*seam;xmin[:,loop]=48*(seam-seam_err);xmax[:,loop]=48*(seam+seam_err)
    # A fixed polar topology for the genuine hard map. P-grid endpoints are
    # exact dyadics except the exact open native material rim at P=3999/1000.
    rad=np.arange(8,256,8);pole=len(V[0]);start=pole+1
    pxyz=np.repeat((bank["X"][0,0]/1e8)[None,None,:],len(phase),axis=0)
    native=np.stack([np.concatenate([interp(bank["X"][i]/1e8,int(j)) for i in rad]) for j in phase])
    out=np.concatenate([V/(48*Q),pxyz,native],axis=1)
    R=[np.arange(start+i*n0,start+(i+1)*n0) for i in range(len(rad))]+[loop]
    rr=R[0];faces=[np.column_stack([np.full(n0,pole),rr,np.roll(rr,-1)])]
    for inner,outer in zip(R,R[1:]):
        faces.extend([np.column_stack([inner,outer,np.roll(outer,-1)]),
                      np.column_stack([inner,np.roll(outer,-1),np.roll(inner,-1)])])
    nativefaces=np.vstack(faces);edges=np.vstack([surf[:,[0,1]],surf[:,[1,2]],surf[:,[2,0]]])
    count=sum((edges[:,0]==loop[0])&(edges[:,1]==loop[1]))
    back=sum((edges[:,1]==loop[0])&(edges[:,0]==loop[1]))
    if count+back!=1:raise ArithmeticError("the material rim is not the oriented free-mesh boundary")
    if count:nativefaces=nativefaces[:,::-1]
    allfaces=np.vstack([surf,nativefaces])
    edge=np.vstack([allfaces[:,[0,1]],allfaces[:,[1,2]],allfaces[:,[2,0]]])
    ed,inv,cnt=np.unique(np.sort(edge,axis=1),axis=0,return_inverse=True,return_counts=True)
    net=np.bincount(inv.ravel(),weights=np.where(edge[:,0]<edge[:,1],1.,-1.))
    if not np.all(cnt==2) or np.any(net) or len(out[0])-len(ed)+len(allfaces)!=2:raise ArithmeticError("failed closed mesh topology")
    return out,allfaces,seam_override,rad
def measure(Y,F,nfree):
    D0=np.stack([Y[0,F[:,1]]-Y[0,F[:,0]],Y[0,F[:,2]]-Y[0,F[:,0]]],axis=-1)
    q,R=np.linalg.qr(D0);sv=np.linalg.svd(R,compute_uv=False);usable=sv[:,1]>1e-14
    inv=np.zeros_like(R);inv[usable]=np.linalg.inv(R[usable])
    areas0=np.linalg.norm(np.cross(D0[:,:,0],D0[:,:,1]),axis=1)/2
    rows=[];svals=[]
    for y in Y:
        D=np.stack([y[F[:,1]]-y[F[:,0]],y[F[:,2]]-y[F[:,0]]],axis=-1)
        A=np.linalg.norm(np.cross(D[:,:,0],D[:,:,1]),axis=1)/2
        a=np.linalg.svd(D[usable]@inv[usable],compute_uv=False)
        err=np.max(np.abs(a*a-1),axis=1);svals.append(a.astype(np.float32))
        interior=(np.arange(len(F))[usable]<nfree)
        res=dict(area=float(A.sum()),triangle_gram_peak=float(err.max()),triangle_gram_p99=float(np.quantile(err,.99)),
              area_weighted_gram_rms=float(np.sqrt(np.average(err*err,weights=areas0[usable]))),
              sigma_min=float(a[:,1].min()),sigma_max=float(a[:,0].max()),free_gram_peak=float(err[interior].max()),
              free_gram_p99=float(np.quantile(err[interior],.99)),native_gram_peak=float(err[~interior].max()),
              nearzero_area_faces=int(np.sum(A<1e-14)),excluded_reference_faces=int((~usable).sum()))
        rows.append(res)
    return rows,np.stack(svals),usable
def main(cfg,out):
    tic=time.perf_counter();bank=read("bank.zip",cfg["bank"],"directed-native-entire-disk-and-both-normal-centers.npz")
    mesh=read("mesh.zip",cfg["mesh"],"complete-world-mesh-of-the-continuous-source-cap-0.npz")
    cap=read("mesh.zip",cfg["mesh"],"complete-free-world-cap-and-true-native-circle-0.npz")
    X,E=smooth_rim(bank);q,qe,lo,hi,take,edges=distance_enclosures(mesh,cap,X,E,cfg["rim_samples"])
    directions,m,weight=dirs();phase=np.arange(9)*16
    V,xmin,xmax=envelopes(q,qe,X,E,lo,hi,take,phase,directions,m,weight)
    Y,F,bdy,rad=attach_disk(cap,bank,X,E,phase,V,xmin,xmax)
    logs,sigma,usable=measure(Y,F,len(cap["faces"]))
    radius=np.linalg.norm(np.maximum(V-xmin,xmax-V).astype(float)/(48*Q),axis=2)
    np.savez_compressed(out/"entire-nine-time-projected-mcshane-initialization.npz",Y=Y,faces=F,phase=phase*np.pi/512,
          free_vertices=len(q),free_faces=len(cap["faces"]),fixed_surface_query_nominal=q,free_vertex_error=qe,
          free_canonical_xyz_lower_numerator=xmin,free_canonical_xyz_upper_numerator=xmax,position_denominator=48*Q,
          material_rim_indices=cap["boundary"],material_rim_angles=cap["material_u"],native_inner_radial_rows=rad,
          direction=directions,scalar_weight=weight,initial_nondegenerate_face=usable,triangle_stretches=sigma)
    np.savez_compressed(out/"whole-fixed-metric-boundary-distance-brackets.npz",lower=lo,upper=hi,source_angular_index=take,
          endpoint=q,query_error=qe,Q=Q)
    result=dict(closed_vertices=Y.shape[1],closed_faces=len(F),free_vertices=len(q),free_faces=len(cap["faces"]),
         attached_BLW_edges=edges,rim_samples=len(take),direction_count=len(directions),
         distance_width_percentiles=np.quantile((hi.astype(float)-lo)/Q,[0,.5,.9,.99,1]).tolist(),
         free_candidate_position_error_max=radius.max(axis=1).tolist(),free_candidate_position_error_median=np.median(radius,axis=1).tolist(),
         numerical_seam_override=bdy.tolist(),triangle_geometry=logs,seconds=time.perf_counter()-tic)
    (out/"summary.json").write_text(json.dumps(result,indent=2));print("ENTIRE_MCSHANE_CLOSED_FIELDS",json.dumps(result),flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
