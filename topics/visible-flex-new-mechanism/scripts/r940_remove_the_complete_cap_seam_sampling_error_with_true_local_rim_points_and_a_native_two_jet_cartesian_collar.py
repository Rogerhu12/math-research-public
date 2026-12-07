"""Tighten true free-cap envelopes at nearby rim labels and match the actual native two-jet on a regular spatial collar."""
import json,math,sys,time
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation
from r940_initialize_all_nine_shapes_of_the_complete_closed_nonreal_sphere_by_clamped_directional_mcshane_extensions_on_its_fixed_true_metric import dirs,blw,med,attach_disk,measure,Q,read,root,cdiv,prices
from r940_shorten_the_actual_continuous_cap_routes_between_all_cropped_rim_stations_with_directed_terminal_chord_and_true_surface_prices import smooth_rim
from r940_refine_only_the_unresolved_material_rim_rectangles_and_certify_the_true_free_cap_prices_through_all_phases import refined_coordinates
def periodic(arr):
    n=len(arr)
    return CubicSpline(np.arange(n+1)*2*np.pi/n,np.concatenate([arr,arr[:1]]),axis=0,bc_type="periodic")
def frame(W):
    T=W[:,1]/np.linalg.norm(W[:,1],axis=1)[:,None]
    E=W[:,2]-T*np.sum(W[:,2]*T,axis=1)[:,None];E/=np.linalg.norm(E,axis=1)[:,None]
    return np.stack([T,E,np.cross(T,E)],axis=2)
def rotation_guide(X,Y):
    a=X.mean(axis=0);b=Y.mean(axis=0);U,_,Vt=np.linalg.svd((Y-b).T@(X-a))
    D=np.eye(3);D[-1,-1]=np.linalg.det(U@Vt);rot=U@D@Vt
    v=np.rint(Rotation.from_matrix(rot).as_quat()*30000).astype(np.int64);x,y,z,w=v
    d=int(v@v);M=np.array([[d-2*(y*y+z*z),2*(x*y-w*z),2*(x*z+w*y)],
        [2*(x*y+w*z),d-2*(x*x+z*z),2*(y*z-w*x)],[2*(x*z-w*y),2*(y*z+w*x),d-2*(x*x+y*y)]])
    if not np.array_equal(M@M.T,np.eye(3,dtype=np.int64)*d*d):raise ArithmeticError("rational guide rotation")
    tr=np.rint((b-M@a/d)*Q).astype(np.int64)
    return M,d,tr,v
def main(cfg,out):
    t0=time.perf_counter();bank=read("bank.zip",cfg["bank"],"directed-native-entire-disk-and-both-normal-centers.npz")
    cap=read("mesh.zip",cfg["mesh"],"complete-free-world-cap-and-true-native-circle-0.npz")
    hard=read("mesh.zip",cfg["mesh"],"whole-nine-phase-genuine-native-hard-rim-and-open-smooth-buffer.npz")
    old=read("prior.zip",cfg["prior"],"whole-fixed-metric-boundary-distance-brackets.npz")
    q,qe,take,lo,hi=[old[k] for k in ("endpoint","query_error","source_angular_index","lower","upper")]
    X,E=smooth_rim(bank);second=int(bank["cell_derivative_upper"][-1,3]);n=len(X)
    sub=64;XX,EE=refined_coordinates(X,E,second,sub);N=len(XX);shifts=np.arange(9)*16
    closest=cKDTree(XX/Q).query(q/Q)[1]
    angles=closest*2*np.pi/N
    W=hard["W"][:,0];spl=periodic(W[0]);vv=q/Q
    # Refine a local Euclidean foot using the registered actual native two-jet.
    for _ in range(5):
        g=spl(angles);v=g[:,0]-vv
        den=np.sum(g[:,2]**2+v*g[:,5],axis=1);step=np.sum(v*g[:,2],axis=1)/np.maximum(1.,den)
        angles-=np.clip(step,-.02,.02)
    angles%=2*np.pi;angles[cap["boundary"]]=cap["material_u"]
    closest=np.rint(angles*N/(2*np.pi)).astype(np.int64)%N
    rel=np.array([-1024,-512,-256,-128,-64,-32,0,32,64,128,256,512,1024])
    loc=(closest[:,None]+rel)%N;d=q[:,None]-XX[loc];sq=np.sum(d*d,axis=2);err=qe[:,None]+EE[loc]
    dl=np.maximum(0,root(sq,False)-err);du=root(sq,True)+err;tab=prices();good=du<tab[0]-4
    dU=np.full_like(du,30*Q);dU[good]=blw(du[good],tab)
    # The 30-unit placeholder is ignored in every upper-distance expression.
    TT=np.arange(9);direc,kind,weight=dirs();res={};crown=[];shade=[]
    ring0=spl(angles);F0=frame(ring0);E0=ring0[:,0];radial=(F0[:,:,0]*(vv-E0)).sum(axis=1)
    off=vv-E0;dst=np.linalg.norm(off,axis=1)
    first=cfg["inner_width"];second_width=cfg["outer_width"]
    z=np.clip((dst-first)/(second_width-first),0,1);blend=z**3*(10-15*z+6*z*z)
    far_arc=int(np.ceil(.25*n/(2*np.pi)))+1
    # Directed nonlocal-chord pricing for the actual initial rim itself.
    ii=np.arange(n);sep=np.abs(ii[:,None]-ii[None,:]);sep=np.minimum(sep,n-sep)
    d=X[:,None]-X[None,:];ld=root(np.sum(d*d,axis=2),False)-E[:,None]-E[None,:]
    big=int(ld[sep+1>=far_arc].min())-math.ceil(2*Fraction(3999,1000)*Fraction(355,113)*Q/n)
    stationary_zero=lambda w:np.zeros((9,len(q),3),dtype=np.int64)
    val=stationary_zero(None);xmin=val.copy();xmax=val.copy();dsc=10**6
    Ms=[];ds=[];bs=[];qs=[];guide=[]
    for j in TT:
        M0,den,bb,quat=rotation_guide(W[0,:,0],W[j,:,0]);Ms.append(M0);ds.append(den);bs.append(bb);qs.append(quat)
        if 3*int(abs(M0).max())*int(abs(q).max())+den>=2**62:raise ArithmeticError("guide numerator overflow")
        guide.append((q@M0.T+den//2)//den+bb)
        g=periodic(W[j])(angles);Ft=frame(g);O=Ft@F0.transpose(0,2,1)
        jet=g[:,0]+np.einsum("ijk,ik->ij",O,off)+(radial**2/2)[:,None]*(g[:,3]-np.einsum("ijk,ik->ij",O,ring0[:,3]))
        crown.append(jet)
    for a,m,ww in zip(direc,kind,weight):
        l=math.isqrt(int(m)*dsc**2);h=l+int(l*l<int(m)*dsc**2)
        DL=lo.astype(np.int64)*l//dsc;DU=cdiv(hi.astype(np.int64)*h,dsc)
        LL=dl*l//dsc;UU=cdiv(dU*h,dsc)
        fill=math.ceil(2*Fraction(int(h),dsc)*Fraction(3999,1000)*Fraction(355,113)*Q/len(take))
        for t,j in enumerate(shifts):
            ind=(take+j)%n;ref=guide[t]@a;er=cdiv((qe+1)*h,dsc)
            A=X[ind]@a;Aerr=cdiv(E[ind]*h,dsc);lx=(loc+j*sub)%N
            local=XX[lx]@a;le=cdiv(EE[lx]*h,dsc)
            for k in range(0,len(q),1024):
                sl=slice(k,k+1024);a0=A-Aerr;a1=A+Aerr
                llo=(a0[None,:]-DU[sl]).max(axis=1);uhi=(a1[None,:]+DU[sl]).min(axis=1)
                uloc=UU[sl];al=local[sl];el=le[sl];gg=good[sl]
                llo=np.maximum(llo,np.where(gg,al-el-uloc,-2**40).max(axis=1))
                uhi=np.minimum(uhi,np.where(gg,al+el+uloc,2**40).min(axis=1))
                lhi=(a1[None,:]-DL[sl]).max(axis=1)+fill;ulo=(a0[None,:]+DL[sl]).min(axis=1)-fill
                # The dense local samples tighten the one-sided max/min but
                # do not reduce the global 256-station fill-distance allowance.
                base=med(llo,ref[sl]-er[sl],ulo);end=med(lhi,ref[sl]+er[sl],uhi)
                shown=med(llo,ref[sl],uhi)
                if np.any(base>shown) or np.any(end<shown):raise ArithmeticError("envelope ordering")
                val[t,sl]+=ww*shown[:,None]*a
                xmin[t,sl]+=ww*np.where(a>=0,base[:,None]*a,end[:,None]*a)
                xmax[t,sl]+=ww*np.where(a>=0,end[:,None]*a,base[:,None]*a)
    val[0]=48*q;xmin[0]=48*(q-qe[:,None]);xmax[0]=48*(q+qe[:,None])
    Y,F,seam,rad=attach_disk(cap,bank,X,E,shifts,val,xmin,xmax)
    log1,sigma1,usable=measure(Y,F,len(cap["faces"]))
    Z=Y.copy();Bdy=cap["boundary"];table=[]
    for t in TT:
        # Actual fixed material coordinates with the same sewn seam on all data.
        Z[t,:len(q)]=blend[:,None]*Y[t,:len(q)]+(1-blend[:,None])*crown[t]
        Z[t,Bdy]=periodic(W[t])(cap["material_u"])[:,0]
    log2,sigma2,usable2=measure(Z,F,len(cap["faces"]))
    radius=np.linalg.norm(np.maximum(val-xmin,xmax-val)/(48*Q),axis=2)
    np.savez_compressed(out/"moving-rigid-guide-and-true-native-two-jet-initializations.npz",clamped=Y,collar=Z,faces=F,
       free_count=len(q),free_faces=len(cap["faces"]),phase=shifts*np.pi/512,material_rim_indices=Bdy,material_rim_angles=cap["material_u"],
       exact_rational_quaternion=np.asarray(qs),guide_translation_lattice=np.asarray(bs),bracket_lo=xmin,bracket_hi=xmax,
       denominator=48*Q,stretches_clamped=sigma1,stretches_collar=sigma2,valid_reference_clamped=usable,valid_reference_collar=usable2,
       collar_physical_distance=dst,angular_foot=angles,collar_weight=blend)
    res=dict(vertices=Y.shape[1],faces=len(F),all_free=len(q),active_collar=int((blend<1).sum()),plateau=int((blend==0).sum()),
       numerical_seam_override=seam.tolist(),maximum_position_interval=radius.max(axis=1).tolist(),
       median_position_interval=np.median(radius,axis=1).tolist(),direct_local_BLW_anchors=int(good.sum()),
       nonlocal_rim_chord_lower=big/Q,short_rim_angular_steps=far_arc,
       clamped=log1,matched_collar=log2,seconds=time.perf_counter()-t0)
    (out/"summary.json").write_text(json.dumps(res,indent=2));print("COMPLETE_LOCAL_CIRCLE_MCSHANE",json.dumps(res),flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
