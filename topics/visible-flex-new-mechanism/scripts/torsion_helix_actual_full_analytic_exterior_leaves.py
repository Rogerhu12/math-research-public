"""Project the existing approved native mesh onto the corrected entropy surface and measure its true-rim exterior."""
import argparse
from collections import defaultdict
from hashlib import sha256
from fractions import Fraction as Frac
from flint import ctx
import torsion_helix_true_graft_directed_shoulder_curvature as directed
import json
from pathlib import Path
import time

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.sparse.linalg import spsolve
from scipy.spatial import cKDTree

from torsion_helix_entropic_graft_shoulders import Frames,Soft
from torsion_helix_certified_closed_frenet_ribbon import Integrator,TrueCurve,fold

ADDR={
  "native":"63fb66a6ddd80c87c0278410c06f50479080c3b4a83658ce23691d270733a805",
  "degree":"cdea18d05fc83f36fc88a6fac2ff43c45a0b46ec37e90a2fa4bc75e653da187a",
  "core":"58e42bef4b9727835b7eabe0c9f78967de39a24ecfcdd227b35b7e9a4a7b40ad",
  "spec":"2e45ef2cb0f618e8687ef64b8564db770aafea385fed7637030f722f5182aab8",
  "finite":"b1da22b8cc8747063059ee777dc1387c3908cb785eaa23c1fdc400abe695556f",
  "regular":"4807f06b0eaa938c264ebba95f75776b66cfd30c7a47562384fa3c04ff93abce",
  "graft":"8adf343032fc4a71349952752478d94bcb91944b8d55abb6cadeb169d57a55c8",
  "cloud":"2d41d7d918d4fde56076d3cf0e2777ba607b1da60c10bd403883f9b371706732",
  "wide":"c7a1a4a6c0e4f5cc43d4d14ab4d69db05875c70b4a18e35c39a4039210d950b4",
  "rim":"58896e6df965bd8ecc3a89ab9a06adc0237fd0a0e1c7c628cbeb6822bebc0b11",
}
W=.11
DEPTH=.045


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def dot(a,b):
    return np.einsum("...i,...i->...",a,b)


def length(x):
    return np.linalg.norm(x,axis=-1)


def normal_rows(x):
    return x/np.maximum(length(x)[...,None],1e-30)


def atomic_npz(path,**data):
    tmp=path.with_suffix(".tmp")
    with tmp.open("wb") as f:np.savez_compressed(f,**data)
    tmp.replace(path)


class Projector:
    def __init__(self,soft):
        self.soft=soft
    def points(self,x,normal):
        y=x.copy();lam=np.zeros(len(y));dual=y+.24*normal
        K=np.zeros((len(x),4,4));K[:,3,3]=0.
        for iteration in range(12):
            h,g,H,dual=self.soft(y,dual)
            r=y-x+lam[:,None]*g
            residual=np.maximum(abs(h),length(r))
            if residual.max()<8e-7:break
            K[:,:3,:3]=np.eye(3)+lam[:,None,None]*H
            K[:,3,:3]=K[:,:3,3]=g
            step=np.linalg.solve(K,np.c_[r,h][...,None])[...,0]
            damping=np.minimum(1.,.035/np.maximum(length(step[:,:3]),1e-15))
            damping[residual<7e-8]=0.
            y-=damping[:,None]*step[:,:3];lam-=damping*step[:,3]
        else:
            h,g,H,dual=self.soft(y,dual);r=y-x+lam[:,None]*g
            residual=np.maximum(abs(h),length(r))
        if np.max(residual)>3e-6 or np.max(length(y-x))>.047 or np.min(length(g))<.30:
            raise ArithmeticError("Native-to-entropy normal projection failed its physical residual or known tube check")
        return y,normal_rows(g),residual,length(y-x)

    def all(self,p,f,out,save):
        tri=np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]])
        normals=np.zeros_like(p)
        for j in range(3):np.add.at(normals,f[:,j],tri)
        normals=normal_rows(normals)
        target=out/"projected_native_vertices.npz"
        signature=ADDR["native"]+"-"+ADDR["regular"]+"-"+ADDR["degree"]
        if target.exists():
            with np.load(target,allow_pickle=False) as z:
                if str(z["signature"])!=signature or not np.array_equal(z["faces"],f):
                    raise ValueError("The partial projection comes from another physical complex")
                y=z["y"];n=z["normal"];rr=z["residual"];d=z["distance"];done=int(z["done"])
            if not 0<=done<=len(p) or y.shape!=p.shape or n.shape!=p.shape:
                raise ValueError("Invalid partial projection dimensions")
        else:
            y,n=np.zeros_like(p),np.zeros_like(p);rr,d=np.zeros(len(p)),np.zeros(len(p));done=0
        while done<len(p):
            end=min(len(p),done+768)
            y[done:end],n[done:end],rr[done:end],d[done:end]=self.points(p[done:end],normals[done:end])
            done=end
            atomic_npz(target,signature=np.array(signature),faces=f,y=y,normal=n,residual=rr,distance=d,done=done)
            save(dict(projected_vertices=done,native_vertices=len(p),maximum_kkt_residual=float(rr[:done].max()),
                      maximum_normal_shift=float(d[:done].max())))
        return y,n,target


class Collar:
    def __init__(self,fr,soft,rim,trueframe):
        self.fr=fr;self.soft=soft;self.trueframe=trueframe
        # Cache the quarter propagators once for arbitrary newly chosen rim addresses.
        self.integrator=Integrator(trueframe.data,30)
        self.active_piece={};self.starts=[];M=self.integrator.eye
        for piece in trueframe.data.pieces:
            if piece not in self.active_piece:
                polys,tail=self.integrator.increments(piece,trueframe.root,trueframe.ids,False)
                self.active_piece[piece]=(polys[0],tail)
            poly,tail=self.active_piece[piece];self.starts.append(M)
            M=M*self.integrator.apply(poly,directed.aq(1),tail)
        self.quarter_end=M
        self.grid=np.arange(4096)*fr.L/4096
        self.tree=cKDTree(fr.spl(self.grid)[:,0])
        self.zseed={}
        with np.load(rim,allow_pickle=False) as z:
            for side in (-1,1):
                q=np.flatnonzero(z["u"]==side*W);order=np.argsort(z["s"][q]);ids=q[order]
                s=z["s"][ids];h=z["z"][ids]
                if len(s)!=72:raise ValueError("The new genuine outer rim has different material stations")
                self.zseed[side]=(s[0],CubicSpline(np.r_[s,s[0]+fr.L],np.r_[h,h[0]],bc_type="periodic"))
    def coordinates(self,p):
        dist,k=self.tree.query(p);s=self.grid[k].copy();near=dist<.145
        # Only the true small normal tube is used to recognize the modified annulus.
        # Larger distances give a positive exterior level, not a global Frenet parametrization.
        ids=np.flatnonzero(near);u=np.zeros(len(s));z=np.zeros(len(s));aerr=np.zeros(len(s))
        if len(ids):
            q=p[ids];v=s[ids]
            for _ in range(7):
                X=self.fr.spl(v)[:,0];T=self.fr.spl(v,1)[:,0];T1=self.fr.spl(v,2)[:,0]
                den=dot(T,T)-dot(q-X,T1)
                if den.min()<.3:raise ArithmeticError("A near-axis stationary projection left the small true curvature domain")
                v=(v+np.clip(dot(q-X,T)/den,-.004,.004))%self.fr.L
            gam,B,N=np.moveaxis(self.fr.spl(v),1,0);offset=q-gam
            b=dot(offset,B);n=dot(offset,N);bb=dot(B,B);bn=dot(B,N);nn=dot(N,N);det=bb*nn-bn*bn
            u[ids]=(b*nn-bn*n)/det;z[ids]=(bb*n-bn*b)/det;s[ids]=v
            aerr[ids]=length(offset-u[ids,None]*B-z[ids,None]*N)
        value=np.maximum(abs(u)-W,abs(z)-DEPTH)
        value[~near]=np.maximum(dist[~near]-.12,.01)
        return value,s,u,z,aerr
    def true_rim(self,s,side):
        # The cloud spline selects stations. These final physical rim addresses use the
        # certified Hermite root and its local Frenet Taylor enclosures at those actual stations.
        ps=[];ns=[];maxP=maxN=protected_control=0.
        for value,sign in zip(s,side,strict=True):
            t=(Frac.from_float(float(value))/self.trueframe.h)%4
            _,q=fold(t)
            j=min(self.trueframe.n-1,int(q*self.trueframe.n));piece=self.trueframe.data.pieces[j]
            coeff,tail=self.active_piece[piece]
            m=self.starts[j]*self.integrator.apply(coeff,directed.aq(q*self.trueframe.n-j),tail)
            gam,T,N,B=TrueCurve(self.quarter_end,{q:m}).frame(t)
            p=directed.add(gam,directed.mul(directed.aq(int(sign)*Frac(11,100)),B))
            pm=directed.mid(p);nm=directed.mid(N);ps.append(pm);ns.append(nm)
            def radius(v):
                return float(sum(max(abs(directed.lo(k)-Frac.from_float(float(k.mid()))),
                                     abs(directed.hi(k)-Frac.from_float(float(k.mid()))))**2 for k in v))**.5
            maxP=max(maxP,radius(p));maxN=max(maxN,radius(N))
            tv,nv,bv=(directed.mid(a) for a in (T,N,B))
            for v in (-.015,0.,.015):
                tangent=tv-v*nv
                protected_control=max(protected_control,abs(np.dot(tangent,tangent)-(1+v*v)),
                                      abs(np.dot(tangent,bv)),abs(np.dot(bv,bv)-1))
        P=np.asarray(ps);N=np.asarray(ns);h=np.empty(len(s))
        for e in (-1,1):
            take=side==e;s0,func=self.zseed[e];h[take]=func((s[take]-s0)%self.fr.L+s0)
        y=P+h[:,None]*N;dual=y+.27*N
        for _ in range(10):
            V,g,_,dual=self.soft(y,dual)
            if np.max(abs(V))<2e-10:break
            den=dot(N,g)
            if np.min(den)<.24:raise ArithmeticError("Frozen-cloud outer root lost transversality")
            h-=V/den;y=P+h[:,None]*N
        else:raise ArithmeticError("Unresolved exact-target physical rim")
        if np.max(abs(h))>=DEPTH:raise ArithmeticError("Outer geometry outside the known normal tube")
        return y,normal_rows(g),dict(entropy_root_residual=float(np.max(abs(V))),
            maximum_directed_P_halfwidth_euclidean_display=float(maxP),maximum_directed_N_halfwidth_euclidean_display=float(maxN),
            true_Frenet_midpoint_protected_Gram_error=float(protected_control),true_protected_Gram_error_by_identity=0.,
            geometry_scope="Rim stations are proposals from the stored native and cloud, followed by direct order-30 interval Hermite propagation on the original certified closure box. Entropy roots and polygonal faces are floating.")


def loops(edges):
    adj=defaultdict(list)
    for a,b in edges:adj[a].append(b);adj[b].append(a)
    if any(len(v)!=2 for v in adj.values()):raise ArithmeticError("An exterior boundary is not a simple abstract cycle")
    todo=set(adj);out=[]
    while todo:
        a=min(todo);j=a;last=None;cycle=[]
        while j in todo:
            todo.remove(j);cycle.append(j)
            k=adj[j][0] if adj[j][0]!=last else adj[j][1];last,j=j,k
        if j!=a:raise ArithmeticError("Exterior boundary walk did not close")
        out.append(np.array(cycle,int))
    return out


def cut_world(y,n,f,collar):
    phi,s,u,z,e=collar.coordinates(y)
    if np.any(phi==0):raise ArithmeticError("A cutting vertex lies on the zero level; refine the labelled complex")
    all_edge=np.sort(np.concatenate((f[:,[0,1]],f[:,[1,2]],f[:,[2,0]])),axis=1)
    edge=np.unique(all_edge,axis=0)
    cross=edge[(phi[edge[:,0]]>=0)!=(phi[edge[:,1]]>=0)]
    if len(cross)<10:raise ArithmeticError("Missing physical rim edges")
    # Bisect the projected-vertex physical chord to propose an arclength position.
    # Final coordinates are evaluated on the addressed analytic outer graph at that material station.
    left=np.zeros(len(cross));right=np.ones(len(cross));a,b=y[cross[:,0]],y[cross[:,1]]
    side0=phi[cross[:,0]]>=0
    for _ in range(23):
        mid=(left+right)/2;val,*_=collar.coordinates(a+mid[:,None]*(b-a))
        same=(val>=0)==side0;left=np.where(same,mid,left);right=np.where(same,right,mid)
    proposal=a+((left+right)/2)[:,None]*(b-a)
    _,sr,ur,zr,_=collar.coordinates(proposal);sign=np.sign(ur).astype(int)
    if np.min(abs(ur))<.8*W or max(abs(zr))>=.99*DEPTH:
        raise ArithmeticError("A cut edge proposed a side of the normal cylinder away from either physical rim")
    yr,nr,err=collar.true_rim(sr,sign)
    new=np.vstack((y,yr));newn=np.vstack((n,nr));edge_id={tuple(row):len(y)+j for j,row in enumerate(cross)}
    faces=[]
    for tri in f:
        poly=[]
        for a,b in zip(tri,np.roll(tri,-1),strict=True):
            if phi[a]>=0:poly.append(int(a))
            if (phi[a]>=0)!=(phi[b]>=0):poly.append(edge_id[min(a,b),max(a,b)])
        for j in range(1,len(poly)-1):faces.append((poly[0],poly[j],poly[j+1]))
    fs=np.asarray(faces,int);used=np.unique(fs);inverse=np.full(len(new),-1,int);inverse[used]=np.arange(len(used))
    fs=inverse[fs];P=new[used];N=newn[used]
    tags=np.r_[np.zeros(len(y),int),sign][used];labels=np.r_[np.zeros(len(y)),sr][used]
    E,cnt=np.unique(np.sort(np.concatenate([fs[:,[0,1]],fs[:,[1,2]],fs[:,[2,0]]]),axis=1),axis=0,return_counts=True)
    if np.max(cnt)>2 or len(P)-len(E)+len(fs)!=0:raise ArithmeticError("The cut triangulation fails its annulus topology")
    boundary=loops(E[cnt==1])
    boundary_indices=set(map(int,E[cnt==1].ravel()))
    # Every oriented triangle contributes one directed edge in each vertex link.
    # An interior link is a single cycle and a boundary link is a single path.
    stars=[{} for _ in P]
    for a,b,c in fs:
        for i,j,k in ((a,b,c),(b,c,a),(c,a,b)):
            if i==j or j==k or k==i or j in stars[i]:
                raise ArithmeticError("Repeated simplex or inconsistent directed physical vertex link")
            stars[i][j]=k
    for i,follower in enumerate(stars):
        heads=set(follower.values());tails=set(follower)
        if not tails or len(heads)!=len(tails):
            raise ArithmeticError("A physical vertex link branches")
        start=tails-heads;finish=heads-tails
        if i in boundary_indices:
            if len(start)!=1 or len(finish)!=1:
                raise ArithmeticError("A physical rim has an incorrect link")
            u=next(iter(start));last=next(iter(finish))
        else:
            if start or finish:raise ArithmeticError("An interior physical vertex has an open link")
            u=last=next(iter(tails))
        seen=set()
        while u in follower and u not in seen:
            seen.add(u);u=follower[u]
        if u!=last or len(seen)!=len(tails):
            raise ArithmeticError("A physical vertex link is disconnected")
    if len(boundary)!=2 or sorted(int(tags[k[0]]) for k in boundary)!=[-1,1]:raise ArithmeticError("The actual outer rings do not bound one two-rim component")
    csr=coo_matrix((np.ones(len(E)),(E[:,0],E[:,1])),shape=(len(P),len(P))).tocsr()
    if connected_components(csr,directed=False,return_labels=False)!=1:raise ArithmeticError("Disconnected physical exterior")
    minstep=np.inf;maxstep=0.;wind=[];negative=[]
    for k in boundary:
        if np.any(tags[k]!=tags[k[0]]):raise ArithmeticError("One boundary uses both genuine rim signs")
        advances=(np.roll(labels[k],-1)-labels[k]+collar.fr.L/2)%collar.fr.L-collar.fr.L/2
        winding=int(np.rint(np.sum(advances)/collar.fr.L))
        if abs(winding)!=1:raise ArithmeticError("A claimed true rim sequence has incorrect degree")
        wind.append(winding);advance=winding*advances
        minstep=min(minstep,float(advance.min()));maxstep=max(maxstep,float(advance.max()))
        negative.append(int(np.sum(advance<=0)))
    allsame=np.all(phi[f]>=0,axis=1)|np.all(phi[f]<0,axis=1)
    tri_centers=y[f[allsame]].mean(axis=1);v0=phi[f[allsame,0]]>=0
    other=collar.coordinates(tri_centers)[0]>=0;center_defects=int(np.sum(v0!=other))
    diag=dict(raw_vertices=len(y),exterior_vertices=len(P),exterior_faces=len(fs),physical_rim_sizes=[len(k) for k in boundary],
       projected_chord_to_analytic_rim_max=float(np.max(length(yr-proposal))),outer_rim_error_account=err,
       maximum_frenet_coordinate_residual=float(e.max()),rim_oriented_degrees=wind,
       all_vertex_links_are_single_oriented_paths_or_cycles=True,minimum_rim_arclength_increment=minstep,maximum_rim_arclength_increment=maxstep,nonmonotone_rim_edges=negative,
       same_sign_centroid_discrepancies=center_defects)
    return P,N,fs,tags,labels,diag

def finite_geometry(P,N,f):
    xyz=P[f];a=xyz[:,1]-xyz[:,0];b=xyz[:,2]-xyz[:,0]
    facevec=np.cross(a,b);twice=length(facevec)
    if min(twice)<1e-19:raise ArithmeticError("Collapsed physical exterior face")
    face_n=facevec/twice[:,None]
    alignment=dot(face_n,normal_rows(N[f].sum(axis=1)))
    grad=np.stack([np.cross(face_n,xyz[:,(k+2)%3]-xyz[:,(k+1)%3])/twice[:,None] for k in range(3)],axis=1)
    return twice/2,face_n,grad,alignment


def refine_boundary(y,n,f,collar,project):
    phi=collar.coordinates(y)[0]
    reach=((np.min(phi[f],axis=1)<0)&(np.max(phi[f],axis=1)>=0))
    gap=phi[f].mean(axis=1)
    test=np.abs(gap)<.065
    good=np.ones(len(f),bool);good[test]=(collar.coordinates(y[f[test]].mean(axis=1))[0]>=0)==(gap[test]>=0)
    marked=np.flatnonzero(reach|(~good))
    edges=np.unique(np.sort(np.concatenate([f[marked][:,[0,1]],f[marked][:,[1,2]],f[marked][:,[2,0]]]),axis=1),axis=0)
    mids={tuple(k):len(y)+j for j,k in enumerate(edges)}
    rhs=[tuple(tri) for tri in f]
    touched=[j for j,tri in enumerate(rhs) if any(tuple(sorted((int(tri[k]),int(tri[(k+1)%3])))) in mids for k in range(3))]
    propose=np.vstack((y[edges].mean(axis=1),y[f[touched]].mean(axis=1)))
    n0=normal_rows(np.vstack((n[edges].sum(axis=1),n[f[touched]].sum(axis=1))))
    xyz,normal,_,dist=project.points(propose,n0)
    center={j:len(y)+len(edges)+l for l,j in enumerate(touched)};new=[]
    for j,tri in enumerate(rhs):
        if j not in center:new.append(tri);continue
        poly=[]
        for a,b in zip(tri,np.roll(tri,-1),strict=True):
            poly.append(int(a));m=mids.get(tuple(sorted((int(a),int(b)))))
            if m is not None:poly.append(m)
        new.extend((center[j],a,b) for a,b in zip(poly,np.roll(poly,-1),strict=True))
    return np.vstack((y,xyz)),np.vstack((n,normal)),np.asarray(new,int),dict(refined_faces=len(touched),new_analytic_points=len(xyz),
                max_new_projection_distance=float(dist.max()))


def harmonic(P,N,f,tags):
    area,fn,grad,alignment=finite_geometry(P,N,f)
    vals=area[:,None,None]*np.einsum("tki,tji->tkj",grad,grad)
    rows=np.broadcast_to(f[:,:,None],vals.shape);cols=np.broadcast_to(f[:,None,:],vals.shape)
    K=coo_matrix((vals.ravel(),(rows.ravel(),cols.ravel())),shape=(len(P),len(P))).tocsr()
    H=np.zeros(len(P));H[tags<0]=1.;free=np.flatnonzero(tags==0)
    H[free]=spsolve(K[free][:,free],-(K@H)[free])
    if not np.all(np.isfinite(H)):raise ArithmeticError("Singular actual exterior Dirichlet form")
    gradH=np.einsum("tj,tji->ti",H[f],grad)
    Q=dot(gradH,gradH);cap=float(np.sum(area*Q));flux=K@H
    cutcount=np.zeros(len(P),int);ties=0
    for j in range(3):
        v=f[:,j];left=H[f[:,(j+1)%3]]-H[v];right=H[f[:,(j+2)%3]]-H[v]
        np.add.at(cutcount,v,(left*right<0).astype(int))
        ties+=int(np.sum((left==0)&(tags[v]==0)))
    bad=int(np.sum(cutcount[free]!=2))
    finite_regular=not ties and not bad and np.all((H[free]>0)&(H[free]<1))
    diag=dict(capacity=cap,maximum_free_residual=float(np.max(abs(flux[free]))),boundary_fluxes=[
        float(flux[tags>0].sum()),float(flux[tags<0].sum())],finite_H_range=[float(H.min()),float(H.max())],
        all_face_Q_range=[float(Q.min()),float(Q.max())],all_interior_nodal_fan_irregularities=bad,
        exactly_tied_interior_edges=ties,all_regular_levels_single_cycle_by_PL_link_check=bool(finite_regular),
        minimum_face_normal_alignment=float(alignment.min()),minimum_area=float(area.min()))
    return H,gradH,fn,area,diag


def capacity_curve(H,f,g2,area):
    h=np.sort(H[f],axis=1);a,b,c=h.T;total=np.unique(H)
    delta=np.zeros(len(total));valid=(a<b)&(b<c);flats=(a==c)
    # At a boundary-level double node the hat is one-sided and may jump at 0/1.
    # Report just the all-distinct contribution to the sweep if an interior repeated edge occurs.
    stable=(a<c)&~flats
    roof=np.zeros(len(f));roof[stable]=2*area[stable]*g2[stable]/(c[stable]-a[stable])
    for left,right,v in [(a,b,roof),(b,c,-roof)]:
        keep=right>left;sl=v[keep]/(right[keep]-left[keep])
        np.add.at(delta,np.searchsorted(total,left[keep]),sl);np.add.at(delta,np.searchsorted(total,right[keep]),-sl)
    jumps=np.zeros(len(total));start=(a==b)&(b<c);end=(a<b)&(b==c)
    np.add.at(jumps,np.searchsorted(total,b[start]),roof[start]);np.add.at(jumps,np.searchsorted(total,b[end]),-roof[end])
    slope=np.cumsum(delta)[:-1]
    begin=np.cumsum(jumps)[:-1]+np.r_[0.,np.cumsum(slope*np.diff(total))[:-1]]
    finish=begin+slope*np.diff(total);validrow=(total[:-1]>=0)&(total[1:]<=1)
    if not np.any(validrow):return {}
    return dict(distinct_level_intervals=int(np.sum(validrow)),capacity_across_all_regular_PL_levels=[
        float(min(begin[validrow].min(),finish[validrow].min())),float(max(begin[validrow].max(),finish[validrow].max()))],
        repeated_interior_height_edges=int(np.sum((~valid)&(a>0)&(c<1))),
        zero_height_faces=int(np.sum(flats)))


def one_level(h,H,f,P,gr,fn,phase):
    while np.any(H==h):h=np.nextafter(h,1.)
    active=np.flatnonzero((np.min(H[f],axis=1)<h)&(np.max(H[f],axis=1)>h))
    table={};edge={}
    def point(a,b):
        k=(min(a,b),max(a,b))
        if k not in edge:
            vector=(P[b]-P[a])/(H[b]-H[a]);edge[k]=(P[a]+(h-H[a])*vector,vector)
        return k
    for j in active:
        verts=f[j];segments=[]
        for k in range(3):
            a,b=verts[k],verts[(k+1)%3]
            if (H[a]<h)!=(H[b]<h):segments.append(point(a,b))
        if len(segments)!=2:raise ArithmeticError("Nonregular finite harmonic section")
        a,b=segments
        if np.dot(edge[b][0]-edge[a][0],np.cross(fn[j],gr[j]))<0:a,b=b,a
        if a in table:raise ArithmeticError("Inconsistent oriented edge in a finite harmonic level")
        table[a]=(b,j)
    loops_found=[];remaining=set(table)
    while remaining:
        k=min(remaining);first=k;ids=[];s0=[];v0=[];s1=[];v1=[]
        while k in remaining:
            remaining.remove(k);other,j=table[k];ids.append(j);s0.append(edge[k][0]);v0.append(edge[k][1])
            s1.append(edge[other][0]);v1.append(edge[other][1]);k=other
        if k!=first:raise ArithmeticError("Finite level cycle does not close")
        loops_found.append((np.asarray(ids),np.asarray(s0),np.asarray(s1),np.asarray(v0),np.asarray(v1)))
    if len(loops_found)!=1:return dict(H=h,component_count=len(loops_found),complete_single_leaf=False),{}
    ids,a,b,ap,bp=loops_found[0];line=b-a;ds=length(line);unit=line/ds[:,None]
    mag=length(gr[ids]);j=ds*mag;dj=mag*dot(unit,bp-ap)
    A=j.sum();At=dj.sum();p=np.r_[0.,np.cumsum(j)[:-1]]/A
    base=mag*dot(unit,ap)-np.r_[0.,np.cumsum(dj)[:-1]]
    q=2*np.log(mag)
    # A*C on each face equals base(face) + p*A'. Both segment-parameter terms cancel.
    ends=np.r_[p[1:],1.];allmax=macro=harm=harm_macro=0.;coarsepair=None
    for i,(lo,hi) in enumerate(zip(p,ends,strict=True)):
        for wrap in (0,1):
            left=np.maximum(0.,p+wrap-hi);right=np.minimum(phase,ends+wrap-lo)
            ok=right>left
            if not np.any(ok):continue
            idx=np.flatnonzero(ok);dq=abs(q[idx]-q[i])
            d=base[idx]-base[i]-wrap*At
            ext=np.maximum(abs(d+At*left[idx]),abs(d+At*right[idx]))
            value=dq+2*np.arcsinh(ext/2)
            k=int(np.argmax(value))
            if value[k]>allmax:
                allmax=float(value[k]);coarsepair=[int(ids[i]),int(ids[idx[k]])]
            harm=max(harm,float(dq.max()))
            inside=(p[idx]+wrap-hi<phase)&(ends[idx]+wrap-lo>phase)
            if np.any(inside):
                macro=max(macro,float(np.max(dq[inside]+2*np.arcsinh(abs(d[inside]+At*phase)/2))))
                harm_macro=max(harm_macro,float(np.max(dq[inside])))
    info=dict(H=h,component_count=1,complete_single_leaf=True,segments=len(ids),flux=float(A),flux_rate=float(At),
        full_leaf_logQ_osc=float(q.max()-q.min()),requested_PL_log_Gram_sup=allmax,
        macro_PL_log_Gram_sup=macro,requested_harmonic_Q_only_log_sup=harm,macro_harmonic_Q_only_log_sup=harm_macro,
        all_phase_Q_range=[float(np.exp(q.min())),float(np.exp(q.max()))],largest_PL_pair=coarsepair)
    return info,dict(faces=ids,p_left=p,logQ=q,AC_intercept=base,flux_rate=At,level=h)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in (*ADDR,"output"):ap.add_argument("--"+k,required=True,type=Path)
    ap.add_argument("--resume-projection",type=Path);ap.add_argument("--resume-sha")
    ap.add_argument("--boundary-refinements",type=int,default=1)
    a=ap.parse_args();out=a.output;out.mkdir(parents=True,exist_ok=True);start=time.perf_counter_ns()
    if any(digest(getattr(a,k))!=v for k,v in ADDR.items()):raise ValueError("An actual parent archive changed")
    if not 0<=a.boundary_refinements<=2:raise ValueError("Invalid local refinement budget")
    deg,graft,wide=(json.loads(k.read_bytes()) for k in (a.degree,a.graft,a.wide))
    if (not deg["certified_complete_degree_one_normal_graph"] or deg["covered_faces"]!=deg["total_faces"] or
        wide["state"]["sha256"]!=ADDR["rim"] or wide["input_addresses"]["regular"]!=ADDR["regular"] or
        graft["new_weight_regular_geometry"]["state_sha256"]!=ADDR["regular"]):raise ValueError("Wrong physical torus registration")
    with np.load(a.native,allow_pickle=False) as z:p=z["p"];f=z["f"]
    with np.load(a.finite,allow_pickle=False) as z:centers=z["centers"]
    with np.load(a.regular,allow_pickle=False) as z:
        if str(z["finite_parent_sha256"])!=ADDR["finite"]:raise ValueError("Power sites do not match the certified analytic body")
        radii=z["squared_radii"]
    ctx.prec=152
    actual_frame=directed.Frame({"hermite-spec":a.spec,"core-return":a.core,"cloud":a.cloud,
                                 "finite-archive":a.finite},json.loads(a.core.read_bytes()))
    fr=Frames(a.cloud);soft=Soft(centers,radii,1e-8);proj=Projector(soft);col=Collar(fr,soft,a.rim,actual_frame)
    log=dict(inputs=ADDR,status="entered",cut_stages=[],source_sha256=digest(Path(__file__)))
    def save(update=None):
        if update:log.update(update)
        log["science_ns"]=time.perf_counter_ns()-start
        temp=out/"return.tmp";temp.write_text(json.dumps(log,allow_nan=False,separators=(",",":"))+"\n");temp.replace(out/"return.json")
    save()
    try:
        if a.resume_projection:
            if not a.resume_sha or digest(a.resume_projection)!=a.resume_sha:raise ValueError("Unauthenticated projection checkpoint")
            dst=out/"projected_native_vertices.npz"
            if a.resume_projection.resolve()!=dst.resolve():dst.write_bytes(a.resume_projection.read_bytes())
        y,n,path=proj.all(p,f,out,save)
        log["actual_projection_checkpoint"]=dict(name=path.name,sha256=digest(path),bytes=path.stat().st_size)
        save()
        for level in range(a.boundary_refinements+1):
            try:
                P,N,fs,tags,labels,diag=cut_world(y,n,f,col)
                area,fn,grad,align=finite_geometry(P,N,fs)
            except ArithmeticError as cut_error:
                diag=dict(level=level,cut_error=str(cut_error),input_vertices=len(y),input_faces=len(f))
                log["cut_stages"].append(diag);save()
                if level<a.boundary_refinements:
                    y,n,f,rr=refine_boundary(y,n,f,col,proj);diag["local_refinement"]=rr;save()
                    continue
                log["status"]="held at exterior cutting; the complete entropy normal projection remains saved"
                save();print("WHOLE_ANALYTIC_EXTERIOR_HELD "+json.dumps(diag),flush=True);return
            diag.update(level=level,reversed_or_tangent_faces=int(np.sum(align<=0)),minimum_alignment=float(align.min()))
            log["cut_stages"].append(diag);save()
            if (not diag["same_sign_centroid_discrepancies"] and not max(diag["nonmonotone_rim_edges"])
                and diag["reversed_or_tangent_faces"]==0):break
            if level<a.boundary_refinements:
                y,n,f,rr=refine_boundary(y,n,f,col,proj);diag["local_refinement"]=rr;save()
        mesh=out/"actual_analytic_exterior_mesh.npz"
        atomic_npz(mesh,p=P,normal=N,f=fs,tags=tags,rim_material_s=labels,parents=np.array(list(ADDR.values())))
        log["physical_exterior"]=dict(name=mesh.name,sha256=digest(mesh),bytes=mesh.stat().st_size)
        if (diag["same_sign_centroid_discrepancies"] or max(diag["nonmonotone_rim_edges"]) or diag["reversed_or_tangent_faces"]):
            log["status"]="held at actual exterior triangulation with complete physical checkpoint";save()
            print("WHOLE_ANALYTIC_EXTERIOR_HELD "+json.dumps(diag),flush=True);return
        H,g,fn,area,hd=harmonic(P,N,fs,tags)
        hd.update(capacity_curve(H,fs,dot(g,g),area));log["harmonic"]=hd
        path=out/"actual_exterior_harmonic_measure.npz"
        atomic_npz(path,H=H,gradH=g,face_normal=fn,p=P,f=fs,tags=tags,rim_material_s=labels,complete_node_count=len(P))
        log["harmonic_state"]=dict(name=path.name,sha256=digest(path),bytes=path.stat().st_size);save()
        phase=float(2351055684150053/2251799813685248)/fr.L
        levels=[.02,.05,.10,.15,.20,.25,.30,.35,.40,.45,.50,.55,.60,.65,.70,.75,.80,.85,.90,.95,.98]
        log["levels"]=[];states={}
        for j,h in enumerate(levels):
            row,data=one_level(h,H,fs,P,g,fn,phase)
            log["levels"].append(row)
            for key,v in data.items():states[str(j)+"_"+key]=v
            save()
        path=out/"actual_full_exterior_leaf_sections.npz";atomic_npz(path,**states)
        log["phase_sections_state"]=dict(name=path.name,sha256=digest(path),bytes=path.stat().st_size)
        log["scope"]="Full original exterior physical data and approximate exact-target rim labels. No prior harmonic or 22-bump fit is rerun. Dirichlet and leaf readings use a projected chord mesh. Smooth-exterior harmonic flow has zero continuum shear in the harmonic middle, while actual PL gradients and flux may jump. No smooth all-space error or finished common metric is certified."
        log["status"]="completed full physical exterior Dirichlet and finite all-phase leaf readings";save()
        print("WHOLE_ANALYTIC_EXTERIOR_RETURN "+json.dumps({k:log[k] for k in ("cut_stages","harmonic","levels","physical_exterior","harmonic_state","phase_sections_state")}),flush=True)
    except Exception as exc:
        log["status"]="partial";log["error"]=repr(exc);save();raise


if __name__=="__main__":
    main()
