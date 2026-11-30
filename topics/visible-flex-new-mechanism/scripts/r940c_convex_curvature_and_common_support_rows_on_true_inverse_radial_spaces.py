"""Finite support, curvature and three-component metric cones on the same inverse-radial shape."""
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import pdist,squareform
from scipy.sparse import csr_matrix,hstack,vstack
from r940_common_center_support_and_inverse_radial_cartesian_shapes import Basis,SIGN,coefficients,reduced_rows
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def choose_fields(labels,limits):
    specs=[]
    for k,t,p in labels:
        lo,hi=limits[k];distance=min(t-lo,hi-t)
        if distance<.015*(hi-lo):continue
        for w,n in ((.022,8),(.085,5),(.21,2)):
            r=min(w*(hi-lo),.94*distance)
            specs.append((k,t,r,p,n))
    L=limits['tube'][1]
    for a in (.18,.36,.53,.72,.84):
        w=min(.23,a*.9,(1-a)*.9)*L
        for p in (0.,np.pi/2,np.pi,3*np.pi/2):
            specs.append(('tube',a*L,w,p,2))
    return Basis(list(dict.fromkeys(specs)))


def select(world,groups,basis,c):
    entries=[]
    for blocks in groups:
        for k,t,p,g in blocks:
            Y=world.six(k,t,p);T=Y[:,1:3];n=SIGN[k]*np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
            V=T/np.sqrt(g)[:,:,None];met=V@V.swapaxes(1,2)
            strain=np.max(abs(np.linalg.eigvalsh(met)-1.),axis=1)
            G=T@T.swapaxes(1,2);li=np.linalg.inv(np.linalg.cholesky(G))
            II=np.einsum('nki,ni->nk',Y[:,[3,4,4,5]],n).reshape(-1,2,2)
            curve=np.max(abs(np.linalg.eigvalsh(li@II@li.swapaxes(1,2))),axis=1)
            sup=np.sum((Y[:,0]-c)*n,axis=1)
            idx=np.unique(np.r_[np.argsort(strain)[-18:],np.argsort(curve)[-18:],
                np.argsort(sup)[:14],np.linspace(0,len(t)-1,min(8,len(t)),dtype=int)])
            entries.append((k,t[idx],p[idx],g[idx],Y[idx]))
    records=[coefficients(y,basis.at(k,t,p),c,SIGN[k]) for k,t,p,g,y in entries]
    rec={k:np.concatenate([r[k] for r in records]) for k in records[0]}
    g=np.concatenate([x[3] for x in entries]);return rec,g


def rotation(a,t):
    return np.stack((np.cos(a)*np.ones(t),np.sin(a)*np.ones(t)),axis=1)


def rows(rec,g,z,vectors,polar):
    T=rec['tangents'];D=rec['first_numerator'];C=rec['curvature_numerator'];n=len(T)
    B=T+np.einsum('nijk,k->nij',D,z);A=B/np.sqrt(g)[:,:,None]
    H=A@A.swapaxes(1,2);_,V=np.linalg.eigh(H)
    changed=np.einsum('nkq,q->nk',C,z)+rec['II']
    II=changed[:,[0,1,1,2]].reshape(-1,2,2)
    lo=T@B.swapaxes(1,2)+B@T.swapaxes(1,2)-T@T.swapaxes(1,2)
    eig,dirs=np.linalg.eigh(lo);safe=(dirs*(1/np.sqrt(np.maximum(eig,1e-8)))[:,None,:])@dirs.swapaxes(1,2)
    vals,dirs=np.linalg.eigh(safe@II@safe);physical=safe@dirs
    for j in (0,1):
        vectors.append((V[:,:,j],physical[:,:,j]))
    tangent=polar@A.swapaxes(1,2)
    _,low=np.linalg.eigh((tangent+tangent.swapaxes(1,2))/2)
    vectors.append((low[:,:,0],physical[:,:,0]))
    return A,lo


def geometric_rows(rec,c,H,hn,geom,world,basis):
    w=rec['position'];n=rec['n'];X=w+c;F=rec['scale'];zc=rec['z'];num=len(X);nc=F.shape[1]
    dx=-w[:,:,None]*F[:,None,:];dn=rec['h'][:,None,None]*zc
    allx=np.vstack((X,H));nn=np.vstack((n,hn));dd=np.concatenate((dx,np.zeros((len(H),3,nc))))
    dnn=np.concatenate((dn,np.zeros((len(H),3,nc))))
    inds=ConvexHull(allx).vertices;ds=squareform(pdist(allx[inds]));ij=np.unravel_index(ds.argmax(),ds.shape)
    i,j=inds[ij[0]],inds[ij[1]];unit=(allx[i]-allx[j])/ds[ij]
    dD=unit@(dd[i]-dd[j]);e=np.asarray(geom['held_axis']);rot=np.array([-1.,-1.,1.])
    opp=allx.copy();opp[:num]*=rot;dopp=dd.copy();dopp[:num]*=rot[:,None]
    ia=int(np.argmax(allx@e));ib=int(np.argmax(opp@e));dheld=e@(dd[ia]-dopp[ib])
    D=geom['D0'];tau=.1*D;out=[(.3*dD-dheld,geom['held']-.3*D,1.0),(.2*dD,2.26-.2*D,1.0)]
    # The first C held-out cloud actually attained its inward-ball defect on
    # upper rows 9/20 and 7/20, both at azimuth zero (indices 3843 and 3721).
    y=np.array([9/20,7/20]);p=np.zeros(2);src=world.six('upper',y,p)
    r=coefficients(src,basis.at('upper',y,p),c,-1.)
    vel=-r['position'][:,:,None]*r['scale'][:,None,:]
    dnormal=r['h'][:,None,None]*r['z']
    chord=src[0,0]-tau*r['n'][0]-src[1,0]
    dchord=vel[0]-vel[1]-tau*dnormal[0]-.1*r['n'][0,:,None]*dD
    defect=tau*tau-chord@chord
    out.append((.2*tau*dD-2*chord@dchord,max(-defect,-.5*defect),.004))
    def projection(pt,d):
        R=np.linalg.norm(pt[:,:2],axis=1)
        u=pt[:,:2]/np.maximum(R,1e-12)[:,None]
        return np.c_[R,pt[:,2]],np.stack((np.einsum('ni,nia->na',u,d[:,:2]),d[:,2]),axis=1),R
    for sign in (-1,1):
        centers=allx+sign*tau*nn;dc=dd+sign*(tau*dnn+.1*nn[:,:,None]*dD[None,None,:])
        for a,b,mixed in ((np.arange(num),np.arange(num),False),(np.arange(num),np.arange(num,len(allx)),True),
                          (np.arange(num,len(allx)),np.arange(num),True)):
            ca,tx=centers[a],allx[b];da,db=dc[a],dd[b]
            if mixed:
                ca,da,r0=projection(ca,da);tx,db,r1=projection(tx,db)
                distance,neighbor=cKDTree(tx).query(ca)
                ok=(r0>1e-9)&(r1[neighbor]>1e-9)
            else:
                distance,near=cKDTree(tx).query(ca,k=3)
                avoid=(a[:,None]==b[near])
                which=np.argmin(np.where(avoid,np.inf,distance),axis=1)
                neighbor=near[np.arange(len(ca)),which];distance=distance[np.arange(len(ca)),which]
                ok=np.linalg.norm(allx[a]-allx[b[neighbor]],axis=1)>1e-8
            scores=tau*tau-distance**2;valid=np.flatnonzero(ok);chosen=valid[np.argsort(scores[valid])[-12:]]
            for k in chosen:
                j=neighbor[k];diff=ca[k]-tx[j]
                row=.2*tau*dD-2*diff@(da[k]-db[j]);val=scores[k]
                out.append((row,max(-val,-.20*val),.07))
    return out


@measured('actual_C_inverse_radial_cuts_for_curvature_support_and_fixed_three_Gram')
def fit(world,groups,basis,c,eta0,ratio,D0,H,hn,geom):
    rec,g=select(world,groups,basis,c);T=rec['tangents'];dh=rec['scale'];dA=rec['normal_coefficient']
    N=rec['n'];h=rec['h'];grad=rec['z'];dB=rec['first_numerator'];n,nc=dh.shape
    geomcuts=geometric_rows(rec,c,H,hn,geom,world,basis)
    base=T/np.sqrt(g)[:,:,None]
    left,_,right=np.linalg.svd(base,full_matrices=False);R=left@right
    offers=[];reports=[]
    # Each LP tries a finite sufficient (metric,curvature,support) budget. A positive slack
    # gives a proposal only. Final acceptance uses all true physical rows and all-angle pairs.
    for width,er,kr in ((.025,1.,.96),(.045,.96,.94),(.075,.92,.91),(.12,.90,.89)):
        eta=er*eta0;K=kr*ratio/(.1*D0);vmin=1-width;bmax=1+width
        factor=K*vmin/bmax**3
        q=np.zeros(nc);dirs=[]
        for a in (0.,np.pi/4,np.pi/2,3*np.pi/4):
            v=rotation(a,n);dirs.append((v,v/np.sqrt(g)))
        anchor=np.zeros((n,3));anchor[:,0]=1.
        cone_vectors=[(np.ones(n),anchor*0.)];status=None
        for cut in range(5):
            YY,lo=rows(rec,g,q,dirs,R);Z=np.einsum('nia,a->ni',grad,q)
            f0=1+dA@q;v3=h[:,None]*Z
            norm=np.hypot(f0,np.linalg.norm(v3,axis=1));cone_vectors.append((f0/norm,v3/norm[:,None]))
            mat=[];rhs=[]
            def add(a,b,tol):
                a=np.asarray(a).reshape(-1,nc);b=np.broadcast_to(b,(len(a),))
                mat.append(np.c_[a,np.full(len(a),-tol)]);rhs.append(b)
            add(-dA,width,0.)
            for grow,grhs,slack in geomcuts:add(grow[None,:],grhs,slack)
            # h<=0 gives no positive star certificate at this center. These labels still get
            # metric, curvature and exact normal-ball tests. The reported center retains all of them.
            ok=h>0
            if np.any(ok):
                Rstar=.1*D0
                # For initially undershooting labels request no more than the actual old support.
                target=np.minimum(Rstar,h);bound=np.divide(h,target,out=np.ones_like(h),where=ok)
                for v,v3 in cone_vectors:
                    row=v[:,None]*dA+h[:,None]*np.einsum('ni,nia->na',v3,grad)
                    add(row[ok],(bound-v)[ok],.1)
            for v,phys in dirs:
                orig=np.einsum('ni,nij->nj',v,base);pol=np.einsum('ni,nij->nj',v,R)
                dv=np.einsum('ni,nijk->njk',v/np.sqrt(g),dB)
                vb=np.einsum('ni,nij->nj',v,YY);vn=np.linalg.norm(vb,axis=1);l=vb/np.maximum(1e-14,vn)[:,None]
                up=np.sqrt(1+eta);add(np.einsum('ni,nia->na',l,dv)-2*up*dh,up-np.sum(l*orig,axis=1),1.)
                if eta<1.:
                    low=np.sqrt(1-eta)
                    add(2*low*dh-np.einsum('ni,nia->na',pol,dv),np.sum(pol*orig,axis=1)-low*(1+width**2),1.)
                # Normalize the physical direction in the original first form. This makes
                # the common slack have curvature units for all material coordinate scales.
                den=np.linalg.norm(np.einsum('ni,nij->nj',phys,T),axis=1)
                w=phys/np.maximum(den,1e-14)[:,None]
                G,dG,I,dI=reduced_rows(rec,w)
                for s in (-1,1):add(s*dI-factor*dG,factor*G-s*I,.55)
            aa=vstack([csr_matrix(m) for m in mat],format='csr');bb=np.concatenate(rhs)
            # Bound sum |q_i| by width using positive and negative coefficient parts.
            M=hstack((aa[:,:-1],-aa[:,:-1],aa[:,-1:]),format='csr')
            M=vstack((M,csr_matrix(np.r_[np.ones(2*nc),0.][None,:])),format='csr')
            obj=np.r_[np.full(2*nc,3e-5),1.]
            lp=linprog(obj,A_ub=M,b_ub=np.r_[bb,width],bounds=(0,None),method='highs')
            if not lp.success:status=lp.message;break
            nxt=lp.x[:nc]-lp.x[nc:2*nc]
            status=dict(cut=cut,slack=lp.x[-1],l1=np.sum(abs(nxt)))
            if np.max(abs(nxt-q))<2e-6:q=nxt;break
            q=nxt
        reports.append(dict(width=width,eta=eta,K=K,selected_labels=n,columns=nc,report=status))
        if np.max(abs(q))>1e-7:offers.append((q,reports[-1]))
    return offers,reports
