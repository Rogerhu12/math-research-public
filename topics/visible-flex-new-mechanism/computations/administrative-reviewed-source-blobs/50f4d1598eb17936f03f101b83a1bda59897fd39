"""Differentiate the actual ordered composition of transverse shears and both short-chord integrals."""
from types import SimpleNamespace
import numpy as np
from r938_transverse_physical_fourier_shears_and_their_two_entire_short_chord_moments import phi,wave_tables,change
from r938_local_normal_compression_of_the_translating_sphere_and_its_two_short_chord_moments import temporal


def phi_three(z,second):
    out=np.empty_like(z);small=abs(z)<.18
    out[~small]=(second[~small]-.5)/z[~small]
    a=z[small];term=np.full_like(a,1/6);total=term.copy()
    for k in range(1,15):
        term=term*a/(k+3);total+=term
    out[small]=total
    return out


def subset(mesh,base,packet,count):
    _,_,_,_,eig,_,curvature,balls=packet[:8]
    ids=set()
    for j in (0,1):
        ids.update(np.argsort(-abs(eig[:,j]-1))[:count]);ids.update(np.argsort(-abs(curvature[:,j]))[:count])
    pairs=balls[:count];edgeids=set()
    for _,a,b,_ in pairs:
        ids.update((a,b))
        match=mesh.short.index.get((a,b))
        if match is not None:edgeids.add(match[0])
    edges=np.array(sorted(edgeids),dtype=int);idx=np.array(sorted(ids),dtype=int)
    at={int(x):i for i,x in enumerate(idx)}
    start=np.array([at[mesh.short.starts[e]] for e in edges],dtype=int)
    end=np.array([at[mesh.short.ends[e]] for e in edges],dtype=int)
    index={(x,y):(j,) for j,(i,k) in enumerate(zip(start,end,strict=True)) for x,y in ((i,k),(k,i))}
    sub=SimpleNamespace(short=SimpleNamespace(starts=start,ends=end,edges=[mesh.short.edges[e] for e in edges],index=index))
    obs=(None,*[q[idx] for q in packet[1:7]],[(s,at[i],at[j],sg) for s,i,j,sg in pairs])
    return sub,(base[0][idx], [mm[edges] for mm in base[1]]),obs


def advance(mesh,t,value,dY,dm,spec,column):
    w=temporal(t,spec)
    if not w:return value,dY,dm
    Y,m=value;table=wave_tables(mesh,Y,m,spec)
    coeff=np.asarray(spec['coefficients']);f=len(coeff)//2;c=w*(coeff[:f]-1j*coeff[f:])
    axis=table[2];k=np.asarray(spec['frequencies'])@np.asarray(spec['frame'])[:2]
    z=(Y[:,0]-spec['center'])@k.T;E=np.exp(1j*z);g=Y[:,1:]@k.T
    d=np.einsum('nsja,fa->nsjf',dY,k,optimize=True)
    first=d[:,0];T=g[:,:2];H=g[:,2:]
    C=E*c[None];i0=[0,0,1];i1=[0,1,1]
    dz=1j*first;prime=1j*d[:,1:3]-first[:,None]*T[:,:,None]
    second=dz[:,None]*(1j*H[:,:,None]-T[:,i0,None]*T[:,i1,None])+1j*d[:,3:]
    second-=d[:,np.array(i0)+1]*T[:,i1,None]+T[:,i0,None]*d[:,np.array(i1)+1]
    scalar=np.einsum('nsjf,nf->nsj',np.concatenate((dz[:,None],prime,second),axis=1),C,optimize=True).real
    starts,ends=mesh.short.starts,mesh.short.ends
    length=np.array([e[-1] for e in mesh.short.edges])[:,None]
    ds,dq=first[starts],first[ends];Es=C[starts,None];Ee=C[ends,None]
    dms=[]
    for mm,bm,dmm in zip(m,table[1],dm,strict=True):
        U,F,B=np.moveaxis(mm@k.T,1,0)
        du,df,db=np.moveaxis(np.einsum('nsja,fa->nsjf',dmm,k,optimize=True),1,0)
        arg=1j*length*U;p,q=phi(arg);r=phi_three(arg,q)
        argdot=1j*length[:,None]*du
        dp=(p-q)[:,None]*argdot;dq2=(q-2*r)[:,None]*argdot
        u=U[:,None];p0=p[:,None];q0=q[:,None]
        vu=Es*((1j*ds)*(1j*u*p0)+1j*du*p0+1j*u*dp)
        vf=Es*((1j*ds)*(1j*F[:,None]-u*u*q0)+1j*df-2*u*du*q0-u*u*dq2)
        vb=Ee*((1j*dq)*(1j*B[:,None])+1j*db)-Es*((1j*ds)*u*u*(p0-q0)+
                    2*u*du*(p0-q0)+u*u*(dp-dq2))
        dv=np.stack((vu.sum(-1).real,vf.sum(-1).real,vb.sum(-1).real),axis=1)
        if column is not None:dv[:,:,column]+=w*(bm@(coeff/max(abs(coeff))))
        dms.append(dmm+dv[...,None]*axis)
    if column is not None:scalar[:,:,column]+=w*(table[0]@(coeff/max(abs(coeff))))
    return change(t,value,table,spec),dY+scalar[...,None]*axis,dms


def rows(mesh,t,base,packet,maps,selected,frames,tau,count):
    sm,value,obs=subset(mesh,base,packet,count)
    nj=len(selected);idx={j:i for i,j in enumerate(selected)}
    D=np.zeros((*value[0].shape[:2],nj,3))
    dm=[np.zeros((*u.shape[:2],nj,3)) for u in value[1]]
    for i,spec in enumerate(maps):
        value,D,dm=advance(sm,t,value,D,dm,spec,idx.get(i))
    Y,ms=value;_,N,G,directions,eig,principal,curv,balls=obs
    more=[D];mores=[[a] for a in dm]
    for sp in frames:
        w=temporal(t,sp);tab,bms,axis=wave_tables(sm,Y,ms,sp)
        more.append((w*tab)[...,None]*axis)
        for ls,b in zip(mores,bms,strict=True):ls.append((w*b)[...,None]*axis)
    D=np.concatenate(more,axis=2);dm=[np.concatenate(x,axis=2) for x in mores]
    answer=[];dual=np.linalg.solve(G,Y[:,1:3])
    for side in (0,1):
        for i in np.argsort(-abs(eig[:,side]-1.))[:count]:
            v=directions[i,:,side];T=v@Y[i,1:3];E=np.einsum('a,ajd->jd',v,D[i,1:3])
            delta=eig[i,side]-1.
            answer.append((0,abs(delta),2*np.sign(delta)*(E@T)))
        for i in np.argsort(-abs(curv[:,side]))[:count]:
            v=principal[i,:,side];q=np.array([v[0]**2,2*v[0]*v[1],v[1]**2]);k=curv[i,side]
            E=np.einsum('a,ajd->jd',v,D[i,1:3]);H=np.einsum('a,ajd->jd',q,D[i,3:])
            correction=np.einsum('a,ajd->jd',dual[i]@(q@Y[i,3:]),D[i,1:3])
            grad=(H-correction)@N[i]-2*k*(E@(v@Y[i,1:3]))
            answer.append((1,tau*abs(k),tau*np.sign(k)*grad))
    for _,i,j,_ in balls:
        pair=sm.short.index.get((i,j))
        if pair is None:
            u=Y[j,0]-Y[i,0];du=D[j,0]-D[i,0];operands=[(u,u,du,du)]
        else:
            h=pair[0];s=1 if sm.short.starts[h]==i else 2
            operands=[(m[h,0],m[h,s],b[h,0],b[h,s]) for m,b in zip(ms,dm,strict=True)]
        for u,v,du,dv in operands:
            den=u@u;proj=N[i]@v
            if den<=0:continue
            dproj=(dv-np.einsum('a,ajd->jd',dual[i]@v,D[i,1:3]))@N[i]
            answer.append((2,2*tau*abs(proj)/den,(2*tau/den)*(np.sign(proj)*dproj-2*abs(proj)*(du@u)/den)))
    return answer


def changed_maps(maps,selected,frames,step):
    result=[dict(v) for v in maps]
    for j,d in zip(selected,step[:len(selected)],strict=True):
        v=np.asarray(maps[j]['coefficients']);result[j]['coefficients']=(v+d*v/max(abs(v))).tolist()
    off=len(selected)
    for f in frames:
        n=2*len(f['frequencies']);c=step[off:off+n];off+=n
        if np.any(c):result.append(dict(f,coefficients=c.tolist()))
    if off!=len(step):raise ValueError('inconsistent joint gain and new physical coefficient widths')
    return result


def motion(mesh,t,base,maps):
    for desc in maps:
        if temporal(t,desc):
            base=change(t,base,wave_tables(mesh,*base,desc),desc)
    return base
