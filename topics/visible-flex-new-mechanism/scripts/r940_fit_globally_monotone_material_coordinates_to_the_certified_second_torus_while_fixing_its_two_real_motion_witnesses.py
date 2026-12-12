"""Release both material coordinates on the certified new torus, with one fixed actual initial metric."""
from pathlib import Path
from fractions import Fraction
import json, time, os
import numpy as np
from scipy.sparse import csr_matrix, coo_matrix, eye, diags, kron, vstack, hstack, block_diag
import osqp
from direct_accepted_dyadic_world_and_protected_controls import parent,repair,load_world,SH,cert
from actual_released_quintic_before_coupling_all_knots import ID,ZIP

DEN=1<<27
GRID=(19,23)
NC=GRID[0]*GRID[1]
OUT='full_torus_metric_with_monotone_material_layers_on_the_attained_two_end_world.json'
PAR='monotone_time_interpolated_map_layers_on_the_attained_two_end_torus.npz'
GUARDS='joint_all_knot_physical_riesz_directions_on_the_released_quintic_torus.json'


def at(t,nodes):
    j=min(max(np.searchsorted(nodes,t,side='right')-1,0),len(nodes)-2)
    w=(t-nodes[j])/(nodes[j+1]-nodes[j])
    return j,w


def cubic(x,n,order):
    s=x*n;k=np.floor(s).astype(int);u=s-k;v=1-u
    values=[np.stack((v**3,3*u**3-6*u*u+4,-3*u**3+3*u*u+3*u+1,u**3),axis=1)/6]
    if order:values.append(n*np.stack((-.5*v*v,1.5*u*u-2*u,-1.5*u*u+u+.5,.5*u*u),axis=1))
    if order>1:values.append(n*n*np.stack((v,3*u-2,1-3*u,u),axis=1))
    return (k[:,None]+np.arange(-1,3))%n,values


def mat_basis(q,order):
    iu,u=cubic(q[:,0],GRID[0],order);iv,v=cubic(q[:,1],GRID[1],order)
    idx=(iu[:,:,None]*GRID[1]+iv[:,None,:]).reshape(-1)
    return [csr_matrix(((u[i][:,:,None]*v[j][:,None,:]).ravel(),idx,16*np.arange(len(q)+1)),shape=(len(q),NC))
            for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)) if i+j<=order]


def material_jet(q,t,layers,nodes,order):
    n=len(q);R=np.zeros((n,6 if order==2 else 3,2));R[:,0]=q;R[:,1,0]=1;R[:,2,1]=1
    j,w=at(t,nodes)
    for layer in layers:
        c=((1-w)*layer[j]+w*layer[j+1])/DEN
        for axis in range(2):
            mat=mat_basis(R[:,0]%1,order)
            h=np.stack([v@c[axis].ravel() for v in mat],axis=1)
            update=np.empty(R.shape[:2]);update[:,0]=h[:,0]
            grad=h[:,1:3]
            for i in (1,2):update[:,i]=np.sum(grad*R[:,i],axis=1)
            if order==2:
                H=h[:,[3,4,4,5]].reshape(-1,2,2)
                for idx,a,b in ((3,1,1),(4,1,2),(5,2,2)):
                    update[:,idx]=np.sum(grad*R[:,idx],axis=1)+np.einsum('ni,nij,nj->n',R[:,a],H,R[:,b])
            R[:,:,axis]+=update
    return R


def physical_jet(K,tk,den,q,t,layers,nodes,order):
    j,w=at(t,tk);c=((1-w)*K[j]+w*K[j+1])/den
    if not layers:return parent.geom.Basis(q,*SH,order).jets(c)
    R=material_jet(q,t,layers,nodes,order)
    U=parent.geom.Basis(R[:,0]%1,*SH,order).jets(c)
    T=R[:,1:3]@U[:,1:3]
    if order==1:return np.concatenate((U[:,:1],T),axis=1)
    H=U[:,[3,4,4,5]].reshape(-1,2,2,3);z=[]
    for idx,a,b in ((3,1,1),(4,1,2),(5,2,2)):
        z.append(np.einsum('ni,nic->nc',R[:,idx],U[:,1:3])+np.einsum('ni,nijc,nj->nc',R[:,a],H,R[:,b]))
    return np.concatenate((U[:,:1],T,np.stack(z,axis=1)),axis=1)


def witness_mask(guards):
    q=np.vstack([z['q'] for z in guards])
    m=np.zeros(GRID,bool)
    # The extra neighbor on each side also covers multiplication rounding exactly at a knot.
    floor=np.floor(q*np.array(GRID)).astype(int)
    for i in range(-2,4):
        for j in range(-2,4):m[(floor[:,0]+i)%GRID[0],(floor[:,1]+j)%GRID[1]]=True
    return m.ravel()


def diagonal_bound(c):
    d0=int(np.diff(c[:,0],append=c[:,0,:1,:],axis=1).min())*GRID[0]
    d1=int(np.diff(c[:,1],append=c[:,1,:,:1],axis=2).min())*GRID[1]
    return [DEN+d0,DEN+d1]


def extreme(P,W):
    T=P[:,1:3];Y=W@T;e,V=np.linalg.eigh(Y@Y.swapaxes(1,2))
    return e,V.swapaxes(1,2)@W


def rows_at(P,q,mat,W):
    eig,V=extreme(P,W);T=P[:,1:3];H=P[:,[3,4,4,5]].reshape(-1,2,2,3)
    blocks=[];rhs=[]
    for side,sg in ((0,-1.),(1,1.)):
        err=sg*(eig[:,side]-1);ii=np.argsort(err)[-28:]
        v=V[ii,side];z=np.einsum('pi,pij->pj',v,T[ii])
        h=np.einsum('pi,piac,pc->pa',v,H[ii],z)
        a=np.einsum('pac,pc->pa',T[ii],z)
        D=mat[1][ii].multiply(v[:,:1])+mat[2][ii].multiply(v[:,1:])
        columns=[mat[0][ii].multiply(h[:,j,None])+D.multiply(a[:,j,None]) for j in range(2)]
        blocks.append((2*sg*hstack(columns)).tocsr());rhs.extend(-err[ii])
    return vstack(blocks,format='csr'),np.array(rhs)


def embed(M,j,w,nt):
    m=M.shape[0];n=2*NC
    return hstack([csr_matrix((m,j*n)),(1-w)*M,w*M,csr_matrix((m,(nt-2-j)*n))],format='csr')


def differences():
    ix=np.arange(NC).reshape(GRID);m=np.arange(NC)
    def diff(a):
        return coo_matrix((np.r_[-np.ones(NC),np.ones(NC)],
                          (np.r_[m,m],np.r_[m,np.roll(ix,-1,axis=a).ravel()])),shape=(NC,NC)).tocsr()
    return diff(0),diff(1)


def propose(K,tk,den,layers,nodes,guards,q,onset,release_marks=False,diameter=None):
    W0=parent.geom.Basis(q,*SH,1).jets(K[0].astype(float)/den)[:,1:3]
    W=np.linalg.inv(np.linalg.cholesky(W0@W0.swapaxes(1,2)));mat=mat_basis(q,1)
    train=np.unique(np.r_[nodes,tk[::4],(tk[:-1]+tk[1:])[::6]/2,(np.arange(49)+.643)/49,onset])
    A=[];b=[];fd=None
    for it,t in enumerate(train):
        P=physical_jet(K,tk,den,q,t,layers,nodes,2);M,values=rows_at(P,q,mat,W)
        j,w=at(t,nodes);A.append(embed(M,j,w,len(nodes)));b.extend(values)
        if it==len(train)//2:
            v=np.sin(np.arange(2*NC)*.239).reshape(2,-1)/120
            e,V=extreme(P,W);i=int(np.argmax(e[:,1]));tangent=V[i,1]
            grad=float((M@v.ravel())[-1])
            # Freeze the same direction and source material point for both true composed maps.
            def value(h):
                # A real trial layer of gain h is allowed here; all saved candidates are dyadic.
                l=np.tile((DEN*h*v).reshape(1,2,*GRID),(len(nodes),1,1,1))
                Z=physical_jet(K,tk,den,q[i:i+1],t,[l,*layers],nodes,1)
                d=tangent@Z[0,1:3];return d@d
            h=2**-15;fd=float(abs((value(h)-value(-h))/(2*h)-grad))
            if fd>4e-6:raise ArithmeticError(('material derivative through the existing registered world',fd))
    mat=vstack(A,format='csc');n=mat.shape[1];nt=len(nodes);nx,ny=differences()
    dx=kron(eye(nt),block_diag((nx,nx)),format='csr');dy=kron(eye(nt),block_diag((ny,ny)),format='csr')
    dt=kron(diags((-np.ones(nt-1),np.ones(nt-1)),(0,1),shape=(nt-1,nt)),eye(2*NC),format='csr')
    diag=kron(eye(nt),block_diag((GRID[0]*nx,GRID[1]*ny)),format='csr')
    penalty=(eye(n)+8*(dx.T@dx+dy.T@dy)+5*dt.T@dt).tocsc()
    both=hstack((mat,-np.ones((mat.shape[0],1))),format='csc')
    mark_budget=[]
    if release_marks:
        from actual_rational_signed_end_witnesses import poses
        if diameter is None:raise ValueError('actual initial diameter required')
        for mark in guards:
            pts=np.array(mark['q']);ww=np.asarray(mark['weights'],float);ww/=ww.sum()
            first=physical_jet(K,tk,den,pts,0.,layers,nodes,1)[:,0]
            end=physical_jet(K,tk,den,pts,1.,layers,nodes,1)
            _,er,loss=poses(first,end[:,0],ww,mark['sign'])
            charges=2*ww[:,None]*np.einsum('pi,pai->pa',er,end[:,1:3])
            weights=mat_basis(pts,0)[0]
            local=np.concatenate([weights.T@charges[:,j] for j in range(2)])
            mark_budget.append(float(ww@loss-(.30004*diameter)**2))
            line=hstack([csr_matrix((1,n-2*NC)),csr_matrix(-local[None,:]),csr_matrix((1,1))])
            both=vstack([both,line],format='csc')
    rest=vstack([diag,eye(n)],format='csc')
    constraints=vstack([both,hstack((rest,csr_matrix((rest.shape[0],1))))],format='csc')
    rhs=np.array(b);mask=witness_mask(guards);bound=np.full((nt,2,NC),.045);bound[0]=0
    if not release_marks:bound[-1,:,mask]=0
    lo=np.r_[np.full(len(b)+len(mark_budget),-np.inf),np.full(n,-.69),-bound.ravel()]
    hi=np.r_[rhs,mark_budget,np.full(n,np.inf),bound.ravel()]
    out=[];meta=[]
    for strength in (.045,.3):
        # OSQP minimizes half the quadratic form plus the common peak.
        problem=osqp.OSQP();P=block_diag((strength*penalty,csr_matrix((1,1))),format='csc')
        problem.setup(P=P,q=np.r_[np.zeros(n),1.],A=constraints,l=lo,u=hi,verbose=False,
                      eps_abs=1e-5,eps_rel=5e-5,max_iter=15000,time_limit=260.)
        s=problem.solve()
        meta.append(dict(weight=strength,status=str(s.info.status),rows=len(b),controls=n))
        if s.x is None or not np.all(np.isfinite(s.x)) or np.max(np.abs(s.x[:-1]))>.20:continue
        f=s.x[:-1].reshape(nt,2,*GRID)
        f[0]=0
        if not release_marks:f[-1].reshape(2,-1)[:,mask]=0
        out.append((f.copy(),len(meta)-1));meta[-1]['predicted_peak']=float(s.x[-1])
    return out,meta,fd


def full_price(K,tk,den,layers,nodes,q,times,limit=None,deadline=None):
    T=parent.geom.Basis(q,*SH,1).jets(K[0].astype(float)/den)[:,1:3]
    W=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)));err=np.zeros(2);where=[None,None]
    for t in times:
        if deadline is not None and time.time()>deadline:return dict(complete=False,sides=err.tolist(),feet=where,budget=True)
        Y=physical_jet(K,tk,den,q,t,layers,nodes,1)
        T=Y[:,1:3];u=W@T;ev=np.linalg.eigvalsh(u@u.swapaxes(1,2))
        for side,k,sg in ((0,0,-1.),(1,1,1.)):
            i=int(np.argmax(sg*(ev[:,k]-1)));e=sg*(ev[i,k]-1)
            if e>err[side]:err[side]=e;where[side]=[float(t),*q[i].tolist()]
        if limit is not None and max(err)>=limit:
            return dict(complete=False,sides=err.tolist(),feet=where)
    return dict(complete=True,sides=err.tolist(),feet=where)


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    K,tk,ep,mask,pick,ref=load_world(p,ID,ZIP);den=repair.DEN
    saved=json.loads((p/GUARDS).read_text())
    if (saved['source'],saved['source_zip'],saved['selected_parent'],saved['reference'])!=(ID,ZIP,pick,ref):
        raise ValueError('landmark weights belong to a different attained world')
    guards=saved['reconstructed_end_witnesses'];cap=Fraction(*ep['D_rational'])
    if len(guards)!=2 or sorted(z['sign'] for z in guards)!=[-1,1] or not all(Fraction(*z['absolute'])>3*cap/10 for z in guards):
        raise ValueError('the two exact weighted landmark certificates were not found')
    nodes=np.unique(np.r_[np.linspace(0,1,25),tk[1],tk[-2],tk[315]])
    fine_t=np.unique(np.r_[tk,(tk[:-1]+tk[1:])/2,(np.arange(119)+.67)/119,(np.arange(127)+.19)/127])
    fine_q=np.unique(np.vstack([parent.points((67,71),.341),parent.points((61,67),.784),parent.points((47,53),.213)]),axis=0)
    trainq=np.unique(np.vstack([parent.points((43,47),.321),parent.points((37,41),.978)]),axis=0)
    coarse_t=np.unique(np.r_[nodes,tk[::5],(tk[:-1]+tk[1:])[::7]/2,(np.arange(51)+.772)/51])
    coarse_q=np.unique(np.vstack([trainq[::2],parent.points((47,49),.838)]),axis=0)
    layers=[];S=dict(source=ID,source_zip=ZIP,selected_world=pick,reference=ref,denominator=DEN,nodes=nodes.tolist(),
                     whole_geometry='same images',signed=guards,initial_diameter=ep['D_rational'],image=ep['image'],steps=[],finished=False)
    save=lambda:(out/OUT).write_text(json.dumps(S));base=full_price(K,tk,den,layers,nodes,fine_q,fine_t)
    S['baseline']=base;S['audits']=[len(fine_t),len(fine_q)];save()
    deadline=int(os.environ['BOUR_SCIENCE_START'])+318*60
    for step in range(3):
        if time.time()+480>deadline:break
        onset=[z[0] for z in base['feet'] if z];points=[z[1:] for z in base['feet'] if z]
        trainq=np.unique(np.vstack([trainq,points]),axis=0)
        fields,meta,fd=propose(K,tk,den,layers,nodes,guards,trainq,onset)
        pool=[]
        for f,i in fields:
            for num in (16,8,4,2,1):
                c=np.rint(DEN*num*f/16).astype(np.int64);certificate=diagonal_bound(c)
                if min(certificate)<=0 or not np.any(c):continue
                if np.any(c[0]) or np.any(c[-1].reshape(2,-1)[:,witness_mask(guards)]):raise ArithmeticError('a protected label moved')
                pool.append((c,i,num,certificate))
        # Keep every actual direction before expensive repricing.
        if fields:np.savez_compressed(out/('material_layer_programs_%d.npz'%step),programs=np.array([x for x,_ in fields]),nodes=nodes)
        record=dict(proposals=meta,fd=fd,screen=[],tested=[]);S['steps'].append(record);save()
        for idx,(c,i,num,cert) in enumerate(pool):
            score=full_price(K,tk,den,[c,*layers],nodes,coarse_q,coarse_t,deadline=deadline)
            if not score['complete']:break
            record['screen'].append(dict(id=idx,program=i,gain=num,diagonal_lower_numerators=cert,price=score['sides']))
        chosen=None;value=max(base['sides'])
        for row in sorted(record['screen'],key=lambda x:max(x['price'])):
            if time.time()+100>deadline:break
            c=pool[row['id']][0];r=full_price(K,tk,den,[c,*layers],nodes,fine_q,fine_t,limit=value-1e-9,deadline=deadline)
            record['tested'].append(dict(id=row['id'],**r));save()
            if r['complete'] and max(r['sides'])<value-1e-9:
                chosen=row['id'];value=max(r['sides']);best=r
                np.savez_compressed(out/PAR,layers=np.asarray([c,*layers]),nodes=nodes,source=ID,world_choice=pick,denominator=DEN,chart_shape=GRID)
                record.update(selected=chosen,price=best);S.update(retained_layers=len(layers)+1,final=best);save()
        if chosen is None:break
        layers.insert(0,pool[chosen][0]);base=best;record.update(selected=chosen,price=best);save()
        np.savez_compressed(out/PAR,layers=np.asarray(layers),nodes=nodes,source=ID,world_choice=pick,denominator=DEN,chart_shape=GRID)
        print('positive full-torus material layer',step,chosen,base['sides'],record['screen'][chosen]['diagonal_lower_numerators'],flush=True)
    S.update(finished=True,retained_layers=len(layers),final=base);save()
    print('actual one common induced metric on the certified endpoint-released world',S['audits'],S['baseline']['sides'],len(layers),base['sides'],flush=True)


if __name__=='__main__':main()
