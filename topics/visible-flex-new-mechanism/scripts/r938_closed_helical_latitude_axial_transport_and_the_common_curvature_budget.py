"""Actual reference-connection bounds along labelled circles of the complete helical Cartesian field."""
import numpy as np
from scipy.sparse.linalg import lsmr
from r938_true_helical_side_secants_through_both_possible_caps import setup as secant_setup, positions, brief, cuts as secant_cuts
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import parameter

def differentiate_twice(a,b,inv,forms):
    second=np.einsum('ni,nkij,nj->nk',a,forms,b)
    accel=-np.einsum('nij,nj->ni',inv,second)
    w=np.zeros((len(a),6));w[:,1:3]=accel
    w[:,3]=a[:,0]*b[:,0];w[:,4]=a[:,0]*b[:,1]+a[:,1]*b[:,0];w[:,5]=a[:,1]*b[:,1]
    return w

def apply(w,y):return np.einsum('nh,nhd->nd',w,y,optimize=True)

def build(mesh,tau,relative_reference_error):
    side=mesh.side;M=mesh.material[side];Y=mesh.f[side];u=M[:,:,0];p=M[:,:,1]+1j*M[:,:,2]
    if np.any(abs(p[:,0])==0):raise ValueError('polar axis in the actual side set')
    dap=(p[:,1:3]/p[:,0,None]).imag
    d2p=(p[:,[3,4,4,5]].reshape(-1,2,2)/p[:,0,None,None]-
         (p[:,1:3,None]*p[:,None,1:3])/p[:,0,None,None]**2).imag
    A=np.stack((u[:,1:3],dap),axis=1);inv=np.linalg.inv(A)
    form=np.stack((u[:,[3,4,4,5]].reshape(-1,2,2),d2p),axis=1)
    s=inv[:,:,0];w=inv[:,:,1];ss=np.zeros((len(s),6));aa=ss.copy()
    ss[:,1:3]=s;aa[:,1:3]=w
    st=differentiate_twice(s,w,inv,form);tt=differentiate_twice(w,w,inv,form)
    Xs=apply(ss,Y);Xd=apply(aa,Y);Xst=apply(st,Y);Xdd=apply(tt,Y)
    length=np.linalg.norm(Xd,axis=1)
    if np.any(length<=0):raise ValueError('singular reference circular speed')
    tang=Xd/length[:,None];dl=np.einsum('ni,ni->n',Xdd,tang)
    h=np.einsum('ni,ni->n',Xs,tang)
    axial=Xs-h[:,None]*tang;H=np.linalg.norm(axial,axis=1)
    if np.any(H<=0):raise ValueError('singular reference axial material tangent')
    z=axial/H[:,None]
    T=aa/length[:,None];Z=(ss-h[:,None]*T)/H[:,None]
    dT=(tt-dl[:,None]*T)/length[:,None]
    dh=np.einsum('ni,ni->n',Xst,tang)+np.einsum('ni,ni->n',Xs,apply(dT,Y))
    dH=np.einsum('ni,ni->n',Xst-dh[:,None]*tang-h[:,None]*apply(dT,Y),z)
    dZ=(st-dh[:,None]*T-h[:,None]*dT-dH[:,None]*Z)/H[:,None]
    spin=np.einsum('ni,ni->n',apply(dT,Y),z)
    C1=tau*(dT-spin[:,None]*Z)/length[:,None]
    C2=tau*(dZ+spin[:,None]*T)/length[:,None]
    rings=[]
    for ids in mesh.ringrows:
        # Reference arclength quadrature at the actual equally spaced material angles.
        weights=length[ids]/length[ids].sum();R=float(length[ids].mean())
        beta=R*spin[ids]/length[ids]
        budget=(R/tau)**2-1+2*np.dot(weights,beta*beta)
        limit=np.sqrt(max(0.,1.-budget))
        rings.append((ids,weights,R,float(budget),float(limit)))
    def project(field):
        c=np.stack((apply(C1,field),apply(C2,field)),axis=1)
        zz=apply(Z,field)
        means=np.stack([w@zz[i] for i,w,r,d,l in rings])
        return c,means
    c0,z0=project(Y);c1,z1=project(mesh.rotated[side])
    cb,zb=project(mesh.b[side,:,:-6])
    return dict(ids=side,secants=secant_setup(mesh,tau,relative_reference_error),c0=c0,dc=c1-c0,z0=z0,dz=z1-z0,cb=cb,zb=zb,rings=rings,
        length=length,omega=spin,reference=np.array([np.max(abs(np.linalg.norm(tang,axis=1)-1)),
        np.max(abs(np.linalg.norm(z,axis=1)-1)),np.max(abs(np.einsum('ni,ni->n',tang,z)))]))

def evaluated(bundle,t,q):
    if np.any(q[-6:]):raise ValueError('angular slots should vanish on the Cartesian path')
    w=parameter(float(t))
    return bundle['c0']+w*bundle['dc']+bundle['cb']@q[:-6],bundle['z0']+w*bundle['dz']+bundle['zb']@q[:-6]

def minimum_vector(a,b):
    d=b-a;sq=d@d
    t=float(np.clip(-(a@d)/sq,0.,1.)) if sq else 0.
    v=a+t*d;nv=np.linalg.norm(v)
    if nv>1.e-10:return t,float(nv),v/nv
    v=a if np.linalg.norm(a)>=np.linalg.norm(b) else b
    norm=np.linalg.norm(v)
    return t,float(nv),v/norm if norm>1.e-10 else np.array([1.,0.,0.])

def observed(mesh,q,nodes,bundle):
    values=[evaluated(bundle,t,c) for t,c in zip(nodes,q,strict=True)]
    pack=bundle['secants'];ends=[positions(pack,t,c) for t,c in zip(nodes,q,strict=True)]
    out=[]
    for j in range(len(nodes)-1):
        a,b=values[j:j+2];norms=np.stack([np.linalg.norm(p[0],axis=(1,2)) for p in (a,b)])
        k,i=np.unravel_index(np.argmax(norms),norms.shape)
        limits=[]
        for ring,(ids,w,r,budget,limit) in enumerate(bundle['rings']):
            t,n,d=minimum_vector(a[1][ring],b[1][ring])
            limits.append(dict(ring=ring,label=mesh.label(bundle['ids'][ids[0]]),fraction=t,
                minimum_axial_mean_length=n,quadrature_mean_lower=limit,measured_reference_budget=budget,
                deficit=limit-n))
        out.append(dict(left=float(nodes[j]),right=float(nodes[j+1]),all_fraction_joint_norm_on_mesh=float(norms[k,i]),
            label=mesh.label(bundle['ids'][i]),at_right=bool(k),worst_circle=max(limits,key=lambda z:z['deficit']),
            whole_time_secant=brief(mesh,pack,ends[j],ends[j+1])))
    return out

def propose(meshes,q,nodes,node,bundles,trust,reg,sweep):
    active=np.arange(max(1,node-1),min(len(nodes),node+2));cells=range(max(0,active[0]-1),min(len(nodes)-1,active[-1]+1))
    cuts=[];gain=np.zeros(q.shape[1]-6)
    for mesh,bundle in zip(meshes,bundles,strict=True):
        b1=bundle['cb'][:,0];b2=bundle['cb'][:,1]
        cache={j:evaluated(bundle,nodes[j],q[j]) for j in range(cells.start,cells.stop+1)}
        pack=bundle['secants'];endpoints={j:positions(pack,nodes[j],q[j]) for j in cache}
        for j in cells:
            a,b=cache[j],cache[j+1]
            secants=secant_cuts(pack,endpoints[j],endpoints[j+1],j,active)
            cuts.extend(secants)
            for _,gradient,_,weight in secants:gain+=weight*np.linalg.norm(gradient,axis=1)
            for index,source in ((j,a),(j+1,b)):
                if index not in active:continue
                norms=np.linalg.norm(source[0],axis=(1,2))
                for i in np.argsort(-norms)[:16]:
                    C=source[0][i];length=norms[i]
                    if length<.82:continue
                    gradient=(b1[i,:,None]*C[0]+b2[i,:,None]*C[1])/length
                    cuts.append((index,-gradient,min(1.,max(0.,length-.95)),1.))
                    gain+=np.linalg.norm(gradient,axis=1)
            for k,(ids,w,r,budget,limit) in enumerate(bundle['rings']):
                t,n,axis=minimum_vector(a[1][k],b[1][k])
                if n>=limit+.05:continue
                gradient=bundle['zb'][k,:,None]*axis
                # Support the measured mean from the same side of a single plane at both endpoints.
                for index,source in ((j,a),(j+1,b)):
                    if index in active:
                        deficit=limit-float(source[1][k]@axis)
                        if deficit>-.01:
                            cuts.append((index,gradient,max(0.,deficit),3.5))
                            gain+=3.5*np.linalg.norm(gradient,axis=1)
    if not cuts:return None,dict(reason='no active point or circle on either actual mesh')
    columns=np.unique(np.r_[np.argsort(-gain)[:38],np.roll(np.arange(len(gain)),7*sweep)[:12]])
    X=[];y=[]
    for index,g,goal,weight in cuts:
        a=np.zeros((len(active),len(columns),3))
        a[index-active[0]]=g[columns]
        scale=weight/max(1.,trust*np.linalg.norm(a))
        X.append(a.ravel()*scale);y.append(goal*scale)
    mat=np.asarray(X);b=np.asarray(y)
    u=lsmr(mat,b,damp=reg,atol=2.e-7,btol=2.e-7,maxiter=80)[0].reshape(len(active),len(columns),3)
    u/=max(1.,np.linalg.norm(u,axis=2).max()/trust);delta=np.zeros_like(q)
    for index,v in zip(active,u,strict=True):delta[index,columns]=v
    return delta,dict(nodes=active.tolist(),finite_spatial_columns=columns.tolist(),physical_rows=len(cuts),
         full_reference_connection=True,common_plane_both_keyframes=True,
         comparison='quadrature on actual labelled circles; no transfer to unsampled spatial labels')

def cell_score(meshes,bundles,q,nodes,first,last):
    worst=0.;mean=0.;count=0;record=[]
    for mesh,bundle in zip(meshes,bundles,strict=True):
        rows=observed(mesh,q[first:last+1],nodes[first:last+1],bundle)
        for row in rows:
            joint=max(0.,row['all_fraction_joint_norm_on_mesh']-1.)
            reduced=max(0.,row['worst_circle']['deficit'])
            value=joint+1.4*reduced+1.6*max(0.,row['whole_time_secant']['relative_deficit'])
            mean+=value;count+=1
            if value>worst:worst=value;record=[row['left'],row['right'],row['label'],row['worst_circle'],row['whole_time_secant']]
    return .65*worst+.35*mean/max(1,count),record
