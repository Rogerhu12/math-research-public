"""Joint complete-world physical corrections over the remaining full macro interval."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from r940_build_a_complete_embedded_cartesian_macro_movie_from_the_attained_convex_waist_and_the_true_final_marked_waist import MarkedWaist,cap_slice,support_modes,jet,normalized
from r940_reconstruct_one_periodic_cartesian_cap_from_the_squared_radius_frame_and_exchange_all_new_physical_curvature_feet import World,Bank,Disk,price,R,raw,Position
from r940_release_the_two_horizontal_tangent_directions_of_the_attained_macro_cap_by_complete_height_dependent_plane_maps import inverse_frame

def outer(a,b):
    return a[:,:,None]*b[:,None,:]

def unit(a):
    return a/np.linalg.norm(a,axis=1)[:,None]

def time_shape(t,q):
    at_source=t/q if t<=q else (1-t)/(1-q)
    return np.array([t,4*t*(1-t),4*t*(1-t)*(2*t-1),at_source])
def prefix(W,rim,A,X,y,u,weights,s):
    if s==0.:return A
    if s==1.:return X
    p=W.M.S.p;uv,num=np.unique(u,return_inverse=True)
    old=np.stack([p.scale[0]*p.w.curve(uv,i) for i in range(3)],axis=1)
    G=np.zeros((len(uv),6,3));G[:,[0,2,5],0]=old.real;G[:,[0,2,5],1]=old.imag
    par=jet(np.full(len(uv),s*W.q),0.,0.,0.,0.,0.)
    z=cap_slice(p,G,uv,par,offset_modes=support_modes(s*rim.x))
    actual=(z[:,:,0]+1j*z[:,:,1])[:,[0,2,5]]
    bend=(actual-(1-s)*old-s*rim.rim(uv,0.))[num]
    v=np.clip(y/.982,0.,1.);h=1-v**3*(10+v*(-15+6*v))
    dh=-30*v*v*(1-v)**2/.982;ddh=-60*v*(1-v)*(1-2*v)/.982**2
    bz=np.stack((h*bend[:,0],dh*bend[:,0],h*bend[:,1],ddh*bend[:,0],dh*bend[:,1],h*bend[:,2]),axis=1)
    add=np.stack((bz.real,bz.imag,np.zeros_like(bz.real)),axis=-1)
    return (1-s)*A+s*X+normalized(weights,add)


def signed_shape(x):
    T=x[:,1:3];N=unit(np.cross(T[:,0],T[:,1]));U=inverse_frame(T)
    h=np.einsum('nja,na->nj',x[:,3:],N)[:,[0,1,1,2]].reshape(-1,2,2)
    k,Q=np.linalg.eigh(U@h@U.transpose(0,2,1))
    dirs=U.transpose(0,2,1)@Q;graminv=U.transpose(0,2,1)@U
    gam=x[:,3:]@T.transpose(0,2,1)@graminv
    return N,k,dirs,gam

class ReconstructedWorld(World):
    def __init__(self,root,aux):
        super().__init__(root,aux)
        candidates=list(aux.rglob('squared-radius-fixed-metric-and-whole-cartesian-frame-reconstruction.json'))
        if len(candidates)!=1:raise ValueError('the scalar-frame predecessor has not returned')
        cert=json.loads(candidates[0].read_text())
        if abs(cert['q']-self.q)>2e-12:raise ValueError('another scalar-frame world')
        if 'world' not in cert:raise ValueError('missing attained whole-world comparison')
        for z in sorted(cert['world'],key=lambda a:-a['tracked'][0])[:10]:
            f,y,u=z['tracked'];self.hot.insert(0,[float(f),self.q,float(y),float(u)])
        self.cartesian=None;self.loaded=cert.get('selected')
        if self.loaded is None:return
        saved,=aux.rglob('selected-genuine-cartesian-scalar-frame-cap.npz');z=np.load(saved)
        if abs(float(z['q'])-self.q)>2e-12 or abs(float(z['amplitude'])-self.loaded['amplitude'])>2e-14:
            raise ValueError('the scalar correction has a different world amplitude or phase')
        C=z['coefficients'];n=C.shape[1];data=np.fft.ifft(n*C,axis=1)
        if abs(data.imag).max()>3e-12:raise ArithmeticError('saved displacement is not a real periodic world')
        self.cartesian=Position(z['nodes'],data.real)
    def world(self,y,u):
        A,X,w=super().world(y,u)
        if self.cartesian is not None:X=X+self.loaded['amplitude']*self.cartesian.six(y,u,w)
        return A,X,w

class Fields:
    def __init__(self,W,Wst,n,m,shift,times):
        b=Bank(W.M,n,m,shift,W.hot);self.y,self.u,self.pole=b.y,b.u,b.pole
        self.A,self.X,self.weights=W.world(self.y,self.u);self.L=inverse_frame(self.A[:,1:3])
        AN=unit(np.cross(self.A[:,1],self.A[:,2]));self.outward=np.sign((AN*self.A[:,0]).sum(axis=1))
        if np.any(self.outward!=self.outward[0]):raise ValueError('inconsistent initial material orientation')
        disk=Disk(4);nr=disk.rad.c.shape[0]
        near=[2,4,6,8,10]
        self.idx=np.array([z*nr+i for z in range(len(disk.angular)) for i in near])
        self.j=disk(self.y,self.u,self.weights)[:,:,self.idx]
        self.q=W.q;self.times=np.unique(np.r_[times,W.q*.25,W.q*.5,W.q*.75,W.q])
        self.frames=[prefix(W,Wst,self.A,self.X,self.y,self.u,self.weights,t/self.q) if t<=self.q else Wst.map(self.X,self.weights,(t-self.q)/(1-self.q)) for t in self.times]
        self.dim=4*3*len(self.idx)
        self.hits=[set() for t in self.times]
    def position(self,it,c):
        H=np.einsum('t,tkd->kd',time_shape(self.times[it],self.q),c)
        return self.frames[it]+self.j@H
    def make_rows(self,it,c,with_jac=False,npeak=8):
        X=self.position(it,c);T=X[:,1:3];T0=self.L@T
        g,V=np.linalg.eigh(T0@T0.transpose(0,2,1));g-=1.
        dirs=self.L.transpose(0,2,1)@V
        normal,k,kk,gamma=signed_shape(X)
        eig=np.abs(g).max(axis=1);curv=np.abs(k).max(axis=1)*R
        foot=int(curv.argmax());phase=self.times[it]
        support=((normal*self.outward[:,None])*X[:,0]).sum(axis=1);mirror=X[:,0,2]-R*abs(normal[:,2])
        rr=dict(t=float(phase),g=float(max(eig.max(),self.pole)),focus=float(curv[foot]),support=float(support.min()),mirror=float(mirror.min()),
                hit=[float(self.y[foot]),float(self.u[foot])],det_relative=float((g+1).prod(axis=1).min()))
        if not with_jac:return rr
        ids=np.unique(np.r_[np.argsort(eig)[-npeak:],np.argsort(curv)[-npeak:],np.argmin(support),np.argmin(mirror),list(self.hits[it])]).astype(int)
        if not len(ids):return rr,[]
        self.hits[it].update(np.argsort(curv)[-2:]);self.hits[it].update(np.argsort(eig)[-2:])
        local=self.j[ids];N=normal[ids];rows=[]
        for i in range(2):
            v=dirs[ids,:,i];d=np.einsum('nj,njk->nk',v,local[:,1:3]);world=np.einsum('ni,nia->na',v,T[ids])
            deriv=2*outer(d,world)
            rows.extend(('g',sg*g[site,i],sg*drow) for sg in (-1,1) for site,drow in zip(ids,deriv))
            v=kk[ids,:,i];d=np.einsum('nj,njk->nk',v,local[:,1:3]);world=np.einsum('ni,nia->na',v,T[ids])
            contracted=np.c_[v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2]
            dd=np.einsum('ni,nik->nk',contracted,local[:,3:]-gamma[ids]@local[:,1:3])
            deriv=R*(outer(dd,N)-2*k[ids,i,None,None]*outer(d,world))
            rows.extend(('f',sg*R*k[site,i],sg*drow) for sg in (-1,1) for site,drow in zip(ids,deriv))
        T0=T[ids];gram_inv=np.linalg.inv(T0@T0.transpose(0,2,1))
        for typ,A,scalar,axis in [('s',X[ids,0],support[ids],None),('m',np.broadcast_to([0.,0.,1.],(len(ids),3)),mirror[ids],2)]:
            tan=np.einsum('nia,na->ni',T0,A);abc=np.einsum('nij,nj->ni',gram_inv,tan)
            dot=np.einsum('nj,njk->nk',abc,local[:,1:3]);dnormal=-outer(dot,N)
            if typ=='s':ds=self.outward[ids,None,None]*(outer(local[:,0],N)+dnormal);target=R
            else:
                ds=-R*np.sign(N[:,2])[:,None,None]*dnormal
                ds[:,:,axis]+=local[:,0];target=0
            rows.extend((typ,target-val,-der) for val,der in zip(scalar,ds))
        time=time_shape(phase,self.q)
        return rr,[(typ,val,(time[:,None,None]*der[None,:,:]).ravel()) for typ,val,der in rows]
    def prices(self,c,balls):
        rows=[]
        for it,t in enumerate(self.times):
            val=self.make_rows(it,c)
            if balls:
                rr,_,_=price(np.stack((self.A,self.position(it,c))),R,True)
                val.update(ordinary=max(float(x[0]) for x in rr['held_ordinary_and_opposite']),
                           opposite=min(float(x[1]) for x in rr['held_ordinary_and_opposite']),support=float(min(rr['support'])))
            rows.append(val)
        return rows

def derivative_check(F):
    rng=np.random.default_rng(583);it=3;c=np.zeros((4,len(F.idx),3));dc=rng.normal(size=c.shape)*.05
    X=F.position(it,c);Z=F.position(it,dc)-X;L=F.L;T=X[:,1:3];dT=Z[:,1:3]
    G=T@T.transpose(0,2,1);g,Q=np.linalg.eigh(L@G@L.transpose(0,2,1))
    e=L.transpose(0,2,1)@Q;dG=dT@T.transpose(0,2,1)+T@dT.transpose(0,2,1)
    dg=np.einsum('nai,nab,nbi->ni',e,dG,e)
    N,k,U,gamma=signed_shape(X);dII=np.einsum('na,nja->nj',N,Z[:,3:]-gamma@dT)[:,[0,1,1,2]].reshape(-1,2,2)
    dk=np.einsum('nai,nab,nbi->ni',U,dII,U)-k*np.einsum('nai,nab,nbi->ni',U,dG,U)
    ids=(np.diff(g,axis=1)[:,0]>1e-4)&(np.diff(k,axis=1)[:,0]>1e-3)
    if np.sum(ids)<8:raise ArithmeticError('no independently separated eigenvalue rows')
    errors=[]
    for h in (1e-4,2.5e-5):
        vals=[]
        for a in (-h,h):
            Y=X+a*Z;LT=L@Y[:,1:3];vals.append((np.linalg.eigvalsh(LT@LT.transpose(0,2,1)),signed_shape(Y)[1]))
        errs=[]
        for i,expected in enumerate((dg,dk)):
            fd=(vals[1][i]-vals[0][i])/(2*h);errs.append(float(np.max(abs(fd[ids]-expected[ids])/(1+abs(expected[ids])))))
        errors.append(errs)
    if max(errors[-1])>2e-4:raise ArithmeticError(('actual coupled metric or signed curvature JVP',errors))
    return errors

def totals(rows):
    return [max(x['g'] for x in rows),max(x['focus'] for x in rows),
            max((x.get('ordinary',0.) for x in rows),default=0.),
            min((x.get('opposite',1.) for x in rows),default=1.),min(x['support'] for x in rows),min(x['mirror'] for x in rows)]

def score(v,base):
    return (v[0]/max(.03,base[0])+max(0.,v[1]-.998)/max(.08,base[1]-.998)
             +max(0.,v[2]-1.000003)/max(.08,base[2]-1.)
             +max(0.,.999997-v[3])/max(.04,1.-base[3])
             +max(0.,R-v[4])/max(.025,R-base[4])+max(0.,-v[5])/max(.025,-base[5]))

def direction(tables,c,base,radius):
    cols=[];rhs=[];n=c.size
    for F in tables:
        for j,t in enumerate(F.times):
            if t==0:continue
            _,r=F.make_rows(j,c,True,5)
            for typ,val,row in r:
                cols.append(np.r_[row,[-float(typ==z) for z in ('g','f','s','m')]]);rhs.append(-val)
    obj=np.r_[np.zeros(n),1/max(base[0],.03),1/max(base[1]-.998,.08),1/max(.025,R-base[4]),1/max(.025,-base[5])]
    prob=linprog(obj,A_ub=np.array(cols),b_ub=np.array(rhs),bounds=[(-radius,radius)]*n+[(0.,None),(.998,None),(0.,None),(0.,None)],method='highs')
    return prob.x[:n].reshape(c.shape) if prob.success else None

def main(root,aux,out):
    out.mkdir(exist_ok=True);W=ReconstructedWorld(root,aux)
    amended=list(aux.rglob('changed-true-terminal-waist-on-the-same-114-initial-sphere.json'))
    if amended:
        from r940_replace_the_obstructed_terminal_waist_by_a_positive_rotated_ellipse_support_while_keeping_the_actual_initial_sphere_and_macro_marks import ChangedWaist
        if len(amended)!=1:raise ValueError('ambiguous final waist')
        chosen=json.loads(amended[0].read_text())['selected'];rim=ChangedWaist(W,chosen['params'])
    else:
        chosen=None;rim=MarkedWaist(W)
    F=Fields(W,rim,14,21,.29,np.linspace(0,1,9))
    H=Fields(W,rim,22,33,.47,np.linspace(0,1,17))
    c=np.zeros((4,len(F.idx),3));initial=H.prices(c,True);base=totals(initial);cur=base;hist=[]
    marks=rim.rim(np.arange(4)*np.pi/2,1.)[:,0];_,F0,ww=W.world(np.zeros(4),np.arange(4)*np.pi/2)
    A=W.M.field(np.zeros(4),np.arange(4)*np.pi/2,0.)[0][:,0]
    X=np.c_[marks.real,marks.imag,F0[:,0,2]]
    d=np.linalg.norm(X[:,None]-X[None,:],axis=2);d0=np.linalg.norm(A[:,None]-A[None,:],axis=2)
    bounds=[float(abs(d-d0).max()/2),float((d.max()-2.06212707232)/2)]
    history=dict(source_phase=W.q,endpoint_waist_two_jets=rim.endpoint_jet_error,terminal_mark_bounds=bounds,waist_convexity_inputs=rim.convex_data,
                 closed_initial_phase=initial[0],all_reference=initial,iterations=hist,source_scalar_frame=W.loaded,changed_terminal=chosen)
    file=out/'all-remaining-macro-times-with-the-actual-common-initial-metric.json'
    history['independent_two_signed_focal_and_metric_derivatives']=derivative_check(F)
    file.write_text(json.dumps(history));print('TRUE FULL MACRO REFERENCE AND EVERY HELD PHASE',W.q,bounds,base,flush=True)
    trust=.018
    for k in range(10):
        dc=direction((F,H),c,base,trust)
        if dc is None:trust*=.4;continue
        best=None;attempt=[]
        for a in (1.,.5,.25,.125,.0625,.03125):
            z=c+a*dc
            try:gr=totals(H.prices(z,False))
            except (FloatingPointError,ValueError,np.linalg.LinAlgError):continue
            if not np.isfinite(gr).all():continue
            if gr[0]/max(base[0],.03)+max(0.,gr[1]-.998)/max(base[1]-.998,.08)>score(cur,base):continue
            try:actual=H.prices(z,True)
            except (FloatingPointError,ValueError,np.linalg.LinAlgError):continue
            v=totals(actual);attempt.append([a,v])
            if not np.isfinite(v).all():continue
            if score(v,base)<score(cur,base)-1e-6 and (best is None or score(v,base)<score(best[0],base)):
                best=v,z,a,actual
        entry=dict(step=k,attempts=attempt);hist.append(entry)
        if best:
            cur,c,alpha,held=best;entry.update(accepted=alpha,cost=cur,phases=held)
            np.savez_compressed(out/'selected-time-coupled-world-on-the-full-marked-macro-interval.npz',coeff=c,indices=F.idx,origin=W.q)
            trust=min(.05,trust*1.45)
        else:trust*=.45
        file.write_text(json.dumps(history));print('JOINT WHOLE MACRO CARTESIAN STEP',k,entry.get('accepted'),cur,flush=True)
        if trust<8e-6:break
    B=Fields(W,rim,33,49,.87,np.linspace(0,1,25))
    history['unseen_reference']=B.prices(c*0,True);history['unseen_last']=B.prices(c,True)
    history['all_new_finite_geometry_gates']=all(v['focus']<1 and v['ordinary']<1.000003 and v['opposite']>.999997 and v['mirror']>=0 and v['support']>R for v in history['unseen_last'])
    file.write_text(json.dumps(history));print('ALL 25 INDEPENDENT ACTUAL MACRO TIMES',totals(history['unseen_last']),flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))