"""Separate finite moving-tangent and covariant-curvature inequalities on measured material sites."""
import numpy as np
from scipy import sparse
from scipy.optimize import linprog

import r938_continue_the_returned_spatial_sphere_with_one_integrable_material_clock_and_two_free_end_windows as parent

cart=parent.cart


def smat(M):
    return (M+M.swapaxes(-1,-2))/2


def gram(A,B):
    return A.swapaxes(-1,-2)@B


def cong(W,A):
    return W@A@W.swapaxes(-1,-2)


def qq(A,B):
    x,y,z=A[...,0,0],2*A[...,0,1],A[...,1,1]
    a,b,c=B[...,0,0],2*B[...,0,1],B[...,1,1]
    return np.stack((x*a,x*b+y*a,x*c+y*b+z*a,y*c+z*b,z*c),axis=-1)


def unit(x):
    return x/np.maximum(np.linalg.norm(x,axis=-1,keepdims=True),1.e-100)


def minray(p):
    """Stationary values on the projective circle, including its vertical ray."""
    a,b,c,d,e=p
    coef=np.trim_zeros([-d,4*e-2*c,3*(d-b),2*c-4*a,b],'f')
    roots=np.roots(coef) if len(coef)>1 else []
    vs=[[1.,0.],[0.,1.]]
    vs.extend(([1.,r.real] for r in roots if abs(r.imag)<2.e-7*(1+abs(r.real))))
    z=unit(np.asarray(vs));x,y=z.T
    f=a*x**4+b*x**3*y+c*x*x*y*y+d*x*y**3+e*y**4
    j=np.argmin(f)
    return float(f[j]),z[j]


class Rays:
    """Screen all sites with a uniform second-derivative error allowance, then refine selected rays."""
    def __init__(self,n,keep):
        th=np.arange(n)*np.pi/n;x=np.cos(th);y=np.sin(th)
        self.powers=np.stack((x**4,x**3*y,x*x*y*y,x*y**3,y**4))
        self.remainder=2*(np.pi/n)**2
        self.keep=keep
        self.worst={};self.pool={}

    def offer(self,name,P,S,whiten,i,j=None):
        vals=P@self.powers
        sampled=vals.min(axis=1)
        # For a unit circle monomial of total degree 4, |d²/dtheta²| <= 16.
        low=sampled-self.remainder*np.sum(abs(P),axis=1)
        ev,V=np.linalg.eigh(S);s=ev[:,0]
        rec=self.worst.setdefault(name,[np.inf,np.inf,np.inf,0])
        rec[0]=min(rec[0],float(low.min()));rec[1]=min(rec[1],float(sampled.min()))
        rec[2]=min(rec[2],float(s.min()));rec[3]+=len(i)
        rank=np.minimum(low,s)
        pick=np.argsort(rank)[:self.keep]
        # A new batch can contain many ordered pairs; retain a bounded pool globally.
        arr=self.pool.setdefault(name,[])
        arr.extend((float(rank[k]),P[k].copy(),float(s[k]),V[k,:,0].copy(),
                    whiten[k].copy(),int(i[k]),-1 if j is None else int(j[k])) for k in pick)
        arr.sort(key=lambda row:row[0]);del arr[self.keep:]

    def selected(self,name):
        sites=[];other=[];rays=[]
        for _,p,s,sv,w,i,j in self.pool[name]:
            value,ray=minray(p)
            sites.append(i);other.append(j);rays.append(w.T@(sv if s<min(0.,value) else ray))
        return np.asarray(sites),np.asarray(other),np.asarray(rays)


class Model:
    def __init__(self,J,t,u,st,rows,clock,c,y,v,opt,stage,full_profiles,pairs):
        self.J=J;self.t=t;self.u=u;self.st=st;self.rows=rows;self.donor=rows.donor;self.y=y
        self.n=self.donor.n;self.ns=int(st.max())+1;self.np=self.n+2*self.ns
        self.opt=opt;self.stage=stage;self.pairs=pairs;self.q=clock.jet(c,t,u);self.ids=np.arange(len(t))
        self.cache=[];self.seen={}
        self.oldA=self.A(J);self.G0=gram(self.oldA,self.oldA)
        self.Asrc=np.stack((J[1],J[2]),axis=-1);Gs=gram(self.Asrc,self.Asrc)
        self.ws=np.linalg.inv(np.linalg.cholesky(Gs));self.wr=np.linalg.inv(np.linalg.cholesky(self.G0))
        raw2=np.stack((J[3],J[4],J[5]),axis=-1)
        self.conn=np.linalg.solve(Gs,gram(self.Asrc,raw2))
        self.H=np.empty((self.ns,2));self.by=[]
        for s in range(self.ns):
            ii=np.flatnonzero(st==s);self.by.append(ii);G=self.G0[ii]
            self.H[s]=full_profiles[float(t[ii[0]])]
        self.K=max(1/self.donor.net.radius,stage[0]*v['k'][0])
        self.error=max(.000001,stage[1]*v['common'][0])
        if not 0<self.error<1:raise ValueError('Frozen common metric tolerance outside (0,1)')
        self.a=np.sqrt(1-self.error);self.b=np.sqrt(1+self.error)
        self.phase=np.sqrt(1+stage[2]*v['phase'][0])
        self.v0=np.zeros(self.np)
        self.scale=np.r_[np.full(self.donor.nb,stage[3]),np.full(self.n-self.donor.nb,stage[4]),
                         np.full(2*self.ns,stage[5])]

    def A(self,J):
        # Fixed orientation-preserving clock, with the original spatial coordinates as independent labels.
        qt,qu=self.q[1],self.q[2]
        return np.stack((J[1]-(qt/qu)[:,None]*J[2],J[2]/qu[:,None]),axis=-1)

    def world(self,gr,ids):
        return self.rows.cart.jac(parent.spatial.applied_to_shape(self.rows.F[:,ids],gr),ids)

    def action(self,x):
        return self.J+parent.paid.core.scalar_product(self.rows.F,self.rows.cart.action(x[:self.n]))

    def target(self,x):
        return self.H*(1+x[self.n:].reshape(self.ns,2))

    def profile(self,coeff,ids):
        j=2*self.st[ids]
        return sparse.csr_matrix((coeff.ravel(),(np.repeat(np.arange(len(ids)),2),
            np.column_stack((j,j+1)).ravel())),shape=(len(ids),2*self.ns))

    def jac(self,ids,z,direction):
        g=np.zeros((len(ids),6,3));g[:,1]=z[:,0,None]*direction
        beta=(z[:,1]-self.q[1,ids]*z[:,0])/self.q[2,ids]
        g[:,2]=beta[:,None]*direction
        return self.world(g,ids)

    def add(self,cat,A,value,x,D=None,hard=False):
        if D is None:D=sparse.csr_matrix((A.shape[0],2*self.ns))
        B=sparse.hstack((A,D),format='csr')
        self.cache.append((cat,B,B@x-value,hard))

    def poly(self,J,A,H):
        keep=self.opt['finite_cut_count'];r=Rays(self.opt['direction_bins'],keep)
        I=self.ids
        G=gram(A,A);cross=smat(gram(self.oldA,A))
        H0=self.H[self.st];P=H[self.st];w=np.zeros_like(G)
        w[:,0,0]=1/H0[:,0];w[:,1,1]=1/H0[:,1]
        S=np.zeros_like(w);D=np.zeros_like(w)
        S[:,0,0],S[:,1,1]=(P/H0).T
        D[:,0,0],D[:,1,1]=((P/H0)**2).T
        C=cong(w,cross)
        r.offer('upper',self.b**2*qq(S,S)-qq(cong(w,G),np.eye(2)),S,w,I)
        r.offer('lower',qq(C,C)-self.a**2*qq(D,cong(w,self.G0)),C,w,I)
        As=np.stack((J[1],J[2]),axis=-1)
        L=cong(self.ws,2*smat(gram(self.Asrc,As))-gram(self.Asrc,self.Asrc))
        V=np.stack((J[3],J[4],J[5]),axis=-1)-As@self.conn
        p=qq(L,L)
        for k in range(3):
            a,b,c=V[:,k,:].T
            Hk=np.stack((a,b,b,c),axis=-1).reshape(-1,2,2)
            B=cong(self.ws,Hk)/self.K;p-=qq(B,B)
        r.offer('curve',p,L,self.ws,I)
        # Every ordered pair across all chosen layouts at the same physical station.
        for ids in self.by:
            ii=np.repeat(ids,len(ids));jj=np.tile(ids,len(ids));mask=ii!=jj
            ii,jj=ii[mask],jj[mask]
            if not len(ii):continue
            w=self.wr[ii];S=cong(w,cross[ii])
            r.offer('phase',self.phase**2*qq(S,S)-qq(cong(w,G[jj]),np.eye(2)),S,w,ii,jj)
        return r

    def add_angular(self,r,A,H,x,kind):
        i,j,z=r.selected(kind);Hi=self.H[self.st[i]]
        A0z=(self.oldA[i]@z[...,None])[...,0];Az=(A[i]@z[...,None])[...,0]
        V0=Hi*z;Vz=H[self.st[i]]*z
        if kind=='upper':
            d=unit(Az);g=self.jac(i,z,d)
            d0=unit(V0);v=np.linalg.norm(Az,axis=1)-self.b*np.sum(d0*Vz,axis=1)
            self.add(1,g,v,x,self.profile(-self.b*d0*V0,i))
        elif kind=='lower':
            d0=unit(A0z);g=self.jac(i,z,-d0);d=unit(Vz)
            v=self.a*np.linalg.norm(Vz,axis=1)-np.sum(d0*Az,axis=1)
            self.add(1,g,v,x,self.profile(self.a*d*V0,i))
        else:
            Bz=(A[j]@z[...,None])[...,0];d0=unit(A0z)
            v=np.linalg.norm(Bz,axis=1)-self.phase*np.sum(d0*Az,axis=1)
            self.add(2,self.jac(j,z,unit(Bz))-self.phase*self.jac(i,z,d0),v,x)

    def add_curve(self,r,J,x):
        i,j,z=r.selected('curve');a,b=z.T
        z2=np.column_stack((a*a,2*a*b,b*b));k=(self.conn[i]@z2[...,None])[...,0]
        z0=a[:,None]*self.J[1,i]+b[:,None]*self.J[2,i]
        z1=a[:,None]*J[1,i]+b[:,None]*J[2,i]
        W=np.einsum('ij,jid->id',z2,J[3:6,i])-k[:,0,None]*J[1,i]-k[:,1,None]*J[2,i]
        d=unit(W)/self.K;gr=np.zeros((len(i),6,3))
        gr[:,1]=-k[:,0,None]*d-2*a[:,None]*z0
        gr[:,2]=-k[:,1,None]*d-2*b[:,None]*z0
        gr[:,3:]=z2[:,:,None]*d[:,None,:]
        val=np.linalg.norm(W,axis=1)/self.K-np.sum(z0*(2*z1-z0),axis=1)
        self.add(0,self.world(gr,i),val,x)

    def balls(self,x):
        y=self.y+self.donor.increment(x[:self.n]);B,w=self.donor.coefficients(y);R=self.donor.net.R
        pts=self.donor.net;active=np.argwhere(np.linalg.norm(B,axis=-1)>(1-w)*R-.015)
        if not len(active):return
        rr=[];cc=[];vv=[];res=[]
        for h,(i,j) in enumerate(active):
            length=np.linalg.norm(B[i,j]);v=B[i,j]/max(length,1.e-100)
            rr.append(h);cc.append(self.donor.nb+i*self.donor.shape[1]+j);vv.append(R-v@self.donor.C[i,j])
            off=0
            for k,ids in enumerate(pts.active):
                hits=np.flatnonzero(ids==j)
                if len(hits):
                    rr.append(h);cc.append(off+i*len(ids)+int(hits[0]));vv.append(v[k])
                off+=pts.sizes[k]
            res.append(length-R*(1-w[i,j]))
        B=sparse.csr_matrix((vv,(rr,cc)),shape=(len(active),self.n))
        self.add(-1,B,np.asarray(res),x,hard=True)

    def separate(self,x):
        J=self.action(x);A=self.A(J);H=self.target(x);r=self.poly(J,A,H)
        for k in ('upper','lower','phase'):self.add_angular(r,A,H,x,k)
        self.add_curve(r,J,x);self.balls(x)
        info={k:dict(mesh_lower=v[0],evaluated_grid_min=v[1],minimum_support_eigenvalue=v[2],
                     tested_sites_or_ordered_pairs=int(v[3])) for k,v in r.worst.items()}
        info['ordered_normal_pairs']=self.pairs.cut(self,x,J)
        return info

    def solve(self,save):
        n=self.np;D=sparse.diags(self.scale,format='csr')
        a=self.y[self.donor.nb:]
        lb=-np.ones(n);ub=-lb.copy();sel=slice(self.donor.nb,self.n)
        lb[sel]=np.maximum(lb[sel],-a/self.scale[sel]);ub[sel]=np.minimum(ub[sel],(1-a)/self.scale[sel])
        bounds=list(zip(lb,ub,strict=True))+[(-.035,None)]*4+[(0.,1.)]
        costs=np.r_[np.zeros(n),self.opt['penalties'],self.opt['trust_cost']]
        J0=self.J
        for gr,val,kind in cart.shape_rows(J0,self.donor.net):
            if kind!='support':continue
            ids=np.argsort(-val)[:self.opt['finite_cut_count']]
            self.add(-1,self.world(gr[ids],ids),val[ids]+self.opt['flow_floor'],self.v0,hard=True)
        x=self.v0.copy()
        for stage in range(self.opt['exchange_sweeps']):
            proof=self.separate(x);mat=[];rhs=[]
            for kind,B,br,hard in self.cache:
                tail=np.zeros((B.shape[0],5))
                if not hard:tail[:,kind]=-1.
                mat.append(sparse.hstack((B@D,tail),format='csr'));rhs.append(br)
            eye=sparse.eye(n);zeros=sparse.csr_matrix((2*n,4))
            mat.append(sparse.hstack((sparse.vstack((eye,-eye)),zeros,-np.ones((2*n,1))),format='csr'));rhs.append(np.zeros(2*n))
            res=linprog(costs,A_ub=sparse.vstack(mat,format='csr'),b_ub=np.concatenate(rhs),bounds=bounds,
                        method='highs',options={'time_limit':self.opt['lp_seconds']})
            info=dict(exchange=stage,rows=sum(m.shape[0] for m in mat),old_direction_screen=proof,
                      status=int(res.status),message=res.message,curvature_target=self.K,epsilon_target=self.error,
                      ordered_target=self.phase**2-1,working_material_sites=len(self.t),shared_stations=self.ns)
            if not res.success:
                save(None,info);break
            x=res.x[:n]*self.scale
            info.update(epigraph=res.x[n:n+4].tolist(),trust=float(res.x[-1]),value=float(res.fun))
            save(x.copy(),info)
        return x if np.any(x) else None
