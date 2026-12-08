"""Couple an invertible complete material map to two moving neighborhoods and one metric."""
from pathlib import Path
import json
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
import r940_move_the_released_marker_torus_world_in_all_three_components_under_one_smooth_common_metric_and_the_true_physical_contacts as joint
smooth=joint.smooth
tr=lambda x:x.swapaxes(-1,-2)

class Target:
    def __init__(self,model,step):
        self.frame=model['common_positive_log_cholesky'];self.origin=model['common_origin']
        self.first=step['accepted_common_correction'].reshape(6*4,3)
    def evaluate(self,z,derivatives=False):
        count=3 if derivatives else 1;f=self.frame
        B=smooth.spline_all((z-self.origin)%1.,*f.shape[:2])[:count]
        C=smooth.spline_all(z,6,4)[:count]
        v=[s@f.reshape(-1,3) for s in B]
        S=[smooth.unpacked(s@self.first) for s in C];S[0]+=np.eye(2)
        L=np.zeros((len(z),2,2));L[:,0,0]=np.exp(v[0][:,0]);L[:,1,1]=np.exp(v[0][:,2]);L[:,1,0]=v[0][:,1]*L[:,0,0]
        H=L@S[0]@tr(L)
        if not derivatives:return H
        out=[]
        for a in (1,2):
            M=np.zeros_like(L);M[:,0,0]=L[:,0,0]*v[a][:,0];M[:,1,1]=L[:,1,1]*v[a][:,2]
            M[:,1,0]=v[a][:,1]*L[:,0,0]+v[0][:,1]*M[:,0,0]
            u=M@S[0]@tr(L);out.append(u+tr(u)+L@S[a]@tr(L))
        return H,np.stack(out,axis=1)

class MaterialMap:
    def __init__(self,pins):
        self.pins=pins.copy()
        # A scalar cardinal function at two distinct marked material points.
        axes=np.eye(2)[[0,0,1,1]];N=np.array([0.,np.pi/2,0.,np.pi/2])
        P=np.sin(2*np.pi*pins@axes.T+N)
        i=int(np.abs(P[1]-P[0]).argmax());self.dir=axes[i];self.phase=N[i];self.base=P[0,i];self.gap=P[1,i]-P[0,i]
        if abs(self.gap)<1e-4:raise ArithmeticError('merged material labels')
        self.wave=np.array([k*np.asarray(m) for m in ((1,0),(0,1),(1,1),(1,-1)) for k in (1,2,3) for q in (0,1)])
        self.offset=np.tile([0.,np.pi/2],len(self.wave)//2)
        self.wn=2*np.pi*np.linalg.norm(self.wave,axis=1)
        self.values=np.sin(2*np.pi*pins@self.wave.T+self.offset)/self.wn
        delta=self.values[1]-self.values[0]
        self.B=1+abs(delta)*2*np.pi/abs(self.gap)
    def fields(self,z):
        f=2*np.pi*z@self.wave.T+self.offset; q=2*np.pi*(z@self.dir)+self.phase
        card=(np.sin(q)-self.base)/self.gap
        dcard=2*np.pi*np.cos(q)[:,None]*self.dir/self.gap
        delta=self.values[1]-self.values[0]
        V=np.sin(f)/self.wn-self.values[0]-card[:,None]*delta
        dV=np.cos(f)[:,None,:]*(2*np.pi*self.wave.T/self.wn)[None]-dcard[:,:,None]*delta
        return V/self.B,dV/self.B
    def apply(self,z,c):
        val,der=self.fields(z)
        return (z+val@c)%1,np.eye(2)+der@c

def ball_basis(w,pins):
    cols=[];T=w[:,1:3];B=w[:,3:];width=1.40
    for center in pins:
        y=w[:,0]-center;d=1-np.sum(y*y,axis=1)/width**2;q=np.maximum(d,0.)
        du=-2*np.einsum('pi,pji->pj',y,T)/width**2
        duu=-2*(np.einsum('pi,pji->pj',y,B)+np.einsum('pji,pji->pj',T[:,[0,0,1]],T[:,[0,1,1]]))/width**2
        a=np.column_stack([q**5,5*q[:,None]**4*du,20*q[:,None]**3*du[:,[0,0,1]]*du[:,[0,1,1]]+5*q[:,None]**4*duu])
        for e in np.eye(3):cols.append(a[:,:,None]*e)
    return np.stack(cols,axis=-1)

def shear_loads(z,material,H,dh):
    val,der=material.fields(z);n=len(z);m=val.shape[1]
    # d[(Dphi) H(phi) (Dphi)^T] on the whole material torus.
    out=np.empty((n,2,2,m,2))
    for k in (0,1):
        t=der[:,:,None,:]*H[:,None,k,:,None]
        out[...,k]=t+t.swapaxes(1,2)+dh[:,k,:,:,None]*val[:,None,None,:]
    return out.reshape(n,2,2,2*m)

def read(file):
    return np.load(next(Path('.').glob('**/'+file)))

def main():
    a=read('whole-continuous-shear-and-genuine-shape-six-jets-on-released-torus-markers.npz')
    step=read('joint-released-marker-torus-world-and-positive-metric-step.npz')
    if float(step['accepted_step'])!=.5:raise ArithmeticError('unexpected physical parent')
    W=step['accepted_world'];z=a['material'];D=a['material_first'];nt=len(W);tar=Target(a,step)
    H,dH=tar.evaluate(z,True);L=np.linalg.inv(np.linalg.cholesky(H))
    m=MaterialMap(z[:2]);ns=2*len(m.wave);vfield,der=m.fields(z);target_basis=smooth.design(z,7,5).toarray();nh=target_basis.shape[1]*3
    dmat=shear_loads(z,m,H,dH);frame=np.einsum('pai,pijk,pbj->pabk',L,dmat,L,optimize=True)
    fields=[joint.anchors(W[j],D[j],L) for j in range(0,nt,3)]
    pins=W[::3,:2,0].copy();K=len(fields[0][0])+6;blocks=9*(K+ns);hstart=blocks;absstart=hstart+nh;epigraph=absstart+9*ns
    nv=epigraph+1;Rows=[];RHS=[];arrays=[];geo0=[];mac=[]
    def append(ids,A,other,b,eta=False):
        n=len(b);V=np.zeros((n,nv));V[:,ids]=A
        if other is not None:V[:,hstart:absstart]=other
        if eta:V[:,epigraph]=-1
        Rows.append(sparse.csr_matrix(V));RHS.extend(b)
    for j,w in enumerate(W):
        adj=joint.adjacent(j,K);C=[];ids=[];sids=[];weights=[]
        for k,weight in adj:
            C.append(weight*np.concatenate((joint.basis(w,fields[k]),ball_basis(w,pins[k])),axis=-1))
            ids.extend(range(k*(K+ns),k*(K+ns)+K))
            sids.extend(range(k*(K+ns)+K,(k+1)*(K+ns)));weights.append(weight)
        C=np.concatenate(C,axis=-1);ids=np.array(ids);sids=np.array(sids);arrays.append((ids,C));g=joint.sample_geometry(w);geo0.append(g)
        w0=L@D[j]@w[:,1:3];eig,V=np.linalg.eigh(w0@tr(w0));lg=np.log(eig)
        dt=np.einsum('pai,pidk->padk',L@D[j],C[:,1:3],optimize=True)
        for k in (0,1):
            for sg in (-1,1):
                ind=np.unique(np.r_[np.argsort(-sg*lg[:,k])[:95],np.arange(0,len(z),32),0,1])
                u=V[ind,:,k];axis=np.einsum('pi,pij->pj',u,w0[ind])
                dw=2*np.einsum('pd,pi,pidk->pk',axis,u,dt[ind],optimize=True)/eig[ind,k,None]
                ds=-np.einsum('pi,pijk,pj->pk',u,frame[ind],u,optimize=True)
                hh=np.column_stack([u[:,0]**2,2*u[:,0]*u[:,1],u[:,1]**2])
                db=-(target_basis[ind,:,None]*hh[:,None,:]).reshape(len(ind),-1)
                append(np.r_[ids,sids],sg*np.column_stack([dw]+[aa*ds for aa in weights]),sg*db,-sg*lg[ind,k],True)
        _,_,k,dk=joint.data.linear(w,C)
        for sign in (1,-1):
            val=(sign*k).ravel();ind=np.argsort(-val)[:150]
            append(ids,sign*dk.reshape(-1,len(ids))[ind],None,np.maximum(1/.9538-val[ind],0.)+.000008)
        if j in (0,nt-1):
            q=w[0,0]-w[1,0];dg=np.zeros(nv);dg[ids]=q@(C[0,0]-C[1,0])/np.linalg.norm(q);mac.append(dg)
    gb=np.array(geo0);gap=gb[-1,3]-gb[0,3]
    Rows.append(sparse.csr_matrix((np.sign(gap)*(mac[0]-mac[1]))[None]));RHS.append(abs(gap)-.6*gb[0,2])
    # Each scalar base has spatial derivative norm at most one globally.
    # The piecewise-linear time interpolation preserves this l1 bound.
    for i in range(9):
        where=np.arange(i*(K+ns)+K,(i+1)*(K+ns));ab=np.arange(absstart+i*ns,absstart+(i+1)*ns)
        v=np.zeros((2*ns+1,nv));idx=np.arange(ns)
        v[idx,where]=1;v[idx,ab]=-1;v[idx+ns,where]=-1;v[idx+ns,ab]=-1;v[-1,ab]=1
        Rows.append(sparse.csr_matrix(v));RHS.extend([0.]*(2*ns)+[.65])
    bound=sum(([(-.018,.018)]*(K-6)+[(-.025,.025)]*6+[(-.13,.13)]*ns for i in range(9)),[])
    c=np.zeros(nv);c[-1]=1
    sol=linprog(c,A_ub=sparse.vstack(Rows).tocsr(),b_ub=RHS,bounds=bound+[(-.09,.09)]*nh+[(0.,.3)]*(9*ns)+[(0,None)],method='highs')
    if not sol.success:raise ArithmeticError(sol.message)
    rot=sol.x[:blocks].reshape(9,K+ns);dhstep=sol.x[hstart:absstart].reshape(nh//3,3)
    # A directional check includes target transport, spatial strain and all tensor spatial derivatives.
    single=rot[-1,K:].reshape(ns//2,2)
    plus,JP=m.apply(z,1e-5*single);minus,JM=m.apply(z,-1e-5*single)
    ana=dmat@single.ravel();fd=(JP@tar.evaluate(plus)@tr(JP)-JM@tar.evaluate(minus)@tr(JM))/2e-5
    fd_error=float(np.max(abs(ana-fd))/(1+np.max(abs(ana))))
    trials=[];save={}
    for alpha in (0.,1.,.5,.25,.125,.0625,.03125):
        met=[];gg=[];Yall=[]
        for j,w in enumerate(W):
            adjacent=joint.adjacent(j,K);cwarp=sum(weight*rot[k,K:].reshape(ns//2,2) for k,weight in adjacent)
            aphi,der=m.apply(z,alpha*cwarp)
            h=tar.evaluate(aphi);hL=np.linalg.cholesky(h)
            cor=smooth.unpacked(smooth.design(aphi,7,5)@dhstep)
            hnew=der@hL@(np.eye(2)+alpha*cor)@tr(hL)@tr(der)
            wh=np.linalg.inv(np.linalg.cholesky(hnew));ids,C=arrays[j];new=w+alpha*(C@sol.x[ids]);Yall.append(new)
            T=wh@D[j]@new[:,1:3];met.append(np.log(np.linalg.eigvalsh(T@tr(T))));gg.append(joint.sample_geometry(new))
        gg=np.array(gg);e=np.array(met);d=gg[0,2];r=min(gg[:,:2].ravel());macro=abs(gg[-1,3]-gg[0,3])/2
        row=dict(alpha=alpha,log=float(abs(e).max()),rms=float(np.sqrt(np.mean(e**2))),rad=float(r),D0=float(d),macro=float(macro),image_diameter_lower=float((gg[-1,2]-d)/2))
        trials.append(row)
        if alpha>0 and not save and row['log']<trials[0]['log'] and r>=.1*d and macro>=.3*d:
            save=dict(alpha=alpha,world=np.asarray(Yall),common_delta=alpha*dhstep,material_coeff=alpha*rot[:,K:].reshape(9,ns//2,2),physical_coeff=alpha*rot[:,:K])
    out=dict(parent=.5,physical=K*9,material=ns*9,common=nh,rows=len(RHS),predicted=float(sol.fun),pullback_jvp_error=fd_error,
             trials=trials,accepted=save.get('alpha'),whole_map_derivative_lower=1-.65*save.get('alpha',0.))
    for i,field in enumerate(fields):
        for j,x in enumerate(field):save['stage_world_'+str(i)+'_'+str(j)]=x
    np.savez_compressed('joint-material-two-moving-marker-neighborhoods-and-common-metric.npz',**save,pins=pins,formula_markers=z[:2],unscaled_joint_coefficients=sol.x)
    Path('joint-material-physical-marker-neighborhoods-and-common-metric.json').write_text(json.dumps(out,indent=2))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)
if __name__=='__main__':main()
