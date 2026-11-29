"""Active physical ball pairs and principal directions in the same R934 full closed phase worlds."""
import numpy as np
from scipy.optimize import linprog
from r932_common_closed_phase_flow_and_visible_stationary_caps import REFLECT,rotate
from r912_displaced_circular_meridian_and_folded_sheet import T,HARD,RIM
from r934_fixed_orbit_cartesian_gram_and_closed_phases import sampling,world_key,closed,check_arrays


def free_ids(reader,cloud,cap_counts):
    samples=list(sampling(reader))
    t=sorted({float(x) for patch,values,_,_ in samples for x in values})
    p=samples[0][3][:-1];nr=len(p);n=max(4,reader.order+3)
    G=n*nr;S=len(t)*nr
    wing_count=len(np.unique(np.r_[np.linspace(HARD,RIM,n+2)[1:-1],.31,.53]))
    W=wing_count*nr
    second=G+S+W+cap_counts[0]+G-nr
    if second+S+W+cap_counts[1]!=len(cloud):raise ValueError('changed complete closed shell row layout')
    def locate(i):
        if G<=i<G+S:j=i-G;sign=1
        elif second<=i<second+S:j=i-second;sign=-1
        else:return None
        a,b=divmod(j,nr)
        return ('bridge' if t[a]<T else 'return',t[a],p[b],sign)
    return locate


def axes(Y,num,tau):
    N=np.cross(Y[:,1],Y[:,2]);size=np.linalg.norm(N,axis=1)
    if np.min(size)<=0:raise ArithmeticError('singular sampled shell')
    N/=size[:,None]
    U=Y[:,1:3];g=U@U.swapaxes(1,2);L=np.linalg.cholesky(g)
    b=np.sum(Y[:,3:]*N[:,None,:],axis=-1)
    mat=b[:,[0,1,1,2]].reshape(-1,2,2)
    K=np.linalg.solve(L,mat);K=np.linalg.solve(L,K.swapaxes(1,2)).swapaxes(1,2)
    lam,V=np.linalg.eigh((K+K.swapaxes(1,2))/2)
    out=[]
    for sign in (-1,1):
        k=0 if sign==-1 else 1
        vals=1.-sign*tau*lam[:,k];count=min(num,len(vals))
        for idx in np.argpartition(vals,count-1)[:count]:
            v=np.linalg.solve(L[idx].T,V[idx,:,k]);out.append((int(idx),sign,float(lam[idx,k]),v))
    return N,size,out


def stack(reader,q,frozen,phase_count,count):
    key=[world_key(reader,q,frozen),phase_count,count]
    def work():
        full=closed(reader,frozen,q,phase_count)['all_phases'];residual=[];derivatives=[];tags=[]
        caps=[len(z['geometry']) for z in full['common_stationary_caps']]
        for row in full['phases']:
            Y=row['complete_world_six'];tau=row['actual_sampled_ball_radius'];beta=row['beta']
            locate=free_ids(reader,Y,caps);N,area,curv=axes(Y,count,tau)
            pairs=row['ordered_positive_and_negative_balls']
            ids=sorted(set(i for i,s,k,v in curv)|{p[j] for p in pairs for j in ('source','target')})
            index={v:i for i,v in enumerate(ids)};coords=[locate(i) for i in ids]
            sig=np.array([1 if c is None else c[3] for c in coords])
            phase_rows=[];col=[];U=Y[ids,1];P=Y[ids,2];normal=N[ids]
            for rec in pairs:
                phase_rows.append(rec['squared_clearance']/tau**2)
                tags.append([beta,'ordered squared ball divided by fixed current tau squared',rec['sign'],rec['source'],rec['target'],tau])
            for i,sign,k,v in curv:
                phase_rows.append(1-sign*tau*k);tags.append([beta,'principal direction at fixed current tau',i,sign,k,v.tolist(),tau])
            for d in np.eye(len(q))[3:]:
                Z=np.zeros((len(ids),6,3))
                for patch in ('bridge','return'):
                    selected=[j for j,c in enumerate(coords) if c is not None and c[0]==patch]
                    if not selected:continue
                    tt=np.array([coords[j][1] for j in selected]);pp=np.array([coords[j][2]+beta for j in selected])
                    _,z=reader.physical(q,d,tt,pp,patch);Z[selected]=rotate(z,beta)
                Z[sig<0]*=REFLECT
                dv=np.cross(Z[:,1],P)+np.cross(U,Z[:,2])
                dn=(dv-np.sum(dv*normal,axis=1)[:,None]*normal)/area[ids,None]
                colv=[]
                for rec in pairs:
                    i,j=rec['source'],rec['target'];a,b=index[i],index[j];s=rec['sign']
                    delta=Y[j,0]-Y[i,0];dd=Z[b,0]-Z[a,0]
                    colv.append((2*np.dot(delta-s*tau*N[i],dd)-2*s*tau*np.dot(delta,dn[a]))/tau**2)
                for i,sign,k,v in curv:
                    ix=index[i];h=np.array([v[0]**2,2*v[0]*v[1],v[1]**2])
                    dI=2*np.dot(v@Y[i,1:3],v@Z[ix,1:3])
                    dII=np.dot(h@Z[ix,3:],N[i])+np.dot(h@Y[i,3:],dn[ix])
                    colv.append(-sign*tau*(dII-k*dI))
                col.append(colv)
            residual.extend(phase_rows);derivatives.append(np.asarray(col).T)
        arr=np.concatenate(derivatives);r=np.asarray(residual);check_arrays(r,arr)
        return dict(slacks=r,derivatives=arr,tags=tags)
    return reader.book.unit('R934_current_true_ball_partners_principal_vectors_and_spatial_columns',key,work)


def guarded_step(readers,frozen,q,models,width,phases):
    geometry=[stack(r,q,frozen,phases,3) for r in readers]
    gram=[];values=[]
    for m in models:
        v=m['base'].ravel();n=min(720,len(v));idx=np.argpartition(np.abs(v),-n)[-n:]
        gram.append(m['J'][idx]);values.append(v[idx])
    A=np.concatenate(gram);v=np.concatenate(values);B=np.concatenate([r['derivatives'] for r in geometry])
    w=np.concatenate([r['slacks'] for r in geometry]);ones=np.ones(len(A))
    # A currently violated inequality may improve or hold steady. Full trial phases select their
    # own new partners, new eigenvectors and a new actual diameter before an acceptance.
    M=np.vstack([np.c_[A,-ones],np.c_[-A,-ones],np.c_[-B,np.zeros(len(B))]])
    rhs=np.r_[-v,v,np.maximum(w,0.)+1.e-9]
    ans=linprog(np.r_[np.zeros(len(q)-3),1.],A_ub=M,b_ub=rhs,
                bounds=[(-width,width)]*(len(q)-3)+[(0,None)],method='highs')
    if not ans.success:raise ArithmeticError(ans.message)
    check_arrays(ans.x);return np.r_[np.zeros(3),ans.x[:-1]]
