"""Change the registered world positions while one whole certified target stays fixed."""
import json
import time
import math
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from scipy import sparse
from scipy.linalg import block_diag
from scipy.optimize import linprog
from scipy.interpolate import BSpline
from scipy.spatial import cKDTree,ConvexHull,distance
import clarabel
import r940_exchange_true_torus_focal_and_opposite_ball_contacts_under_contracting_affinities_with_two_actual_endpoint_witnesses as parent
import r940_repair_a_frozen_torus_metric_by_its_true_conformal_laplacian_and_every_returned_physical_gram_component as metric

RAD=.9487;DMAX=9.487
CTRL_TIME=11
DIR=4
WIDTH=1.41


def certified_target():
    src=np.load(next(Path('fixed-target').rglob('full-free-conformal-target-for-all-actual-six-exchange-worlds.npz')))
    ret=json.loads(next(Path('fixed-certificate').rglob('complete-continuous-corrected-torus-curvature-density-and-physical-spectrum.json')).read_text())
    if ret['unresolved'] or ret['coverage']!='1' or F(ret['new_curvature_upper'])*F(9487,10000)**2>=1:
        raise ArithmeticError('fixed target does not cover this work radius')
    c=src['controls'];H=parent.frozen(src['base']);scale=float(F(ret['scale_on_metric']))
    def target(x):
        A=[]
        for i,d in enumerate(c.shape):
            y=x[:,i]*d;j=np.floor(y).astype(int)[:,None]+np.arange(-2,4)
            B=BSpline.basis_element(np.arange(7.),extrapolate=False)(y[:,None]-j+3)
            A.append((j%d,np.nan_to_num(B,nan=0.)))
        (ii,a),(jj,b)=A;v=np.einsum('pi,pij,pj->p',a,c[ii[:,:,None],jj[:,None,:]],b,optimize=True)
        return H(x)*(scale*np.exp(2*v))[:,None,None]
    return target,ret


def actual_parent():
    base,_,__,___,audit,replay=parent.restore()
    z=np.load(next(Path('returned-six').rglob('complete-torus-directional-contraction-with-both-initial-and-terminal-shapes-free.npz')))
    pars=z['knots'];F0=base
    if np.any(z['projective_controls']):
        F0=parent.projective.Denominator(base,pars,z['projective_controls'],z['projective_centers'],parent.aff.time_basis)
    if np.any(z['quadratic_controls']):
        if np.any(z['projective_controls']):raise ArithmeticError('unsupported previously simultaneous carriers')
        F0=parent.quadratic.Quadratic(base,pars,z['quadratic_controls'],z['projective_centers'],parent.aff.time_basis)
    if np.any(z['material_control']):
        modes=parent.material.Modes(z['material_anchors'])
        F0=parent.material.Relabel(F0,pars,z['material_control'],modes,parent.aff.time_basis)
    F0=parent.Affinity(F0,pars,z['P'])
    W=z['six'].reshape(48,-1,6,3);t=z['phase'];x=parent.chart.grid(96,32);ids=np.arange(27,len(x),167)
    errors=[]
    for k in (0,19,41,47):errors.append(abs(W[k,ids]-F0.six(t[k],x[ids])).max(axis=(0,2)).tolist())
    if np.max(errors)>5e-7:raise ArithmeticError(('source replay',errors))
    return F0,W,t,x,z['witness'],z['weights'],errors


def dot(a,b):return np.einsum('...i,...i->...',a,b,optimize=True)


def norm(a):return np.sqrt(dot(a,a))


def pack(M):return np.array([(M[0,0]+M[1,1])/2,(M[0,0]-M[1,1])/2,M[0,1]])


def macro(X,p):
    a,b=X
    a=a-p@a;b=b-p@b
    l,ss,r=np.linalg.svd((a*p[:,None]).T@b)
    return float(np.sqrt(max(0,p@(dot(a,a)+dot(b,b))-2*ss.sum())))


def specs(W,B):
    T=B[None]@W[:,:,1:3];G=T@T.swapaxes(-1,-2);eig=np.linalg.eigvalsh(G)
    return dict(relative=float(abs(eig-1).max()),log=float(abs(np.log(eig)).max()),rms=float(np.sqrt(np.mean(np.log(eig)**2))))


class Locations:
    def __init__(self,F0,W,clock,x,B):
        self.F0=F0;self.clock=clock;self.kn=np.linspace(clock[0],clock[-1],CTRL_TIME)
        T=B[None]@W[:,:,1:3];e=np.linalg.eigvalsh(T@T.swapaxes(-2,-1));bad=abs(e-1).max(axis=(0,2))
        scores=bad.copy();sel=[]
        for unused in range(17):
            j=int(np.argmax(scores));sel.append(j)
            d=(x-x[j]+.5)%1-.5
            scores*=1-np.exp(-((d[:,0]/.115)**2+(d[:,1]/.21)**2))
        self.marks=x[sel];Wc=W[:,sel];self.C=Wc[:,:,0]
        e=Wc[:,:,1]/norm(Wc[:,:,1])[:,:,None]
        n=np.cross(Wc[:,:,1],Wc[:,:,2]);n/=norm(n)[:,:,None];f=np.cross(n,e)
        self.N=n;self.A=np.stack([np.broadcast_to(np.eye(3),(*n.shape[:2],3,3)),e[:,:,:,None]*e[:,:,None,:]-f[:,:,:,None]*f[:,:,None,:],
           e[:,:,:,None]*f[:,:,None,:]+f[:,:,:,None]*e[:,:,None,:]],axis=2)
        self.nd=DIR*len(sel)+6
        self.sym=np.array([np.eye(3),np.diag([1.,-1.,0]),np.diag([.5,.5,-1.]),
          [[0,1,0],[1,0,0],[0,0,0]],[[0,0,1],[0,0,0],[1,0,0]],[[0,0,0],[0,0,1],[0,1,0]]])
    def frames(self,t):
        j=np.searchsorted(self.clock,t,side='right')-1;j=int(np.clip(j,0,len(self.clock)-2))
        a=(t-self.clock[j])/(self.clock[j+1]-self.clock[j]);a=float(np.clip(a,0.,1.))
        return tuple((1-a)*v[j]+a*v[j+1] for v in (self.C,self.N,self.A))
    def deform(self,W,t,coeff,want=False):
        ctr,normal,mat=self.frames(t);b=parent.aff.time_basis(self.kn,np.array([t]))[0]
        c=b@coeff
        if want:vv=np.zeros((*W.shape,self.nd))
        G=np.eye(3)+np.einsum('i,ijk->jk',c[-6:],self.sym)
        out=W@G.T
        if want:vv[:,:,:,-6:]=np.einsum('pji,aki->pjka',W,self.sym,optimize=True)
        for i,(z,n,As) in enumerate(zip(ctr,normal,mat)):
            y=W[:,0]-z;T=W[:,1:3];h=np.exp(-dot(y,y)/(2*WIDTH**2))
            dy=np.einsum('pi,pki->pk',y,T,optimize=True);dh=-h[:,None]*dy/WIDTH**2
            dd=[]
            for k,(a,j) in enumerate(((0,0),(0,1),(1,1))):
                dd.append(h*(dy[:,a]*dy[:,j]/WIDTH**4-(dot(T[:,a],T[:,j])+dot(y,W[:,3+k]))/WIDTH**2))
            jet=np.column_stack([h,dh,*dd])
            def lin(A,b0):
                base=y@A.T+b0;dT=T@A.T
                V=jet[:,:,None]*base[:,None,:];V[:,1:3]+=h[:,None,None]*dT
                for k,(a,j) in enumerate(((0,0),(0,1),(1,1))):
                    V[:,3+k]+=h[:,None]*(W[:,3+k]@A.T)+dh[:,a,None]*dT[:,j]+dh[:,j,None]*dT[:,a]
                return V
            c4=c[4*i:4*i+4];A=np.einsum('i,ijk->jk',c4[1:],As)
            out+=lin(A,c4[0]*n)
            if want:
                vv[:,:,:,4*i]=jet[:,:,None]*n
                for j,AA in enumerate(As):vv[:,:,:,4*i+j+1]=lin(AA,0.)
        return (out,vv,b) if want else out
    def map_bound(self,C):
        vec=C[:,:-6].reshape(len(C),-1,4)
        return float(np.max(abs(vec[:,:,0]).sum(1)*.61/WIDTH+abs(vec[:,:,1:]).sum((1,2))*1.74+abs(C[:,-6:]).sum(1)))
    def whole(self,coeff):
        obj=self
        class Surface:
            def six(self,t,x):return obj.deform(obj.F0.six(t,x),t,coeff)
        return Surface()


def far_sets(W,quota):
    P=W[:,0];N=np.cross(W[:,1],W[:,2]);N/=norm(N)[:,None]
    ij=cKDTree(P).query_pairs(4.02,output_type='ndarray')
    minval=np.full(3,1.e9);sel=[]
    for ids in np.array_split(ij,max(1,len(ij)//140000)):
        if not len(ids):continue
        a,b=ids.T;d=P[a]-P[b];l=dot(d,d)
        x=dot(d,N[a]);y=dot(d,N[b]);e=dot(N[a]-N[b],N[a]-N[b])
        vals=np.stack([l/(2*np.maximum(abs(x),1.e-22)),l/(2*np.maximum(abs(y),1.e-22)),
              l/np.maximum(np.sqrt((x+y)**2+l*e)+abs(x+y),1.e-22)],axis=1)
        minval=np.minimum(minval,vals.min(0))
        for j in range(3):
            k=np.argsort(vals[:,j])[:quota]
            sel.extend((float(r),int(i),int(ii),j) for r,(i,ii) in zip(vals[k,j],ids[k]))
    keep=[]
    for j in range(3):keep+=sorted([z for z in sel if z[3]==j])[:quota]
    return minval,keep


def shape_data(W):
    T=W[:,1:3];L=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    n=np.cross(T[:,0],T[:,1]);n/=norm(n)[:,None]
    h=np.einsum('pid,pd->pi',W[:,3:],n,optimize=True)
    e=np.linalg.eigvalsh(L@h[:,[0,1,1,2]].reshape(-1,2,2)@L.swapaxes(1,2))
    return 1/np.max(abs(e),axis=1),n


def diameter_pairs(P,quota=4):
    h=ConvexHull(P).vertices;ii,jj=np.triu_indices(len(h),1);d=norm(P[h[ii]]-P[h[jj]])
    ids=np.argsort(d)[-quota:];return np.stack([h[ii[ids]],h[jj[ids]]],axis=1),float(d[ids[-1]])


def contact(W,t,base,B,coef,rate=1):
    T=B@W[:,1:3]
    eig=np.linalg.eigvalsh(T@T.swapaxes(-1,-2))
    ix=np.argsort(abs(eig-1).max(1))[-15:]
    focal,normals=shape_data(W);ifoc=np.argsort(focal)[:9]
    far,rows=far_sets(W,max(2,rate*3))
    return ix,ifoc,rows,dict(focal=float(focal.min()),remote=list(map(float,far)))


def remote(W,i,j,mode):
    d=W[i,0]-W[j,0];l=dot(d,d);ii=np.array([i,j])
    n=np.cross(W[ii,1],W[ii,2]);n/=norm(n)[:,None]
    x=d@n[0];y=d@n[1]
    if mode<2:return 1-2*RAD*abs((x,y)[mode])/l
    return 1-(2*RAD*abs(x+y)+RAD**2*dot(n[0]-n[1],n[0]-n[1]))/l


def prices(loc,W,t,B,coeff,rowspec,extra=None):
    T=[];f=1.e6;r=np.full(3,1.e6)
    for h,z in zip(t,W):
        ww=loc.deform(z,h,coeff);T.append(B@ww[:,1:3])
        foc,_=shape_data(ww);f=min(f,float(foc.min()))
        if extra is not None:
            for _,i,j,k in extra[len(T)-1]:
                v=remote(ww,i,j,k)
                if v<0:return None
    T=np.asarray(T);eg=np.linalg.eigvalsh(T@T.swapaxes(-1,-2))
    return dict(relative=float(abs(eg-1).max()),log=float(abs(np.log(eg)).max()),rms=float(np.sqrt(np.mean(np.log(eg)**2))),focal=f)


def main():
    tic=time.monotonic();F0,W,t,x,sup,w,replay=actual_parent();H,cert=certified_target()
    B=np.linalg.inv(np.linalg.cholesky(H(x)));world=Locations(F0,W,t,x,B);C=np.zeros((CTRL_TIME,world.nd));N=C.size
    wm=np.stack([F0.six(0,sup),F0.six(t[-1],sup)]);dia,origD=diameter_pairs(W[0,:,0])
    hist=[];base=specs(W,B);extra=[[] for unused in t]
    # All original grid phases are used, and shifted checks are true parent evaluations.
    xi=(parent.chart.grid(75,35)+[.39/75,.29/35])%1
    tv=np.linspace(0,t[-1],33);Vz=parent.old.sample(F0,xi,tv);VB=np.linalg.inv(np.linalg.cholesky(H(xi)))
    vbase=specs(Vz,VB);vbest=vbase;raw=base
    def marks(c):
        Y=[world.deform(q,ti,c)[:,0] for q,ti in zip(wm,[0,t[-1]])];return macro(Y,w)
    initial_mark=marks(C)
    def supporting(c,iteration):
        rows=[];rhs=[];cones=[]
        def scalar(v,i,j):rows.append(np.r_[-i,0.][None]);rhs.append(np.array([v]));cones.append(clarabel.NonnegativeConeT(1))
        def soc(value,load,eta):
            rr=(load[:,0,0]+load[:,1,1])/2
            off=(load[:,0,0]-load[:,1,1])/2
            J=np.vstack([rr,off,load[:,0,1]]);rows.append(-np.column_stack([J,eta]));rhs.append(pack(value));cones.append(clarabel.SecondOrderConeT(3))
        sstat=[]
        for j,(tm,z) in enumerate(zip(t,W)):
            ww=world.deform(z,tm,c);ix,ifoc,pairs,st=contact(ww,tm,world,B,c)
            extra[j]=sorted(set(extra[j]+pairs),key=lambda y:y[0])[:30]
            all_ids=sorted(set(ix.tolist()+ifoc.tolist()+[a for pp in extra[j] for a in pp[1:3]]))
            ids=np.array(all_ids);loc={a:i for i,a in enumerate(ids)}
            y,d,b=world.deform(z[ids],tm,c,True);sstat.append(st)
            def lift(A):return np.einsum('t,kab->tkab',b,A,optimize=True).reshape(N,2,2)
            for v in ix:
                a=loc[v];T=B[v]@y[a,1:3];V=np.einsum('ij,jdk->kid',B[v],d[a,1:3]);G=T@T.T;dG=V@T.T+T@V.swapaxes(1,2)
                g=lift(dG)
                for sg in (-1.,1.):soc(sg*(G-np.eye(2)),sg*g,np.array([1.,0,0]))
            for v in ifoc:
                a=loc[v];T=y[a,1:3];tt=np.einsum('ijk->kij',d[a,1:3]);G=T@T.T;L=np.linalg.inv(np.linalg.cholesky(G))
                normal=np.cross(T[0],T[1]);nn=norm(normal);normal/=nn
                dn=np.cross(tt[:,0],T[1])+np.cross(T[0],tt[:,1]);dn=(dn-(dn@normal)[:,None]*normal)/nn
                h=(y[a,3:]@normal)[[0,1,1,2]].reshape(2,2)
                dh=np.einsum('idk,d->ki',d[a,3:],normal)+(y[a,3:]@dn.T).T;dh=dh[:,[0,1,1,2]].reshape(-1,2,2)
                dg=tt@T.T+T@tt.swapaxes(1,2)
                for sg in (-1.,1.):
                    soc(L@(G+sg*RAD*h)@L.T-2e-6*np.eye(2),lift(L@(dg+sg*RAD*dh)@L.T),np.zeros(3))
            for _,vi,uj,mode in extra[j]:
                i,k=loc[vi],loc[uj];y0=y[[i,k]];dd=d[[i,k]]
                val=remote(y0,0,1,mode);aa=np.zeros(world.nd)
                for f in range(world.nd):
                    v=dd[:,:,:,f]*2e-6
                    aa[f]=(remote(y0+v,0,1,mode)-remote(y0-v,0,1,mode))/4e-6
                scalar(val-1e-6,np.outer(b,aa).ravel(),0)
        yd,delta,b=world.deform(W[0,dia.ravel()],0,c,True)
        for i in range(0,len(yd),2):
            dist=yd[i,0]-yd[i+1,0];l=norm(dist)
            load=-(dist/l)@(delta[i,0]-delta[i+1,0]);scalar(DMAX-l,np.outer(b,load).ravel(),0)
        # Actual weighted all-O(3) position is priced again after every world update.
        qs=[];ders=[]
        for ti,q in zip([0,t[-1]],wm):
            y,v,b=world.deform(q,ti,c,True);qs.append(y[:,0]);ders.append((v[:,0],b))
        mv=macro(qs,w);load=np.zeros(N)
        for j,(v,b) in enumerate(ders):
            m=np.zeros(world.nd)
            for f in range(world.nd):
                a=[q.copy() for q in qs];bb=[q.copy() for q in qs]
                a[j]+=2e-6*v[:,:,f];bb[j]-=2e-6*v[:,:,f];m[f]=(macro(a,w)-macro(bb,w))/4e-6
            load+=np.outer(b,m).ravel()
        scalar(mv-.3*DMAX-.001,load,0)
        A=sparse.csc_matrix(np.vstack(rows));b=np.concatenate(rhs);I=sparse.eye(N+1,format='csc')
        trust=.0038;box=np.r_[np.full(N,trust),1.]
        A=sparse.vstack([A,I,-I],format='csc');bb=np.r_[b,box,box[:-1],0.]
        cones.extend([clarabel.NonnegativeConeT(N+1),clarabel.NonnegativeConeT(N+1)])
        P=sparse.diags(np.r_[np.full(N,3.),1e-6],format='csc')
        opt=clarabel.DefaultSettings();opt.verbose=False;opt.max_iter=85;opt.tol_gap_abs=4e-8
        sol=clarabel.DefaultSolver(P,np.r_[np.zeros(N),1.],A,bb,cones,opt).solve()
        diag=dict(status=str(sol.status),soc=sum(isinstance(k,clarabel.SecondOrderConeT) for k in cones),min_focal=min(z['focal'] for z in sstat),
            min_remote=float(np.min([z['remote'] for z in sstat])))
        if str(sol.status) not in ('Solved','AlmostSolved'):return None,diag
        diag['predicted']=float(sol.x[-1]);return np.array(sol.x[:-1]).reshape(c.shape),diag
    for it in range(5):
        dc,diag=supporting(C,it);ev=dict(step=it,cone=diag,accepted=False,lines=[])
        if dc is None:hist.append(ev);break
        for a in (1.,.5,.25,.125,.0625,.03125,.015625):
            new=C+a*dc
            if world.map_bound(new)>.48:continue
            pr=prices(world,W,t,B,new,None,extra)
            if pr is None or pr['relative']>=raw['relative']-2e-6 or pr['focal']<RAD+1.5e-5:ev['lines'].append([a,'data',pr]);continue
            vh=prices(world,Vz,tv,VB,new,None)
            if vh['relative']>=vbest['relative']-2e-6 or vh['focal']<RAD+1.5e-5:ev['lines'].append([a,'held',vh]);continue
            dnew,d=diameter_pairs(world.deform(W[0],0,new)[:,0]);mv=marks(new)
            if d>DMAX or mv<.3*DMAX+.001:ev['lines'].append([a,'marks or diameter',d,mv]);continue
            sr=1e5
            for ti,zz in zip(tv[::3],Vz[::3]):
                mi,_=far_sets(world.deform(zz,ti,new),2);sr=min(sr,float(mi.min()))
            if sr<RAD+1.5e-5:ev['lines'].append([a,'held remote',sr]);continue
            C=new;vbest=vh;raw=pr;dia=np.unique(np.vstack([dia,dnew]),axis=0)
            ev.update(accepted=True,alpha=a,validation=vh,macro=mv,diameter=d,remote=sr);break
        hist.append(ev);print('REAL FIXED METRIC STEP',it,ev['accepted'],raw,vbest,flush=True)
        np.savez_compressed('actual-world-update-against-certified-fixed-torus-metric.npz',controls=C,knots=world.kn,centers=world.C,
            normal=world.N,matrices=world.A,clock=t,markers=sup,weights=w)
        Path('fixed-metric-actual-world-step-history.json').write_text(json.dumps(hist))
        if not ev['accepted']:break
    true=world.whole(C);ih=np.linspace(0,t[-1],97)
    xx=(parent.chart.grid(113,53)+[.219/113,.149/53])%1
    audit=parent.geometry(true,xx,ih,sup,w,ext_n=3)
    ff=parent.old.sample(true,xx,ih);spec=specs(ff,np.linalg.inv(np.linalg.cholesky(H(xx))))
    result=dict(origin_replay=replay,regularity_radius=RAD,diameter_cap=DMAX,target_curvature_bound=cert['new_curvature_upper'],
        base=base,initial_validation=vbase,actual=raw,validation=vbest,independent=spec,geometry=audit,
        original_mark=initial_mark,accepted=sum(r['accepted'] for r in hist),ambient_lipschitz_upper=world.map_bound(C),seconds=time.monotonic()-tic)
    Path('actual-world-into-certified-fixed-target-result.json').write_text(json.dumps(result))
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)
if __name__=='__main__':main()
