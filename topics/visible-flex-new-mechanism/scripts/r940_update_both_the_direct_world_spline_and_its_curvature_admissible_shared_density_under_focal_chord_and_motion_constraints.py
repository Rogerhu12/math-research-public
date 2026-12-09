"""Joint Cartesian and density steps on one explicitly stored closed torus.
Use exact-grid prolongation of a coarse Cartesian control net, keep the first
world time fixed, and audit a separately quantized final set of controls."""
from pathlib import Path
import json
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import csr_matrix,hstack,vstack
from scipy.optimize import linprog
from scipy.ndimage import map_coordinates
from geometry import Basis
from moving_quadratic_world_recovery import frame
from registered_period_return import mix
from wide_physical_endpoints import time_pair
from canonical_joint_normal import material,report
from curvature_controlled_registered_area_torus import modes,signed_bound
from flint import ctx
from registered_joint_three_metric_rows_and_harmonic_character import measured_intrinsic
FILE='full_quantized_registered_cartesian_torus_before_its_exact_area_normalization.npz'

def orient(x,y,rec):
    ix=rec['labels'];weights=np.asarray(rec['weights']);weights=weights/weights.sum()
    x=x[ix];y=y[ix];xc=x-weights@x;yc=y-weights@y;U,_,V=np.linalg.svd(yc.T@(weights[:,None]*xc))
    sg=rec['sign']*np.sign(np.linalg.det(U@V));O=(U*[1.,1.,sg])@V
    dx=yc@O-xc;val=(weights*(dx*dx).sum(axis=1)).sum();grad=2*weights[:,None]*(dx@O.T)
    return val,ix,grad
class Scene:
    def __init__(self,p):
        a=np.load(p/FILE);self.raw=a['controls'];self.den=int(a['denominator']);self.X=self.raw.astype(float)/self.den
        self.time=a['time'];self.shape=self.X.shape[1:3];self.d_num,self.d_den=int(a['dnum']),int(a['dden'])
        certified=p/'full_initial_diameter_of_the_direct_dyadic_torus.json'
        if certified.exists():
            n0,d0=json.loads(certified.read_text())['practical_rational_upper']
            if n0*self.d_den<self.d_num*d0:self.d_num,self.d_den=n0,d0
        self.D=self.d_num/self.d_den;self.r=self.D/10
        proof=json.loads((p/'globally-bounded-initial-and-terminal-areas-of-the-direct-cartesian-torus.json').read_text())
        self.mark=np.asarray(proof['exact_material_labels']);self.chord=a['raw_chord_labels'];self.B=a['base_tensor'];self.log=a['log_coefficients'];self.u=a['log_increment']
        self.inv=np.linalg.inv(np.linalg.cholesky(self.B))
        self.sign=proof['signed_measures']
        cert=json.loads((p/'full-positive-harmonic-targets-with-directed-gauss-and-positive-curvature-tests.json').read_text())
        self.cert=next(v['entire_intrinsic_certificate'] for v in cert['cases'] if tuple(v['shape'])==self.log.shape)
        self.aref=float(np.load(p/'curvature_and_signed_gauss_compatible_registered_harmonic_targets.npz')['normalized_area'])
        z=material((127,137),.421);self.base=self.scalar(z);self.trig=modes(z)[0];self.root=np.sqrt(np.linalg.det(self.B))
        self.anc0=Basis(self.mark,*self.shape,0).jets(self.X[0])[:,0]
        T=Basis(z,*self.shape,1).jets(self.X[0])[:,1:3]
        self.A0=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1).mean()
        self.local=(13,17);self.n=np.prod(self.local);q=np.indices(self.shape).reshape(2,-1).T/self.shape
        P=Basis(q,*self.local,0).b[0].toarray()
        i=np.argmax(P,axis=1);Q=np.rint(P*2**23).astype(np.int64);Q[np.arange(len(Q)),i]+=2**23-Q.sum(axis=1)
        if Q.min()<0:raise ArithmeticError('non-positive prolongation')
        self.E=csr_matrix(Q.astype(float)/2**23)
        # Subset of literal parent time knots: adding these hat fields does
        # not introduce any new time breakpoint.
        idx=np.unique(np.rint(np.linspace(0,len(self.time)-1,13)).astype(int))
        self.tau=self.time[idx]
    def scalar(self,p):
        return map_coordinates(self.log,p.T*np.asarray(self.log.shape)[:,None],order=5,mode='grid-wrap',prefilter=False)
    def area_h(self,u):
        v=np.exp(self.base+self.trig@u)
        return v.mean()*self.root,(v@self.trig)/v.sum()
    def approved(self,u):
        return signed_bound(u,self.B,self.log,self.cert,self.aref)[0]
    def quantized(self,C):
        raw=self.raw.copy()
        for j,t in enumerate(self.time):
            d=self.E@mix(t,self.tau,C);raw[j]+=np.rint(d.reshape(*self.shape,3)*self.den).astype(np.int64)
        if not np.array_equal(raw[0],self.raw[0]):raise ArithmeticError('changed initial world')
        return raw

class Table:
    def __init__(self,f,times,shape,offset,extra):
        self.f=f;self.times=np.array(sorted(set(times)));q=material(shape,offset);self.n=len(q);self.q=np.vstack((q,extra,f.mark,f.chord))
        self.ix=np.arange(len(self.q)-len(f.mark)-2,len(self.q)-2)
        self.mb=Basis(self.q,*f.shape,2);self.b=[k@f.E for k in self.mb.b];self.W=[self.mb.jets(mix(t,f.time,f.X)) for t in self.times]
        self.base=f.scalar(self.q);self.modes=modes(self.q)[0];self.shape=shape
        B1=self.b[1][:self.n].tocsc();B2=self.b[2][:self.n].tocsc();self.dr=[]
        for col in range(f.n):
            c1=B1.getcol(col);c2=B2.getcol(col);ids=np.union1d(c1.indices,c2.indices)
            vals=np.zeros((len(ids),3));vals[np.searchsorted(ids,c1.indices),1]=c1.data;vals[np.searchsorted(ids,c2.indices),2]=c2.data
            for nrm in np.eye(3):self.dr.append((ids,vals,nrm))
        self.initial_intrinsic=measured_intrinsic(self.mb.jets(f.X[0])[:self.n,1:3],shape,[],False)[:3]
        self.caps=np.full(3,np.inf)
    def price(self,C,u,grad=False,geom=False,gcap=2.,physical=None,forced=None):
        f=self.f;n=f.n;Ah,mean=f.area_h(u);h=np.exp(self.base+self.modes@u)/Ah
        allstats=[];allrow=[];limits=[];ft=[];choice=[];end=[];intr=[]
        for jj,t in enumerate(self.times):
            j,w=time_pair(t,f.tau);co=(1-w)*C[j]+w*C[j+1];W=self.W[jj]+np.stack([b@co for b in self.b],axis=1)
            if physical is not None:W=self.mb.jets(mix(t,f.time,physical))
            X=W[:,0];T=W[:,1:3];N,rho,G,k,V=frame(W);area=rho[:self.n].mean();s=(f.A0/area)**.5 if t else 1.
            A=f.inv@T;E,U=np.linalg.eigh(A@A.transpose(0,2,1));E=E/(h*(area if t else f.A0))[:,None];U=f.inv.T@U
            F=k*f.r/s;tree=cKDTree(X);ball=[];pairs=[]
            for side in (-1,1):
                _,ix=tree.query(X+side*f.r/s*N,k=20)
                d=X[ix]-X[:,None];ds=(d*d).sum(axis=2);v=side*2*f.r/s*(d*N[:,None]).sum(axis=2)/np.maximum(1.e-22,ds)
                v[ds<1e-11]=-np.inf;best=v.argmax(axis=1);ball.append(v[np.arange(len(X)),best]);pairs.append(ix[np.arange(len(X)),best])
            ball=np.stack(ball,axis=1);pairs=np.stack(pairs,axis=1)
            im=np.unravel_index(np.argmax(abs(F)),F.shape);ib=np.unravel_index(np.argmax(ball),ball.shape)
            ft.append([t,*self.q[im[0]],*self.q[ib[0]],*self.q[pairs[ib]]]);allstats.append([t,s,E[:,0].min(),E[:,1].max(),abs(F).max(),ball.max()])
            if t==1:
                end=[orient(f.anc0,s*X[self.ix],rec)[0]**.5/f.D for rec in f.sign]+[(s*np.linalg.norm(X[-1]-X[-2])-f.D)/2]
            sample=(jj%5==0 or jj+1==len(self.times))
            if sample:
                dat=measured_intrinsic(T[:self.n],self.shape,self.dr,grad)
                invs=dat[0] if grad else dat
                intr.append([t,*invs[:3]])
            if not grad:continue
            dual=np.linalg.solve(G,T)
            area_grad=sum(self.b[i+1][:self.n].T@(rho[:self.n,None]*dual[:self.n,i]) for i in range(2))/(self.n*area)
            sel=[]
            if forced is not None:sel=forced[jj]
            else:
                for k0,sign in ((0,-1),(1,1)):
                    for kind,v in (('focal',sign*F[:,k0]),('ball',ball[:,k0]),('metric',sign*(E[:,k0]-1))):
                        # Distinct parameter cells gather multiple separated
                        # active feet in each branch.
                        loc=(np.floor((self.q%1)*[12,14]).astype(int)@[14,1])
                        order=np.argsort(-v);seen=set()
                        for i in order:
                            key=int(loc[i])
                            if key in seen:continue
                            seen.add(key);sel.append((kind,i,k0,sign,int(pairs[i,k0])))
                            if len(seen)>=5:break
            choice.append(sel)
            ii=np.unique([i for _,i,_,_,_ in sel]+[b for kind,_,_,_,b in sel if kind=='ball']+list(self.ix)+[len(X)-2,len(X)-1])
            ids={p:k0 for k0,p in enumerate(ii)};B=[b[ii].toarray() for b in self.b]
            D=[];CU=[];ep=[];rhs=[]
            def add(a,z,cap,slack,du=None):
                D.append(a.ravel());CU.append(du if du is not None else np.zeros(len(u)));ep.append(slack);rhs.append(cap-z)
            for kind,i,k0,sign,b in sel:
                m=ids[i];b0=B[0][m];bx=B[1][m];by=B[2][m]
                if kind=='metric':
                    val=E[i,k0];vec=U[i,:,k0];coeff=vec[0]*bx+vec[1]*by
                    row=2*coeff[:,None]*(vec@T[i])[None,:]/(h[i]*(area if t else f.A0))-val*area_grad
                    add(sign*row,sign*(val-1),gcap if geom else 0.,0 if geom else -1.,-sign*val*(self.modes[i]-mean))
                elif kind=='focal':
                    v=V[i,:,k0];hz=np.array([v[0]**2,2*v[0]*v[1],v[1]**2]);val=F[i,k0]
                    a=dual[i]@(hz@W[i,3:]);row=(hz@np.array([B[kk][m] for kk in (3,4,5)])-a[0]*bx-a[1]*by)[:,None]*N[i]
                    row-=2*k[i,k0]*(v[0]*bx+v[1]*by)[:,None]*(v@T[i])
                    add(sign*(f.r/s*row+.5*val*area_grad),sign*val,0. if geom else .9997,-1 if geom else 0)
                else:
                    d=X[b]-X[i];d2=d@d;factor=2*sign*f.r/(s*d2);val=factor*(N[i]@d);a=dual[i]@d
                    row=(B[0][ids[b]]-b0)[:,None]*(N[i]-2*(N[i]@d)*d/d2)-(a[0]*bx+a[1]*by)[:,None]*N[i]
                    add(factor*row+.5*val*area_grad,val,0. if geom else .9997,-1 if geom else 0)
            if sample and np.all(np.isfinite(self.caps)):
                for ii0 in range(3):
                    for sg0 in (-1,1):
                        add(sg0*dat[1][ii0].reshape(n,3),sg0*(invs[ii0]-self.initial_intrinsic[ii0]),self.caps[ii0],0.)
            if t==1:
                marks=s*X[self.ix]
                for rec in f.sign:
                    sq,ix,load=orient(f.anc0,marks,rec);bb=B[0][[ids[i] for i in self.ix[ix]]]
                    row=(s*(bb.T@load)-.5*(load*marks[ix]).sum()*area_grad)/f.D**2
                    add(-row,-sq/f.D**2,-.30035**2,0.)
                v=X[-1]-X[-2];val=s*np.linalg.norm(v)
                row=s*(B[0][ids[len(X)-1]]-B[0][ids[len(X)-2]])[:,None]*v/np.linalg.norm(v)-.5*val*area_grad
                add(-row,-val,-f.D-.028,0.)
            D=csr_matrix(np.asarray(D));beg=csr_matrix((len(ep),3*n*j));last=csr_matrix((len(ep),(len(f.tau)-j-2)*3*n))
            allrow.append(hstack([beg,(1-w)*D,w*D,last,csr_matrix(CU),csr_matrix(np.asarray(ep)[:,None])],format='csr'));limits.extend(rhs)
        return (np.asarray(allstats),np.asarray(ft),end,vstack(allrow,format='csr') if allrow else None,np.asarray(limits),choice,np.asarray(intr))

def summ(z):
    v=z[0];return np.array([max(1-v[:,2].min(),v[:,3].max()-1),v[:,4].max(),v[:,5].max()])
def main():
    ctx.prec=112;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);f=Scene(p)
    C=np.zeros((len(f.tau),f.n,3));u=f.u.copy();x=np.r_[C.ravel(),u];n=C.size
    first=Table(f,np.unique(np.r_[f.tau,(np.arange(17)+.472)/17]),(37,43),.325,np.empty((0,2)))
    old=first.price(C,u);jj=old[1];extra=np.unique(np.round(jj[:,1:].reshape(-1,2),10),axis=0)
    second=Table(f,np.r_[0,1,(np.arange(23)+.631)/23],(43,53),.753,extra)
    decks=[first,second];trust=1.;hist=[]
    for item in decks:
        iv=item.price(C,u)[-1][:,1:];item.caps=abs(iv-item.initial_intrinsic).max(axis=0)+[.00006,.00006,.00009]
    # Check all active analytic constraints at one true state. Freeze the
    # actual sites and partners. The sparse derivative includes area terms.
    small=Table(f,[1.],(25,31),.385,extra[:11]);g=small.price(C,u,True);rng=np.random.default_rng(73)
    d=rng.normal(size=len(x))*.001;d[:3*f.n]=0;hh=2**-18
    def branch(a):return small.price((x[:n]+a*d[:n]).reshape(C.shape),x[n:]+a*d[n:],True,forced=g[-1])[4]
    fd=np.max(np.abs((branch(hh)-branch(-hh))/(2*hh)+g[3][:,:-1]@d))
    if fd>4e-5:raise ArithmeticError(('complete spectrum/focal/chord/motion differential',fd))
    for i in range(10):
        before=[z.price(C,u) for z in decks];m=np.max([summ(v) for v in before],axis=0)
        geom=max(m[1:])>=.99985;cap=m[0]+.006
        zz=[z.price(C,u,True,geom,cap) for z in decks];A=vstack([z[3] for z in zz],format='csr');rhs=np.concatenate([z[4] for z in zz])
        work=hstack((A[:,:-1],-A[:,:-1],A[:,-1:]),format='csr')
        limits=trust*np.r_[np.full(n,.006),np.full(len(u),.0007)];limits[:3*f.n]=0
        costs=np.r_[np.full(n,.00022),np.full(len(u),.0007)]
        lp=linprog(np.r_[costs,costs,1.],A_ub=work,b_ub=rhs,bounds=[(0,g) for g in np.r_[limits,limits]]+[(.91,max(4.,m[1:].max()+.5)) if geom else (0.,4.)],method='highs')
        if not lp.success:hist.append(dict(step=i,status=lp.message));trust*=.5;continue
        d=lp.x[:len(x)]-lp.x[len(x):-1];ok=False;trials=[]
        for h in (1.,.5,.25,.125,.0625,.03125):
            v=np.rint((x+h*d)*2**38)/2**38;vC=v[:n].reshape(C.shape);vu=v[n:]
            if not f.approved(vu):continue
            results=[e.price(vC,vu) for e in decks];now=np.max([summ(k) for k in results],axis=0)
            motion=np.min([z[2] for z in results],axis=0);trials.append([h,*now,*motion])
            if motion[0]<.30025 or motion[1]<.30025 or motion[2]<.012:continue
            if max((abs(z[-1][:,1:]-deck.initial_intrinsic)-deck.caps).max() for deck,z in zip(decks,results))>4e-7:continue
            if (geom and now[0]<cap and now[1:].max()<m[1:].max()-5e-6) or (not geom and now[0]<m[0]-4e-6 and now[1:].max()<1):
                x=v;C=vC;u=vu;ok=True;break
        hist.append(dict(step=i,geometry=bool(geom),accepted=ok,trials=trials))
        if not ok:trust*=.53
        if trust<.035:break
    fields=f.quantized(C);ft=np.vstack([e.price(C,u)[1] for e in decks]);del decks,first,second
    audit=Table(f,np.unique(np.r_[f.time,(f.time[1:]+f.time[:-1])*.5,(np.arange(37)+.248)/37]),(67,83),.849,
               np.unique(np.round(np.vstack((extra,ft[:,1:].reshape(-1,2))),10),axis=0))
    true=audit.price(C,u,physical=fields.astype(float)/f.den);zero=audit.price(C*0,f.u);z0=np.load(p/FILE)
    D={k:z0[k] for k in z0 if k not in ('controls','log_increment','sampled','source_approximation')};D.update(controls=fields,log_increment=u,sampled=true[0],new_active_feet=true[1],dnum=f.d_num,dden=f.d_den)
    np.savez_compressed(out/'constrained_cartesian_and_common_density_steps_on_one_quantized_world_torus.npz',**D)
    result=dict(accepted=sum(a.get('accepted',False) for a in hist),shape=f.local,world_dofs=n,common_dofs=len(u),fd=float(fd),independent_parent=summ(zero).tolist(),independent_final=summ(true).tolist(),
                parent_two_periods_and_character=np.ptp(zero[-1][:,1:],axis=0).tolist(),final_two_periods_and_character=np.ptp(true[-1][:,1:],axis=0).tolist(),
                true_quantized_signed_and_unmarked=true[2],true_quantized_time_sites=len(audit.times),true_quantized_space_sites=len(audit.q),history=hist,
                initial_world_and_cap_inherited=np.array_equal(fields[0],f.raw[0]),explanation='Initial coefficients are exactly fixed. The final independent three-Gram and geometry tests use the requantized physical control array.')
    report(out,'joint-explicit-cartesian-normal-tube-chord-and-curvature-admissible-density-exchange.json',result)
    print('explicit-world-joint-result',{k:v for k,v in result.items() if k!='history'},flush=True)
if __name__=='__main__':main()
