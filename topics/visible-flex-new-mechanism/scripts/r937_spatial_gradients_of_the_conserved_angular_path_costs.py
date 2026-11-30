"""Shape variation of angular path costs, and the conserved edge flow of the finite R937 graph."""
import numpy as np
from scipy.optimize import linprog
from r937_boundary_path_support_graph_and_smooth_inverse_angles import support
from r937_fixed_meridian_labels_and_true_cartesian_directions_from_forty_three_physical_updates import Sites
from r937_fixed_chart_gram_cones_and_joint_rolling_spectral_planes import Bundle


def coefficients(M,N,k,a,d):
    """Return the value and its three derivatives away from a degenerate Schur edge."""
    if np.any(k*k<=a) or np.any(k*k>=d):raise ValueError('need a strict pointwise Schur margin for a smooth cost derivative')
    l,h=np.sqrt(a),np.sqrt(d);u=l*h/k
    height=np.sqrt((k*k-a)*(d-k*k))/k
    values=np.stack((M*l,M*h,M*u+N*height),axis=1);j=np.argmax(values,axis=1)
    opt=np.take_along_axis(values,j[:,None],axis=1)[:,0]
    dx=np.choose(j,[np.full_like(k,l),np.full_like(k,h),u])
    dn=np.where(j==2,height,0.);dk=np.where(j==2,-M*u/k+N*(-k+a*d/k**3)/height,0.)
    c1=np.sqrt((k*k-a)/a);c2=np.sqrt((d-k*k)/d)
    for first in (True,False):
        use=np.flatnonzero(M < -N*c1 if first else M>0.)
        if not len(use):continue
        mm=M[use];nn=N[use];kk=k[use]
        if first:
            q=np.sqrt((mm-nn*c1[use])*(mm+nn*c1[use]))
            x=-l*mm/q;v=-l*q
            y=c1[use]*np.sqrt(np.maximum(0.,x*x-a));kp=l*nn*nn*kk/(a*q)
            included=(x>=l)&(x<=u[use])
        else:
            q=np.hypot(mm,nn*c2[use]);x=h*mm/q;v=h*q
            y=c2[use]*np.sqrt(np.maximum(0.,d-x*x));kp=-h*nn*nn*kk/(d*q)
            included=(x>=u[use])&(x<=h)
        take=included&(v>opt[use]);target=use[take]
        opt[target]=v[take];dx[target]=x[take];dn[target]=y[take];dk[target]=kp[take]
    return opt,dx,dn,dk


def solve_with_flow(graph,eta,winding=0):
    c=[support(data,graph.dt,graph.dp,eta) for data in (graph.P,graph.Q,graph.R)]
    if any(x is None for x in c):raise ValueError('empty covector lens at a graph node')
    cost=(c[0]+4*c[1]+c[2])/6;N=graph.node_count;n=graph.n
    bounds=[(None,None)]*N+[(None,None)]
    for j in range(n):bounds[j]=(0.,0.);bounds[N-n+j]=(2*np.pi*winding,2*np.pi*winding)
    objective=np.zeros(N+1);objective[-1]=1.
    sol=linprog(objective,A_ub=graph.inc,b_ub=cost,bounds=bounds,method='highs')
    if not sol.success:raise ArithmeticError('angular path linear program: '+sol.message)
    flow=-sol.ineqlin.marginals
    if np.min(flow)<-1.e-8:raise ArithmeticError('negative path multiplier')
    flow=np.maximum(flow,0.);imb=np.asarray(graph.inc[:,:N].T@flow).ravel()
    bwork=2*np.pi*winding*np.sum(imb[-n:]);dual=float(bwork-flow@cost)
    if abs(dual-sol.fun)>2.e-7 or abs(flow@graph.length-1)>2.e-7 or np.max(abs(imb[n:-n]))>2.e-7:
        raise ArithmeticError('finite edge flow failed its conservation or primal/dual replay')
    nz=np.flatnonzero(flow>0)
    return sol.x[:-1].reshape(-1,n),flow,dict(eta=eta,winding=winding,value=float(sol.fun),dual=dual,
             n_active=len(nz),edge_ids=nz,edge_flux=flow[nz],active_scientific_scope='finite graph only')


def stencil(graph,edges):
    n=graph.n;ia,ja=divmod(graph.I[edges],n);ib,jb=divmod(graph.J[edges],n)
    dj=np.rint(graph.dp[edges]*n/(2*np.pi)).astype(int)
    return [2*ia*(2*n)+2*ja,(ia+ib)*(2*n)+(2*ja+dj)%(2*n),2*ib*(2*n)+2*jb]


def operands(graph,ids,space,C,warp,frozen,columns):
    t=np.empty(2*len(graph.t)-1);t[::2]=graph.t;t[1::2]=(graph.t[:-1]+graph.t[1:])/2
    i,j=divmod(ids,2*graph.n)
    class Labels:pass
    labels=Labels();labels.material_r=t[i];labels.material_p=np.pi*j/graph.n;labels.w=np.ones(len(i))
    s=Sites(labels,C,frozen)
    return s.at(space,C,warp,columns)


def edge_aggregate(graph,eta,flow,space,C,warp,frozen,columns=True):
    # This differentiates the value attached to the *same* feasible edge flow.
    # At a multiple optimum it is one supporting variation, not necessarily
    # the directional derivative after reoptimizing the angular graph.
    edges=np.flatnonzero(flow);st=stencil(graph,edges);ids,where=np.unique(np.concatenate(st),return_inverse=True)
    loc=np.split(where,3);z=operands(graph,ids,space,C,warp,frozen,columns)
    U,V=z.T[:,0],z.T[:,1];G=np.einsum('ij,ij->i',V,V);v=np.sqrt(G);b=-np.einsum('ij,ij->i',U,V)/G
    F=z.sites.g;D=np.sqrt(F[:,1,1]);m=np.sqrt(np.linalg.det(F))/D;c=F[:,0,1]/D**2
    ortho=U+b[:,None]*V;mu=np.linalg.norm(ortho,axis=1);e=ortho/mu[:,None]
    a,d=1/(1+eta),1/(1-eta);T,P=graph.dt[edges],graph.dp[edges]
    grad=np.zeros((len(ids),2,3));value=0.
    for i,w in zip(loc,(1/6,4/6,1/6),strict=True):
        M=v[i]/D[i]*(P-b[i]*T);N=mu[i]*abs(T)/D[i];k=m[i]/mu[i]
        h,hM,hN,hk=coefficients(M,N,k,a,d)
        factor=-w*flow[edges]
        value+=factor@(h-P-c[i]*T)
        if columns:
            pressure=(hN*abs(T)/D[i]-hk*k/mu[i])[:,None]*e[i]
            spin=(hM*T/(D[i]*v[i]))[:,None]
            gu=pressure+spin*V[i]
            gv=b[i,None]*pressure+(hM*(P-b[i]*T)/(D[i]*v[i]))[:,None]*V[i]+spin*(U[i]+2*b[i,None]*V[i])
            np.add.at(grad[:,0],i,factor[:,None]*gu);np.add.at(grad[:,1],i,factor[:,None]*gv)
    if not columns:return float(value)
    return float(value),np.einsum('nij,nik->kj',grad,z.d,optimize=True).reshape(-1)


def invariant_rows(graph,space,C,warp,frozen):
    # For the continuous latitude the Schur extrema and the integrated circumference are invariant.
    # The sampled extrema and quadrature below are finite model rows. Save their actual labels.
    n=graph.n;rows=[];der=[];circ=[];cder=[];sites=[]
    for i in range(len(graph.t)):
        ix=(2*i)*(2*n)+2*np.arange(n)
        z=operands(graph,ix,space,C,warp,frozen,True);U,V=z.T[:,0],z.T[:,1]
        G=(V*V).sum(axis=1);v=np.sqrt(G);b=-(U*V).sum(axis=1)/G
        O=U+b[:,None]*V;F=z.sites.g;D=np.sqrt(F[:,1,1]);m2=np.linalg.det(F)/D**2
        q2=(O*O).sum(axis=1)/m2
        dq=2*(z.d[:,0]+b[:,None]*z.d[:,1])[:,:,None]*(O/m2[:,None])[:,None,:]
        for p in (int(np.argmin(q2)),int(np.argmax(q2))):
            sign=1. if q2[p]>=1 else -1.;rows.append(abs(q2[p]-1));der.append(sign*dq[p].ravel());sites.append([graph.t[i],2*np.pi*p/n])
        ar=np.mean(v/D);dc=2*ar*np.mean(z.d[:,1,:,None]*(V/(v*D)[:,None])[:,None,:],axis=0)
        sign=1. if ar>=1 else -1.;circ.append(abs(ar*ar-1));cder.append(sign*dc.ravel())
    return (Bundle(np.array(rows),np.array(der),'fixed_metric',max(rows)),
            Bundle(np.array(circ),np.array(cder),'fixed_metric',max(circ)),
            dict(meridian_schur_peak=max(rows),meridian_label=sites[int(np.argmax(rows))],
                 squared_circumference_ratio_error=max(circ),circumference_peak_radius=float(graph.t[int(np.argmax(circ))])))


def active_walk(graph,flow,eta,winding=0):
    """Extract one actual ordered polygon in the finite active graph."""
    ids=np.flatnonzero(flow>0);n=graph.n;N=graph.node_count
    out={}
    for e in ids:out.setdefault(int(graph.I[e]),[]).append(int(e))
    for row in out.values():row.sort(key=lambda i:-flow[i])
    boundary=lambda x:x<n or x>=N-n
    def follow(start):
        stack=[];seen={start:0};v=start
        for _ in range(len(ids)+1):
            options=out.get(v,[])
            if not options:return None
            e=options[0];stack.append(e);v=int(graph.J[e])
            if boundary(start) and boundary(v):return stack
            if v in seen:return stack[seen[v]:]
            if boundary(v):return None
            seen[v]=len(stack)
        return None
    starts=[x for x in out if boundary(x)]+list(out)
    for v in starts:
        walk=follow(v)
        if not walk:continue
        e=np.array(walk);i=int(graph.I[e[0]]);j=int(graph.J[e[-1]])
        vals=[support(X[e],graph.dt[e],graph.dp[e],eta) for X in (graph.P,graph.Q,graph.R)]
        amounts=(vals[0]+4*vals[1]+vals[2])/6
        total=float(amounts.sum());dif=2*np.pi*winding*(int(j>=N-n)-int(i>=N-n))
        return dict(closed=i==j,edge_ids=e.tolist(),vertices=[i]+graph.J[e].tolist(),raw_lift_change=float(graph.dp[e].sum()),
                    sum_actual_sampled_cost=total,boundary_difference=dif,sampled_violation=float(dif-total),
                    minimum_active_mass=float(np.min(flow[e])),continuous_verdict=None)
    return dict(continuous_verdict=None,reason='no directed boundary walk or cycle extracted from positive numerical support')
