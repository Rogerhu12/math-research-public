"""An independent whole-space step on the fixed initial helical metric."""
import numpy as np
from scipy.spatial.transform import Rotation
from r938_all_fraction_metric_minors_and_ordered_short_chords_of_the_moving_keyframes import physical_jets
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import parameter
from r938_two_rigid_parities_for_the_labelled_material_amplitude import kabsch
from r938_true_meshes_and_fixed_reference_grams_for_the_bending_disk import dot,norm

from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import bracket,pair_field

def step(work,controls,times,tau,reg,trust,hot,nodes,cell,sweep,width):
    """Assemble J^T J and J^T r for a common two-keyframe Cartesian position interval. The old endpoints can move."""
    n=len(nodes);nvar=work[0].nvar
    block=[j for j in (cell-1,cell) if j>0]
    spin=work[0].spun_cart
    index=np.roll(np.arange(spin),-(13*sweep+cell*7))
    other=np.roll(np.arange(spin,nvar-6),-(7*sweep+cell*5))
    selected=np.unique(np.r_[index[:width],other[:22]])
    dim=3*len(selected);nb=len(block)
    normal=np.zeros((nb*dim,nb*dim));target=np.zeros(nb*dim);classes={}
    for mesh in work:
        for t in times:
            mesh.select(t)
            x=pair_field(nodes,controls,t)
            q=np.stack((x,np.zeros_like(x)))
            r,a=mesh.sample(q,1.,tau);Y,normals,G,dirs,lam,F,curv,balls,P,ns=a
            local=np.zeros((dim,dim));gradient=np.zeros(dim)
            left,h=bracket(nodes,t)
            time_weights=np.zeros(n);time_weights[left]=1.-h;time_weights[left+1]=h
            temporal=time_weights[block]
            def add(name,D,v,weight,unused_time):
                v=np.atleast_1d(v)*weight
                design=np.ascontiguousarray(np.asarray(D).reshape(len(v),nvar,3)[:,selected,:]).reshape(len(v),dim)
                design*=weight
                if not np.isfinite(design).all() or not np.isfinite(v).all():
                    raise ArithmeticError('nonfinite '+name)
                local[:]+=design.T@design
                gradient[:]+=design.T@v
                classes[name]=classes.get(name,0)+len(v)
            b=mesh.b;T,V,A,M,C=np.moveaxis(Y[:,1:],1,0);free=np.flatnonzero(np.any(b!=0,axis=(1,2)))
            D=mesh.contact_derivatives()
            def joint(idx,terms):
                v=np.zeros((len(idx),nvar,3))
                for k,w in terms.items():
                    v+=b[idx,k,:,None]*w[:,None,:]
                    v[:,-6:]+=np.einsum('njd,nd->nj',D[idx,k],w,optimize=True).reshape(len(idx),6,3)
                return v
            for ids,cap_target,_ in mesh.cap_targets:
                select=np.unique(np.linspace(0,len(ids)-1,min(96,len(ids)),dtype=int))
                seen=ids[select]
                ideal=cap_target[select]
                for component,d in enumerate(np.eye(3)):
                    direction=np.tile(d,(len(seen),1))
                    add('two independently mobile cap pose fields',joint(seen,{0:direction})/.105,
                        (Y[seen,0,component]-ideal[:,0,component])/.105,.62/np.sqrt(len(seen)),t)
                    for j in range(2):
                        weight=mesh.W[seen,j]
                        real=np.einsum('ni,ni->n',weight,Y[seen,1:3,component]-ideal[:,1:3,component])
                        add('cap tangents in a common fitted proper rigid frame',
                            joint(seen,{1:weight[:,0,None]*d,2:weight[:,1,None]*d}),
                            real,.84/np.sqrt(len(seen)),t)
            if mesh.phase==1.:
                for part in mesh.registration['components']:
                    ids=np.array(part['support'],dtype=int);weights=np.array(part['weights'])
                    _,_,res=kabsch(mesh.f[ids,0],P[ids],weights,part['parity'])
                    weights/=weights.sum()
                    rms=np.sqrt(np.einsum('n,nd,nd->',weights,res,res))
                    if rms>0:
                        grad=np.einsum('n,nj,nd->jd',weights,b[ids,0],res)/rms
                        add('material amplitude across each rigid-motion parity',grad[None],
                            np.array([min(0.,rms-.285)]),9.,t)
                for key,want,weight in [('chord_record',.285,6.),('shortening_record',.58,5.)]:
                    pair=r[key];i,j=pair['indices'];old=np.linalg.norm(mesh.f[j,0]-mesh.f[i,0])
                    delta=P[j]-P[i];now=np.linalg.norm(delta)
                    if now<=0:continue
                    slope=-(.5*np.sign(old-now) if key=='chord_record' else 1.)
                    J=slope*((b[j,0]-b[i,0])[:,None]*(delta/now))[None]
                    add('active largest labelled chord difference and independent image contraction',
                        J,np.array([min(0.,pair['observed']-want)]),weight,t)
            # True Frenet direction of every resolved measured curve. Freeze the discrete sign for differentiation.
            U,P0,acc,B,den,good,sg,delta=mesh.geodata
            active=np.flatnonzero(good)
            err=np.linalg.norm(delta[active],axis=1)
            pick=active[np.argsort(-err)[:2*hot]]
            coarse=active[np.unique(np.linspace(0,len(active)-1,min(400,len(active)),dtype=int))]
            def frenet_rows(ids,k):
                d=np.eye(3)[k]
                proj=(d-B[ids,k,None]*B[ids])*(sg[ids]/den[ids])[:,None]
                at=np.cross(acc[ids],proj);ac=np.cross(proj,P0[ids])
                terms={a:-mesh.PP[ids,a,None]*ac for a in range(1,6)}
                for a in (0,1):
                    terms[a+1]+=mesh.ax[ids,a,None]*d-mesh.tr[ids,a,None]*at
                return joint(mesh.side[ids],terms)
            for k in range(3):
                for ids,weight in ((pick,2.5),(coarse,1.10)):
                    add('normalized axial velocity equals the actual signed space-curve binormal',
                        frenet_rows(ids,k),delta[ids,k],weight/np.sqrt(len(ids)),t)
                for ring in mesh.ringrows:
                    if np.all(good[ring]):
                        add('complete latitude mean position derivative and signed binormal transport',
                            frenet_rows(ring,k).mean(axis=0)[None],np.array([delta[ring,k].mean()]),
                            1.2/np.sqrt(len(mesh.ringrows)),t)
            ids=mesh.side;Z=Y[ids,1:3]
            A0=np.einsum('ni,nid->nd',mesh.ax,Z);P0=np.einsum('ni,nid->nd',mesh.tr,Z)
            for tag,delta,vecA,vecP in (
                    ('helical axial relative Gram',dot(A0,A0)-1,2*A0,np.zeros_like(P0)),
                    ('helical material shear',dot(A0,P0),P0,A0),
                    ('circular material speed',dot(P0,P0)-1,np.zeros_like(A0),2*P0)):
                for rank,weight in ((np.arange(len(ids)),.83),(np.argsort(-abs(delta))[:hot],1.60)):
                    sel=ids[rank]
                    au=mesh.ax[rank];pv=mesh.tr[rank]
                    E0=au[:,0,None]*vecA[rank]+pv[:,0,None]*vecP[rank]
                    E1=au[:,1,None]*vecA[rank]+pv[:,1,None]*vecP[rank]
                    add(tag,joint(sel,{1:E0,2:E1}),delta[rank],weight/np.sqrt(len(sel)),t)
            Z=Y[mesh.side]
            P0=np.einsum('ni,nid->nd',mesh.tr,Z[:,1:3])
            U0=np.einsum('ni,nid->nd',mesh.ax,Z[:,1:3])
            PP=np.einsum('ni,nid->nd',mesh.PP,Z)
            for name,first,op in (('transverse material acceleration',P0,mesh.tr),
                                   ('transverse geodesic inside the sheared metric',U0,mesh.ax)):
                error=tau*np.sum(first*PP,axis=1)
                sel=np.argsort(-abs(error))[:2*hot]
                terms={k:tau*mesh.PP[sel,k,None]*first[sel] for k in range(1,6)}
                for k in range(2):terms[k+1]+=tau*op[sel,k,None]*PP[sel]
                add(name,joint(mesh.side[sel],terms),error[sel],.72/np.sqrt(len(sel)),t)
            dual=np.linalg.solve(G,Y[:,1:3])
            for j in range(2):
                err=lam[:,j]-1.;ii=free[np.argsort(-abs(err[free]))[:hot]]
                for ids,weight in ((ii,1.7/np.sqrt(len(ii))),(free,1./np.sqrt(len(free)))):
                    m=dirs[ids,0,j];a=dirs[ids,1,j];vv=m[:,None]*T[ids]+a[:,None]*V[ids]
                    add('relative metric eigenvalue',joint(ids,{1:2*m[:,None]*vv,2:2*a[:,None]*vv}),err[ids],weight,t)
                small=free[np.argsort(lam[free,j])[:hot]]
                sm=np.sqrt(lam[small,j])
                m=dirs[small,0,j];a=dirs[small,1,j];vv=(m[:,None]*T[small]+a[:,None]*V[small])/sm[:,None]
                add('actual least stretch',joint(small,{1:m[:,None]*vv,2:a[:,None]*vv}),np.minimum(sm-.65,0),2./np.sqrt(len(sm)),t)
                ids=free[np.argsort(-abs(curv[free,j]))[:hot]]
                bend=curv[ids,j];sel=abs(bend)*tau>.90;ids=ids[sel]
                if not len(ids):continue
                bend=curv[ids,j];m=F[ids,0,j];a=F[ids,1,j];nn=normals[ids]
                h=m[:,None]**2*A[ids]+2*(m*a)[:,None]*M[ids]+a[:,None]**2*C[ids]
                vv=m[:,None]*T[ids]+a[:,None]*V[ids]
                J=joint(ids,{1:-dot(h,dual[ids,0])[:,None]*nn-2*(bend*m)[:,None]*vv,
                    2:-dot(h,dual[ids,1])[:,None]*nn-2*(bend*a)[:,None]*vv,
                    3:m[:,None]**2*nn,4:2*(m*a)[:,None]*nn,5:a[:,None]**2*nn})
                add('signed normalized principal curvature',J/bend[:,None,None],
                    np.log(np.maximum(abs(bend)*tau,1.e-12)),2.2/np.sqrt(len(ids)),t)
            contact=[];gap=[]
            for score,i,j,sg in balls:
                if score<=.90:continue
                if (i,j) in mesh.short.index:
                    J=mesh.short.row(i,j,ns,dual,D)
                    if np.any(J):
                        contact.append(J);gap.append(np.log(score))
                    continue
                d=P[j]-P[i];rr=d@d
                if rr<=0:continue
                # At the active worst branch differentiate log(2 tau |n.d| / |d|^2).
                v=ns[i]/(ns[i]@d)-2*d/rr
                J=joint(np.array([j]),{0:v[None]})[0]-joint(np.array([i]),{
                    0:v[None],1:((d@dual[i,0])*ns[i]/(ns[i]@d))[None],
                    2:((d@dual[i,1])*ns[i]/(ns[i]@d))[None]})[0]
                if np.any(J):
                    contact.append(J);gap.append(np.log(score))
            if gap:add('both signed source normal balls',np.array(contact),gap,2.4/np.sqrt(len(gap)),t)
            # D0 is fixed. There is no derivative of the separately held initial shell.
            ids=free
            add('spatial second derivative regularization',joint(ids,{3:np.tile([0.,0.,1.],(len(ids),1))}),
                np.zeros(len(ids)),.014/np.sqrt(len(ids)),t)
            normal+=np.kron(np.outer(temporal,temporal),local)
            target+=np.kron(temporal,gradient)
    # Column equilibration followed by compensated positive diagonal damping.
    scale=1./np.sqrt(np.maximum(.01,np.diag(normal)+reg**2))
    matrix=scale[:,None]*(normal+reg**2*np.eye(len(scale)))*scale[None,:]
    ds=(np.linalg.solve(matrix,-scale*target)*scale).reshape(nb,len(selected),3)
    ds/=max(1.,float(np.linalg.norm(ds,axis=2).max())/trust)
    result=np.zeros_like(controls)
    for j,i in enumerate(block):result[i,selected]=ds[j]
    return result,dict(row_classes=classes,actual_phases=list(times),selected_columns=selected.tolist(),
        time_control_indices=block,normal_size=int(len(scale)),linearized_residual_work=float(target@ds.ravel()))

def split_tangent(tangents):
    gram=tangents@tangents.transpose(0,2,1)
    eig,basis=np.linalg.eigh(gram)
    if np.any(eig[:,0]<=0):
        raise ArithmeticError('rank-deficient measured endpoint in the local frame interpolation')
    sigma=np.sqrt(eig)
    stretch=(basis*sigma[:,None,:])@basis.transpose(0,2,1)
    unit=np.linalg.solve(stretch,tangents)
    frame=np.concatenate((unit,np.cross(unit[:,0],unit[:,1])[:,None]),axis=1)
    return stretch,frame,sigma

def reference_hessian(mesh,jets):
    dual=np.linalg.solve(mesh.g,mesh.f[:,1:3])
    gamma=mesh.f[:,[3,4,5]]@dual.transpose(0,2,1)
    h=jets[:,[3,4,5]]-gamma@jets[:,1:3]
    h=h[:,[0,1,1,2]].reshape(len(h),2,2,-1)
    value=np.einsum('nai,nbj,nijd->nabd',mesh.W,mesh.W,h,optimize=True)
    return value[:,[0,0,1],[0,1,1]]

def polar_frame_field(meshes,controls,nodes,k,tau,trust,regularization):
    if k<=0 or k>=len(nodes)-1:raise ValueError('a physical intermediate keyframe is required')
    a,t,b=nodes[k-1:k+2]
    h=(parameter(t)-parameter(a))/(parameter(b)-parameter(a))
    nvar=meshes[0].nvar-6
    lhs=np.zeros((nvar,nvar));rhs=np.zeros((nvar,3));numbers=[]
    for mesh in meshes:
        x0=physical_jets(mesh,a,controls[k-1]);xm=physical_jets(mesh,t,controls[k]);x1=physical_jets(mesh,b,controls[k+1])
        t0=mesh.W@x0[:,1:3];t1=mesh.W@x1[:,1:3]
        s0,f0,v0=split_tangent(t0);s1,f1,v1=split_tangent(t1)
        rot=Rotation.from_matrix(f0.transpose(0,2,1)@f1).as_rotvec()
        move0=Rotation.from_rotvec(h*rot).as_matrix()
        move1=Rotation.from_rotvec((h-1.)*rot).as_matrix()
        sm=(1.-h)*s0+h*s1
        target=sm@(f0@move0)[:,:2]
        h0=reference_hessian(mesh,x0);h1=reference_hessian(mesh,x1)
        target2=(1.-h)*(h0@move0)+h*(h1@move1)
        def fit(B,res,w):
            B=B[:,:,:nvar].reshape(-1,nvar);res=res.reshape(-1,3)
            lhs[:]+=(w*w/len(res))*(B.T@B)
            rhs[:]+=(w*w/len(res))*(B.T@res)
        fit(mesh.W@mesh.b[:,1:3],target-mesh.W@xm[:,1:3],1.)
        fit(reference_hessian(mesh,mesh.b),target2-reference_hessian(mesh,xm),.26*tau)
        fit(mesh.b[:,0:1],((1.-h)*x0[:,0]+h*x1[:,0]-xm[:,0])[:,None],.11/tau)
        numbers.append(dict(material_points=len(x0),maximum_relative_frame_angle=float(np.linalg.norm(rot,axis=1).max()),
            endpoint_minimum_stretch=min(float(v0.min()),float(v1.min())),endpoint_maximum_stretch=max(float(v0.max()),float(v1.max())),
            gradient_target_rms=float(np.sqrt(np.mean((target-mesh.W@xm[:,1:3])**2))),
            hessian_target_rms=float(np.sqrt(np.mean((target2-reference_hessian(mesh,xm))**2)))))
    scale=1./np.sqrt(np.maximum(.01,np.diag(lhs)+regularization**2))
    delta=scale[:,None]*np.linalg.solve(scale[:,None]*(lhs+regularization**2*np.eye(nvar))*scale[None,:],scale[:,None]*rhs)
    delta/=max(1.,np.linalg.norm(delta,axis=1).max()/trust)
    answer=np.zeros_like(controls);answer[k,:nvar]=delta
    return answer,dict(node=k,time=float(t),fraction=float(h),local_frame_observations=numbers)
