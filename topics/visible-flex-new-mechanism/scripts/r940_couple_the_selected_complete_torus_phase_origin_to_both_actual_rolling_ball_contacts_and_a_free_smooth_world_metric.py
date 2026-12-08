"""Continue the complete physical torus under true two-sided rolling and focal constraints."""
from fractions import Fraction as F
from pathlib import Path
import json
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from flint import ctx
import r940_recover_the_actual_new_torus_endpoint_worlds_release_all_marker_assignments_and_price_the_phase_origin_of_one_complete_material_movie as phase
a=phase.anchored;joint=a.joint;fit=a.smooth;tr=phase.tr
R=.954;D=9.54
class Target:
    def __init__(self,prior):
        self.prior=prior
    def eval(self,z,deriv=False):
        f=self.prior['source_frame'];b=self.prior['common_coefficients']
        cols=3 if deriv else 1
        S=fit.spline_all((z-self.prior['source_origin'])%1.,*f.shape[:2])[:cols]
        V=fit.spline_all(z,*b.shape[:2])[:cols]
        c=[s@f.reshape(-1,3) for s in S];lv=[fit.unpacked(v@b.reshape(-1,3)) for v in V]
        lam,U=np.linalg.eigh(lv[0]);exp=np.exp(lam);E=(U*exp[:,None,:])@tr(U)
        L=np.zeros((len(z),2,2));L[:,0,0]=np.exp(c[0][:,0]);L[:,1,1]=np.exp(c[0][:,2]);L[:,1,0]=c[0][:,1]*L[:,0,0]
        g=L@E@tr(L)
        if not deriv:return g
        mid=(lam[:,0]+lam[:,1])/2;d=(lam[:,1]-lam[:,0])/2;lo=np.ones_like(d);np.divide(np.sinh(d),d,out=lo,where=d!=0)
        lo*=np.exp(mid);dd=np.stack((exp[:,0],lo,lo,exp[:,1]),1).reshape(-1,2,2)
        dg=[]
        for j in (1,2):
            D=np.zeros_like(L);D[:,0,0]=c[j][:,0]*L[:,0,0];D[:,1,1]=c[j][:,2]*L[:,1,1]
            D[:,1,0]=c[j][:,1]*L[:,0,0]+c[0][:,1]*D[:,0,0]
            ep=U@(dd*(tr(U)@lv[j]@U))@tr(U);w=D@E@tr(L);dg.append(w+tr(w)+L@ep@tr(L))
        return g,np.stack(dg,axis=1)

def points(ww,C,initial,lim=180):
    x=ww[:,0];u=ww[:,1];v=ww[:,2];c=np.cross(u,v);area=np.linalg.norm(c,axis=1);N=c/area[:,None]
    dn=np.cross(C[:,1].transpose(0,2,1),v[:,None])+np.cross(u[:,None],C[:,2].transpose(0,2,1))
    dn=(dn-np.einsum('pki,pi->pk',dn,N)[:,:,None]*N[:,None,:])/area[:,None,None]
    pairs=[];diam=[]
    for l in range(0,len(x),80):
        y=x[None]-x[l:l+80,None];dd=np.sum(y*y,axis=2);n=N[l:l+80]
        h=np.einsum('ijd,id->ij',y,n);good=dd>1e-8
        active=np.where(good,1-2*R*abs(h)/np.maximum(dd,1e-30),np.inf)
        for ar,out in ((active,pairs),(-dd,diam) if initial else (np.empty(0),[])):
            if not ar.size:continue
            f=ar.ravel();ind=np.argpartition(f,min(lim,len(f)-1))[:lim]
            ii,jj=np.unravel_index(ind,ar.shape);out.extend(zip(f[ind],l+ii,jj))
    ci=C[:,0].transpose(0,2,1);ans=[];rhs=[];marks=[]
    for name,ar in [('rolling',pairs),('diameter',diam)]:
        ss=sorted(ar,key=lambda t:t[0])[:lim]
        if not ss:continue
        _,ii,jj=np.array(ss).T;i=ii.astype(int);j=jj.astype(int)
        d=x[j]-x[i];sq=np.sum(d*d,axis=1);delta=ci[j]-ci[i];dot=np.einsum('di,dki->dk',d,delta)
        if name=='rolling':
            h=np.einsum('di,di->d',d,N[i]);grad=np.einsum('dki,di->dk',delta,N[i])+np.einsum('di,dki->dk',d,dn[i])
            ans.append((2*R*np.sign(h)[:,None]*grad-2*dot)/sq[:,None]);rhs.extend(1-2*R*abs(h)/sq)
        else:
            dist=np.sqrt(sq);ans.append(dot/dist[:,None]);rhs.extend(D-dist)
        marks.append((name,i,j))
    return np.vstack(ans),np.array(rhs),marks
def charts(P,W,D0,z,model,e0,e1):
    Q,f,g=e0.pars;k=float(P['shear_amplitude']);shift=P['translation'];zz=P['macro_material'];out=[]
    for j,t in enumerate(model['phase']):
        q,h=phase.family.transport(z,t*k,Q,f,g);q=(q+t*shift)%1.;d=np.linalg.inv(h)@D0[j];w=W[j]
        if j in (0,24):
            old=phase.undo(zz-t*shift,t*k,(Q,f,g));ex,ej=(e0 if j==0 else e1).at(old)
            _,h0=phase.family.transport(old,t*k,Q,f,g);exj=np.linalg.inv(h0)@ej;exq=zz
        else:
            ids=np.argmin((phase.family.wrap(q[:,None]-zz[None])**2).sum(2),axis=0)
            ex=w[ids];exj=d[ids];exq=q[ids]
        out.append((np.vstack([ex,w]),np.vstack([exj,d]),np.vstack([exq,q])))
    return out
class Linear:
    def __init__(self,n,h,K):
        self.n=n;self.h=h;self.k=K;self.r=[];self.b=[]
    def add(self,items,b):
        nr=len(b);a=np.zeros((nr,self.n));self.b.extend(b)
        for ids,rows in items:a[:,ids]=rows
        self.r.append(sparse.csr_matrix(a))
def main():
    ctx.prec=128
    model=phase.read('whole-continuous-shear-and-genuine-shape-six-jets-on-released-torus-markers.npz')
    first=phase.read('joint-released-marker-torus-world-and-positive-metric-step.npz');second=phase.read('joint-material-two-moving-marker-neighborhoods-and-common-metric.npz')
    R0=phase.read('true-focal-repair-of-the-coupled-physical-and-material-torus-proposal.npz');raw=phase.read('released-endpoint-parabolic-shape-controls.npz')
    P=phase.read('actual-complete-torus-registered-with-one-physical-origin-and-one-smooth-tensor.npz')
    m=phase.family.old.ray.FastMovie();m.s.m.outward=m.s.gauge;m.anchor=R0['world_centers'];m.direction=R0['world_directions']
    end=[phase.End(t,model,first,second,R0,raw,m) for t in (0,1)]
    states=charts(P,second['world'],model['material_first'],model['material'],model,*end)
    tar=Target(P);V=a.MaterialMap(P['macro_material']);ns=2*len(V.wave)
    fields=[];pins=[]
    for w,d,z in states[::3]:
        L=np.linalg.inv(np.linalg.cholesky(tar.eval(z)));fields.append(joint.anchors(w,d,L));pins.append(w[:2,0].copy())
    K=len(fields[0][0])+6;block=K+ns;start=9*block;nh=7*5*3;ab=start+nh;ep=ab+9*ns;nv=ep+1;l=Linear(nv,start,K);orig=[];cov=[];mark=[];active=[];diag=[]
    for j,(w,d,z) in enumerate(states):
        H,hd=tar.eval(z,True);L=np.linalg.inv(np.linalg.cholesky(H));T=L@d@w[:,1:3]
        M=a.shear_loads(z,V,H,hd);M=np.einsum('pai,pijk,pbj->pabk',L,M,L,optimize=True)
        eig,vec=np.linalg.eigh(T@tr(T));log=np.log(eig);B=fit.design(z,7,5).toarray()
        idx=[];sid=[];ww=[];loads=[]
        for k,weight in joint.adjacent(j,K):
            idx.extend(range(k*block,k*block+K));sid.extend(range(k*block+K,(k+1)*block));ww.append(weight)
            loads.append(weight*np.concatenate((joint.basis(w,fields[k]),a.ball_basis(w,pins[k])),axis=-1))
        C=np.concatenate(loads,axis=-1);idx=np.asarray(idx);sid=np.asarray(sid);cov.append((idx,C))
        DT=np.einsum('pai,pidk->padk',L@d,C[:,1:3],optimize=True)
        for k in (0,1):
            for s in (-1,1):
                i=np.unique(np.r_[0,1,np.argsort(-s*log[:,k])[:100],np.arange(0,len(z),36)])
                u=vec[i,:,k];v=np.einsum('pi,pij->pj',u,T[i]);f=2*np.einsum('pe,pi,piek->pk',v,u,DT[i],optimize=True)/eig[i,k,None]
                a1=-np.einsum('pi,pijk,pj->pk',u,M[i],u,optimize=True)
                a2=-(B[i,:,None]*np.stack((u[:,0]**2,2*u[:,0]*u[:,1],u[:,1]**2),axis=1)[:,None]).reshape(len(i),-1)
                l.add([(idx,s*f),(sid,s*np.column_stack([v*a1 for v in ww])),(np.arange(start,ab),s*a2),(ep,-np.ones(len(i)))],-s*log[i,k])
        _,_,cur,dk=joint.data.linear(w,C)
        for s in (-1,1):
            q=(s*cur).ravel();i=np.argsort(-q)[:160];l.add([(idx,s*dk.reshape(-1,len(idx))[i])],1/R-q[i])
        A,b,pairs=points(w,C,j==0);l.add([(idx,A)],b);active.append(pairs)
        orig.append(joint.sample_geometry(w))
        if j in (0,24):
            dv=w[0,0]-w[1,0];dm=np.zeros(nv);dm[idx]=dv@(C[0,0]-C[1,0])/np.linalg.norm(dv);mark.append(dm)
    gap=orig[-1][3]-orig[0][3];l.add([(np.arange(nv),np.sign(gap)*(mark[0]-mark[1])[None])],[abs(gap)-.6*D])
    for k in range(9):
        f=np.arange(k*block+K,(k+1)*block);s=np.arange(ab+k*ns,ab+(k+1)*ns);I=np.eye(ns)
        l.add([(f,I),(s,-I)],np.zeros(ns));l.add([(f,-I),(s,-I)],np.zeros(ns));l.add([(s,np.ones((1,ns)))],[.60])
    bounds=sum(([(-.020,.020)]*(K-6)+[(-.018,.018)]*6+[(-.13,.13)]*ns for j in range(9)),[])+[(-.08,.08)]*nh+[(0,.3)]*(9*ns)+[(0,None)]
    cost=np.zeros(nv);cost[-1]=1;sol=linprog(cost,A_ub=sparse.vstack(l.r).tocsr(),b_ub=l.b,bounds=bounds,method='highs')
    if not sol.success: raise ArithmeticError(('actual full working set',sol.message))
    amp=sol.x[:start].reshape(9,block);dh=sol.x[start:ab].reshape(-1,3);save={};records=[];best=1e10
    chosen=None
    for alpha,beta in [(0.,0.),(1.,1.),(.5,1.),(.25,1.),(.125,1.),(0.,1.),(.5,.5),(.25,.5),(.125,.5),(.25,.25),(.125,.25),(0.,.25)]:
        gs=[];rs=[];Y=[]
        for j,(w,d,z) in enumerate(states):
            ids,C=cov[j];u=w+alpha*(C@sol.x[ids]);Y.append(u);gs.append(joint.sample_geometry(u))
            sp=sum(ww*amp[i,K:].reshape(-1,2) for i,ww in joint.adjacent(j,K))
            q,J=V.apply(z,beta*sp);h=tar.eval(q);h0=np.linalg.cholesky(h);b=fit.unpacked(fit.design(q,7,5)@dh)
            back=J@h0@(np.eye(2)+beta*b)@tr(h0)@tr(J);T=np.linalg.inv(np.linalg.cholesky(back))@d@u[:,1:3]
            rs.append(np.log(np.linalg.eigvalsh(T@tr(T))))
        gs=np.array(gs);rs=np.array(rs);peak=float(abs(rs).max());rad=float(gs[:,:2].min());diam=float(gs[0,2]);macro=float(abs(gs[-1,3]-gs[0,3])/2)
        rec=dict(world=alpha,registration=beta,peak=peak,rms=float(np.mean(rs**2)**.5),radius=rad,diameter=diam,macro=macro);records.append(rec)
        if chosen is None: parent=peak;chosen={}
        if (alpha or beta) and peak<min(best,parent) and rad>=R and diam<=D and macro>=.3*D:
            best=peak;chosen=rec;save.update(world=np.asarray(Y),material_controls=beta*amp[:,K:].reshape(9,-1,2),target_controls=beta*dh,world_controls=alpha*amp[:,:K])
    for k,fs in enumerate(fields):
        for i,f in enumerate(fs):save['field_'+str(k)+'_'+str(i)]=f
    out=dict(parent=float(parent),prediction=float(sol.fun),accepted=chosen,physical=9*K,material=9*ns,target=nh,raw_rows=len(l.b),working_radius=R,diameter_limit=D,rows=records)
    np.savez_compressed('world-material-and-all-actual-rolling-pairs-on-the-selected-torus-registration.npz',**save,world_centers=pins,joint_vector=sol.x)
    Path('whole-released-torus-phase-and-two-foot-joint-result.json').write_text(json.dumps(out,indent=2))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)
if __name__=='__main__':main()
