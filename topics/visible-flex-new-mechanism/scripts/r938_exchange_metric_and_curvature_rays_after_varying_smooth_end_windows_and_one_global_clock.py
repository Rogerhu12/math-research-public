"""Exchange true principal, shared-metric and ordered-pair rays in Cartesian and angle variables."""
import numpy as np
from scipy import sparse
from scipy.optimize import linprog

import r938_release_a_whole_registered_donor_inside_the_actual_bounded_cartesian_sphere as paid
import r938_compute_one_positive_angular_clock_from_two_spectral_cones_on_the_same_cartesian_rings as ac
import r938_vary_both_true_cartesian_collars_and_the_integrable_angular_clock_on_one_bounded_sphere as spatial

cart=paid.cart


def core_rows(groups, fields, disks, coordinates, model, donor, y, mu, cfg, v):
    Q=[coordinates.free_position(donor,y,g) for g in groups]
    bundle=[np.concatenate((J,g.P,D,q)) for g,J,D,q in zip(groups,fields,disks,Q,strict=True)]
    pool,t,u,station,_=paid.direct.work(groups,bundle,paid.Frozen(model),cfg,paid.prior.interest(v,model.a,model.b))
    J,P,D,F=np.split(pool,4)
    return J,t,u,station,spatial.JointRows(coordinates,donor,y,mu,t,u,P,D,F)


def finite_shape_step(J,t,u,station,rows,clock,c,mu,y,global_values,opt,priority,checkpoint=None):
    """Optimize an epigraph of each of the three physical maxima. Clocks are shared by time."""
    donor=rows.donor;gates=rows.gates
    nq=donor.n+gates.n;ng=nq+clock.n;ns=station.max()+1
    P=ng+2*ns;size=P+3
    A=[];rhs=[]
    def hc(ids,vals):
        ids=np.asarray(ids);vals=np.broadcast_to(vals,(len(ids),2))
        j=station[ids]
        return sparse.csr_matrix((vals.ravel(),(np.repeat(np.arange(len(j)),2),
            np.column_stack((j,j+ns)).ravel())),shape=(len(j),2*ns))

    def add(mat,offset,category=-1,H=None):
        m=mat.shape[0]
        D=H if H is not None else sparse.csr_matrix((m,2*ns))
        ep=-np.broadcast_to(np.eye(3)[category],(m,3)) if category>=0 else sparse.csr_matrix((m,3))
        A.append(sparse.hstack((mat,D,ep),format='csr'));rhs.extend(np.broadcast_to(-offset,(m,)))
    def where_top(v,threshold,count):
        ix=np.flatnonzero(v>=threshold)
        if len(ix)>count:ix=ix[np.argpartition(v[ix],-count)[-count:]]
        return ix
    m=donor.net
    ref=np.array([max(1.,global_values['k'][0]*m.radius),global_values['common'][0],
                  np.log1p(global_values['phase'][0])])
    q=clock.jet(c,t,u)
    reindexed=ac.changed_material(J,q,u)
    G=cart.shape(reindexed)[2]
    worst_rays=[]
    def gradient(ids,v):
        return spatial.kinetic_ray(J,clock,c,t,u,ids,v,rows)

    for grad,value,kind in cart.shape_rows(J,m):
        if kind=='curvature':
            idx=where_top(value,max(.65,.66*min(ref[0],value.max())),opt['curvature_rows'])
            category=0;offset=value[idx]
        else:
            idx=where_top(value,-opt['support_watch'],opt['support_rows'])
            category=-1;offset=value[idx]+opt['support_floor']
        if len(idx):
            world=rows.world(grad[idx],idx)
            add(sparse.hstack((world,sparse.csr_matrix((len(idx),clock.n))),format='csr'),offset,category)

    metric=[];phase=[]
    for s in range(ns):
        ids=np.flatnonzero(station==s);gg=G[ids]
        E,F,Z=gg[:,0,0],gg[:,0,1],gg[:,1,1]
        _,ht,hu=paid.sep.shared_clock(E,F,Z,paid.old);H=np.array([ht,hu])
        vals,vec=np.linalg.eigh(gg/np.sqrt(H[None,:,None]*H[None,None,:]))
        for branch,sign in ((0,-1.),(1,1.)):
            v0=sign*(vals[:,branch]-1.)
            ii=where_top(v0,max(.008,.58*min(v0.max(),ref[1])),opt['rays_per_ring'])
            if not len(ii):continue
            v=vec[ii,:,branch]/np.sqrt(H)
            metric.append((ids[ii],np.full(len(ii),sign),v,v0[ii],-sign*vals[ii,branch,None]*v**2*H))
        det=E*Z-F*F
        tr=(E[:,None]*Z+Z[:,None]*E-2*F[:,None]*F)/det[:,None]
        lam=.5*(tr+np.sqrt(np.maximum(0.,tr*tr-4*det[None,:]/det[:,None])))
        log=np.log(lam);k=min(opt['pairs_per_ring'],log.size)
        for ind in np.argpartition(log.ravel(),-k)[-k:]:
            i,j=np.unravel_index(ind,log.shape)
            if i==j or log[i,j]<max(.012,.55*min(ref[2],log.max())):continue
            inv=np.linalg.inv(np.linalg.cholesky(gg[i]))
            ev,V=np.linalg.eigh(inv@gg[j]@inv.T)
            phase.append((ids[i],ids[j],inv.T@V[:,-1],ev[-1]))

    if metric:
        ii,sg,v,offset,dh=[np.concatenate(h) for h in zip(*metric,strict=True)]
        add(gradient(ii,v).multiply(sg[:,None]),offset,1,hc(ii,dh))
    if phase:
        i,j,ray,lam=[np.asarray(h) for h in zip(*phase,strict=True)]
        add(gradient(j,ray).multiply((1/lam)[:,None])-gradient(i,ray),np.log(lam),2)
        h=int(np.argmax(lam))
        worst_rays.append([float(t[i[h]]),float(q[0,i[h]]),float(q[0,j[h]]),float(lam[h])])
    # A single admissible degree-one map is part of the physical definition.
    bern=np.asarray(ac.bernstein_transform(clock.degree,clock.cells),float)
    C=-sparse.kron(sparse.eye(m.nr),sparse.csr_matrix(bern),format='csr')
    add(sparse.hstack((sparse.csr_matrix((C.shape[0],nq)),C)),C@c+opt['theta_derivative_floor']-1.)
    C=gates.simplexes()
    add(sparse.hstack((sparse.csr_matrix((C.shape[0],donor.n)),C,
                       sparse.csr_matrix((C.shape[0],clock.n)))),C@mu-1.)
    # Constrain the first variation on each current active perspective ball.
    B,w=donor.coefficients(y);ball=m.R
    for i,j in zip(*np.nonzero(np.linalg.norm(B,axis=-1)>(1-w)*ball-opt['active_ball_distance']),strict=True):
        length=np.linalg.norm(B[i,j])
        if length==0:continue
        unit=B[i,j]/length;off=0;cols={donor.nb+i*donor.shape[1]+j:ball-unit@donor.C[i,j]}
        for k,idx in enumerate(m.active):
            hit=np.flatnonzero(idx==j)
            if len(hit):cols[off+i*len(idx)+int(hit[0])]=unit[k]
            off+=m.sizes[k]
        mat=sparse.csr_matrix((list(cols.values()),([0]*len(cols),list(cols))),shape=(1,ng))
        add(mat,length-(1-w[i,j])*ball)
    base=sparse.vstack(A,format='csr');r=np.array(rhs)
    alpha=y[donor.nb:]
    bds=[(-opt['xyz_step'],opt['xyz_step'])]*donor.nb
    bds+=[(max(-x,-opt['alpha_step']),min(1.-x,opt['alpha_step'])) for x in alpha]
    bds+=[(max(-x,-opt['collar_step']),min(1.-x,opt['collar_step'])) for x in mu]
    bds+=[(-opt['angle_step'],opt['angle_step'])]*clock.n
    bds+=[(-opt['shared_profile_step'],opt['shared_profile_step'])]*(2*ns)
    bds+=[(0.,None)]*3
    scale=np.maximum(ref,[1.,.07,.09]);objective=np.r_[np.zeros(P),np.asarray(priority)/scale]
    result=linprog(objective,A_ub=base,b_ub=r,bounds=bds,method='highs',
                   options={'time_limit':float(opt['joint_primary_seconds'])})
    info=dict(success=bool(result.success),message=result.message,rows=base.shape[0],physical_sites=len(t),
              shared_times=int(ns),old_targets=ref.tolist(),active_ordered_sample=worst_rays)
    if not result.success:return None,info
    if checkpoint is not None:checkpoint(result.x[:ng],result.x[-3:],info)
    # Keep almost all predicted improvement and select a smaller physical direction.
    I=sparse.eye(ng,format='csr')
    selector=sparse.hstack((I,sparse.csr_matrix((ng,size-ng))),format='csr')
    ext=sparse.vstack([sparse.hstack((base,sparse.csr_matrix((base.shape[0],ng)))),
        sparse.hstack((sparse.csr_matrix(objective[None,:]),sparse.csr_matrix((1,ng)))),
        sparse.hstack((selector,-I)),sparse.hstack((-selector,-I))],format='csr')
    starting_eval=np.dot(objective[-3:],ref)
    cutoff=result.fun+.06*max(0.,starting_eval-result.fun)+1e-8
    weights=np.r_[np.ones(donor.nb),.2*np.ones(donor.ns),.035*np.ones(gates.n),.22*np.ones(clock.n)]
    repair=linprog(np.r_[np.zeros(size),weights],A_ub=ext,b_ub=np.r_[r,cutoff,np.zeros(2*ng)],
                   bounds=[*bds,*([(0.,None)]*ng)],method='highs',
                   options={'time_limit':float(opt['joint_secondary_seconds'])})
    x=repair.x[:size] if repair.success else result.x
    info.update(first_epigraph=result.x[-3:].tolist(),selected_epigraph=x[-3:].tolist(),sparse_message=repair.message)
    return np.split(x[:ng],[donor.n,nq]),info
