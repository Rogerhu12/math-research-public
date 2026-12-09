"""Continue the actual corrected outer annulus. All new world functions vanish through order two at both ends."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.optimize import linprog

from r940_sew_a_complete_developable_polar_disk_to_the_actual_185_step_sphere_using_only_jets_from_one_side import (
    Actual, Grid, FreeWorld, measurements, open_knots, monotone
)
from r940_fit_one_curvature_compatible_rotational_metric_and_two_certifiably_invertible_shears_on_the_real_elliptic_sphere import (
    bfun, material_basis, evaluate
)
from r940_release_the_actual_elliptic_polar_height_and_jointly_correct_both_grids_of_the_frozen_complete_metric import samples

SEAM=.95
DONOR=(SEAM,-1.6,-1.6,.32,.035)
SLOTS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))

def periodic_basis(theta,count):
    h=2*np.pi/count;position=np.mod(theta,2*np.pi)/h
    j=np.floor(position).astype(int);x=position-j
    value=np.column_stack(((1-x)**3,3*x**3-6*x*x+4,-3*x**3+3*x*x+3*x+1,x**3))/6
    first=np.column_stack((-3*(1-x)**2,9*x*x-12*x,-9*x*x+6*x+3,3*x*x))/(6*h)
    second=np.column_stack((6*(1-x),18*x-12,6-18*x,6*x))/(6*h*h)
    knots=(j[:,None]+np.arange(-1,3))%count
    folded=np.minimum(knots%(count//2),count//2-knots%(count//2))
    sx=np.where((knots<count//4)|(knots>3*count//4),1.,-1.)
    sx=np.where((knots==count//4)|(knots==3*count//4),0.,sx)
    sz=np.where(knots<count//2,1.,-1.)
    sz=np.where((knots==0)|(knots==count//2),0.,sz)
    return folded,(sx,np.ones_like(sz),sz),(value,first,second)

class Local:
    def __init__(self,A,r,u,k,count):
        self.s=r;self.u=u;self.k=k;self.count=count
        n=len(k)-4;na=count//4+1;self.cols=(n-6)*na
        inside=r<SEAM;normalized=np.minimum(1.,r/SEAM)
        b=bfun(k,3);span=np.searchsorted(k,normalized,side='right')-1
        ri=np.clip(span[:,None]+np.arange(-3,1),0,n-1)
        valid=(ri>=3)&(ri<n-3)&inside[:,None]
        radial=[]
        for d in range(3):
            rg=np.take_along_axis(b(normalized,nu=d),ri,axis=1)/SEAM**d
            radial.append(np.where(valid,rg,0.))
        fi,sign,ang=periodic_basis(u,count)
        greville=np.array([np.mean(k[i+1:i+4]) for i in range(n)])
        radius=BSpline(A.t.kt,A.c,5)(SEAM*greville)
        scale=np.minimum(1.,((k[4:]-k[:-4])/.19)**2)*np.minimum(1.,(radius*(2*np.pi/count)/.42)**2)
        nr=len(r);rows=np.broadcast_to(np.arange(nr)[:,None,None],(nr,4,4)).ravel()
        col=np.clip(ri-3,0,n-7)[:,:,None]*na+fi[:,None,:]
        self.D=[]
        for axis in range(3):
            group=[]
            for dr,du in SLOTS:
                values=(radial[dr]*scale[ri])[:,:,None]*(ang[du]*sign[axis])[:,None,:]
                mat=sparse.csr_matrix((values.ravel(),(rows,col.ravel())),shape=(nr,self.cols))
                mat.eliminate_zeros();group.append(mat)
            self.D.append(group)
    def field(self,z):
        out=self.base.copy()
        for a in range(3):
            for j in range(6):out[:,j,a]+=self.D[a][j]@z[a]
        return out

def symmetric(a,b,c):
    return np.stack((a,b,b,c),axis=1).reshape(-1,2,2)

def pencil(B,G):
    L=np.linalg.cholesky(G);I=np.linalg.inv(L)
    vals,vec=np.linalg.eigh(I@B@I.swapaxes(1,2))
    return vals,I.swapaxes(1,2)@vec

def first_jet_rows(w,s,u,A,k,p):
    # Coefficients of d(measurement) in the six scalar jets of an arbitrary world perturbation.
    X=w[:,0];d=w[:,1:3];sec=w[:,3:6];N=np.cross(d[:,0],d[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    G=d@d.swapaxes(1,2)
    h=np.einsum('nd,njd->nj',N,sec);B=symmetric(h[:,0],h[:,1],h[:,2])
    th,ts,tu,rv,rs,rt=material_basis(s,u,k,p)
    x=A.t.L*s+rv;Jx=np.stack((A.t.L+rs+rt*ts,rt*tu),1);Ju=np.stack((ts,tu),1)
    radial=BSpline(A.t.kt,A.c,5);C=radial(np.clip(x/A.t.L,0.,1.))
    J=np.stack((Jx,C[:,None]*Ju),1);H=J.swapaxes(1,2)@J
    lam,Z=pencil(G,H);curv,V=pencil(B,G)
    kernel=np.zeros((len(s),6,3,6));gi=np.linalg.inv(G)
    conn=gi@d@sec.swapaxes(1,2)
    for j,idx,sign in [(0,1,1.),(1,0,-1.)]:
        z=Z[:,:,idx];tangent=np.einsum('ni,nid->nd',z,d)
        kernel[:,j,:,1:3]=2*sign*tangent[:,:,None]*z[:,None,:]
    for j,idx,sign in [(2,1,.95),(3,0,-.95)]:
        z=V[:,:,idx];tangent=np.einsum('ni,nid->nd',z,d)
        pq=np.stack((z[:,0]**2,2*z[:,0]*z[:,1],z[:,1]**2),1)
        gterm=np.einsum('nij,nj->ni',conn,pq)
        kernel[:,j,:,1:3]=-sign*(N[:,:,None]*gterm[:,None,:]+2*curv[:,idx,None,None]*tangent[:,:,None]*z[:,None,:])
        kernel[:,j,:,3:]=sign*N[:,:,None]*pq[:,None,:]
    kernel[:,4,:,0]=2/9.50*X/np.linalg.norm(X,axis=1)[:,None]
    kernel[:,5,:,0]=-N*A.A
    load=(X-1.90*N)*A.A
    Q=np.einsum('nij,njd,nd->ni',gi,d,load)
    kernel[:,5,:,1:3]=N[:,:,None]*Q[:,None,:]
    return kernel,lam,Z,(C,radial(np.clip(x/A.t.L,0.,1.),nu=1)/A.t.L,Jx,Ju,th,ts,tu,rt)

def material_columns(s,u,k,p,eigenvectors,eigenvalues,aux,free):
    C,Cp,Jx,Ju,th,ts,tu,rt=aux
    B=bfun(k,3);base=B(s)[:,3:-3];slope=B(s,nu=1)[:,3:-3];n=base.shape[1]
    R,T=[a.reshape(n,-1) for a in np.split(p,2)];m=R.shape[1];freq=2*np.arange(m)
    Rst=-(slope@R*np.sin(th[:,None]*freq))@freq
    Rtt=-(base@R*np.cos(th[:,None]*freq))@(freq**2)
    rv=np.zeros((len(s),2,len(free)))
    for c,j in enumerate(free):
        block,idx=divmod(int(j),n*m);i,l=divmod(idx,m);b=base[:,i];bs=slope[:,i]
        if block==0:
            a=2*l;co=np.cos(a*th);si=np.sin(a*th)
            dx=b*co;dxs=bs*co-a*b*si*ts;dxu=-a*b*si*tu
            dts=0.;dtu=0.
        else:
            a=2*l+2;co=np.cos(a*u);si=np.sin(a*u)
            dt=b*si;dts=bs*si;dtu=a*b*co
            dx=rt*dt;dxs=(Rst+Rtt*ts)*dt+rt*dts;dxu=Rtt*tu*dt+rt*dtu
        for which,idx,sgn in ((0,1,-1.),(1,0,1.)):
            z=eigenvectors[:,:,idx];v0=z[:,0];v1=z[:,1]
            an=np.sum(Jx*z,axis=1);at=np.sum(Ju*z,axis=1)
            dh=2*(an*(v0*dxs+v1*dxu)+C*Cp*dx*at**2+C**2*at*(v0*dts+v1*dtu))
            rv[:,which,c]=sgn*eigenvalues[:,idx]*dh
    return rv

def combine(sets):
    class Joint:pass
    G=Joint();G.s=np.concatenate([a.s for a in sets]);G.u=np.concatenate([a.u for a in sets])
    G.cuts=np.cumsum([0]+[len(a.s) for a in sets]);G.base=np.concatenate([a.base for a in sets])
    G.cols=sets[0].cols
    G.D=[[sparse.vstack([a.D[i][j] for a in sets],format='csr') for j in range(6)] for i in range(3)]
    return G

def make_grid(A,old,nr,nu,off,k,count):
    focus=SEAM+np.arange(-85,33)*.05/32
    r=np.unique(np.r_[np.arange(21)/20,(np.arange(nr)+off)/nr,focus])
    angles=(np.arange(nu)+.461*off)*2*np.pi/nu
    g=Grid(A,r,angles);g.prepare(SEAM,.02);g.form(-1.6,-1.6)
    previous=FreeWorld(g,g.field(.32,.035),SEAM,old['world_knots'])
    base=previous.world(old['world']);del previous
    local=Local(A,g.r.v,g.u.v,k,count);local.base=base
    return local

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    sd,wd,td,cd,old=[np.load(f) for f in sys.argv[2:7]]
    out=Path(sys.argv[7]);out.mkdir(exist_ok=True,parents=True);A=Actual(sd,wd,td,cd)
    k=np.sort(np.r_[open_knots(3,22),.895,.925,.945,.961,.976,.986,.994])
    kc=old['material_knots'];n=len(kc)-10
    pp=[np.pad(a.reshape(n,-1),((0,0),(0,3))).ravel() for a in np.split(old['material'],2)]
    p=np.concatenate(pp);m=len(pp[0])//n
    free=np.flatnonzero(np.tile(np.repeat(kc[np.arange(3,len(kc)-7)+4]<=SEAM,m),2))
    count=cfg['periodic_controls']
    sets=[make_grid(A,old,*g,k,count) for g in ((103,112,.371),(187,160,.653))]
    G=combine(sets);del sets
    z=np.zeros((3,G.cols));history=[];keep=[set() for _ in range(6)];trust=1.;done=0
    def calc(zz,pr):
        w=Local.field(G,zz);return w,measurements(w,G.s,G.u,A.C,A.c,kc,pr,A.A)
    w,v=calc(z,p);start=v.max(0)
    if start[4]>=1 or start[5]>=0:raise ValueError('point-diameter or support on finer bank '+str(start))
    restoring=max(start[2:4])>=1
    focal=min(.996,max(.988,max(start[2:4])+.00025));limit=(focal,focal,.9991,-.025)
    nonzero=np.concatenate([G.D[a][0].getnnz(axis=0)>0 for a in range(3)])
    def save(a):
        peaks=[v[b:e].max(0).tolist() for b,e in zip(G.cuts,G.cuts[1:])]
        rec=dict(steps=done,alpha=a,banks=peaks,registration_factors=monotone(kc,p,A.C.vs))
        print('ACTUAL_SPARSE_PERIODIC_ANNULUS',json.dumps(rec),flush=True);history.append(rec)
        np.savez_compressed(out/'local-world-on-the-complete-sewn-cap-and-real-comparison.npz',new_world=z,new_knots=k,angular_count=count,comparison=p,comparison_knots=kc)
        (out/'actual-progress.json').write_text(json.dumps(history))
    save(0.)
    for it in range(cfg['iterations']):
        if restoring and v[:,2:4].max()<.996:restoring=False
        ids=samples(v,G,keep);sel=np.unique(np.concatenate(ids));remap=[np.searchsorted(sel,j) for j in ids]
        ww=w[sel];ss=G.s[sel];uu=G.u[sel];ker,lam,V,aux=first_jet_rows(ww,ss,uu,A,kc,p)
        mat=material_columns(ss,uu,kc,p,V,lam,aux,free);blocks=[];oldval=[]
        for j,js in enumerate(remap):
            ix=sel[js];bank=[]
            for ax in range(3):
                group=sum(G.D[ax][q][ix].multiply(ker[js,j,ax,q,None]) for q in range(6))
                bank.append(group)
            dm=mat[js,j] if j<2 else np.zeros((len(ix),len(free)))
            ep=-np.ones((len(ix),1)) if j<2 else np.zeros((len(ix),1))
            blocks.append(sparse.hstack([*bank,sparse.csr_matrix(dm),sparse.csr_matrix(ep)],format='csr'))
            oldval.extend(v[ix,j])
        Jac=sparse.vstack(blocks,format='csr');oldval=np.array(oldval);ng=len(ids[0])+len(ids[1])
        rhs=-oldval+np.r_[np.zeros(ng),*[np.full(len(ids[j+2]),x) for j,x in enumerate(limit)]]
        if it==0:
            rng=np.random.default_rng(20261209);dz=rng.normal(size=z.shape)*.03;dp=np.zeros_like(p);dp[free]=rng.normal(size=len(free))*.002
            pred=Jac@np.r_[dz.ravel(),dp[free],0.]
            delta=np.stack([np.stack([G.D[a][j][sel]@dz[a] for j in range(6)],1) for a in range(3)],axis=2)
            h=3e-7
            lo=measurements(ww-h*delta,ss,uu,A.C,A.c,kc,p-h*dp,A.A)
            hi=measurements(ww+h*delta,ss,uu,A.C,A.c,kc,p+h*dp,A.A)
            fd=np.concatenate([(hi[js,j]-lo[js,j])/(2*h) for j,js in enumerate(remap)])
            err=np.max(abs(fd-pred)/(1+abs(fd)))
            print('INDEPENDENT_COMBINED_DIFFERENTIAL',float(err),flush=True)
            if err>2e-5:raise ValueError('unresolved true six-measure differential')
        bounds=np.r_[.025*nonzero,np.where(free<len(p)//2,.021,.007)]*trust
        eps_bounds=[(0,None)];objective=np.r_[np.zeros(z.size+len(free)),1.]
        if restoring:
            nf=len(ids[2])+len(ids[3])
            penalty=np.r_[np.zeros(ng),-np.ones(nf),np.zeros(len(oldval)-ng-nf)]
            Jac=sparse.hstack((Jac,sparse.csr_matrix(penalty[:,None])),format='csr')
            rhs[ng:ng+nf]-=focal;eps_bounds.append((.993,None));objective=np.r_[objective,12.]
        fit=linprog(objective,A_ub=Jac,b_ub=rhs,bounds=[(-b,b) for b in bounds]+eps_bounds,method='highs')
        if not fit.success:
            print('NO_ACCEPTED_PROPOSAL',fit.message,flush=True);break
        dz=fit.x[:z.size].reshape(z.shape);dp=np.zeros_like(p);dp[free]=fit.x[z.size:z.size+len(free)]
        initial=v[:,:2].max();previous_focal=v[:,2:4].max();accepted=False
        for a in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625,.001953125,.0009765625):
            zz=z+a*dz;pr=p+a*dp
            if min(monotone(kc,pr,A.C.vs))<=.12:continue
            nw,nv=calc(zz,pr);mx=nv.max(0)
            if restoring:
                ok=(max(mx[2:4])<previous_focal-1e-6 and mx[4]<=.9991 and mx[5]<=-.025 and
                    max(mx[:2])+12*max(.993,max(mx[2:4])) < initial+12*max(.993,previous_focal)-1e-7)
            else:ok=max(mx[:2])<initial-1e-7 and np.all(mx[2:]<=np.asarray(limit)+2e-12)
            if ok:
                z,p,w,v=zz,pr,nw,nv;done+=1;accepted=True;save(a);trust=min(1.,trust*1.13);break
            for j in range(6):keep[j].update(map(int,np.argpartition(nv[:,j],-7)[-7:]))
        if not accepted:
            trust*=.5
            if trust<.006:break
    del G,w,v
    fine=make_grid(A,old,231,218,.089,k,count)
    result=measurements(fine.field(z),fine.s,fine.u,A.C,A.c,kc,p,A.A).max(0)
    print('INDEPENDENT_SPARSE_ANNULUS',result.tolist(),flush=True)
    (out/'independent-sparse.json').write_text(json.dumps(result.tolist()))
if __name__=='__main__':main()
