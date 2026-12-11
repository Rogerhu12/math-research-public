"""Fit one integrable physical contraction field to the complete returned torus and its fixed initial tensor."""
import numpy as np
from compact_torus_null_curve import NullSection
from compact_torus_null_curve import frames,complex_curve
import itertools
import math
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from all_time_null_curve_cones import invroot,harmonic
from full_normal_chord_prices import chords
import hashlib
from types import SimpleNamespace
import json
from pathlib import Path
from flint import arb,ctx
import actual_common_quadratic_torus as original
from true_associated_mixture_parent import ID,ZIP
from joint_period_physical_torus_step import points,unique_rows,report,distances
from affine_conformal_rows import Periods


def weights_at(nodes,t):
    j=int(np.clip(np.searchsorted(nodes,t,side='right')-1,0,len(nodes)-2))
    u=float(np.clip((t-nodes[j])/(nodes[j+1]-nodes[j]),0.,1.))
    u=u*u*(3.-2.*u)
    return j,u


class Section:
    selected=NullSection.selected

    def __init__(self,W,t,q,old,oldmode,amp,library):
        base=W.field(t,q,oldmode)
        self.raw=base.selected(old)
        self.m=len(W.labels)*len(library)
        self.parts=[]
        connection=None
        if np.any(old):
            _,T,n,N=base.raw
            b=-(T@N.swapaxes(1,2)+N@T.swapaxes(1,2))*.5
            jets=b[:,:,:,None]*n[:,None,None,:]
            for k,ix,val,dv,hh in base.parts:
                if old[k]:jets[ix]+=old[k]*hh
            U=self.raw[1]
            connection=np.einsum('nijc,nkc->nijk',jets,np.linalg.solve(U@U.swapaxes(1,2),U))
        self.connection=connection
        for m,mode in enumerate(library):
            f=base if mode==oldmode else W.field(t,q,mode)
            groups={}
            for k,ix,v,du,h in f.parts:
                if not amp[k]:continue
                j=k//W.group
                if j not in groups:groups[j]=[ix,np.zeros_like(v),np.zeros_like(du),np.zeros_like(h)]
                block=groups[j]
                block[1]+=amp[k]*v;block[2]+=amp[k]*du;block[3]+=amp[k]*h
            for j,(ix,v,du,h) in groups.items():
                if connection is not None:h-=np.einsum('nijk,nkc->nijc',connection[ix],du)
                self.parts.append((j*len(library)+m,ix,v,du,h))


class TimeSection:
    def __init__(self,f,nodes,t):
        self.f=f
        self.j,self.h=weights_at(nodes,t)

    def selected(self,x):
        x=x.reshape(-1,self.f.m)
        return self.f.selected((1.-self.h)*x[self.j]+self.h*x[self.j+1])


class World:
    def __init__(self,W,old,oldmode,amp,nodes,centered):
        self.W=W;self.A=W.A
        self.old=old;self.mode=oldmode;self.amp=amp;self.nodes=nodes
        self.library=(0,1,3,4)
        self.centered=centered
        self.first=len(W.labels)*len(self.library)
        self.dim=self.first+15*len(centered.centers)

    def local(self,t,q):
        f=Section(self.W,t,q,self.old,self.mode,self.amp,self.library)
        offset=f.m;f.m=self.dim
        self.centered.add(f,t,q,offset,self.old,self)
        return f

    def field(self,t,q,mode=0):
        return TimeSection(self.local(t,q),self.nodes,t)


def focal_ratio(G,H):
    e,E=np.linalg.eigh((G+G.swapaxes(1,2))*.5)
    v=E[:,:,0].copy();value=np.full(len(G),np.inf);bound=value.copy()
    good=e[:,0]>0
    if not np.any(good):return v,value,bound
    S=(E[good]*e[good,None,:]**-.5)@E[good].swapaxes(1,2)
    K=np.einsum('nai,nabx,nbj->nijx',S,H[good],S,optimize=True)
    a=(K[:,0,0]+K[:,1,1])*.5
    B=np.stack(((K[:,0,0]-K[:,1,1])*.5,(K[:,0,1]+K[:,1,0])*.5),axis=1)
    M=B@B.swapaxes(1,2);mu,U=np.linalg.eigh(M)
    h=np.einsum('nji,njx,nx->ni',U,B,a,optimize=True)
    gap=np.maximum(0.,mu[:,1]-mu[:,0])
    lo=np.zeros(len(gap));hi=np.hypot(h[:,0],h[:,1])
    def div(x,y):
        return np.divide(x,y,out=np.zeros_like(y),where=y>0)
    for _ in range(38):
        m=(lo+hi)*.5
        high=np.hypot(div(h[:,0],gap+m),div(h[:,1],m))>1
        lo=np.where(high,m,lo);hi=np.where(high,hi,m)
    y0=np.clip(div(h[:,0],gap+hi),-1.,1.)
    y1=np.copysign(np.sqrt(np.maximum(0.,1.-y0*y0)),h[:,1])
    y=np.einsum('nij,nj->ni',U,np.stack((y0,y1),axis=1))
    theta=.5*np.arctan2(y[:,1],y[:,0])
    u=np.einsum('nij,nj->ni',S,np.stack((np.cos(theta),np.sin(theta)),axis=1))
    v[good]=u/np.linalg.norm(u,axis=1)[:,None]
    value[good]=np.linalg.norm(a+np.einsum('ni,nix->nx',y,B),axis=1)
    bound[good]=np.sqrt(np.maximum(0.,np.sum(a*a,axis=1)+mu[:,1]+hi+
             h[:,0]*div(h[:,0],gap+hi)+h[:,1]*div(h[:,1],hi)))
    return v,value,bound


def delta(x,c):
    return (x-c+.5)%1.-.5


class Centered:
    def __init__(self,A,contacts,scale):
        centers=[]
        radii=[]
        for p in contacts:
            p=np.asarray(p)%1.
            dist=np.linalg.norm(delta(np.asarray(A.protected),p),axis=1)
            same=np.all(np.asarray(A.protected)%1.==p,axis=1)
            positive=dist[~same]
            gap=np.min(positive,initial=1.)
            if centers and np.min(np.linalg.norm(delta(np.asarray(centers),p),axis=1))<.052:continue
            r=min(.047,.41*gap)
            if r<.0002:continue
            centers.append(p.copy());radii.append(r)
            if len(centers)>=10:break
        self.centers=np.asarray(centers).reshape(-1,2)
        if len(centers)>1:
            gaps=np.linalg.norm(delta(self.centers[:,None],self.centers[None,:]),axis=2)
            np.fill_diagonal(gaps,np.inf)
            radii=np.minimum(radii,.41*gaps.min(1))
        self.radii=np.asarray(radii)
        self.scale=scale
        self.frame_cache={}
        self.A=A

    def add(self,section,t,q,offset,old,base):
        if not len(self.centers):return
        if t not in self.frame_cache:
            X,T,n,N=base.W.field(t,self.centers,base.mode).selected(base.old)
            self.frame_cache[t]=frames(T,n)
        axes=self.frame_cache[t]
        offsets=delta(q[:,None,:],self.centers[None,:,:])/self.radii[None,:,None]
        squares=np.sum(offsets*offsets,axis=2)
        active=np.flatnonzero(np.any(squares<1.,axis=1))
        if not len(active):return
        full=base.W.connection(t,q[active],2**-14)
        if section.connection is not None:full=full+section.connection[active]
        for j,(c,r) in enumerate(zip(self.centers,self.radii)):
            x=offsets[:,j];u=squares[:,j]
            ids=np.flatnonzero(u<1.)
            if not len(ids):continue
            x=x[ids];u=u[ids]
            # The cubic cutoff and its first two derivatives vanish at the support boundary.
            chi=(1-u)**3;dchi=-6*(1-u)[:,None]**2*x/r
            Hchi=(24*(1-u)[:,None,None]*x[:,:,None]*x[:,None,:]-6*(1-u)[:,None,None]**2*np.eye(2))/r**2
            lin=x[:,0]+1j*x[:,1];dl=np.array([1.,1j])/r
            z=chi*lin;dz=dchi*lin[:,None]+chi[:,None]*dl
            hh=Hchi*lin[:,None,None]+dchi[:,:,None]*dl+dl[None,:,None]*dchi[:,None,:]
            C=full[np.searchsorted(active,ids)]
            hh-=np.einsum('nijk,nk->nij',C,dz)
            val,d,j2=complex_curve(z,.35,np.array([1.]))
            U=dz[:,:,None]*d[:,None,:]
            B=hh[:,:,:,None]*d[:,None,None,:]+dz[:,:,None,None]*dz[:,None,:,None]*j2[:,None,None,:]
            for i in range(3):
                for a in range(3):
                    e=self.scale*axes[j,a]
                    section.parts.append((offset+15*j+3*i+a,ids,np.real(val[:,i,None])*e,
                                          np.real(U[:,:,i,None])*e,np.real(B[:,:,:,i,None])*e))
            for a in range(3):
                e=self.scale*axes[j,a]
                section.parts.append((offset+15*j+9+a,ids,np.imag(val[:,2,None])*e,
                                      np.imag(U[:,:,2,None])*e,np.imag(B[:,:,:,2,None])*e))
            grad=2*np.real(np.conj(z[:,None])*dz)
            hess=2*np.real(np.conj(z[:,None,None])*hh+np.conj(dz[:,:,None])*dz[:,None,:])
            for a in range(3):
                e=self.scale*axes[j,a]
                section.parts.append((offset+15*j+12+a,ids,(abs(z)**2)[:,None]*e,grad[:,:,None]*e,hess[:,:,:,None]*e))


def exact_center_path(model):
    centers=model.centered.centers
    weights=np.zeros((len(model.nodes),model.dim))
    compensated=weights.copy()
    if not len(centers):return weights,compensated,[]
    T0=model.local(0.,centers).raw[1]
    e,U=np.linalg.eigh(T0@T0.swapaxes(1,2))
    if np.min(e)<=0:raise ArithmeticError('singular retained initial tensor at an active disk')
    goalroot=(U*np.sqrt(e)[:,None,:])@U.swapaxes(1,2)
    whiten=(U*(1/np.sqrt(e))[:,None,:])@U.swapaxes(1,2)
    offset=len(model.W.labels)*4
    evidence=[]
    for i,t in enumerate(model.nodes[1:],1):
        field=model.local(t,centers)
        T=field.raw[1]
        A=whiten@T
        e,U=np.linalg.eigh(A@A.swapaxes(1,2))
        goal=goalroot@((U*(1/np.sqrt(e))[:,None,:])@U.swapaxes(1,2))@A
        for p in range(len(centers)):
            block=np.zeros((15,6));normal_hessian=np.zeros((15,3))
            normal=field.raw[2][p]
            for k,ix,val,du,hh in field.parts:
                if offset+15*p<=k<offset+15*(p+1):
                    hit=np.searchsorted(ix,p)
                    if hit<len(ix) and ix[hit]==p:
                        index=k-offset-15*p;block[index]=du[hit].reshape(-1)
                        second=hh[hit]@normal
                        normal_hessian[index]=second[[0,0,1],[0,1,1]]
            target=(goal[p]-T[p]).ravel()
            a,_,rank,_=np.linalg.lstsq(block.T,target,rcond=None)
            if rank!=6 or np.linalg.norm(a@block-target)>2e-9*(1+np.linalg.norm(target)):
                raise ArithmeticError('the free physical contraction does not represent the prescribed tangent change')
            def price(v):
                return np.linalg.norm(v[:9].reshape(3,3),ord=2)+np.linalg.norm(v[9:12])+np.linalg.norm(v[12:])
            cost=price(a)
            sl=slice(offset+15*p,offset+15*(p+1))
            weights[i,sl]=a/max(1.,cost)
            g=T[p]@T[p].T
            b=-T[p]@field.raw[3][p].T;b=(b+b.T)*.5
            L=(goal[p]-T[p])@T[p].T@np.linalg.inv(g)
            free=np.array([8,11,14]);profile=normal_hessian[free].T
            first=a.copy();second=np.zeros_like(a)
            delta1=L@b+b@L.T;delta2=L@b@L.T
            entries=([0,0,1],[0,1,1])
            first[free]+=np.linalg.solve(profile,delta1[entries]-a@normal_hessian)
            second[free]=np.linalg.solve(profile,delta2[entries])
            p1,p2=price(first),price(second)
            denom=p1+np.hypot(p1,2*np.sqrt(p2))
            guaranteed=min(1.,2/denom) if denom else 1.
            taken=0.
            gains=sorted(set([guaranteed*(1.-2e-12),*np.linspace(guaranteed,1.,14)]),reverse=True)
            for gain in gains:
                candidate=gain*first+gain*gain*second
                if price(candidate)<=1.:
                    lift=np.eye(2)+gain*L
                    tang=T[p]+(candidate@block).reshape(2,3)
                    err_g=np.linalg.norm(tang@tang.T-lift@g@lift.T)
                    err_b=np.linalg.norm(candidate@normal_hessian-(lift@b@lift.T-b)[entries])
                    if max(err_g,err_b)>2e-8*(1+np.linalg.norm(g)+np.linalg.norm(b)):
                        raise ArithmeticError('center metric and both focal eigenvalues did not close')
                    compensated[i,sl]=candidate;taken=gain;break
            evidence.append([float(t),int(p),float(cost),float(taken)])
    return weights,compensated,evidence


class Tensor:
    def __init__(self,f,I):
        self.size=f.m
        self.T=I@f.raw[1]
        self.parts=[(k,ix,I[ix]@du) for k,ix,dy,du,H in f.parts]

    def cuts(self,x,count=3):
        T=self.T.copy()
        for k,ix,d in self.parts:
            if x[k]:T[ix]+=x[k]*d
        G=T@T.swapaxes(1,2)
        B=self.T@T.swapaxes(1,2)
        lower=B+B.swapaxes(1,2)-self.T@self.T.swapaxes(1,2)
        rows=[]
        for sign,form in ((1.,G),(-1.,lower)):
            e,E=np.linalg.eigh(sign*form)
            errors=e[:,1]-sign
            for p in np.argsort(-errors)[:count]:
                v=E[p,:,1]
                a=v@(T[p] if sign>0 else self.T[p])
                g=np.zeros(self.size)
                for k,ix,d in self.parts:
                    i=np.searchsorted(ix,p)
                    if i<len(ix) and ix[i]==p:g[k]=sign*2*(v@d[i])@a
                rows.append((float(errors[p]-g@x),g,float(errors[p])))
        return rows


class Geometry:
    def __init__(self,f,r):
        X,T,n,dn=f.raw
        self.size=f.m
        self.G=T@T.swapaxes(1,2)
        b=-(T@dn.swapaxes(1,2)+dn@T.swapaxes(1,2))*.5
        self.B=r*b[:,:,:,None]*n[:,None,None,:]
        self.parts=[]
        for k,ix,v,du,h in f.parts:
            J=T[ix]@du.swapaxes(1,2)
            self.parts.append((k,ix,J+J.swapaxes(1,2),r*h))
        _,pairs=chords(X,n,r)
        self.pairs=[]
        for p,q in sorted(set(map(tuple,np.vstack((pairs,pairs[:,::-1]))))):
            d=X[q]-X[p];den=d@d
            if den<=0:raise ArithmeticError('duplicate physical feet')
            a=np.linalg.solve(self.G[p],T[p]@d)
            base=2*r*(d-a@T[p])/den
            P=np.zeros((f.m,3));D=np.zeros(f.m)
            for k,ix,v,du,h in f.parts:
                i=np.searchsorted(ix,p);j=np.searchsorted(ix,q)
                vdiff=np.zeros(3)
                if j<len(ix) and ix[j]==q:vdiff+=v[j]
                if i<len(ix) and ix[i]==p:vdiff-=v[i];P[k]-=a@du[i]
                P[k]+=vdiff
                D[k]=2*d@vdiff/den
            self.pairs.append((base,2*r*P/den,D))

    def cuts(self,x,count=3):
        G=self.G.copy();B=self.B.copy()
        for k,ix,J,h in self.parts:
            if x[k]:G[ix]+=x[k]*J;B[ix]+=x[k]*h
        v,low,high=focal_ratio(G,B)
        rows=[]
        for p in np.argsort(-high)[:count]:
            a=v[p];b=np.einsum('i,ijc,j->c',a,B[p],a)
            u=b/np.linalg.norm(b) if np.any(b) else np.zeros(3)
            den=a@self.G[p]@a
            c=float((u@np.einsum('i,ijc,j->c',a,self.B[p],a))/den-1.)
            g=np.zeros(self.size)
            for k,ix,J,h in self.parts:
                i=np.searchsorted(ix,p)
                if i<len(ix) and ix[i]==p:
                    g[k]=(u@np.einsum('i,ijc,j->c',a,h[i],a)-a@J[i]@a)/den
            rows.append((c,g,c+g@x))
        for b,P,D in self.pairs:
            z=b+x@P
            u=z/np.linalg.norm(z) if np.any(z) else np.zeros(3)
            c=b@u-1.;g=P@u-D
            rows.append((float(c),g,float(c+g@x)))
        return rows


def fit(W,time,q,feet,harmonic_q,max_iterations=24):
    base=W.local(0.,q).raw[1]
    I=invroot(base@base.swapaxes(1,2))
    nodes=W.nodes;m=W.dim;num_weights=len(nodes)*m
    T=[];G=[];P=[];z=None
    for t in time:
        T.append(Tensor(W.local(t,q),I))
        G.append(Geometry(W.local(t,feet),W.A.r))
        val,grad,z=harmonic(W.local(t,harmonic_q),(17,19),z)
        P.append((val,grad))
    baseline=np.asarray([i for i,_ in P]);span=np.max(abs(baseline-baseline[0]),axis=0)
    base_peak=max(row[2] for t in T for row in t.cuts(np.zeros(m)))
    for with_period in (False,True):
        ii=[];jj=[];vv=[];rhs=[]
        def add(columns,values,b):
            nz=np.flatnonzero(values)
            ii.extend([len(rhs)]*len(nz));jj.extend(columns[nz]);vv.extend(values[nz]);rhs.append(float(b))
        def at(t,row,soft):
            c,g,value=row
            j,h=weights_at(nodes,t);ind=np.arange(m)
            add(np.r_[j*m+ind,(j+1)*m+ind,num_weights],np.r_[(1-h)*g,h*g,-float(soft)],-c)
        for i in range(1,len(nodes)):
            for d in range(len(W.W.labels)):
                ids=i*m+d*len(W.library)+np.arange(len(W.library))
                for s in itertools.product((-1.,1.),repeat=len(W.library)):add(ids,np.asarray(s),1.)
        weights=np.zeros((len(nodes),m));target=4.;log=[]
        if with_period:
            for t,(v,jac) in zip(time,P):
                for k in range(5):
                    for sign in (-1,1):
                        a=(8. if k==4 else 2.)
                        c=base_peak-.001+a*(sign*(v[k]-baseline[0,k])-span[k])
                        at(t,(c,a*sign*jac[k],0),True)
        for k in range(max_iterations):
            peak=-10.;geo=-10.
            for i in range(1,len(nodes)):
                for d in range(len(W.centered.centers)):
                    local=W.first+15*d+np.arange(15)
                    v=weights[i,local];U,e,V=np.linalg.svd(v[:9].reshape(3,3));n=np.linalg.norm(v[9:12]);h2=np.linalg.norm(v[12:]);total=e[0]+n+h2
                    if total>1.+1e-10:
                        geo=max(geo,float(total-1.));add(i*m+local,np.r_[np.outer(U[:,0],V[0]).ravel(),v[9:12]/n if n else np.zeros(3),v[12:]/h2 if h2 else np.zeros(3)],1.)
            for t,tt,gg in zip(time,T,G):
                j,h=weights_at(nodes,t);x=(1-h)*weights[j]+h*weights[j+1]
                for row in tt.cuts(x):
                    peak=max(peak,row[2]);at(t,row,True)
                for row in gg.cuts(x):
                    geo=max(geo,row[2]);at(t,row,False)
            log.append([k,float(peak),float(geo),float(target)])
            if k and peak<=target+2e-7 and geo<=2e-7:break
            mat=coo_matrix((vv,(ii,jj)),shape=(len(rhs),num_weights+1)).tocsr()
            lp=linprog(np.r_[np.zeros(num_weights),1.],A_ub=mat,b_ub=rhs,
                       bounds=[(0.,0.)]*m+[(-1.,1.)]*(num_weights-m)+[(0.,4.)],method='highs')
            if not lp.success:break
            weights=lp.x[:-1].reshape(-1,m);target=lp.fun
        yield weights.copy(),log


OUT='the_physical_spatial_mixture_of_associated_phases_on_the_closed_torus_and_its_fixed_initial_tensor.json'
PAR='global_weights_of_the_integrable_physical_mixture_of_real_rotated_torus_fields.npz'


def dyadic_weights(a,model):
    y=np.asarray(a).copy()
    for row in y:
        for i in range(len(model.centered.centers)):
            j=model.first+15*i;v=row[j:j+15]
            n=np.linalg.norm(v[:9].reshape(3,3),ord=2)+np.linalg.norm(v[9:12])+np.linalg.norm(v[12:])
            if n:v*=min(1.,(1.-1.e-9)/n)
    den=original.DEN
    d=np.trunc(den*y).astype(np.int64)
    if np.any(d[0]) or np.max(np.abs(d[:,:model.first]).reshape(len(d),-1,4).sum(2))>den:
        raise ArithmeticError('invalid dyadic orientation weights')
    for row in d:
        for j in range(model.first,len(row),15):
            M=row[j:j+9].reshape(3,3).astype(object)
            ceiling=0
            for start in (9,12):
                squared=sum(int(x)**2 for x in row[j+start:j+start+3]);k=math.isqrt(squared)
                ceiling+=k+int(k*k<squared)
            if ceiling>den:raise ArithmeticError('imaginary contraction exceeds the amplitude bound')
            a=(den-ceiling)**2*np.eye(3,dtype=object)-M.T@M
            if min(a.diagonal())<0 or any(a[p,p]*a[q,q]<a[p,q]**2 for p,q in ((0,1),(1,2),(0,2))):
                raise ArithmeticError('invalid dyadic contraction minor')
            det=sum(a[0,p]*(a[1,(p+1)%3]*a[2,(p+2)%3]-a[1,(p+2)%3]*a[2,(p+1)%3]) for p in range(3))
            if det<0:raise ArithmeticError('invalid dyadic contraction determinant')
    return d


def main():
    ctx.prec=192
    home=Path('previous');dest=Path('world');dest.mkdir(exist_ok=True)
    bound=json.loads((home/'bound_complete_physical_parent.json').read_text())
    if bound['run']!=ID or bound['sha256']!=ZIP:raise ArithmeticError('different selected torus archive')
    record=json.loads((home/original.OUTPUT).read_text())
    class Prior:
        def __truediv__(self,k):
            if k=='bound_complete_physical_parent.json':
                return SimpleNamespace(read_text=lambda:json.dumps(dict(run=original.ID,sha256=old_zip)))
            return home/k
        def __getattr__(self,k):return getattr(home,k)
        def __fspath__(self):return str(home)
    old_zip='ed4ab6b6ef6cf98c552cdb96a67de5c8cd4354c2a93e44940f55725dba1121ee'
    if original.ID!=48675636744 or record['parent']!=original.ID:
        raise ArithmeticError('retained associated family does not bind its intermediate 104-control body')
    A=original.Source(Prior())
    with np.load(home/original.COEFF) as f:
        chosen=int(f['selected']);bank=f['controls'].copy()
        if chosen!=record['selected'] or chosen<0 or A.world!=record['source']:raise ArithmeticError('different associated family')
        oldtick=bank[chosen];oldmode=int(f['mode'][chosen]);old=oldtick/original.DEN
        W=original.MaterialNullMovie(A,f['labels'],apex_choices=f['apex'],axis_choices=f['axes'])
        W.pressure=[(f['orientation_clock'].copy(),Q.copy(),th.copy(),{}) for Q,th in zip(f['orientation_quaternions'],f['associated_phases'])]
    state=b''.join(x.tobytes() for x in W.pressure[oldmode-3][:3]) if oldmode in (3,4) else b''
    identity=hashlib.sha256(A.world.encode()+state+np.asarray(W.apex_choices+W.axis_choices,dtype=np.int64).tobytes()+
              W.labels.tobytes()+np.asarray([oldmode],dtype=np.int64).tobytes()+oldtick.tobytes()).hexdigest() if chosen else A.world
    if identity!=record['world']:raise ArithmeticError('changed parent geometry or frames')
    # Choose one shape function per fixed disk. Nodal signed orientation weights subsequently stay in the unit l1 ball.
    amp=np.zeros((len(W.labels),W.group))
    lim=min(.036,float(arb(record['image']).lower()/A.D)/4)
    if lim<=0:raise ArithmeticError('no unmarked motion allowance')
    if len(bank)>1:
        for j in range(len(W.labels)):
            group=bank[:,j*W.group:(j+1)*W.group]
            best=int(np.argmax(group.sum(1)))
            if group[best].sum()>0:amp[j]=lim*group[best]/group[best].sum()
    amp[amp.sum(1)==0,0]=lim
    amp_tick=np.floor(amp.ravel()*original.DEN).astype(np.int64)
    amp=amp_tick/original.DEN
    primary=np.asarray(record['base_sites']).reshape(-1,3)
    if chosen in record['options']:
        primary=np.vstack((primary,np.asarray(record['sites'])[record['options'].index(chosen)]))
    prev_sites=np.vstack((primary,np.asarray(record['sites']).reshape(-1,3)))
    hot=unique_rows(np.vstack((A.hot,prev_sites[:,1:])))
    nodes=np.unique(np.r_[0.,1.,np.arange(1,18)/18,primary[:,0]])
    centered=Centered(A,np.vstack((prev_sites[:2,1:],prev_sites[:,1:],A.hot)),float(A.D)*lim/1.5)
    model=World(W,old,oldmode,amp,nodes,centered)
    time=np.unique(np.r_[nodes,A.hot_times,A.clock[::8],A.ts[::8],(np.arange(29)+.467)/29])
    q=unique_rows(np.vstack((W.labels,hot,A.required[::9],points((27,31),.179))))
    known=getattr(A,'audit_feet',None)
    if known is None:known=A.A.A.g['BG'].x[::4]
    feet=unique_rows(np.vstack((W.labels,hot,known[::3],points((23,27),.531))))
    zero=np.zeros((len(nodes),model.dim),dtype=np.int64);tick=[zero];hist=[]
    def save(stage,selected=0,**more):
        np.savez_compressed(dest/PAR,nodes=nodes,amplitude_ticks=amp_tick,weights=np.stack(tick),selected=selected,center_labels=centered.centers,center_radii=centered.radii,center_scale=centered.scale,
                        prior_mode=oldmode,prior_controls=oldtick,world=identity,denominator=original.DEN)
        report(dest,OUT,dict(stage=stage,parent=ID,world_before=identity,models=hist,selected=selected,**more))
    checkpoint=json.loads((home/'completed_center_contractions_before_the_full_geometry_fit.json').read_text())
    if (checkpoint['world_before']!=identity or checkpoint['parent']!=ID or
            checkpoint['stage']!='saved the true center contraction before the full geometry fit'):
        raise ArithmeticError('incompatible center-contraction checkpoint')
    with np.load(home/'actual_center_contractions_on_the_selected_associated_torus.npz') as saved:
        expected=dict(nodes=nodes,amplitude_ticks=amp_tick,center_labels=centered.centers,
            center_radii=centered.radii,center_scale=centered.scale,prior_mode=oldmode,
            prior_controls=oldtick,world=identity,denominator=original.DEN)
        if any(not np.array_equal(saved[k],v) for k,v in expected.items()):
            raise ArithmeticError('different starting world, area or compact material supports')
        tick=list(saved['weights'].copy())
        if not len(tick) or not np.array_equal(tick[0],zero) or any(z.shape!=zero.shape for z in tick):
            raise ArithmeticError('incompatible retained center weights')
    hist=checkpoint['models']
    save('recovered actual center contractions before the full geometry fit')
    for direction,meta in fit(model,time,q,feet,points((17,19))):
        hist.append(meta)
        for gain in (1.,.75,.5,.25,.125,.0625):
            d=dyadic_weights(gain*direction,model)
            if np.any(d) and not any(np.array_equal(d,s) for s in tick):tick.append(d)
        save('saved actual mixture directions and weights')
    q0=unique_rows(np.vstack((q,A.required[::5],points((35,41),.329))))
    check,site=original.price(model,time,q0,None,np.array(tick)/original.DEN,[0]*len(tick))
    fg=unique_rows(np.vstack((feet,hot,known,points((39,43),.343))))
    q=unique_rows(np.vstack((q0,fg,hot,A.required,site.reshape(-1,3)[:,1:],points((47,53),.617))))
    tt=np.unique(np.r_[time,prev_sites[:,0],A.ts,A.clock,(A.clock[:-1]+A.clock[1:])/2,(np.arange(83)+.213)/83])
    base,bs=original.price(model,tt,q,fg,[zero],[0])
    B=base[0];selected=0;best=B.copy();results=[]
    common=dict(grid=[len(tt),len(q),len(fg)],baseline=B.tolist(),base_sites=bs.tolist(),
                diameter=record['diameter'],signed=record['signed'])
    for k in np.argsort(check[:,:2].max(1)):
        if k==0 or max(check[k,:2])>=max(best[:2]) or check[k,2]>=1.:continue
        val,where=original.price(model,tt,q,fg,[tick[k]/original.DEN],[0])
        results.append([int(k),val[0].tolist(),where[0].tolist()])
        if max(val[0,2:])<1. and max(val[0,:2])<max(best[:2]):
            selected=int(k);best=val[0].copy()
        save('repriced real physical mixtures',selected,prices=results,**common)
    p=tick[selected]/original.DEN
    budget=max(amp_tick.reshape(-1,W.group).sum(1)) if selected else 0
    extra=arb(float(centered.scale))*arb('1.5') if selected and len(centered.centers) else arb(0)
    image=(arb(record['image'])-A.D*arb(int(budget))/original.DEN-extra).lower()
    if not image>0:raise ArithmeticError('unmarked image bound lost')
    hq=points((31,35));span=np.zeros(2)
    for t in tt:
        U=model.field(t,hq).selected(p)[1];h=Periods(U.reshape(31,35,2,3))
        if t==0.:H0=h.H.copy();a0=h.density.mean()
        span=np.maximum(span,[distances(h.H[None],H0)[0],abs(np.log(h.density.mean()/a0))])
    world=identity if not selected else hashlib.sha256(identity.encode()+amp_tick.tobytes()+centered.centers.tobytes()+centered.radii.tobytes()+np.asarray(centered.scale).tobytes()+nodes.tobytes()+tick[selected].tobytes()).hexdigest()
    save('complete',selected,world=world,prices=results,chosen=best.tolist(),image=str(image),period_area=span.tolist(),**common)
    print('evaluated continuous integrable physical mixtures',dict(selected=selected,world=world,grid=common['grid'],
        baseline=B.tolist(),chosen=best.tolist(),image=str(image),period_area=span.tolist()),flush=True)


if __name__=='__main__':main()
