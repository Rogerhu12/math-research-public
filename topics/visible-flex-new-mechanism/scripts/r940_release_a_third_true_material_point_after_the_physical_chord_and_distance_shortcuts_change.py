"""Add a third newly released physical label to regular and expanded two-endpoint metric windows."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra
from numba import njit
import r940_change_the_actual_spherical_chord_and_its_competing_intrinsic_shortcuts_by_smooth_ambient_fields as mover
bank=mover.bank
K=np.sqrt((1+1e-6)/(1-1e-6))


def stars(x,n,ids):
    edges=cKDTree(x).query_pairs(1.89*mover.CHAIN_RADIUS,output_type='ndarray')
    i,j=edges.T
    w=2*mover.CHAIN_RADIUS*np.arcsin(np.linalg.norm(x[i]-x[j],axis=1)/(2*mover.CHAIN_RADIUS))
    graph=csr_matrix((np.r_[w,w],(np.r_[i,j],np.r_[j,i])),shape=(len(x),len(x)))
    D=dijkstra(graph,indices=ids)
    out={}
    for ix,k in enumerate(ids):
        v=x-x[k];c=np.linalg.norm(v,axis=1);dn=np.maximum(c,1e-14)
        alpha=np.arcsin(np.clip(abs(v@n[k])/dn,0,1))
        beta=np.arcsin(np.clip(abs((v*n).sum(axis=1))/dn,0,1))
        lo=c+np.where(c>=mover.CHAIN_RADIUS*(alpha+beta),mover.CHAIN_RADIUS*(alpha+beta-np.sin(alpha)-np.sin(beta)),0.)
        out[int(k)]=np.column_stack([c,lo,D[ix]])
    return out


@njit
def rms3(A,B,C,D,E,F,w0,w1):
    # Two triangles are expressed in the bases of edges from their first vertex.
    # A=a_01², B=a_02², C=<a_01,a_02>, with analogous D,E,F at the other pose.
    w2=1-w0-w1
    x=w1*(1-w1);y=-w1*w2;z=w2*(1-w2)
    U=x*x*A+2*x*y*C+y*y*B
    V=x*y*A+(x*z+y*y)*C+y*z*B
    W=y*y*A+2*y*z*C+z*z*B
    det0=max(0.,A*B-C*C);det1=max(0.,D*E-F*F)
    nuc=np.sqrt(max(0.,U*D+2*V*F+W*E+2*w0*w1*w2*np.sqrt(det0*det1)))
    return np.sqrt(max(0.,x*(A+D)+2*y*(C+F)+z*(B+E)-2*nuc))


@njit
def scan(s0,s1,t0,t1,ia,ja,ib,jb,reserve):
    c0=s0[ja,0];c1=t0[jb,0]
    gate=min(K*s0[ja,2]-t0[jb,1],K*t0[jb,2]-s0[ja,1])
    best=.5*abs(c0-c1);rec=np.full(12,np.nan)
    if gate<reserve:return best,rec,0
    seen=0
    for i in range(len(s0)):
        if i==ia or i==ja:continue
        A=c0*c0;B=s0[i,0]**2
        C=.5*(A+B-s1[i,0]**2)
        x0=C/c0-c0/2
        r0=np.sqrt(max(0.,B-C*C/A))
        for j in range(len(t0)):
            if j==ib or j==jb:continue
            margin=min(gate,K*s0[i,2]-t0[j,1],K*t0[j,2]-s0[i,1],
                       K*s1[i,2]-t1[j,1],K*t1[j,2]-s1[i,1])
            if margin<reserve:continue
            D=c1*c1;E=t0[j,0]**2
            F=.5*(D+E-t1[j,0]**2)
            x1=F/c1-c1/2;r1=np.sqrt(max(0.,E-F*F/D))
            if (x0-x1)**2+(r0-r1)**2<=best*best:continue
            seen+=1
            for w2 in (.04,.14,.28,.4,.53):
                for balance in (.32,.5,.68):
                    w0=(1-w2)*balance;w1=1-w2-w0
                    v=rms3(A,B,C,D,E,F,w0,w1)
                    if v>best:
                        best=v
                        rec=np.array([ia,ja,i,ib,jb,j,w0,w1,w2,v,margin,gate])
    return best,rec,seen



def actual_changed_tensors(model, new, directions, weights, t, audit_d, audit_w):
    sample=mover.tangent_sample(model,t,directions,weights)
    audit=mover.tangent_sample(model,t,audit_d,audit_w)
    coeff=t*new['coeff']
    centers=new['centers']
    width=float(new['width'])
    audit_field=mover.WorldFields(audit[0],centers,width)
    target=(audit[2].sum(),audit[2]@np.trace(audit[4],axis1=1,axis2=2)/2)
    scale,offset,*_=mover.normalize_steiner(audit_field.geometry(coeff,audit),target)
    field=mover.WorldFields(sample[0],centers,width)
    _,J,N,norm=field.raw(coeff,sample[1])
    jac=bank.frame(model,t,directions)[1]
    G=jac.transpose(0,2,1)@jac
    L=np.linalg.cholesky(G)
    oldb=L@sample[4]@L.transpose(0,2,1)
    weights2=(N@coeff.T)*field.value
    xi=field.delta@jac
    hess=np.einsum('nk,nki,nkj->nij',weights2,xi,xi)/width**4
    hess-=np.sum(weights2,axis=1)[:,None,None]*G/width**2
    B=oldb/norm[:,None,None]-hess
    T=J@jac
    raw=T.transpose(0,2,1)@T
    third=B@np.linalg.solve(raw,B)
    return scale**2*(raw+2*offset*B+offset**2*third),scale*(B+offset*third)


def price_normal_and_wave_cones(model,new,cfg,out):
    from scipy.optimize import linprog
    d,weights=bank.old.lat.loop.joint.quad(cfg['cone_order'])
    d2,w2=bank.old.lat.loop.joint.quad(cfg['normalization_order'])
    clocks=np.linspace(0,1,cfg['cone_times'])
    pairs=[actual_changed_tensors(model,new,d,weights,float(t),d2,w2) for t in clocks]
    G,B=map(np.asarray,zip(*pairs))
    wh=np.linalg.inv(np.linalg.cholesky(G[0]))
    G=wh[None]@G@wh.transpose(0,2,1)[None]
    B=wh[None]@B@wh.transpose(0,2,1)[None]
    ray=np.arange(32)*np.pi/32
    rays=np.column_stack([np.cos(ray),np.sin(ray)])
    hrows=np.column_stack([rays[:,0]**2,2*rays[:,0]*rays[:,1],rays[:,1]**2])
    rows=[];sols=[]
    for p in range(len(d)):
        gs=G[:,p];bs=B[:,p]
        count=len(gs)
        mats=np.zeros((count,3,2,2));mats[:,2]=2*bs
        hyper=np.zeros(count,bool)
        for i,b in enumerate(bs):
            val,e=np.linalg.eigh(b)
            if min(-val[0],val[1])<=.01:continue
            hyper[i]=True
            for k,sg in enumerate([-1,1]):
                a=e[:,1]*np.sqrt(val[1])+sg*e[:,0]*np.sqrt(-val[0])
                a/=np.linalg.norm(a);mats[i,k]=np.outer(a,a)
        M=np.zeros((count*len(ray),4+3*count));rhs=[]
        for i in range(count):
            sl=slice(i*len(ray),(i+1)*len(ray))
            M[sl,:3]=-hrows
            M[sl,4+3*i:7+3*i]=np.einsum('ri,jik,rk->rj',rays,mats[i],rays)
            rhs.extend(np.einsum('ri,ij,rj->r',rays,gs[i],rays))
        M=np.vstack([M,-M]);M[:,3]=-1
        bvec=np.r_[-np.array(rhs),rhs]
        site=[];fits=[]
        for cap,offset in cfg['normal_caps']:
            bounds=[(None,None)]*3+[(0,None)]
            for h in hyper:
                bounds.extend([(0,cap if h else 0)]*2+[(-offset,offset)])
            lp=linprog(np.eye(1,M.shape[1],3)[0],A_ub=M,b_ub=bvec,bounds=bounds,method='highs')
            if not lp.success:raise RuntimeError(lp.message)
            h=np.array([[lp.x[0],lp.x[1]],[lp.x[1],lp.x[2]]])
            if np.linalg.eigvalsh(h)[0]<=0:raise ValueError('static fitted center left the SPD cone')
            corr=np.einsum('tj,tjkl->tkl',lp.x[4:].reshape(count,3),mats)
            err=gs+corr-h
            peak=np.max(abs(np.linalg.eigvalsh(err)))
            site.append([lp.fun,peak,np.max(abs(lp.x[6::3])),hyper.sum()])
            fits.append(lp.x)
        rows.append(site);sols.append(fits)
    rows=np.asarray(rows)
    for i,cap in enumerate(cfg['normal_caps']):
        e=rows[:,i,1];base=rows[:,0,1];w=weights/weights.sum()
        print('CHANGED MULTI-POSE PHYSICAL SLOW NORMAL AND CARRIER',cap,'maximum',e.max(),
              'weighted',w@e,'best gain',(base-e).max(),'fraction improving at least one percent',w@(e<.99*base),
              'worst cap/noncap',d[np.argmax(e)],rows[np.argmax(e),i],flush=True)
    np.savez_compressed(out/'actual-slow-normal-and-two-wave-gains-on-the-changed-spatial-movie.npz',
                        grams=G,forms=B,marks=d,weights=weights,times=clocks,results=rows,solutions=sols)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    old=bank.old
    model=old.Actual(root,cfg)
    hull=np.load(next(root.rglob('exhaustive-newly-matched-physical-sphere-chords.npz')))
    new=np.load(next(root.rglob('physical-shortcut-and-chord-correction.npz')))
    price_normal_and_wave_cones(model,new,cfg,out)
    fine=hull['fine'];x0,_,n0,_=bank.frame(model,0.,fine)
    x1,_,n1,_=bank.frame(model,1.,fine)
    raw=mover.WorldFields(x1,new['centers'],float(new['width']))
    z,_,n,_=raw.raw(new['coeff'],n1)
    scal,q,*_=new['audit']
    x1=scal*(z+q*n)
    parent=hull['directions']
    coarse=cKDTree(fine).query(parent)[1]
    # Deliberately include secure lower/upper-window intersections, not only nearly tangent ones.
    A,I=bank.data(x0[coarse],n0[coarse],mover.CHAIN_RADIUS)
    B,J=bank.data(x1[coarse],n[coarse],mover.CHAIN_RADIUS)
    seeds={}
    for allow in [0,-.025,-.06,-.11,-.17,-.24]:
        for z in bank.choose(A,B,I,J,allow):
            ids=tuple(coarse[z[1:5].astype(int)])
            seeds[ids]=1
            seeds[ids[:2]+ids[2:][::-1]]=1
    for z in hull['audit'][0][4:].reshape(2,11):
        ids=tuple(z[1:5].astype(int))
        seeds[ids]=1;seeds[ids[:2]+ids[2:][::-1]]=1
    ids0=sorted({i for a in seeds for i in a[:2]});ids1=sorted({i for a in seeds for i in a[2:]})
    S=stars(x0,n0,np.array(ids0));T=stars(x1,n,np.array(ids1))
    log=[]
    for reserve in cfg['reserve']:
        best=-1;entry=None;ntotal=0
        for a,b,i,j in seeds:
            v,row,nt=scan(S[a],S[b],T[i],T[j],a,b,i,j,reserve)
            ntotal+=nt
            if np.isfinite(row).all() and v>best:
                best=v;entry=row.copy()
        if entry is None:
            print('NO THREE POSITIVE WEIGHTS BEAT SEED PAIRS',reserve,ntotal,flush=True)
            continue
        ids=entry[:6].astype(int);w=entry[6:9]
        X=x0[ids[:3]];Y=x1[ids[3:]]
        X-=w@X;Y-=w@Y
        U,sv,Vh=np.linalg.svd((X*w[:,None]).T@Y)
        energy=(w*(np.sum(X*X,axis=1)+np.sum(Y*Y,axis=1))).sum()
        signed=[np.sqrt(max(0.,energy-2*(sv[:2].sum()+sgn*np.linalg.det(U@Vh)*sv[2]))) for sgn in [-1,1]]
        assert np.max(abs(np.array(signed)-best))<1e-7
        print('COMPLETE PHYSICALLY CHANGED THREE MARKS',reserve,len(seeds),ntotal,entry,'independent true signed',signed,flush=True)
        log.append([reserve,*entry]);np.savez_compressed(out/'actual-three-independent-physical-labels-after-the-rerouted-chord.npz',
                          results=log,material=fine[ids],fine=fine,centers=new['centers'],coeff=new['coeff'],width=new['width'])
if __name__=='__main__':main()
