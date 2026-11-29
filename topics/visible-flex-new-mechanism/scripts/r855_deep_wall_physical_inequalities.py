"""Independent full-shell observations and the currently active extrinsic inequalities."""
import numpy as np
from scipy.spatial import cKDTree
from r855_deep_marked_closed_shell import sample,forms,shell_read,mixed_circles,bend,rim,RB,RIM,ZTOP,EPS,WALL_RADIUS,WALL_TOP,WALL_BOTTOM
from r855_balanced_enneper_world_source import T
from r851_native_paid_book import aid
from r855_true_opposite_triangle_witness import read as triangle_witness
from r855_all_ring_intrinsic_distance_barrier import material,label_row,chord,pair_margin,all_static

def geometry(book,p,q,identity,tau,order):
    key=[identity,aid(q),tau,order]
    def make():
        Y=p.field(q)[0]
        return sample(p,dict(Y=Y),order)
    P,N,K,L,F=book.unit('closed_mesh_and_both_normals',key,make)
    bare=np.flatnonzero(L<=1);size=512
    row=label_row(L,len(p.s))
    law=book.unit('true_meridian_length_lower_and_upper_ledger',[identity,aid(q[p.nfield:])],lambda:material(p,q))
    # Save neighbor membership itself. A restart never rebuilds a previously paid tree.
    def neighborhoods():
        tree=cKDTree(P)
        a=tree.query_pairs(2*tau*(1+2e-12),output_type='ndarray')
        idx=np.vstack((a,a[:,::-1]))
        idx=idx[np.argsort(idx[:,0],kind='stable')]
        return idx,np.searchsorted(idx[:,0],np.arange(0,len(P)+size,size))
    pairs,ix=book.unit('all_ordered_nearby_material_indices',key,neighborhoods)
    pieces=[]
    for b in range(len(ix)-1):
        def part(b=b):
            a=pairs[ix[b]:ix[b+1]]
            if not len(a):return dict(count=0,bad=[0,0],worst=[None,None],intrinsic=pair_margin(P,a,row,law,tau))
            i,j=a.T;d=P[j]-P[i];l=(d*d).sum(axis=-1)
            if l.min()<1e-25:raise ValueError('distinct near-coincident material nodes')
            ratio=2*tau*np.sum(d*N[i],axis=1)/l
            worst=[];bad=[]
            for sign in (1.,-1.):
                h=sign*ratio;k=int(np.argmax(h));bad.append(int(np.count_nonzero(h>1+1e-9)))
                worst.append([float(h[k]),int(i[k]),int(j[k])])
            return dict(count=len(a),bad=bad,worst=worst,intrinsic=pair_margin(P,a,row,law,tau))
        pieces.append(book.unit('two_signed_ordered_ball_block',key+[b],part))
    angles=np.unique(np.r_[0.,1.,.25,.75,EPS,1-EPS,np.linspace(0.,1.,max(23,len(p.t)))])
    cparts=[];distparts=[]
    for start in range(0,len(bare),size):
        take=bare[start:start+size]
        distparts.append(book.unit('full_static_azimuth_crossing_distance_bound',key+[start],lambda take=take:
            all_static(P[take],row[take],law,tau,angles,order)))
        cparts.append(book.unit('all_azimuths_static_rings_and_disks',key+[start],
            lambda take=take:mixed_circles(P[take],N[take],tau,angles,order)))
    triangle,chosen=book.unit('two_oriented_endpoint_images_vs_all_actual_mesh_faces',key,lambda:triangle_witness(P,L,F,len(p.s)))
    def wrap():
        report=shell_read(P,N,K,L,pieces,tau,cparts)
        from r855_intrinsic_length_design import check
        intrinsic=check(p.material_reference,p.material_design,q[p.nfield:]);ix=int(np.argmax(abs(intrinsic)))
        report.update(reference_meridian_length_to_true_deep_cut=p.net["reference_length"],reference_core_central_absK_bound=p.reference_intrinsic_curvature_bound,
            designed_actual_absK_max_at_native_radii=float(abs(intrinsic[ix])),designed_K_peak_material_t=float(p.t[ix]))
        report['sampled_physical_pass'] = bool(report['sampled_physical_pass'] and tau**2*abs(intrinsic[ix])<=1)
        near=[v['intrinsic'] for v in pieces if v['intrinsic']['margin'] is not None]
        minimum=min([v['margin'] for v in near+distparts]);report.update(crossing_distance_minimum_slack=minimum,
            source_length_lower_upper=[float(law['lower'][-1]),float(law['upper'][-1])],
            crossing_violations=sum(v['violations'] for v in near+distparts))
        report['sampled_physical_pass']=bool(report['sampled_physical_pass'] and minimum>=-2.e-10)
        tags=[['intrinsic',*v['witness']] for v in sorted(near,key=lambda a:a['margin'])[:8]]
        tags.extend(['static_distance',int(bare[b*size+v['witness'][0]]),v['witness'][1]] for b,v in
            sorted(enumerate(distparts),key=lambda t:t[1]['margin'])[:6])
        for i in np.argsort(-K)[:14]:tags.append(['curvature',int(i)])
        for sign in range(2):
            bad=sorted([p['worst'][sign] for p in pieces if p['worst'][sign] is not None],reverse=True)[:12]
            tags.extend([['chord',int(a),int(b),(1,-1)[sign]] for z,a,b in bad])
        for si,sg in enumerate((-1,1)):
            for j in range(8):
                v,st=min([(vv[si][j],k*size) for k,vv in enumerate(cparts)],key=lambda w:w[0][0])
                tags.append(['round',int(bare[st+v[1]]),sg,j,v[2] if len(v)>2 else -1])
        tags.append(['witness',report['nearest_label_index']]);tags.extend(chosen)
        val=max(v['distance'] for v in triangle);report.update(actual_opposite_triangle_witness=val,all_selected_witness_positions=triangle)
        report['sampled_physical_pass']=bool(report['sampled_physical_pass'] and val>=.3*report['diameter_at_sampled_material_all_phases'])
        return report,tags
    rep,tags=book.unit('full_closed_body_readout_and_active_rows',key,wrap)
    return rep,tags,(P,N,K,L,F,law),angles

def operands(p,q,mesh,angles,orders,order):
    P,N,K,L,_,law=mesh;t0=int(np.flatnonzero(L==1)[0]);n=len(p.s)
    r,z=rim(angles,order);a,_=bend(angles)
    indices=sorted({int(x[1]) for x in orders}|{int(x[2]) for x in orders if x[0] in ('chord','intrinsic')})
    indices=sorted(set(indices)|{int(j) for x in orders if x[0]=='witness_triangle' for j in x[3]})
    active=[i for i in indices if L[i]==1]
    ij=np.array([divmod(i-t0,n) for i in active],dtype=int).reshape(-1,2)
    yy=p.field(q)[0][:6,ij[:,0],ij[:,1]] if len(ij) else np.empty((6,0,3))
    row=label_row(L,n)[indices]
    return dict(indices=indices,active=active,ij=ij,Y=yy,P=P[indices],N=N[indices],K=K[indices],
                source_rows=row,lengths=law['central_observation'],length_gradient=law['derivative'],nfield=p.nfield,
                label=L[indices],rings=np.r_[RB,r],z=np.r_[ZTOP,z],mr=np.r_[0.,np.sin(a)],mz=np.r_[1.,np.cos(a)])

def observations(o,rows,tau,Y=None,lengths=None):
    if lengths is None:lengths=o['lengths']
    P=o['P'].copy();N=o['N'].copy();K=o['K'].copy();ii={a:k for k,a in enumerate(o['indices'])}
    if len(o['active']):
        idx=np.array([ii[i] for i in o['active']]);y=o['Y'] if Y is None else Y
        P[idx]=y[0];N[idx],K[idx]=forms(y)
    vals=[]
    witness=np.array([T-T**3/3,0.,T*T])
    for rec in rows:
        name=rec[0];i=ii[rec[1]]
        if name=='curvature':v=tau*K[i]
        elif name=='chord':
            d=P[ii[rec[2]]]-P[i];v=rec[3]*2*tau*(d@N[i])/(d@d)
        elif name=='witness_triangle':
            _,src,side,face,bary=rec
            def pos(j,phase):
                h=P[ii[j]].copy()
                if phase and o['label'][ii[j]]<=1:h[:2]=[-h[1],h[0]]
                return h
            delta=pos(src,side)-sum(b*pos(j,1-side) for j,b in zip(face,bary))
            v=.680/max(1e-14,np.linalg.norm(delta))
        elif name in ('intrinsic','static_distance'):
            irow=o['source_rows'][i]
            if name=='intrinsic':
                j=ii[rec[2]];jrow=o['source_rows'][j];dist=np.linalg.norm(P[i]-P[j])
            else:
                rho=np.linalg.norm(P[i,:2]);height=P[i,2];jrow=-1;tag=rec[2]
                # all_static's table omits the separately prepended RB reference row.
                nr=len(o['rings'])-1
                if tag<nr:dist=np.hypot(rho-o['rings'][tag+1],height-o['z'][tag+1])
                elif tag==nr:dist=np.hypot(rho-np.clip(rho,RB,RIM),height-ZTOP)
                elif tag==nr+1:dist=np.hypot(rho-np.clip(rho,0.,RIM),height-o['z'][-1])
                else:dist=np.hypot(rho-WALL_RADIUS,height-np.clip(height,WALL_BOTTOM,WALL_TOP))
            v=1+(chord(lengths[irow]-lengths[jrow],tau)-dist)/(2*tau)
        elif name=='witness':
            pos=P[i].copy()
            if o['label'][i]<=1:pos[:2]=[-pos[1],pos[0]]
            v=.680/max(1e-14,np.linalg.norm(pos-witness))
        else:
            _,_,sign,k,j=rec;a=sign*tau;rho=np.linalg.norm(P[i,:2]);w=P[i,:2]@N[i,:2]
            h=np.linalg.norm(P[i,:2]+a*N[i,:2])
            if k<=1:
                r=o['rings'][j];z=o['z'][j];mr=o['mr'][j];mz=o['mz'][j]
            elif k<=3:
                r=np.clip(h if k==2 else rho,0.,RIM);z=o['z'][-1];mr=0.;mz=-1.
            elif k<=5:
                r=np.clip(h if k==4 else rho,RB,RIM);z=ZTOP;mr=0.;mz=1.
            else:
                r=WALL_RADIUS;z=np.clip(P[i,2]+(a*N[i,2] if k==6 else 0.),WALL_BOTTOM,WALL_TOP);mr=1.;mz=0.
            dz=z-P[i,2];b=r*r+rho*rho+dz*dz
            slack=(b-2*a*(dz*N[i,2]-w)-2*r*h if k%2==0 else
                   b+2*a*(r*mr+dz*mz)-2*rho*abs(r+a*mr))
            v=1-slack/(2*tau**2)
        vals.append(v)
    # The derivative of this smooth inequality penalty is evaluated from the same labeled world jets.
    return np.logaddexp(0.,24*(np.asarray(vals)-.985))/24

def geometric_columns(p,o,rows,tau,start,end,step=2e-6):
    ij=o['ij'];dY=p.direction(start,end,orders=tuple(range(6)))[0][:,ij[:,0],ij[:,1]]
    result=[]
    for k in range(end-start):
        shift=step*dY[...,k]
        idx=start+k-o['nfield'];n=o['length_gradient'].shape[1]
        delta=step*o['length_gradient'][:,idx] if 0<=idx<n else 0.
        result.append((observations(o,rows,tau,o['Y']+shift,o['lengths']+delta)-observations(o,rows,tau,o['Y']-shift,o['lengths']-delta))/(2*step))
    return np.stack(result,axis=-1)
