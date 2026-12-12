"""Change the physical Fourier profiles and the local material differential at the actual strain contacts."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.optimize import linprog
from scipy.spatial.transform import Rotation
import r940_repair_the_true_space_time_focal_contacts_on_the_sphere_with_coupled_physical_folds_and_positive_latitude_changes as old

lat=old.lat
def windows(sites,times,values,marks,limit):
    centers=[];samples=[];clearances=[]
    ranked=np.argsort(-values[:,:,0].ravel())
    angular=lambda p,q:2*np.arcsin(np.clip(np.linalg.norm(q-p,axis=-1)/2,0,1))
    marks=lat.unit(marks)
    for aperture in (.045,.009,1e-5):
        for it,j in zip(*np.unravel_index(ranked,values.shape[:2])):
            if times[it]<.03:continue
            n=lat.unit(sites[j]);dist=angular(n,marks);k=np.argmin(dist)
            options=[marks[k],n] if dist[k]<.12 else [n]
            for p in options:
                d=angular(p,marks);d=d[np.any(marks!=p,axis=1)]
                clearance=d.min() if len(d) else 3.
                if clearance<aperture:continue
                if centers and angular(p,np.asarray(centers)).min()<.43:continue
                centers.append(p);samples.append((times[it],n));clearances.append(clearance);break
            if len(centers)==limit:break
        if len(centers)==limit:break
    assert centers,('all material sites meet the protected labels',len(marks))
    C=np.asarray(centers);r=[]
    for i,c in enumerate(C):
        other=np.delete(C,i,axis=0);sep=angular(c,other).min() if len(other) else 3.
        r.append(min(.56,.48*sep,.93*clearances[i]))
    print('ACTUAL PROTECTED SPHERICAL APERTURES',len(marks),r,flush=True)
    return C,np.array(r),samples

def material_map(p,t,mat,C,radius):
    e=lat.loop.core.frames(p)
    if t==0 or not np.any(mat):return p,lat.tr(e)@e
    H=p.copy();D=e.copy()
    for c,R,A in zip(C,radius,mat):
        h=2*np.sin(R/2)**2;u=np.sum((p-c)**2,axis=1)/(2*h);keep=u<1
        if not np.any(keep):continue
        E=old.frame(c);B=E@(t*A[0]+4*t*(1-t)*A[1])@E.T
        z=1-u[keep];q=p[keep]@B.T;H[keep]+=z[:,None]**4*q
        ek=e[keep];dh=4*z[:,None]**3*np.einsum('i,nij->nj',c,ek)/h
        D[keep]+=z[:,None,None]**4*(B@ek)+q[:,:,None]*dh[:,None,:]
    length=np.linalg.norm(H,axis=1);P=H/length[:,None]
    J=(lat.tr(lat.loop.core.frames(P))@D)/length[:,None,None]
    return P,J

def material_budget(mat):
    # Supports are disjoint. For homogeneous H, ||dH-I|| <= (1-u)^3(1+7u)||A||.
    # Its maximum on [0,1] is 432/343. Taking the sum over the two clocks bounds all times.
    return (432/343)*np.linalg.norm(mat,ord=2,axis=(-2,-1)).sum(axis=1).max()

def physical_basis(W,state,samples,cfg):
    d=W.M.D;q=state['fold_time_coefficients'];cc=state['latitude_and_twist'];rows=[]
    deg=W.M.W.modes.degrees;reg=1/(1+deg*(deg+1))
    for t,p in samples:
        oldcoef,sec,_=W.phys(q,float(t))
        n,j=lat.mapping(p[None],t,cc,W.L);point,theta,raw,V=W.M.W.coords(t,n)
        g=(point,theta@j,raw,V);wh=W.initial.get(p[None].tobytes())
        if wh is None:
            base=W.M.world(0.,p[None],W.d0,W.s0,W.c0,W.L)[1];wh=np.linalg.inv(np.linalg.cholesky(base))
        G=lat.prior.geometry(g,oldcoef,sec)[1];eigen=lat.old.specs(G,wh)[0];which=np.argmax(abs(eigen))
        def loss(k):
            return np.sign(eigen[which])*lat.old.specs(lat.prior.geometry(g,k,sec)[1],wh)[0,which]
        h=cfg['physical_gradient_step']
        gradient=np.array([(loss(oldcoef+dk)-loss(oldcoef-dk))/(2*h) for dk in h*np.eye(len(deg))])
        rows.append(reg*gradient)
    U,S,_=np.linalg.svd(np.asarray(rows).T,full_matrices=False)
    new=reg[:,None]*U[:,:min(cfg['physical_extra'],int(np.sum(S>1e-5*S[0])))]
    new/=np.maximum(np.abs(new).max(axis=0),1e-10)
    return np.column_stack((d,new))

class World(old.Whole):
    def __init__(self,root,state,cfg,order,D,C,radius):
        super().__init__(root,state,cfg,order)
        self.M=lat.Model(root,state,order,D);self.C=C;self.radius=radius;self.cc=state['latitude_and_twist']
        self.q0=np.zeros((2,D.shape[1]));self.d0,self.s0,_=self.M.physical(self.q0,0)
        self.X0=self.M.world(0.,self.marks,self.d0,self.s0,self.cc,self.L)[0];self.cache={};self.initial={}
    def unpack(self,x):
        s=2*self.M.D.shape[1]
        return x[:s].reshape(2,-1),x[s:].reshape(len(self.C),2,2,2)
    def shape(self,t,p,d,sec,c):
        h,j=material_map(p,t,c,self.C,self.radius)
        X,G,k,s=self.M.world(t,h,d,sec,self.cc,self.L)
        return X,lat.tr(j)@G@j,k,s
    def output(self,x,t,p):
        q,c=self.unpack(x);d,s,m=self.phys(q,t);_,G,k,support=self.shape(t,p,d,s,c)
        key=p.tobytes()
        if key not in self.initial:
            if len(self.initial)>4000:self.initial.clear()
            self.initial[key]=np.linalg.inv(np.linalg.cholesky(self.M.world(0.,p,self.d0,self.s0,self.cc,self.L)[1]))
        g=lat.old.specs(G,self.initial[key])
        return np.column_stack((abs(g).max(axis=1),self.R*abs(k).max(axis=1),support-self.R)),m-self.m0
    def signs(self,x):
        q,c=self.unpack(x);d,s,m=self.phys(q,1)
        y=self.shape(1,self.marks,d,s,c)[0]
        return lat.old.signed_values(self.X0,y,self.weights)-3*self.R
    def pack(self,x,groups,mt):
        q,c=self.unpack(x);out=[]
        for t,p,k in groups:
            v,_=self.output(x,t,p);out.extend(v[np.arange(len(p)),k])
        return np.r_[out,[self.phys(q,t)[2]-self.m0 for t in mt],self.signs(x)]

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    get=lambda f:np.load(next(root.rglob(f)))
    state=get('actual-repaired-focal-and-material-spherical-contact-position.npz')
    mk=get('frozen-full-tensor-parallel-physical-and-material-movie.npz')
    W0=old.Whole(root,state,cfg,cfg['order'])
    xold=np.r_[state['fold_time_coefficients'].ravel(),state['latitude_and_twist'].ravel()]
    sites=lat.loop.joint.sphere(cfg['level'])[0]@Rotation.from_rotvec([.051,-.067,.127]).as_matrix();ts=np.linspace(0,1,cfg['times'])
    v,m,ss=W0.dense(xold,sites,ts)
    # Protect every material label entering either true signed witness.
    marks=mk['marked'][mk['weights'].max(axis=0)>0];C,rad,samples=windows(sites,ts,v,marks,cfg['centers'])
    D=physical_basis(W0,state,samples,cfg);q=np.pad(state['fold_time_coefficients'],((0,0),(0,D.shape[1]-W0.M.D.shape[1])))
    x=np.r_[q.ravel(),np.zeros(8*len(C))];initial=x.copy();W=World(root,state,cfg,cfg['order'],D,C,rad)
    v2,m2,ss2=W.dense(x,sites,ts);assert max(np.max(abs(v-v2)),np.max(abs(m-m2)),np.max(abs(ss-ss2)))<2e-8
    oldrows=get('retained-real-spherical-space-time-contacts.npz')['rows'];bank=[(int(k),float(t),np.array([a,b,c])) for k,t,a,b,c in oldrows]
    log=[];trials=[];accepted=[]
    for j in range(cfg['steps']+1):
        v,ma,sa=W.dense(x,sites,ts);old.addrows(bank,old.oracle(W,x,v,ts,sites,cfg['contacts'],cfg))
        for k,count in enumerate(cfg['mesh_contacts']):
            z=v[:,:,k] if k<2 else -v[:,:,k];ii,jj=np.unravel_index(np.argsort(-z.ravel())[:count],z.shape)
            old.addrows(bank,[(k,float(ts[i]),sites[b]) for i,b in zip(ii,jj)])
        groups=old.groups(bank);keys=np.concatenate([z[2] for z in groups]);b=W.pack(x,groups,ts);n=len(keys);base=old.values(b,keys,ts)
        print('REAL STRAIN PATCHES AND PHYSICAL CONTACT MODES',j,len(bank),base.tolist(),flush=True);log.append(base.tolist())
        if j==cfg['steps']:break
        fd=cfg['fd'];J=np.array([(W.pack(x+a,groups,ts)-W.pack(x-a,groups,ts))/(2*fd) for a in np.eye(len(x))*fd]).T
        A=[];B=[];T=len(ts)
        for i,(f,row) in enumerate(zip(b,J)):
            if i<n:
                k=keys[i]
                if k==0:A.append(np.r_[row,-1.,0.]);B.append(-f)
                elif k==1:A.append(np.r_[row,0.,0.]);B.append(cfg['focal_guard']-f)
                else:A.append(np.r_[-row,0.,0.]);B.append(f-.02)
            elif i<n+T:A.extend([np.r_[row,0.,-1.],np.r_[-row,0.,-1.]]);B.extend([-f,f])
            else:A.append(np.r_[-row,0.,0.]);B.append(f-cfg['sign_guard'])
        trust=np.r_[np.full(q.size,cfg['physical_trust']),np.full(8*len(C),cfg['material_trust'])]
        res=linprog(np.r_[np.zeros(len(x)),.92/base[0],.08/max(.01,base[3])],A_ub=A,b_ub=B,
            bounds=[(-t,t) for t in trust]+[(0.,base[0]-5e-6),(0.,base[3]+.0001)],method='highs')
        if not res.success:print('ACTUAL CONTACT LP',res.message,flush=True);break
        for a in (1.,.5,.25,.125,.0625,.03125,.015625):
            y=x+a*res.x[:-2];qnew,c=W.unpack(y)
            if material_budget(c)>.45:continue
            nv=old.values(W.pack(y,groups,ts),keys,ts);trials.append([j,a,*nv])
            if nv[0]>=base[0]-3e-6 or nv[1]>.999 or nv[3]>base[3]+.0003 or min(nv[2],nv[4])<=0:continue
            vv,mm,ss=W.dense(y,sites,ts)
            if vv[:,:,0].max()>=base[0]-2e-6 or vv[:,:,1].max()>.999 or min(ss)<=0:continue
            accepted.append([j,a,*nv]);x=y;break
        else:break
    q,c=W.unpack(x);print('ACTUAL ACCEPTED CHANGES',len(accepted),float(np.max(abs(q-W.unpack(initial)[0]))),float(material_budget(c)),flush=True)
    h,j=material_map(marks,1,c,C,rad);assert np.max(abs(h-marks))<1e-11
    data={k:state[k] for k in state.files if k not in ('fold_guide','fold_time_coefficients')}
    np.savez_compressed(out/'actual-mark-fixed-local-strain-and-physical-contact-corrected-sphere.npz',**data,fold_guide=D,fold_time_coefficients=q,
        local_patch_centers=C,local_patch_angular_radii=rad,local_patch_matrices=c)
    np.savez_compressed(out/'retained-physical-and-mark-fixed-material-contacts.npz',rows=np.array([[k,t,*p] for k,t,p in bank]))
    W=World(root,state,cfg,cfg['audit_order'],D,C,rad)
    ps=lat.loop.joint.sphere(cfg['audit_level'])[0]@Rotation.from_rotvec([-.08,.048,-.111]).as_matrix();ts=np.linspace(0,1,cfg['audit_times'])
    audit=[]
    for y in (initial,x):
        vv,mm,ss=W.dense(y,ps,ts);g=old.groups(old.oracle(W,y,vv,ts,ps,cfg['audit_contacts'],cfg));kk=np.concatenate([z[2] for z in g])
        audit.append(old.values(W.pack(y,g,ts),kk,ts).tolist()+ss.tolist())
    print('INDEPENDENT NEW POSITION AND LOCAL MATERIAL FIELD',audit,flush=True)
    (out/'physical-and-material-contact-steps-with-independent-physical-extrema.json').write_text(json.dumps(dict(history=log,accepted=accepted,trials=trials,audit=audit)))
if __name__=='__main__':main()
