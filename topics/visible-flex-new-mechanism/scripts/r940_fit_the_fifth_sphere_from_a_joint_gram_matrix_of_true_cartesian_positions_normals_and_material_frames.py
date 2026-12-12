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
    directory=Path(os.environ['GITHUB_WORKSPACE'])/'auxiliary'
    hull_files=list(directory.rglob('shared-hull-chords-on-the-initial-and-all-moving-fifth-sphere-caps.npz'))
    if len(hull_files)>1:raise ValueError('multiple preceding shared-initial physical families')
    joint_fields=list(directory.rglob('whole-time-all-spatial-coefficients-moving-fifth-sphere-fields.npz'))
    if len(joint_fields)>1:raise ValueError('multiple physical all-time fields')
    if joint_fields:
        if len(hull_files)!=1:raise ValueError('missing initial-field predecessor')
        return advance_initial_ellipsoid(actual,grid,cylinder,r,output,hull_files[0],joint_fields[0],times,contact,basis)
    if hull_files:return continue_full_spacetime(actual,grid,cylinder,r,output,hull_files[0],times,contact,basis)
    rank_files=list((Path(os.environ['GITHUB_WORKSPACE'])/'auxiliary').rglob('joint-lifted-position-and-normal-physical-fifth-sphere-fields.npz'))
    if len(rank_files)>1:raise ValueError('more than one preceding whole rank fit')
    config=Path(os.environ['GITHUB_WORKSPACE'])/'topics/visible-flex-new-mechanism/computations/2026-12-11-fifth-sphere-actual-axes-and-induced-initial-ball.json'
    if config.is_file() and json.loads(config.read_text()).get('joint_initial_hull_from_actual_bishop_path'):
        return advance_hull(actual,grid,cylinder,r,output,archive,times,contact,basis,interpolate)
    if rank_files:return advance_hull(actual,grid,cylinder,r,output,rank_files[0],times,contact,basis,interpolate)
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

def hull_weights(q,centers):
    """A nonnegative C2 partition on the material cap, clamped near each end."""
    y,u=q.T;vals=[]
    for cy,cu,hy,hu in centers:
        a=(y-cy)/hy;d=2*np.pi*(u-cu);den=2*np.sin(np.pi*hu)**2
        p=1-a*a-(1-np.cos(d))/den;v=np.maximum(p,0.)
        dy=-2*a/hy;du=-2*np.pi*np.sin(d)/den
        vals.append(np.stack([v**4,4*v**3*dy,4*v**3*du,
                        12*v**2*dy**2-8*v**3/hy**2,12*v**2*dy*du,
                        12*v**2*du**2-16*np.pi**2*v**3*np.cos(d)/den],axis=1))
    w=np.stack(vals,axis=2);S=w.sum(axis=2);S[:,0]+=0.08
    S=S[:,:,None];p=w[:,0]/S[:,0]
    py=(w[:,1]-p*S[:,1])/S[:,0];pu=(w[:,2]-p*S[:,2])/S[:,0]
    pyy=(w[:,3]-2*py*S[:,1]-p*S[:,3])/S[:,0]
    pyu=(w[:,4]-py*S[:,2]-pu*S[:,1]-p*S[:,4])/S[:,0]
    puu=(w[:,5]-2*pu*S[:,2]-p*S[:,5])/S[:,0]
    return np.stack((p,py,pu,pyy,pyu,puu),axis=1)


def hull_chords(z0,q,centers,anchor):
    p=hull_weights(q,centers);p=np.repeat(p,anchor.shape[1],axis=2)[:,:,None,:]
    a=anchor.reshape(-1,3);d=a.T[None,:,:]-z0[:,0,:,None];b=p[:,0];W=np.empty((len(q),6,3,len(a)))
    W[:,0]=b*d
    W[:,1]=p[:,1]*d-b*z0[:,1,:,None];W[:,2]=p[:,2]*d-b*z0[:,2,:,None]
    W[:,3]=p[:,3]*d-2*p[:,1]*z0[:,1,:,None]-b*z0[:,3,:,None]
    W[:,4]=p[:,4]*d-p[:,1]*z0[:,2,:,None]-p[:,2]*z0[:,1,:,None]-b*z0[:,4,:,None]
    W[:,5]=p[:,5]*d-2*p[:,2]*z0[:,2,:,None]-b*z0[:,5,:,None]
    return W


def advance_hull(initial_world,grid,cylinder,r,out,archive,times,contact,basis,interpolate):
    """Change one initial surface and the complete movie with one common finite material field."""
    from scipy.linalg import eigh
    from scipy.spatial.transform import Rotation
    from scipy.sparse import csc_matrix
    out=Path(out);saved=np.load(archive)
    if not np.array_equal(saved['times'],times) or not np.array_equal(saved['knots'],basis.knots):raise ValueError('rank field uses a different domain')
    def merit(v):return v[0]+1.6*max(v[1]-1.,0.)+1.4*max(v[2]-1.,0.)+3*max(v[3],0.)
    if 'adopted_parent_knot_gains' in saved.files:
        import os
        source=json.loads((archive.parent/'physical-bishop-latitudes-and-simultaneously-fitted-full-covariant-jets.json').read_text())
        parent_files=list((Path(os.environ['GITHUB_WORKSPACE'])/'auxiliary').rglob('five-band-physical-latitude-corrections-with-signed-foot-constraints.npz'))
        if len(parent_files)!=1:raise ValueError('expected one actual five-band input')
        preceding=np.load(parent_files[0])
        if not np.array_equal(preceding['times'],times) or not np.array_equal(preceding['knots'],basis.knots):raise ValueError('actual knot-gain parents differ')
        parent_co=preceding['coefficients']*saved['adopted_parent_knot_gains'][:,None,None]
    else:
        source=json.loads((archive.parent/'joint-position-normal-and-material-frame-gram-embedding-of-the-fifth-sphere.json').read_text())
        parent_co=saved['base']
    best=min(source['fresh'],key=lambda a:merit(a['peak']));mode,gain=best['model']
    co=parent_co+gain*saved['coefficients'][mode]
    def base(t,q):
        z=initial_world(float(t),q)
        if t:z=z+np.stack([f@interpolate(times,co,float(t)) for f in basis.matrix(q)],axis=1)
        return z
    hot=[]
    for item in source['fresh']:
        for row in item['feet']:hot.extend(row)
    peaks=[]
    for j in np.argsort(-np.asarray(best['rows'])[:,1])[:10]:
        p=np.asarray(best['feet'][j][0])
        if .018<p[0]<.991 and all(np.linalg.norm(p-k)>.045 for k in peaks):peaks.append(p)
    centers=[]
    for cy,hy,cu0,hu in ((.083,.078,.04,.32),(.244,.22,.11,.32),(.49,.31,.05,.32),(.735,.24,.17,.30),(.910,.083,.12,.32),(.982,.015,.13,.32)):
        for u in cu0+np.arange(4)/4:centers.append((cy,u%1,hy,hu))
    for cy,cu in peaks:
        hy=min(.14,.78*cy,.78*(1-cy))
        centers.append((cy,cu,hy,.23))
    centers=np.asarray(centers)
    qanc=[]
    for cy,cu,hy,hu in centers:
        qanc.extend([[cy,(cu-.62*hu)%1.],[cy,(cu+.62*hu)%1.],
                      [cy-.69*hy,cu],[cy+.69*hy,cu]])
    anchor=base(0.,np.asarray(qanc))[:,0].reshape(len(centers),4,3)
    nc=len(centers)*4;nv=nc+4;radial_eps=.56
    q=grid(13,29,.574,hot);z0=base(0.,q);W=hull_chords(z0,q,centers,anchor)
    main=np.unique(np.r_[times,(times[:-1]+times[1:])/2,.284,.598,.848,.92534722222,.976])
    worlds=[base(t,q) for t in main];cys=[cylinder(float(t),q) for t in main]
    # Unit axes measured on F0. The rotations are continuous functions of the actual movie parameter.
    delta=anchor[:,1]-anchor[:,0];_,_,vt=np.linalg.svd(delta,full_matrices=False)
    axes=[vt[-1],vt[0],vt[0]]
    angles=[np.pi,np.pi,-np.pi]
    def rotation(t,k):
        if k==0:return np.eye(3)
        return Rotation.from_rotvec(float(t)*angles[k-1]*axes[k-1]).as_matrix()
    def push(z,V,R,c):
        return z+np.einsum('ab,njb->nja',R,np.einsum('njbc,c->njb',V,c))
    def regular(z,ref):
        return np.all(np.isfinite(z)) and np.all(np.linalg.norm(np.cross(z[:,1],z[:,2]),axis=1)>1e-10*np.maximum(np.linalg.norm(np.cross(ref[:,1],ref[:,2]),axis=1),1e-20))
    def evaluate(c,k,carry=False):
        target=push(z0,W,np.eye(3),c);stats=[];where=[]
        if not regular(target,z0):return np.full(4,np.inf),[]
        for j,t in enumerate(main):
            trial=push(worlds[j],W,rotation(t,k),c)
            if not regular(trial,worlds[j]):return np.full(4,np.inf),[]
            try:m,info=contact(trial,target,r,cys[j])
            except (ArithmeticError,np.linalg.LinAlgError):return np.full(4,np.inf),[]
            if not np.all(np.isfinite(m)):return np.full(4,np.inf),[]
            stats.append(m);where.append(info if carry else {})
        return np.max(stats,axis=0),where
    lower=np.zeros(nv);trace=[];cand=[];fresh=[]
    def save():
        name=out/'one-hull-preserving-initial-fifth-sphere-and-its-rotated-common-material-loads.json'
        tmp=name.with_suffix('.partial');tmp.write_text(json.dumps(dict(parent=best['model'],centers=centers.tolist(),
                                      axes=np.asarray(axes).tolist(),angles=angles,records=trace,fresh=fresh),separators=(',',':')));tmp.replace(name)
        np.savez_compressed(out/'shared-hull-chords-on-the-initial-and-all-moving-fifth-sphere-caps.npz',times=times,old_coefficients=co,
                            knots=basis.knots,centers=centers,anchors=anchor,axes=np.asarray(axes),angles=np.asarray(angles),
                            orientation=np.asarray([v[0] for v in cand]),controls=np.stack([v[1] for v in cand]) if cand else np.empty((0,nc)))
    # Verify the exact cancellation on all working knots and both tangent components before optimizing.
    test_c=np.random.default_rng(940).random(nc).reshape(-1,4);test_c=(.6*test_c/test_c.sum(1)[:,None]).ravel()
    d=np.einsum('nibc,c->nib',W[:,1:3],test_c);XX=z0[:,1:3];G0=XX@XX.swapaxes(1,2)
    maxerr=0.
    for t,z in zip(main,worlds):
        R=rotation(t,1);XT=z[:,1:3];Z=XT+d@R.T;X=XX+d;mix=(XT@R-XX)@d.swapaxes(1,2)
        err=(Z@Z.swapaxes(1,2)-X@X.swapaxes(1,2))-(XT@XT.swapaxes(1,2)-G0+mix+mix.swapaxes(1,2))
        maxerr=max(maxerr,np.max(abs(err)/(1.+np.maximum(abs(G0),abs(XT@XT.swapaxes(1,2))))))
    if maxerr>3e-12:raise ArithmeticError(('common rotated material loads',maxerr))
    print('ACTUAL COMMON QUADRATIC CANCELLATION',maxerr,flush=True)
    zer=np.zeros(nc);m0,orig=evaluate(zer,0,True)
    for k in range(4):
        c=zer.copy();infos=orig;kept=zer.copy();bestval=m0.copy();iters=[]
        A=[];b=[];cones=[]
        def lin(x,rhs):
            A.append(csr_matrix(-np.asarray(x).reshape(1,nv)));b.append(float(rhs));cones.append(clarabel.NonnegativeConeT(1))
        def soc(which,L,di,xyz,D):
            row=np.zeros((4,nv));row[0,:nc]=di;row[0,nc+which]=1;row[1:,:nc]=D
            A.append(csr_matrix(-row));b.extend([float(L),*xyz.tolist()]);cones.append(clarabel.SecondOrderConeT(4))
        for j in range(nv):
            g=lower.copy();g[j]=1;lin(g,0.)
        for j in range(len(centers)):
            g=lower.copy();g[4*j:4*j+4]=-1;lin(g,1.)
        for it in range(3):
            trial0=push(z0,W,np.eye(3),c)
            for j,t in enumerate(main):
                R=rotation(t,k);z=worlds[j];info=infos[j];trial=push(z,W,R,c)
                T=trial[:,1:3];G0=trial0[:,1:3]@trial0[:,1:3].swapaxes(1,2)
                for i in np.argsort(-info['gram_error'])[:5]:
                    _,dirs=eigh(T[i]@T[i].T,G0[i])
                    for v in dirs.T:
                        v=v/max(np.linalg.norm(v@z0[i,1:3]),1e-12)
                        a0=v@z0[i,1:3];a=v@z[i,1:3];D=np.einsum('i,ibc->bc',v,W[i,1:3])
                        dv=2*(a@R-a0)@D;linear0=2*a0@D;amount=a@a-a0@a0
                        for s in (-1,1):
                            g=lower.copy();g[:nc]=radial_eps*linear0-s*dv;g[nc]=1;lin(g,radial_eps*(a0@a0)-s*amount)
                for i in np.argsort(-info['focal'])[:4]:
                    a=z[i,1:3];real=T[i];H=(trial[i,3:]@info['N'][i])[[0,1,1,2]].reshape(2,2)
                    _,dirs=eigh(H,real@real.T)
                    for v in dirs.T:
                        v=v/np.linalg.norm(v@a);ss=np.array([v[0]**2,2*v[0]*v[1],v[1]**2])
                        a1=v@a;h=ss@z[i,3:];alpha=np.linalg.solve(a@a.T,a@h)
                        u=R@np.einsum('i,ibc->bc',v,W[i,1:3])
                        d=R@(np.einsum('i,ibc->bc',ss,W[i,3:])-np.einsum('i,ibc->bc',alpha,W[i,1:3]))
                        soc(1,1.,2*a1@u,r*(h-alpha@a),r*d)
                for i in np.argsort(-info['dscore'])[:5]:
                    end=int(info['endpoint'][i]);ii=end%len(q);sg=np.array([1.,1.,-1. if end>=len(q) else 1.])
                    d=sg*z[ii,0]-z[i,0];sq=d@d
                    if sq<1e-19:continue
                    a=z[i,1:3];alpha=np.linalg.solve(a@a.T,a@d)
                    dd=sg[:,None]*(R@W[ii,0])-R@W[i,0];u=R@np.einsum('i,ibc->bc',alpha,W[i,1:3])
                    soc(2,1.,2*d@dd/sq,2*r*(d-alpha@a)/sq,2*r*(dd-u)/sq)
                loc=np.asarray(info['where']['material']);i=int(np.argmin(np.sum((q-loc)**2,axis=1)))
                one=trial[i:i+1].copy();cy=cylinder(float(t),q[i:i+1])
                sg=np.array([1.,1.,-1.]);val=lambda a:float(cy(np.concatenate((a,a*sg)))[0])
                grad=np.zeros((3,3))
                for s in range(3):
                    h=2e-6*(1+np.linalg.norm(one[0,s]))
                    for l in range(3):
                        f=np.zeros_like(one);f[0,s,l]=h;grad[s,l]=(val(one+f)-val(one-f))/(2*h)
                g=lower.copy();g[:nc]=-np.einsum('ij,jb,ibc->c',grad,R,W[i,:3]);g[nc+3]=1
                lin(g,-val(one)-g[:nc]@c)
            problem=vstack(A,format='csc')
            settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=100
            sol=clarabel.DefaultSolver(diags(np.r_[np.full(nc,.004),np.zeros(4)],format='csc'),
                        np.r_[np.zeros(nc),1.,1.6,1.4,3.],problem,np.asarray(b),cones,settings).solve()
            if sol.x is None or str(sol.status) not in ('Solved','AlmostSolved'):
                iters.append([str(sol.status)]);break
            proposal=np.maximum(0.,sol.x[:nc]).reshape(-1,4)
            proposal/=np.maximum(1.,proposal.sum(1))[:,None];proposal=proposal.ravel()
            moves=[]
            for gain2 in (1.,.5,.25,.125):
                cc=c+gain2*(proposal-c);m,inf=evaluate(cc,k,True)
                if np.all(np.isfinite(m)):moves.append((merit(m),cc,m,inf))
            if not moves:
                iters.append(['singular trials']);break
            _,c,m,infos=min(moves,key=lambda e:e[0])
            if merit(m)<merit(bestval):kept=c.copy();bestval=m.copy()
            iters.append([str(sol.status),m.tolist(),float(np.linalg.norm(c)),bestval.tolist()])
        trace.append(dict(orientation=k,initial=m0.tolist(),best=bestval.tolist(),iterations=iters));cand.append([k,kept]);save()
        print('GENUINELY SHARED HULL-PRESERVING INITIAL AND MOVING PHYSICAL COEFFICIENTS',trace[-1],flush=True)
    fq=grid(27,55,.797,hot);test=np.unique(np.r_[main,(main[1:]+main[:-1])/2,.1921,.5881,.9655])
    Z0=base(0.,fq);D=hull_chords(Z0,fq,centers,anchor);freshrows=[]
    for k,c in [(-1,zer),*cand]:freshrows.append(dict(orientation=int(k),rows=[],sites=[]))
    choices=[(-1,zer),*cand]
    for t in test:
        zz=base(float(t),fq);cy=cylinder(float(t),fq)
        for rr,(k,c) in zip(freshrows,choices):
            Y0=push(Z0,D,np.eye(3),c);Y=push(zz,D,rotation(t,max(k,0)),c)
            m,info=contact(Y,Y0,r,cy);i=int(np.argmax(info['dscore']));j=int(info['endpoint'][i])%len(fq)
            rr['rows'].append([float(t),*m.tolist()]);rr['sites'].append([fq[np.argmax(info['gram_error'])].tolist(),
                  fq[np.argmax(info['focal'])].tolist(),fq[i].tolist(),fq[j].tolist(),np.asarray(info['where']['material']).tolist()])
    for rr in freshrows:rr['peak']=np.max(np.asarray(rr['rows'])[:,1:],axis=0).tolist()
    fresh.extend(freshrows);save()
    print('INDEPENDENT CHANGED INITIAL G AND COMPLETE MIRRORED CAP',[(v['orientation'],v['peak']) for v in fresh],flush=True)

def continue_full_spacetime(initial_world,grid,cylinder,r,output,hfile,times,contact,basis):
    """Use every spatial coefficient at every moving knot through an exact factorized quadratic representer."""
    from scipy.linalg import eigh,cho_factor,cho_solve
    from scipy.spatial.transform import Rotation
    out=Path(output);a=np.load(hfile);info=json.loads((hfile.parent/'one-hull-preserving-initial-fifth-sphere-and-its-rotated-common-material-loads.json').read_text())
    def merit(m):return m[0]+1.6*max(m[1]-1.,0.)+1.4*max(m[2]-1.,0.)+3*max(m[3],0.)
    best=min(info['fresh'],key=lambda v:merit(v['peak']));mode=best['orientation']
    selected=np.where(a['orientation']==mode)[0];free=mode>=0 and len(selected)==1
    if mode>=0 and not free:raise ValueError('unknown attained initial cap')
    c=a['controls'][selected[0]] if free else np.zeros(4*len(a['centers']))
    if not np.array_equal(a['times'],times) or not np.array_equal(a['knots'],basis.knots):raise ValueError('changed basis')
    baseco=a['old_coefficients'];allhot=[];essential=[];essential_times=[]
    def preserve_true_extrema(v,key):
        rs=np.asarray(v['rows'])
        for k in range(1,5):
            j=int(np.argmax(rs[:,k]));essential.extend(v[key][j]);essential_times.append(float(rs[j,0]))
    for v in info['fresh']:
        for row in v['sites']:allhot.extend(row)
        preserve_true_extrema(v,'sites')
    import os
    ranks=list((Path(os.environ['GITHUB_WORKSPACE'])/'auxiliary').rglob('joint-position-normal-and-material-frame-gram-embedding-of-the-fifth-sphere.json'))
    if len(ranks)!=1:raise ValueError('supply the measured covariant frame and its new extrema')
    rank=json.loads(ranks[0].read_text())
    for v in rank['fresh']:
        for row in v['feet']:allhot.extend(row)
        preserve_true_extrema(v,'feet')
        rows=np.asarray(v['rows']);inds=np.argmax(rows[:,1:],axis=0)
        print('PERSISTED INDEPENDENT RANK-FIT CONTACTS',v['model'],[(rows[j,0],v['feet'][j]) for j in inds],flush=True)
    def tm(t):
        row=np.zeros(len(times));j=np.clip(np.searchsorted(times,t,'right')-1,0,len(times)-2)
        b=(t-times[j])/(times[j+1]-times[j]);row[j]=1-b;row[j+1]=b
        return row
    def evaluate_base(q,tt):
        initial=initial_world(0.,q);D=np.einsum('nibc,c->nib',hull_chords(initial,q,a['centers'],a['anchors']),c)
        basis_values=basis.matrix(q);res=[]
        for t in tt:
            R=Rotation.from_rotvec(float(t)*a['angles'][mode-1]*a['axes'][mode-1]).as_matrix() if mode>0 else np.eye(3)
            raw=initial_world(float(t),q) if t else initial
            coef=np.tensordot(tm(t),baseco,axes=1)
            raw=raw+np.stack([b@coef for b in basis_values],axis=1)
            res.append(raw+D@R.T)
        return np.asarray(res),basis_values
    maxhot=240
    def compact(points):
        raw=np.asarray(points).reshape(-1,2);ids=np.unique(np.round(raw,11),axis=0,return_index=True)[1];unique=raw[ids]
        if len(unique)<=maxhot:return unique.tolist()
        return unique[np.linspace(0,len(unique)-1,maxhot,dtype=int)].tolist()
    main=np.unique(np.r_[times,(times[1:]+times[:-1])/2,essential_times,.131,.284,.598,.848,.92534722222,.976])
    q=grid(17,37,.419,compact(allhot)+essential);base,B=evaluate_base(q,main);z0=base[0]
    cys=[cylinder(float(t),q) for t in main];rows_t=np.stack([tm(t)[1:] for t in main]);nb=B[0].shape[1];nt=len(times)-1
    keep=baseco.shape[1]
    if nb!=keep:raise ValueError('wrong physical field columns')
    def actual(coeff,j,field,mats,rows):
        cm=np.tensordot(rows[j],coeff,axes=1)
        return field[j]+np.stack([b@cm for b in mats],axis=1)
    def price(coeff,field,mats,rows,cyl,mater):
        hist=[];details=[];ext=[]
        for j in range(len(rows)):
            z=actual(coeff,j,field,mats,rows)
            try:
                metric,rr=contact(z,field[0],r,cyl[j])
            except (np.linalg.LinAlgError,ArithmeticError):
                return np.full(4,np.inf),[],[],[]
            if not np.all(np.isfinite(metric)):return np.full(4,np.inf),[],[],[]
            i=int(np.argmax(rr['dscore']));ell=int(rr['endpoint'][i])%len(z)
            hist.append(metric);details.append(rr)
            ext.append([mater[np.argmax(rr['gram_error'])].tolist(),mater[np.argmax(rr['focal'])].tolist(),mater[i].tolist(),
                        mater[ell].tolist(),np.asarray(rr['where']['material']).tolist()])
        return np.max(hist,axis=0),hist,details,ext
    # The spatial inverse only preconditions the optimization. Physical jets always use the original full matrices.
    yy,uu=np.meshgrid(np.r_[.004,.011,.022,.036,.052,.074,.094,np.linspace(.105,.992,54)],
                       np.arange(27)/27,indexing='ij')
    refq=np.c_[yy.ravel(),uu.ravel()];br=basis.matrix(refq);ng=len(refq)
    P0=sum(s*s*(m.T@m) for s,m in zip((1.,.18,.035,.010,.003,.0014),br))/ng
    factor=cho_factor(P0.toarray()+np.eye(nb)*2e-5,check_finite=False)
    E=np.eye(nt);dif=np.diff(np.vstack((np.zeros((1,nt)),E)),axis=0)
    Ti=np.linalg.inv(E+.14*(dif.T@dif));coeff=np.zeros((nt,nb,3));records=[];ind=[]
    probe=np.random.default_rng(3139).standard_normal((nt,nb,3))*.002;audits={}
    savedir=out/'whole-time-all-spatial-coefficients-moving-fifth-sphere-fields.npz'
    def save(tag):
        pending=savedir.with_suffix('.partial.npz')
        np.savez_compressed(pending,coefficients=coeff,times=times,selected_initial_field=mode,knots=basis.knots)
        pending.replace(savedir)
        js=out/'whole-time-all-spatial-coefficients-and-both-signed-feet-of-the-fifth-sphere.json'
        tmp=js.with_suffix('.partial');tmp.write_text(json.dumps(dict(initial_orientation=mode,save_reason=tag,work=records,independent=ind,derivative_audits=audits),separators=(',',':')));tmp.replace(js)
    checktimes=np.unique(np.r_[times,.25*times[1:]+.75*times[:-1],.75*times[1:]+.25*times[:-1],essential_times]);checkq=grid(21,41,.709,essential)
    checkbase,checkB=evaluate_base(checkq,checktimes);checkrows=np.stack([tm(t)[1:] for t in checktimes]);checkcy=[cylinder(float(t),checkq) for t in checktimes]
    previous_conflict=None
    for iteration in range(8):
        current,hist,details,foot=price(coeff,base,B,rows_t,cys,q)
        cv,hv,vdetail,vfoot=price(coeff,checkbase,checkB,checkrows,checkcy,checkq)
        if not details or not vdetail:raise ArithmeticError('nonimmersed attained parent')
        union_base=np.maximum(current,cv)
        allhot.extend(p for v in foot for p in v)
        dates=[];spatial=[];values=[];types=[]
        def add(j,row,val,kind):
            if np.linalg.norm(rows_t[j])==0:return
            if np.any(~np.isfinite(row)) or not np.isfinite(val):raise FloatingPointError('nonfinite true derivative')
            dates.append(rows_t[j]);spatial.append(row);values.append(val);types.append(kind)
        def audit(j,kind,row,fn):
            if kind in audits:return
            direction=np.tensordot(rows_t[j],probe,axes=1);dz=np.stack([op@direction for op in B],axis=1)
            scale=np.max(np.linalg.norm(dz,axis=2)/(1+np.linalg.norm(z,axis=2)));pred=float(np.sum(row*direction))
            dif=[]
            for hh in (1e-3,2e-4,4e-5):
                h=hh/max(1.,scale);fd=(fn(z+h*dz)-fn(z-h*dz))/(2*h);dif.append([hh,float(fd),float(abs(fd-pred)/(1+abs(pred)))])
            audits[kind]=dict(time=float(main[j]),prediction=pred,checks=dif)
            if kind!='cylinder' and min(x[2] for x in dif)>2e-5:raise ArithmeticError(('physical derivative',kind,audits[kind]))
        def lift(v,ds):return ds[:,None]*v[None,:]
        def top(v,k):return np.argsort(-np.asarray(v))[:k]
        for j,t in enumerate(main):
            if not t:continue
            z=actual(coeff,j,base,B,rows_t);rr=details[j]
            for i in top(rr['gram_error'],3):
                T=z[i,1:3];T0=z0[i,1:3];G0=T0@T0.T
                val,dirs=eigh(T@T.T,G0);bp=[B[s][i].toarray().ravel() for s in (1,2)]
                for e,v in zip(val,dirs.T):
                    sign=1 if e>=1 else -1;ds=v[0]*bp[0]+v[1]*bp[1]
                    row=2*sign*lift(v@T,ds);add(j,row,abs(e-1),0)
                    audit(j,'three_gram',row,lambda y:sign*(np.sum((v@y[i,1:3])**2)-1))
            for i in top(rr['focal'],3):
                T=z[i,1:3];N=rr['N'][i];G=T@T.T;cur=(z[i,3:]@N)[[0,1,1,2]].reshape(2,2)
                vals,dirs=eigh(cur,G);bp=[None,*[B[s][i].toarray().ravel() for s in range(1,6)]]
                for value,v in zip(vals,dirs.T):
                    d2=np.array([v[0]**2,2*v[0]*v[1],v[1]**2]);dir2=d2@z[i,3:];alpha=np.linalg.solve(G,T@dir2)
                    d=v[0]*bp[1]+v[1]*bp[2];cov=d2[0]*bp[3]+d2[1]*bp[4]+d2[2]*bp[5]-alpha[0]*bp[1]-alpha[1]*bp[2]
                    row=r*np.sign(value)*(lift(N,cov)-2*value*lift(v@T,d));add(j,row,r*abs(value)-1,1)
                    audit(j,'focal',row,lambda y:r*np.sign(value)*(normal(y[i:i+1])[0]@(d2@y[i,3:]))/np.sum((v@y[i,1:3])**2)-1)
            for i in top(rr['dscore'],4):
                end=int(rr['endpoint'][i]);k=end%len(z);sg=np.array([1.,1.,-1. if end>=len(z) else 1.])
                delta=sg*z[k,0]-z[i,0];sq=delta@delta
                if sq<1e-18:continue
                T=z[i,1:3];N=rr['N'][i];alpha=np.linalg.solve(T@T.T,T@delta);sign=np.sign(N@delta);val=rr['dscore'][i]
                b0=B[0][i].toarray().ravel();bk=B[0][k].toarray().ravel()
                dv=bk[:,None]*sg[None,:]-b0[:,None]
                reg=alpha[0]*B[1][i].toarray().ravel()+alpha[1]*B[2][i].toarray().ravel()
                g=dv*(2*r*sign*N-2*val*delta)[None,:]-2*r*sign*lift(N,reg)
                add(j,g/sq,val-1.,2)
                def ordered(y):
                    diff=sg*y[k,0]-y[i,0];return 2*r*sign*(normal(y[i:i+1])[0]@diff)/(diff@diff)-1
                audit(j,'ordered_chord',g/sq,ordered)
            p=np.asarray(rr['where']['material']);i=int(np.argmin(((q-p)**2).sum(1)));one=z[i:i+1].copy()
            cy=cylinder(float(t),q[i:i+1]);sg=np.array([1.,1.,-1.])
            def pscore(w):return float(cy(np.concatenate((w,w*sg)))[0])
            g=np.zeros((nb,3))
            for k in range(3):
                h=1.2e-6*(1+np.linalg.norm(one[0,k]));d=np.zeros(3)
                for e in range(3):
                    mm=np.zeros_like(one);mm[0,k,e]=h;d[e]=(pscore(one+mm)-pscore(one-mm))/(2*h)
                g+=lift(d,B[k][i].toarray().ravel())
            add(j,g,pscore(one),3)
            audit(j,'cylinder',g,lambda y:pscore(y[i:i+1]))
        S=np.asarray(spatial);T=np.asarray(dates);values=np.asarray(values);types=np.asarray(types)
        # Three coordinates use the same scalar H2 energy. Eliminate all coefficients exactly from this local quadratic model.
        Z=cho_solve(factor,S.transpose(1,0,2).reshape(nb,-1),check_finite=False).reshape(nb,len(S),3).transpose(1,0,2)
        Q=(S.reshape(len(S),-1)@Z.reshape(len(S),-1).T)*((T@Ti)@T.T)
        Q=(Q+Q.T)/2;mult=.07/max(1e-12,np.median(np.diag(Q)[types==0]));Q*=mult
        buckets=np.stack([types==k for k in range(4)],axis=0).astype(float)
        ds=np.maximum(.04,np.sqrt(np.maximum(0.,np.diag(Q))))
        balanced=Q/ds[:,None]/ds[None,:]
        A=vstack((-eye(len(S),format='csc'),csc_matrix(buckets/ds[None,:])),format='csc')
        rhs=np.r_[np.zeros(len(S)),[1.,1.6,1.4,3.]]
        sett=clarabel.DefaultSettings();sett.verbose=False;sett.max_iter=100
        P=csc_matrix(np.triu(balanced+np.eye(len(S))*1e-10))
        sol=clarabel.DefaultSolver(P,-values/ds,A,rhs,[clarabel.NonnegativeConeT(len(rhs))],sett).solve()
        if sol.x is None or str(sol.status) not in ('Solved','AlmostSolved'):
            records.append(dict(iteration=iteration,status=str(sol.status)));save('solver');break
        lam=np.maximum(0.,sol.x)/ds;step=-mult*np.einsum('jt,j,jbc->tbc',T@Ti,lam,Z,optimize=True)
        gains=[1.,.5,.25,.125,.0625,.03125];trials=[]
        for s in gains:
            m,h,detail,newfeet=price(coeff+s*step,base,B,rows_t,cys,q)
            if detail:trials.append((merit(m),s,m,newfeet))
        if not trials:save('singular candidates');break
        ordered=sorted(trials,key=lambda p:p[0]);choices=ordered[:2]
        if trials[-1][1] not in [v[1] for v in choices]:choices.append(trials[-1])
        checked=[]
        for _,g,wm,wf in choices:
            vm,vh,vdet,vf=price(coeff+g*step,checkbase,checkB,checkrows,checkcy,checkq)
            if vdet:checked.append((merit(np.maximum(wm,vm)),g,np.maximum(wm,vm),wf,vm,np.asarray(vh),vf))
        if not checked:save('singular validation');break
        _,s,m,newfeet,vm,vh,vf=min(checked,key=lambda p:p[0]);allhot.extend(p for v in newfeet for p in v)
        newtimes=[]
        for k in range(4):
            j=int(np.argmax(vh[:,k]));essential.extend(vf[j]);newtimes.append(checktimes[j]);allhot.extend(vf[j])
        rec=dict(iteration=iteration,directions=len(S),unknowns=3*nt*nb,status=str(sol.status),base=union_base.tolist(),
                 work_trials=[[g,v.tolist()] for _,g,v,_ in trials],checked=[[v[1],v[2].tolist()] for v in checked],
                 chosen=float(s),worst=m.tolist(),exposed_times=np.asarray(newtimes).tolist(),exposed_feet=essential[-20:])
        accepted=merit(m)<merit(union_base)-2e-7
        if accepted:coeff+=s*step
        rec['accepted']=bool(accepted);records.append(rec);save('accepted' if accepted else 'measured rejected field')
        if not accepted:
            np.savez_compressed(out/('measured-rejected-whole-time-spatial-field-%02d.npz'%iteration),times=times,
                                coefficients=coeff+s*step,selected_initial_field=mode,knots=basis.knots)
        print('ACTUAL GLOBAL ALL-KNOT AND ALL-WORLD COEFFICIENT STEP',rec,flush=True)
        sig=tuple(np.round(np.r_[newtimes,np.asarray(essential[-20:]).ravel()],9))
        if not accepted and sig==previous_conflict:break
        previous_conflict=sig
        if iteration<7:
            main=np.unique(np.r_[main,newtimes]);q=grid(17,37,.419,compact(allhot)+essential)
            base,B=evaluate_base(q,main);z0=base[0];rows_t=np.stack([tm(t)[1:] for t in main]);cys=[cylinder(float(t),q) for t in main]
    # Every candidate is compared on the same denser time and spatial grid against its exact initial map.
    qq=grid(28,57,.813,compact(allhot)+essential);tt=np.unique(np.r_[main,checktimes,(main[1:]+main[:-1])/2,.936271,.98723])
    ff,bb=evaluate_base(qq,tt);rr=np.stack([tm(t)[1:] for t in tt]);cc=[cylinder(float(t),qq) for t in tt]
    for g in (0.,.25,.5,1.):
        m,h,detail,foot=price(g*coeff,ff,bb,rr,cc,qq)
        if detail:ind.append(dict(gain=g,peak=m.tolist(),times=tt.tolist(),rows=np.asarray(h).tolist(),feet=foot))
        save('independent')
    print('INDEPENDENT ALL MATERIAL COEFFICIENTS ON ALL TEMPORAL EDGES',[(x['gain'],x['peak']) for x in ind],flush=True)

def advance_initial_ellipsoid(initial_world,grid,cylinder,r,output,hpath,gpath,times,contact,basis):
    """Release one full initial cap through a true inner ellipsoid and extinguish its field before the terminal time."""
    from scipy.linalg import eigh
    from scipy.spatial.transform import Rotation
    out=Path(output);hull_archive=np.load(hpath);g=np.load(gpath)
    for arch in (hull_archive,g):
        if not np.array_equal(arch['times'],times) or not np.array_equal(arch['knots'],basis.knots):raise ValueError('actual physical bases differ')
    data=json.loads((gpath.parent/'whole-time-all-spatial-coefficients-and-both-signed-feet-of-the-fifth-sphere.json').read_text())
    oldh=json.loads((hpath.parent/'one-hull-preserving-initial-fifth-sphere-and-its-rotated-common-material-loads.json').read_text())
    def merit(v):return v[0]+1.6*max(v[1]-1.,0.)+1.4*max(v[2]-1.,0.)+3*max(v[3],0.)
    best=min(data['independent'],key=lambda v:merit(v['peak']))
    hold=int(g['selected_initial_field']);hid=np.where(hull_archive['orientation']==hold)[0]
    c_old=hull_archive['controls'][hid[0]] if hold>=0 else np.zeros(4*len(hull_archive['centers']))
    mats_old=hull_archive['old_coefficients']+best['gain']*np.concatenate([np.zeros_like(g['coefficients'][:1]),g['coefficients']])
    def clock(t):
        i=np.clip(np.searchsorted(times,t,'right')-1,0,len(times)-2);u=(t-times[i])/(times[i+1]-times[i])
        return (1-u)*mats_old[i]+u*mats_old[i+1]
    def restore(t,q):
        F0=initial_world(0.,q);D=np.einsum('nibc,c->nib',hull_chords(F0,q,hull_archive['centers'],hull_archive['anchors']),c_old)
        R=Rotation.from_rotvec(float(t)*hull_archive['angles'][hold-1]*hull_archive['axes'][hold-1]).as_matrix() if hold>0 else np.eye(3)
        f=initial_world(float(t),q) if t else F0
        return f+np.stack([m@clock(t) for m in basis.matrix(q)],axis=1)+D@R.T
    hot=[];qt=[]
    for v in data['independent']:
        rs=np.asarray(v['rows'])
        for k in range(4):
            for j in np.argsort(-rs[:,k])[:3]:hot.extend(v['feet'][j]);qt.append(v['times'][j])
    for row in best['feet']:hot.extend(row)
    for v in oldh['fresh']:
        rs=np.asarray(v['rows'])
        for k in range(4):hot.extend(v['sites'][int(np.argmax(rs[:,k+1]))])
    centers=hull_archive['centers'];n=len(centers);nc=4*n;nv=nc+4
    ay,au=np.meshgrid([.001,.08,.23,.42,.61,.84,.96],np.arange(16)/16,indexing='ij')
    samples=restore(0.,np.c_[ay.ravel(),au.ravel()])[:,0];samples=np.vstack([samples,samples*[1.,1.,-1.]])
    O=samples.mean(0);S=samples-O;C=(S.T@S)/(2.125*len(S))
    if np.max(np.linalg.norm(S,axis=1))>2.065:raise ArithmeticError('initial diameter budget')
    def load(q):
        z=restore(0.,q);V=hull_chords(z,q,centers,np.broadcast_to(O,(n,1,3)))
        p=hull_weights(q,centers);D=np.empty((len(q),6,3,n,4))
        D[:,:,:,:,0]=V
        for e in range(3):D[:,:,:,:,e+1]=p[:,:,None,:]*C[:,e][None,None,:,None]
        return z,D.reshape(len(q),6,3,nc)
    def sclock(t,end):
        u=np.clip(t/end,0.,1.);return 1-u**3*(10-15*u+6*u*u)
    from os import environ
    durations=list((Path(environ['GITHUB_WORKSPACE'])/'auxiliary').rglob('initial-ellipsoid-continuations-of-the-actual-space-time-fifth-sphere.npz'))
    if len(durations)>1:raise ValueError('ambiguous actual initial release')
    def bank(q,tt):
        z0,D=load(q);worlds=[restore(t,q) if t else z0 for t in tt]
        return (q,tt,z0,D,worlds,[cylinder(float(t),q) for t in tt])
    def price(c,end,bank):
        q,tt,z0,D,worlds,cy=bank;w=np.einsum('nibc,c->nib',D,c);target=z0+w
        record=[];info=[];feet=[]
        for t,z,cp in zip(tt,worlds,cy):
            try:m,rr=contact(z+sclock(t,end)*w,target,r,cp)
            except (np.linalg.LinAlgError,ArithmeticError):return np.full(4,np.inf),[],[],[]
            if not np.all(np.isfinite(m)):return np.full(4,np.inf),[],[],[]
            i=int(np.argmax(rr['dscore']));j=int(rr['endpoint'][i])%len(q);record.append(m);info.append(rr)
            feet.append([q[np.argmax(rr['gram_error'])].tolist(),q[np.argmax(rr['focal'])].tolist(),q[i].tolist(),q[j].tolist(),np.asarray(rr['where']['material']).tolist()])
        return np.max(record,axis=0),record,info,feet
    if durations:
        early=durations[0]
        saved=np.load(early)
        if not (np.array_equal(saved['times'],times) and np.max(abs(O-saved['origin']))<1e-13 and np.max(abs(C-saved['matrix']))<1e-13):
            raise ValueError('the attained early controls must act on the same initial ellipsoid')
        report=json.loads((early.parent/'actual-initial-hull-ellipsoid-and-early-world-continuation-on-the-fifth-sphere.json').read_text())
        directory=Path(environ['GITHUB_WORKSPACE'])/'auxiliary'
        geometry=list(directory.rglob('the-true-fifth-sphere-cylinder-with-inner-and-outer-planar-polygons.json'))
        if len(geometry)>1:raise ValueError('ambiguous cured cylinder archive')
        if geometry:
            if 'associated_disk_loads_on_the_attained_fifth_sphere' not in json.loads((Path(environ['GITHUB_WORKSPACE'])/'topics/visible-flex-new-mechanism/computations/2026-12-11-fifth-sphere-actual-axes-and-induced-initial-ball.json').read_text()):
                raise ValueError('missing definition of the next physical deformation')
            bounds=json.loads(geometry[0].read_text())
            prior=json.loads((geometry[0].parent/'independent-recovered-early-initial-hull-and-its-unchanged-late-sections.json').read_text())
            win=min(prior['fresh'],key=lambda v:merit(v['peak']))
            end=win['end'];norm=float(win['norm'])
            if norm==0:coeff=np.zeros(nc)
            else:
                ix=np.flatnonzero(np.isclose(saved['durations'],end,rtol=0,atol=1e-12))
                if len(ix)!=1:raise ValueError('missing time window of the recovered initial hull')
                coeff=saved['controls'][ix[0]]
            if abs(np.linalg.norm(coeff)-norm)>1e-11 or abs(norm-bounds['early_control_norm'])>1e-12 or end!=bounds['early_duration']:
                raise ValueError('the physical hull coefficients and the actual cylinder field differ')
            def current_world(t,q):
                base=restore(t,q)
                if norm==0:return base
                _,d=load(q)
                return base+sclock(t,end)*np.einsum('nibc,c->nib',d,coeff)
            from r940_continue_the_attained_fifth_sphere_by_compact_associated_minimal_disks_inside_its_certified_initial_hull import run as apply_disks
            pts=np.asarray(win['feet']);qtest=pts[:,:4].reshape(-1,2);xyz=current_world(0.,qtest)[:,0]
            rim=current_world(0.,np.c_[np.zeros(128),np.arange(128)/128])[:,0,:2]
            edges=np.roll(rim,-1,axis=0)-rim
            rin=np.min((rim[:,0]*edges[:,1]-rim[:,1]*edges[:,0])/np.linalg.norm(edges,axis=1))
            if rin<=0:raise ArithmeticError('the origin must be inside the actual waist polygon')
            scores=np.asarray(win['rows']);ww=np.tile((1.+np.maximum(0.,12*(scores[:,1:3].max(1)-1)))[:,None],(1,4)).ravel()
            def cover(a):
                d=xyz[:,0]*np.sin(a)-xyz[:,1]*np.cos(a)
                return np.sum(ww*np.maximum(.81-(d/rin)**2,0.)**2)
            az=max(np.arange(32)*np.pi/32,key=cover)
            options=[('local-balls',None),('whole-polygon-strip',az),('transverse-polygon-strip',az+np.pi/2)]
            records={}
            local_files=list(directory.rglob('actual-associated-minimal-disks-in-the-fifth-sphere-initial-hull.npz'))
            config=json.loads((Path(environ['GITHUB_WORKSPACE'])/'topics/visible-flex-new-mechanism/computations/2026-12-11-fifth-sphere-actual-axes-and-induced-initial-ball.json').read_text())
            if config.get('continue_the_actual_nonzero_local_disk'):
                retained=[p for p in local_files if p.parent.name=='local-balls']
                if len(retained)!=1:raise ValueError('one retained local-disk coefficient file is required')
                from r940_continue_the_attained_fifth_sphere_by_compact_associated_minimal_disks_inside_its_certified_initial_hull import reconstruct_saved_local
                current_world,name=reconstruct_saved_local(current_world,retained[0])
                records['retained local coefficient entry']=name
                options=options[1:]
            if config.get('continue_whole_initial_mirror_chords_after_the_two_wide_strips'):
                from r940_continue_the_attained_fifth_sphere_by_compact_associated_minimal_disks_inside_its_certified_initial_hull import restore_complete_strip
                current_world,entry=restore_complete_strip(current_world,local_files,merit)
                if config.get('continue_both_actual_two_coordinate_fields_with_a_regular_cone'):
                    from r940_continue_the_attained_fifth_sphere_by_compact_associated_minimal_disks_inside_its_certified_initial_hull import restore_mirror_bands
                    from r940_turn_nonparallel_material_rulings_of_the_actual_fifth_cap_through_a_regular_developed_cone import restore_cylindrical_field
                    mirrors=[p for p in local_files if p.parent.name=='whole-mirror-bands']
                    cylinders=[p for p in local_files if p.parent.name=='bent-two-coordinate-strip']
                    if len(mirrors)!=1 or len(cylinders)!=1:raise ValueError('the two prior complete physical fields are required')
                    parent=restore_mirror_bands(current_world,mirrors[0].parent,merit)
                    parent=restore_cylindrical_field(parent,cylinders[0].parent,merit)
                    if config.get('join_true_initial_jets_through_a_positive_metric_and_shape_transition'):
                        import r940_replace_the_measured_fifth_sphere_metric_and_focal_hotspots_by_slow_positive_initial_surface_germs as localized
                        stored=[p for p in local_files if p.parent.name=='complete-conical-material-cap']
                        if len(stored)!=1:raise ValueError('one independently priced conical fifth-sphere archive is required')
                        parent,selected=localized.restore_cone(parent,stored[0],merit)
                        if config.get('fit_physical_middle_scales_after_the_initial_germ_fields'):
                            import r940_choose_a_positive_middle_scale_for_the_actual_fifth_sphere_using_all_material_eigenvalues_and_cylinder_heights as scaling
                            trials=list(directory.rglob('positive-initial-germ-three-Gram-and-focal-transitions-on-the-complete-fifth-sphere.json'))
                            if len(trials)!=1:raise ValueError('the genuine priced initial-germ artifact is required')
                            if config.get('release_terminal_vertical_scale_after_the_true_middle_scale'):
                                import r940_release_the_terminal_vertical_scale_of_the_fifth_sphere_and_test_its_full_metric_and_actual_tube as axial
                                runs=list(directory.rglob('true-positive-middle-scales-of-the-fifth-sphere-and-all-cylinder-heights.json'))
                                if len(runs)!=1:raise ValueError('the completed actual middle-scale movie is required')
                                if config.get('fit_full_fifth_affine_metric_preserving_both_true_terminal_chords'):
                                    import r940_continue_the_actual_axial_fifth_sphere_with_all_affine_metric_components_compatible_with_its_two_required_waist_chords as chord_affine
                                    applied=list(directory.rglob('positive-horizontal-and-free-terminal-vertical-scales-of-the-fifth-sphere.json'))
                                    if len(applied)!=1:raise ValueError('the actual free-terminal axial movie is required')
                                    if config.get('apply_nonlinear_beyond_both_endpoint_affines_and_conformal_factors'):
                                        import r940_repair_the_fifth_sphere_affine_metric_witnesses_by_a_three_coordinate_world_field_that_fixes_its_whole_hard_cylinder as nonlinear_world
                                        aff=list(directory.rglob('terminal-chord-preserving-complete-affine-metrics-of-the-actual-fifth-sphere.json'))
                                        if len(aff)!=1:raise ValueError('the actually attained complete affine fifth movie is required')
                                        if config.get('repair_the_attained_changed_initial_fifth_surface_with_separate_geometric_limits'):
                                            import r940_correct_the_two_sided_curvature_and_hard_waist_contacts_of_the_attained_variable_initial_fifth_sphere as geometry_fix
                                            physical=list(directory.rglob('nonlinear-fifth-world-beyond-both-affine-and-conformal-endpoint-windows.json'))
                                            induced=list(directory.rglob('true-nonexpanding-initial-fifth-sphere-and-its-full-time-supporting-plane-physical-metrics.json'))
                                            if len(physical)!=1 or len(induced)!=1:raise ValueError('the completed nonlinear scene and changed initial metric are both required')
                                            if config.get('track_both_fifth_sphere_contact_feet_with_two_spatial_knot_boxes'):
                                                import r940_follow_the_returned_fifth_sphere_contact_feet_with_two_moving_spatial_knot_grids_and_its_fixed_changed_initial_metric as moving_boxes
                                                attained=list(directory.rglob('separated-focal-and-hard-contact-correctors-on-the-changed-fifth-initial-metric.json'))
                                                if len(attained)!=1:raise ValueError('the attained fixed-initial-metric correction is required')
                                                if config.get('fit_full_world_fields_inside_the_fifth_waist_footprint'):
                                                    import r940_fit_shared_interior_and_exterior_cylinder_fields_to_the_retained_fifth_sphere_without_freezing_the_solid_waist as rim_fields
                                                    moved=list(directory.rglob('two-moving-spatial-knot-grids-on-the-returned-real-fifth-sphere-half-step.json'))
                                                    if len(moved)!=1:raise ValueError('the attained moving spatial knots are required')
                                                    if config.get('release_the_common_initial_metric_inside_the_true_hulls_of_all_fifth_sphere_sections'):
                                                        import r940_rebuild_each_fifth_sphere_inside_its_own_hull_while_solving_for_one_actual_initial_metric_across_all_times as hull_fields
                                                        layers=list(directory.rglob('fifth-true-cylinder-interior-and-exterior-world-corrections.json'))
                                                        if len(layers)!=1:raise ValueError('the completed cylinder interior and exterior field is required')
                                                        if config.get('release_local_chord_budgets_and_signed_first_jets_in_the_true_fifth_sphere'):
                                                            import r940_fit_independent_true_contact_regions_of_the_fifth_sphere_with_spatially_certified_convex_chord_budgets as local_hulls
                                                            restored=list(directory.rglob('common-variable-initial-fifth-sphere-from-convex-combinations-of-real-material-chords.json'))
                                                            if len(restored)!=1:raise ArithmeticError('expected one completed eight-clock common initial physical candidate')
                                                            if config.get('separate_every_direction_of_the_two_independently_moving_true_fifth_sphere_metric_frames'):
                                                                latest=list(directory.rglob('new-fifth-sphere-with-spatially-local-joint-convex-chord-budgets.json'))
                                                                if len(latest)!=1:raise ValueError('a unique returned local fifth-sphere movie is required')
                                                                paired=None
                                                                if config.get('support_fifth_sphere_world_chords_in_the_entire_open_material_cap'):
                                                                    prices=list(directory.rglob('fully-separated-paired-variable-fifth-sphere-metric-frames.json'))
                                                                    if len(prices)!=1:raise ValueError('the six complete paired-frame world candidates are required')
                                                                    paired=prices[0]
                                                                signed_report=None
                                                                signed_gain=None
                                                                if config.get('release_later_signed_chords_after_the_returned_material_cover'):
                                                                    name=config['signed_material_chord_parent_member']
                                                                    candidates=list(directory.rglob(name))
                                                                    if len(candidates)!=1:raise ValueError(f'expected one {name} in {directory}, found {candidates}')
                                                                    signed_report=candidates[0]
                                                                    signed_gain=config['signed_material_chord_parent_gain']
                                                                ordinary_report=None
                                                                if config.get('expose_the_two_ordered_feet_of_the_attained_signed_quarter'):
                                                                    name=config['attained_ordinary_parent_member']
                                                                    files=list(directory.rglob(name))
                                                                    if len(files)!=1:raise ValueError(f'expected one {name} in the verified input archive, found {files}')
                                                                    ordinary_report=files[0]
                                                                focal_parent=None
                                                                if config.get('restore_ordered_foot_eighth_for_normal_second_jet_controls'):
                                                                    name='fifth-sphere-ordered-two-foot-chords-and-three-independent-geometry-penalties.json'
                                                                    files=list(directory.rglob(name))
                                                                    if len(files)!=1:raise ValueError(f'expected one {name}, found {files}')
                                                                    focal_parent=files[0]
                                                                return local_hulls.run(parent,trials[0],runs[0],applied[0],aff[0],physical[0],induced[0],attained[0],moved[0],layers[0],restored[0],grid,contact,r,out/'paired-speed-local-hull',merit,local_report=latest[0],paired_report=paired,signed_report=signed_report,signed_parent_gain=signed_gain,ordinary_report=ordinary_report,focal_parent=focal_parent)
                                                            return local_hulls.run(parent,trials[0],runs[0],applied[0],aff[0],physical[0],induced[0],attained[0],moved[0],layers[0],restored[0],grid,contact,r,out/'new-local-hull-chord-budgets',merit)
                                                        return hull_fields.run(parent,trials[0],runs[0],applied[0],aff[0],physical[0],induced[0],attained[0],moved[0],layers[0],grid,contact,r,out/'convex-hull-sections-and-common-initial-metric',merit)
                                                    return rim_fields.run(parent,trials[0],runs[0],applied[0],aff[0],physical[0],induced[0],attained[0],moved[0],grid,contact,r,out/'interior-exterior-waist-fields',merit)
                                                return moving_boxes.run(parent,trials[0],runs[0],applied[0],aff[0],physical[0],induced[0],attained[0],grid,contact,r,out/'two-moving-spatial-knot-boxes',merit)
                                            return geometry_fix.run(parent,trials[0],runs[0],applied[0],aff[0],physical[0],induced[0],grid,contact,r,out/'separated-geometry-on-the-new-initial-metric',merit)
                                        resolved=nonlinear_world.run(parent,trials[0],runs[0],applied[0],aff[0],grid,cylinder,contact,r,out/'nonlinear-world-with-fixed-waist',times,merit,config.get('affine_parent_cap_for_spatial_step','1.06-slack'))
                                        if config.get('release_the_initial_fifth_surface_with_nonexpanding_supporting_plane_controls'):
                                            import r940_release_the_true_initial_fifth_sphere_without_enlarging_its_diameter_by_supporting_plane_contractions_and_fit_every_time_against_its_induced_metric as joint_initial
                                            real=out/'nonlinear-world-with-fixed-waist'/'nonlinear-fifth-world-beyond-both-affine-and-conformal-endpoint-windows.json'
                                            return joint_initial.run(parent,trials[0],runs[0],applied[0],aff[0],real,grid,cylinder,contact,r,out/'new-induced-initial-world',times,merit)
                                        return resolved
                                    return chord_affine.run(parent,trials[0],runs[0],applied[0],grid,cylinder,contact,r,out/'full-affine-with-protected-chords',times,merit)
                                return axial.run(parent,trials[0],runs[0],grid,cylinder,contact,r,out/'free-terminal-axial-scale',times,merit)
                            return scaling.run(parent,trials[0],grid,cylinder,contact,r,out/'physical-middle-scale',times,merit)
                        return localized.run(parent,selected,grid,cylinder,contact,r,out/'positive-initial-germs',times,win,merit)
                    obj=apply_disks(parent,grid,cylinder,contact,r,out/'complete-conical-material-cap',merit,times,O,C,win,bounds,ruled=float(az),conical=True)
                    records['actual cone coefficients and whole-cap independent costs']=[(v['model'],v['norm'],v['peak']) for v in obj['independent']]
                    (out/'whole-cap-cone-and-both-recovered-auxiliary-surfaces.json').write_text(json.dumps(records,separators=(',',':')))
                    return
                rec=apply_disks(current_world,grid,cylinder,contact,r,out/'whole-mirror-bands',merit,times,O,C,win,bounds,mirror=float(az))
                records['restored two-strip comparison']=entry
                records['whole initial mirror chords']=[(v['model'],v['norm'],v['peak']) for v in rec['independent']]
                (out/'full-physical-mirror-band-continuation-of-the-fifth-cap.json').write_text(json.dumps(records,separators=(',',':')))
                print('COMPLETE INITIAL MIRROR CHORD CONTINUATION',records,flush=True)
                if config.get('bend_two_material_coordinates_after_the_mirror_bands'):
                    from r940_continue_the_attained_fifth_sphere_by_compact_associated_minimal_disks_inside_its_certified_initial_hull import restore_mirror_bands
                    parent=restore_mirror_bands(current_world,out/'whole-mirror-bands',merit)
                    result=apply_disks(parent,grid,cylinder,contact,r,out/'bent-two-coordinate-strip',merit,times,O,C,win,bounds,ruled=float(az))
                    records['bent true strip and its complete independent field']=[(v['model'],v['norm'],v['peak']) for v in result['independent']]
                    (out/'full-physical-mirror-band-continuation-of-the-fifth-cap.json').write_text(json.dumps(records,separators=(',',':')))
                    print('COMPLETE TWO-COORDINATE RULED STRIP ON ITS RETURNED PARENT',records['bent true strip and its complete independent field'],flush=True)
                return
            for name,angle in options:
                rec=apply_disks(current_world,grid,cylinder,contact,r,out/name,merit,times,O,C,win,bounds,angle)
                records[name]=[(v['model'],v['norm'],v['peak']) for v in rec['independent']]
                path=out/'actual-associated-cap-fields-and-the-independent-wide-strip-comparison.json';temp=path.with_suffix('.partial')
                temp.write_text(json.dumps(records,separators=(',',':')));temp.replace(path)
            print('COMPLETE LOCAL AND GLOBAL STRIP JOINT INITIAL WORLDS',records,flush=True)
            return

        main=np.unique(np.r_[times,qt,(times[1:]+times[:-1])/2])
        other=np.unique(np.r_[qt,times,.25*times[1:]+.75*times[:-1],.75*times[1:]+.25*times[:-1]])
        checks=np.unique(np.r_[main,other,(main[1:]+main[:-1])/2])
        fresh=[]
        choices=[(.18,np.zeros(nc))]+list(zip(saved['durations'],saved['controls']))
        for shift,ny,nu in ((.621,26,53),(.219,31,59)):
            probes=bank(grid(ny,nu,shift,hot),checks)
            rowset=[]
            for i,(end,c) in enumerate(choices):
                pk,rows,rr,ff=price(c,end,probes)
                if not rr:raise ArithmeticError('independent recovered physical world is singular')
                rowset.append(dict(end=float(end),norm=float(np.linalg.norm(c)),peak=pk.tolist(),rows=np.asarray(rows).tolist(),times=checks.tolist(),feet=ff))
                for k in range(4):hot.extend(ff[np.argmax(np.asarray(rows)[:,k])])
            if not fresh:fresh=rowset
            else:
                for a,v in zip(fresh,rowset):
                    a['rows']+=v['rows'];a['times']+=v['times'];a['feet']+=v['feet']
                    a['peak']=np.maximum(a['peak'],v['peak']).tolist()
            report['fresh']=fresh
            dest=out/'independent-recovered-early-initial-hull-and-its-unchanged-late-sections.json'
            tmp=dest.with_suffix('.partial');tmp.write_text(json.dumps(report,separators=(',',':')));tmp.replace(dest)
            print('INDEPENDENT REPRICING OF SAVED INITIAL AND EARLY FIELDS',ny,nu,[(x['end'],x['norm'],x['peak']) for x in fresh],flush=True)
        return enclose_real_cylinder(restore,load,sclock,initial_world,r,out,early,best,merit,times,O,C,report)
    main=np.unique(np.r_[times,qt,(times[1:]+times[:-1])/2]);work=bank(grid(17,35,.374,hot),main)
    other=np.unique(np.r_[qt,times,.25*times[1:]+.75*times[:-1],.75*times[1:]+.25*times[:-1]])
    valid=bank(grid(21,43,.816,hot),other);q,tt,z0,D,worlds,cys=work
    zero=np.zeros(nc);m0,*_=price(zero,.5,work);m1,*_=price(zero,.5,valid);target_eps=max(.01,.90*max(m0[0],m1[0]))
    records=[];cands=[];fresh=[]
    def save():
        path=out/'actual-initial-hull-ellipsoid-and-early-world-continuation-on-the-fifth-sphere.json'
        tmp=path.with_suffix('.partial');tmp.write_text(json.dumps(dict(parent_gain=best['gain'],origin=O.tolist(),inner_axes=np.linalg.eigvalsh(C).tolist(),
                 fixed_construction_window=target_eps,records=records,fresh=fresh),separators=(',',':')));tmp.replace(path)
        path=out/'initial-ellipsoid-continuations-of-the-actual-space-time-fifth-sphere.npz';tmp=path.with_suffix('.partial.npz')
        np.savez_compressed(tmp,origin=O,matrix=C,initial_material_samples=np.c_[ay.ravel(),au.ravel()],anchor_denominator=2.125,centers=centers,times=times,parent_gain=best['gain'],controls=np.stack([v[1] for v in cands]) if cands else np.empty((0,nc)),durations=np.asarray([v[0] for v in cands]));tmp.replace(path)
    for end in (.18,.42,.78):
        c=zero.copy();bestval=np.maximum(m0,m1);entries=[];newhot=[]
        As=[];bb=[];cones=[]
        def linear(row,val):
            As.append(csr_matrix(-np.asarray(row).reshape(1,nv)));bb.append(float(val));cones.append(clarabel.NonnegativeConeT(1))
        def cone(vec,mat):
            As.append(csr_matrix(-mat));bb.extend(np.asarray(vec,float).tolist());cones.append(clarabel.SecondOrderConeT(len(vec)))
        for k in range(n):
            L=np.zeros((4,nv));L[0,4*k]=1;L[1:,4*k+1:4*k+4]=np.eye(3);cone(np.zeros(4),L)
            v=np.zeros(nv);v[4*k]=-1;linear(v,1.)
        for k in range(4):
            v=np.zeros(nv);v[nc+k]=1;linear(v,0.)
        for it in range(3):
            _,_,infos,_=price(c,end,work);w=np.einsum('nibc,c->nib',D,c);y0=z0+w
            for j,t in enumerate(tt):
                e=sclock(t,end);z=worlds[j];test=z+e*w;rr=infos[j]
                for i in np.argsort(-rr['gram_error'])[:6]:
                    a=test[i,1:3];b=y0[i,1:3];_,dirs=eigh(a@a.T,b@b.T)
                    for v in dirs.T:
                        v=v/np.linalg.norm(v@z0[i,1:3]);u0=v@z0[i,1:3];ut=v@z[i,1:3];W=np.einsum('i,ibc->bc',v,D[i,1:3]);dc=W@c
                        # Two finite inequalities in the same initial coframe, with at most one negative square.
                        for s in (-1.,1.):
                            l=target_eps+s
                            val=l*(u0@u0)-s*(ut@ut);row=np.zeros(nv);row[:nc]=2*(l*u0-s*e*ut)@W;row[nc]=1
                            alpha=l-s*e*e
                            if alpha>=0:
                                row[:nc]+=2*alpha*dc@W;linear(row,val-alpha*(dc@dc))
                            else:
                                L=np.zeros((5,nv));L[0]=row;L[1:4,:nc]=2*np.sqrt(-alpha)*W;L[4]=row
                                cone(np.r_[val+1.,np.zeros(3),val-1.],L)
                if e==0:continue
                for i in np.argsort(-rr['focal'])[:4]:
                    a=z[i,1:3];b=test[i,1:3];N=rr['N'][i];II=(test[i,3:]@N)[[0,1,1,2]].reshape(2,2);_,dirs=eigh(II,b@b.T)
                    for v in dirs.T:
                        v=v/np.linalg.norm(v@a);h=np.array([v[0]**2,2*v[0]*v[1],v[1]**2])
                        d=h@z[i,3:];alpha=np.linalg.solve(a@a.T,a@d);L=np.zeros((4,nv))
                        L[0,:nc]=2*e*(v@a)@np.einsum('i,ibc->bc',v,D[i,1:3]);L[0,nc+1]=1
                        L[1:,:nc]=r*e*(np.einsum('i,ibc->bc',h,D[i,3:])-np.einsum('i,ibc->bc',alpha,D[i,1:3]))
                        cone(np.r_[1.,r*(d-alpha@a)],L)
                for i in np.argsort(-rr['dscore'])[:5]:
                    en=int(rr['endpoint'][i]);jj=en%len(q);sg=np.array([1.,1.,-1. if en>=len(q) else 1.])
                    d=sg*z[jj,0]-z[i,0];dsq=d@d
                    if dsq<1e-18:continue
                    a=z[i,1:3];alpha=np.linalg.solve(a@a.T,a@d);der=e*(sg[:,None]*D[jj,0]-D[i,0]);L=np.zeros((4,nv))
                    L[0,:nc]=2*d@der/dsq;L[0,nc+2]=1;L[1:,:nc]=2*r*(der-e*np.einsum('i,ibc->bc',alpha,D[i,1:3]))/dsq
                    cone(np.r_[1.,2*r*(d-alpha@a)/dsq],L)
                p=np.asarray(rr['where']['material']);i=int(np.argmin(np.sum((q-p)**2,axis=1)));one=test[i:i+1];cy=cylinder(float(t),q[i:i+1]);sg=np.array([1.,1.,-1.])
                def score(y):return float(cy(np.concatenate((y,y*sg)))[0])
                grad=np.empty((3,3))
                for k in range(3):
                    for d in range(3):
                        hstep=2e-6*(1+np.linalg.norm(one[0,k]));dd=np.zeros_like(one);dd[0,k,d]=hstep;grad[k,d]=(score(one+dd)-score(one-dd))/(2*hstep)
                row=np.zeros(nv);row[:nc]=-e*np.einsum('ij,ijc->c',grad,D[i,:3]);row[nc+3]=1;linear(row,-score(one)-row[:nc]@c)
            settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=110
            sol=clarabel.DefaultSolver(diags(np.r_[np.full(nc,.002),np.zeros(4)],format='csc'),np.r_[np.zeros(nc),1.,1.6,1.4,3.],
                                      vstack(As,format='csc'),np.asarray(bb),cones,settings).solve()
            if sol.x is None or str(sol.status) not in ('Solved','AlmostSolved'):
                entries.append([str(sol.status)]);break
            v=np.asarray(sol.x[:nc]).reshape(-1,4);v[:,0]=np.clip(v[:,0],0,1);nn=np.maximum(np.linalg.norm(v[:,1:],axis=1),1e-18)
            v[:,1:] *= ((1.-1e-12)*np.minimum(1.,v[:,0]/nn))[:,None];v=v.ravel();trials=[]
            for gain in (1.,.5,.25,.125,.0625,.03125):
                from fractions import Fraction
                cc=c+gain*(v-c)
                def group_ok(group):
                    a0,*b0=map(lambda x:Fraction.from_float(float(x)),group)
                    return 0<=a0<=1 and sum(bi*bi for bi in b0)<=a0*a0
                if not all(group_ok(p) for p in cc.reshape(-1,4)):continue
                m,h0,ii,f=price(cc,end,work)
                if ii:trials.append((merit(m),gain,cc,m))
            if not trials:break
            accepted=[]
            for _,gain,cc,m in sorted(trials,key=lambda x:x[0])[:3]:
                mv,hv,ii,f=price(cc,end,valid)
                if ii:
                    mx=np.maximum(m,mv);accepted.append((merit(mx),gain,cc,mx));hv=np.asarray(hv)
                    for k in range(4):newhot.extend(f[int(np.argmax(hv[:,k]))])
            if not accepted:break
            _,gain,v,m=min(accepted,key=lambda x:x[0]);ok=merit(m)<merit(bestval)-1e-8
            entries.append(dict(iteration=it,accepted=bool(ok),gain=gain,peak=m.tolist(),world_norm=float(np.linalg.norm(v))))
            np.savez_compressed(out/('tested-early-initial-hull-%02d-%d.npz'%(int(end*100),it)),controls=v,duration=end)
            if not ok:break
            c=v.copy();bestval=m.copy()
        records.append(dict(end=end,iterations=entries,peak=bestval.tolist()));cands.append((end,c));save()
        print('TRUE EARLY INITIAL ELLIPSOID AND ALL UNALTERED LATE CAPS',end,entries,flush=True)
        hot.extend(newhot)
    qq=grid(26,53,.621,hot);ttest=np.unique(np.r_[main,other,(main[1:]+main[:-1])/2]);bf=bank(qq,ttest);choices=[(.18,zero),*cands]
    for end,c in choices:
        pk,hh,ii,ff=price(c,end,bf)
        if ii:fresh.append(dict(end=end,norm=np.linalg.norm(c).item(),peak=pk.tolist(),rows=np.asarray(hh).tolist(),times=ttest.tolist(),feet=ff))
        save()
    print('INDEPENDENT EARLY SHARED INITIAL HULL AND FIXED LATE PHYSICAL IMAGE',[(v['end'],v['norm'],v['peak']) for v in fresh],flush=True)

def enclose_real_cylinder(restore,loads,sclock,initial_world,r,out,early,global_best,merit,times,O,C,info):
    from scipy.spatial import cKDTree
    actual=np.load(early)
    if not (np.array_equal(times,actual['times']) and np.max(abs(O-actual['origin']))<1e-13 and np.max(abs(C-actual['matrix']))<1e-13):
        raise ArithmeticError('common initial ellipsoid differs from the attained archive')
    win=min(info['fresh'],key=lambda x:merit(x['peak']));end=win['end'];nc=4*len(actual['centers'])
    if win['norm']==0:c=np.zeros(nc)
    else:
        ids=np.where(np.isclose(actual['durations'],end,rtol=0,atol=1e-12))[0]
        c=actual['controls'][ids[0]]
        if len(ids)!=1 or abs(np.linalg.norm(c)-win['norm'])>1e-10:raise ValueError('unidentified actual hull state')
    def world(t,q):
        before=restore(t,q)
        if not np.any(c):return before
        _,d=loads(q);return before+sclock(t,end)*np.einsum('nibc,c->nib',d,c)
    def waist(t,n):
        u=np.arange(n)/n;z=initial_world(t,np.c_[0*u,u]);p=z[:,0,:2];v=z[:,2,:2];speed=np.linalg.norm(v,axis=1)
        norm=v[:,::-1]*np.array([1.,-1.])/speed[:,None]
        if np.max(abs(z[:,0,2]-z[0,0,2]))>2e-9:raise ArithmeticError('level hard rim lost')
        sign=np.sign(np.mean((normal(z)[:,:2]*norm).sum(1)))
        if np.min(sign*(normal(z)[:,:2]*norm).sum(1))<.999999:raise ArithmeticError('orientation on the hard seam')
        return p,norm,z[0,0,2],sign
    def prepare(p,norm):
        nxt=np.roll(p,-1,axis=0);ed=nxt-p;ell=(ed*ed).sum(1);v=np.roll(norm,-1,axis=0)
        det=norm[:,0]*v[:,1]-norm[:,1]*v[:,0]
        turn=ed[:,0]*np.roll(ed[:,1],-1)-ed[:,1]*np.roll(ed[:,0],-1)
        if min(det)<=0 or min(turn)<=0:raise ArithmeticError('sparse rim normals and chord polygon must be strictly cyclic')
        tangent=norm[:,::-1]*np.array([-1.,1.])
        # Intersection of the two adjacent true supporting lines lies outside the sampled arc.
        along=(ed*v).sum(1)/(tangent*v).sum(1)
        delta=along[:,None]*tangent
        u=np.clip((delta*ed).sum(1)/ell,0.,1.)
        gap=float(np.max(np.linalg.norm(delta-u[:,None]*ed,axis=1)))
        outward=ed[:,::-1]*np.array([1.,-1.])/np.sqrt(ell)[:,None]
        return ed,ell,outward,gap
    def inpoly(p,parts,X):
        ed,ss,nout,gap=parts;vals=[]
        for i in range(0,len(X),32):
            d=X[i:i+32,None,:]-p[None,:,:]
            inside=(np.einsum('ijk,jk->ij',d,nout)<=0).all(1)
            f=np.clip(np.einsum('ijk,jk->ij',d,ed)/ss,0.,1.)
            tmp=d-f[:,:,None]*ed[None,:,:];dis=np.sqrt(np.min(np.einsum('ijk,ijk->ij',tmp,tmp),axis=1))
            vals.extend(np.where(inside,-dis,dis))
        return np.asarray(vals)
    def scan(z,q,p,norm,H,sign):
        phys=sign*normal(z);parts=prepare(p,norm);gap=parts[-1];out=[]
        for sig in (-1.,1.):
            y=z[:,0]+sig*r*phys
            sd=inpoly(p,parts,y[:,:2]);lo=sd-gap+sig*r;hi=sd+sig*r
            dz=np.maximum(abs(y[:,2])-H,0.)
            mind=np.maximum.reduce((lo,-hi,np.zeros(len(z))))
            upper=1-np.hypot(mind,dz)/(2*r)
            centers=p-sig*r*norm
            dd,ii=cKDTree(centers).query(y[:,:2],k=1)
            direct=1-np.hypot(dd,dz)/(2*r)
            if np.any(direct>upper+4e-10):raise ArithmeticError(('geometric bracket contradicted',np.max(direct-upper)))
            out.append((upper,direct,ii))
        maxs=[]
        for k in range(2):
            vals=np.stack([v[k] for v in out]);a,b=np.unravel_index(vals.argmax(),vals.shape)
            maxs.append(dict(value=float(vals[a,b]),sign=2*int(a)-1,foot=q[b].tolist(),hard_material=float(out[a][2][b]/len(p))))
        return dict(upper=maxs[0],witness=maxs[1],hausdorff=gap)
    scores=np.asarray(win['rows']);tr=np.asarray(win['times']);base_rows=np.asarray(global_best['rows']);base_times=np.asarray(global_best['times'])
    chosen=np.unique(np.r_[times,tr[np.argmax(scores,axis=0)],base_times[np.argmax(base_rows,axis=0)],tr[::max(1,len(tr)//11)]])
    bad=[s[-1] for s in win['feet']]+[s[-1] for s in global_best['feet']]
    u=np.arange(97)/97;y=np.array([0.,.00033,.001,.0027,.006,.011,.0203333,.039,.069,.093,.14,.28,.56,.84,.972])
    yy,uu=np.meshgrid(y,u,indexing='ij');q=np.unique(np.round(np.vstack((np.c_[yy.ravel(),uu.ravel()],bad)),14),axis=0)
    report=[];out=Path(out);out.mkdir(parents=True,exist_ok=True)
    def save():
        f=out/'the-true-fifth-sphere-cylinder-with-inner-and-outer-planar-polygons.json';tmp=f.with_suffix('.partial')
        tmp.write_text(json.dumps(dict(parent_gain=global_best['gain'],early_duration=end,early_control_norm=win['norm'],rows=report),separators=(',',':')));tmp.replace(f)
    for t in chosen:
        z=world(float(t),q);P,N,H,sg=waist(float(t),1024)
        coarse=scan(z,q,P[::16],N[::16],H,sg);middle=scan(z,q,P[::4],N[::4],H,sg);fine=scan(z,q,P,N,H,sg)
        # On the worst actual feet use another independent fourfold set of supporting lines.
        loc=np.unique(np.asarray([o[k]['foot'] for o in (coarse,middle,fine) for k in ('upper','witness')]+bad),axis=0)
        extra=world(float(t),loc);hp,hn,hH,hs=waist(float(t),4096);final=scan(extra,loc,hp,hn,hH,hs)
        row=dict(t=float(t),samples=len(q),coarse=coarse,middle=middle,fine=fine,local4096=final)
        report.append(row);save()
        print('TRUE MATERIAL CYLINDER WITH INTERIOR AND EXTERIOR SUPPORT POLYGONS',t,coarse['upper']['value'],fine['upper']['value'],
              fine['witness']['value'],final['witness']['value'],final['hausdorff'],flush=True)
    print('COMPLETE FRESH CAP-TO-CYLINDER WITNESS AND CONTINUOUS-ANGLE ENCLOSURE AT ITS TESTED SITES',
          {key:[max(q[key][val]['value'] for q in report) for val in ('witness','upper')] for key in ('coarse','middle','fine','local4096')},flush=True)
