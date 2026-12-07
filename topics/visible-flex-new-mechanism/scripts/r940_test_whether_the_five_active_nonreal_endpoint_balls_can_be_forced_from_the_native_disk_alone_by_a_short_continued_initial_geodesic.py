"""Test a single continued material geodesic with only constraints common to every closed completion."""
import hashlib
import json
import math
import sys
import time
from pathlib import Path
from fractions import Fraction as F

import numpy as np
from flint import arb,ctx
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree
from r940_verify_a_single_free_point_obstruction_on_the_fixed_nonreal_sphere_by_exact_three_dimensional_box_certificates import (
    Q,ceil,load_checked,factored_rim,sag,tree,replay
)

def root(x,up):
    y=np.floor(np.sqrt(x)).astype(np.int64)
    y-=np.where(y*y>x,1,0)
    y+=np.where((y+1)*(y+1)<=x,1,0)
    assert np.all(y*y<=x) and np.all((y+1)*(y+1)>x)
    return y+((y*y<x) if up else 0)
def sq(x):
    return np.einsum("...j,...j->...",x,x)
def ceilv(a,b):
    return -((-a)//b)
def hard_data(bank,rim,er):
    radial=[0,*range(16,256,16),248,255]
    ids=[(k,u) for k in radial for u in (range(0,1024,16) if k else [0])]
    xp=np.array([bank["X"][k,u] for k,u in ids]);nn=np.array([bank["N"][k,u] for k,u in ids])
    ee=np.array([bank["eX_N"][k,u] for k,u in ids])
    X=(xp*Q+50000000)//10**8;e=ceilv(ee[:,0]*Q,10**8)+1
    A=np.arange(1024)
    X=np.vstack([X,rim[A]]);e=np.r_[e,er[A]]
    return ids,xp,nn,ee,X,e,np.arange(len(ids),len(X))
def radius_lower(xp,nn,ee):
    trials=[]
    for r0 in range(830,569,-5):
        r=r0*Q//1000
        winners=[]
        for sign in (1,-1):
            center=(Q*xp+sign*r*nn+50000000)//10**8
            error=ceilv(Q*ee[:,0]+r*ee[:,1],10**8)+1
            vals=[]
            # Each point pair below is genuine. A finite subset suffices for a lower bound.
            for u in np.eye(3).tolist()+[[1,1,0],[1,-1,0],[1,0,1],[1,0,-1],[0,1,1],[0,1,-1]]:
                dot=center@np.asarray(u)
                for j in (int(dot.argmin()),int(dot.argmax())):
                    d=root(sq(center-center[j]),False)-error-error[j]
                    k=int(d.argmax());vals.append([int(d[k]),j,k])
            winners.append(max(vals))
        trials.append([r,winners])
        if all(s[0]>8*r for s in winners):return r,trials
    raise ArithmeticError("missing universal radius witness")
def blw_table(r):
    step=Q//8192
    tab=np.full(2*r//step+3,10**10,np.int64)
    for k in range(len(tab)):
        if k*step>=2*r:break
        a=2*r*(arb(k*step)/(2*r)).asin()
        upper=math.ceil(float(a.upper()))+1
        assert arb(upper)>=a;tab[k]=upper
    return step,tab
def edge_price(d,unit,data):
    ix=ceilv(np.maximum(d,0),unit)
    return data[np.minimum(ix,len(data)-1)]
def metric_table(X,e,r,target,mat_ids):
    unit,table=blw_table(r);pairs=cKDTree(X/Q).query_pairs(1.1,output_type="ndarray")
    a,b=pairs.T
    d=root(sq(X[a]-X[b]),True)+e[a]+e[b];price=edge_price(d,unit,table)
    ok=price<10**9; a=a[ok];b=b[ok];price=price[ok]
    # Each graph link with a finite price is a genuine short-chord route on any admissible completion.
    gr=coo_matrix((np.r_[price,price],(np.r_[a,b],np.r_[b,a])),shape=(len(X),len(X))).tocsr()
    D,pred=dijkstra(gr,directed=False,indices=target,return_predecessors=True)
    assert np.all(np.isfinite(D)) and D.max()<2**50
    D=D.astype(np.int64)
    # Verify that each returned upper is a true sum of integer edge prices up a strictly descending predecessor chain.
    for k,site in enumerate(target):
        order=np.argsort(D[k])
        for j in order:
            if j==site:continue
            prev=int(pred[k,j]);assert prev>=0 and D[k,prev]<D[k,j] and D[k,j]==D[k,prev]+int(gr[j,prev])
    return unit,table,D,pred
def direction(bank,k,u,m,n):
    # Use the rational linear combination and include its two-frame uncertainty in the continued-point box.
    T=[int(z) for z in bank["T"][k,u]];N=[int(z) for z in bank["N"][k,u]]
    E=[N[(j+1)%3]*T[(j+2)%3]-N[(j+2)%3]*T[(j+1)%3] for j in range(3)]
    den=m*m+n*n;co=m*m-n*n;si=2*m*n
    return [(co*T[j]*10**8+si*E[j],den*10**16) for j in range(3)]
def normal_ball(bank,r):
    k,u=192,56;x=bank["X"][k,u];n=bank["N"][k,u];ex,en=map(int,bank["eX_N"][k,u])
    center=(Q*x-r*n+50000000)//10**8
    return (-1,*map(int,center),r-ceil(Q*ex+r*en,10**8)-1,3,k*1024+u)
def virtual_paths(r,bank,A,rz,er,initial,X,errors,rimids,indices,root_graph):
    # A minimizer in the unknown complete initial material surface produces a genuine point at every
    # relative arclength fraction. Its two endpoint upper bounds use the same path, in opposite directions.
    from r940_verify_a_single_free_point_obstruction_on_the_fixed_nonreal_sphere_by_exact_three_dimensional_box_certificates import get_root
    targets=rimids[A]
    unit,tab,D,pr=metric_table(X,errors,r,targets,indices)
    U=D[:,targets]
    C=rz[(A+128)%1024];ec=er[(A+128)%1024]
    HT=np.zeros(U.shape,np.int64)
    for t in range(0,129,4):
        c=rz[(A+t)%1024];e=er[(A+t)%1024]
        dx=c[:,None,:]-c[None,:,:]
        lb=root(sq(dx),False)-e[:,None]-e[None,:]
        if t:lb=lb*1000000//1000002
        HT=np.maximum(HT,lb)
    # Choose candidate pairs with separated material angles. True no-go, if found, is reproved without
    # any nearest-point, floating sphere detour or symmetry assumption.
    ia,ib=np.triu_indices(len(A),1)
    sep=abs(A[ia]-A[ib]);keep=(np.minimum(sep,1024-sep)>=80)&(ia<64)
    ia,ib=ia[keep],ib[keep];ch=np.linalg.norm((C[ia]-C[ib])/Q,axis=1)
    ratio=ch/(U[ia,ib]/Q)
    pos=np.argsort(-ratio)[:700]
    aa=np.r_[ia[pos],144];bb=np.r_[ib[pos],238]
    normals=[];rad=[]
    for k in [32,64,96,128,160,192,224,248,255]:
        xv=bank["X"][k,::16];nv=bank["N"][k,::16];ee=bank["eX_N"][k,::16]
        er0=ceilv(Q*ee[:,0]+r*ee[:,1],10**8)+1
        for sg in (1,-1):
            nv0=(Q*xv+sg*r*nv+50000000)//10**8
            for j in range(len(nv0)):
                normals.append((-1,*map(int,nv0[j]),int(r-er0[j]),2 if sg==1 else 3,k*1024+16*j))
                rad.append(int(r-er0[j])/Q)
    nc=np.asarray([x[1:4] for x in normals])/Q;rb=np.asarray(rad)
    ptab=np.linalg.norm(C[:,None,:]/Q-nc[None,:,:],axis=2)
    score=[];wind=[]
    for a,b in zip(aa,bb):
        u=C[a]/Q;v=C[b]/Q;d=float(np.linalg.norm(v-u));da=ptab[a];db=ptab[b]
        angle=np.arccos(np.clip((da*da+db*db-d*d)/(2*da*db),-1,1))
        cut=angle-np.arccos(np.clip(rb/da,0,1))-np.arccos(np.clip(rb/db,0,1))
        lengths=np.where(cut>0,np.sqrt(np.maximum(0,da*da-rb*rb))+np.sqrt(np.maximum(0,db*db-rb*rb))+rb*cut,d)
        w=int(np.argmax(lengths));score.append(float(lengths[w]-U[a,b]/Q))
        wind.append(int(np.clip(round(32*np.dot(nc[w]-u,v-u)/(d*d)),2,30)))
    proposals=list(np.argsort(-np.asarray(score))[:70])+[len(aa)-1]
    checked=0;passcenters=0;certificates=[]
    for pidx in proposals:
        a,b=int(aa[pidx]),int(bb[pidx]);length=int(U[a,b])
        for frac in sorted({wind[pidx],4,8,12,16,20,24,28}):
            s1=ceil(length*frac,32);s2=ceil(length*(32-frac),32)
            low=np.maximum(0,np.maximum(HT[a]-s1,HT[b]-s2))
            # Directed conservative sine by a precomputed bin table to avoid duplicated evaluation.
            bins=low//(Q//1024);lookup={}
            for n in np.unique(bins):lookup[int(n)]=sag(int(n)*(Q//1024),r)
            lo=np.array([max(0,lookup[int(z)]-int(E)) for z,E in zip(bins,ec)])
            mx=[ceil(vv*1000002,1000000)+int(ec[j]) for vv,j in ((s1,a),(s2,b))]
            first=[(1,*map(int,C[j]),v,0,j) for j,v in zip((a,b),mx)]
            # Searching along the terminal hard arc or along its chord can witness nonempty
            # necessary boxes and save eliminations. It never certifies a physical continuation.
            candidates=np.vstack([C,((32-frac)*C[a]+frac*C[b]+16)//32])
            good=np.all(sq(candidates[:,None,:]-C[[a,b]][None,:,:])<=np.array(mx)[None,:]**2,axis=1)
            for pt in candidates[good]:
                if np.all(sq(pt-C)>=lo*lo) and np.all(np.linalg.norm(pt[None,:]/Q-nc,axis=1)>=rb+1e-5):
                    break
            else:
                checked+=1
                chosen=first+[(-1,*map(int,C[j]),int(v),1,j) for j,v in enumerate(lo) if v>0]+normals
                ref=min(first,key=lambda w:w[4])
                chosen=[v for v in chosen if v[0]==1 or sum((v[k]-ref[k])**2 for k in (1,2,3))<=(v[4]+ref[4]+1)**2]
                cert=tree(chosen,24,2200)
                if cert is not None:
                    leaves,slack,used=replay(chosen,cert)
                    used=sorted(set(used)|{chosen.index(tuple(cert[2]))});rev={v:k for k,v in enumerate(used)}
                    seq=[[k,rev[l] if k==-1 else l] for k,l in cert[3]]
                    path=[int(targets[b])]
                    while path[-1]!=targets[a]:path.append(int(pr[a,path[-1]]))
                    certificates.append(dict(radius=r,a=a,b=b,numerator=frac,denominator=32,length_lattice=length,path=path,
                        spheres=[chosen[v] for v in used],root_center=cert[2],boxes=seq,leaves=leaves,min_slack=slack))
                    return dict(terminal_pairs=len(score),checked=checked,quick_nonempty=passcenters,
                        single_obstacle_float_minus_route=max(score),old_pair_upper=U[144,238]/Q),certificates
                continue
            passcenters+=1
    return dict(terminal_pairs=len(score),checked=checked,quick_nonempty=passcenters,single_obstacle_float_minus_route=max(score),
        old_pair_upper=U[144,238]/Q),certificates

def main(cfg,out):
    ti=time.perf_counter();ctx.prec=128
    from r940_check_a_spatial_upper_and_exclusion_ball_obstruction_via_its_rational_four_dimensional_simplex import verify
    project=Path(__file__).resolve().parents[1]
    for witness in cfg['five_sphere_files']:
        packet=json.loads((project/witness).read_text());audit=verify(packet['spheres'],packet['Q'])
        print('INDEPENDENT_FIVE_VERTEX_CONCAVE_MINIMUM',witness,json.dumps(audit),flush=True)
    d=load_checked("bank",cfg["bank"],"directed-native-entire-disk-and-both-normal-centers.npz")
    bank={k:d[k] for k in ("X","N","T","eX_N","scale","cell_derivative_upper","radial_n","nu")}
    rz,er=factored_rim(bank,0);rim=np.array(rz);er=np.array(er)
    c=load_checked("prior",cfg["prior"],"simultaneous-rim-and-mutual-free-point-positions-with-balanced-integer-stresses.npz")
    A=c["source_angles"];assert len(A)==256
    slots=np.array([144,238,224,243]);angles=A[slots];terminal=rim[(angles+128)%1024];te=er[(angles+128)%1024]
    ids,xp,nn,ee,X,e,ia=hard_data(bank,rim,er);target=ia[angles]
    rmin,rproof=radius_lower(xp,nn,ee)
    # The previous cap point helps order new geodesics. Its location and all its distances are absent from their inequalities.
    oldp=c["initial_coordinate"][80]
    start=[j for j,(k,u) in enumerate(ids) if k==255 and np.linalg.norm(X[j]-oldp)/Q<2.2]
    details=[];certs=[];path_notes=[];path_certs=[]
    for r in sorted(set([rmin,4*Q//5])):
        unit,table,D,pred=metric_table(X,e,r,target,ids)
        # Conditional on a whole movie with its stated common metric, these hard-to-hard far phase chords
        # lower-bound initial distances after the allowed common-metric distortion at both ends.
        XL=np.vstack([(bank["X"][k,(u+128)%1024]*Q+50000000)//10**8 for k,u in ids]+[rim[(np.arange(1024)+128)%1024]])
        eL=np.r_[[ceil(Q*int(bank["eX_N"][k,(u+128)%1024,0]),10**8)+1 for k,u in ids],er[(np.arange(1024)+128)%1024]]
        H=np.maximum(root(sq(X[None,:,:]-X[target,None,:]),False)-e[None,:]-e[target,None],
           (root(sq(XL[None,:,:]-terminal[:,None,:]),False)-eL[None,:]-te[:,None])*1000000//1000002)
        buffer=normal_ball(bank,r);rec=[]
        for o in start:
            k,u=ids[o]
            en=int(bank["eX_N"][k,u,1])
            for n in range(-8,9):
                v=direction(bank,k,u,8,n)
                for length in (12,20,28,36,44,52,60,68,76):
                    b=length*Q//100
                    pc=np.array([int(X[o,j])+(b*num+den//2)//den for j,(num,den) in enumerate(v)],np.int64)
                    pe=int(e[o])+ceil(b*5*en,10**8)+ceil(b*b,2*r)+2
                    d0=root(sq(X-pc),False)-e-pe
                    d1=root(sq(X-pc),True)+e+pe
                    one=edge_price(d1,unit,table);one[o]=min(int(one[o]),b)
                    U=np.min(D+one[None,:],axis=1)
                    L=np.maximum(0,np.maximum(d0[target],np.max(H-one[None,:],axis=1)))
                    S=[(1,*map(int,terminal[j]),ceil(1000002*int(U[j]),1000000)+int(te[j]),0,int(slots[j])) for j in range(2)]
                    S+=[(-1,*map(int,terminal[j]),max(0,sag(int(L[j]),r)-int(te[j])),1,int(slots[j])) for j in (2,3)]
                    S.append(buffer)
                    # The mismatch only prioritizes the new input. A positive value does not establish feasibility.
                    old=np.array([31308346,4222088,8962300,5436282])
                    score=max(S[0][4]-old[0],S[1][4]-old[1],old[2]-S[2][4],old[3]-S[3][4])
                    rec.append((score,k,u,n,length,pc.tolist(),pe,U.tolist(),L.tolist(),S))
        rec.sort(key=lambda z:z[0])
        for score,k,u,n,length,pc,pe,U,L,S in rec[:100]:
            cert=tree(S,28,7000)
            if cert is None:continue
            ll,slack,ii=replay(S,cert);certs.append(dict(radius=r,radial=k,angle=u,direction_tangent_half=[n,8],length=length,
                source_ball=[pc,pe],upper=U,lower=L,rows=S,tree=cert[3],root=cert[2],leaves=ll,min_slack=slack));break
        best=rec[0]
        details.append(dict(radius=r/Q,starts=len(start),true_geodesic_candidates=len(rec),best_cost_mismatch=best[0]/Q,
            best_source=best[1:5],best_point_error=best[6]/Q,upper=[v/Q for v in best[7]],lower=[v/Q for v in best[8]],
            terminal_effective_radii=[row[4]/Q for row in best[9]],excluded=any(z["radius"]==r for z in certs)))
        print("NATIVE_DONOR_ALONE_TEST",json.dumps(details[-1]),flush=True)
        measured,extra=virtual_paths(r,bank,A,rim,er,terminal,X,e,ia,ids,None)
        path_notes.append(measured);path_certs.extend(extra)
        print("MANDATORY_INITIAL_MINIMIZER",json.dumps(measured),len(extra),flush=True)
    (out/"true-donor-only-geodesic-distance-tests.json").write_text(json.dumps(dict(radius_witness=rproof,details=details,certificates=certs,mandatory_path_certificates=path_certs,path_notes=path_notes),separators=(",",":")))
    result=dict(phase_material_indices=angles.tolist(),independent_radius_lower=rmin/Q,details=details,path_notes=path_notes,mandatory_path_count=len(path_certs),seconds=time.perf_counter()-ti)
    (out/"summary.json").write_text(json.dumps(result,indent=2));print("GENERIC_COMPLETION_SOURCE_AUDIT",json.dumps(result),flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
