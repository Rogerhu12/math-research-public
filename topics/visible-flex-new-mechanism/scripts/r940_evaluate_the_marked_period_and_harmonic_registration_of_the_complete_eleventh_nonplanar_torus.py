"""Periodic variational harmonic coordinates for the actual moving surface.
Compute intrinsic period tensors separately from registration-dependent density."""
import pathlib,json
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from scipy.spatial import cKDTree
import r940_restore_the_sixth_regular_torus_state_and_exchange_its_actual_fine_focal_and_metric_active_sets as prev
pa=prev.pa
class Mesh:
    def __init__(self,n,m):
        self.n=n;self.m=m;ij=np.indices((n,m)).reshape(2,-1).T;step=np.array([1/n,1/m])
        l=[];lab=[]
        for tri in (((0,0),(1,0),(0,1)),((1,1),(0,1),(1,0))):
            xx=ij[:,None,:]+np.array(tri)[None,:,:]
            lab.append(xx[...,0]%n*m+xx[...,1]%m);l.append(xx*step)
        self.ids=np.concatenate(lab);self.points=np.concatenate(l)
        a=self.points[:,1:]-self.points[:,:1];self.inv=np.linalg.inv(a)
        two=self.inv.swapaxes(-1,-2);self.grad=np.concatenate((-two.sum(1,keepdims=True),two),axis=1)
        self.sparse=(np.broadcast_to(self.ids[:,:,None],(2*n*m,3,3)).ravel(),
                     np.broadcast_to(self.ids[:,None,:],(2*n*m,3,3)).ravel())
    def solve(self,read):
        count=len(self.ids);wc=np.zeros((count,2,2));area=0.
        for b in ((2/3,1/6,1/6),(1/6,2/3,1/6),(1/6,1/6,2/3)):
            q=np.einsum('i,pij->pj',b,self.points);_,T=read(q);g=T@T.swapaxes(-1,-2)
            den=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1);area+=den.sum()/(3*count)
            wc+=np.linalg.inv(g)*(den/(3*count))[:,None,None]
        L=self.grad@wc;K=coo_matrix(((L@self.grad.swapaxes(-1,-2)).ravel(),self.sparse),shape=(self.n*self.m,)*2).tocsc()
        rhs=np.zeros((self.n*self.m,2));np.add.at(rhs,self.ids.ravel(),-L.reshape(-1,2));pot=np.zeros_like(rhs)
        pot[1:]=splu(K[1:,1:]).solve(rhs[1:])
        U=self.points+pot[self.ids];J=np.eye(2)[None]+pot[self.ids].swapaxes(-1,-2)@self.grad
        H=(J@wc@J.swapaxes(-1,-2)).sum(0)
        return U,J,H,area,float(abs((K@pot-rhs)[1:]).max())
def read_world(o,center,cf,l):
    def read(q):
        x,T,E,_,a,*_=o.read(q[:,0]*l,q[:,1]*pa.TAU)
        phi,g=pa.physbasis(x,center);M=np.eye(3)[None]+np.einsum('pbi,bj->pji',g,cf)
        return x+phi@cf,np.stack((pa.apply(M,(a*l)[:,None]*T),pa.apply(M,pa.TAU*E)),axis=1)
    return read
def invert(target,U,J,mesh,read):
    cent=U.mean(1);tree=cKDTree(cent%1,boxsize=1.);pts=target%1;found=np.zeros(len(pts),bool)
    labels=np.empty_like(pts);jacs=np.empty((len(pts),2,2));k=24;ix=tree.query(pts,k=k)[1]
    for g in range(k):
        ii=np.flatnonzero(~found)
        if not len(ii):break
        idx=ix[ii,g];q=pts[ii]+np.rint(cent[idx]-pts[ii]);B=U[idx,1:]-U[idx,:1]
        uv=np.linalg.solve(B.swapaxes(-1,-2),(q-U[idx,0])[...,None])[...,0]
        ok=(uv.min(1)>=-2e-8)&(uv.sum(1)<=1+2e-8);a=ii[ok];h=idx[ok]
        labels[a]=mesh.points[h,0]+np.einsum('pi,pij->pj',uv[ok],mesh.points[h,1:]-mesh.points[h,:1])
        jacs[a]=J[h];found[a]=True
    if not found.all():raise RuntimeError('periodic triangle lookup did not cover '+str((~found).sum()))
    Y,T=read(labels%1);T=np.linalg.solve(jacs.swapaxes(-1,-2),T)
    G=T@T.swapaxes(-1,-2);return Y,G[:,(0,0,1),(0,1,1)],labels
def main():
    old=np.load(next(pathlib.Path('.').rglob('continued-regular-torus-after-fine-focal-exchange.npz')))
    P=pa.bsh.prep(384,12288);l=P[3];hist=[];saved={};target=np.stack(np.meshgrid(np.arange(72)/72,np.arange(48)/48,indexing='ij'),axis=-1).reshape(-1,2)
    mark=np.array([9*48,45*48])
    for n,m,sub in ((48,32,4),(96,64,2),(144,96,1)):
        mesh=Mesh(n,m);hs=old['phase'][::sub];oo=[pa.RegularOracle(P,h,-.495*h,6) for h in hs];Q=prev.Exchange(oo,96,32,l)
        HH=[];As=[];potdet=[];grams=[];chords=[];res=[];bad=[];dens=[]
        for j,h in enumerate(hs):
            read=read_world(oo[j],Q.anchors[j],Q.alpha(old['final'],j)[:39].reshape(13,3),l)
            U,J,H,area,err=mesh.solve(read);md=np.linalg.det(J).min();potdet.append(float(md));res.append(err);HH.append(H);As.append(area)
            if md<=0:bad.append(int(j));continue
            node=(n//8)*m;Umark=U[node,0] # first triangle of the cell based at the marked vertex.
            try:Y,G,uv=invert(target+Umark-np.array([1/8,0]),U,J,mesh,read)
            except RuntimeError:bad.append(int(j));continue
            grams.append(G);chords.append(float(np.linalg.norm(Y[mark[0]]-Y[mark[1]])))
            den=np.sqrt(G[:,0]*G[:,2]-G[:,1]**2);dens.append(den)
            if j in (0,len(hs)-1):
                saved['labels_%d_%d'%(n,j)]=uv;saved['gram_%d_%d'%(n,j)]=G;saved['world_%d_%d'%(n,j)]=Y
        H=np.array(HH)
        # Advanced indexing requires explicit packed (time,material,3) order.
        hh=np.stack((H[:,0,0],H[:,0,1],H[:,1,1]),axis=1)[:,None,:]
        out=dict(n=n,m=m,times=len(hs),area=[min(As),max(As)],det_H=[float(np.linalg.det(H).min()),float(np.linalg.det(H).max())],
                 period_log=pa.am.eigpair(hh)[0],area_pair_log=float(np.log(max(As)/min(As))),
                 min_jac=min(potdet),poisson=max(res),failed_charts=bad,H0=H[0].tolist(),Hend=H[-1].tolist())
        if not bad:
            out.update(registered_pair_log=pa.am.eigpair(np.asarray(grams))[0],registered_macro=abs(chords[-1]-chords[0])/2,
                       density_pair_log=float(np.max(np.log(np.max(dens,0)/np.min(dens,0)))))
        saved['H_'+str(n)]=H;saved['area_'+str(n)]=As;hist.append(out);print('LAYOUT',out,flush=True)
    np.savez_compressed('actual-eleventh-torus-periods-areas-and-material-inverse.npz',**saved)
    with open('complete-eleventh-torus-harmonic-registration-and-period-tensors.json','w') as f:json.dump(hist,f)
    print('RESULT '+json.dumps(hist,separators=(',',':')))
if __name__=='__main__':main()
