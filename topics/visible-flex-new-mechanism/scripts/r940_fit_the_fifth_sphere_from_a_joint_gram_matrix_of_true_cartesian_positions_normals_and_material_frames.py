"""Couple physical anchors, all moving vertices, unit normals and material tangent pairs in one lifted Gram problem."""
from pathlib import Path
import json
import numpy as np
import clarabel
from scipy.linalg import svd
from scipy.sparse import csr_matrix,csc_matrix,diags,eye,hstack,block_diag,vstack
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree
from scipy.sparse.linalg import lsmr


def unit(a):
    return a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-16)


def normal(z):
    return unit(np.cross(z[:,1],z[:,2]))


def symrow(a,b,ii,jj):
    d=(a[ii]*b[jj]+b[ii]*a[jj])/np.sqrt(2.)
    diag=ii==jj;d[diag]=a[ii[diag]]*b[ii[diag]]
    return d


def graph_bounds(restore,allq,r):
    yy,uu=np.meshgrid(np.arange(26)/26,(np.arange(48)+.419)/48,indexing='ij')
    q,ids=np.unique(np.r_[allq,np.c_[yy.ravel(),uu.ravel()],[ [1.,0.] ]],axis=0,return_inverse=True)
    X=restore(0.,q)[:,0];pairs=cKDTree(X).query_pairs(1.35*r,output_type='ndarray')
    dist=np.linalg.norm(X[pairs[:,0]]-X[pairs[:,1]],axis=1)
    edges=2*r*np.arcsin(dist/(2*r));graph=csr_matrix((np.r_[edges,edges],(pairs.T.ravel(),pairs[:,::-1].T.ravel())),shape=(len(q),len(q)))
    inds=ids[:len(allq)];upper=dijkstra(graph,indices=inds)[:,inds]
    missing=np.argwhere(np.triu(~np.isfinite(upper),1));bridged=0
    for i,j in missing:
        shift=allq[j]-allq[i];shift[1]=(shift[1]+.5)%1.-.5
        for n in (8,24,72,216):
            u=np.arange(n+1)/n;points=allq[i]+u[:,None]*shift;points[:,1]%=1.
            points[0]=allq[i];points[-1]=allq[j]
            field=restore(0.,points)[:,0];c=np.linalg.norm(np.diff(field,axis=0),axis=1)
            if np.max(c)<1.85*r:
                upper[i,j]=upper[j,i]=np.sum(2*r*np.arcsin(c/(2*r)));bridged+=1
                break
    # An absent numerical path is not an upper bound and blocks no other constraint.
    print('ACTUAL MATERIAL-LINE BRIDGES FOR INITIALLY SEPARATE SHORT-CHORD COMPONENTS',len(missing),bridged,flush=True)
    lower=np.linalg.norm(X[inds,None,:]-X[None,inds,:],axis=-1)
    return upper,lower


def local_remainders(restore,q,active):
    pairs=[];routes=[];ww=[];samples,weights=np.polynomial.legendre.leggauss(7)
    samples=(1+samples)/2;weights=weights/2
    for i in active:
        for j in range(len(q)):
            if i==j:continue
            w=q[j]-q[i];w[1]=(w[1]+.5)%1.-.5
            if abs(w[0])>.105 or abs(w[1])>.095:continue
            path=q[i]+samples[:,None]*w;path[:,1]%=1.
            pairs.append((i,j));routes.extend(path);ww.append(w)
    if not pairs:return []
    jets=restore(0.,np.asarray(routes)).reshape(len(pairs),len(samples),6,3)
    return pairs,np.asarray(ww),jets,samples,weights


def lifted(restore,r,t,free,active,anchors):
    q=np.vstack([free,anchors]);nf=len(free);na=len(active);nc=len(q)
    z=restore(t,q);zz=restore(0.,q);G0=zz[:,1:3]@zz[:,1:3].swapaxes(1,2);N=normal(z)
    up,lo=graph_bounds(restore,q,r);local=local_remainders(restore,q,active)
    m=3+nf*2+2*na;E=np.eye(m)
    planes=[np.r_[0,1,np.arange(3,m)],np.r_[2,np.arange(3,m)]]
    indices=[(np.concatenate([np.arange(j+1) for j in range(len(ids))]),np.repeat(np.arange(len(ids)),np.arange(1,len(ids)+1))) for ids in planes]
    sizes=[len(ii) for ii,jj in indices];count=sum(sizes);nv=count+2;X=[];Ns=[];frames={}
    X.extend(E[3:3+nf]);Ns.extend(E[3+nf:3+2*nf])
    for j in range(nf,nc):
        X.append(z[j,0]@E[:3]);Ns.append(N[j]@E[:3])
    parent=[*np.eye(3),*z[:nf,0],*N[:nf]]
    for j,i in enumerate(active):
        off=3+2*nf+2*j;frames[i]=E[off:off+2]
        U,V,vt=svd(np.linalg.solve(np.linalg.cholesky(G0[i]),z[i,1:3]),full_matrices=False);parent.extend(U@vt)
    parent=np.asarray(parent);rows=[];bounds=[];kinds=[]
    def form(a,b,mirror=1.):
        return np.concatenate([sign*symrow(a[ids],b[ids],ii,jj) for sign,ids,(ii,jj) in zip((1.,mirror),planes,indices)])
    def put(w,val,metric=0.,geometry=0.,eq=False):
        rows.append(np.r_[w,metric,geometry]);bounds.append(float(val));kinds.append(int(not eq))
    for i in range(3):
        for j in range(i+1):put(form(E[i],E[j]),float(i==j),eq=True)
    for i in range(nf):put(form(Ns[i],Ns[i]),1.,eq=True)
    for i,F in frames.items():
        for j in range(2):
            put(form(F[j],Ns[i]),0.,eq=True)
            for k in range(j+1):put(form(F[j],F[k]),float(j==k),eq=True)
    for i in range(nc):
        for j in range(i+1,nc):
            if i>=nf:continue
            if lo[i,j]<5e-8:continue
            vec=X[j]-X[i];distance=form(vec,vec);scale=max(lo[i,j]**2,(.03*r)**2)
            low=2*r*np.sin(min(np.pi/2,np.sqrt(.999999)*lo[i,j]/(2*r)))
            if np.isfinite(up[i,j]):put(distance,1.000001*up[i,j]**2,-scale)
            put(-distance,-low**2,-scale)
            for norm in (Ns[i],Ns[j]):
                trow=2*r*form(norm,vec)
                put(trow-distance,0.,0.,-scale);put(-trow-distance,0.,0.,-scale)
            un=np.cos(min(np.pi,np.sqrt(1.000001)*up[i,j]/r))
            put(-form(Ns[i],Ns[j]),-un,0.,-1.)
    sig=np.array([1.,1.,-1.]);waist_height=zz[nf:,0,2]
    if abs(waist_height).min()<.0001 or np.ptp(waist_height)>2e-7:raise ArithmeticError('unexpected ends of the hard central cylinder')
    for i in range(nf):
        for side in (-1.,1.):put(form(E[2],side*r*Ns[i]-X[i]),0.,0.,-r)
        for j in range(i,nc):
            distance=form(X[j],X[j])+form(X[i],X[i])-2*form(X[i],X[j],-1.)
            d0=np.linalg.norm(sig*zz[j,0]-zz[i,0]);scale=max(d0*d0,(.03*r)**2)
            dU=np.min(up[i,nf:]+2*abs(waist_height)+up[j,nf:])
            dL=max(d0,abs(zz[i,0,2]-waist_height[0])+2*abs(waist_height[0])+abs(zz[j,0,2]-waist_height[0]))
            low=2*r*np.sin(min(np.pi/2,np.sqrt(.999999)*dL/(2*r)))
            if np.isfinite(dU):put(distance,1.000001*dU**2,-scale)
            put(-distance,-low**2,-scale)
            for v in [form(Ns[i],X[j],-1.)-form(Ns[i],X[i]),form(Ns[j],X[j])-form(Ns[j],X[i],-1.)]:
                put(2*r*v-distance,0.,0.,-scale);put(-2*r*v-distance,0.,0.,-scale)
            put(-form(Ns[i],Ns[j],-1.),-np.cos(min(np.pi,np.sqrt(1.000001)*dU/r)),0.,-1.)
    if local:
        pairs,ww,jets,samples,weights=local
        for k,(i,j) in enumerate(pairs):
            w=ww[k];d2=jets[k,:,3]*w[0]**2+2*w[0]*w[1]*jets[k,:,4]+jets[k,:,5]*w[1]**2
            tangent=w[0]*jets[k,:,1]+w[1]*jets[k,:,2];nn=normal(jets[k])
            tang2=np.maximum(0.,(d2*d2).sum(1)-np.sum(d2*nn,axis=1)**2)
            remainder=np.dot((1-samples)*weights,np.sqrt(tang2+np.sum(tangent*tangent,axis=1)**2/r**2))
            L=np.linalg.cholesky(G0[i]);v=X[j]-X[i]-w@L@frames[i]
            put(form(v,v),remainder**2,-max(lo[i,j]**2,(.03*r)**2))
    put(np.zeros(count),0.,-1);put(np.zeros(count),0.,0.,-1)
    rows=csr_matrix(np.asarray(rows));bounds=np.asarray(bounds);kinds=np.asarray(kinds)
    a=vstack([rows[kinds==0],rows[kinds!=0],hstack([-eye(count),csr_matrix((count,2))])],format='csc')
    b=np.r_[bounds[kinds==0],bounds[kinds!=0],np.zeros(count)]
    cones=[clarabel.ZeroConeT(sum(kinds==0)),clarabel.NonnegativeConeT(sum(kinds!=0)),*[clarabel.PSDTriangleConeT(len(ids)) for ids in planes]]
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=100
    scale=np.r_[np.zeros(3),np.full(nf,1/r**2),np.full(nf+2*na,.5)]
    actual_gram=parent@parent.T;parts=[]
    for ids,world,(ii,jj) in zip(planes,([0,1],[2]),indices):
        frame=parent[ids][:,world];mat=frame@frame.T
        parts.append(mat[ii,jj]*np.where(ii==jj,1.,np.sqrt(2.)))
    svec=np.concatenate(parts)
    aa=X[0]-X[-1];bb=Ns[0]+Ns[-1]
    if abs(form(aa,bb)@svec-aa@actual_gram@bb)>3e-12:raise ArithmeticError('joint symmetric matrix vectorization')
    reference=parent.copy();report=[]
    for iteration in range(3):
        obj=np.zeros(nv);obj[-2:]=[1.,1.4]
        for j in range(3,m):
            obj[:count]+=.001*scale[j]*(form(E[j],E[j])-2*form(reference[j]@E[:3],E[j]))
        result=clarabel.DefaultSolver(csc_matrix((nv,nv)),obj,a,b,cones,settings).solve()
        if result.x is None or str(result.status) not in ('Solved','AlmostSolved'):
            report.append([str(result.status)]);break
        vec=np.asarray(result.x);coords=np.zeros((m,3));rank_excess=[];off=0
        for ids,world,(ii,jj),size in zip(planes,([0,1],[2]),indices,sizes):
            mat=np.zeros((len(ids),len(ids)));mat[ii,jj]=vec[off:off+size]/np.where(ii==jj,1.,np.sqrt(2.));off+=size
            mat=mat+mat.T-np.diag(mat.diagonal());block=mat[:len(world)].T
            coords[np.ix_(ids,world)]=block
            tail=block[len(world):];rank_excess.append(float(np.trace(mat[len(world):,len(world):]-tail@tail.T)))
        report.append([str(result.status),float(vec[-2]),float(vec[-1]),rank_excess,float(np.max(abs(coords-reference)))])
        reference=coords.copy();reference[:3]=np.eye(3)
    coords=reference.copy();Y=coords[3:3+nf];ny=unit(coords[3+nf:3+2*nf])
    tang=[];actmap={i:j for j,i in enumerate(active)}
    for i in range(nf):
        if i in actmap:
            off=3+2*nf+2*actmap[i];f=coords[off:off+2]
        else:
            f=np.linalg.solve(np.linalg.cholesky(G0[i]),z[i,1:3])
            if np.linalg.norm(ny[i])>.5:f-=np.outer(f@ny[i],ny[i])
        u,sg,vt=svd(f,full_matrices=False)
        if min(sg)<1e-6:u,sg,vt=svd(np.linalg.solve(np.linalg.cholesky(G0[i]),z[i,1:3]),full_matrices=False)
        tang.append(np.linalg.cholesky(G0[i])@(u@vt))
    return Y,np.array(tang),dict(time=float(t),number_of_anchors=nc-nf,points=nf,unknown_frame_count=na,
                                 horizontal_vertical_cone_orders=[len(ids) for ids in planes],unavailable_upper_distances=int((~np.isfinite(up)).sum()),arcs=len(local[0]) if local else 0,rank_solvers=report)


def fit_field(basis,free,z,Y,tangent,reg,r):
    b=basis.matrix(free);h=1/np.maximum(np.linalg.norm(z[:,1:3],axis=-1),.001)
    # Low angular frequencies, whole-width material supports, and an independent large-area curvature cost.
    keep=(basis.keep%basis.na<=10);m0=reg[0][:,keep];d1=reg[1][:,keep];d2=reg[2][:,keep]
    rhs=[(Y-z[:,0])*10,(tangent[:,0]-z[:,1])*h[:,:1]*1.65,(tangent[:,1]-z[:,2])*h[:,1:2]*1.65]
    mats=[10*b[0][:,keep],diags(1.65*h[:,0])@b[1][:,keep],diags(1.65*h[:,1])@b[2][:,keep]]
    rhs0=np.concatenate(rhs);raw=[]
    for rho in (.35,1.3):
        penalty=vstack([.08*m0,.03*d1,.02*d2,.006*rho*r*reg[3][:,keep],.012*rho*r*reg[4][:,keep],.012*rho*r*reg[5][:,keep]],format='csr')
        op=vstack([*mats,penalty],format='csr');right=np.r_[rhs0,np.zeros((penalty.shape[0],3))]
        scale=np.maximum(np.sqrt(np.asarray(op.power(2).sum(axis=0)).ravel()),.001)
        flat=[lsmr(op@diags(1/scale),right[:,i],atol=3e-7,btol=3e-7,maxiter=300)[0]/scale for i in range(3)]
        c=np.zeros((len(keep),3));c[keep]=np.stack(flat,axis=1);raw.append(c)
    return np.stack(raw)


def run(actual,grid,cylinder,r,output,archive,times,contact,basis,interpolate):
    import os
    old=np.load(archive);pr=json.loads((archive.parent/'physical-bishop-latitudes-and-simultaneously-fitted-full-covariant-jets.json').read_text())
    root=Path(os.environ['GITHUB_WORKSPACE'])/'auxiliary'
    lifted_parent=np.load(next(root.rglob('five-band-physical-latitude-corrections-with-signed-foot-constraints.npz')))
    if not np.array_equal(old['times'],times) or not np.array_equal(lifted_parent['times'],times):raise ValueError('inconsistent physical time arrays')
    def merit(m):return m[0]+1.6*max(0.,m[1]-1.)+1.4*max(0.,m[2]-1.)+3.*max(0.,m[3])
    best=min(pr['fresh'],key=lambda v:merit(v['peak']));mode,gain=best['model']
    base=lifted_parent['coefficients']*old['adopted_parent_knot_gains'][:,None,None]+gain*old['coefficients'][mode]
    def restore(t,q):
        z=actual(float(t),q)
        if t:return z+np.stack([m@interpolate(times,base,t) for m in basis.matrix(q)],axis=1)
        return z
    times=np.asarray(times);output=Path(output);model=np.zeros((2,len(times),len(basis.keep),3))
    records=[];fresh=[];work=[];world_nodes=[]
    dest=output/'joint-position-normal-and-material-frame-gram-embedding-of-the-fifth-sphere.json'
    def save():
        temp=dest.with_suffix('.partial');temp.write_text(json.dumps(dict(selected_bishop_parent=[mode,gain],solutions=records,work=work,fresh=fresh),separators=(',',':')));temp.replace(dest)
        np.savez_compressed(output/'joint-lifted-position-and-normal-physical-fifth-sphere-fields.npz',times=times,coefficients=model,base=base,knots=basis.knots)
    hot=[]
    for v in pr['fresh']:
        for feet in v['feet']:hot.extend(feet)
    reg=basis.matrix(grid(14,29,.59,[]));anchors=np.c_[np.zeros(10),np.arange(10)/10]
    for i,t in enumerate(times):
        if not t:continue
        it=int(np.argmin(abs(np.array(best['rows'])[:,0]-t)));gate=np.asarray(best['feet'][it])
        coarse=[[.11,.031],[.19,.256],[.26,.533],[.39,.79],[.55,.14],[.71,.61],[.88,.31],[1.,0.]]
        active=[]
        for p0 in gate:
            if .007<p0[0]<.985 and all(np.linalg.norm(p0-x)>.028 for x in active):active.append(p0.copy())
        active=active[:3]
        if not active:active=[np.array([.47,.23])]
        add=[]
        for point in active:
            add.extend((point+[.012,0],point+[0,.017]))
        free=np.array([*active,*add,*coarse],float);free[:,1]%=1.
        if np.min(np.linalg.norm(free[:,None]-free[None,:],axis=-1)+np.eye(len(free)))<1e-7:raise ValueError('repeated lift site')
        Y,T,rr=lifted(restore,r,float(t),free,list(range(len(active))),anchors)
        model[:,i]=fit_field(basis,free,restore(t,free),Y,T,reg,r);records.append(rr);world_nodes.append(free)
        np.savez_compressed(output/('actual-lifted-site-data-%02d.npz'%i),q=free,xyz=Y,tangents=T)
        save();print('TRUE PHYSICAL POSITION/NORMAL LIFT AND RANK DEFECT',rr,flush=True)
    for free in world_nodes:hot.extend(free)
    def price(q,tt,choices,rows):
        mats=basis.matrix(q);initial=restore(0.,q);result={p:dict(model=p,rows=[],feet=[]) for p in choices}
        for t in tt:
            z=restore(t,q);cy=cylinder(float(t),q);ds=[np.stack([m@interpolate(times,c,t) for m in mats],axis=1) for c in model]
            for k,g in choices:
                mm,ii=contact(z+g*ds[k],initial,r,cy);a=int(np.argmax(ii['dscore']));j=int(ii['endpoint'][a])%len(q)
                result[k,g]['rows'].append([float(t),*mm.tolist()])
                result[k,g]['feet'].append([q[np.argmax(ii['gram_error'])].tolist(),q[np.argmax(ii['focal'])].tolist(),q[a].tolist(),q[j].tolist(),np.asarray(ii['where']['material']).tolist()])
        for v in result.values():v['peak']=np.max(np.asarray(v['rows'])[:,1:],axis=0).tolist()
        rows.extend(result.values());save();return result
    choices=[(0,0.),*[(k,a) for k in range(2) for a in (.03125,.09375,.25,.5,.85)]]
    w=price(grid(17,35,.315,hot),times,choices,work)
    best=sorted(choices[1:],key=lambda p:merit(w[p]['peak']))[:3]
    for v in w.values():
        for feet in v['feet']:hot.extend(feet)
    tt=np.unique(np.r_[times,(times[1:]+times[:-1])/2,.131,.284,.598,.848,.976,.92534722222])
    f=price(grid(27,57,.691,hot),tt,[(0,0.),*best],fresh)
    p=min(best,key=lambda v:merit(f[v]['peak']))
    print('INDEPENDENT COUPLED 3D POSITION NORMAL AND MATERIAL FRAME FIT',p,f[0,0.]['peak'],f[p]['peak'],flush=True)
