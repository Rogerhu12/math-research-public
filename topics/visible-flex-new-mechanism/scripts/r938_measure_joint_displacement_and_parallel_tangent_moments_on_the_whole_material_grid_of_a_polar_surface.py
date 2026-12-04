"""Transport measured tangents along oblique material paths and compare triples of actual points."""
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.spatial import cKDTree
import r938_control_the_entire_covariant_hessian_of_one_cartesian_material_map_while_varying_all_three_true_position_fields as cov


class Position(cov.Position):
    """All three physical components move only above the physical height of the retained shoulder."""
    def move(self, Y, q, u, coef, columns=False):
        lo, hi = .5005, .516
        t = np.clip((Y[0,:,2] - lo)/(hi-lo), 0., 1.)
        v = t**3*(10+t*(-15+6*t))
        vp = 30*t**2*(1-t)**2/(hi-lo)
        vpp = 60*t*(1-t)*(1-2*t)/(hi-lo)**2
        z = Y[:,:,2]
        gate = (v, vp*z[1], vp*z[2], vp*z[3]+vpp*z[1]**2,
                vp*z[4]+vpp*z[1]*z[2], vp*z[5]+vpp*z[2]**2)
        bases = self.bases(q,u)
        pieces = np.split(coef,3)
        Z = Y.copy()
        if columns:
            D = np.zeros((*Y.shape,self.size))
        for j,b in enumerate(bases):
            g = np.stack((v[:,None]*b[0],
                          v[:,None]*b[1]+gate[1][:,None]*b[0],
                          v[:,None]*b[2]+gate[2][:,None]*b[0],
                          v[:,None]*b[3]+2*gate[1][:,None]*b[1]+gate[3][:,None]*b[0],
                          v[:,None]*b[4]+gate[1][:,None]*b[2]+gate[2][:,None]*b[1]+gate[4][:,None]*b[0],
                          v[:,None]*b[5]+2*gate[2][:,None]*b[2]+gate[5][:,None]*b[0]))
            Z[:,:,j] += g@pieces[j]
            if columns:
                n = len(pieces[j])
                D[:,:,j,j*n:(j+1)*n] = g
        return (Z,D) if columns else Z


def rotated(angle):
    c,s = np.cos(angle),np.sin(angle)
    return np.stack((c,-s,s,c),axis=-1).reshape(*angle.shape,2,2)


def integrate(f,t):
    return cumulative_simpson(f,x=t,axis=1,initial=0.)


def path_data(metric, q, a, edges, count):
    t = np.linspace(0.,1.,count)
    output = []
    for start in range(0,len(edges),96):
        i,j = edges[start:start+96].T
        dq = (q[j]-q[i])[:,None]
        da = ((a[j]-a[i]+np.pi)%(2*np.pi)-np.pi)[:,None]
        qpath = q[i,None]+dq*t
        p,l,pl,_ = [w.reshape(qpath.shape) for w in metric.first(qpath.ravel())]
        speed = np.hypot(l*dq,p*da)
        ang = integrate((p*pl/l)*da,t)
        velocity = (rotated(ang)@np.stack((l*dq,p*da),axis=-1)[...,None])[...,0]
        primitive = integrate(velocity,t)
        U = primitive[:,-1,None,:]-primitive
        length = integrate(speed,t)[:,-1]
        m = integrate(U*speed[:,:,None],t)[:,-1]/length[:,None]
        var = integrate(np.sum((U-m[:,None])**2,axis=-1)*speed,t)[:,-1]/length
        radial = abs(integrate(l*dq,t)[:,-1])
        output.append((length,rotated(-ang[:,-1]),primitive[:,-1],m,
                       np.sqrt(np.maximum(var,1e-20)),radial))
    return [np.concatenate(v) for v in zip(*output)]


class Net:
    def __init__(self, st, metric, r, angles, quadrature):
        q,a = st[1][0],st[2][0]%(2*np.pi)
        u = np.arange(angles)*2*np.pi/angles
        stations = np.array([0,.042,.077,.097,.110,.118,.125,.132,.142,.161,.196,.25,.31,.38,.46,
                             .55,.64,.72,.80,.862,.906,.930,.942,.950,.958,.967,.979,1.])
        q0 = np.repeat(stations,angles)
        u0 = np.tile(u,len(stations))
        tree = cKDTree(np.stack((5*np.tile(q,3), np.r_[a-2*np.pi,a,a+2*np.pi]),axis=1))
        ids = tree.query(np.stack((5*q0,u0),axis=1))[1]%len(q)
        self.ids,slots = np.unique(ids,return_inverse=True)
        ids = slots.reshape(len(stations),angles)
        edges,triples = [],[]
        for i in range(len(stations)):
            for j in range(angles):
                for di,dj in ((0,1),(0,3),(1,0),(2,-1),(3,1),(4,-2),(6,0),(9,2),(13,-3)):
                    if i+di<len(stations):
                        edges.append((ids[i,j],ids[i+di,(j+dj)%angles]))
                for d in (1,3,5,8):
                    if i>=d and i+d<len(stations):
                        for k in (-1,0,1):
                            triples.append((ids[i-d,(j-k)%angles],ids[i,j],ids[i+d,(j+k)%angles]))
        self.edges=np.unique([p for p in edges if p[0]!=p[1]],axis=0)
        tri=np.unique([p for p in triples if len(set(p))==3],axis=0)
        self.triples=tri
        self.q=q[self.ids];self.a=a[self.ids];self.r=r
        self.p,self.l=metric.first(self.q)[:2]
        all_edges=np.vstack([self.edges,tri[:,[0,1]],tri[:,[1,2]],tri[:,[0,2]]])
        single,back=np.unique(all_edges,axis=0,return_inverse=True)
        lengths,O,w,m,sd,radial=path_data(metric,self.q,self.a,single,quadrature)
        ie=back[:len(self.edges)]
        self.length,self.O,self.w,self.m,self.sd=[v[ie] for v in (lengths,O,w,m,sd)]
        ab,bc,ac=back[len(ie):].reshape(3,-1)
        lab,lbc=lengths[ab],lengths[bc]
        self.weight=lbc/(lab+lbc)
        chord=2*r*np.sin(np.minimum(np.sqrt(1-1e-6)*radial[ac]/(2*r),np.pi/2))
        bound=(1+1e-6)*(self.weight*lab**2+(1-self.weight)*lbc**2)-self.weight*(1-self.weight)*chord**2
        self.bad_lower=float(np.min(bound))
        self.limit=np.sqrt(np.maximum(bound,0.))
        self.q_error=float(np.max(abs(self.sd[abs(self.w[:,1])<1e-12]-
                                       self.length[abs(self.w[:,1])<1e-12]/np.sqrt(12)),initial=0))
        self.work=st[0][:,self.ids]
        self.quadrature=quadrature

    def frame(self,Y,ix):
        return np.stack((Y[1]/self.l[ix,None],Y[2]/self.p[ix,None]),axis=-1)

    def metrics(self,Y):
        n=len(self.q);F=self.frame(Y,np.arange(n))
        i,j=self.edges.T
        delta=F[j]@self.O-F[i]
        residual=(Y[0,j]-Y[0,i]-(F[i]@self.w[:,:,None])[...,0]-(delta@self.m[:,:,None])[...,0])/self.sd[:,None]
        mag=np.sqrt(np.sum(delta**2,axis=(1,2))+np.sum(residual**2,axis=1))
        first=self.r*mag/self.length-1
        a,b,c=self.triples.T; p=self.weight
        R=Y[0,b]-p[:,None]*Y[0,a]-(1-p)[:,None]*Y[0,c]
        second=(np.linalg.norm(R,axis=1)-self.limit)/self.r
        return first,second,delta,residual,R,mag

    def read(self,pos,c):
        Y=pos.move(self.work,self.q,self.a,c);fr,tr,*_=self.metrics(Y)
        i,j=int(fr.argmax()),int(tr.argmax())
        def pts(ids):return np.stack((self.q[ids],self.a[ids]),axis=-1).tolist()
        return dict(frame_excess=float(fr[i]),triple_excess=float(tr[j]),frame_site=pts(self.edges[i]),
                    triple_site=pts(self.triples[j]),links=len(fr),triples=len(tr),quadrature=self.quadrature,
                    minimum_squared_triple_bound=self.bad_lower,radial_sigma_error=self.q_error)

    def rows(self,pos,c,nkeep):
        Y=pos.move(self.work,self.q,self.a,c)
        fr,tr,delta,res,R,mag=self.metrics(Y)
        def pick(value,sites):
            chosen=[]
            used={}
            for k in np.argsort(value)[::-1]:
                key=tuple(np.floor(self.q[sites[k]]*12).astype(int))
                if used.get(key,0)>=4:continue
                chosen.append(k);used[key]=used.get(key,0)+1
                if len(chosen)==nkeep:break
            return np.asarray(chosen,int)
        h=pick(fr,self.edges);g=pick(tr,self.triples)
        groups=[]
        for kind,ids,ix in ((0,self.edges,h),(1,self.triples,g)):
            use,idx=np.unique(ids[ix],return_inverse=True)
            idx=idx.reshape(ids[ix].shape)
            _,D=pos.move(self.work[:,use],self.q[use],self.a[use],c,True)
            if kind==0:
                i,j=idx.T
                df=np.stack((D[1]/self.l[use,None,None],D[2]/self.p[use,None,None]),axis=2)
                dg=np.einsum('ncip,nij->ncjp',df[j],self.O[ix])-df[i]
                dd=(D[0,j]-D[0,i]-np.einsum('ncip,ni->ncp',df[i],self.w[ix])
                    -np.einsum('ncip,ni->ncp',dg,self.m[ix]))/self.sd[ix,None,None]
                slope=(np.einsum('nci,ncip->np',delta[ix],dg)+np.einsum('nc,ncp->np',res[ix],dd)
                       )*(self.r/np.maximum(mag[ix]*self.length[ix],1e-15))[:,None]
                groups.append((6,fr[ix],slope))
            else:
                a,b,k=idx.T;p=self.weight[ix,None,None]
                dd=D[0,b]-p*D[0,a]-(1-p)*D[0,k]
                slope=np.einsum('nc,ncp->np',R[ix],dd)/(self.r*np.maximum(np.linalg.norm(R[ix],axis=1),1e-15))[:,None]
                groups.append((7,tr[ix],slope))
        return groups
