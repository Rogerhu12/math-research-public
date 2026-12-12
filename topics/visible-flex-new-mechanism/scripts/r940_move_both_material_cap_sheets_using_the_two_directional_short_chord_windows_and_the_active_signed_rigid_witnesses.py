"""Length-comparison and two rigid-component loads on the actual centrally paired caps."""
import numpy as np


def specimens(ref, z, r, nu, shared):
    rr=np.unique([np.abs(r-p).argmin() for p in np.linspace(.057,1.05,15)])
    aa=np.rint(np.arange(20)*nu/20).astype(int)%nu
    index=(rr[:,None]*nu+aa[None,:]).ravel()
    x,y=shared.marks(ref[0,index],z[0,index])
    # The second set of 32 equatorial rays uses a conservative radius only
    # for a rotation residual. Only the first 32 rim sites are literal here.
    if len(x)!=len(index)+64:raise ArithmeticError('unexpected Hu hard mark schema')
    x=x[:-32];y=y[:-32]
    if len(x)<len(index) or np.max(abs(x[:len(index)]-ref[0,index]))>1e-13:
        raise ArithmeticError("the true material label order changed before the chord test")
    indices=np.r_[index,np.full(len(x)-len(index),-1,dtype=int)]
    return np.r_[x,-x],np.r_[y,-y],np.tile(indices,2),np.repeat([1.,-1.],len(x))


def edge_data(ref,z,r,nu,tube,shared,count=20):
    x,y,idx,pattern=specimens(ref,z,r,nu,shared)
    i,j=np.triu_indices(len(x),1)
    d0=np.linalg.norm(x[j]-x[i],axis=1)
    vec=y[j]-y[i]
    dt=np.linalg.norm(vec,axis=1)
    active=(dt>1e-10)&(d0>1e-10)&((idx[i]>=0)|(idx[j]>=0))
    factor=np.sqrt((1.+1e-6)/(1.-1e-6))
    lo=2*tube*np.sin(np.minimum(np.pi/2,d0/(2*tube*factor)))
    hi=np.full(len(dt),np.inf)
    short=d0<2*tube
    hi[short]=2*tube*factor*np.arcsin(d0[short]/(2*tube))
    keep=[];summary=[]
    for sign,error in ((-1.,lo-dt),(1.,dt-hi)):
        valid=np.flatnonzero(active&np.isfinite(error))
        if not len(valid):summary.append(0.);continue
        rank=valid[np.argsort(error[valid])[-count:][::-1]]
        summary.append(float(error[rank[0]]))
        keep.extend((int(idx[i[k]]),int(idx[j[k]]),float(pattern[i[k]]),float(pattern[j[k]]),
                     vec[k]/dt[k],float(sign),float(error[k]),float(hi[k])) for k in rank)
    return summary,keep


def signed_loads(ref,z,shared):
    x,y=shared.marks(ref[0],z[0]);out=[]
    for sign in (1.,-1.):
        raw=shared.make_weights(x,y,int(sign),96)
        ids=np.flatnonzero(raw>0.);w=raw[ids]/sum(raw[ids])
        q=x[ids];v=y[ids]
        # The labels are paired with their antipodes. Positions are therefore
        # centered without fitting a separate translation.
        out.append((sign,ids,w,q,v,shared.signed_rms(x,y,int(sign),raw)))
    return out


def rigid_cut(row, direction, step):
    sign,ids,w,x,y,_=row
    S=np.zeros((len(ids),len(direction),3));good=ids<direction.shape[2]
    S[good]=direction[:,0,ids[good]].transpose(1,0,2)
    dy=np.einsum('ijk,j->ik',S,step)
    u,_,vt=np.linalg.svd(((y+dy)*w[:,None]).T@x)
    rot=(u*np.array([1.,1.,sign*np.linalg.det(u@vt)]))@vt
    res=y-x@rot.T
    f0=w@(res*res).sum(axis=1)
    g=2*np.einsum('i,ik,ijk->j',w,res,S)
    return f0,g,rot


def signed_step_gate(row,D,shared):
    sign,ids,w,x,y,_=row
    step=.003*np.cos(1.736*np.arange(len(D)))
    f,g,_=rigid_cut(row,D,step)
    dy=np.zeros_like(y);good=ids<D.shape[2]
    dy[good]=np.einsum('j,jik->ik',step,D[:,0,ids[good]])
    literal=shared.signed_rms(x,y+dy,int(sign),w)**2
    predicted=f+g@step+w@np.sum(dy*dy,axis=1)
    error=abs(literal-predicted)
    if error>1e-8*max(1.,abs(literal)):raise ArithmeticError(('two-signed finite physical load',sign,error))
    return float(error)


def adaptive_fields(ref,z,r,nu,tube,avg):
    _,pairs=edge_data(ref,z,r,nu,tube,avg.shared,count=28)
    offered=[]
    for i,j,si,sj,e,sign,debt,_ in pairs:
        if i>=0:offered.append((debt,i,sign*si*e))
        if j>=0:offered.append((debt,j,-sign*sj*e))
    for row in signed_loads(ref,z,avg.shared):
        sign,ids,w,x,y,_=row
        u,_,vt=np.linalg.svd((y*w[:,None]).T@x)
        rot=(u*np.array([1.,1.,sign*np.linalg.det(u@vt)]))@vt
        res=y-x@rot.T
        for i in np.argsort(-w*np.linalg.norm(res,axis=1))[:12]:
            if ids[i]<z.shape[1]:offered.append((.03+w[i]*np.linalg.norm(res[i]),ids[i],res[i]))
    pts=avg.repair.cartesian(r,nu)[0];chosen=[]
    for _,j,d in sorted(offered,key=lambda v:-v[0]):
        c=pts[j];rc=np.linalg.norm(c);width=min(.26,.94*min(rc-.014,1.047-rc))
        if width<.045 or np.linalg.norm(d)<1e-10:continue
        v=d/np.linalg.norm(d)
        if any(np.linalg.norm(c-np.asarray(k[0]))<.4*min(width,k[1]) and abs(v@k[2])>.78 for k in chosen):continue
        chosen.append((c.tolist(),float(width),v.tolist()))
        if len(chosen)==12:break
    return chosen


def fields(r,nu,defs,avg):
    cart=avg.repair.cartesian(r,nu)
    v=np.zeros((len(defs),6,len(r)*nu,3))
    for i,(center,width,axis) in enumerate(defs):
        ix,der=avg.repair.quadratic(cart,np.asarray(center),np.eye(2)/width**2)
        v[i][:,ix]=der[:,:,None]*np.asarray(axis)
    return v


def physical_edge_rows(ref,z,r,nu,D,tube,shared):
    score,edges=edge_data(ref,z,r,nu,tube,shared)
    rows=[];bias=[]
    for i,j,si,sj,e,sign,debt,_ in edges:
        change=np.zeros((len(D),3))
        if i>=0:change-=si*D[:,0,i]
        if j>=0:change+=sj*D[:,0,j]
        rows.append(sign*(change@e));bias.append(debt)
    return np.asarray(rows),np.asarray(bias),score
