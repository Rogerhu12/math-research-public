"""Spatial directions which change the actual boundary vector areas and lengths of many material disks."""
import numpy as np
from scipy.optimize import linprog,least_squares
from scipy import sparse
from r935_gauss_principal_pairs_and_joint_cartesian_jet_recovery import Basis
from r935_material_rectangle_vector_areas_and_reach_from_its_boundary_nodes import Cover,make_rectangles


def axis_fields(W,grids,phases,basis,tau,config,sites):
    phase_angles=np.unique(np.r_[np.pi*np.asarray(config['angular_fractions']),np.asarray(phases)])
    locations=[(float(y),float(p)) for y,p in sites]
    rect=[]
    for dy,dp in config['halfwidths']:
        rect.extend(make_rectangles(config['range'],phase_angles,(dy,dp),locations))
    C=Cover(W.base,list(dict.fromkeys(rect)),config['eta'],config['subdivisions'])
    P,av=C.shape(W);low,high=C.bounds(tau);q0=np.linalg.norm(av,axis=1)
    result=C.observation(P,av,tau,config['common_floor'])
    normals=av/np.maximum(q0[:,None],1.e-14)
    small=q0<1.e-14
    if np.any(small):
        rect=np.asarray(C.records)[small];a,b,c,d=rect.T
        t=W.orbit((a+b)/2,(c+d)/2,0.)['six'][:,1:3]
        w=np.cross(t[:,0],t[:,1]);normals[small]=w/np.linalg.norm(w,axis=1,keepdims=True)
    M=basis.matrices(C.y,C.p)[0];current=av/C.mass[:,None]
    all_edge=C.chord_data(P);ch=np.linalg.norm(all_edge,axis=1);lower_edge,upper_edge=C.chord_bounds(tau)
    risk=np.maximum((lower_edge-ch)/upper_edge,ch/upper_edge-1)
    rank=np.argsort(risk,kind='stable')[::-1][:config['edge_rows']]
    edge_ids,next_ids=C.ends[rank].T;dphi=(M[next_ids]-M[edge_ids]).toarray()
    d0=all_edge[rank]/upper_edge[rank,None];e0=ch[rank]/upper_edge[rank]
    target_low=lower_edge[rank]/upper_edge[rank];target_norm=d0/np.maximum(e0[:,None],1.e-14)
    axes=np.asarray(config['axes'],float);axes/=np.linalg.norm(axes,axis=1,keepdims=True)
    if config.get('add_active_axis',True):
        worst=int(np.argmax(low-q0/C.mass));n=normals[worst]
        if np.linalg.norm(n)>0:
            basis_vector=np.eye(3)[np.argmin(abs(n))]
            a=np.cross(n,basis_vector);a/=np.linalg.norm(a);axes=np.vstack((axes,a,np.cross(n,a)))
    fields=[];info=[]
    for axis in axes:
        if any(abs(float(axis@u))>1-1.e-9 for u in [x['axis'] for x in info]):continue
        J=C.linear_areas(P,M,axis)/C.mass[:,None,None];N=J.shape[1]
        # Frozen support directions give the true sufficient lower areas for this fixed-axis step.
        A=list(-np.einsum('nkd,nd->nk',J,normals));b=list(np.einsum('nd,nd->n',current,normals)-low)
        Jedge=dphi[:,:,None]*axis[None,None,:]/upper_edge[rank,None,None]
        unit_edges=target_norm.copy();unit_edges[e0<1.e-14]=axis
        A.extend(-np.einsum('nkd,nd->nk',Jedge,unit_edges));b.extend((np.sum(d0*unit_edges,axis=1)-target_low).tolist())
        def add_cuts(target,origin,jac,limits):
            length=np.linalg.norm(target,axis=1);use=length>1.e-14
            u=target[use]/length[use,None]
            A.extend(np.einsum('nkd,nd->nk',jac[use],u));b.extend((limits[use]-np.sum(origin[use]*u,axis=1)).tolist())
        add_cuts(current,current,J,high);add_cuts(d0,d0,Jedge,np.ones(len(d0)))
        v=np.zeros(N);rec=[]
        for k in range(config['cuts']):
            lp=linprog(np.r_[np.zeros(N),1.],A_ub=np.column_stack((A,-np.ones(len(b)))),b_ub=np.asarray(b),
                       bounds=[(-config['trust'],config['trust'])]*N+[(0,None)],method='highs')
            if not lp.success:rec.append(dict(status=lp.message));break
            v=lp.x[:-1];t=float(lp.x[-1]);aa=current+np.einsum('nkd,k->nd',J,v);ee=d0+np.einsum('nkd,k->nd',Jedge,v)
            upper=np.linalg.norm(aa,axis=1)-high;ed=np.linalg.norm(ee,axis=1)-1
            lower=low-np.sum(aa*normals,axis=1)
            rec.append(dict(epigraph=t,frozen_lower=float(lower.max()),true_upper=float(upper.max()),selected_edges=float(ed.max())))
            if max(upper.max(),ed.max())<=t+config['cut_tolerance']:break
            am=upper>t+config['cut_tolerance'];em=ed>t+config['cut_tolerance']
            if np.any(am):add_cuts(aa[am],current[am],J[am],high[am])
            if np.any(em):add_cuts(ee[em],d0[em],Jedge[em],np.ones(em.sum()))
        # Remove unsupported high-frequency changes on a minimax face. The actual finite conditions are rechecked afterwards.
        if rec and 'epigraph' in rec[-1]:
            mat=sparse.csr_matrix(np.asarray(A))
            ai=np.arange(N).reshape(basis.raw.radial_count,basis.raw.count)
            index=[(u.ravel(),w.ravel(),z.ravel()) for u,w,z in (
                (np.roll(ai,1,axis=1),ai,np.roll(ai,-1,axis=1)),(ai[:-2],ai[1:-1],ai[2:])) if u.size]
            rr=[];cc=[];vv=[];off=0
            for left,mid,right in index:
                rows=np.arange(len(left))+off;off+=len(left)
                rr.extend(np.tile(rows,3));cc.extend(np.r_[left,mid,right]);vv.extend(np.repeat([1.,-2.,1.],len(left)))
            S=sparse.csr_matrix((vv,(rr,cc)),shape=(off,N));ident=sparse.eye(off)
            C1=sparse.hstack((mat,-mat,sparse.csr_matrix((len(b),off))))
            B=sparse.vstack((C1,sparse.hstack((S,-S,-ident)),sparse.hstack((-S,S,-ident))),format='csr')
            selection=linprog(np.r_[np.ones(2*N),config['difference_cost']*np.ones(off)],A_ub=B,
                    b_ub=np.r_[np.asarray(b)+rec[-1]['epigraph']+2*config['cut_tolerance'],np.zeros(2*off)],
                    bounds=[(0.,config['trust'])]*(2*N)+[(0.,None)]*off,method='highs')
            if selection.success:v=selection.x[:N]-selection.x[N:2*N]
            rec[-1]['smooth_selection']=selection.message
        co=v[:,None]*axis
        # The finite area must agree componentwise with the exact-affine common-line expression at the same vertices.
        trial=P+(M@co)[C.index];Z=trial-trial[:,:1];new=.5*np.sum(np.cross(Z,np.roll(Z,-1,axis=1)),axis=1)
        predicted=av+np.einsum('nkd,k->nd',J,v)*C.mass[:,None]
        debit=float(np.max(abs(new-predicted)))
        if not np.isfinite(debit) or debit>1.e-9:raise ArithmeticError('finite polygon and supporting model disagree')
        measures=C.observation(trial,new,tau,config['common_floor'])
        info.append(dict(axis=axis.tolist(),cuts=rec,finite_area_error=debit,actual_lower=measures['max_lower'],
                         actual_upper=measures['max_upper'],actual_edge=max(measures['largest_edge_row'],measures['actual_intrinsic_chord_row'])))
        fields.append(co)
    if len(fields)>1:
        F=np.stack(fields);U=np.stack([M@v for v in fields]);K=U[:,C.index]
        ends0,ends1=C.ends.T;delta=U[:,ends1]-U[:,ends0]
        nrect=len(C.records);nedge=len(upper_edge);z0=np.zeros(len(F));ridge=config['combination_ridge']
        # Keep the quadrature-independent polygon bounds, with larger weight on already violated real nodes.
        wa=np.sqrt(1+8*np.maximum(0,np.maximum(low-q0/C.mass,q0/C.mass-high)))/np.sqrt(nrect)
        we=np.sqrt(1+8*np.maximum(0,risk))/np.sqrt(nedge)
        def data(x):
            V=P+np.einsum('k,knjd->njd',x,K);V0=V-V[:,:1]
            area=.5*np.cross(V0,np.roll(V0,-1,axis=1)).sum(axis=1);na=np.linalg.norm(area,axis=1)
            line=all_edge+np.einsum('k,knd->nd',x,delta);nc=np.linalg.norm(line,axis=1)
            return V,area,na,line,nc
        def residual(x):
            _,_,na,_,nc=data(x);m=na/C.mass;t=nc/upper_edge
            return np.r_[wa*np.maximum(0,low-m),wa*np.maximum(0,m-high),
                         we*np.maximum(0,lower_edge/upper_edge-t),we*np.maximum(0,t-1),ridge*x]
        def jac(x):
            V,area,na,line,nc=data(x)
            u=area/np.maximum(na[:,None],1.e-14);d=np.roll(V,-1,axis=1)-np.roll(V,1,axis=1)
            G=(.5*np.einsum('knjd,njd->nk',K,np.cross(d,u[:,None])))/C.mass[:,None]
            E=np.einsum('nd,knd->nk',line/np.maximum(nc[:,None],1.e-14),delta)/upper_edge[:,None]
            m=na/C.mass;t=nc/upper_edge
            return np.vstack((-G*(wa*(m<low))[:,None],G*(wa*(m>high))[:,None],
                              -E*(we*(t<lower_edge/upper_edge))[:,None],E*(we*(t>1))[:,None],ridge*np.eye(len(F))))
        sol=least_squares(residual,z0,jac=jac,bounds=(-1.,1.),max_nfev=config['combination_iterations'],gtol=1.e-9,
                          ftol=1.e-9,xtol=1.e-9)
        if not np.isfinite(sol.x).all():raise ArithmeticError('nonfinite mixed physical displacement')
        co=np.einsum('k,kij->ij',sol.x,F);V,area,_,_,_=data(sol.x);m=C.observation(V,area,tau,config['common_floor'])
        fields.append(co);info.append(dict(type='full spatial combination retaining the quadratic boundary areas',
              source_axes=sol.x.tolist(),cost_before=float(residual(z0)@residual(z0)),cost_after=float(sol.fun@sol.fun),
              actual_lower=m['max_lower'],actual_upper=m['max_upper'],actual_edge=max(m['largest_edge_row'],m['actual_intrinsic_chord_row'])))
    return fields,dict(original=result,axes=info,rectangle_count=len(C.records),independent_material_nodes=len(C.y),
                       rows_use_actual_initial_radius=tau,all_time_spatial_certificate=False)


def joint_area_steps(W,grids,phases,breaks,angles,tau,config,sites):
    b=Basis(breaks,angles)
    return axis_fields(W,grids,phases,b,tau,config,sites)
