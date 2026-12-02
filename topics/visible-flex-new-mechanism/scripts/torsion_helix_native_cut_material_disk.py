"""Cut one actual embedded Cartesian skin along the closed marked core and construct a positive disk parameterization."""
import os
for name in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[name]=os.environ.get('TORUS_BLAS_THREADS','1')
import argparse
import json
from pathlib import Path
from fractions import Fraction as Q
import time
import tempfile
import numpy as np
from scipy import sparse
from scipy.sparse.csgraph import connected_components,dijkstra
from scipy.sparse.linalg import splu
from scipy.spatial import cKDTree
from torsion_helix_physical_halfturn_carrier_fit import Core,sha
from torsion_helix_skin_cartesian_surface import extract,quality
from torsion_helix_skin_full_material_equation import Native
from torsion_helix_true_band_minimax import json_safe


FAILED_STATE='7cb4dbc8729ed61cce23ec55bdf5471df8d2edd0575aa09acc4bf865113af007'


def edge_data(f):
    directed=np.stack((f,np.roll(f,-1,axis=1)),axis=2).reshape(-1,2)
    edges,idx,count=np.unique(np.sort(directed,axis=1),axis=0,return_inverse=True,return_counts=True)
    return directed,edges,idx,count


def graph(n,edges,weights=None):
    if weights is None:weights=np.ones(len(edges))
    return sparse.coo_matrix((np.r_[weights,weights],(np.r_[edges[:,0],edges[:,1]],np.r_[edges[:,1],edges[:,0]])),shape=(n,n)).tocsr()


def cycles(edges):
    neigh={}
    for ai,bi in edges:
        a,b=int(ai),int(bi);neigh.setdefault(a,[]).append(b);neigh.setdefault(b,[]).append(a)
    if any(len(n)!=2 for n in neigh.values()):raise ArithmeticError('Boundary or contour has a noncyclic vertex')
    todo=set(neigh);out=[]
    while todo:
        cur=min(todo);prev=-1;row=[]
        while cur in todo:
            row.append(cur);todo.remove(cur);a,b=neigh[cur];prev,cur=cur,(a if a!=prev else b)
        if cur!=row[0]:raise ArithmeticError('Boundary loop returned to the wrong component')
        out.append(np.array(row,int))
    return out


def audit(p,f):
    d,e,ids,ct=edge_data(f);boundary=e[ct==1]
    if np.any(ct>2):raise ArithmeticError('A mesh edge has more than two incident faces')
    sign=np.where(d[:,0]<d[:,1],1,-1);inc=np.bincount(ids,weights=sign,minlength=len(e))
    if np.any(inc[ct==2]!=0):raise ArithmeticError('Neighboring physical triangles disagree in orientation')
    nr=connected_components(graph(len(p),e),directed=False,return_labels=False)
    area=np.linalg.norm(np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]]),axis=1)
    if len(np.unique(f))!=len(p) or np.min(area)<=0:raise ArithmeticError('Degenerate or unused physical mesh vertex')
    loop=cycles(boundary)
    return dict(vertices=len(p),faces=len(f),edges=len(e),components=int(nr),euler=len(p)-len(e)+len(f),
                boundary_loops=len(loop),boundary_sizes=[len(v) for v in loop],minimum_physical_double_area=float(area.min())),e,loop


class Marks:
    def __init__(self,core):
        self.c=core;self.count=4096;self.angles=np.arange(self.count)*core.L/self.count
        g,_=core.frames(self.angles);self.tree=cKDTree(g)
    def project(self,p):
        dis,i=self.tree.query(p);s=self.angles[i].copy();use=(dis<.3)
        for _ in range(3):
            q,F=self.c.frames(s);k,_=self.c.curvature(s);d=p-q
            num=np.einsum('ij,ij->i',d,F[:,:,0]);den=1-k*np.einsum('ij,ij->i',d,F[:,:,1])
            s+=np.where(use,np.clip(num/np.maximum(.25,den),-.015,.015),0.)
        q,F=self.c.frames(s);d=p-q
        return s%self.c.L,np.einsum('ij,ij->i',d,F[:,:,2]),np.linalg.norm(d,axis=1)


def cut_core(p,f,marks):
    L=marks.c.L;s0,u,_=marks.project(p);tiny=1.e-12
    u=np.where(abs(u)<tiny,np.where(u<0,-tiny,tiny),u);sg=u>0
    direct,edges,ix,ct=edge_data(f);ix=ix.reshape(-1,3)
    if np.any(ct!=2):raise ArithmeticError('Expected the complete closed physical skin')
    cross=sg[edges[:,0]]!=sg[edges[:,1]];mapid=np.full(len(edges),-1,int);mapid[cross]=np.arange(cross.sum())
    ed=edges[cross];t=u[ed[:,0]]/(u[ed[:,0]]-u[ed[:,1]])
    roots=(1-t[:,None])*p[ed[:,0]]+t[:,None]*p[ed[:,1]]
    cf=mapid[ix];mask=(cf>=0).sum(axis=1);co=cf[mask==2]
    if np.any((mask!=0)&(mask!=2)):raise ArithmeticError('Invalid shared-edge level contour')
    segments=np.sort(co,axis=1)[:,1:]
    loops=cycles(segments);sr,_,dist=marks.project(roots);options=[]
    for z in loops:
        ds=(np.roll(sr[z],-1)-sr[z]+L/2)%L-L/2;wind=int(round(ds.sum()/L))
        options.append(dict(size=len(z),winding=wind,max_core_gap=float(dist[z].max()),mean_core_gap=float(dist[z].mean())))
    eligible=[i for i,x in enumerate(options) if abs(x['winding'])==1]
    if not eligible:raise ArithmeticError('None of the actual level loops winds once along the true core')
    pick=min(eligible,key=lambda i:(options[i]['max_core_gap'],options[i]['mean_core_gap']));seq=loops[pick].copy()
    if options[pick]['winding']<0:seq=seq[::-1]
    if options[pick]['max_core_gap']>.12:raise ArithmeticError('All primitive contours lie far from the genuine material core')
    d0=abs((sr[seq]+L/2)%L-L/2);seq=np.roll(seq,-int(np.argmin(d0)))
    mid=np.full(len(roots),-1,int);mid[seq]=np.arange(len(seq));h=len(seq);n=len(p)
    pp=np.vstack((p,roots[seq],roots[seq]));ff=[]
    for face,eg in zip(f,cf):
        addressed=(eg>=0)&(mid[np.maximum(eg,0)]>=0)
        if not np.any(addressed):ff.append(face.tolist());continue
        if addressed.sum()!=2:raise ArithmeticError('The addressed contour stops in the middle of a triangle')
        for side in (0,1):
            poly=[]
            for j,a in enumerate(face):
                if int(sg[a])==side:poly.append(int(a))
                if addressed[j]:poly.append(n+side*h+int(mid[eg[j]]))
            if len(poly)==3:ff.append(poly)
            elif len(poly)==4:
                a,b,c,d=poly;one=np.array([[a,b,c],[a,c,d]]);two=np.array([[a,b,d],[b,c,d]])
                ff.extend((one if quality(pp,one).min()>=quality(pp,two).min() else two).tolist())
            else:raise ArithmeticError('Cut triangle has an invalid side polygon')
    arc=np.linalg.norm(np.roll(roots[seq],-1,axis=0)-roots[seq],axis=1);arc*=L/arc.sum()
    projection=(np.roll(sr[seq],-1)-sr[seq]+L/2)%L-L/2
    bad=projection<.15*arc
    blend=float(np.max((.15*arc[bad]-projection[bad])/(arc[bad]-projection[bad]))) if np.any(bad) else 0.
    delta=(1-blend)*projection+blend*arc;label=np.r_[0.,np.cumsum(delta[:-1])]/delta.sum()
    if np.min(delta)<=0:raise ArithmeticError('The physical longitude labels are not monotone')
    data=dict(contour_count=len(loops),primitive_choices=[options[i] for i in eligible],selected=options[pick],true_origin=float(sr[seq[0]]),
        longitudinal_blend=blend,unwrapped_true_winding=float(projection.sum()/L),
        max_true_label_adjustment=float(np.max(abs(np.r_[0.,np.cumsum(projection[:-1])]-label*L))))
    return pp,np.array(ff,int),np.arange(n,n+h),np.arange(n+h,n+2*h),label,data,ed[seq],t[seq]


def transversal(p,edges,r0,r1):
    n=len(p);bd=np.zeros(n,bool);bd[np.r_[r0,r1]]=True;start,end=int(r0[0]),int(r1[0])
    forbid=bd.copy();forbid[[start,end]]=False
    ee=edges[~(forbid[edges[:,0]]|forbid[edges[:,1]])]
    lengths=np.linalg.norm(p[ee[:,0]]-p[ee[:,1]],axis=1)
    d,par=dijkstra(graph(n,ee,lengths),indices=start,return_predecessors=True)
    if not np.isfinite(d[end]):raise ArithmeticError('No interior transverse path between the matched real rim markers')
    path=[end]
    while path[-1]!=start:
        j=int(par[path[-1]])
        if j<0 or len(path)>n:raise ArithmeticError('Invalid shortest transverse path')
        path.append(j)
    path=np.array(path[::-1],int)
    if np.any(bd[path[1:-1]]):raise ArithmeticError('The transverse cut touches another rim vertex')
    return path


def cut_path(p,f,path):
    d,e,ix,ct=edge_data(f);order=np.argsort(ix);first=np.r_[0,np.cumsum(ct)[:-1]]
    sep=set(tuple(sorted((int(a),int(b)))) for a,b in zip(path[:-1],path[1:]))
    mask=(ct==2)&np.array([tuple(t) not in sep for t in e]);I=order[first[mask]];J=order[first[mask]+1]
    if not np.array_equal(d[I],d[J,::-1]):raise ArithmeticError('A shared physical edge has inconsistent winding')
    far=lambda a:(a//3)*3+(a%3+1)%3
    cn=3*len(f);lnk=np.column_stack((np.r_[I,far(I)],np.r_[far(J),J]))
    n,new=connected_components(graph(cn,lnk),directed=False);src=np.full(n,-1,int);src[new]=f.ravel()
    if not np.array_equal(src[new],f.ravel()):raise ArithmeticError('Seam segmentation joined corners from different physical sites')
    return p[src],new.reshape(-1,3),src


def boundary_rectangle(p,f,source,r0,r1,labels,path):
    _,ed,_,ct=edge_data(f);boundary=ed[ct==1];n=len(p);uv=np.full((n,2),np.nan)
    l={int(a):float(x) for a,x in zip(r0,labels)};l.update({int(a):float(x) for a,x in zip(r1,labels)})
    zero=set(map(int,r0));one=set(map(int,r1));pidx={int(a):i for i,a in enumerate(path)}
    length=np.linalg.norm(np.diff(p[np.unique(source,return_index=True)[1]][path],axis=0),axis=1)
    # source includes every annulus vertex, which is checked before indexing.
    sc=np.r_[0.,np.cumsum(length)];sc/=sc[-1]
    se=[]
    for a,b in boundary:
        u,v=int(source[a]),int(source[b])
        if u in pidx and v in pidx and abs(pidx[u]-pidx[v])==1:se.append((int(a),int(b)))
    nei={}
    for a,b in se:nei.setdefault(a,[]).append(b);nei.setdefault(b,[]).append(a)
    bdgraph={}
    for a,b in boundary:bdgraph.setdefault(int(a),[]).append(int(b));bdgraph.setdefault(int(b),[]).append(int(a))
    starts=np.flatnonzero(source==r0[0])
    if len(starts)!=2:raise ArithmeticError('Expected two copies of the starting marked rim corner')
    for a in starts:
        bb=[i for i in bdgraph[int(a)] if source[i] in zero and source[i]!=r0[0]]
        if len(bb)!=1:raise ArithmeticError('Ambiguous orientation at the true marked lower rim')
        x=0. if source[bb[0]]==r0[1] else 1.
        if x==1. and source[bb[0]]!=r0[-1]:raise ArithmeticError('The ordered lower rim and actual boundary disagree')
        row=[int(a)];prev=-1
        while len(row)<len(path):
            nxt=[i for i in nei.get(row[-1],[]) if i!=prev]
            if len(nxt)!=1:raise ArithmeticError('The transverse seam branch is not a simple path')
            prev=row[-1];row.append(nxt[0])
        if not np.array_equal(source[row],path):raise ArithmeticError('Paired boundary copies do not share one physical seam')
        uv[row,0]=x;uv[row,1]=sc
        neighbor=[i for i in bdgraph[row[-1]] if source[i] in one and source[i]!=r1[0]]
        if len(neighbor)!=1 or source[neighbor[0]]!=(r1[1] if x==0 else r1[-1]):
            raise ArithmeticError('Longitude ordering on the upper and lower physical rims differs')
    ids=np.unique(boundary)
    for i in ids:
        j=int(source[i])
        if j in l:
            if not np.isfinite(uv[i,0]):uv[i,0]=l[j]
            uv[i,1]=0. if j in zero else 1.
    if not np.isfinite(uv[ids]).all() or np.any(np.isfinite(uv[np.setdiff1d(np.arange(n),ids)])):
        raise ArithmeticError('Incomplete rectangular boundary conditions')
    return ids,uv

def links_ok(p,f):
    _,_,src=cut_path(p,f,np.array([],int))
    return len(src)==len(p) and np.array_equal(np.sort(src),np.arange(len(p)))


def intrinsic_matrices(p,f):
    tri=p[f];u=tri[:,1]-tri[:,0];v=tri[:,2]-tri[:,0]
    cr=np.cross(u,v);d=np.linalg.norm(cr,axis=1);normal=cr/d[:,None]
    grad=np.cross(normal[:,None],np.roll(tri,-2,axis=1)-np.roll(tri,-1,axis=1))/d[:,None,None]
    local=(d/2)[:,None,None]*np.einsum('fni,fmi->fnm',grad,grad)
    ii=np.broadcast_to(f[:,:,None],local.shape).ravel();jj=np.broadcast_to(f[:,None,:],local.shape).ravel()
    stiffness=sparse.coo_matrix((local.ravel(),(ii,jj)),shape=(len(p),len(p))).tocsc()
    return stiffness,grad,d/2


def dirichlet(A,bvals,bd):
    n=A.shape[0];interior=np.setdiff1d(np.arange(n),bd);out=bvals.copy()
    lu=splu(A[interior][:,interior].tocsc())
    out[interior]=lu.solve(-A[interior][:,bd]@out[bd])
    rr=A@out
    return out,float(np.max(abs(rr[interior])))


def harmonic_measure(p,f,rb,rt):
    A,g,areas=intrinsic_matrices(p,f);vals=np.zeros(len(p));vals[rt]=1.
    H,res=dirichlet(A,vals,np.r_[rb,rt]);flow=A@H;grad=np.einsum('fi,fij->fj',H[f],g);speed=np.linalg.norm(grad,axis=1)
    boundary_energy=float(H@flow);rows=[]
    for h in np.arange(1,24)/24:
        ids=(H[f].min(axis=1)<=h)&(H[f].max(axis=1)>=h);sp=speed[ids]
        if not len(sp):raise ArithmeticError('An intermediate harmonic level is absent')
        rows.append(dict(level=float(h),crossing_faces=int(ids.sum()),speed_quantiles=np.quantile(sp,[0,.01,.5,.99,1]).tolist(),
                    lambda_ratio=float((sp.max()/max(sp.min(),1.e-30))**2)))
    return H,dict(range=[float(H.min()),float(H.max())],minimum_face_gradient=float(speed.min()),capacity=boundary_energy,
                  signed_lower_flux=float(flow[rb].sum()),signed_upper_flux=float(flow[rt].sum()),weak_residual=res,
                  level_readings=rows,PL_gradient_caution='Facewise harmonic gradients jump across edges; this is an addressed finite diagnostic.')


def tutte(p,f,bd,bdy,method):
    n=len(p);tri=p[f];rows=[];cols=[];data=[]
    if method=='uniform':
        _,ed,_,_=edge_data(f);W=graph(n,ed)
    else:
        for j in range(3):
            a=tri[:,(j+1)%3]-tri[:,j];b=tri[:,(j+2)%3]-tri[:,j]
            al=np.linalg.norm(a,axis=1);bl=np.linalg.norm(b,axis=1)
            ab=np.einsum('ij,ij->i',a,b);dd=np.linalg.norm(np.cross(a,b),axis=1);prod=al*bl
            half=np.where(ab>=0,dd/np.maximum(prod+ab,1.e-100),(prod-ab)/dd)
            for k,norm in (((j+1)%3,al),((j+2)%3,bl)):
                rows.append(f[:,j]);cols.append(f[:,k]);data.append(half/norm)
        W=sparse.coo_matrix((np.concatenate(data),(np.concatenate(rows),np.concatenate(cols))),shape=(n,n)).tocsr()
    L=sparse.diags(np.asarray(W.sum(axis=1)).ravel())-W
    uv,res=dirichlet(L,bdy,bd)
    if not np.isfinite(uv).all():raise ArithmeticError('Invalid solved disk coordinate')
    return uv,res


def exact_uv(uv,f):
    vals=[float(x).as_integer_ratio() for x in uv.ravel()]
    power=max(d.bit_length()-1 for _,d in vals)
    z=[n<<(power-(d.bit_length()-1)) for n,d in vals];x=z[::2];y=z[1::2]
    pos=neg=zero=0;area=0;small=None
    for a,b,c in f:
        u=(x[b]-x[a])*(y[c]-y[a])-(y[b]-y[a])*(x[c]-x[a])
        pos+=u>0;neg+=u<0;zero+=u==0;area+=u
        small=abs(u) if small is None else min(small,abs(u))
    expected=2<<(2*power)
    return dict(positive=int(pos),negative=int(neg),zero=int(zero),common_dyadic_exponent=power,
         all_same_strict_orientation=bool(zero==0 and min(pos,neg)==0),total_area_is_exact_unit_square=abs(area)==expected,
         minimum_absolute_double_area_fraction=str(Q(small,1<<(2*power))))


def separated_dyadic_triangles(first,second):
    # Confirm a separating axis for every red-flagged floating SAT pair.
    # Every stored world coordinate is interpreted as its exact binary value.
    flat=[float(x).as_integer_ratio() for x in np.vstack((first,second)).ravel()]
    den=max(b.bit_length()-1 for _,b in flat)
    raw=[a<<(den-(b.bit_length()-1)) for a,b in flat]
    pp=[tuple(raw[i:i+3]) for i in range(0,18,3)];p=pp[:3];q=pp[3:]
    def sub(a,b):return tuple(x-y for x,y in zip(a,b))
    def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
    def scalar(a,b):return sum(x*y for x,y in zip(a,b))
    A=[sub(p[(i+1)%3],p[i]) for i in range(3)];B=[sub(q[(i+1)%3],q[i]) for i in range(3)]
    n=cross(A[0],A[1]);m=cross(B[0],B[1])
    axes=[n,m]+[cross(a,b) for a in A for b in B]+[cross(n,a) for a in A]+[cross(m,b) for b in B]
    for v in axes:
        x=[scalar(v,a) for a in p];y=[scalar(v,a) for a in q]
        if max(x)<min(y) or max(y)<min(x):return True
    return False


def contacts(p,f):
    t=p[f];c=t.mean(axis=1);r=np.linalg.norm(t-c[:,None],axis=2).max(axis=1);tree=cKDTree(c)
    ar=np.roll(t,-1,axis=1)-t;norm=np.cross(ar[:,0],ar[:,1]);count=0;exact_clear=0;examples=[];tested=0
    for start in range(0,len(f),80):
        count0=min(80,len(f)-start);near=tree.query_ball_point(c[start:start+count0],r[start:start+count0]+r.max()+1.e-12)
        pairs=[(start+i,j) for i,a in enumerate(near) for j in a if j>start+i]
        if not pairs:continue
        ij=np.array(pairs,int);i,j=ij.T
        mask=(np.linalg.norm(c[i]-c[j],axis=1)<=r[i]+r[j]+1.e-13)&~(f[i,:,None]==f[j,None,:]).any(axis=(1,2))
        mask&=(t[i].min(axis=1)<=t[j].max(axis=1)+1.e-13).all(axis=1)&(t[j].min(axis=1)<=t[i].max(axis=1)+1.e-13).all(axis=1)
        i=i[mask];j=j[mask]
        if not len(i):continue
        aa=t[i]-c[i,None];bb=t[j]-c[i,None];keep=np.ones(len(i),bool);tested+=len(i)
        def test(axis):
            p0=np.einsum('nmi,ni->nm',aa,axis);p1=np.einsum('nmi,ni->nm',bb,axis)
            tol=1.e-13*np.linalg.norm(axis,axis=1)
            return (p0.min(axis=1)<=p1.max(axis=1)+tol)&(p1.min(axis=1)<=p0.max(axis=1)+tol)
        keep&=test(norm[i])&test(norm[j])
        for u in range(3):
            keep&=test(np.cross(norm[i],ar[i,u]))&test(np.cross(norm[j],ar[j,u]))
            for v in range(3):keep&=test(np.cross(ar[i,u],ar[j,v]))
        count+=int(keep.sum())
        for a,b in zip(i[keep],j[keep]):
            if separated_dyadic_triangles(t[a],t[b]):exact_clear+=1
            elif len(examples)<6:examples.append([int(a),int(b)])
    return dict(floating_disjoint_index_candidates=count,proven_separated_dyadic_candidates=exact_clear,
                disjoint_index_triangle_contact_candidates=count-exact_clear,after_box_pairs=tested,examples=examples)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('cloud','finite-archive','core-return','spec','support-return','material-return','failed-physical-state','output'):
        ap.add_argument('--'+k,required=True)
    ap.add_argument('--mesh-helper');ap.add_argument('--cartesian-helper');ap.add_argument('--grid',type=int,default=52)
    ap.add_argument('--resume-native');o=ap.parse_args();start=time.perf_counter_ns();dst=Path(o.output);dst.mkdir(parents=True,exist_ok=True)
    result=dict(completed_stages=[],new_ray_evaluations=0,common_metric_proved=False);status='initializing'
    def save(stage,data=None):
        result['completed_stages'].append(stage)
        if data is not None:result[stage]=json_safe(data)
        result['science_ns']=time.perf_counter_ns()-start
        (dst/'return.json').write_text(json.dumps(result,allow_nan=False,sort_keys=True,separators=(',',':'))+'\n')
        print('NATIVE_CUT_SKIN_STAGE '+json.dumps(dict(stage=stage,data=json_safe(data)),sort_keys=True,allow_nan=False),flush=True)
    try:
        core=Core(o);marks=Marks(core);result['source_hashes']=core.addr
        if sha(o.failed_physical_state)!=FAILED_STATE:raise ArithmeticError('Expected the actual failed first normal-plane atlas')
        with np.load(o.failed_physical_state,allow_pickle=False) as d:
            if json.loads(str(d['source_hashes']))!=core.addr:raise ArithmeticError('Failed state and true geometry differ')
        result['failed_radial_state_sha256']=FAILED_STATE
        status='cartesian_native'
        if o.resume_native:
            with np.load(o.resume_native,allow_pickle=False) as d:
                if json.loads(str(d['source_hashes']))!=core.addr:raise ArithmeticError('Different native skin state')
                p=d['p'];f=d['f'];norm=d['n'];stat=json.loads(str(d['native_stats']))
        else:
            if not o.mesh_helper or not o.cartesian_helper:raise ValueError('Both previously published native helpers are required')
            with tempfile.TemporaryDirectory() as work:
                native=Native(o.mesh_helper,work)
                p,norm,_,f,_,stat=extract(o.cartesian_helper,native,core.fsites,core.q,.5,core.D,o.grid,(.213,.347,.419),work)
        path=dst/'corrected_native_skin.npz'
        np.savez_compressed(path,p=p,f=f,n=norm,source_hashes=json.dumps(core.addr),native_stats=json.dumps(json_safe(stat)))
        au,_,_=audit(p,f);au['connected_vertex_links']=links_ok(p,f)
        if au['components']!=1 or au['euler']!=0 or au['boundary_loops'] or not au['connected_vertex_links']:
            raise ArithmeticError('The corrected finite native complex is not a connected closed torus')
        physical=contacts(p,f)
        save('native_cartesian_torus',dict(archive_sha256=sha(path),topology=au,native=stat,physical_intersections=physical))
        if physical['disjoint_index_triangle_contact_candidates']:
            raise ArithmeticError('Physical native skin has disjoint-index triangle candidates after exact dyadic axis checks; no cut or material chart was attempted')
        status='annulus_contour';pp,ff,b0,b1,lab,cut,src_edges,src_fraction=cut_core(p,f,marks)
        audit_a,edges,_=audit(pp,ff);audit_a['connected_vertex_links']=links_ok(pp,ff)
        if audit_a['components']!=1 or audit_a['euler']!=0 or audit_a['boundary_loops']!=2 or not audit_a['connected_vertex_links']:
            raise ArithmeticError('Cutting this physical longitude did not give an annulus')
        H,hstat=harmonic_measure(pp,ff,b0,b1);patha=dst/'corrected_cut_annulus.npz'
        np.savez_compressed(patha,p=pp,f=ff,rim0=b0,rim1=b1,longitudinal_labels=lab,H=H,source_edges=src_edges,
             edge_fractions=src_fraction,source_hashes=json.dumps(core.addr),material_phase_origin=cut['true_origin'],native_sha256=sha(path))
        save('actual_cut_annulus',dict(archive_sha256=sha(patha),topology=audit_a,cut=cut,harmonic_measure=hstat))
        status='rectangular_cut';trace=transversal(pp,edges,b0,b1);dp,df,src=cut_path(pp,ff,trace)
        audit_d,_,_=audit(dp,df);audit_d['connected_vertex_links']=links_ok(dp,df)
        if audit_d['components']!=1 or audit_d['euler']!=1 or audit_d['boundary_loops']!=1 or not audit_d['connected_vertex_links']:
            raise ArithmeticError('The true transverse cut did not give one triangulated disk')
        bd,bdy=boundary_rectangle(dp,df,src,b0,b1,lab,trace);save('physical_rectangular_cut',dict(topology=audit_d,seam_vertices=len(trace)))
        status='positive_barycentric_chart';valid=False;both=[]
        for method in ('mean_value','uniform'):
            uv,res=tutte(dp,df,bd,bdy,method);rep=exact_uv(uv,df)
            info=dict(method=method,weak_residual=res,exact_binary64_UV=rep,coordinate_box=[uv.min(axis=0).tolist(),uv.max(axis=0).tolist()])
            both.append(info)
            if rep['all_same_strict_orientation'] and rep['total_area_is_exact_unit_square']:
                valid=True;break
        pathd=dst/'corrected_native_material_disk.npz'
        np.savez_compressed(pathd,xyz=dp,faces=df,uv=uv,source_annulus_vertex=src,transverse_path=trace,
              source_hashes=json.dumps(core.addr),annulus_sha256=sha(patha),material_phase_origin=cut['true_origin'])
        save('whole_physical_material_chart',dict(archive_sha256=sha(pathd),diffeomorphic_PL_rectangle=valid,
             trials=both,same_side_identifications_verified=True,real_complete_source_annulus_sha256=sha(patha)))
        result['status']='complete_positive_PL_chart' if valid else 'no_positive_PL_chart'
        result['scope']='The indexed physical skin is represented using the corrected finite sites; a complete valid PL chart is a parametrization seed. Genuine C2 smoothing, a smooth true collar and exact global Killing equations remain independent.'
    except (ArithmeticError,ValueError,RuntimeError) as exc:
        result['status']='geometric_or_numerical_block';result['failed_stage']=status;result['reason']=str(exc)
    finally:
        result['science_ns']=time.perf_counter_ns()-start
        (dst/'return.json').write_text(json.dumps(json_safe(result),allow_nan=False,sort_keys=True,separators=(',',':'))+'\n')
        print('NATIVE_CUT_SKIN_RETURN '+json.dumps(json_safe(result),allow_nan=False,sort_keys=True),flush=True)
        print('NATIVE_CUT_SKIN_SCIENCE_NS',time.perf_counter_ns()-start,flush=True)


if __name__=='__main__':main()
