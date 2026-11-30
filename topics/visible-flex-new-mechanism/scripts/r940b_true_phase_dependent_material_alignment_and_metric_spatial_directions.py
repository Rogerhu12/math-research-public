"""Joint real time-dependent Cartesian least-squares directions for the once-frozen B11 material and its comparison."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import lsmr
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra,pack
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import rotation
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def rows(A,c):return A.multiply(np.asarray(c)[:,None]).tocsr()


def vector(A,v):return sparse.hstack([rows(A,v[:,i]) for i in range(3)],format='csr')


def wt(ops,m):
    return sum(rows(A,b) for A,b in zip(ops,np.asarray(m).T,strict=True))


class Model:
    @measured('B11_true_phase_position_metric_curvature_and_two_component_material_alignment_differentials')
    def __init__(self,d,co,new,obs):
        self.d=d;self.co=co;self.new=new;self.obs=obs
        self.gram=[];self.res=[];self.k=[];self.kr=[];self.smooth=[];self.ball=[];self.br=[]
        self.parts=d.parts(co);self.check_sites=[];self.ncol=co.size
        q=obs['diameter_pair'];i=np.array(q);Y=d.value(self.parts,i,0,new)[:,0];v=Y[0]-Y[1];v/=np.linalg.norm(v)
        self.dD=self.position(i[:1],0,v[None])-self.position(i[1:],0,v[None]);self.D=obs['diameter']
        for rec in obs['phases']:
            j=rec['turn'][0];order=np.asarray(rec['metric_active'])
            ix=np.unique(np.r_[np.linspace(0,d.n-1,250,dtype=int),order])
            y=d.value(self.parts,ix,j,new);g=d.target(ix,j,new);E,K,V,S,N=spectra(y,g)
            op,_=d.ops(ix,j,new);T=y[:,1:3];G=S@T
            U,W=[wt(op[1:3],S[:,a]) for a in range(2)]
            self.gram.append([2*vector(U,G[:,0]),np.sqrt(2.)*(vector(U,G[:,1])+vector(W,G[:,0])),2*vector(W,G[:,1])])
            self.res.append(pack(G@G.swapaxes(1,2)-np.eye(2)))
            self.check_sites.append((j,ix,np.max(abs(E),axis=1)))
            cur=[];vals=[];I=T@T.swapaxes(1,2)
            for z,sgn in ((0,-1),(1,1)):
                v=V[:,:,z];a,b=v.T;pr=np.column_stack((a*a,2*a*b,b*b))
                h=np.einsum('ni,nid->nd',pr,y[:,3:]);Tv=np.einsum('ni,nid->nd',v,T)
                gamma=np.linalg.solve(I,np.einsum('nid,nd->ni',T,h)[:,:,None])[:,:,0]
                A=wt(op[3:],pr)-wt(op[1:3],gamma)
                J=sgn*.1*self.D*(vector(A,N)-2*vector(wt(op[1:3],v),K[:,z,None]*Tv))
                val=sgn*.1*self.D*K[:,z]
                cur.append(J+sparse.csr_matrix((val/self.D)[:,None])@self.dD);vals.append(val)
            self.k.append(cur);self.kr.append(vals)
            uses=np.linspace(0,len(ix)-1,36,dtype=int);H=[]
            inv=np.linalg.inv(g)
            for mult,idx in ((inv[:,0,0],3),(2*inv[:,0,1],4),(inv[:,1,1],5)):
                H.append(rows(op[idx][uses],mult[uses]))
            self.smooth.append(sparse.block_diag([sum(H)]*3,format='csr'))
            for q in rec['ordered_pairs']:
                row=self.ballrow(q,j)
                if row is not None:
                    self.ball.append(row);self.br.append(min(0.,-.0008-q['defect']))
        self.Am,self.rm=self.displacement()

    def position(self,ix,j,e):
        d=self.d;A=d.ops(ix,j,self.new)[0][0];r=np.asarray(e).copy();r[d.moving[ix]]=r[d.moving[ix]]@rotation(2*np.pi*j/d.angles)
        return vector(A,r)

    def normal(self,i,j,e):
        d=self.d;ix=np.array([i]);y=d.value(self.parts,ix,j,self.new);T=y[:,1:3];I=T@T.swapaxes(1,2)
        N=d.orientation[i]*np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N)
        v=e@rotation(2*np.pi*j/d.angles) if d.moving[i] else e
        coeff=np.linalg.solve(I[0],T[0]@v)
        op,_=d.ops(ix,j,self.new);return vector(-coeff[0]*op[1]-coeff[1]*op[2],N)

    def ballrow(self,q,j):
        i,l=q['source'],q['target'];ids=np.array([i,l]);d=self.d;sig=q['sign'];tau=.1*self.D
        y=d.value(self.parts,ids,j,self.new);z=d.world(y,ids,j);n=np.cross(z[0,1],z[0,2])*d.orientation[i];n/=np.linalg.norm(n)
        a,b=z[:,0];v=a+sig*tau*n-b
        if np.linalg.norm(a-b)<.021:return None
        return 2*(self.position(ids[1:],j,v[None])-self.position(ids[:1],j,v[None])-sig*tau*self.normal(i,j,v))+.2*(tau-sig*v@n)*self.dD

    def displacement(self):
        d=self.d;obs=self.obs;al=obs['alignment'];j=al['step']
        rows0=al['sample_rows'];src=al['source_rows']
        M=[];rhs=[]
        for z in al['components']:
            ii=z['indices'];i=rows0[ii];o=src[ii];w=z['weights'];R=z['rotation']
            X=d.value(self.parts,o,0,self.new)[:,0];Y=d.world(d.value(self.parts,i,j,self.new)[:,0],i,j)
            err=Y-X@R.T-z['translation'];size=np.sqrt(z['lower_squared']);fac=w/max(1e-12,size)
            s=err*fac[:,None]
            A=self.position(i,j,s)-self.position(o,0,s@R)
            M.append(sparse.csr_matrix(A.sum(axis=0))/self.D-size*self.dD/self.D**2)
            rhs.append(max(0.,.306-size/self.D))
        return sparse.vstack(M,format='csr'),np.array(rhs)

    def directions(self,peak,curve,align,smooth,damp):
        A=[];b=[];N=sum(len(v[1]) for v in self.check_sites);M=len(self.check_sites)
        for J,r,cur,val,h,(_,idx,ext) in zip(self.gram,self.res,self.k,self.kr,self.smooth,self.check_sites,strict=True):
            scale=np.sqrt(.025+(ext/max(self.obs['eta'],1e-7))**peak)/np.sqrt(N)
            for k in range(3):A.append(rows(J[k],scale));b.append(-scale*r[:,k])
            for C,u in zip(cur,val,strict=True):
                use=u>.78
                if np.any(use):
                    k=curve*np.sqrt(np.maximum(.02,(u[use]-.78)/.22))/np.sqrt(M*max(1,use.sum()))
                    A.append(rows(C[use],k));b.append((.94-u[use])*k)
            A.append(h*smooth/np.sqrt(N));b.append(np.zeros(h.shape[0]))
        A.append(align*self.Am);b.append(align*self.rm)
        if self.ball:
            C=sparse.vstack(self.ball,format='csr');A.append(.35*C/np.sqrt(C.shape[0]));b.append(.35*np.asarray(self.br)/np.sqrt(C.shape[0]))
        C=sparse.vstack(A,format='csr');r=np.concatenate(b)
        scale=1/np.sqrt(damp**2+np.asarray(C.multiply(C).sum(axis=0)).ravel());W=sparse.diags(scale)
        K=sparse.vstack((C@W,sparse.diags(damp*scale)),format='csr')
        sol=lsmr(K,np.r_[r,np.zeros(self.ncol)],maxiter=420,atol=1e-9,btol=1e-9)
        q=sol[0]*scale;D=q.reshape(3,-1).T
        return D,dict(status=sol[1],iterations=sol[2],rows=C.shape[0],unknowns=self.ncol,
          linear_initial=float(r@r),linear_final=float(np.sum((C@q-r)**2)),peak_power=peak,curvature_weight=curve,amplitude_weight=align)

    @measured('B11_signed_fixed_source_true_metric_and_extreme_principal_curvature_variations')
    def signed(self):
        q=.004*np.sin(np.arange(self.ncol)*.778+.3);D=q.reshape(3,-1).T;h=1.5e-5
        diff=0.;kerr=0.
        for m,((j,ix,_),A,cur) in enumerate(zip(self.check_sites,self.gram,self.k,strict=True)):
            take=np.linspace(0,len(ix)-1,11,dtype=int);t=ix[take];idx=np.array(self.obs['diameter_pair'])
            g=self.d.target(t,j,self.new);G=[];K=[]
            for z in (-h,h):
                co=self.co+z*D;y=self.d.actual(co,t,j,self.new);yy=self.d.actual(co,idx,0,self.new)
                DD=self.D if self.new else np.linalg.norm(yy[0,0]-yy[1,0]);E,k,_,S,_=spectra(y,g);T=S@y[:,1:3]
                G.append(pack(T@T.swapaxes(1,2)));K.append(.1*DD*np.column_stack((-k[:,0],k[:,1])))
            dg=np.column_stack([a[take]@q for a in A]);dk=np.column_stack([a[take]@q for a in cur])
            use=np.abs(self.kr[m][0][take]+self.kr[m][1][take])>1e-5
            diff=max(diff,np.max(abs((G[1]-G[0])/(2*h)-dg)/np.maximum(1,abs(dg))))
            kerr=max(kerr,np.max(abs((K[1]-K[0])/(2*h)-dk)[use]/np.maximum(1,abs(dk[use])),initial=0.))
        return dict(three_Gram=diff,signed_curvatures=kerr)


@measured('B11_sparse_joint_periodic_time_and_spatial_coefficients_on_the_full_material_sphere')
def solve(M):
    finite=M.signed()
    if not np.isfinite(list(finite.values())).all() or max(finite.values())>.001:return [],dict(signed=finite,reason='two-sided physical derivative unresolved')
    props=[];hist=[]
    for pk,bc,a,s,d in ((2,.45,.2,.01,.0009),(5,1.5,.9,.005,.0014),(8,.4,2.2,.012,.0018),
                          (5,.0,4.,.025,.0025),(3,1.6,5.,.017,.0016)):
        q,rec=M.directions(pk,bc,a,s,d);m=len(hist);hist.append(rec)
        for h in (1.,.5,.22,.085,.03,.009):
            props.append((h*q,m,h))
    return props,dict(signed=finite,systems=hist)
