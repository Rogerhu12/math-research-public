"""Read and vary both real tangent columns and the principal curvatures of one stored annulus."""
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import r938_move_the_complete_wide_world_by_localized_automorphisms_of_its_preserved_ball as sphere


def dot(a,b):return np.sum(a*b,axis=-1)


def spectra(G,B):
    V=np.linalg.inv(np.linalg.cholesky(G))
    w,e=np.linalg.eigh(V@B@V.transpose(0,2,1))
    return w,V.transpose(0,2,1)@e


def matrix(a,b,c):
    return np.stack((np.stack((a,b),axis=-1),np.stack((b,c),axis=-1)),axis=-2)


def phases(I,shape):
    E,F,G=(I[:,i,j].reshape(shape) for i,j in ((0,0),(0,1),(1,1)))
    n=shape[1];rows=[]
    for i,(a,b,c) in enumerate(zip(E,F,G,strict=True)):
        a=np.r_[a,a];c=np.r_[c,c];b=np.r_[b,-b];d=a*c-b*b
        trace=(c[:,None]*a+a[:,None]*c-2*b[:,None]*b)/d[:,None]
        ratio=(trace+np.sqrt(np.maximum(0,trace**2-4*d/d[:,None])))/2
        s,t=np.unravel_index(int(np.argmax(ratio)),ratio.shape)
        ii=i*n+s%n;jj=i*n+t%n;sg0=1 if s<n else -1;sg1=1 if t<n else -1
        rows.append((ii,jj,sg0,sg1,float(ratio[s,t])))
    return rows


def geometry(W,A,Q,K0,hard,b,material=True):
    shape=W.shape[1:3];X=W.reshape(6,-1,3)
    P,T,U=X[:3];cross=np.cross(U,T);area=sphere.norm(cross)
    if area.min()<1e-10:raise ValueError('Singular physical tangent plane')
    N=cross/area[:,None];I=matrix(dot(T,T),dot(T,U),dot(U,U))
    II=matrix(*(dot(N,v) for v in X[3:6]))
    k,v=spectra(I,II);d=np.argmax(abs(k),axis=1)
    pick=v[np.arange(len(d)),:,d];kap=np.max(abs(k),axis=1);det=k[:,0]*k[:,1]
    p=np.repeat(Q,shape[1]);a=np.repeat(A,shape[1]);target=np.repeat(K0,shape[1])
    H=matrix(a,np.zeros_like(a),p)
    eigen,ray=spectra(H,I)
    err=np.maximum(1-eigen[:,0],eigen[:,1]-1)
    order=phases(I,shape) if material else []
    # The upper fundamental patch generates all material points by the true
    # two vertical mirrors and horizontal reflection. Repeating mirror points
    # with the same normal leaves the distance-to-center reading invariant.
    hX,hN=hard;source=np.vstack((P,hX));normal=np.vstack((N,hN));n=len(P)
    cloud=np.vstack([P*f for f in sphere.flips]+[hX]);tree=cKDTree(cloud);balls=[]
    for sig in (-1,1):
        center=source+sig*b*normal;dis,idt=tree.query(center,workers=1)
        for kind,start,end in [('all',0,len(P)),('hard',len(P),len(source))]:
            pos=start+int(np.argmin(dis[start:end]));tar=int(idt[pos])
            tgt=tar%n if tar<8*n else -1;src=pos if pos<n else -1
            balls.append(dict(sign=sig,kind=kind,penetration=float(max(0.,b-dis[pos])),
                source=pos,target=tar,base_indices=[src,tgt],
                source_vector=source[pos],target_vector=cloud[tar],
                target_reflection=sphere.flips[tar//n] if tgt>=0 else np.ones(3),
                source_normal=normal[pos],distance=float(dis[pos])))
    return dict(X=X,N=N,I=I,H=H,k=k,II=II,eigen=eigen,ray=ray,directions=v,
        principal_direction=pick,area=area,curvature=kap,gauss=det,K0=target,
        gauss_normalized=abs(det-target)*b*b,metric=err,phase=order,shape=shape,balls=balls,material=material)


def summary(g):
    site=lambda z:int(np.argmax(z))
    return dict(curvature=float(g['curvature'].max()),curvature_site=list(map(int,np.unravel_index(site(g['curvature']),g['shape']))),
        area_lower=float(g['area'].min()),min_metric_eigen=float(g['eigen'].min()) if g['material'] else None,
        relative_metric=float(g['metric'].max()) if g['material'] else None,
        gaussian_disagreement=float(g['gauss_normalized'].max()) if g['material'] else None,
        ordered_phase=max(v[-1] for v in g['phase'])-1 if g['phase'] else None,maximum_origin=float(sphere.norm(g['X'][0]).max()),
        ball_witnesses=[dict(sign=r['sign'],kind=r['kind'],penetration=r['penetration'],source=r['source'],target=r['target']) for r in g['balls']])


def delta(g,ind,dX):
    X=g['X'][:,ind];N=g['N'][ind];T,U=X[1:3];T1,U1=dX[1:3]
    raw=np.cross(U1,T)+np.cross(U,T1)
    dN=(raw-N*dot(raw,N)[:,None])/g['area'][ind,None]
    di=matrix(2*dot(T,T1),dot(T,U1)+dot(U,T1),2*dot(U,U1))
    db=matrix(*(dot(N,dX[j])+dot(dN,X[j]) for j in (3,4,5)))
    ki=g['k'][ind]
    e=g['directions'][ind]
    dk=np.einsum('nci,ncd,ndi->ni',e,db,e)-ki*np.einsum('nci,ncd,ndi->ni',e,di,e)
    v=g['ray'][ind];dl=np.einsum('nci,ncd,ndi->ni',v,di,v)
    return dk,dl,di,dN


def diverse_top(x,coords,n,sep):
    choices=[]
    for j in np.argsort(x)[::-1]:
        if all(sphere.norm(coords[j]-coords[k])>sep for k in choices):choices.append(int(j))
        if len(choices)>=n:break
    return choices


def systems(g,controls,R,b,op):
    Y=g['X'];sel={};points=Y[0]
    for fid,k in [(0,'curvature'),(1,'metric'),(2,'gauss_normalized')]:
        if g['material'] or fid==0:sel[fid]=diverse_top(g[k],points,op['active_sites'],op['witness_separation'])
    ph=sorted(g['phase'],key=lambda a:-a[-1])[:op['phase_rings']]
    include={j for v in sel.values() for j in v}
    include.update(j for r in ph for j in r[:2]);include.update(j for r in g['balls'] for j in r['base_indices'] if j>=0)
    include.update(np.linspace(0,Y.shape[1]-1,op['trust_sites'],dtype=int))
    ind=np.array(sorted(include),dtype=int);local={int(v):i for i,v in enumerate(ind)}
    defs=[]
    if 0 in sel:
        for j in sel[0]:
            for v in (0,1):
                for sg in (-1.,1.):defs.append((0,j,v,sg,sg*g['k'][j,v]*b))
    if g['material']:
        for j in sel[1]:
            for v,sg in [(0,-1.),(1,1.)]:defs.append((1,j,v,sg,sg*(g['eigen'][j,v]-1)))
        for j in sel[2]:
            for sg in (-1.,1.):defs.append((2,j,0,sg,sg*(g['gauss'][j]-g['K0'][j])*b*b))
    pairs=[]
    for i,j,s,t,lam in ph:
        D=np.diag([1.,s]);E=np.diag([1.,t]);aa=D@g['I'][i]@D;bb=E@g['I'][j]@E
        eig,vec=spectra(aa[None],bb[None]);v=vec[0,:,1]
        pairs.append((i,j,D@v,E@v,eig[0,1]))
    r0=[v[-1] for v in defs]+[v[-1]-1 for v in pairs]+[r['penetration']/op['contact_scale'] for r in g['balls']]
    cats=[v[0] for v in defs]+[3]*len(pairs)+[4+(1 if r['sign']>0 else 0) for r in g['balls']]
    trust=op['new_spatial_trust'];C=np.linalg.inv(np.linalg.cholesky(g['I'][ind]))
    coeff=[];hess=[]
    for term in controls:
        dY=sphere.derivative(Y[:,ind],term,R)
        dk,dl,di,dN=delta(g,ind,dY)
        dg=np.sum(dk*g['k'][ind,::-1],axis=1);z=[]
        for fid,j,v,sg,_ in defs:
            h=local[j]
            z.append(sg*(dk[h,v]*b if fid==0 else dl[h,v] if fid==1 else dg[h]*b*b))
        for i,j,v,w,lam in pairs:z.append(w@di[local[j]]@w-lam*(v@di[local[i]]@v))
        for row in g['balls']:
            i,j=row['base_indices'];sg=row['sign']
            u=(row['target_vector']-row['source_vector']-sg*b*row['source_normal'])/max(row['distance'],1e-15)
            ds=dY[0,local[i]]+sg*b*dN[local[i]] if i>=0 else np.zeros(3)
            dt=dY[0,local[j]]*row['target_reflection'] if j>=0 else np.zeros(3)
            z.append(float(u@(ds-dt))/op['contact_scale'])
        coeff.append(z)
        # Exact variation of an ambient composition. In geodesic coordinates of
        # the original induced first form, subtract its connection before applying
        # the inverse tangent frame to both Hessian slots.
        Tframe=np.swapaxes(Y[1:3,ind],0,1)
        ginv=np.linalg.inv(g['I'][ind]);dd=np.swapaxes(Y[3:6,ind],0,1)
        Gamma=np.einsum('nij,njk,nlk->nli',ginv,Tframe,dd)
        dj=np.swapaxes(dY[1:3],0,1);rawH=np.swapaxes(dY[3:6],0,1)-np.einsum('nhi,nic->nhc',Gamma,dj)
        H=np.stack((np.stack((rawH[:,0],rawH[:,1]),axis=1),np.stack((rawH[:,1],rawH[:,2]),axis=1)),axis=1)
        HH=np.einsum('nij,njkc,nlk->nilc',C,H,C)
        hess.append(np.r_[dY[0].ravel()/trust[0],(C@dj).ravel()/trust[1],HH.ravel()/trust[2]])
    return np.asarray(r0),np.array(cats),np.asarray(coeff).T,np.asarray(hess).T


def choose(gs,controls,R,b,op):
    pieces=[systems(g,controls,R,b,op) for g in gs]
    r=np.concatenate([v[0] for v in pieces]);kind=np.concatenate([v[1] for v in pieces])
    D=np.vstack([v[2] for v in pieces]);T=np.vstack([v[3] for v in pieces])
    n=len(controls);tag=np.eye(6)[kind];weights=np.asarray(op['objective_weights']);base=np.maximum(.05,[max(r[kind==j]) for j in range(6)])
    # Physical trust constraints use the complete summed displacement; working
    # epigraphs act on the selected actual generalized eigen-directions and contacts.
    nz=np.max(abs(T),axis=1)>1e-13;T=T[nz]
    H=np.vstack((np.c_[D,-tag],np.c_[T,np.zeros((len(T),6))],np.c_[-T,np.zeros((len(T),6))]))
    rhs=np.r_[-r,np.ones(2*len(T))]
    # Penalize unused control amplitudes so that inactive patches do not consume the global derivative budget.
    from scipy.sparse import csr_matrix,eye,hstack,vstack
    old_rows=len(rhs);HH=hstack((csr_matrix(H),csr_matrix((old_rows,n))))
    zeros=csr_matrix((n,6));unit=eye(n,format='csr')
    H=vstack((HH,hstack((unit,zeros,-unit)),hstack((-unit,zeros,-unit))),format='csr')
    rhs=np.r_[rhs,np.zeros(2*n)]
    sol=linprog(np.r_[np.zeros(n),weights/base,np.full(n,op['coefficient_cost'])],A_ub=H,b_ub=rhs,bounds=[(-op['coefficient_limit'],op['coefficient_limit'])]*n+[(0,None)]*(6+n),
                method='highs',options={'time_limit':op['seconds']})
    if not sol.success:raise RuntimeError(str(sol.message))
    return sol.x[:n],dict(rows=len(rhs),controls=n,working_peaks=base.tolist(),predicted=sol.x[n:n+6].tolist(),objective=float(sol.fun))
