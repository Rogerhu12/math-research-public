"""Joint measured step for the rigid cores, their collars and the moving initial reference."""
import numpy as np
from scipy.optimize import linprog
from r938_joint_temporal_endpoint_and_interior_curvature_corrections_on_the_four_change_sphere import TimePulses


def names(net,t,packet,slots,limit):
    # Rankings only select native columns. Their full transported derivatives are used below.
    motion=net.motion
    B=TimePulses.shape_basis(motion,net.setup,t);Y=packet['Y'];W=packet['W'];Z=W@Y[:,1:3]
    ev=np.linalg.eigvalsh(Z@Z.swapaxes(1,2));err=np.max(abs(ev-1),axis=1)
    k=packet['k'];n=packet['normal']
    sites=[(int(np.argmax(err)),1),(int(np.argmax(np.abs(k).max(axis=1))),2),
           (int(np.argmax(k.prod(axis=1))),2),(int(np.argmin(k.prod(axis=1))),2)]
    sites.extend((i,0) for row in packet['ball_rows'][:2] for i in row[1:3])
    work=[]
    for i,typ in sites:
        rank=np.max(abs(B[i,1:3]),axis=0) if typ==1 else np.max(abs(B[i,3:]),axis=0) if typ==2 else abs(B[i,0])+np.max(abs(B[i,1:3]),axis=0)
        axes=np.argsort(-abs(n[i])) if typ!=1 else np.argsort(-np.max(abs(Y[i,1:3]),axis=0))
        ids=np.argsort(-rank,kind='stable')[:limit]
        for j in ids:
            if rank[j]>1.e-15:
                for axis in axes:
                    for slot in slots:
                        if motion.weights(t)[slot]!=0 or motion.weights(1.)[slot]!=0:
                            work.append((int(slot),int(j),int(axis)))
    return list(dict.fromkeys(work))


def step(nets,times,slots,peaks,initial,trust,number,tau,visit,cap):
    packets=[];groups=[]
    for net in nets:
        for t in times:
            _,p,_=net.observe(t)
            packets.append((net,t,p));groups.append(names(net,t,p,slots,2))
    merged={}
    for i in range(max(map(len,groups),default=0)):
        for g in groups:
            if i<len(g):merged[g[i]]=None
    rows=list(merged)
    if not rows:return None,{'reason':'no active source columns'}
    if len(rows)>cap:
        # Keep the leading representatives and rotate the remaining native coordinates.
        front=rows[:cap//2];extra=rows[cap//2:]
        start=(int(visit)*max(1,cap//3))%len(extra)
        rows=front+(extra[start:]+extra[:start])[:cap-len(front)]
    cols=np.array(rows,dtype=int);data=[];variables=len(cols)
    base=np.maximum(.4,np.r_[peaks,initial[:2]])
    def add(which,value,j):
        if value>=.42*base[which] and np.isfinite(j).all():
            data.append((which,value/base[which],j/base[which]))
    initial_deriv={id(net):net.motion.directional(net.setup,1.,cols) for net in nets}
    for net,t,p in packets:
        m=net.motion;Y=p['Y'];T=Y[:,1:3];W=p['W'];normal=p['normal'];k=p['k']
        G=p['gram'];D=m.directional(net.setup,t,cols)
        D0=initial_deriv[id(net)];T0=net.wide[:,1:3]
        Z=W@T;ev,U=np.linalg.eigh(Z@Z.swapaxes(1,2))
        for side,sg in ((0,-1.),(1,1.)):
            e=sg*(ev[:,side]-1.)
            for i in np.argsort(-e)[:number]:
                u=U[i,:,side]@W[i]
                d=2*np.einsum('a,akd,d->k',u,D[i,1:3],u@T[i])
                d-=2*ev[i,side]*np.einsum('a,akd,d->k',u,D0[i,1:3],u@T0[i])
                add(0,e[i],sg*d)
        K=k.prod(axis=1)
        sites=set(np.argsort(-abs(k).max(axis=1))[:number].tolist())
        if t==1.:sites.update(np.r_[np.argsort(K)[:number],np.argsort(-K)[:number]].tolist())
        for i in sites:
            corr=Y[i,3:]@np.linalg.solve(G[i],T[i]).T
            dII=D[i,3:]-np.einsum('ij,jkd->ikd',corr,D[i,1:3])
            ds=[]
            for j in (0,1):
                v=p['dirs'][i,:,j];w=np.array([v[0]**2,2*v[0]*v[1],v[1]**2])
                J=np.einsum('a,akd,d->k',w,dII,normal[i])-2*k[i,j]*np.einsum('a,akd,d->k',v,D[i,1:3],v@T[i])
                ds.append(J);add(1,net.prior.tau*abs(k[i,j]),net.prior.tau*np.sign(k[i,j])*J)
            if t==1.:
                sign=1. if K[i]>=0 else -1.
                add(3 if sign>0 else 4,abs(K[i])*tau**2,sign*tau**2*(k[i,0]*ds[1]+k[i,1]*ds[0]))
        processed=set()
        for _,i,j,_ in p['ball_rows'][:number]:
            for a,b in ((i,j),(j,i)):
                if (a,b) in processed:continue
                processed.add((a,b))
                if b in net.view.by.get(a,[]):
                    for order in (4,8):
                        ret=m.contact_derivative(net.view.labels[a],net.view.labels[b],t,net.prior.tau,order,cols)
                        if ret is not None:add(2,abs(ret[0]),np.sign(ret[0])*ret[1])
                else:
                    chord=Y[b,0]-Y[a,0];sq=chord@chord
                    if sq<=0:continue
                    proj=chord@normal[a];sign=np.sign(proj)
                    value=2*net.prior.tau*abs(proj)/sq
                    tangent=np.linalg.solve(G[a],T[a]@chord);dc=D[b,0]-D[a,0]
                    jv=(2*net.prior.tau*sign*(dc-np.einsum('a,akd->kd',tangent,D[a,1:3]))@normal[a]
                        -2*value*(dc@chord))/sq
                    add(2,value,jv)
    if not data:return None,{'reason':'no finite active derivative'}
    typ,y,A=zip(*data);A=np.asarray(A)
    E=-np.eye(5)[list(typ)]
    weights=np.roll([1.2,.75,.65],visit%3).tolist()+[.65,.65]
    sol=linprog(np.r_[np.full(2*variables,.0008),weights],A_ub=np.c_[A,-A,E],b_ub=-np.asarray(y),
        bounds=[(0.,trust)]*(2*variables)+[(0.,None)]*5,method='highs')
    info=dict(rows=len(data),columns=variables,success=bool(sol.success),message=sol.message)
    if not sol.success:return None,info
    dq=np.zeros_like(nets[0].motion.q)
    dq[tuple(cols.T)]=sol.x[:variables]-sol.x[variables:2*variables]
    info['predicted']=sol.x[-5:].tolist()
    return dq,info
