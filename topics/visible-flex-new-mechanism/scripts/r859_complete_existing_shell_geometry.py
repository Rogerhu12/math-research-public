"""All extrinsic shell observations for the realized R859 spatial shape.

The true spacetime conjugacy and the fixed marked bottom are inherited from the
physical closed shell. Covariance permits raw (v,s) for geometric tests only.
Each marked metric read uses a separate inverse clock in material coordinates.
"""
from types import SimpleNamespace
import numpy as np
from scipy.spatial import cKDTree
from r851_native_paid_book import aid
from r851_marked_closed_shell import (sample,shell_read,mixed_circles,bend,rim,
                                      RB,RIM,ZTOP,EPS)
from r851_geometry_rows import observations
from r859_true_material_flow_measurement import raw_circle


def prepared(book,world,q,t,s,order,tau):
    key=[aid(q),aid(t),aid(s),order,tau]
    y=[book.unit('R859_raw_closed_world_at_one_complete_ring',[aid(q),float(v),aid(s)],
                 lambda v=v:raw_circle(world,q,v,s,())[0]) for v in t]
    template_key=[aid(world.initial_q),aid(t),aid(s),order]
    def original_mesh():
        if not np.array_equal(q,world.initial_q):raise ValueError('initialize shared physical mesh from actual donor first')
        return sample(SimpleNamespace(t=t,s=s),{'Y':np.stack(y,axis=1)},order)
    template=book.unit('R859_static_marked_cap_and_core_with_initial_active_vertices',template_key,original_mesh)
    def current_mesh():
        from r851_marked_closed_shell import forms
        P,N,K,L,F=template
        if np.array_equal(q,world.initial_q):return [P,N,K,L,F]
        newpos=P.copy();newnormal=N.copy();newcurv=K.copy()
        Y=np.stack(y,axis=1);normal,curv=forms(Y)
        if np.max(abs(Y[0,0]-P[L==1][:len(s)]))>1e-8 or np.max(abs(Y[0,-1]-P[L==1][-len(s):]))>1e-8:
            raise ValueError('shape update changed a locked physical boundary')
        newpos[L==1]=Y[0].reshape(-1,3);newnormal[L==1]=normal.reshape(-1,3)
        newcurv[L==1]=curv.ravel()
        return [newpos,newnormal,newcurv,L,F]
    mesh=template if np.array_equal(q,world.initial_q) else book.unit('R859_changed_shoulder_on_identical_closed_shell',key,current_mesh)
    P,N,K,L,F=mesh;size=384
    def candidates():
        ids=cKDTree(P).query_pairs(2*tau*(1+2e-12),output_type='ndarray')
        ids=np.vstack((ids,ids[:,::-1]));ids=ids[np.argsort(ids[:,0],kind='stable')]
        return [ids,np.searchsorted(ids[:,0],np.arange(0,len(P)+size,size))]
    pairs,ix=book.unit('R859_all_bidirectional_near_pairs',key,candidates)
    parts=[]
    for k in range(len(ix)-1):
        def inspect(k=k):
            a=pairs[ix[k]:ix[k+1]]
            if not len(a):return dict(count=0,bad=[0,0],worst=[None,None])
            i,j=a.T;d=P[j]-P[i];ell=np.sum(d*d,axis=1)
            if np.min(ell)<1e-25:raise ValueError('coincident distinct closed shell material points')
            z=2*tau*np.sum(N[i]*d,axis=1)/ell
            worst=[];bad=[]
            for sign in (1,-1):
                v=sign*z;m=int(np.argmax(v))
                worst.append([float(v[m]),int(i[m]),int(j[m])]);bad.append(int(np.count_nonzero(v>1+1e-9)))
            return dict(count=len(a),bad=bad,worst=worst)
        parts.append(book.unit('R859_closed_shell_pair_block',key+[k],inspect))
    bare=np.flatnonzero(L<=1)
    nodes=np.unique(np.r_[0.,1.,EPS,1-EPS,np.linspace(0.,1.,max(23,len(t)))])
    pieces=[]
    for k in range(0,len(bare),size):
        idx=bare[k:k+size]
        pieces.append(book.unit('R859_analytical_relative_phase_mixed_balls_at_radial_nodes',key+[k],
                   lambda idx=idx:mixed_circles(P[idx],N[idx],tau,nodes,order)))
    def summary():
        rep=shell_read(P,N,K,L,parts,tau,pieces)
        tags=[['curvature',int(i)] for i in np.argsort(-K)[:14]]
        for j,sign in enumerate((1,-1)):
            vals=sorted([p['worst'][j] for p in parts if p['worst'][j] is not None],reverse=True)
            tags.extend([['chord',a,b,sign] for _,a,b in vals[:12]])
        for j,sign in enumerate((-1,1)):
            for kind in range(6):
                val,block=min([(p[j][kind],i) for i,p in enumerate(pieces)],key=lambda pair:pair[0][0])
                tags.append(['round',int(bare[block*size+val[1]]),sign,kind,val[2] if len(val)>2 else -1])
        tags.append(['witness',rep['nearest_label_index']])
        rep['metric_certification']='spatial observations only; continuous target evaluated independently'
        return rep,tags
    rep,tags=book.unit('R859_current_full_shell_gates_and_physical_labels',key,summary)
    return dict(report=rep,tags=tags,mesh=mesh,six=np.stack(y,axis=1),rim=nodes,key=key)


def operands(state,t,s,order,rows):
    P,N,K,L,_=state['mesh']
    names=sorted({int(z[1]) for z in rows}|{int(z[2]) for z in rows if z[0]=='chord'})
    active=[v for v in names if L[v]==1]
    first=int(np.flatnonzero(L==1)[0]);ijs=np.array([divmod(k-first,len(s)) for k in active],int).reshape(-1,2)
    r,z=rim(state['rim'],order);a,_=bend(state['rim'])
    return dict(indices=names,active=active,ij=ijs,Y=state['six'][:,ijs[:,0],ijs[:,1]],P=P[names],
                N=N[names],K=K[names],label=L[names],rings=np.r_[RB,r],z=np.r_[ZTOP,z],
                mr=np.r_[0.,np.sin(a)],mz=np.r_[1.,np.cos(a)])


def labeled(book,world,q,t,s,state,order,tau,rows,cols):
    # A trial uses the retained linearization labels and separately computes a
    # new global maximum over both ordered signs. Neither can hide the other.
    v=book.unit('R859_selected_physical_operands',[state['key'],rows],
                lambda:operands(state,t,s,order,rows))
    vals=book.unit('R859_all_selected_extrinsic_values',[state['key'],rows],
                   lambda:observations(v,rows,tau))
    if not len(cols):return vals,np.empty((len(vals),0))
    D=np.empty(v['Y'].shape+(len(cols),));ij=np.asarray(v['ij'],int)
    for i in np.unique(ij[:,0]):
        which=np.flatnonzero(ij[:,0]==i);j=ij[which,1]
        # No change in any stationary (or analytically prescribed core) vertex.
        datum=book.unit('R859_selected_raw_geometric_shape_columns',
               [aid(q),float(t[i]),aid(s[j]),list(cols)],
               lambda i=i,j=j:raw_circle(world,q,t[i],s[j],cols)[1])
        D[:,which]=datum
    def linearize():
        eps=1e-6
        return np.stack([(observations(v,rows,tau,v['Y']+eps*d)-observations(v,rows,tau,v['Y']-eps*d))/(2*eps)
                         for d in np.moveaxis(D,-1,0)],axis=-1)
    return vals,book.unit('R859_individual_physical_penalty_derivatives',
        [state['key'],rows,list(cols)],linearize)
