"""True physical observations and joint clock/Cartesian tangents of a clocked helical edge."""
import numpy as np
from scipy.optimize import linprog
from r938_joint_terminal_cartesian_tangents_curvature_and_ordered_contacts_of_the_nonlinear_helical_motion import Moments
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import interval_time,physical_time_for,parameter


from r938_independent_bounded_rational_cartesian_fields_and_the_three_received_polynomial_tails import xyz_weights as weights


def as_columns(clock,spatial):
    # Each scalar Cartesian column has one independent real coefficient for each fixed spatial component.
    cart=(spatial[...,None,None]*np.eye(3)).reshape((*spatial.shape[:-1],3*spatial.shape[-1],3))
    return np.concatenate((clock,cart),axis=-2)


def sample(data,h,clock_q,spatial_q,tau,derivatives):
    mesh=data.mesh;nodes=data.parent.shell.nodes;e=data.edge
    time=float(nodes[e] if h==0. else nodes[e+1] if h==1. else interval_time(nodes[e],nodes[e+1],h))
    w=weights(h)
    if e!=len(nodes)-2:w[-1]=0.
    at=np.tensordot(w,spatial_q,axes=(0,0))
    value,mom=data.evaluate(h,clock_q,at)
    old=mesh.short.tables
    try:
        mesh.phase=time;mesh.fields={(time,mesh.seed):value};mesh.primitives={time:value}
        mesh.cache=mesh.actual_key=mesh.derivative_key=mesh.frenet_key=mesh.registration_key=None
        mesh.short.tables=[Moments(z) for z in mom]
        output,packet=mesh.sample(np.zeros((2,mesh.nvar,3)),1.,tau)
        row=dict(output,geometric_time=time,physical_time=physical_time_for(nodes,time),edge=int(e),fraction=float(h))
        if time==1.:row['both_parities']=mesh.parity(packet)
    finally:
        mesh.short.tables=old
        mesh.phase=mesh.actual_key=mesh.derivative_key=mesh.cache=mesh.frenet_key=mesh.registration_key=None
    if not derivatives:return row,[]
    P=value[:,0];T=value[:,1:3];n=packet[1]
    normalized=mesh.W@T
    ev,R=np.linalg.eigh(normalized@normalized.swapaxes(1,2))
    metric=T@T.swapaxes(1,2);L=np.linalg.inv(np.linalg.cholesky(metric))
    second=np.einsum('nai,ni->na',value[:,3:],n)[:,[0,1,1,2]].reshape(-1,2,2)
    curv,U=np.linalg.eigh(L@second@L.swapaxes(1,2));U=L.swapaxes(1,2)@U
    extrema=[(k,j,ids) for j in (0,1) for k,ids in
             ((j*3,np.argsort(ev[:,0])[:5] if j==0 else np.argsort(-ev[:,1])[:5]),
              (1,np.argsort(-abs(curv[:,j]))[:6]))]
    labels={tuple(v):i for i,v in enumerate(mesh.labels)}
    i,j=[labels[tuple(v)] for v in row['balls'][1:3]]
    active=np.unique(np.concatenate(([i,j],*[v for k,ax,v in extrema])))
    full=as_columns(*data.grid_columns(active,h,clock_q,at));site={int(v):j for j,v in enumerate(active)}
    cuts=[];nclock=len(clock_q)
    def add(k,score,dz):
        cuts.append((int(k),float(score),e,dz[:nclock],w[:,None,None]*dz[nclock:].reshape(1,-1,3)))
    for k,j0,ids in extrema:
        for ix in ids:
            V=full[site[ix]]
            if k!=1:
                a=R[ix,:,j0]@mesh.W[ix];sg=1. if j0 else -1.
                grad=2.*sg*(np.einsum('i,ikd->kd',a,V[1:3])@(a@T[ix]))
                add(0 if j0 else 3,sg*(ev[ix,j0]-1.),grad)
            else:
                a=U[ix,:,j0];aa=np.array((a[0]**2,2*a[0]*a[1],a[1]**2))
                gamma=value[ix,3:]@np.linalg.solve(metric[ix],T[ix]).T
                H=V[3:]-np.einsum('hi,ikd->hkd',gamma,V[1:3])
                grad=np.einsum('i,ikd->kd',aa,H)@n[ix]
                grad-=2.*curv[ix,j0]*(np.einsum('i,ikd->kd',a,V[1:3])@(a@T[ix]))
                add(1,tau*abs(curv[ix,j0]),tau*np.sign(curv[ix,j0])*grad)
    cached={}
    for i0,j0 in ((i,j),(j,i)):
        if (i0,j0) in mesh.short.same or (j0,i0) in mesh.short.same:continue
        v=full[site[i0]]
        if (i0,j0) in mesh.short.index:
            index,order=mesh.short.index[i0,j0]
            if index not in cached:cached[index]=as_columns(*data.short_columns(index,h,clock_q,at))
            d,acc=mom[-1][index,[0,order]];dc,da=cached[index][[0,order]]
        else:
            d=P[j0]-P[i0];acc=d
            dc=full[site[j0],0]-v[0];da=dc
        sq=float(d@d)
        if sq==0:continue
        coeff=np.linalg.solve(metric[i0],T[i0]@acc);height=float(n[i0]@acc);score=2*tau*height/sq
        grad=2*tau*((da-np.einsum('i,ikd->kd',coeff,v[1:3]))@n[i0])/sq - 2*score*(dc@d)/sq
        add(2,abs(score),np.sign(score)*grad)
    return row,cuts


def direction(rows,clocks,cart,peaks,trust,clock_guard,active_edges):
    edges,nclock=clocks.shape;dim=clocks.size+cart.size
    if not rows:return None,dict(reason='no resolved physical derivatives')
    from scipy.sparse import coo_matrix,csr_matrix,hstack,vstack
    edge_index={e:j for j,e in enumerate(active_edges)}
    ii=[];jj=[];vv=[];b=[];scale=np.ones(dim)
    for kind,value,e,c,z in rows:
        i=len(b);slot=edge_index[e];start=clocks.size+slot*cart[slot].size
        for offset,arr in ((slot*nclock,c/peaks[kind]),(start,z.ravel()/peaks[kind])):
            ids=np.flatnonzero(arr);pos=ids+offset
            ii.extend([i]*len(ids));jj.extend(pos.tolist());vv.extend(arr[ids].tolist())
            scale[pos]=np.maximum(scale[pos],abs(arr[ids]))
        b.append(-value/peaks[kind])
    signs=coo_matrix((-np.ones(len(rows)),(np.arange(len(rows)),[r[0] for r in rows])),shape=(len(rows),4))
    J=coo_matrix((vv,(ii,jj)),shape=(len(rows),dim)).tocsr().multiply(1./scale)
    A=hstack((J,-J,signs),format='csr');extra=[]
    for e,current in enumerate(clocks):
        v=np.zeros(2*dim+4);sl=slice(e*nclock,(e+1)*nclock-5)
        v[sl]=1./scale[sl];v[dim+e*nclock:dim+(e+1)*nclock-5]=v[sl]
        extra.append(v);b.append(max(0.,clock_guard-float(np.sum(abs(current[:-5])))))
        for local,lo,hi in [(nclock-5,-.35,.35),(nclock-4,-1.,1.),*[(nclock-i,-.35,1.) for i in (1,2,3)]]:
            j=e*nclock+local;v=np.zeros(2*dim+4);v[j]=1./scale[j];v[dim+j]=-v[j]
            extra.extend((v,-v));b.extend((hi-current[local],current[local]-lo))
    objective=np.r_[np.full(2*dim,2.e-4),[1.,.50,.65,.45]]
    sol=linprog(objective,A_ub=vstack((A,csr_matrix(extra)),format='csr'),b_ub=b,
                bounds=[(0.,trust)]*(2*dim)+[(0.,1.08)]*4,method='highs')
    meta=dict(solver_status=int(sol.status),message=sol.message,rows=len(b))
    if not sol.success:return None,meta
    d=(sol.x[:dim]-sol.x[dim:2*dim])/scale
    return (d[:clocks.size].reshape(clocks.shape),d[clocks.size:].reshape(cart.shape)),dict(meta,predicted=(peaks*sol.x[2*dim:]).tolist())
