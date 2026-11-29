"""Integrate a complete periodic material flow and its first two spatial variations on one actual shell."""
import numpy as np
from scipy.interpolate import CubicSpline
from r885_complete_named_scientific_operands import aid
from r912_two_whole_caps_and_one_free_connector_at_fixed_material import six
from r925_nonrigid_mixed_harmonic_waist_and_asymmetric_cap import IDENT,T,END,DELAY,natural,basis

def six_at(labs,q,t,p):
    t,p=np.broadcast_arrays(t,p);out=np.empty((*t.shape,6,3))
    for name,mask in [('bridge',t<T),('return',t>=T)]:
        if not np.any(mask):continue
        a,b=t[mask],p[mask];field,shape=natural(IDENT,a,b,name);Y=six(field,shape)
        for i in np.flatnonzero(q):Y=Y+q[i]*basis(labs[i],a,b,name)
        out[mask]=Y
    return out


class Velocity:
    def __init__(self,reader,q,obs):
        labels=reader.labels;coords=obs['coordinates'];angles=np.asarray(obs['angles'])
        self.p=angles
        chunks=[];s=[];debit=0.
        for patch in ('bridge','return'):
            ids=[i for i,z in enumerate(coords) if z[0]==patch]
            t=np.asarray([coords[i][1] for i in ids])
            Y,_=reader.read_six(IDENT,labels,q,np.zeros_like(q),t[:,None],angles[None,:],patch)
            X,Yp=Y[...,1,:],Y[...,2,:]
            length=np.linalg.norm(X,axis=-1);area=np.linalg.norm(np.cross(X,Yp),axis=-1)
            b=np.sum(X*Yp,axis=-1)/length
            w=obs['radial'][ids];phidot=w[...,1]*length/area
            udot=(w[...,0]-b*phidot)/length
            vel=np.stack([udot,phidot-1.],axis=-1)
            debit=max(debit,float(np.max(abs(vel[:,-1]-vel[:,0]))))
            vel[:,-1]=vel[:,0]
            start=1 if len(s) else 0
            s.extend(t[start:]);chunks.extend(vel[start:])
        vals=np.asarray(chunks)
        self.t=np.asarray(s)
        longitude=CubicSpline(self.p,vals,axis=1,bc_type='periodic')
        self.coef=CubicSpline(self.t,longitude.c,axis=2).c
        self.period_debit=debit
        self.width=min(.015,(END-T)/2)
        self.start=T*DELAY

    def window(self,u):
        def S(x):
            z=np.clip(x,0.,1.);on=(x>0)&(x<1)
            return z**3*(10+z*(-15+6*z)),np.where(on,30*z*z*(1-z)**2,0.),np.where(on,60*z*(1-z)*(1-2*z),0.)
        a,da,d2a=S((u-self.start)/self.width);b,db,d2b=S((END-u)/self.width)
        return a*b,(da*b-a*db)/self.width,(d2a*b-2*da*db+a*d2b)/self.width**2

    def evaluate(self,x):
        u=x[:,0];p=np.mod(x[:,1],2*np.pi)
        if np.min(u)<-1.e-10 or np.max(u)>END+1.e-10:raise ValueError('phase left its true shell')
        u=np.clip(u,0,END)
        i=np.clip(np.searchsorted(self.t,u,side='right')-1,0,len(self.t)-2)
        j=np.clip(np.searchsorted(self.p,p,side='right')-1,0,len(self.p)-2)
        du=u-self.t[i];dp=p-self.p[j]
        # coefs[a,u_cell,b,phi_cell,coord] are descending tensor powers.
        def powers(z):
            o=np.ones_like(z);w=np.zeros_like(z)
            return (np.stack([z**3,z*z,z,o],axis=1),np.stack([3*z*z,2*z,o,w],axis=1),
                    np.stack([6*z,2*o,w,w],axis=1))
        up=powers(du);pp=powers(dp)
        coef=self.coef[:,i,:,j,:]
        def get(a,b):return np.einsum('nabk,na,nb->nk',coef,up[a],pp[b])
        v=get(0,0);vu=get(1,0);vp=get(0,1)
        h,dh,d2h=[z[:,None] for z in self.window(u)]
        vel=v*h;vel[:,1]+=1
        jac=np.stack([h*vu+dh*v,h*vp],axis=-1)
        uu=h*get(2,0)+2*dh*vu+d2h*v
        uv=h*get(1,1)+dh*vp;vv=h*get(0,2)
        hess=np.stack([np.stack([uu,uv],axis=-1),np.stack([uv,vv],axis=-1)],axis=-2)
        return vel,jac,hess


def rhs(vel,y):
    x=y[:,:2];D=y[:,2:6].reshape(-1,2,2);B=y[:,6:].reshape(-1,2,2,2)
    v,g,h=vel.evaluate(x);d=np.einsum('nia,naj->nij',g,D)
    b=np.einsum('nia,najk->nijk',g,B)+np.einsum('niab,naj,nbk->nijk',h,D,D)
    return np.column_stack([v,d.reshape(-1,4),b.reshape(-1,8)])


def push(Y,D,H,angle):
    x=Y[:,0];F=Y[:,1:3];B=np.stack([np.stack([Y[:,3],Y[:,4]],axis=1),
                                        np.stack([Y[:,4],Y[:,5]],axis=1)],axis=1)
    first=np.einsum('nac,naj->njc',F,D)
    second=np.einsum('nabc,naj,nbk->njkc',B,D,D)+np.einsum('nac,najk->njkc',F,H)
    ans=np.stack([x,first[:,0],first[:,1],second[:,0,0],second[:,0,1],second[:,1,1]],axis=1)
    c=np.cos(angle);s=np.sin(angle)
    # Rotation through negative angle in the actual fixed world frame.
    X=ans[:,:,0].copy();Y=ans[:,:,1].copy()
    ans[:,:,0]=c*X+s*Y;ans[:,:,1]=-s*X+c*Y
    return ans


def scores(physical,original,D):
    F=physical[:,1:3];F0=original[:,1:3]
    g=F@F.swapaxes(1,2);g0=F0@F0.swapaxes(1,2);L=np.linalg.cholesky(g0)
    a=np.linalg.solve(L,g-g0)
    a=np.linalg.solve(L,a.swapaxes(1,2)).swapaxes(1,2)
    spectrum=np.linalg.eigvalsh((a+a.swapaxes(1,2))*.5)
    return dict(eta=float(np.max(abs(spectrum))),rms=float(np.sqrt(np.mean(spectrum**2))),
                jac_min=float(np.min(np.linalg.det(D))),g=g,physical_six=physical)


def run_phases(reader,q,obs,phases,steps,velocity=None):
    phases=[float(x) for x in phases]
    if not phases or phases[0]!=0 or phases!=sorted(set(phases)) or steps<1:
        raise ValueError('use ordered physical phases starting at zero')
    if velocity is None:velocity=Velocity(reader,q,obs)
    # The evaluated material labels belong to this reader even when a common flow
    # was reconstructed on a different quadrature or at a previous frozen level.
    nodes=sorted({v for patch,v in obs['coordinates'] if patch in ('bridge','return')})
    t,p=np.meshgrid(nodes,obs['angles'][:-1],indexing='ij');t=t.ravel();p=p.ravel()
    x=np.stack([t,p],axis=-1);I=np.broadcast_to(np.eye(2),(len(t),2,2)).copy()
    y=np.column_stack([x,I.reshape(-1,4),np.zeros((len(t),8))])
    original=six_at(reader.labels,q,t,p);rows=[];beta=0.
    for stop in phases:
        dt=(stop-beta)/steps
        if dt:
            for _ in range(steps):
                a=rhs(velocity,y);b=rhs(velocity,y+dt*a/2)
                c=rhs(velocity,y+dt*b/2);d=rhs(velocity,y+dt*c)
                y=y+dt*(a+2*b+2*c+d)/6
        beta=stop;D=y[:,2:6].reshape(-1,2,2);H=y[:,6:].reshape(-1,2,2,2)
        Y=six_at(reader.labels,q,np.clip(y[:,0],0,END),y[:,1])
        full=push(Y,D,H,beta)
        result=scores(full,original,D)
        count=len(obs['angles'])-1
        result.update(beta=beta,first_material_two_jets=y[:count],last_material_two_jets=y[-count:])
        rows.append(result)
    return dict(phases=rows,full_phase_eta=max(r['eta'] for r in rows),
                minimum_phase_jacobian=min(r['jac_min'] for r in rows),
                sampled_periodicity_debit=velocity.period_debit,
                time_law='one fixed C2 interpolated material vector field with hard rotations on both ends',
                full_time_exact_metric_proved=False,all_continuous_normal_pairs_proved=False)
