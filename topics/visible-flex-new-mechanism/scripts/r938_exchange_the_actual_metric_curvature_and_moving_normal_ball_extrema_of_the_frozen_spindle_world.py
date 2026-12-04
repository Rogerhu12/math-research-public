"""A moving active set for the complete Cartesian spindle on its fixed registered metric."""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from scipy.spatial import cKDTree
import r938_project_the_two_material_tangents_and_the_covariant_cartesian_second_derivatives_of_the_complete_spindle as sp

def features(W,p,lam):
    T,U,N,area=sp.unit_columns(W,lam,p)
    G=np.empty((len(T),2,2));G[:,0,0]=sp.dot(T,T);G[:,0,1]=G[:,1,0]=sp.dot(T,U);G[:,1,1]=sp.dot(U,U)
    I=np.empty_like(G);I[:,0,0]=sp.dot(W[3],N)/lam**2;I[:,0,1]=I[:,1,0]=sp.dot(W[4],N)/(lam*p)
    I[:,1,1]=sp.dot(W[5],N)/p**2
    ev,vec=np.linalg.eigh(G)
    C=np.linalg.inv(np.linalg.cholesky(G))
    cur,V=np.linalg.eigh(C@I@C.transpose(0,2,1))
    return T,U,N,area,ev,vec,cur,C.transpose(0,2,1)@V


def worst(values,t,u,options,count):
    # One representative for each angular/radial cell, with finer resolution at the true left peak.
    ri=np.searchsorted(options['active_t_edges'],t);ui=(np.mod(u,2*np.pi)*options['angle_cells']/(2*np.pi)).astype(int)
    key=ri*options['angle_cells']+ui
    idx=np.argsort(-values,kind='stable');_,j=np.unique(key[idx],return_index=True)
    top=idx[np.sort(j)[:count]]
    near=abs(t-options['focus_center'])<=options['focus_width'];ix=np.flatnonzero(near)
    if len(ix):
        rank=ix[np.argsort(-values[ix])]
        _,j=np.unique(ui[rank],return_index=True)
        top=np.unique(np.r_[top,rank[np.sort(j)[:options['focus_per_family']]]])
    return top


def physical_rows(g,W,B,H,options):
    basis=g.basis;fac=g.f;t=g.s;u=g.u;p,v,acc,lam,prime=g.param
    T,U,N,area,E,V,K,axes=features(W,p,lam)
    ncol=3*basis.n;rows=[];vals=[];families=[]
    def add(ids,q0,q1,q2,q3,q4,q5,values,fam):
        X=np.zeros((len(ids),3,basis.n))
        for xyz in range(3):
            for (i,j),q in zip(sp.ORD,(q0,q1,q2,q3,q4,q5),strict=True):
                if q is not None:X[:,xyz]+=q[:,xyz,None]*basis.matrix(fac,i,j,xyz,ids)
        rows.extend(X.reshape(-1,ncol));vals.extend(values);families.extend([fam]*len(ids))
    for mode,sign in ((0,-1),(1,1)):
        vv=sign*(E[:,mode]-1);ix=worst(vv,t,u,options,options['metric_sites']);a,b=V[ix,:,mode].T
        ray=a[:,None]*T[ix]+b[:,None]*U[ix]
        add(ix,None,2*sign*ray*(a/lam[ix])[:,None],2*sign*ray*(b/p[ix])[:,None],None,None,None,vv[ix],0)
        vv=sign*K[:,mode]/B-1;ix=worst(vv,t,u,options,options['curvature_sites']);a,b=axes[ix,:,mode].T
        a/=lam[ix];b/=p[ix];vec=a[:,None]*W[1,ix]+b[:,None]*W[2,ix]
        d2=a[:,None]**2*W[3,ix]+(2*a*b)[:,None]*W[4,ix]+b[:,None]**2*W[5,ix]
        normal=N[ix];gN=(d2-sp.dot(d2,normal)[:,None]*normal)/(area[ix]*lam[ix]*p[ix])[:,None]
        h=-2*K[ix,mode,None]*vec
        q1=(np.cross(gN,W[2,ix])+a[:,None]*h)*sign/B
        q2=(np.cross(W[1,ix],gN)+b[:,None]*h)*sign/B
        add(ix,None,q1,q2,sign/B*a[:,None]**2*normal,(2*sign/B*a*b)[:,None]*normal,
            sign/B*b[:,None]**2*normal,vv[ix],1)
    rr=np.linalg.norm(W[0],axis=1);ix=worst(rr,t,u,options,options['radius_sites'])
    add(ix,W[0,ix]/(H*rr[ix,None]),None,None,None,None,None,rr[ix]/H-1,4)
    X,normals=sp.half_cloud(W[0],N,g.fixed);half=len(X)//2;n=len(t);tree=cKDTree(X)
    reflect=np.array([1.,1.,-1.])
    for sign,fam in ((-1,2),(1,3)):
        d,js=tree.query(X+sign/B*normals,k=8);ids=np.arange(len(X));valid=np.sum((X[js]-X[:,None])**2,axis=2)>1e-19
        selected=(ids%half<n)[:,None]|(js%half<n)
        dd=np.where(valid&selected,d,np.inf);first=dd.argmin(axis=1)
        J=js[ids,first];pen=1-B*dd[ids,first];order=np.argsort(-pen)
        chosen=[];seen=set()
        for i in order:
            if not np.isfinite(pen[i]) or len(chosen)>=options['ball_sites']:break
            j=J[i];a,b=i%half,j%half
            key=(int(a),int(b))
            if key in seen:continue
            seen.add(key);chosen.append(int(i))
        for i in chosen:
            j=int(J[i]);di=float(d[i,first[i]])
            if di<1e-9:continue
            ray=(X[j]-X[i]-sign/B*normals[i])/di
            row=np.zeros((3,basis.n))
            def column(k,du,dt,d0):
                l=k%half
                if l>=n:return
                f=reflect if k>=half else np.ones(3)
                for xyz in range(3):
                    row[xyz]+=f[xyz]*(d0[xyz]*basis.matrix(fac,0,0,xyz,[l])[0]
                         +dt[xyz]*basis.matrix(fac,1,0,xyz,[l])[0]+du[xyz]*basis.matrix(fac,0,1,xyz,[l])[0])
            zero=np.zeros(3);column(i,zero,zero,B*ray);column(j,zero,zero,-B*ray)
            a=i%half
            if a<n:
                ca=ray*reflect if i>=half else ray;gN=sign*(ca-normals[a]*np.dot(normals[a],ca))/(area[a]*lam[a]*p[a])
                column(a,np.cross(W[1,a],gN),np.cross(gN,W[2,a]),zero)
            rows.append(row.ravel());vals.append(float(pen[i]));families.append(fam)
    return np.array(rows),np.array(vals),np.array(families,dtype=int)


def exchange(grids,states,target,B,H,options,step):
    C=[];V=[];F=[]
    for g,W in zip(grids,states,strict=True):
        a,b,f=physical_rows(g,W,B,H,options);C.append(a);V.append(b);F.append(f)
    C=np.vstack(C);V=np.concatenate(V);F=np.concatenate(F)
    # Scale every coefficient by its observable effect, retaining independent local shape functions.
    scale=1/np.maximum(np.max(abs(C),axis=0),options['coefficient_floor'])
    gain=options['coefficient_size'][step%len(options['coefficient_size'])]
    scale*=gain
    ep=np.eye(5)[F]
    Q=np.column_stack((C*scale,-ep));rhs=-V
    # Every site in the small-s full-angle grid also participates in separation of true all-six derivative trust.
    cuts=[Q];cval=[rhs];reports=[];solution=None
    c=np.r_[np.zeros(C.shape[1]),options['family_weights']]
    current=np.array([max(0.,np.max(V[F==j]),target[j]) for j in range(5)])
    bounds=[(-1,1)]*C.shape[1]+[(0,float(k)) for k in current+np.array(options['linear_slack'])]
    for ex in range(options['exchanges']):
        A=csr_matrix(np.vstack(cuts));b=np.concatenate(cval)
        res=linprog(c,A_ub=A,b_ub=b,bounds=bounds,method='highs')
        log=dict(success=bool(res.success),status=int(res.status),message=str(res.message),rows=int(A.shape[0]))
        reports.append(log)
        if not res.success:break
        d=res.x[:C.shape[1]]*scale;solution=d
        new=[];upper=[];trust=np.array(options['jet_trust'])
        for g in grids:
            D=g.change(d)
            for k,(i,j) in enumerate(sp.ORD):
                n=np.linalg.norm(D[k],axis=1);ratio=n/trust[k]
                ix=worst(ratio,g.s,g.u,options,options['trust_sites'])
                ix=ix[ratio[ix]>1.0001]
                if len(ix):
                    r=D[k,ix]/n[ix,None]
                    J=np.concatenate([r[:,axis,None]*g.basis.matrix(g.f,i,j,axis,ix) for axis in range(3)],axis=1)
                    new.append(np.column_stack((J*scale,np.zeros((len(ix),5)))));upper.extend([trust[k]]*len(ix))
        log.update(epigraph=res.x[-5:].tolist(),linear_families=[float((V+C@d)[F==j].max()) for j in range(5)],
                   added_trust_equations=sum(len(a) for a in new))
        if not new or ex==options['exchanges']-1:break
        cuts+=new;cval.append(np.array(upper))
    if solution is None:return None,reports
    trust=np.array(options['jet_trust'])
    peak=np.max([np.linalg.norm(g.change(solution),axis=2).max(axis=1) for g in grids],axis=0)
    factor=float(min(1,np.min(trust/np.maximum(1e-15,peak))))
    reports[-1].update(actual_work_six=peak.tolist(),final_trust_factor=factor)
    return factor*solution,reports
