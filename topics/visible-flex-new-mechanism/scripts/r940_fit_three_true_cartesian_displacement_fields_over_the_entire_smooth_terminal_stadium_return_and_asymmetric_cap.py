"""Fit three actual Cartesian displacement functions on the whole fixed material metric."""
from pathlib import Path
import json
import numpy as np
from scipy.interpolate import BPoly
from scipy.optimize import minimize
from scipy.signal import resample
from scipy.spatial import cKDTree
import harmonic as h
from harmonic import surf,dot,cap

R=.94634
SUP=.955
SCALE=np.sqrt(1000001/999999)
def norm(a):return np.linalg.norm(a,axis=-1)
def unit(a):return a/np.maximum(norm(a)[...,None],1.e-12)
def jets_to_native(F,J):
    N=surf.unpack(J);T=J[:,1:3]
    A=np.linalg.inv(np.linalg.cholesky(T@T.transpose(0,2,1)))
    A[:,1]*=np.sign(dot(np.cross((A@T)[:,0],(A@T)[:,1]),N))[:,None]
    inv=np.linalg.inv(A);E=A@T;conn=J[:,3:]@E.transpose(0,2,1)
    H=F[:,[3,4,4,5]].reshape(-1,2,2,3)
    hh=np.einsum('nia,njb,nabc->nijc',inv,inv,H,optimize=True)[:,[0,0,1],[0,1,1]]+conn@F[:,1:3]
    return np.concatenate((F[:,:1],inv@F[:,1:3],hh),axis=1)
def actual_at_labels(data,count):
    # Evaluate the full retained Fourier field at the new material labels.
    # A direct scipy downsample would first remove its high harmonics.
    common=int(np.lcm(len(data),count))
    return resample(data,common,axis=0)[::common//count]
def complete_rim(ref,base,initial):
    ns=len(ref.s);ny=len(ref.y)
    actual=actual_at_labels(ref.hard.j,ns)
    old=jets_to_native(base[:ns],ref.raw[0]);delta=actual-old
    def ds(v,k):
        om=2j*np.pi*np.fft.fftfreq(ns,d=cap.PERIOD/ns);om[ns//2]=0
        return np.fft.ifft(np.fft.fft(v,axis=0)*(om**k)[:,None],axis=0).real
    edges=np.r_[ref.s,cap.PERIOD]
    coef=[]
    for X,DX,D2 in ((delta[:,0],delta[:,2],delta[:,5]),(delta[:,1],delta[:,4],ds(delta[:,1],2)),
                    (delta[:,3],ds(delta[:,3],1),ds(delta[:,3],2))):
        n=np.stack((X,DX,D2),axis=1)
        coef.append(BPoly.from_derivatives(edges,np.concatenate((n,n[:1]))))
    T=ref.y[:,None,None]-.30
    vals=[]
    for k in range(3):
        A,B,C=[d(ref.s,nu=k)[None] for d in coef]
        vals.append((A+T*B+T*T*C/2,B+T*C,np.broadcast_to(C,(ny,ns,3))))
    z=np.clip(T/.24,0,1)
    u=1-z**3*(10-15*z+6*z*z);v=-30*z*z*(1-z)**2/.24;w=-60*z*(1-z)*(1-2*z)/.24**2
    X,Xy,Xyy=vals[0];Xs,Xys,_=vals[1];Xss=vals[2][0]
    extra=np.stack((u*X,u*Xy+v*X,u*Xs,u*Xyy+2*v*Xy+w*X,u*Xys+v*Xs,u*Xss),axis=2).reshape(-1,6,3)
    J=ref.raw.reshape(-1,6,3);N=surf.unpack(J)
    add=np.stack([surf.covariant(J,N,extra[:,:,i])[2] for i in range(3)],axis=2)
    F=base.copy();F[:len(add)]+=add
    new=jets_to_native(F[:ns],ref.raw[0])
    return F,dict(before=norm(delta).max(axis=0).tolist(),after=norm(new-actual).max(axis=0).tolist(),
                  initial_control=norm(jets_to_native(initial[:ns],ref.raw[0])-ref.raw[0]).max(axis=0).tolist())

def signed_area(F):
    cr=np.cross(F[:,1],F[:,2]);return dot(F[:,0],cr),norm(cr)
def vals(F):
    X=F[:,0];T=F[:,1:3];G=T@T.transpose(0,2,1)
    cr=np.cross(T[:,0],T[:,1]);ar=norm(cr);N=cr/np.maximum(ar[:,None],1.e-12)
    K=np.einsum('nai,ni->na',F[:,3:],N)
    B=K[:,[0,1,1,2]].reshape(-1,2,2)
    return X,T,G,N,ar,B

def indices(ref,spacing):
    nr,n=ref.raw.shape[:2];ncap=len(ref.alpha)*n
    sx=6 if spacing>.13 else 4;sy=5 if sx==6 else 4
    I=np.arange(nr*n).reshape(nr,n)[::sy,::sx].ravel()
    A=nr*n+np.arange(ncap).reshape(-1,n)[::3,::sx].ravel()
    cut=np.flatnonzero(ref.labels==2)[::2];pole=np.flatnonzero(ref.labels==3)[::4]
    return np.unique(np.r_[I,A,cut,pole,np.arange(n),np.flatnonzero(ref.labels==3)[len(np.flatnonzero(ref.labels==3))//2]])
def chains():
    data=json.loads(Path('cert/exact-material-edges-and-prescribed-radii.json').read_text())
    entries={}
    for branch in data.values():
        for p,q,c in zip(branch['nodes'],branch['nodes'][1:],branch['edges']):
            # Each route of this study stays on the upper free chart.
            if min(p['source'],q['source'])<0:continue
            i,j=sorted((p['source'],q['source']))
            U=(c['physical_upper']+1.e-12)*SCALE
            entries[(i,j)]=min(entries.get((i,j),np.inf),U)
    return np.array(list(entries),int),np.array(list(entries.values()))

def scatter(dst,idx,v):
    for k in range(3):dst[:,k]+=np.bincount(idx,weights=v[:,k],minlength=len(dst))

def ball_pairs(X,N):
    sets=[(cKDTree(X),X+R*N),(cKDTree(X),X-R*N),(cKDTree(X-R*N),X+R*N)]
    ps=[];ids=np.arange(len(X))
    for tree,src in sets:
        ii=tree.query(src,k=4)[1].reshape(-1)
        p=np.sort(np.c_[np.repeat(ids,4),ii],axis=1);ps.append(p[p[:,0]!=p[:,1]])
    return np.unique(np.vstack(ps),axis=0)

class Stage:
    def __init__(self,ref,xi,bound,base,spacing,path,limit,old):
        self.ref=ref;self.xi=xi;self.bound=bound;self.spacing=spacing
        self.ids=np.unique(np.r_[indices(ref,spacing),path.ravel()])
        ids=self.ids;self.labels=ref.labels[ids];self.path=np.searchsorted(ids,path);self.upper=limit
        self.B=h.Basis(xi[ids],ref.table[ids,21:27],spacing,bound);self.base=base[ids].copy()
        self.w=np.zeros(len(ids))
        for k,z in enumerate([.38,.34,.22,.06]):
            mask=self.labels==k;self.w[mask]=z/mask.sum()
        self.w=(self.w+.25/len(ids))/1.25
        # Scale in the physical six-jet norm on the whole common metric.
        row=np.sum([np.array(M.power(2).T@self.w).ravel()*w for M,w in zip(self.B.op,[.05,1,1,.07,.14,.07])],axis=0)
        self.pr=1/np.sqrt(np.maximum(row,np.quantile(row[row>0],.12)*.3))
        self.base+=old[ids]
        initial_E=ref.table[ids,3:9].reshape(-1,2,3)
        self.g0=initial_E@initial_E.transpose(0,2,1)
        self.wh=np.linalg.inv(np.linalg.cholesky(self.g0))
        D,A=signed_area(base[ids])
        self.minimum_D=np.minimum(.10,.20*D);self.minimum_A=np.minimum(.07,.20*A)
        self.hard=ref.hard.j[::max(1,len(ref.hard.j)//128)]
        self.H=np.vstack((self.hard[:,0],-self.hard[:,0]))
        hn=surf.unpack(self.hard);self.HN=np.vstack((hn,-hn))
        self.sample=np.arange(0,len(ids),3)
        self.pole=np.argmin(norm(xi[ids,0]))
        self.size=self.B.dim*3
    def coeff(self,v):return self.pr[:,None]*v.reshape(-1,3)
    def field(self,v):return self.base+self.B.apply(self.coeff(v))
    def pairset(self,v):
        X,_,_,N,_,_=vals(self.field(v))
        sample=self.sample
        Y=np.vstack((X[sample],-X[sample],self.H));n=np.vstack((N[sample],-N[sample],self.HN))
        self.pairs=ball_pairs(Y,n)
        self.pairs=self.pairs[self.pairs[:,0]<2*len(sample)]
    def objective(self,v,return_data=False):
        F=self.field(v);X,T,G,N,ar,B=vals(F)
        K=self.wh@(G-self.g0)@self.wh.transpose(0,2,1)
        signed=dot(X,np.cross(T[:,0],T[:,1]))
        if not return_data and (np.min(signed-self.minimum_D)<=0 or np.min(ar-self.minimum_A)<=0):
            # Keep every accepted physical trial in the positive area and orientation component.
            # A decrease from a feasible start can never accept this exterior value.
            d=np.minimum(signed-self.minimum_D,0.);b=np.minimum(ar-self.minimum_A,0.)
            vv=1.e7+np.sum(d*d+b*b);gg=np.zeros_like(F)
            gg[:,0]=2*d[:,None]*np.cross(T[:,0],T[:,1])
            gcr=2*(d[:,None]*X+b[:,None]*N)
            gg[:,1]=np.cross(T[:,1],gcr);gg[:,2]=np.cross(gcr,T[:,0])
            grad=np.sum([M.T@gg[:,k] for k,M in enumerate(self.B.op)],axis=0)*self.pr[:,None]
            return vv,grad.ravel()
        dest=np.zeros_like(F);gN=np.zeros_like(N);gG=np.zeros_like(G);gB=np.zeros_like(B);w=self.w
        value=.5*np.einsum('n,nij,nij->',w,K,K)
        gG+=self.wh.transpose(0,2,1)@(w[:,None,None]*K)@self.wh
        # The convex log barrier lies above its zero extension at the threshold.
        ratio=np.maximum((signed-self.minimum_D)/.40,1.e-9)
        yes=ratio<1
        value+=.26*np.sum(w[yes]*(-np.log(ratio[yes])+ratio[yes]-1))
        mult=.26*w*np.where(yes,1-1/ratio,0)/.40
        crossT=np.cross(T[:,0],T[:,1])
        dest[:,0]+=mult[:,None]*crossT
        dest[:,1]+=mult[:,None]*np.cross(T[:,1],X)
        dest[:,2]+=mult[:,None]*np.cross(X,T[:,0])
        # Negative eigenvalues of the two actual focal matrices, and positive
        # outward second form on the convex cap, contribute through actual Y.
        def cone(A,weight):
            e,Q=np.linalg.eigh(A);e=np.minimum(e,0)
            return .5*np.sum(weight[:,None]*e*e),(Q*(weight[:,None]*e)[:,None,:])@Q.transpose(0,2,1)
        for sign in (-1,1):
            add,C=cone(G+sign*R*B,.8*w);value+=add;gG+=C;gB+=sign*R*C
        add,C=cone(-B,.25*w*(self.labels>0));value+=add;gB-=C
        sup=dot(X,N);neg=np.minimum(sup-SUP,0)
        value+=.7*np.sum(w*neg*neg);dest[:,0]+=1.4*(w*neg)[:,None]*N;gN+=1.4*(w*neg)[:,None]*X
        delta=np.maximum(norm(X[self.pole])-3.796,0.);value+=.12*delta**2
        dest[self.pole,0]+=.24*delta*unit(X[self.pole][None])[0]
        i,j=self.path.T;q=X[j]-X[i];D=norm(q);ec=np.maximum(D/self.upper-1,0)
        pp=.3*ec/(len(i)*self.upper)
        value+=.15*np.mean(ec*ec);g=pp[:,None]*unit(q)
        scatter(dest[:,0],i,-g);scatter(dest[:,0],j,g)
        Y=np.vstack((X[self.sample],-X[self.sample],self.H));nor=np.vstack((N[self.sample],-N[self.sample],self.HN))
        yc=np.zeros_like(Y);nc=np.zeros_like(Y);i,j=self.pairs.T
        delta=Y[j]-Y[i];nn=nor[i];mm=nor[j]
        sq=dot(delta,delta);a=dot(delta,nn);b=dot(delta,mm)
        # Fixed dimensional scaling for the signed squared ball gaps.
        # This term acts on the active true pairs, not on virtual shape data.
        gaps=[]
        for turn in (0,1,2):
            if turn==0:
                gap=2*R*np.abs(a)-sq;coef=2*R*np.sign(a)[:,None];dd=coef*nn-2*delta;dn=coef*delta;dm=0*delta
            elif turn==1:
                gap=2*R*np.abs(b)-sq;coef=2*R*np.sign(b)[:,None];dd=coef*mm-2*delta;dn=0*delta;dm=coef*delta
            else:
                diff=nn-mm;gap=R**2*dot(diff,diff)+2*R*np.abs(a+b)-sq;coef=2*R*np.sign(a+b)[:,None]
                dd=coef*(nn+mm)-2*delta;dn=2*R**2*diff+coef*delta;dm=-2*R**2*diff+coef*delta
            positive=np.maximum(gap,0.);price=.7*positive/max(1,len(gap))
            value+=.35*np.mean(positive**2)
            scatter(yc,i,-price[:,None]*dd);scatter(yc,j,price[:,None]*dd)
            scatter(nc,i,price[:,None]*dn);scatter(nc,j,price[:,None]*dm)
            gaps.append(float(np.max(positive)))
        m=len(self.sample)
        dest[self.sample,0]+=yc[:m]-yc[m:2*m];gN[self.sample]+=nc[:m]-nc[m:2*m]
        coef=gB[:,[0,0,1],[0,1,1]];coef[:,1]*=2
        dest[:,3:]+=coef[:,:,None]*N[:,None];gN+=np.einsum('na,nai->ni',coef,F[:,3:])
        dest[:,1:3]+=2*gG@T
        rc=(gN-N*dot(gN,N)[:,None])/np.maximum(ar[:,None],1.e-12)
        dest[:,1]+=np.cross(T[:,1],rc);dest[:,2]+=np.cross(rc,T[:,0])
        grad=np.sum([M.T@dest[:,k] for k,M in enumerate(self.B.op)],axis=0)*self.pr[:,None]
        if return_data:return dict(objective=float(value),work_G=float(np.max(np.abs(np.linalg.eigvalsh(K)))),
            support=float(sup.min()),angular_edge_max=float(ec.max()),pole_radius=float(norm(X[self.pole])),
            active_squared_ball_excess=gaps,minimum_area=float(ar.min()))
        return value,grad.ravel()

def full_summary(F,labels,g0):
    X,T,G,N,ar,B=vals(F)
    W=np.linalg.inv(np.linalg.cholesky(G));k=np.linalg.eigvalsh(W@B@W.transpose(0,2,1));W0=np.linalg.inv(np.linalg.cholesky(g0));g=np.max(abs(np.linalg.eigvalsh(W0@(G-g0)@W0.transpose(0,2,1))),axis=1)
    sup=dot(X,N);caperr=np.linalg.eigvalsh(B)[:,-1]
    out={}
    for i in range(4):
        mask=labels==i
        out[str(i)]=dict(count=int(sum(mask)),gram=float(g[mask].max()),curvature=float(np.max(abs(k[mask]))),
            min_support=float(sup[mask].min()),positive_outward_II=float(np.max(caperr[mask])))
    return out
def main():
    out=Path('out');out.mkdir(exist_ok=True);ref=surf.Reference(.95)
    original,xi,_,_=h.reference_fields(ref,None,'reference')
    arc=h.Boundary(ref.raw[0],ref.hard.j);parent=np.load('scalars/original.npz')
    base,edge=complete_rim(ref,parent['six'],original)
    path,L=chains();old=np.zeros_like(base)
    belt=np.load('actual-hard.npz')['jets'];om=2j*np.pi*np.fft.fftfreq(belt.shape[1],d=cap.PERIOD/belt.shape[1])
    hard=np.fft.ifft(np.fft.fft(belt[::max(1,len(belt)//8)],axis=1)*np.exp(.32*om)[None,:,None,None],axis=1).real[:,::16]
    sample=np.r_[np.flatnonzero(ref.labels==0)[::10],np.flatnonzero(ref.labels==1)[::3],np.flatnonzero(ref.labels==2)[::2],np.flatnonzero(ref.labels==3)]
    E=original[:,1:3];g0=E@E.transpose(0,2,1);d0,a0=signed_area(base)
    dlo=np.minimum(.10,.20*d0);alo=np.minimum(.07,.20*a0)
    if min(dlo)<=0 or min(alo)<=0:raise ValueError('initial reference embedding leaves radial chart')
    info=dict(initial=full_summary(original,ref.labels,g0),old_world=full_summary(parent['six'],ref.labels,g0),
            repaired_base=full_summary(base,ref.labels,g0),true_native_rim=edge)
    (out/'physical-complete-vector-fit.json').write_text(json.dumps(info,indent=2))
    print('EXACT_BASE_AND_HARD_SIX_JET_CONTROL',json.dumps(info),flush=True)
    for spc in (.18,.115):
        st=Stage(ref,xi,arc,base,spc,path,L,old);v=np.zeros(st.size);hist=[]
        previous_update=np.zeros_like(base)
        for sub in range(3):
            st.pairset(v)
            val,g=st.objective(v)
            d=np.random.default_rng(57+sub).standard_normal(len(v));d/=norm(d);eps=2.e-6
            fd=(st.objective(v+eps*d)[0]-st.objective(v-eps*d)[0])/(2*eps)
            if abs(fd-g@d)>2.e-5*(1+abs(fd)):raise ValueError(('true world differential',fd,g@d))
            opt=minimize(st.objective,v,jac=True,method='L-BFGS-B',options=dict(maxiter=60,maxcor=16,maxls=28,ftol=2.e-12,gtol=1.e-8))
            candidate=np.empty_like(base)
            for ids in np.array_split(np.arange(len(ref.labels)),36):
                bs=h.Basis(xi[ids],ref.table[ids,21:27],spc,arc)
                candidate[ids]=bs.apply(st.coeff(opt.x))
            step=1.
            for attempt in range(30):
                trial=previous_update+step*(candidate-previous_update)
                Dtrial,Atrial=signed_area(base+old+trial)
                if min(Dtrial-dlo)>0 and min(Atrial-alo)>0:break
                step/=2
            else:step=0.;trial=previous_update
            v=v+step*(opt.x-v);previous_update=trial.copy();st.pairset(v)
            row=st.objective(v,True);row.update(iterations=int(opt.nit),gradient_error=float(abs(fd-g@d)),
                all_label_acceptance=step,minimum_all_signed=float(np.min(Dtrial)),minimum_all_area=float(np.min(Atrial)))
            np.savez_compressed(out/('accepted-substep-'+str(spc)+'-'+str(sub)+'.npz'),
                coefficients=st.coeff(v),centers=st.B.cen,held_signed_min=row['minimum_all_signed'])
            hist.append(row);print('TRUE_SMOOTH_XYZ_DESCENT',spc,sub,json.dumps(row),flush=True)
        coeff=st.coeff(v)
        np.savez_compressed(out/('accepted-vector-coefficients-'+str(spc)+'.npz'),coefficients=coeff,centers=st.B.cen,
            spacing=spc,material_indices=st.ids,active_position_pairs=st.path,path_upper=st.upper)
        old+=previous_update
        F=base+old;X,_,_,N,_,_=vals(F)
        pick=np.r_[X[sample],hard[:,:,0].reshape(-1,3)]
        nr=np.r_[N[sample],surf.unpack(hard.reshape(-1,6,3))]
        balls=surf.pair_gates(pick,nr,R)
        full=full_summary(F,ref.labels,g0)
        hard_final=norm(jets_to_native(F[:len(ref.s)],ref.raw[0])-actual_at_labels(ref.hard.j,len(ref.s))).max(axis=0)
        summary=dict(work=hist,all=full,balls=balls,rim=hard_final.tolist(),controls=int(st.size),training=int(len(st.ids)))
        print('WHOLE_SMOOTH_XYZ_TRUE_GEOMETRY',spc,json.dumps(summary),flush=True)
        tag=str(spc)
        np.savez_compressed(out/('complete-actual-world-vector-displacement-'+tag+'.npz'),six=F,N=N,
            field_coefficients=coeff,centers=st.B.cen,spacing=spc,labels=ref.labels,work_indices=st.ids,
            cumulative_displacement=old,actual_native_hard_six=jets_to_native(F[:len(ref.s)],ref.raw[0]))
        info[tag]=summary;(out/'physical-complete-vector-fit.json').write_text(json.dumps(info,indent=2))
if __name__=='__main__':main()
