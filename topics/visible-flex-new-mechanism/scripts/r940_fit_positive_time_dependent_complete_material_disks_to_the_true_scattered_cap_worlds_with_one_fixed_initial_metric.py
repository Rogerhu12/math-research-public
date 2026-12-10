"""Reparametrize the entire actual cap movie on a fixed initial metric, with one positive material disk at every time."""
from pathlib import Path
import json
import sys
import numpy as np
from scipy import sparse
from r940_evaluate_all_six_physical_jets_of_the_attained_fifth_cap_movie_at_paired_material_sites_and_on_its_saved_depth_continuation import ScatteredWorld,unique,report
from r940_fit_each_current_orthonormal_tangent_frame_with_integrable_space_time_fields_on_the_clamped_third_jet_movie import Patch,cardinal
from r940_extend_the_repaired_full_cap_movie_on_the_actual_depth_controlled_macro_waist_with_a_single_initial_metric import source,DepthContinuation
from r940_measure_the_actual_two_second_forms_and_move_a_whole_cartesian_material_disk_on_the_selected_cap_pair import Chart,proposal

TAU=2*np.pi

class HardChart(Chart):
    def __init__(self,lo):
        super().__init__(3)
        self.lo=lo
    def fields(self,y,u):
        r=np.sqrt(1-y)
        z=r[:,None]*np.stack((np.cos(u),np.sin(u)),axis=1)
        x,dx,_=cardinal(self.m*z[:,0,None]-self.shape[:,0])
        f,df,_=cardinal(self.m*z[:,1,None]-self.shape[:,1])
        t=np.clip((y-self.lo)/.24,0,1)
        h=t**3*(10+t*(-15+6*t))
        dh=-2*z*(30*t*t*(1-t)**2/.24)[:,None]
        B=x*f-self.B0
        G=self.m*h[:,None,None]*np.stack((dx*f,x*df),axis=1)+dh[:,:,None]*B[:,None]
        return z,h[:,None]*B,G

def verify_parent(S):
    yy=np.array([0.,.0005,.004,.063,.45,.733,.981,1-1e-5])
    uu=np.array([.1,1.32,3.43,5.07])
    P=Patch(S.root,S.world,S.material,yy,uu,[0.,1.])
    M=P.M
    subset=S.patch(M.y,M.u)
    errors=[]
    def ref(t):
        C=S.local(t/S.T) if S.local is not None else None
        addition=0 if C is None else np.stack([D@C for D in P.D],axis=1)
        return P.position(t/S.T)+addition
    for t in [0.,.042,.101,.1425,.15,.15375,S.T]:
        errors.append(float(np.max(abs(subset.at(t)-ref(t)))))
    if S.extended>S.T:
        old=ref(S.T);model=DepthContinuation(M,S.window[0],S.outer,old)
        sc=model.at(S.T-.00375)-ref(S.T-.00375)
        for t in ((S.T+S.extended)/2,S.extended):
            compare=model.at(t)+S.blend*(t-S.T)/.00375*sc
            errors.append(float(np.max(abs(subset.at(t)-compare))))
    if max(errors)>2e-8:raise ArithmeticError(('two actual six-jet definitions disagree',errors))
    return errors

def pole(S,t):
    M=S.parent.M
    def old(t):
        p=M.pole(S.parent.parent,t/S.T)
        if S.local is not None:p=p+S.parent.pole@S.local(t/S.T)
        return p
    if t<=S.T:return old(t)
    return old(S.T)+(S.blend*(t-S.T)/.00375)*(old(S.T)-old(S.T-.00375))

def inverse_frame(T):
    return np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(-1,-2)))

def packed(V):
    return np.stack((V[:,0,0],V[:,0,1],V[:,1,1]),axis=1)

class Mesh:
    def __init__(self,S,G,y,u):
        self.S=S;self.G=G;self.y=np.array(y);self.u=np.array(u)
        self.L=[];self.z=[];self.B=[];self.G1=[]
        for i in range(0,len(y),160):
            a=slice(i,i+160)
            M=S.patch(self.y[a],self.u[a])
            self.L.extend(inverse_frame(M.disk(M.left)[1]))
            z,b,g=G.fields(self.y[a],self.u[a])
            self.z.extend(z);self.B.extend(b);self.G1.extend(g)
        self.L,self.z,self.B,self.G1=map(np.asarray,(self.L,self.z,self.B,self.G1))
        self.Lp=inverse_frame(pole(S,0))
    def precompute(self,times):
        out=[[] for t in times]
        for i in range(0,len(self.y),128):
            ids=slice(i,i+128)
            M=self.S.patch(self.y[ids],self.u[ids])
            for a,t in enumerate(times):
                T=M.disk(M.at(t))[1]
                E=self.L[ids]@T
                R=E@E.swapaxes(1,2)-np.eye(2)
                out[a].extend(np.max(abs(np.linalg.eigvalsh(R)),axis=1))
        return np.asarray(out)
    def block(self,ids,t,C,der):
        z,b,g,L=self.z[ids],self.B[ids],self.G1[ids],self.L[ids]
        v=b@C
        Y=self.y[ids]-2*np.einsum('ij,ij->i',z,v)-np.einsum('ij,ij->i',v,v)
        U=self.u[ids]+np.arctan2(z[:,0]*v[:,1]-z[:,1]*v[:,0],np.einsum('ij,ij->i',z,z+v))
        if np.min(Y)<-8e-14 or np.max(Y)>=1:raise ArithmeticError('image crossed the material disk')
        Q=self.S.patch(np.maximum(0,Y),U)
        _,T,H=Q.disk(Q.at(t))
        J=np.eye(2)+g@C;LJ=L@J;E=LJ@T
        R=E@E.swapaxes(1,2)-np.eye(2)
        if not der:return R,None
        cols=[];dB=L@g
        for ax in (0,1):
            dt=dB[:,:,:,None]*T[:,ax,None,:][:,None]+b[:,None,:,None]*(LJ@H[:,:,ax])[:,:,None]
            dG=np.einsum('nijk,nlk->nilj',dt,E)
            cols.append(packed(dG+dG.swapaxes(1,2)))
        return R,np.stack(cols,axis=-1).reshape(len(R),3,-1)
    def corner(self,t,C):
        G=self.G;T=pole(self.S,t);J=np.eye(2)+G.d0@C;E=self.Lp@J@T
        R=E@E.T-np.eye(2)
        H=self.Lp@G.d0;cols=[]
        for a in (0,1):
            de=H[:,:,None]*T[a]
            m=np.einsum('ikf,jf->ijk',de,E)
            v=m+m.swapaxes(0,1)
            cols.append(np.stack((v[0,0],v[0,1],v[1,1])))
        return R,np.stack(cols,axis=-1).reshape(3,-1)
    def get(self,ids,t,C,der=False):
        out=[];ds=[]
        for a in range(0,len(ids),128):
            r,d=self.block(ids[a:a+128],t,C,der)
            out.extend(r)
            if der:ds.extend(d)
        r,d=self.corner(t,C);out.append(r)
        if der:ds.append(d)
        return np.asarray(out),np.asarray(ds) if der else None

def width(R):return np.max(abs(np.linalg.eigvalsh(R)),axis=1)

def fit(M,t,C,E,out,j):
    n=C.size
    order=np.argsort(E)[::-1]
    active=set(order[:38])|set(np.arange(0,len(E),max(1,len(E)//28)))
    trust=.0006;history=[];saved=[];idsall=np.arange(len(E))
    pk=max(float(E.max()),float(width(M.corner(t,C)[0][None])[0]))
    for it in range(5):
        ids=np.array(sorted(active))
        R,D=M.get(ids,t,C,True)
        if it==0 and j==1:
            direction=np.random.default_rng(219).normal(size=C.shape)*1e-4;h=.004
            a=M.get(ids[:9],t,C+h*direction)[0];b=M.get(ids[:9],t,C-h*direction)[0]
            rows=np.r_[np.arange(min(9,len(ids))),len(R)-1]
            fd=packed((a-b)/(2*h));analytic=D[rows]@direction.ravel()
            err=float(np.max(abs(fd-analytic))/max(1e-12,np.max(abs(analytic))))
            print('DISK PHYSICAL GRAM DIFFERENTIAL',err,flush=True)
            if err>6e-4:raise ArithmeticError(('material quadratic-form derivative',err))
        step=proposal(R,D,.65*sparse.eye(n,format='csc'),.012*C.ravel(),trust)
        if step is None:break
        accepted=False
        for k in range(5):
            Z=C+2.**-k*step
            if M.G.lip(Z)>=1:continue
            roots=M.get(ids,t,Z)[0]
            if width(roots).max()>=pk-1e-7:continue
            remaining=np.setdiff1d(idsall,ids)
            extra=M.get(remaining,t,Z)[0] if len(remaining) else roots[-1:]
            ee=width(extra[:-1]) if len(remaining) else np.array([])
            if len(remaining):active.update(remaining[np.argsort(ee)[-12:]])
            new=float(max(width(roots).max(),ee.max(initial=0)))
            if new>=pk-1e-7:continue
            C=Z;pk=new;accepted=True;trust=min(.0012,trust*1.2)
            history.append((it,k,pk));saved.append(C.copy())
            np.savez_compressed(out/f'actual-positive-chart-at-{j:02d}.npz',C=C,time=t,peak=pk)
            break
        if not accepted:trust*=.45
    return C,history

def complete(root,out):
    out.mkdir(exist_ok=True);S=ScatteredWorld(root);G=HardChart(S.window[0])
    err=verify_parent(S)
    print('PAIRED TRUE SIX TRACE AGREEMENT',err,flush=True)
    info=report(root,'actual-third-waist-jet-collar-on-the-same-initial-metric.json')
    add=report(root,'actual-depth-dependent-forward-full-cap-world.json') if S.extended>S.T else {'retained':[]}
    pts=[info[k]['where'] for k in ('terminal','worst')]
    pts.extend(q['where'] for q in (add['retained'] or []))
    pts=np.array(pts)
    def mesh(n,m,phase):
        y,u=np.meshgrid((np.arange(n)+phase)/n,TAU*(np.arange(m)+.7*phase)/m,indexing='ij')
        far=1-np.geomspace(1e-6,.068,7)
        fy,fu=np.meshgrid(far,TAU*(np.arange(13)+.17)/13,indexing='ij')
        xy=np.r_[np.column_stack((y.ravel(),u.ravel())),np.column_stack((fy.ravel(),fu.ravel())),pts]
        xy=np.unique(xy[xy[:,0]<1],axis=0)
        return Mesh(S,G,xy[:,0],xy[:,1])
    work=mesh(15,23,.37)
    times=np.unique(np.r_[0.,.038,.064,.07942139227894736,.08722,.109,.132,.15,S.T,S.extended])
    base=work.precompute(times);Cs=[];hist=[]
    for j,t in enumerate(times):
        C=np.zeros((G.n,2))
        if j:
            C,history=fit(work,t,C,base[j],out,j)
            print('TRUE POSITIVE WHOLE DISK AT PHYSICAL TIME',t,history,flush=True)
        else:history=[]
        Cs.append(C);hist.append(history)
        np.savez_compressed(out/'positive-time-material-work.npz',times=times[:j+1],coeff=Cs)
    Cs=np.asarray(Cs)
    lips=[G.lip(c) for c in Cs]
    if max(lips)>=1:raise ArithmeticError('time convex hull has unsafe derivative')
    actual=mesh(27,37,.593)
    heldtimes=np.unique(np.r_[times,(times[:-1]+times[1:])/2,.5537316185544535*S.T,np.linspace(0,S.extended,15)])
    before=actual.precompute(heldtimes)
    for j,t in enumerate(heldtimes):
        before[j,0]=max(before[j,0],width(actual.corner(t,0*Cs[0])[0][None])[0])
    old=float(before.max());best=old;selected=None;tests=[]
    for fraction in (1.,.5,.25):
        rows=[]
        for t in heldtimes:
            j=min(np.searchsorted(times,t,side='right')-1,len(times)-2)
            b=(t-times[j])/(times[j+1]-times[j])
            C=fraction*((1-b)*Cs[j]+b*Cs[j+1])
            e=width(actual.get(np.arange(len(actual.y)),t,C)[0]);i=e.argmax()
            rows.append((float(e[i]),float(t),[float(actual.y[i]),float(actual.u[i])] if i<len(actual.y) else [1.,0.]))
        worst=max(rows,key=lambda q:q[0]);tests.append((fraction,worst,rows[-1]))
        print('INDEPENDENT PHASE SPACE TEST',tests[-1],flush=True)
        if worst[0]<best-1e-7:
            selected=fraction;best=worst[0]
            np.savez_compressed(out/'selected-positive-whole-time-material-disk.npz',times=times,coeff=fraction*Cs,grid=G.shape,macro_end=S.extended)
    result=dict(old=old,selected=selected,new=best,held=tests,physical_end=S.extended,
        times=times.tolist(),history=hist,lipschitz_upper=float(np.nextafter(float(max(lips)),np.inf)),
        six_trace_parent_check=err,work_count=len(work.y),held_count=len(actual.y),held_times=heldtimes.tolist())
    (out/'whole-movie-positive-material-return.json').write_text(json.dumps(result))
    print('COMPLETE DISK MATERIAL RETURN',json.dumps(result),flush=True)

if __name__=='__main__':complete(Path(sys.argv[1]),Path(sys.argv[2]))
