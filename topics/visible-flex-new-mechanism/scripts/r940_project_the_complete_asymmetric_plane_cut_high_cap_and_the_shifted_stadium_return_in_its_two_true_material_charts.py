"""One spatial field on the full plane-cut upper cap, including its pole and transitions.

Use covariant jets in orthonormal reference directions at every stored point.
The deformation in the two cap charts is the same function of the world point.
The lower cap is its central inverse. An exact two-jet partition retains the
previous genuine shifted hard boundary and a compact part of the solved return.
"""
import json,sys
from pathlib import Path
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import spsolve
from scipy.spatial import cKDTree
import curved,spatial
from rounding import per

def to_frame(J,N):
    T=J[:,1:3];G=T@T.transpose(0,2,1);A=np.linalg.inv(np.linalg.cholesky(G))
    E=A@T
    sign=np.sign(per(np.cross(E[:,0],E[:,1]),N));A[:,1,:]*=sign[:,None]
    E=A@T;C=J[:,[3,4,4,5]].reshape(-1,2,2,3)
    C=np.einsum('nia,njb,nabc->nijc',A,A,C,optimize=True)
    b=np.einsum('nijk,nk->nij',C,N);con=np.einsum('nijk,nak->nija',C,E)
    return A,E,b,con
def frame_field(J,A,con):
    t=A@J[:,1:3];d=J[:,[3,4,4,5]].reshape(-1,2,2,3)
    h=np.einsum('nia,njb,nabc->nijc',A,A,d,optimize=True)-np.einsum('nija,nak->nijk',con,t,optimize=True)
    return np.concatenate((J[:,0,None],t,h[:,[0,0,1],[0,1,1]]),axis=1)
def step(t,left,right):
    z=np.clip((t-left)/(right-left),0,1);h=z**3*(10-15*z+6*z*z)
    p=30*z*z*(1-z)**2/(right-left)
    pp=60*z*(1-z)*(1-2*z)/(right-left)**2
    return h,p,pp
def mult(a,b):
    out=a[:,:,None]*b[:,0,None,:]+a[:,0,None,None]*b
    out[:,0]=a[:,0,None]*b[:,0]
    out[:,3]+=2*a[:,1,None]*b[:,1]
    out[:,4]+=a[:,1,None]*b[:,2]+a[:,2,None]*b[:,1]
    out[:,5]+=2*a[:,2,None]*b[:,2]
    return out
def scalarjet(t,x,a,con,h,p,pp):
    # t is the second reference coordinate (v) in native (s,v) order.
    d=a[:,:,1];dd=-np.einsum('nija,na->nij',con,d)
    H=pp[:,None,None]*d[:,:,None]*d[:,None,:]+p[:,None,None]*dd
    return np.c_[h,p[:,None]*d,H[:,0,0],H[:,0,1],H[:,1,1]]
def refjet(x,E,b,N):
    return np.concatenate((x[:,None],E,b[:,[0,0,1],[0,1,1],None]*N[:,None,:]),axis=1)

class Complete(spatial.Patch):
    def __init__(self,src,ids,centers,scales):
        # ref and base order is X,e1,e2,H11,H12,H22 in the same physical reference basis.
        self.ref,self.base,self.h,self.labels=[x[ids] for x in src]
        self.n=len(ids);self.ap=np.ones(self.n);self.aq=self.ap;self.b=0*self.ap
        self.held_top=np.array([0,0]);self.centers=centers
        X,E=self.ref[:,0],self.ref[:,1:3];HC=self.ref[:,3:]
        pieces=[];d0=5
        # Compact physical fields use both actual angular sides of the cap.
        for center,scale in zip(centers,scales):
            Z=(X-center)/scale;u=np.sum(Z*Z,axis=1)
            shell=np.maximum(1-u,0);w=2*Z/scale
            g=-5*shell[:,None]**4*w
            dg=np.einsum('nij,nj->ni',E,g)
            we=np.einsum('nij,nj->ni',E,w);EE=(E/scale)@(E/scale).transpose(0,2,1)
            hd=20*shell[:,None,None]**3*we[:,:,None]*we[:,None,:]-10*shell[:,None,None]**4*EE
            hd=hd[:,[0,0,1],[0,1,1]]+np.einsum('nij,nj->ni',HC,g)
            pieces.append(np.c_[shell**5,dg,hd])
        # Exact affine spatial generators avoid a spurious cost for translating or turning an upper cap.
        pieces.extend([np.tile([1.,0,0,0,0,0],(self.n,1))]+[self.ref[:,:,j] for j in range(3)])
        def op(k):
            cols=[]
            for v in pieces:
                if k==0:a=self.h[:,0]*v[:,0]
                else:
                    a=self.h[:,0]*v[:,k]+self.h[:,k]*v[:,0]
                    if k in (3,4,5):
                        i,j=((1,1),(1,2),(2,2))[k-3]
                        a+=self.h[:,i]*v[:,j]+self.h[:,j]*v[:,i]
                cols.append(a)
            return sp.csr_matrix(np.stack(cols,axis=1))
        self.ops=[op(j) for j in range(6)]
    def view(self,coef):
        z=self.geometry(coef);stats=self.stats(z);X,N,eq,err,eig,*_=z
        stats.pop('top_pair')
        stats.update(support_min=float(min(per(X[:,0],N))),
            per_part={str(k):dict(count=int(sum(self.labels==k)),
             gram=float(np.max(err[self.labels==k])),peak=float(np.max(abs(eig[self.labels==k]))),
             support=float(min(per(X[:,0],N)[self.labels==k]))) for k in np.unique(self.labels)})
        return stats

def dataset():
    z=np.load('earlier/held-complete-return-and-variable-width-side.npz')
    n=len(z['s']);y=z['y'][:,0];Y=z['six'];keep=np.flatnonzero(y<=1.340000001)
    A=curved.Return('retained/d180-phase0-whole-upper.npz',n,40);rows=[];take=[];labels=[]
    for i in keep:
        v=float(y[i]);X,P,Q,N,p,q,b,c,PP,PQ,QQ,_=A.at(v)
        j=np.stack((X,P,Q,PP,PQ,QQ),axis=1);n0=-N
        U,E,ii,con=to_frame(j,n0);J0=refjet(X,E,ii,n0)
        D=frame_field(Y[i]-j,U,con)
        val=np.full(n,v);h,hp,hpp=step(val,.44,1.30)
        g=scalarjet(val,X,U,con,h,hp,hpp);rest=-g.copy();rest[:,0]+=1
        # h and 1-h partition all six true derivatives across the interface.
        rows.append((J0,J0+mult(rest,D),g));labels.extend([0]*n)
        take.extend((i%3==0 or i==keep[-1])&(np.arange(n)%4==0))
    for k,name in enumerate(('rectangular','actual-transitions','pole'),1):
        zz=np.load('cap/cut-cap-0-'+name+'.npz')
        J=zz['jets'].reshape(-1,6,3);N=zz['N'].reshape(-1,3)
        U,E,ii,con=to_frame(J,N);J0=refjet(J[:,0],E,ii,N)
        h=np.zeros((len(J),6));h[:,0]=1
        rows.append((J0,J0.copy(),h));labels.extend([k]*len(J))
        if k==1:
            na=len(zz['alpha']);ns=len(zz['s'])
            i,j=np.indices((na,ns));mask=((i%5==0)|(i==na-1))&(j%4==0)
        elif k==2:
            u=zz['s'];sa=np.unique(u);lev=zz['smoothing_level']
            mask=(np.searchsorted(sa,u)%3==0)&(abs(lev)<1)
        else:
            i,j=np.indices(zz['x'].shape);mask=(i%3==0)&(j%3==0)
        take.extend(mask.ravel())
    return tuple(np.concatenate([o[j] for o in rows]) for j in range(3))+(np.array(labels),),np.array(take)
def centers(x,m):
    scale=np.array([1.35,1.20,.90]);v=x/scale
    selected=[int(np.argmax(v[:,1]))];dist=np.sum((v-v[selected[0]])**2,axis=1)
    for j in range(1,m):
        i=int(np.argmax(dist));selected.append(i);dist=np.minimum(dist,np.sum((v-v[i])**2,axis=1))
    spacing=cKDTree(v[selected]).query(v[selected],k=7)[0][:,-1]
    return x[selected],np.maximum(spacing,1.1)[:,None]*scale*1.25
def run(m):
    raw,mask=dataset();ii=np.flatnonzero(mask);allids=np.arange(len(mask))
    cen,sc=centers(raw[0][mask,0],m);work=Complete(raw,ii,cen,sc)
    # Keep independent dense samples in chunks so all native transition and pole pairs survive.
    chunks=[Complete(raw,ids,cen,sc) for ids in np.array_split(allids,8) if len(ids)]
    def held(c,save=None):
        stats=[h.view(c) for h in chunks];u={}
        for j in ('gram','peak'):u[j]=max(v[j] for v in stats)
        u['support_min']=min(v['support_min'] for v in stats);u['min_area']=min(v['min_area'] for v in stats)
        u['per_part']={}
        for v in stats:
            for k,s in v['per_part'].items():
                old=u['per_part'].setdefault(k,dict(count=0,gram=0.,peak=0.,support=100.))
                old['count']+=s['count'];old['gram']=max(old['gram'],s['gram'])
                old['peak']=max(old['peak'],s['peak']);old['support']=min(old['support'],s['support'])
        if save:
            jets=[];nrm=[];spec=[];eig=[]
            for c0 in chunks:
                J,N,eq,err,kk,*_=c0.geometry(c)
                jets.append(J);nrm.append(N);spec.append(err);eig.append(kk)
            np.savez_compressed(save,source_labels=raw[3],reference_X=raw[0][:,0],six=np.concatenate(jets),
                N=np.concatenate(nrm),gram_error=np.concatenate(spec),curvature=np.concatenate(eig),coeff=c,centers=cen,scales=sc)
        return u
    out=Path('out');out.mkdir(exist_ok=True);coef=np.zeros((m+4,3));steps=[]
    O,S,V,SS,SV,VV=work.ops;reg=SS.T@SS+2*SV.T@SV+VV.T@VV
    print('WHOLE_CAP_REFERENCE_RANGES',len(ii),len(allids),flush=True)
    initial=held(coef);held(coef,out/'uncorrected-actual-full-return-and-cap.npz')
    for it in range(8):
        z=work.geometry(coef);old=work.stats(z);M,res=work.linear(z)
        K=M.T@M+sp.block_diag([1.e-4*reg+1e-6*sp.eye(reg.shape[0])]*3,format='csr')
        du=spsolve(K.tocsc(),-(M.T@res)).reshape(3,-1).T
        sample=held(coef);ok=False;last={}
        for a in (1,.5,.25,.125,.0625,.03125):
            w=coef+a*du
            try:trial=work.stats(work.geometry(w))
            except np.linalg.LinAlgError:continue
            if trial['merit']>=old['merit']:continue
            check=held(w);last=dict(a=a,working=trial,independent=check)
            if check['peak']<=max(1.054,sample['peak']+.005) and check['support_min']>.955:
                coef=w;ok=True;break
        steps.append(dict(accepted=ok,trial=last))
        if ok:np.savez_compressed(out/f'accepted-{it}.npz',coef=coef,centers=cen,scales=sc)
        else:break
    final=held(coef,out/'accepted-actual-full-return-and-cap.npz')
    report=dict(count=len(mask),working_count=len(ii),parts=['controlled return','full ring chart',
        'actual transition roots','Cartesian pole'],centers=m,initial=initial,iterations=steps,final=final)
    (out/'full-spatial-projection.json').write_text(json.dumps(report,indent=2))
    print('COMPLETE_ASYMMETRIC_CAP_AND_RETURN',json.dumps(report),flush=True)
if __name__=='__main__':run(int(sys.argv[1]))
