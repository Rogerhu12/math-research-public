"""Shoot both physical torus periods with a signed parallel and five
trace-free affine controls. Each contact step is returned to the two
period equations before its actual focal, chord and spectrum are compared.
"""
from pathlib import Path
import json
import numpy as np
from scipy.linalg import expm,expm_frechet
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from scipy.interpolate import PchipInterpolator
from released_world_and_full_metric import Base,Mesh,E,sync,weights
from anchored_positive_physical_pairs import map_at
from constant_area_parallel_repair import frame,material,report
from compact_world_parallel_repair import reps
from harm_world import Periods
from anchor_product_target import Tensor

R=.265521983
class Station:
    def __init__(self,base,t,sh,q,area,Q):
        self.t=t;self.sh=sh;self.q=q;self.n=int(np.prod(sh));self.area=area;self.Q=Q
        u,_=sync(t);z,J=map_at(u,q,base.layers);W=base.f.at(u,z)
        T=W[:,1:3];N,_,G,_,_=frame(W)
        B=np.einsum('nsc,nc->ns',W[:,3:],N)[:,[0,1,1,2]].reshape(-1,2,2)
        self.X=W[:,0];self.N=N;self.T=J.transpose(0,2,1)@T;self.D=J.transpose(0,2,1)@(-B@np.linalg.solve(G,T))
    def model(self,y,der=False,go=True):
        P=np.tensordot(y[:5],E,axes=1);L=expm(P);d=y[5]
        T=self.T-d*self.D;T1=T@L.T;G=T1@T1.transpose(0,2,1)
        Q=np.linalg.inv(np.linalg.cholesky(G));iv=Q.transpose(0,2,1)@Q
        rho=np.sqrt(np.linalg.det(G));n=self.n;rho0=rho[:n].mean()
        s=np.sqrt(self.area/rho0);tp=Periods(T1[:n].reshape(*self.sh,2,3));H=tp.H
        hd=np.sqrt(np.linalg.det(H));per=np.array([np.log(H[0,0]/hd),H[0,1]/hd])
        if der:
            dL=[expm_frechet(P,b,compute_expm=False) for b in E]
            dT=np.array([*(T@h.T for h in dL),-self.D@L.T]);half=dT@T1.transpose(0,2,1)[None]
            dG=half+half.transpose(0,1,3,2);tr=.5*np.einsum('nij,bnji->bn',iv,dG)
            logs=-.5*(tr[:,:n]@rho[:n])/(n*rho0);D=tp.D.reshape(n,2,2);C=rho[:n,None,None]*iv[:n]
            dC=tr[:,:n,None,None]*C[None]-C[None]@dG[:,:n]@iv[None,:n]
            dH=np.einsum('nki,bnkl,nlj->bij',D,dC,D,optimize=True)/n
            ht=.5*np.einsum('ij,bji->b',np.linalg.inv(H),dH)
            pr=np.stack((dH[:,0,0]/H[0,0]-ht,(dH[:,0,1]-H[0,1]*ht)/hd))
        else:pr=None
        if not go:return per,pr
        X=(self.X-d*self.N)@L.T;V=self.N@np.linalg.inv(L);length=np.linalg.norm(V,axis=1)
        N=V/length[:,None];B=-(T@self.D.transpose(0,2,1))/length[:,None,None]
        k,Z=np.linalg.eigh(Q@B@Q.transpose(0,2,1));k/=s;Z=Q.transpose(0,2,1)@Z
        eg,W=np.linalg.eigh(self.Q@G@self.Q.transpose(0,2,1)*s*s);W=self.Q.transpose(0,2,1)@W
        if der:
            dX=np.array([*((self.X-d*self.N)@h.T for h in dL),-self.N@L.T]);li=np.linalg.inv(L)
            dV=np.array([*(-V@h@li for h in dL),np.zeros_like(V)])
            dn=np.einsum('ni,bni->bn',N,dV)/length
            dNN=dV/length[None,:,None]-dn[:,:,None]*N
            dB=-dn[:,:,None,None]*B
            dB[5]+=self.D@self.D.transpose(0,2,1)/length[:,None,None]
        tree=cKDTree(X);val=[];row=[];tag=[];feet=[]
        for col,sg in ((0,-1),(1,1)):
            ev=sg*(eg[:,col]-1)
            for i in reps(ev,self.q,2 if der else 1):
                val.append(ev[i]);tag.append(0);feet.append(self.q[i])
                if der:
                    u=W[i,:,col];row.append(sg*(s*s*np.einsum('i,bij,j->b',u,dG[:,i],u)+2*eg[i,col]*logs))
            curv=sg*R*k[:,col]
            for i in reps(curv,self.q,3 if der else 1):
                val.append(curv[i]);tag.append(1);feet.append(self.q[i])
                if der:
                    u=Z[i,:,col];row.append(sg*R*(np.einsum('i,bij,j->b',u,dB[:,i]/s-k[i,col]*dG[:,i],u)-k[i,col]*logs))
            _,idx=tree.query(X+sg*R/s*N,k=min(22,len(X)))
            delta=X[idx]-X[:,None];den=np.einsum('nki,nki->nk',delta,delta)
            ss=2*sg*R/s*np.einsum('nki,ni->nk',delta,N)/np.maximum(den,1e-24);ss[den<1e-13]=-np.inf
            jj=ss.argmax(axis=1);arr=ss[np.arange(len(X)),jj]
            for i in reps(arr,self.q,3 if der else 1):
                v=idx[i,jj[i]];vv=X[v]-X[i];ll=vv@vv;y0=arr[i]
                feet.extend([self.q[i],self.q[v]]);val.append(y0);tag.append(2)
                if der:
                    dd=dX[:,v]-dX[:,i]
                    row.append(2*sg*R/(s*ll)*(dd@N[i]+dNN[:,i]@vv)-y0*(2*(dd@vv)/ll+logs))
        tag=np.asarray(tag);val=np.asarray(val)
        return per,pr,np.array([val[tag==i].max() for i in range(3)]),val,np.asarray(row),tag,np.array(feet),s
def shoot(st,y,target,iterations=8):
    scale=np.array([1.]*5+[.22]);hist=[]
    for step in range(iterations):
        p,G=st.model(y,True,False);err=np.linalg.norm(p-target);hist.append(err)
        if err<2e-9:break
        A=G*scale;v=-scale*(np.linalg.lstsq(A,p-target,rcond=1e-11)[0])
        v*=min(1.,.07/max(1e-16,np.linalg.norm(v[:5])),.012/max(1e-16,abs(v[5])))
        accepted=False
        for h in (1.,.5,.25,.125,.0625):
            x=y+h*v
            if abs(x[5])>.075 or np.linalg.norm(x[:5])>.36:continue
            if np.linalg.norm(st.model(x,False,False)[0]-target)<err:
                y=x;accepted=True;break
        if not accepted:break
    return y,hist
def score(z):return max(0.,z[1:].max()-.9985)+.012*z[0]
def contact(st,y,target):
    history=[]
    for step in range(6):
        per,g,z,val,row,tag,ft,s=st.model(y,True);A=np.column_stack((row,-(tag!=0).astype(float),-(tag==0).astype(float)))
        eq=np.column_stack((g,np.zeros((2,2))))
        bounds=[(-.027,.027)]*5+[(-.008,.008),(.997,None),(0.,None)]
        res=linprog([0.]*6+[1.,.012],A_ub=A,b_ub=-val,A_eq=eq,b_eq=target-per,bounds=bounds,method='highs')
        if not res.success:break
        found=False;tests=[]
        for h in (1.,.5,.25,.125,.0625):
            yy=y+h*res.x[:6]
            if abs(yy[5])>.07 or np.linalg.norm(yy[:5])>.34:continue
            yy,_=shoot(st,yy,target,4)
            p,_,v,*_=st.model(yy,False);e=np.linalg.norm(p-target);tests.append([h,e,*v])
            if e<3e-7 and score(v)<score(z)-2e-6:
                y=yy;found=True;break
        history.append([step,found,tests])
        if not found:break
    return y,history
class Bank:
    def __init__(self,base,sh,offset,extra,tg,coef):
        self.base=base;self.sh=sh;self.q=np.vstack((material(sh,offset),extra));n=int(np.prod(sh))
        t0=base.fields(0.,self.q);t1=base.fields(1.,self.q)
        self.area=np.linalg.norm(np.cross(t0[:n,0],t0[:n,1]),axis=1).mean()
        S=(t0@t0.transpose(0,2,1)+(1.017**2)*t1@t1.transpose(0,2,1))/2
        self.Q=Tensor(self.q).point(coef,tg)@np.linalg.inv(np.linalg.cholesky(S))
    def at(self,t):return Station(self.base,t,self.sh,self.q,self.area,self.Q)
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);base=Base(p)
    prior=np.load(p/'first_world_and_common_tensor_on_the_released_equal_area_torus.npz')
    coef=prior['tensor'];norm=float(prior['common_scalar']);dat=Bank(base,(25,31),.3188,np.empty((0,2)),norm,coef)
    t0=dat.at(0.);zero=np.zeros(6);zero[5]=.0114
    target=t0.model(zero,False,False)[0]
    ts=np.unique(np.r_[0.,1/32,1/16,1/16+15/16*base.f.time,np.linspace(0,1,49)])
    coords=[zero];pure=[zero];old=[];new=[];steps=[];feet=[];closed=[];before=[]
    for t in ts:
        st=dat.at(t);orig=np.r_[weights(t)@prior['affine'],sync(t)[1]]
        v0=st.model(orig,False);old.append([*v0[0],*v0[2]])
        if t<=1/16:
            yy=zero.copy();pp=yy.copy();h=[]
        else:
            # Start at the preceding *constrained* exact-period root to
            # avoid independently selecting different return branches.
            pp,_=shoot(st,coords[-1].copy(),target)
            yy,h=contact(st,pp.copy(),target)
        pp0=st.model(pp,False);vv=st.model(yy,False)
        if t==0:coords=[];pure=[]
        coords.append(yy);pure.append(pp);steps.append(sum(w[1] for w in h))
        new.append([*vv[0],*vv[2]]);before.append([*pp0[0],*pp0[2]])
        feet.extend(vv[6]);closed.append(np.linalg.norm(vv[0]-target))
    C=np.array(coords);C=np.rint(C*2**36)/2**36
    # 57/5000 is the exact initial offset of the existing body.
    C[ts<=1/16,5]=.0114
    spline=PchipInterpolator(ts,C,axis=0);extra=np.unique(np.array(feet),axis=0)
    check=Bank(base,(39,47),.7961,extra,norm,coef)
    tinit=check.at(0.);tar=tinit.model(zero,False,False)[0]
    held=np.unique(np.r_[ts,(ts[:-1]+ts[1:])/2,(np.arange(97)+.624)/97])
    first=[];out=[];hfeet=[];scales=[]
    for t in held:
        st=check.at(t);x=spline(t);oldx=np.r_[weights(t)@prior['affine'],sync(t)[1]]
        d=st.model(x,False);basev=st.model(oldx,False)
        out.append([*d[0]-tar,*d[2]]);first.append([*basev[0]-tar,*basev[2]])
        hfeet.append(d[6]);scales.append(d[-1])
    out=np.array(out);first=np.array(first);k=out[:,3:].max(axis=1).argmax()
    sh=check.at(1.);y=C[-1];aff=expm(np.tensordot(y[:5],E,axes=1))
    f=json.loads((p/'globally-bounded-initial-and-terminal-areas-of-the-direct-cartesian-torus.json').read_text())
    raw=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz')
    labels=f['exact_material_labels'];chord=raw['raw_chord_labels'].tolist();zz=np.asarray(labels+chord)
    from directed_marked_terminal_shoot import mark_prices
    M=mark_prices(base,zz,len(labels),f['signed_measures'],y,aff,scales[-1],.0114)
    z=dict(nodes=len(ts),held=len(held),material_sites=len(check.q),steps=int(sum(steps)),target=target.tolist(),
        shooting_before_cell_contacts=np.max(np.abs(np.array(before)[:,:2]-target),axis=0).tolist(),
        old_range=abs(first).max(axis=0).tolist(),new_range=abs(out).max(axis=0).tolist(),
        maximum_node_residual=max(closed),worst_held_time=held[k],d_range=[C[:,5].min(),C[:,5].max()],
        max_affine_norm=np.linalg.norm(C[:,:5],axis=1).max(),terminal_spectral_shape=aff.tolist(),actual_sampled_marks=M)
    np.savez_compressed(o/'period_shooting_and_geometry_on_the_released_torus.npz',controls=C,times=ts,
        after_return=new,before_contact=before,parent=old,steps=steps,held=held,held_child=out,held_parent=first,feet=hfeet,area_scales=scales)
    report(o,'signed_parallel_and_five_affine_period_shooting_with_true_contact_projection.json',z)
    print('true-period-shoot-and-contact',z,flush=True)
if __name__=='__main__':main()
