"""Register the actual fourth-layer spherical movie by positive maps and global smooth distance fields."""
import json
import sys
from itertools import combinations
from pathlib import Path

import numpy as np
from scipy.linalg import expm, logm
from scipy.optimize import linprog, minimize
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree

import r940_select_actual_triangles_by_all_three_intrinsic_distances_and_change_both_worlds_along_their_competing_geodesics as select


def unit(x):
    return x/np.linalg.norm(x,axis=-1,keepdims=True)


def frames(x):
    e=np.eye(3)[np.argmin(abs(x),axis=1)]
    e=unit(e-x*np.sum(e*x,axis=1)[:,None])
    return np.stack((e,np.cross(x,e)),axis=2)


def transpose(x):
    return x.swapaxes(-2,-1)


def hp(x):
    a=x[:,0]+1j*x[:,1]
    return np.where((x[:,2]>0)[:,None],np.column_stack([1+x[:,2],a.conj()]),np.column_stack([a,1-x[:,2]]))


def projective_matrix(marks):
    a,b=[hp(x) for x in marks]
    eq=np.column_stack([b[:,1]*a[:,0],b[:,1]*a[:,1],-b[:,0]*a[:,0],-b[:,0]*a[:,1]])
    M=np.linalg.svd(eq,full_matrices=True)[2][-1].conj().reshape(2,2)
    return M/np.sqrt(np.linalg.det(M))


def project(M,x):
    a,b=(hp(x)@M.T).T
    v=a*b.conj()
    return np.column_stack([2*v.real,2*v.imag,abs(a)**2-abs(b)**2])/(abs(a)**2+abs(b)**2)[:,None]


class Physical:
    def __init__(self,root,cfg,last):
        self.old=select.Actual(root,cfg);self.z=last;self.order=cfg['normalization_order'];self.cache={}

    def coeff(self,t):
        h=self.z['scalars'];split=int(self.z['split'])
        return self.z['directions']*(h*np.r_[np.full(split,1-t),np.full(len(h)-split,t)])[:,None]

    def norm(self,t):
        if t not in self.cache:
            ns=self.old.sec(t,self.order);d,w=select.bank.old.lat.loop.joint.quad(self.order)
            S=self.old.sample(t,d,w,ns);F=select.mover.WorldFields(S[0],self.z['centers'],float(self.z['width']))
            target=(S[2].sum(),S[2]@np.trace(S[4],axis1=1,axis2=2)/2)
            sq=select.peakfit.shape_response(S,F,self.coeff(t),target)[2]
            self.cache[t]=ns,sq
        return self.cache[t]

    def __call__(self,t,x):
        ns,sq=self.norm(t);out=[]
        for q in np.array_split(x,max(1,int(np.ceil(len(x)/1600)))):
            old=self.old.points(t,unit(q),ns)
            F=select.mover.WorldFields(old[0],self.z['centers'],float(self.z['width']))
            out.append(select.peakfit.material_price(old,F,self.coeff(t),sq)[0])
        return np.vstack(out)


class Kernel:
    def __init__(self,sites,marks,rate):
        self.c=sites;self.m=marks;self.k=rate
        self.repair=np.linalg.solve(self.base(marks,marks),self.base(marks,sites))

    def base(self,x,y):
        return np.exp(self.k*(np.minimum(x@y.T,1.)-1))

    def values(self,x):
        return self.base(x,self.c)-self.base(x,self.m)@self.repair

    def jets(self,x):
        A=self.base(x,self.c);B=self.base(x,self.m)
        return A-B@self.repair,self.k*(A[:,:,None]*self.c[None,:,:]-
                   np.einsum('nm,ma,mb->nba',B,self.m,self.repair,optimize=True))

    def bound(self,controls):
        # For a single angular Gaussian, |grad| <= sqrt(k/e): the sharper
        # sqrt(k/e) follows from sin^2(theta) <= 2(1-cos(theta)).
        variation=np.linalg.norm(controls,axis=1).sum()+np.linalg.norm(self.repair@controls,axis=1).sum()
        return variation,np.sqrt(self.k/np.e)*variation


class Clock:
    def __init__(self,marks,kernel):
        self.M=projective_matrix(marks);self.log=logm(self.M);self.k=kernel;self.steps=[]
        if np.max(abs(project(self.M,marks[0])-marks[1]))>1e-10:raise ArithmeticError('marked projective interpolation')
        if np.max(abs(expm(self.log)-self.M))>1e-9:raise ArithmeticError('projective logarithm')

    def __call__(self,t,x,trial=None):
        if t==0:return unit(x)
        q=project(self.M if t==1 else expm(t*self.log),unit(x))
        for step in self.steps+([] if trial is None else [trial]):
            q=unit(q+t*self.k.values(q)@step)
        return q


class Signature:
    def __init__(self,sites,values,rate):
        self.c=sites;self.val=values;self.rate=rate

    def jets(self,q):
        A=np.exp(self.rate*(np.minimum(q@self.c.T,1.)-1))
        A/=A.sum(axis=1)[:,None]
        value=A@self.val
        grad=self.rate*(np.einsum('nk,ka,kb->nab',A,self.val,self.c,optimize=True)-value[:,:,None]*(A@self.c)[:,None,:])
        grad-=np.sum(grad*q[:,None,:],axis=2)[:,:,None]*q[:,None,:]
        return value,grad


def make_signatures(world,last,clock,cfg):
    sites=last['graph_directions'];marks=last['marks'];tree=cKDTree(sites)
    X=[world(float(i),sites) for i in range(2)];r=float(last['initial_diameter'])/10
    graphs=[select.graph(x,r,1.88) for x in X]
    indices=[list(tree.query(marks[i])[1].astype(int)) for i in range(2)]
    D=[dijkstra(graphs[i],indices=indices[i]).T for i in range(2)]
    for unused in range(cfg['landmarks']-3):
        source=int(np.argmax(D[0].min(axis=1)))
        angle=clock(1.,sites[[source]])[0]
        mismatch=np.linalg.norm(D[1]-D[0][source],axis=1)/np.sqrt(D[1].shape[1])
        score=mismatch+cfg['angular_reference']*np.linalg.norm(sites-angle,axis=1)
        score[D[1].min(axis=1)<.45*D[0][source].min()]=np.inf
        if not np.isfinite(score).any():raise ArithmeticError('new distance landmark')
        dest=int(np.argmin(score))
        for i,j in enumerate((source,dest)):
            indices[i].append(j);row=dijkstra(graphs[i],indices=j)
            D[i]=np.column_stack((D[i],row))
    smooth_sites=select.bank.old.lat.loop.joint.sphere(cfg['field_level'])[0]
    ii=tree.query(smooth_sites)[1]
    print('ALL REPORTING ANCHORS',indices,flush=True)
    return [Signature(smooth_sites,D[i][ii],cfg['field_rate']) for i in range(2)],sites[np.asarray(indices)]


def map_jets(world,clock,t,p,frame,delta,trial=None):
    q=clock(t,p,trial)
    qs=[];xs=[]
    for j in range(2):
        plus=clock(t,unit(p+delta*frame[:,:,j]),trial);minus=clock(t,unit(p-delta*frame[:,:,j]),trial)
        qs.append((plus-minus)/(2*delta));xs.append((world(t,plus)-world(t,minus))/(2*delta))
    dX=np.stack(xs,axis=2)
    return q,np.stack(qs,axis=2),dX,transpose(dX)@dX


def eigen(G,g):
    L=np.linalg.inv(np.linalg.cholesky(g));l,V=np.linalg.eigh(L@G@transpose(L))
    return l,transpose(L)@V


def exact_contacts(world,clock,p,frame,g,s0,sig,step,delta):
    q,dq,x,H=map_jets(world,clock,1.,p,frame,delta,step)
    l,V=eigen(H,g);v,_=sig.jets(q)
    return np.max(abs(np.log(l))),np.max(abs(v-s0)),q,dq,x,H,l,V


def derivatives(world,q,delta):
    eye=np.eye(3)
    x0=world(1.,q);DX=np.empty((len(q),3,3));D2=np.empty((len(q),3,3,3))
    for a in range(3):
        pp=world(1.,q+delta*eye[a]);mm=world(1.,q-delta*eye[a])
        DX[:,:,a]=(pp-mm)/(2*delta);D2[:,:,a,a]=(pp+mm-2*x0)/delta**2
        for b in range(a):
            pp=world(1.,q+delta*(eye[a]+eye[b]));mm=world(1.,q-delta*(eye[a]+eye[b]))
            pm=world(1.,q+delta*(eye[a]-eye[b]));mp=world(1.,q-delta*(eye[a]-eye[b]))
            D2[:,:,a,b]=(pp+mm-pm-mp)/(4*delta**2);D2[:,:,b,a]=D2[:,:,a,b]
    return DX,D2


def step(world,clock,p,frame,g,fields,s0,cfg):
    peak,sigpeak,q,dq,X,H,l,V=exact_contacts(world,clock,p,frame,g,s0,fields[1],None,cfg['delta'])
    e=np.log(l).ravel();sig,Gsig=fields[1].jets(q);f=(sig-s0).ravel()
    im=np.argsort(-abs(e))[:cfg['metric_contacts']];isig=np.argsort(-abs(f))[:cfg['signature_contacts']]
    mi,mc=np.unravel_index(im,l.shape);si,sc=np.unravel_index(isig,sig.shape)
    unique,ix=np.unique(mi,return_inverse=True)
    DX,D2=derivatives(world,q[unique],cfg['jet_delta'])
    h,dh=clock.k.jets(q)
    v=V[mi,:,mc];Dp=np.einsum('nij,nj->ni',dq[mi],v)
    Xp=np.einsum('nij,nj->ni',X[mi],v)
    # cols for a field h_k(q) e_c, differentiated in the material v-direction.
    slope=np.einsum('nka,na->nk',dh[mi],Dp)
    second=np.einsum('nxab,nb->nxa',D2[ix],Dp)
    J=2*(h[mi,:,None]*np.einsum('nx,nxa->na',Xp,second)[:,None,:]+
         slope[:,:,None]*np.einsum('nx,nxa->na',Xp,DX[ix])[:,None,:])/l[mi,mc,None,None]
    Js=h[si,:,None]*Gsig[si,sc,:][:,None,:]
    # The spherical Gaussian derivative already includes the normalization of its input.
    ns=len(clock.k.c)*3
    J=J.reshape(-1,ns);Js=Js.reshape(-1,ns)
    base=np.r_[e[im]/peak,-e[im]/peak,f[isig]/sigpeak,-f[isig]/sigpeak]
    A=np.vstack([J/peak,-J/peak,Js/sigpeak,-Js/sigpeak])
    A=np.column_stack([A,np.zeros_like(A),-np.ones(len(A))])
    ab=np.column_stack([np.eye(ns),-np.eye(ns),np.zeros(ns)])
    signs=np.column_stack([-np.eye(ns),-np.eye(ns),np.zeros(ns)])
    summ=np.r_[np.zeros(ns),np.ones(ns),0][None,:]
    sol=linprog(np.r_[np.zeros(ns),np.full(ns,1e-5),1],A_ub=np.vstack([A,ab,signs,summ]),
         b_ub=np.r_[-base,np.zeros(2*ns),cfg['budget']],
         bounds=[(-cfg['single'],cfg['single'])]*ns+[(0,None)]*ns+[(None,None)],method='highs')
    if not sol.success:return None
    z=sol.x[:ns].reshape(-1,3);best=None
    for scale in (1.,.5,.25,.125,.0625):
        zs=scale*z;a,b=clock.k.bound(zs)
        if a>=1 or b>=np.sqrt(1-a*a):continue
        P,S,*_=exact_contacts(world,clock,p,frame,g,s0,fields[1],zs,cfg['delta'])
        score=max(P/peak,S/sigpeak)
        if score<1-2e-6 and (best is None or score<best[0]):best=score,zs,[P,S,a,b]
    return best


def weighted_witness(X,Y):
    def align(weights,a,b):
        xx=a-weights@a;yy=b-weights@b
        U,S,V=np.linalg.svd((weights[:,None]*yy).T@xx)
        R=U@V
        residual=yy-xx@R.T
        return weights@np.sum(residual**2,axis=1),R,weights@b-R@(weights@a),np.sum(residual**2,axis=1)
    _,R,c,_=align(np.ones(len(X))/len(X),X,Y)
    indices=list(np.argsort(-np.linalg.norm(Y-X@R.T-c,axis=1))[:5]);w=np.r_[1.,np.zeros(4)]
    for k in range(45):
        A=X[indices];B=Y[indices]
        def obj(w):
            val,R,c,res=align(w,A,B)
            return -val,-res
        res=minimize(obj,w,jac=True,method='SLSQP',bounds=[(0,1)]*len(w),
                 constraints=[{'type':'eq','fun':lambda z:z.sum()-1,'jac':lambda z:np.ones(len(z))}],
                 options={'maxiter':180,'ftol':1e-11})
        w=np.maximum(res.x,0);w/=w.sum()
        val,R,c,_=align(w,A,B);scores=np.sum((Y-X@R.T-c)**2,axis=1)
        i=int(np.argmax(scores))
        if scores[i]<val+1e-7 or i in indices:break
        indices.append(i);w=np.r_[w,0.]
    keep=w>1e-8;ids=np.asarray(indices)[keep];w=w[keep];w/=w.sum()
    AA=X[ids];BB=Y[ids];xx=AA-w@AA;yy=BB-w@BB
    u,s,v=np.linalg.svd((w[:,None]*yy).T@xx);sign=np.linalg.det(u@v)
    values=[]
    for target in (1,-1):
        R=u@np.diag([1.,1.,target*sign])@v
        values.append(np.sqrt(w@np.sum((yy-xx@R.T)**2,axis=1)))
    return ids,w,values


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    last=np.load(next(root.rglob('actual-reselected-three-intrinsic-sides-and-both-changed-fourth-layer-spherical-sections.npz')))
    world=Physical(root,cfg,last);marks=last['marks']
    coarse=select.bank.old.lat.loop.joint.sphere(cfg['control_level'])[0]
    picked=[0]
    while len(picked)<cfg['fields']:
        picked.append(int(np.argmin(np.max(coarse@coarse[picked].T,axis=1))))
    kernel=Kernel(coarse[picked],marks[1],cfg['rate']);clock=Clock(marks,kernel)
    fields,anchors=make_signatures(world,last,clock,cfg)
    p=select.bank.old.lat.loop.joint.sphere(cfg['work_level'])[0];p=np.vstack([p,marks[0]])
    fr=frames(p);s0,_=fields[0].jets(p);g=map_jets(world,clock,0.,p,fr,cfg['delta'])[-1]
    print('ORIGINAL TRUE TERMINAL SPECTRAL AND SIGNATURE PEAKS',exact_contacts(world,clock,p,fr,g,s0,fields[1],None,cfg['delta'])[:2],flush=True)
    history=[]
    for i in range(cfg['steps']):
        trial=step(world,clock,p,fr,g,fields,s0,cfg)
        if trial is None:break
        score,z,obs=trial;clock.steps.append(z);history.append(obs)
        print('ACCEPTED POSITIVE MAP PRESERVING EACH TRUE MARK',i,score,obs,flush=True)
    p=select.bank.old.lat.loop.joint.sphere(cfg['audit_level'])[0];p=np.vstack([p,marks[0]])
    fr=frames(p);d=cfg['delta']/2
    g=map_jets(world,clock,0.,p,fr,d)[-1];H=map_jets(world,clock,1.,p,fr,d)[-1];G=(g+H)/2
    info=[];eik=[];s0,gs0=fields[0].jets(p);V0=gs0@fr
    for t in np.linspace(0,1,cfg['audit_times']):
        q,dq,x,gg=map_jets(world,clock,t,p,fr,d)
        ev=eigen(gg,g)[0];ep=eigen(gg,G)[0]
        info.append([t,ev.min(),ev.max(),ep.min(),ep.max()])
    q,dq,_,_=map_jets(world,clock,1.,p,fr,d)
    s1,grad=fields[1].jets(q);V1=grad@dq
    inv=np.linalg.inv(g);endinv=np.linalg.inv(H)
    row_norm=np.einsum('nki,nij,nkj->nk',V1,endinv,V1)
    source_norm=np.einsum('nki,nij,nkj->nk',V1,inv,V1)
    # Each smooth test's exact squared speed replaces the unit eikonal value.
    L=np.linalg.inv(np.linalg.cholesky(g));u=V1@transpose(L)
    design=np.stack((u[:,:,0]**2,np.sqrt(2)*u[:,:,0]*u[:,:,1],u[:,:,1]**2),axis=2)
    for ids in combinations(range(len(anchors[0])),3):
        aa=np.linalg.svd(design[:,ids,:],compute_uv=False)[:,-1]
        rr=np.linalg.norm((row_norm-source_norm)[:,ids],axis=1)
        eik.append(rr/np.maximum(aa,1e-12))
    print('INDEPENDENT FULL MOVIE AND SINGLE ENDPOINT-AVERAGED TARGET',info,'endpoint signature sup',abs(s1-s0).max(),
          'best of regular triplets, bound on inverse Gram error',np.min(eik,axis=0).max(),
          'maximum exact mark drift',np.max(abs(clock(1.,marks[0])-marks[1])),flush=True)
    hard0=world(0.,p);hard1=world(1.,q);ids,ww,amps=weighted_witness(hard0,hard1)
    print('REPRICED MARKED AMPLITUDES ON THE WHOLE REGISTERED MOVIE',len(ids),amps,ww,
          'initial sampled diameter',float(last['initial_diameter']),flush=True)
    np.savez_compressed(out/'genuine-positive-registration-of-the-entire-landmark-matched-spherical-movie.npz',
                initial_marks=marks[0],terminal_marks=marks[1],matrix=clock.M,logarithm=clock.log,
                sites=kernel.c,rate=kernel.k,controls=np.asarray(clock.steps),history=history,
                witness_initial=p[ids],witness_terminal=q[ids],witness_weights=ww,witness_amplitudes=amps,
                true_landmarks=anchors,time_metrics=info,signature_difference=s1-s0,triplet_bound=np.min(eik,axis=0))
if __name__=='__main__':main()
