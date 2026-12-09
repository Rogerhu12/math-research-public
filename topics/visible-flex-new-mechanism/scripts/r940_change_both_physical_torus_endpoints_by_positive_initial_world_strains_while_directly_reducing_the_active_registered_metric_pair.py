"""Apply nonuniform physical strains to both endpoint images and test the two endpoint metrics, the whole fixed target, rolling geometry and signed material motions on the same candidate."""
from pathlib import Path
import json
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,vstack,hstack,eye,kron
from scipy.spatial import cKDTree
from geometry import Basis
from independent_registered_wide_torus import Wide
from registered_wide_world import basis,gfield
from fixed_landmark_differentials import Germs
from wide_physical_endpoints import differentiated_rows,time_pair,secant_jets,mix
from canonical_joint_normal import material,report,at_coeff
from coordinate_accepted_torus import fullchart,contact,inverse_map


class Surface(Wide):
    def __init__(self,p):
        super().__init__(p);self.germ=None
        name=p/'fixed-mark-first-jet-material-charts-on-the-fourteen-step-physical-torus.npz'
        if name.exists():
            old=np.load(p/'wide-two-ended-physical-and-registered-torus-after-held-contact-and-metric-exchange.npz')
            model=Germs(self,old);z=np.load(name)
            if np.max(abs(model.c-z['centers']))>8e-15:raise ArithmeticError('material parent centers do not agree')
            self.germ=(model,z['knots'],z['coefficients'])

    def last(self,t,z):
        if self.germ is None:return z,np.broadcast_to(np.eye(2),(len(z),2,2))
        m,tk,C=self.germ;k,h=time_pair(t,tk);v,d=m.eval(z);c=(1-h)*C[k]+h*C[k+1]
        return z+v@c,np.eye(2)+(d@c).transpose(0,2,1)

    def yjet(self,t,z):
        w=self.base;x=t*len(w.chart);j=min(int(x),len(w.chart)-1);u=x-j;h=u*u*(3-2*u)
        S=Basis(z,*w.ctr_shape,1).jets((1-h)*w.chart[j]+h*w.chart[(j+1)%len(w.chart)])
        y=z+S[:,0];J=np.eye(2)+S[:,1:].transpose(0,2,1)
        c=at_coeff(t,self.ct,self.coeff);b,d=basis(y,self.centers,self.width)
        y=y+b@c;J=(np.eye(2)+(d@c).transpose(0,2,1))@J
        y,R=self.last(t,y)
        return y,R@J,None

    def physical(self,t,z,cache=None):
        if cache is None:cache=self.chart(z),[v.toarray() for v in Basis(z,*self.shape,2).b]
        f,B=cache;W=self.original(t,f);A=self.original(t,self.cache)[:,0]
        return mix(W,secant_jets(W,A),B,at_coeff(t,self.t,self.c))

    def at_query(self,t,y):
        z=inverse_map(y,lambda x:self.yjet(t,x));_,J,_=self.yjet(t,z)
        W=self.physical(t,z);T=np.linalg.solve(J.transpose(0,2,1),W[:,1:3])
        return W,T,J


def unique_periodic(z,tol=3e-6):
    # Same raw points from multiple old audits often coincide at a periodic
    # seam, where a divided chord would be dominated by roundoff.
    from collections import defaultdict
    bins=defaultdict(list);n=int(1/tol);res=[]
    for p in z%1.:
        ix,iy=np.floor(p*n).astype(int)
        nearby=[j for i in (-1,0,1) for k in (-1,0,1) for j in bins[((ix+i)%n,(iy+k)%n)]]
        if any(np.linalg.norm((res[j]-p+.5)%1.-.5)<tol for j in nearby):continue
        bins[(ix,iy)].append(len(res));res.append(p)
    return np.asarray(res)


class Ridge:
    def __init__(self,n,b,h):
        self.n=np.asarray(n);self.b=np.asarray(b);self.h=np.asarray(h);self.k=len(h)
    def coefficients(self,W):
        z=(W[:,0]@self.n.T-self.b)/self.h
        u=np.tanh(z);a=1-u*u
        return u,a,2*u*a/self.h
    def transformed(self,W,c):
        u,a,da=self.coefficients(W)
        T=W[:,1:3]@self.n.T;H=W[:,3:]@self.n.T
        Y=W.copy();Y[:,0]-=((u*self.h)*c)@self.n
        Y[:,1:3]-=(a[:,None]*T*c)@self.n
        uv=np.stack((T[:,0]**2,T[:,0]*T[:,1],T[:,1]**2),axis=1)
        Y[:,3:]+=((da[:,None]*uv-a[:,None]*H)*c)@self.n
        return Y
    def load(self,W,L):
        u,a,da=self.coefficients(W);t=W[:,1:3]@self.n.T;h=W[:,3:]@self.n.T
        uv=np.stack((t[:,0]**2,t[:,0]*t[:,1],t[:,1]**2),axis=1)
        return -(L[:,0]@self.n.T)*u*self.h-np.sum((L[:,1:3]@self.n.T)*a[:,None]*t,axis=1)+np.sum((L[:,3:]@self.n.T)*(da[:,None]*uv-a[:,None]*h),axis=1)


def generalized(A,B):
    Q=np.linalg.inv(np.linalg.cholesky(B))
    lam,V=np.linalg.eigh(Q@A@Q.transpose(0,2,1))
    return lam[:,1],(Q.transpose(0,2,1)@V[:,:,1:2])[:,:,0]


def signed(X,Y,r):
    ids=np.asarray(r['labels'],int);w=np.array(r['weights']);w=w/w.sum()
    x=X[ids];y=Y[ids];x=x-w@x;y=y-w@y
    U,s,V=np.linalg.svd(x.T@(w[:,None]*y))
    U[:,-1]*=int(r['sign'])*np.sign(np.linalg.det(U@V));R=U@V
    d=y-x@R;f=np.sqrt(w@np.sum(d*d,axis=1));a=w[:,None]*d/f
    P,Q=np.zeros_like(X),np.zeros_like(Y)
    np.add.at(P,ids,-a@R.T);np.add.at(Q,ids,a)
    return f,P,Q


class Problem:
    def __init__(self,p):
        self.w=Surface(p);w=self.w
        old=np.load(p/'wide-two-ended-physical-and-registered-torus-after-held-contact-and-metric-exchange.npz')
        info=old['actual'];self.ts=np.unique(np.r_[np.linspace(0,1,41),info[np.unique(np.concatenate([np.argsort(info[:,j])[-12:] for j in (1,2,3)])),0]])
        hot=info[np.unique(np.concatenate([np.argsort(info[:,j])[-32:] for j in (1,2,3)]))]
        self.z=unique_periodic(np.vstack((material((51,63),.332),hot[:,4:6],hot[:,6:8],hot[:,8:10],hot[:,10:12])))
        self.tk=np.linspace(0,1,7);cap=Fraction(2634864521179,10**12)
        name=p/'two-new-initial-diameter-bounds-from-true-physical-anchor-matching-and-real-world-chords.json'
        if name.exists():
            doc=json.loads(name.read_text())
            if 'new_initial_diameters' not in doc:
                for key in ('summary','result','data'):
                    if key in doc and 'new_initial_diameters' in doc[key]:doc=doc[key];break
            rr=[v for v in doc['new_initial_diameters'] if v['family'].startswith('wider-convex')][0]
            cap=min(cap,Fraction(rr['exact_upper']))
        self.cap=float(np.nextafter(float(cap),np.inf));self.r=float(np.nextafter(float(cap/Fraction(10)),np.inf))
        self.q=old['common_labels']%1.
        self.end=[];self.J=[]
        for t in (0.,1.):
            W,T,J=w.at_query(t,self.q);self.end.append(W);self.J.append(J)
        self.mark=np.array([w.physical(t,fullchart(np.array(w.base.f.raw_marks),w.base.f.layers)[0]) for t in (0.,1.)])
        self.meas=json.loads((p/'two-stronger-registered-witnesses-on-the-actual-canonical-physical-parent.json').read_text())['measures']
        self.ridges=self.make_planes(hot);self.n=self.ridges.k;self.fd=None
        self.frames,self.Q=self.make_bank(self.z,self.ts)
    def make_planes(self,hot):
        N=[];b=[];hh=[];sc=2**25
        def add(x,n,h):
            n=n/np.linalg.norm(n)
            if n[np.argmax(abs(n))]<0:n=-n
            # The defining world normals are dyadic and have norm strictly below one.
            n=np.rint((1-2**-19)*n*sc)/sc
            cc=np.rint(np.dot(x,n)*sc)/sc
            if any(abs(cc-s)<.12 and abs(n@m)>.961 and h==w for m,s,w in zip(N,b,hh)):return
            N.append(n);b.append(cc);hh.append(h)
        I=[np.linalg.solve(j.transpose(0,2,1),W[:,1:3]) for W,j in zip(self.end,self.J)]
        G=[T@T.transpose(0,2,1) for T in I]
        for hi,lo in ((0,1),(1,0)):
            v,U=generalized(G[hi],G[lo])
            for j in np.argsort(v)[-5:]:
                for k in (0,1):
                    W=self.end[k][j];n=U[j]@I[k][j]
                    for aa in (n,np.cross(W[1],W[2]),W[1]+W[2],W[1]-W[2]):
                        add(W[0],aa,.25)
                    add(W[0],n,.5)
        for iw in np.linspace(0,len(hot)-1,min(12,len(hot))).astype(int):
            q=hot[iw];ww=self.w.physical(q[0],q[4:6][None])[0]
            normal=np.cross(ww[1],ww[2]);normal/=np.linalg.norm(normal)
            for vec in (ww[1],ww[2]):
                tangent=vec/np.linalg.norm(vec);add(ww[0],tangent,.375)
                # A purely tangent or purely normal strain has zero bending
                # load at this point. Oblique offset planes provide both signs.
                for sg in (-1.,1.):
                    direction=(tangent+sg*normal)/np.sqrt(2.)
                    for delay in (-.17,.17):add(ww[0]+delay*direction,direction,.375)
        return Ridge(N,b,hh)
    def make_bank(self,z,ts):
        w=self.w;cache=w.chart(z),[d.toarray() for d in Basis(z,*w.shape,2).b]
        Ws=[];Qs=[]
        for t in ts:
            Y,J,_=w.yjet(t,z);H,_=gfield(Y,w.target['deviation'],w.gpar,False)
            Q=np.linalg.inv(np.linalg.cholesky(J.transpose(0,2,1)@H@J))
            Ws.append(w.physical(t,z,cache));Qs.append(Q)
        return Ws,Qs
    def pair(self,C,rows):
        rr=self.ridges;ys=[rr.transformed(W,c) for W,c in zip(self.end,C[[0,-1]])]
        T=[np.linalg.solve(j.transpose(0,2,1),y[:,1:3]) for y,j in zip(ys,self.J)]
        G=[h@h.transpose(0,2,1) for h in T];v=[];m=[]
        for hi,lo in ((0,1),(1,0)):
            lam,u=generalized(G[hi],G[lo]);v.extend((lam-1)/(lam+1))
            if rows:
                MM=np.zeros((len(u),len(self.tk),self.n))
                for side,sg in ((hi,1.),(lo,-1.)):
                    raw=np.linalg.solve(self.J[side],u[:,:,None])[:,:,0];tan=np.einsum('pi,pij->pj',u,T[side])
                    en=np.sum(tan*tan,axis=1);fac=4*sg*lam/(en*(lam+1)**2)
                    L=np.zeros_like(ys[side]);L[:,1:3]=fac[:,None,None]*raw[:,:,None]*tan[:,None,:]
                    MM[:,(0,-1)[side]]=rr.load(self.end[side],L)
                m.append(MM.reshape(len(u),-1))
        return max(v),m,v
    def marks(self,C,rows):
        rr=self.ridges
        xy=[rr.transformed(W,c)[:,0] for W,c in zip(self.mark,C[[0,-1]])]
        v=[];M=[]
        for rec in self.meas:
            raw,x,y=signed(*xy,rec);v.append(raw/self.cap)
            if rows:
                a,b=np.zeros_like(self.mark[0]),np.zeros_like(self.mark[1]);a[:,0]=x;b[:,0]=y
                m=np.zeros_like(C);m[0]=rr.load(self.mark[0],a).sum(axis=0)/self.cap;m[-1]=rr.load(self.mark[1],b).sum(axis=0)/self.cap;M.append(m.ravel())
        return np.asarray(v),M
    def evaluate(self,C,rows):
        st=[];M=[];B=[];t0=[];t1=[];n=self.n
        for it,t in enumerate(self.ts):
            k,h=time_pair(t,self.tk);c=(1-h)*C[k]+h*C[k+1];W=self.frames[it];Q=self.Q[it];Y=self.ridges.transformed(W,c)
            if rows:
                rr=differentiated_rows(Y,Q,self.r);stat=[[],[]]
                for kind,val,i,L,j,Lj in rr:
                    J=self.ridges.load(W[i],L)
                    if j is not None:J+=self.ridges.load(W[j],Lj)
                    m=np.zeros((len(i),len(C),n));m[:,k]=(1-h)*J;m[:,k+1]=h*J
                    isg=kind=='metric';stat[0 if isg else 1].extend(val)
                    M.append(csr_matrix(m.reshape(len(i),-1)));B.extend(-val if isg else .99982-val)
                    t0.extend([-float(isg)]*len(i));t1.extend([0.]*len(i))
                st.append([max(a) for a in stat])
            else:
                g=Q@Y[:,1:3];e=np.linalg.eigvalsh(g@g.transpose(0,2,1));f,_,v=contact(Y,self.r)
                st.append([abs(e-1).max(),max(max(f),max(v))])
        pair,lp,v=self.pair(C,rows);marks,m=self.marks(C,rows)
        if rows:
            M.extend([csr_matrix(a) for a in lp]);B.extend(-np.array(v));t0.extend([0.]*len(v));t1.extend([-1.]*len(v))
            M.append(csr_matrix(-np.stack(m)));B.extend(marks-.3005);t0.extend([0.]*len(m));t1.extend([0.]*len(m))
        measures=np.r_[np.array(st).max(axis=0),pair,marks]
        if not rows:return measures,None,None
        MM=vstack(M);return measures,hstack((MM,-MM,csr_matrix(np.c_[t0,t1])),format='csr'),list(B)
    def solve(self,out):
        C=np.zeros((2,len(self.tk),self.n));hist=[];trust=.010;n=C[0].size
        op0=self.evaluate(C[0]-C[1],False)[0]
        p=np.cos(np.arange(n)*.137).reshape(C.shape[1:])*.007;dh=2e-5
        vals=np.asarray(self.pair(dh*p,False)[2])-np.asarray(self.pair(-dh*p,False)[2])
        fd=float(np.max(abs(vals/(2*dh)-np.vstack(self.pair(C[0],True)[1])@p.ravel())))
        m0,j=self.marks(C[0],True);fdmark=float(np.max(abs((self.marks(dh*p,False)[0]-self.marks(-dh*p,False)[0])/(2*dh)-np.array(j)@p.ravel())))
        if max(fd,fdmark)>4e-7:raise ArithmeticError(('protected world derivatives',fd,fdmark))
        for it in range(8):
            old,A,B=self.evaluate(C[0]-C[1],True)
            # Absolute coefficients are separately constrained at every defining
            # time. At zero the algebraic minus part is identically zero.
            cap=kron(eye(len(self.tk)),np.ones((1,self.n)),format='csr')
            total=hstack((cap,cap,csr_matrix((len(self.tk),2))),format='csr')
            end=np.zeros(C.shape);end[:,-1]=self.ridges.h
            M=vstack((A,total,csr_matrix(np.r_[end.ravel(),0.,0.][None])))
            b=np.r_[B,.48-(C[0]+C[1]).sum(axis=1),.055-np.sum(C*end)]
            lo=-np.minimum(C,trust);hi=np.full_like(C,trust);lo[1,0]=0;hi[1,0]=0
            bounds=list(zip(lo.ravel(),hi.ravel()))+[(0.,old[0]+5e-5),(0.,old[2]+5e-5)]
            opt=linprog(np.r_[np.full(2*n,.0005),1.,.40],A_ub=M,b_ub=b,bounds=bounds,method='highs',options={'time_limit':115})
            if not opt.success:hist.append(dict(old=old.tolist(),failure=opt.message));break
            D=opt.x[:-2].reshape(C.shape);win=None
            for h in (1.,.5,.25,.125,.0625,.03125):
                new=np.maximum(0,np.floor(np.maximum(0,C+h*D)*2**38)/2**38);c=new[0]-new[1]
                st=self.evaluate(c,False)[0]
                if st[1]<max(.9999,old[1]+1e-8) and min(st[3:])>.30045 and st[0]<old[0]+2e-6 and st[2]<old[2]+2e-6 and (old[0]-st[0])+.40*(old[2]-st[2])>1e-5:
                    win=(new,st,h);break
            if win is None:hist.append(dict(step=it,accepted=False,old=old.tolist()));trust*=.48;continue
            C,st,h=win;hist.append(dict(step=it,h=h,values=st.tolist()))
            print('accepted nonuniform physical endpoint deformation',hist[-1],flush=True)
        coeff=C[0]-C[1];final=self.evaluate(coeff,False)[0]
        tsum=np.rint(C*2**38).astype(np.int64).sum(axis=(0,2))
        if np.any(C[1,0]) or max(tsum)*100>49*2**38 or max(np.sum(np.rint(self.ridges.n*2**25).astype(np.int64)**2,axis=1))>2**50:raise ArithmeticError('world convexity and injectivity budgets')
        osc=sum(Fraction.from_float(float(h))*Fraction.from_float(float(v)) for h,v in zip(self.ridges.h,C[:,-1].sum(axis=0)))
        if osc>Fraction(56,1000):raise ArithmeticError('unmarked terminal displacement budget')
        z=unique_periodic(np.vstack((material((73,89),.619),self.z[-120:])))
        ts=np.unique(np.r_[np.linspace(0,1,9),(np.arange(38)+.371)/38]);W,Q=self.make_bank(z,ts);held=[]
        for t,w,q in zip(ts,W,Q):
            k,h=time_pair(t,self.tk);v=self.ridges.transformed(w,(1-h)*coeff[k]+h*coeff[k+1]);T=q@v[:,1:3];e=np.linalg.eigvalsh(T@T.transpose(0,2,1));f,_,b=contact(v,self.r)
            held.append([t,abs(e-1).max(),max(f),max(b)])
        held=np.array(held)
        np.savez_compressed(out/'coupled-nonuniform-world-strains-on-both-registered-torus-endpoints.npz',
            control=C,times=self.tk,normals=self.ridges.n,levels=self.ridges.b,widths=self.ridges.h,
            fixed_material_labels=self.q,training_times=self.ts,held=held)
        return dict(parent=op0.tolist(),final=final.tolist(),held=held[:,1:].max(axis=0).tolist(),events=hist,source_points=len(self.z),
            held_points=len(z),time_count=len(self.ts),held_times=len(ts),directions=self.n,degree_one_lower=1-max(tsum)/2**38,
            doubled_endpoint_cost=float(osc),image_lower=.09579840-float(osc),unchanged_initial_cap=self.cap,
            actual_marker_and_pair_derivatives=[fdmark,fd],material_germ=self.w.germ is not None)


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    ans=Problem(p).solve(out);report(out,'coupled-nonuniform-physical-strains-true-endpoint-motions-and-all-torus-metric-tests.json',ans)
    print('two nonuniform ambient endpoint changes and complete common tensor on the same torus',ans,flush=True)


if __name__=='__main__':main()
