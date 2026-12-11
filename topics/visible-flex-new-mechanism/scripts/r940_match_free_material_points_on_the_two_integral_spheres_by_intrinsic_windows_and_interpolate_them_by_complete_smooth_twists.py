"""Select correspondences on two complete, thick worlds and build one positive latitude twist for each selected match."""
import json,sys
from pathlib import Path

import numpy as np
from scipy.sparse.csgraph import dijkstra
from scipy.sparse import csr_matrix
from scipy.spatial import cKDTree
from scipy.spatial.distance import cdist
from flint import arb,ctx
import r940_reselect_the_complete_macroscopic_configuration_under_both_intrinsic_distance_windows_before_a_joint_physical_step as search

initial=search.initial
joint=search.joint
free=search.free


def positions(sc,points):
    g,x,D=sc.metric(points)
    n=np.cross(D[:,:,0],D[:,:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    return x,n


def distance_windows(sc,marks,net,r):
    x,n=positions(sc,marks);a=sc.metric(net)[1]
    vertices=np.vstack((x,a));links=cKDTree(vertices).query_pairs(1.80*r,output_type='ndarray')
    l,m=links.T;dist=np.linalg.norm(vertices[l]-vertices[m],axis=1);L=search.arc(dist,r)
    mat=csr_matrix((np.r_[L,L],(np.r_[l,m],np.r_[m,l])),shape=(len(vertices),len(vertices)))
    upper=dijkstra(mat,directed=False,indices=np.arange(len(x)))[:,:len(x)]
    c=cdist(x,x);v=(x[:,None]-x[None,:])/np.maximum(1e-25,c[:,:,None])
    a=np.arcsin(np.clip(np.abs(np.einsum('ijx,ix->ij',v,n)),0,1))
    lower=c+np.where(c>=r*(a+a.T),r*((a-np.sin(a))+(a-np.sin(a)).T),0.)
    np.fill_diagonal(lower,0.)
    return x,lower,upper


def pose(x,y,w,sgn):
    w=w/w.sum();a=x-w@x;b=y-w@y;u,s,v=np.linalg.svd((a*w[:,None]).T@b)
    Q=u@np.diag([1,1,sgn*np.linalg.det(u@v)])@v
    return Q,w@y-w@x@Q


def grow(x,y,l0,u0,l1,u1,rng,length):
    n=len(x);allowed=np.ones((n,n),bool);ii=[];jj=[];scores=[]
    i,j=rng.integers(0,n,size=2)
    for k in range(length):
        ii.append(i);jj.append(j)
        allowed&=(l0[i,:,None]<u1[j,None,:]+2e-7)&(l1[j,None,:]<u0[i,:,None]+2e-7)
        allowed[i,:]=False;allowed[:,j]=False
        if k==0:
            score=np.abs(np.linalg.norm(x-x[i],axis=1)[:,None]-np.linalg.norm(y-y[j],axis=1)[None,:])
        else:
            a=x[ii];b=y[jj];err=[]
            for sg in (1,-1):
                w=np.ones(len(ii))
                if k>=3:
                    for rep in range(3):
                        Q,tr=pose(a,b,w,sg);w[np.linalg.norm(a@Q+tr-b,axis=1).argmax()]+=1.
                Q,tr=pose(a,b,w,sg);err.append(cdist(x@Q+tr,y))
            score=np.minimum(*err)
        m=np.flatnonzero(allowed);count=len(m)
        if not count:break
        rank=min(50,count);pool=m[np.argpartition(score.ravel()[m],-rank)[-rank:]]
        pool=pool[np.argsort(-score.ravel()[pool])]
        index=int(min(rank-1,rng.geometric(.20)-1))
        if k>=2 and len(pool)>1:
            # The two current rigid fits can be nonunique. Rank several candidate insertions
            # by refitting both signs on the full trial set, including the new pair.
            pool=pool[np.unique(np.r_[0,index,rng.integers(0,len(pool),size=4)])]
            opts=[]
            for z in pool:
                a0,b0=divmod(int(z),n)
                nx=x[ii+[a0]];ny=y[jj+[b0]]
                val=min(free.motion(nx,ny,np.ones(len(nx)),sg)[0] for sg in (1,-1))
                opts.append(val+.025*rng.random())
            z=pool[np.argmax(opts)]
        else:z=pool[index]
        i,j=divmod(int(z),n)
    if len(ii)<3:return None
    vals=[search.fastweights(x[ii],y[jj],sg) for sg in (1,-1)]
    return min(vals),np.array(ii),np.array(jj)


def twist(n,J,a,t0,h,beta):
    if h>2:ang=np.full(len(n),beta);der=np.zeros(len(n))
    else:
        z=(n@a-t0)/h;v=np.maximum(1-z*z,0.);ang=beta*v**4;der=(-8*beta/h)*z*v**3
    co=np.cos(ang);si=np.sin(ang);dot=n@a
    y=co[:,None]*n+si[:,None]*np.cross(a,n)+((1-co)*dot)[:,None]*a
    jj=co[:,None,None]*J+si[:,None,None]*np.cross(np.broadcast_to(a[None,:,None],J.shape),J,axis=1)+((1-co)[:,None]*(a@J))[:,None,:]*a[None,:,None]
    jj+=np.cross(a,y)[:,:,None]*der[:,None,None]*(a@J)[:,None,:]
    return y,jj


def make_twists(n0,n1):
    n=n0.copy();J=joint.local_frame(n);actions=[]
    for i,(u,v) in enumerate(zip(n,n1)):
        u=n[i].copy();sep=np.linalg.norm(u-v)
        if sep<1e-12:continue
        axis=(u-v)/sep;E=joint.local_frame(axis[None])[0];theta=np.arange(720)*np.pi/720
        axes=np.cos(theta)[:,None]*E[:,0]+np.sin(theta)[:,None]*E[:,1]
        t=axes@u;theta=np.arctan2(axes@np.cross(u,v),u@v-t*t)
        h=np.full(len(t),3.) if not i else .96*np.min(np.abs(axes@n[:i].T-t[:,None]),axis=1)
        cost=np.abs(theta)*np.maximum(1-t*t,.005)/np.maximum(h,1e-14)
        k=cost.argmin();assert h[k]>1e-9 and abs(t[k])<1
        aa=axes[k];b,t0,hh=theta[k],t[k],min(2.,h[k]) if i else 3.
        n,J=twist(n,J,aa,t0,hh,b);actions.append([*aa,t0,hh,b])
        assert np.max(np.linalg.norm(n[:i+1]-n1[:i+1],axis=1))<2e-7
    return np.array(actions),float(np.linalg.norm(n-n1,axis=1).max())


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=176
    get=lambda name:np.load(next(root.rglob(name)))
    data=get('actual-physical-spherical-changes-and-linear-Steiner-clock.npz')
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz');bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    chosen=json.loads(next(root.rglob('a-concrete-initial-mass-station-and-two-physical-macro-marks.json')).read_text())['chosen']
    endpoint=json.loads(next(root.rglob('true-steiner-corrected-terminal-geometry.json')).read_text())
    ax=data['axes'];m=joint.Model(6);m.centers=list(np.split(ax,np.cumsum([2*z+1 for z in range(6)])))
    ang,w=joint.quad(100);tab=m.tab(ang);base=old['coeff'];donor=old['donor'];j=chosen['interval'];t=chosen['local_time']
    c0=(1-t)*base[j]+t*base[j+1]+np.mean(chosen['beta'])*donor
    make=lambda c:free.prev.Section(m,c,float(bal['offset']),tab,w,donor)
    sc0=make(c0);sc1=make(data['coeff'][-1]);sc0.s=float(arb(chosen['s']).mid());sc0.d=float(arb(chosen['d']).mid());sc1.s=float(arb(endpoint['s']).mid());sc1.d=float(arb(endpoint['d']).mid())
    dirs=joint.sphere(cfg['landmarks'])[0];fine=joint.sphere(cfg['graph'])[0];r=cfg['radius']
    x,l0,u0=distance_windows(sc0,dirs,fine,r);y,l1,u1=distance_windows(sc1,dirs,fine,r)
    rng=np.random.default_rng(218418);winners=[];history=[]
    for s in range(cfg['seeds']):
        ans=grow(x,y,l0,u0,l1,u1,rng,cfg['max_marks'])
        if ans is None:continue
        score,i,h=ans;history.append([s,score,len(i)])
        if len(winners)<16 or score>winners[-1][0]:
            winners.append((score,s,i,h));winners.sort(key=lambda z:-z[0]);del winners[16:]
        if (s+1)%100==0:print('COUPLED TWO-WAY MARK SEARCH',s+1,winners[0][:2],len(winners[0][2]),flush=True)
    best=None
    for score,seed,i,h in winners:
        W=np.array([free.weights(x[i],y[h],sg,95) for sg in (1,-1)])
        mag=[free.motion(x[i],y[h],wt,sg)[0] for wt,sg in zip(W,(1,-1))]
        if best is None or min(mag)>best[0]:best=(min(mag),seed,i,h,W,mag)
    val,seed,i,h,W,mag=best;act,err=make_twists(dirs[i],dirs[h]);H=sc0.metric(fine)[0];L=np.linalg.inv(np.linalg.cholesky(H))
    rays=fine.copy();J=joint.local_frame(fine)
    for row in act:rays,J=twist(rays,J,row[:3],*row[3:])
    F=sc1.metric(rays)[0];B=search.korn.col(joint.local_frame(rays))@J@search.korn.col(L);eig=np.linalg.eigvalsh(search.korn.col(B)@F@B)
    dy=initial.dy;axis=[[dy(z) for z in row] for row in ax];B0=dy(chosen['beta'][0]).union(dy(chosen['beta'][1]))
    C=[(1-dy(t))*dy(a)+dy(t)*dy(b)+B0*dy(v) for a,b,v in zip(base[j],base[j+1],donor)]
    D=[dy(z) for z in data['coeff'][-1]];A=[initial.point(z,C,axis,arb(chosen['s']),arb(chosen['d'])) for z in dirs[i]]
    B=[initial.point(z,D,axis,arb(endpoint['s']),arb(endpoint['d'])) for z in dirs[h]]
    sign=[initial.price.signed(A,B,wt,sg) for sg,wt in zip((1,-1),W)]
    upper=l0[np.ix_(i,i)]-u1[np.ix_(h,h)];rev=l1[np.ix_(h,h)]-u0[np.ix_(i,i)]
    tri=np.triu_indices(len(i),1);bad=max(upper[tri].max(),rev[tri].max())
    print('INDEPENDENT SIGNED MATERIAL BOUNDS AND FINAL TWO-WAY ROUTE CHECK',seed,len(i),[str(z) for z in sign],bad,flush=True)
    print('ONE COMPLETE POSITIVE SPHERICAL ISOTOPY INTERPOLATING ALL THESE MARKS',len(act),err,eig.min(),eig.max(),flush=True)
    np.savez_compressed(out/'free-two-way-intrinsic-material-correspondences-and-global-latitude-twist-isotopy.npz',initial=dirs[i],terminal=dirs[h],actions=act,weights=W,history=history,world0=x[i],world1=y[h],signed=[float(z.lower())-1e-9 for z in sign],initial_lower=l0[np.ix_(i,i)],initial_upper=u0[np.ix_(i,i)],terminal_lower=l1[np.ix_(h,h)],terminal_upper=u1[np.ix_(h,h)],spectrum=eig)
if __name__=='__main__':
    main()
