"""Full fixed-metric Cartesian model and both actual signed rolling-ball replays on the R937 closed shell."""
import numpy as np
from scipy.optimize import linprog
from r859_material_two_jets_with_variations import variable
from r925_two_routes_through_the_whole_nonrigid_bridge import anglegaps
from r932_common_closed_phase_flow_and_visible_stationary_caps import (
    wings,rotate,REFLECT,ordered_ball_min,diameter,boxdist)
from r926_stationary_nonaxisymmetric_cap_and_both_normal_partners import cartesian,disk_mesh
from r932_released_two_hard_ports_and_whole_geometry import labels,PORTS
from r937_two_open_hard_collars_and_exact_material_coordinates import (
    WIDTH,START,SPAN,T,END,TRIM,TOP,cuts,cutoff,meridian,seed,parameters,registered_fields,
    six_arrays,gate_six,product_six,column)

RT=np.sqrt(2.)


def space(nr,na,scales,modes):
    out=list(labels(nr,na))
    for region in ('bridge','return'):
        for scale in scales:
            for i in range(scale+1):
                for j in range(-modes,modes+1):
                    out.extend(('local',region,scale,i,j,k) for k in range(3))
    return out


def radial_grid(n,ind):
    edges=np.unique(np.r_[np.linspace(0.,T,n+2),np.linspace(T,END,n+2),
                          cuts(),T*.15,T*.8])
    mids=edges[:-1,None]+np.diff(edges)[:,None]*(
        np.array([.213274,.814383]) if ind else np.array([.5]))
    return np.unique(np.r_[edges,mids.ravel()])


def read(labs,q,d,t,p):
    t,p=np.broadcast_arrays(t,p);Y=np.empty(t.shape+(6,3));Z=np.empty_like(Y)
    for patch,use in (('bridge',t<T),('return',t>=T)):
        if np.any(use):Y[use],Z[use]=registered_fields(patch,t[use],p[use],labs,q,d)
    return Y,Z


def scalar_product(u,v):return np.einsum('...i,...i->...',u,v)


def metric(Y):
    u,v=Y[...,1,:],Y[...,2,:]
    return np.stack((scalar_product(u,u),scalar_product(u,v),scalar_product(v,v)),axis=-1)


def target(t,port):
    # All transforms are in the original registered t coordinate. The rule is permanently fixed.
    eq=2*np.pi*np.arange(8)/8
    Y,_=read(list(PORTS),port,np.zeros(3),t[:,None],eq[None,:])
    rows=metric(Y).mean(axis=1)
    which=t>=END-3*WIDTH*TRIM
    if np.any(which):
        g=variable(t[which],(1,0,0));rho,z,w=meridian(g)
        H=TOP+cutoff((w-WIDTH)/WIDTH)*(z-TOP)
        unbent=np.column_stack((rho.at(1,0,0)**2+H.at(1,0,0)**2,
                                 np.zeros_like(rho.value),rho.value**2))
        chi=cutoff((w-2*WIDTH)/WIDTH).value[:,None]
        rows[which]=unbent+chi*(rows[which]-unbent)
    low=(t<=START+SPAN*WIDTH)
    rows[low]=[1.,0.,.825**2]
    E,B,C=rows.T;c=B/C;m2=E-B*c
    if not np.isfinite(rows).all() or np.any(np.minimum(m2,C)<=0):raise ArithmeticError('degenerate fixed metric')
    return c,np.sqrt(m2),np.sqrt(C)


class Tables:
    def __init__(self,labs,n,count,ind,port):
        self.labs=labs;self.t=radial_grid(n,ind);self.n=max(4,n+3)
        self.p=anglegaps(count,ind)[:-1]
        self.port=port.copy();self.c,self.m,self.D=target(self.t,port)
        self.samples={}
        self.caps=[]
        for sign in (1,-1):
            xy,faces=disk_mesh(self.p,sign,max(12,len(self.p)))
            self.caps.append((cartesian(xy[:,0],xy[:,1],sign)['six'],faces))
    def operands(self,beta):
        if beta in self.samples:return self.samples[beta]
        tt,pp=np.meshgrid(self.t,self.p+beta,indexing='ij')
        Y,_=read(list(PORTS),self.port,np.zeros(3),tt,pp)
        Bs=[]
        for label in self.labs[3:]:
            z=np.zeros_like(Y)
            for patch,on in (('bridge',tt<T),('return',tt>=T)):
                if np.any(on):
                    z[on]=product_six(column(label,tt[on],pp[on],patch),gate_six(patch,tt[on],pp[on]))
            Bs.append(z)
        out=(Y,np.stack(Bs));self.samples[beta]=out;return out
    def pair(self,Y):
        return ((Y[...,1,:]-self.c[:,None,None]*Y[...,2,:])/self.m[:,None,None],
                Y[...,2,:]/self.D[:,None,None])
    def field(self,q,beta):
        if beta!=0.:
            t,p=np.meshgrid(self.t,self.p+beta,indexing='ij')
            return read(self.labs,q,np.zeros_like(q),t,p)[0]
        y,b=self.operands(beta)
        return y+np.tensordot(q[3:],b,axes=1)
    def model(self,q):
        Y=self.field(q,0.);u,v=self.pair(Y)
        cols=[];curves=[]
        for k in self.operands(0.)[1]:
            a,b=self.pair(k)
            cols.append(np.stack((2*scalar_product(u,a),RT*(scalar_product(a,v)+scalar_product(u,b)),
                                  2*scalar_product(v,b)),axis=-1).reshape(-1,3))
            curves.append((a,b))
        r=np.stack((scalar_product(u,u)-1.,RT*scalar_product(u,v),scalar_product(v,v)-1.),axis=-1)
        return r.reshape(-1,3),np.stack(cols,axis=2),curves
    def close(self,q,phases,save_mesh=None):
        rows=[];p=self.p
        for nb,bb in enumerate(phases):
            beta=float(bb);G,W=wings(p,self.n,beta,q[:3])
            Y=self.field(q,beta);u,v=self.pair(Y)
            residual=np.stack((scalar_product(u,u)-1.,RT*scalar_product(u,v),scalar_product(v,v)-1.),axis=-1)
            S=rotate(Y,beta);rings=np.concatenate([G[:,:,0,:],S[:,:,0,:],W[:,:,0,:]])
            base=np.concatenate([G.reshape(-1,6,3),S.reshape(-1,6,3),W.reshape(-1,6,3)])
            cloud=np.concatenate([base,self.caps[0][0],base[len(p):]*REFLECT,self.caps[1][0]])
            D=diameter(cloud[:,0]);pairs,k=ordered_ball_min(cloud, .03*D)
            eta,rms=errors(residual.reshape(-1,3))
            r=dict(phase=beta,eta=eta,rms=rms,D=D,ball=min(h['squared_clearance'] for h in pairs),
                   balls=pairs,tau_k=k)
            if nb==0:original=G[0,0,0].copy()
            if beta==np.pi:
                top=np.concatenate([rings,self.caps[0][0][:len(p),0][None]])
                cells=np.stack([top[:-1],top[1:],np.roll(top[:-1],-1,axis=1),np.roll(top[1:],-1,axis=1)],axis=-2)
                r['witness']=min(boxdist(original,cells),*[boxdist(original,z[f,0]) for z,f in self.caps])
            if save_mesh is not None:write_ply(save_mesh/('phase-%d.ply'%nb),rings,self.caps)
            rows.append(r)
        e=max(r['eta'] for r in rows);r=max(r['rms'] for r in rows);D=max(x['D'] for x in rows)
        b=min(x['ball'] for x in rows);k=max(x['tau_k'] for x in rows)
        W=next(x['witness'] for x in rows if 'witness' in x)
        if not np.isfinite([e,r,D,b,k,W]).all():raise ArithmeticError('nonfinite closed-shell observation')
        return dict(eta=e,rms=r,D=D,held=W,ball=b,k=k,phases=rows)


def errors(rows):
    x,y,z=rows.T
    return float(np.max(abs((x+z)/2)+np.hypot((x-z)/2,y/RT))),float(np.sqrt(np.mean((rows*rows).sum(axis=1))))


def rays(R,J):
    # Exact derivative of each of the two directional quadratic forms, including ties.
    x,y,z=R.T
    a=.5*np.arctan2(RT*y,x-z);c,s=np.cos(a),np.sin(a)
    U=np.stack((c*c,RT*c*s,s*s),axis=1);V=U[:,[2,1,0]].copy();V[:,1]*=-1
    return (np.r_[np.sum(U*R,axis=1),np.sum(V*R,axis=1)],
            np.vstack([np.einsum('ij,ijk->ik',U,J),np.einsum('ij,ijk->ik',V,J)]))


def direction(models,width):
    vr=[];jr=[];Js=[];rs=[]
    for R,J,C in models:
        val,j=rays(R,J)
        ids=np.argsort(-np.abs(val))[:min(1000,len(val))]
        vr.extend(val[ids]);jr.extend(j[ids])
        Js.append(J.reshape(-1,J.shape[-1]));rs.append(R.ravel())
    A=np.asarray(jr);b=np.asarray(vr);ones=np.ones((len(b),1))
    result=linprog(np.r_[np.zeros(A.shape[1]),1.],A_ub=np.r_[np.c_[A,-ones],np.c_[-A,-ones]],
                   b_ub=np.r_[-b,b],bounds=[(-width,width)]*A.shape[1]+[(0,None)],method='highs')
    matrix=np.vstack(Js);rhs=np.concatenate(rs)
    U,s,V=np.linalg.svd(matrix,full_matrices=False)
    ridge=max(s[0]*.002,1.e-14)
    ls=-V.T@((U.T@rhs)*s/(s*s+ridge*ridge))
    ls/=max(1.,np.max(abs(ls))/width)
    choices=[('full-ridge',ls)]
    if result.success:choices.insert(0,('principal-minimax',result.x[:-1]))
    return choices,s


def write_ply(path,rings,caps):
    m=rings.shape[1];xyz=list(rings.reshape(-1,3));top=np.arange(len(xyz)).reshape(-1,m);low=[top[0]]
    for r in rings[1:]:
        k=len(xyz);low.append(np.arange(k,k+m));xyz.extend(r*np.array([1.,1.,-1.]))
    faces=[]
    for s,rr,(cap,fc) in zip((1,-1),(list(top),low),caps,strict=True):
        k=len(xyz);xyz.extend(cap[:,0]);rr.append(k+np.arange(m))
        for a,b in zip(rr[:-1],rr[1:],strict=True):
            for j in range(m):
                n=(j+1)%m;f=(a[j],a[n],b[j]);g=(a[n],b[n],b[j])
                faces.extend((f,g) if s==1 else (f[::-1],g[::-1]))
        faces.extend(k+fc)
    with path.open('w') as h:
        h.write(f'ply\nformat ascii 1.0\nelement vertex {len(xyz)}\nproperty double x\nproperty double y\nproperty double z\nelement face {len(faces)}\nproperty list uchar int vertex_indices\nend_header\n')
        for p in xyz:h.write(' '.join(map(str,p))+'\n')
        for f in faces:h.write('3 '+' '.join(str(int(v)) for v in f)+'\n')
    if path.stat().st_size>5_000_000:raise ValueError('choose a coarser output mesh')
