"""Change the entire material differential at protected landmarks and constrain the true endpoint-to-endpoint comparison at fixed labels."""
from pathlib import Path
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack
from flint import ctx
from directed_terminal_point import J,layer,spline,a
from independent_registered_wide_torus import Wide,pair_radius
from registered_wide_world import basis,gfield
from wide_physical_endpoints import time_pair
from canonical_joint_normal import material,report


def torus(x):
    return (x+.5)%1.-.5


def fixed_marks(world):
    ctx.prec=192
    w=world.base;points=[];radii=[]
    for z in w.f.raw_marks:
        q=[J(x) for x in z]
        for k,c in w.f.layers:q=layer(q,k,c)
        jet=spline(q,w.chart[0]);center=[(u+v).x for u,v in zip(q,jet)]
        xy=[float(v.mid()) for v in center]
        radii.append(max(float(abs(v-a(m)).upper()) for v,m in zip(center,xy)))
        points.append(xy)
    if max(radii)>6e-15:raise ArithmeticError('true fixed control coordinates not isolated')
    return np.array(points)%1.,max(radii)


class Germs:
    def __init__(self,world,old):
        marks,self.err=fixed_marks(world);nodes=list(marks);all_y=old['common_labels']
        peak=np.array([pair_radius(h)[0] for h in old['actual_metrics'].transpose(1,0,2,3)])
        for idx in np.argsort(-peak):
            q=all_y[idx]%1.
            if np.linalg.norm(torus(q-nodes),axis=1).min()>.012:nodes.append(q)
        self.fixed=np.array(nodes)
        ds=np.linalg.norm(torus(self.fixed[:,None]-self.fixed[None]),axis=2)
        np.fill_diagonal(ds,np.inf)
        self.rguard=np.minimum(.055,.41*ds.min(axis=1))
        if np.min(self.rguard)<2e-5:raise ArithmeticError('overlapping or unresolved protected material labels')
        grid=(np.indices((5,7)).reshape(2,-1).T+[.31,.49])/[5,7]
        self.c=np.vstack((self.fixed,grid));self.width=np.r_[np.full(len(self.fixed),.092),np.full(len(grid),.18)]
        self.n=3*len(self.c)
        self.Vf=self.raw(self.fixed)[0]
        self.work_extra=np.vstack((all_y,self.fixed))
        self.sample_offsets=np.array([[np.cos(v),np.sin(v)] for v in np.arange(8)*np.pi/4])
        ro=np.vstack([(self.fixed[:,None,:]+self.rguard[:,None,None]*r*self.sample_offsets)%1. for r in (.39,.83,1.38)])
        self.work_extra=np.vstack((self.work_extra,ro.reshape(-1,2)))

    def raw(self,z):
        d=torus(z[:,None]-self.c[None]);b,g=basis(z,self.c,self.width)
        # Each scalar raw function has dimension of material length.
        v=np.concatenate((self.width[None,:,None]*np.ones((len(z),1,1)),d),axis=2)
        raw=(b[:,:,None]*v).reshape(len(z),-1)
        grad=g[:,:,:,None]*v[:,None]
        grad[:,0,:,1]+=b;grad[:,1,:,2]+=b
        return raw,grad.reshape(len(z),2,-1)

    def eval(self,z):
        raw,grad=self.raw(z);b,g=basis(z,self.fixed,self.rguard)
        return raw-b@self.Vf,grad-g@self.Vf

    def lip(self,C):
        # A priori global bound. The balls carrying the fixed-value corrections
        # are disjoint; grid cells bound the raw supports which can be active.
        d=np.linalg.norm(torus(self.cell[:,None]-self.c[None]),axis=2)
        overlap=d<self.width[None]+.012
        A=C.reshape(len(C),len(self.c),3,2)
        n=2*np.sum(abs(A[:,:,0]),axis=2)+2*np.sum(abs(A[:,:,1:]),axis=(2,3))
        raw=np.max(overlap@n.T,axis=0)
        corr=np.max(2*np.sum(abs(self.Vf[None]@C),axis=2)/self.rguard[None],axis=1)
        return float(np.max(raw+corr))+1e-8

    def rigorous_lip(self,C):
        # Exact dyadic centers are used to count active support cells. The
        # input marked centers differ from their binary64 representatives by
        # <6e-15. Round upward by 1e-8 in every scalar coefficient phi_j(m).
        F=Fraction.from_float;centers=[[F(float(a)) for a in v] for v in self.c]
        widths=[F(float(w)) for w in self.width];guards=[F(float(w)) for w in self.rguard]
        grid=48;pad=Fraction(1,10**10);maxval=Fraction(0)
        active=[]
        for i in range(grid):
            for j in range(grid):
                xy=[Fraction(2*i+1,2*grid),Fraction(2*j+1,2*grid)];ids=[]
                for k,c in enumerate(centers):
                    dd=[max(Fraction(0),min((x-y)%1,(y-x)%1)-Fraction(1,2*grid)-pad) for x,y in zip(xy,c)]
                    if sum(v*v for v in dd)<=(widths[k]+pad)**2:ids.append(k)
                active.append(ids)
        for c in C:
            coeff=[[F(float(x)) for x in row] for row in c]
            norms=[sum(abs(x) for row in coeff[3*i:3*i+3] for x in row)*2 for i in range(len(centers))]
            raw=max(sum((norms[i] for i in ids),Fraction(0)) for ids in active)
            corr=Fraction(0)
            for j,row in enumerate(self.Vf):
                v=[sum(F(float(x))*k[u] for x,k in zip(row,coeff)) for u in (0,1)]
                err=sum(abs(x) for k in coeff for x in k)/10**8
                corr=max(corr,2*(sum(abs(x) for x in v)+err)/guards[j])
            maxval=max(maxval,raw+corr)
        if maxval>=1:raise ArithmeticError(('exact chart degree-one reserve',float(maxval)))
        return str(maxval),float(maxval)


class Price:
    def __init__(self,p):
        self.world=Wide(p);w=self.world
        old=np.load(p/'wide-two-ended-physical-and-registered-torus-after-held-contact-and-metric-exchange.npz')
        self.g=Germs(w,old);self.g.cell=material((64,64),.5)
        self.ts=np.unique(np.r_[np.linspace(0,1,31),old['actual'][np.argsort(old['actual'][:,3])[-14:],0]])
        self.knots=np.array([0.,.125,.32,.59,.82,1.])
        self.z=np.vstack((material((43,57),.326),self.g.work_extra))%1.
        self.v,self.d=self.g.eval(self.z);self.m=self.g.n
        self.H=self.world.target['deviation'];self.data=np.array([w.at_common(t,self.z) for t in self.ts])
        self.q=self.g.fixed;self.bq,self.dq=self.g.eval(self.q)
        self.anchorG=np.array([w.at_common(t,self.q) for t in (0.,1.)])
        self.fd=None

    def stage(self,it,C,rows,z=None,d=None,b=None,G=None):
        if z is None:z=self.z;d=self.d;b=self.v;G=self.data[it]
        y=z+b@C;R=np.eye(2)+(d@C).transpose(0,2,1)
        H,_=gfield(y,self.H,self.world.gpar,False);g=R.transpose(0,2,1)@H@R
        Q=np.linalg.inv(np.linalg.cholesky(g));ev,U=np.linalg.eigh(Q@G@Q.transpose(0,2,1))
        vals=[];M=[]
        if rows:
            for j,sign in [(0,-1.),(1,1.)]:
                loss=sign*(ev[:,j]-1.);ids=np.argsort(loss)[-18:]
                u=np.einsum('nji,nj->ni',Q[ids],U[ids,:,j]);v=np.einsum('nij,nj->ni',R[ids],u)
                h,dh=gfield(y[ids],self.H,self.world.gpar,True)
                hv=np.einsum('nij,nj->ni',h,v);dv=np.einsum('ni,nkij,nj->nk',v,dh,v)
                du=np.einsum('nim,ni->nm',d[ids],u)
                M.append((-sign*ev[ids,j,None,None]*(2*du[:,:,None]*hv[:,None]+b[ids,:,None]*dv[:,None])).reshape(len(ids),-1))
                vals.extend(loss[ids])
        return float(abs(ev-1).max()),M,vals

    def pairs(self,C,rows):
        # The new map fixes every point at which these two tensors are compared.
        R=np.array([np.eye(2)+(self.dq@c).transpose(0,2,1) for c in C[[0,-1]]])
        I=np.linalg.inv(R);G=I.transpose(0,1,3,2)@self.anchorG@I
        vm=[];loads=[]
        for hi,lo in ((0,1),(1,0)):
            Q=np.linalg.inv(np.linalg.cholesky(G[lo]));ev,U=np.linalg.eigh(Q@G[hi]@Q.transpose(0,2,1))
            lam=ev[:,1];vm.extend((lam-1)/(lam+1));u=(Q.transpose(0,2,1)@U[:,:,1:2])[:,:,0]
            if rows:
                line=np.zeros((len(u),len(self.knots),self.m,2))
                for side,sg in ((hi,1),(lo,-1)):
                    h=(G[side]@u[:,:,None])[:,:,0];w=(I[side]@u[:,:,None])[:,:,0]
                    du=np.einsum('nim,ni->nm',self.dq,w)
                    scale=-sg*4*lam/((lam+1)**2*np.sum(u*h,axis=1))
                    line[:,(0,-1)[side]]=scale[:,None,None]*du[:,:,None]*h[:,None,:]
                loads.append(line.reshape(len(u),-1))
        return max(vm),loads,vm

    def assess(self,C,rows=False):
        A=[];rhs=[];peak=0.;n=2*self.m
        for it,t in enumerate(self.ts):
            k,h=time_pair(float(t),self.knots);c=(1-h)*C[k]+h*C[k+1]
            m,J,v=self.stage(it,c,rows);peak=max(peak,m)
            if rows:
                J=csr_matrix(np.vstack(J));nn=J.shape[0]
                A.append(hstack((csr_matrix((nn,k*n)),(1-h)*J,h*J,csr_matrix((nn,(len(C)-2-k)*n)),
                        csr_matrix(-np.ones((nn,1))),csr_matrix((nn,1))),format='csr'));rhs.extend(-np.asarray(v))
        pair,L,v=self.pairs(C,rows)
        if rows:
            L=csr_matrix(np.vstack(L));n=L.shape[0]
            A.append(hstack((L,csr_matrix((n,1)),csr_matrix(-np.ones((n,1)))),format='csr'));rhs.extend(-np.asarray(v))
        return np.array([peak,pair]),A,rhs

    def solve(self,out):
        C=np.zeros((len(self.knots),self.m,2));hist=[];trust=.003
        init,A,b=self.assess(C,True);old=init.copy()
        n=C.size;J=np.vstack(self.pairs(C,True)[1])
        probe=np.sin(np.arange(n)*.32).reshape(C.shape)*.008;eps=1e-5
        p=np.asarray(self.pairs(C+eps*probe,False)[2]);q=np.asarray(self.pairs(C-eps*probe,False)[2])
        fd=float(np.max(abs((p-q)/(2*eps)-J@probe.ravel())))
        if fd>1e-6:raise ArithmeticError(('pair pullback derivative',fd))
        for it in range(9):
            if it:old,A,b=self.assess(C,True)
            op=linprog(np.r_[np.zeros(n),1.,.45],A_ub=vstack(A),b_ub=b,
                       bounds=[(-trust,trust)]*n+[(0,old[0]+1e-7),(0,old[1]+1e-7)],
                       method='highs',options={'time_limit':125})
            if not op.success:hist.append(dict(reason=op.message));break
            D=op.x[:-2].reshape(C.shape);yes=False
            for h in (1.,.5,.25,.125,.0625,.03125,.015625):
                cc=np.rint((C+h*D)*2**38)/2**38
                if self.g.lip(cc)>.72:continue
                new=self.assess(cc)[0]
                if max(new-old)<5e-7 and np.dot([1.,.45],old-new)>1e-5:
                    C=cc;yes=True;hist.append(dict(step=it,h=h,metric=float(new[0]),pair=float(new[1])))
                    print('nonlinear fixed-landmark differential update',hist[-1],flush=True);break
            if not yes:trust*=.5;hist.append(dict(step=it,accepted=False))
        final=self.assess(C)[0];lf=self.g.rigorous_lip(C)
        hold=np.unique(np.r_[(np.arange(36)+.263)/36,0,1])
        z=np.vstack((material((65,77),.714),self.g.work_extra))%1.;b,d=self.g.eval(z)
        held=[];sites=[]
        for t in hold:
            k,h=time_pair(t,self.knots);G=self.world.at_common(t,z)
            held.append(self.stage(0,(1-h)*C[k]+h*C[k+1],False,z,d,b,G)[0])
        np.savez_compressed(out/'fixed-mark-first-jet-material-charts-on-the-fourteen-step-physical-torus.npz',
            coefficients=C,knots=self.knots,centers=self.g.c,radius=self.g.width,fixed=self.g.fixed,guards=self.g.rguard,
            held_times=hold,held_metric=held,phase=self.ts,old_fixed_anchor_grams=self.anchorG)
        return dict(initial=init.tolist(),final=final.tolist(),full_held=float(max(held)),held_at=float(hold[np.argmax(held)]),
                    working=[len(self.ts),len(self.z)],held=[len(hold),len(z)],marked_coordinate_error=self.g.err,
                    fixed_centers=len(self.q),grad_pair_error=fd,true_lipschitz_upper=lf[1],exact_fraction=lf[0],
                    steps=hist)


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    ans=Price(p).solve(out);report(out,'full-material-jets-at-fixed-landmarks-and-the-independent-endpoint-metric-window.json',ans)
    print('true two-endpoint metric window after fixed-landmark differential changes',ans,flush=True)


if __name__=='__main__':main()
