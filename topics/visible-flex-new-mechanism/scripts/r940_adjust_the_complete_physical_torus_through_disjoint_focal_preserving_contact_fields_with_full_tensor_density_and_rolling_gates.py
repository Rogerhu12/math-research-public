"""Price independent finite strain controls on the complete shell around
true moving contacts of the last physical, material and common-metric solve."""
import json,time
from functools import lru_cache
import numpy as np
import scipy.sparse as sp
from scipy.spatial import ConvexHull
from scipy.spatial.distance import pdist,squareform
import clarabel
import r940_couple_actual_world_and_positive_material_controls_to_the_free_common_torus_tensor_and_all_rolling_constraints as parent
import r940_change_the_actual_tangent_gram_at_moving_torus_contacts_while_preserving_their_full_world_shape_operators as patch
import r940_exchange_local_time_and_material_spectral_maxima_on_the_saved_complete_torus_tensor as search
mat=parent.material
post,chart,phys,act=parent.post,parent.chart,parent.phys,parent.act

class Scene:
    def __init__(self):
        data=phys.read('joint-world-common-metric-and-positive-charts-on-the-real-torus.npz')
        self.raw=mat.World()
        first=parent.Registered(self.raw,dict(material=data['earlier_material'],unit=mat.Q))
        shape=parent.NewShape(first,data['sites'],data['widths']);shape.coeff=data['world']
        self.parent=parent.Registered(shape,data)
        self.q=data['common_coeff']/int(data['unit'])
        self.extrema=data['material_time_extrema']
        self.initial_shift=data['density_shifts']
        pressure=np.sqrt(np.sum(data['candidate_world_load']**2,axis=(0,2)))
        dual=data['candidate_sites'][np.argsort(-pressure)]
        points=list(self.extrema[:,:][np.argsort(-search.scattered(self.raw,self.parent,np.zeros((mat.NT,mat.NX,mat.NY,2)),self.q,self.extrema)),1:])
        points+=list(dual)
        pool=np.array(points)
        xyz=np.array([self.parent.six(h,pool)[:,0] for h in mat.TIME])
        chosen=[]
        for minsep in (1.55,1.15,.85):
            for i,x in enumerate(pool):
                if not chosen or np.min(np.linalg.norm(xyz[:,chosen]-xyz[:,i,None,:],axis=-1))>minsep:chosen.append(i)
                if len(chosen)>=14:break
            if len(chosen)>=14:break
        self.sites=pool[chosen]
        self.coefficient=np.zeros((mat.NT,len(chosen),5))
    @lru_cache(240)
    def anchors(self,h):
        W=self.parent.six(h,self.sites);r=patch.radii(W[:,0]);S=patch.frame(W)[2]
        factor=1/(1+r*np.sqrt(1+np.sum(S*S,axis=(1,2))))
        return W,r,factor
    def field(self,h,c):
        W,r,f=self.anchors(float(h))
        return patch.ContactMap(W,mat.at(c,h)*f[:,None],r)
    def six(self,h,x):
        return self.field(h,self.coefficient).apply(self.parent.six(h,x))
    def all_time_lipschitz(self,c):
        E=c[:,:,[0,1,1,2]].reshape(c.shape[:2]+(2,2))
        e=float((np.linalg.norm(E,ord=2,axis=(2,3))+abs(c[:,:,4])).max())
        b=float(abs(c[:,:,0]+c[:,:,2]+c[:,:,3]).max())
        return 1.25*max(e,b)+2*e+e*e+b

class Samples:
    def __init__(self,scene,hs,x):
        self.scene=scene;self.hs=np.asarray(hs);self.x=np.asarray(x)
        self.src=[scene.parent.six(float(h),x) for h in self.hs]
        self.fr=search.frame(scene.raw,self.x);self.bs=mat.Basis(self.x)
    def six(self,c):
        return [self.scene.field(h,c).apply(p) for h,p in zip(self.hs,self.src)]
    def tensor(self,c,q):
        H=np.linalg.inv(np.linalg.cholesky(np.eye(2)+mat.symmetric(self.bs.field(q)[0])))@self.fr
        g=[]
        for z in self.six(c):
            T=H@z[:,1:3];g.append(np.max(abs(np.log(np.linalg.eigvalsh(T@T.swapaxes(1,2)))),axis=1))
        return np.asarray(g)
    def select_seeds(self,res,n):
        vals=res.ravel();kk=np.argpartition(vals,-min(n,len(vals)))[-n:]
        return np.array(np.unravel_index(kk,res.shape)).T
    def derivative(self,i,ids,c):
        h=self.hs[i];field=self.scene.field(h,c);W=self.src[i][ids];_,_,f=self.scene.anchors(float(h))
        out=[];control=mat.at(c,h)
        for j in range(len(control)):
            for k in range(control.shape[1]):
                dz=np.zeros_like(control);dz[j,k]=f[j]
                out.append(field.apply(W,dz))
        return np.stack(out,axis=1)

def periodic_measure(st,c,n,m,translate=None,limits=None):
    obj=object.__new__(post.Measures);obj.hs=st.hs
    obj.P=[post.adj.Periods(w[:,1:3].reshape(n,m,2,3)) for w in st.six(c)]
    if translate is None:translate=np.zeros((mat.NT,2))
    candidate=obj.translate(mat.TIME,translate,12,40)
    if limits is None:return obj,candidate
    # The previous lift remains admissible for the same physical object.
    # An L2-optimal shift alone may raise the separate log-density maximum.
    offers=[]
    for alpha in (0.,1.,.5,.25,.75):
        shift=translate+alpha*(candidate-translate)
        d=obj.price(mat.TIME,shift,12,40)
        violations=max(0.,(d['value']-limits['value'])/3e-6-1,
            (d['peak_true_mesh_log_range']-limits['peak_true_mesh_log_range'])/.00012-1)
        offers.append((violations,d['value'],alpha,shift))
    return obj,min(offers,key=lambda z:z[:3])[3]

def normal(W):
    T=W[:,1:3];C=T@T.swapaxes(1,2);inv=np.linalg.inv(C)
    N=np.cross(T[:,1],T[:,0]);N/=np.linalg.norm(N,axis=1)[:,None]
    II=np.einsum('pid,pd->pi',W[:,3:6],N)[:,[0,1,1,2]].reshape(-1,2,2)
    return C,inv,N,II

def tensor_direction(W,dW):
    T=W[:,1:3];G,inv,N,II=normal(W)
    dT=dW[:,:,1:3];g=dT@T[:,None].swapaxes(-1,-2);dG=g+g.swapaxes(-1,-2)
    normal_work=np.einsum('pbid,pd->pbi',dT,N)
    dN=-np.einsum('pbi,pij,pjd->pbd',normal_work,inv,T)
    di=np.einsum('pid,pbd->pbi',W[:,3:6],dN)+np.einsum('pbid,pd->pbi',dW[:,:,3:6],N)
    dII=di[:,:,[0,1,1,2]].reshape(dG.shape)
    return G,II,dG,dII,N,dN

class Cones:
    def __init__(self,scene):
        self.scene=scene;self.k=len(scene.sites)*scene.coefficient.shape[-1]
        self.first=mat.NT*self.k;self.target=self.first+3*mat.SITES
        self.diameter=self.target+3;self.epi=self.diameter+1;self.n=self.epi+1
        self.sc=.035
        self.rr=[];self.cc=[];self.dd=[];self.rhs=[];self.cones=[]
    def add(self,base,columns,cone):
        # Constrain base + columns*d in the declared cone.
        b=np.asarray(base).ravel();M=np.asarray(columns).reshape(len(b),self.n)
        row,col=np.nonzero(abs(M)>1e-14)
        self.rr.append(row+len(self.rhs));self.cc.append(col);self.dd.append(-M[row,col])
        self.rhs.extend(b.tolist());self.cones.append(cone)
    def local(self,h,k):
        z=np.zeros((len(k),self.n));j,w=mat.clock(h)
        for i,a in enumerate(w):
            z[:,(j+i)*self.k:(j+i+1)*self.k]=a*k*self.sc
        return z
    def scalar(self,b,m):
        self.add(b,m,clarabel.NonnegativeConeT(np.size(b)))
    def psd(self,h,M,J,dr=None,dt=None,shared=None,site=None):
        # M 2x2, J kx2x2 and optional columns for diameter, epigraph and SPD.
        B=self.local(h,mat.convert(J).T)
        if dr is not None:B[:,self.diameter]=mat.convert(dr)*.05
        if dt is not None:B[:,self.epi]=mat.convert(dt)
        if shared is not None:
            sj,sv=site
            for k in range(16):
                for l in range(3):B[:,self.first+3*sj[k]+l]+=sv[k]*shared[l]*mat.DH
        self.add(mat.convert(M),B,clarabel.SecondOrderConeT(3))
    def metric_rows(self,st,c,q,tau,ids):
        sl=np.exp(tau);W=st.six(c)
        for i in np.unique(ids[:,0]):
            ix=ids[ids[:,0]==i,1];h=st.hs[i]
            zz=W[i][ix];dk=st.derivative(i,ix,c)
            g=zz[:,1:3]@zz[:,1:3].swapaxes(1,2)
            t=dk[:,:,1:3]@zz[:,None,1:3].swapaxes(-1,-2);dg=t+t.swapaxes(-1,-2)
            L=st.fr[ix];C=L@g@L.swapaxes(1,2);dC=L[:,None]@dg@L[:,None].swapaxes(-1,-2)
            H=np.eye(2)+mat.symmetric(st.bs.field(q)[0][ix])
            for j,p in enumerate(ix):
                site=st.bs.ids[p],st.bs.v[p]
                self.psd(h,sl*H[j]-C[j],-dC[j],dt=sl*H[j],shared=sl*mat.TEMPLATE,site=site)
                self.psd(h,sl*C[j]-H[j],sl*dC[j],dt=sl*C[j],shared=-mat.TEMPLATE,site=site)
    def rolling(self,st,c,r,dref):
        for i,(h,W) in enumerate(zip(st.hs,st.six(c))):
            G,iv,N,II=normal(W);L=np.linalg.inv(np.linalg.cholesky(G))
            V=L@II@L.swapaxes(1,2)
            mag=np.max(abs(np.linalg.eigvalsh(V)),axis=1)
            focus=np.argsort(-mag)[:32];X=W[:,0]
            _,balls=post.world.collect_balls(X,N,True);pairs=[];touched=set(focus.tolist())
            for la,lb,ii,jj,d in balls:
                dx=X[ii]-X[jj];a=la*N[ii]-lb*N[jj];ds=d*d
                nn=np.sum((N[ii]-N[jj])**2,axis=1) if la*lb==-1 else np.zeros(len(d))
                prod=np.sum(dx*a,axis=1);gap=(ds+2*r*prod-r*r*nn)/ds
                take=np.argsort(gap)[:24]
                for j in take:
                    u,v=int(ii[j]),int(jj[j]);pairs.append((la,lb,u,v,dx[j]+r*a[j],ds[j],gap[j],(2*prod[j]-2*r*nn[j])/ds[j]))
                    touched.add(u);touched.add(v)
            far=[]
            if i==0:
                jj=ConvexHull(X).vertices;ds=squareform(pdist(X[jj]))
                ai,bi=np.where(np.triu(ds>ds.max()-.060,1))
                for k in np.argsort(ds[ai,bi])[-80:]:
                    u,v=int(jj[ai[k]]),int(jj[bi[k]]);far.append((u,v,float(ds[ai[k],bi[k]])))
                    touched.add(u);touched.add(v)
            ids=np.array(sorted(touched));ind={int(p):k for k,p in enumerate(ids)}
            dz=st.derivative(i,ids,c)
            _,_,dG,dII,_,dN=tensor_direction(W[ids],dz)
            for p in focus:
                k=ind[p];A=L[p]
                for sign in (-1.,1.):
                    self.psd(h,np.eye(2)+sign*r*V[p],A[None]@(dG[k]+sign*r*dII[k])@A.T[None],dr=.1*sign*V[p])
            for la,lb,p,q,y,ds,f,slope in pairs:
                a,b=ind[p],ind[q]
                change=dz[a,:,0]-dz[b,:,0]+r*(la*dN[a]-lb*dN[b])
                row=self.local(h,(2*change@y/ds)[None]);row[0,self.diameter]=.005*slope;self.scalar([f],row)
            for p,q,d in far:
                a,b=ind[p],ind[q];dp=(dz[a,:,0]-dz[b,:,0])@(X[p]-X[q])/d
                row=self.local(h,-dp[None]);row[0,self.diameter]=.05;self.scalar([dref-d],row)
    def integral_rows(self,st,c,n,m,shift,target,windows):
        measure,_=periodic_measure(st,c,n,m,shift)
        _,load,_=measure.price(mat.TIME,shift,12,40,True)
        aval,aj,grad=[],[],np.zeros((1,self.n))
        for i,(p,w) in enumerate(zip(measure.P,st.six(c))):
            h=st.hs[i];z=st.derivative(i,np.arange(len(st.x)),c)[:,:,1:3]
            L=load[i].reshape(-1,2,3)
            dr=np.einsum('pbij,pij->b',z,L)
            grad+=self.local(h,dr[None])
            H=p.H;rt=np.sqrt(np.linalg.det(H));iv=np.linalg.inv(H)
            v=np.array([np.log(H[0,0]/rt),H[0,1]/rt,np.log(p.density.mean())]);aval.append(v)
            R=np.diag([1/H[0,0],0.])-iv/2
            B=np.array([[0.,.5],[.5,0.]])/rt-H[0,1]*iv/(2*rt)
            jac=[]
            for K in (R,B,None):
                if K is None:T=(p.C@p.T)/p.density.mean()
                else:
                    M=p.D@K@p.D.swapaxes(-1,-2)
                    work=np.sum(M*p.C,axis=(-1,-2))
                    T=(work[...,None,None]*p.inverse-2*p.density[...,None,None]*(p.inverse@M@p.inverse))@p.T
                jac.append(np.einsum('pbij,pij->b',z,T.reshape(-1,2,3))/len(st.x))
            aj.append(jac)
        aval=np.asarray(aval)
        if target is None:target=(aval.max(0)+aval.min(0))/2
        if windows is None:windows=np.maximum(np.ptp(aval,axis=0)/2+3e-5,3e-5)
        for h,v,J in zip(st.hs,aval,aj):
            for k in range(3):
                for sign in (-1.,1.):
                    a=self.local(h,np.asarray(-sign*J[k])[None]);a[0,self.target+k]=sign*.002
                    self.scalar([windows[k]-sign*(v[k]-target[k])],a)
        self.scalar([2.5e-5],-grad)
        return target,windows
    def solve(self,tau):
        A=sp.coo_matrix((np.concatenate(self.dd),(np.concatenate(self.rr),np.concatenate(self.cc))),shape=(len(self.rhs),self.n)).tocsc()
        I=sp.eye(self.n,format='csc')
        upper=np.r_[np.full(self.first,.8),np.full(3*mat.SITES,.7),np.full(3,.8),.6,.08]
        lower=upper.copy();lower[-1]=min(tau,.18)
        AA=sp.vstack((A,I,-I),format='csc');b=np.r_[self.rhs,upper,lower]
        cfg=clarabel.DefaultSettings();cfg.max_iter=110;cfg.verbose=False;cfg.max_threads=1
        diag=np.r_[np.full(self.first,.0002),np.full(3*mat.SITES,.00010),np.full(3,.0002),.0003,.001]
        out=clarabel.DefaultSolver(sp.diags(diag,format='csc'),np.r_[np.zeros(self.n-1),1.],AA,b,
            self.cones+[clarabel.NonnegativeConeT(2*self.n)],cfg).solve()
        if str(out.status) not in ('Solved','AlmostSolved'):return None,dict(status=str(out.status))
        z=np.array(out.x)
        return (z[:self.first].reshape(mat.NT,-1,self.scene.coefficient.shape[-1])*self.sc,z[self.first:self.target].reshape(mat.NX,mat.NY,3)*mat.DH,z[self.target:self.diameter]*.002),dict(
            status=str(out.status),predicted=float(z[-1]),constraints=len(b),iterations=out.iterations)

def fit_center_grams(scene,q):
    inv=search.frame(scene.raw,scene.sites);fr=np.linalg.inv(inv)
    target=fr@(np.eye(2)+mat.symmetric(mat.Basis(scene.sites).field(q)[0]))@fr.swapaxes(1,2)
    controls=[];exact=[]
    for h in mat.TIME:
        W,r,f=scene.anchors(float(h));n,U,S=patch.frame(W)
        alpha=np.linalg.inv(W[:,1:3]@U)
        M=alpha@target@alpha.swapaxes(1,2);d=np.sqrt(np.linalg.det(M))
        K=(M+d[:,None,None]*np.eye(2))/np.sqrt(np.trace(M,axis1=1,axis2=2)+2*d)[:,None,None]
        E=K-np.eye(2);candidate=[]
        for i in range(len(r)):
            best=None
            for w in np.linspace(-.12,.12,17):
                R=np.array([[np.cos(w),-np.sin(w)],[np.sin(w),np.cos(w)]])
                A=R@K[i];z=A.T@S[i]@A-S[i]
                beta=r[i]**2*np.sum(z*S[i])/(.12+r[i]**2*np.sum(S[i]**2))
                value=np.sum((A-np.eye(2))**2)+.12*beta*beta+r[i]**2*np.sum((z-beta*S[i])**2)
                ctrl=np.array([E[i,0,0],E[i,0,1],E[i,1,1],beta-np.trace(E[i]),w])
                if best is None or value<best[0]:best=(value,ctrl)
            candidate.append(best[1])
        true=np.array(candidate)
        out=patch.ContactMap(W,true,r).apply(W)
        exact.append(float(np.max(abs(out[:,1:3]@out[:,1:3].swapaxes(1,2)-target))))
        controls.append(true/f[:,None])
    controls=np.array(controls)
    while scene.all_time_lipschitz(controls)>.75:controls*=.8
    return controls,max(exact)

def blank():
    return np.zeros((mat.NT,mat.NX,mat.NY,2))
def cloud(labels,base):
    dx,du=np.meshgrid(np.array([-.023,-.010,0,.010,.023]),np.array([-.073,-.029,0,.029,.073]),indexing='ij')
    off=np.stack((dx.ravel(),du.ravel()),axis=1)
    return np.unique(np.vstack((base,(labels[:,None,:]+off[None]).reshape(-1,2)%1)),axis=0)

def untouched_witness(st):
    """Two unmodified material jets give a lower bound for EVERY shared SPD.
    This is a numerical witness on the returned field at the named true labels.
    The source registration is held fixed, the physical control sizes are free.
    """
    nt,npnt=len(st.hs),len(st.x)
    margin=np.empty((nt,npnt));G=[]
    for i,(h,W) in enumerate(zip(st.hs,st.src)):
        anchor,r,_=st.scene.anchors(float(h))
        dist=np.linalg.norm(W[:,None,0,:]-anchor[None,:,0,:],axis=2)
        margin[i]=(dist-r[None]).min(axis=1)
        T=W[:,1:3]
        G.append(T@T.swapaxes(-1,-2))
    g=np.asarray(G)
    # A generalized positive eigenvalue ratio is unchanged by a common basis.
    chol=np.linalg.cholesky(g)
    whiten=np.linalg.inv(chol)
    best=np.full(npnt,-1.);pair=np.full((npnt,2),-1,dtype=int)
    for i in range(nt-1):
        for j in range(i+1,nt):
            ids=np.flatnonzero((margin[i]>1e-7)&(margin[j]>1e-7))
            if not len(ids):continue
            A=whiten[i,ids]@g[j,ids]@whiten[i,ids].swapaxes(1,2)
            d=(A[:,0,0]-A[:,1,1])*.5
            hi=(A[:,0,0]+A[:,1,1])*.5+np.hypot(d,(A[:,0,1]+A[:,1,0])*.5)
            lo=np.linalg.det(A)/hi
            score=np.maximum(np.log(hi),-np.log(lo))
            take=score>best[ids]
            use=ids[take];best[use]=score[take];pair[use]=[i,j]
    if best.max()<0:raise ArithmeticError('no jointly untouched labels')
    ind=int(np.argmax(best));i,j=pair[ind]
    C=whiten[i,ind]@g[j,ind]@whiten[i,ind].T
    value,vec=np.linalg.eigh(C)
    k=int(np.argmax(abs(np.log(value))))
    v=whiten[i,ind].T@vec[:,k];v/=np.linalg.norm(v)
    a,b=(float(v@g[t,ind]@v) for t in (i,j))
    actual=max(a/b,b/a)
    if abs(np.log(actual)-best[ind])>2e-8:raise ArithmeticError('pair certificate direction')
    summary=dict(material=st.x[ind].tolist(),phase=st.hs[pair[ind]].tolist(),
        margins=margin[[i,j],ind].tolist(),unit_material_direction=v.tolist(),
        directional_squared_lengths=[a,b],any_shared_spd_log_lower=.5*np.log(actual),
        any_shared_relative_gram_lower=(actual-1)/(actual+1),
        available_labels=int(np.sum(best>=0)))
    return summary,best,pair

def stats(w):
    p=w.H;s=np.sqrt(np.linalg.det(p))
    return [np.log(p[0,0]/s),p[0,1]/s,np.log(w.density.mean())]

def fd(scene,ge):
    j=len(ge.hs)//2;h=float(ge.hs[j]);Y=ge.src[j];X,r,f=scene.anchors(h)
    rng=np.random.default_rng(172911);a=rng.normal(size=(len(r),5))*.011*f[:,None]
    da=rng.normal(size=a.shape)*.012*f[:,None]
    m=patch.ContactMap(X,a,r);z=m.apply(Y,da);checks=[]
    for d in (.002,.0006,.0002):
        plus=patch.ContactMap(X,a+d*da,r).apply(Y);minus=patch.ContactMap(X,a-d*da,r).apply(Y)
        err=np.max(abs((plus-minus)/(2*d)-z),axis=(0,2)).tolist()
        checks.append([d,err])
    cert=patch.inspect_centers(X,a)
    if cert['full_world_shape']>1e-8 or cert['normal']>1e-9 or cert['position']>1e-10 or max(checks[-1][1])>6e-6:
        raise ArithmeticError(str([cert,checks]))
    return cert,checks

def main():
    start=time.monotonic()
    scene=Scene();k=len(scene.sites)
    a=scene.coefficient.copy();q=scene.q.copy();target=windows=None
    train=Samples(scene,np.linspace(0.,.7,17),chart.grid(65,27))
    measure=Samples(scene,train.hs,chart.grid(55,27))
    smallgeo=Samples(scene,train.hs,cloud(scene.sites,chart.grid(96,39)))
    held=Samples(scene,np.linspace(0.,.7,41),chart.grid(95,41)+[.167/95,.091/41])
    heldgeo=Samples(scene,held.hs,cloud(scene.sites,chart.grid(135,49)))
    heldmeas=Samples(scene,held.hs,chart.grid(93,47))
    fine=Samples(scene,np.linspace(0.,.7,81),(chart.grid(113,47)+[.313/113,.411/47])%1)
    untouched,per_label,pair_labels=untouched_witness(fine)
    numerical,check=fd(scene,smallgeo)
    old=act.geo(heldgeo.six(a));geo=old
    hm,shift=periodic_measure(heldmeas,a,93,47,scene.initial_shift);den=hm.price(mat.TIME,shift,12,40);den0=den
    keep_area=np.ptp([stats(p) for p in hm.P],axis=0)
    base_score=fine.tensor(a,q);centers=search.peaks(fine,base_score,18)
    zz,vv,bb=search.refine(scene.raw,scene,blank(),q,centers)
    contacts=np.unique(np.vstack((scene.extrema,zz)),axis=0)
    first_peak=max(float(base_score.max()),float(vv.max()));peak=first_peak
    initial_mark=mat.mark(scene,blank())[0];history=[];logs=[]
    controls,center_fit_error=fit_center_grams(scene,q);seed_trials=[]
    for scale in (1.,.52,.25,.115,.052,.021):
        ac=scale*controls;scene.coefficient=ac
        gg=act.geo(heldgeo.six(ac));dd,ss=periodic_measure(heldmeas,ac,93,47,shift,den)
        den_s=dd.price(mat.TIME,ss,12,40)
        mm=mat.mark(scene,blank())[0]
        rough=float(held.tensor(ac,q).max())
        seed_trials.append(dict(scale=scale,held_log=rough,geometry=gg,density=den_s,mark=mm))
        if (rough>=peak-1e-6 or parent.gap(gg)<min(.0007,parent.gap(geo)-.00002) or
                mm<.3*gg['diameters'][0] or gg['diameters'][1]<=gg['diameters'][0] or
                np.any(np.ptp([stats(p) for p in dd.P],axis=0)>keep_area+6e-5) or
                den_s['value']>den['value']+3e-6 or den_s['peak_true_mesh_log_range']>den['peak_true_mesh_log_range']+.00012):continue
        f=fine.tensor(ac,q);zz,vals,_=search.refine(scene.raw,scene,blank(),q,search.peaks(fine,f,18))
        costs=max(rough,float(f.max()),float(vals.max()),float(search.scattered(scene.raw,scene,blank(),q,contacts).max()))
        if costs<peak-1e-6:
            a,geo,den,shift,peak=ac,gg,den_s,ss,costs
            contacts=np.unique(np.vstack((contacts,zz)),axis=0)
            history.append(np.r_[a.ravel(),q.ravel()]);seed_trials[-1]['accepted_actual_peak']=peak;break
    scene.coefficient=a
    print('INITIAL',k,first_peak,geo,den,numerical,check,flush=True)
    for iteration in range(5):
        if iteration and time.monotonic()-start>5500:break
        hot=Samples(scene,np.unique(contacts[:,0]),np.unique(contacts[:,1:],axis=0))
        training=train.tensor(a,q);held_res=held.tensor(a,q);extreme=hot.tensor(a,q)
        peak=max(peak,float(held_res.max()),float(extreme.max()))
        cones=Cones(scene)
        for st,rs,nr in ((train,training,310),(held,held_res,150),(hot,extreme,200)):
            cones.metric_rows(st,a,q,peak,st.select_seeds(rs,nr))
        radius=.1*geo['diameters'][0]+max(0.,min(.00085,parent.gap(geo)-.00012))
        cones.rolling(smallgeo,a,radius,geo['diameters'][0]);target,windows=cones.integral_rows(measure,a,55,27,shift,target,windows)
        step,detail=cones.solve(peak)
        rec=dict(index=iteration,enter=peak,solver=detail,attempts=[],accepted=0.);logs.append(rec)
        if step is None:break
        da,dq,dtarget=step
        before=len(contacts)
        for scale in (1.,.55,.3,.16,.08,.035,.012):
            ac=a+scale*da;qc=np.rint(mat.Q*(q+scale*dq))/mat.Q
            if mat.positive_metric(qc)<=0 or scene.all_time_lipschitz(ac)>=.92:continue
            scene.coefficient=ac
            cheap=max(float(held.tensor(ac,qc).max()),float(hot.tensor(ac,qc).max()))
            if cheap>=peak-1e-6:
                rec['attempts'].append([scale,'registered tensor',cheap]);continue
            gg=act.geo(heldgeo.six(ac));gap=parent.gap(gg);oldgap=parent.gap(geo)
            needed=min(.0007,oldgap-.00002) if oldgap>0 else oldgap+min(.0002,-.1*oldgap)
            mark=mat.mark(scene,blank())[0]
            if gap<needed or mark<.3*gg['diameters'][0] or gg['diameters'][1]<=gg['diameters'][0]:
                rec['attempts'].append([scale,'complete shell',gap,mark]);continue
            mm,sh=periodic_measure(heldmeas,ac,93,47,shift,den)
            sp=np.ptp([stats(p) for p in mm.P],axis=0)
            dd=mm.price(mat.TIME,sh,12,40)
            if (np.any(sp>keep_area+6e-5) or dd['value']>den['value']+3e-6 or
                    dd['peak_true_mesh_log_range']>den['peak_true_mesh_log_range']+.00012):
                rec['attempts'].append([scale,'density and periods',sp.tolist(),dd]);continue
            f=fine.tensor(ac,qc);x=search.peaks(fine,f,18)
            sites,vs,levels=search.refine(scene.raw,scene,blank(),qc,x)
            value=max(cheap,float(f.max()),float(vs.max()))
            if value>=peak-1e-6:
                j=int(np.argmax(vs));contacts=np.unique(np.vstack((contacts,sites[j])),axis=0)
                rec['attempts'].append([scale,'new material-time station',value,sites[j].tolist()]);continue
            a,q,target,shift,geo,den,peak=ac,qc,target+scale*dtarget,sh,gg,dd,value
            contacts=np.unique(np.vstack((contacts,sites)),axis=0)
            history.append(np.r_[a.ravel(),q.ravel()]);rec['accepted']=scale;rec['actual_peak']=value;break
        scene.coefficient=a
        print('STEP',iteration,rec,geo,den,flush=True)
        if not rec['accepted'] and len(contacts)==before:break
    hh=np.linspace(0.,.7,65)
    gd=Samples(scene,hh,cloud(scene.sites,chart.grid(166,55)))
    ag=act.geo(gd.six(a));md=Samples(scene,hh,chart.grid(115,55));mu,sb=periodic_measure(md,a,115,55,shift)
    density=[mu.price(mat.TIME,sb,i,j) for i,j in ((6,24),(12,40),(20,48),(28,64))]
    xx=chart.grid(96,32);ht=np.linspace(0.,.7,57)
    out=np.array([scene.six(h,xx).reshape(96,32,6,3) for h in ht])
    ref=np.linalg.inv(search.frame(scene.raw,xx))
    H=ref@(np.eye(2)+mat.symmetric(mat.Basis(xx).field(q)[0]))@ref.swapaxes(1,2)
    cc=[]
    for h in hh:
        W,r,f=scene.anchors(float(h));cc.append(patch.inspect_centers(W,mat.at(a,h)*f[:,None]))
    final_mark,pair=mat.mark(scene,blank())
    result=dict(shared_metric_lower_on_unchanged_labels=untouched,centers=k,exact_target_fit_error_at_anchors=center_fit_error,price_of_analytic_anchor_target=seed_trials,nonzero_validation=numerical,six_direction_fd=check,initial_peak=first_peak,
        selected_peak=peak,held81_peak=float(fine.tensor(a,q).max()),initial_held_geometry=old,final_held_geometry=geo,
        independent_65_geometry=ag,independent_65_margin=parent.gap(ag),initial_positive_density=den0,final_positive_density=den,
        independent_four_bandwidths=density,period_area_spans=np.ptp([stats(p) for p in mu.P],axis=0).tolist(),
        initial_mark=initial_mark,final_mark=final_mark,pair=pair,accepted=len(history),nonzero_world_amplitude=float(abs(a).max()),
        all_time_ambient_lipschitz_envelope=scene.all_time_lipschitz(a),
        maximum_anchor_errors={k:float(max(v[k] for v in cc)) for k in ('position','normal','full_world_shape','changed_gram')})
    np.savez_compressed('whole-torus-after-focal-preserving-contact-field-updates.npz',six=out,phase=ht,
        untouched_material=fine.x,untouched_time=fine.hs,untouched_log_pair_diameter=per_label,untouched_time_pair=pair_labels,
        material_sites=scene.sites,contact_controls=a,time_knots=mat.TIME,common_coeff=np.rint(mat.Q*q).astype(np.int64),
        unit=mat.Q,common_metric=H.reshape(96,32,2,2),history=np.asarray(history),time_material_extrema=contacts)
    with open('true-complete-shell-tensor-and-moving-contact-shape-response.json','w') as f:json.dump(dict(summary=result,iterations=logs),f)
    print('RESULT '+json.dumps(result,separators=(',',':')))
if __name__=='__main__':main()
