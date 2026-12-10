"""World-control rows for the conformal equal-area torus, including normalization and arbitrary ordered feet."""
import numpy as np
from scipy.sparse import csr_matrix
from affine_conformal_rows import Basis,SH,DEN,Periods,rational_jets,coordinates,time_row,mapped
from registered_harmonic_balanced import points

GRID=(11,13);WEIGHT=2**18;QUANT=2**19
NPTS=GRID[0]*GRID[1];ND=3*NPTS
class Projector:
    def __init__(self):
        x=np.stack(np.meshgrid(np.arange(SH[0])/SH[0],np.arange(SH[1])/SH[1],indexing='ij'),axis=-1).reshape(-1,2)
        B=Basis(x,*GRID,0).b[0].tocsr();B.sum_duplicates()
        data=np.rint(B.data*WEIGHT).astype(np.int64)
        for i in range(len(x)):
            sl=slice(B.indptr[i],B.indptr[i+1]);a=data[sl]
            a[np.argmax(a)]+=WEIGHT-int(a.sum())
        if data.min()<0:raise ArithmeticError('positive coarse basis')
        self.integer=csr_matrix((data,B.indices,B.indptr),shape=B.shape)
        if np.any(np.asarray(self.integer.sum(1)).ravel()!=WEIGHT):raise ArithmeticError('partition')
        self.P=self.integer.astype(float)/WEIGHT
    def world(self,K,ticks):
        if ticks.shape!=(len(K),NPTS,3):raise ValueError('coherent physical coefficient table')
        if int(np.max(abs(ticks)))*WEIGHT>=2**58:raise ArithmeticError('integer physical range')
        out=np.empty_like(K)
        for j,(X,c) in enumerate(zip(K,ticks)):
            # 2^-18 times 2^-19, rounded back to the exact 2^-34 knots.
            out[j]=X+((self.integer@c+4)//8).reshape(*SH,3)
        return out

class Weights:
    def __init__(self,B,proj):
        self.B=[(z@proj.P).tocsr() for z in B.b]
    def local(self,ids,loads):
        ids=np.asarray(ids,int);out=np.zeros((len(ids),NPTS,3))
        for j,w in enumerate(loads):
            if w is not None:out+=self.B[j][ids].toarray()[:,:,None]*w[:,None,:]
        return out.reshape(len(ids),ND)
    def global_row(self,loads):
        return sum((b.T@w for b,w in zip(self.B,loads) if w is not None),start=np.zeros((NPTS,3))).ravel()

def metric(T):return T@T.swapaxes(-1,-2)

class Values:
    def __init__(self,K,t,g,proj):
        self.g=g;self.t=t;self.raw=K/DEN
        weights=getattr(proj,'weights',Weights)
        j,a=time_row(g['maps']['knots'],t)
        self.b=a@(g['maps']['centers'][j:j+2]/int(g['maps']['denominator']));self.b2=self.b@self.b
        ba=g['BA'];Z=ba.jets(self.raw);self.wa=weights(ba,proj)
        T=Z[:,1:3];G=metric(T);w,_=coordinates(self.b,Z[:,0])
        measure=np.sqrt(np.linalg.det(G))/w**2
        self.s=np.sqrt(g['astar']/measure.mean());self.area_ratio=measure/measure.sum()
        invT=np.linalg.solve(G,T);wx=2*(self.b2*Z[:,0]-self.b)
        self.da=self.wa.global_row([-2*self.area_ratio[:,None]*wx/w[:,None],
              self.area_ratio[:,None]*invT[:,0],self.area_ratio[:,None]*invT[:,1]])
        if 'material_map' in g:y,J=g['material_map'](g['q'],t)
        else:y,J=mapped(g['q'],t,g['f'],g['c'],g['ix'],g['chart'])
        BM=Basis(y,*SH,1);self.Zm=BM.jets(self.raw);self.bm=weights(BM,proj);self.J=J
        BV=g['BG'];self.Z=BV.jets(self.raw);self.bv=weights(BV,proj)
        bh=g['BH'];self.hT=bh.jets(self.raw)[:,1:3].reshape(*g['hgrid'],2,3)
        self.bh=weights(bh,proj);self.ph=Periods(self.hT)

    def spectral(self,indices=None):
        z=self.Zm;T=z[:,1:3];w,_=coordinates(self.b,z[:,0])
        S=self.s/w;Treg=S[:,None,None]*(self.J@T);H=self.g['Hinv'];eig,V=np.linalg.eigh(metric(H@Treg))
        v=H.swapaxes(-1,-2)@V
        e=np.column_stack((1-eig[:,0],eig[:,1]-1)).ravel()
        ids=np.argsort(-e)[:54] if indices is None else indices;site=ids//2;k=ids%2;sign=2*k-1
        s0=np.arange(len(ids));direction=v[site,:,k]
        u=(direction[:,None,:]@self.J[site])[:,0,:];tu=(u[:,None,:]@T[site])[:,0,:]
        lam=eig[site,k];wx=2*(self.b2*z[site,0]-self.b)
        f=2*S[site]**2;raw=self.bm.local(site,[-2*(lam/w[site])[:,None]*wx,
                  (f*u[:,0])[:,None]*tu,(f*u[:,1])[:,None]*tu])
        return e[ids],sign[:,None]*(raw-lam[:,None]*self.da),ids

    def geometric(self,indices=None,feet=None):
        g=self.g;Z=self.Z;x=Z[:,0];T=Z[:,1:3];G=metric(T);L=np.linalg.inv(np.linalg.cholesky(G))
        N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
        II=(Z[:,3:]@N[:,:,None])[:,:,0][:,[0,1,1,2]].reshape(-1,2,2)
        kappa,U=np.linalg.eigh(L@II@L.swapaxes(-1,-2));v=L.swapaxes(-1,-2)@U
        w,_=coordinates(self.b,x);u=self.b2*x-self.b;shift=2*(N*u).sum(1)
        W=self.s*rational_jets(Z,self.b);Y=W[:,0];norm=np.cross(W[:,1],W[:,2]);norm/=np.linalg.norm(norm,axis=1)[:,None]
        if feet is None:
            ed=np.empty((len(x),2));feet=np.empty((len(x),2),np.int32)
            g['fun'](len(Y),np.ascontiguousarray(Y),np.ascontiguousarray(norm),ed,feet)
        d=x[feet]-x[:,None];r2=(d*d).sum(-1);clamp=np.maximum(r2,1e-24)
        ksec=2*(d*N[:,None]).sum(-1)/clamp
        truek=(np.concatenate((kappa,ksec),axis=1)*w[:,None]+shift[:,None])/self.s
        sgn=np.array([-1.,1.,-1.,1.]);eps=g['D']/10
        ratio=eps*(truek*sgn[None]).ravel()
        ids=np.argsort(-ratio)[:66] if indices is None else indices;site=ids//4;side=ids%4
        out=np.zeros((len(ids),len(self.da)));z=np.arange(len(x))
        invG=np.linalg.inv(G);common=(invG@(T@u[:,:,None]))[:,:,0]
        for mode in range(4):
            take=np.flatnonzero(side==mode);j=site[take]
            if not len(j):continue
            ww=w[j];xx=u[j];nn=N[j];t=T[j]
            if mode<2:
                kk=kappa[j,mode];vec=v[j,:,mode]
                tt=(vec[:,None,:]@t)[:,0]
                comb=np.column_stack((vec[:,0]**2,2*vec[:,0]*vec[:,1],vec[:,1]**2))
                acc=np.einsum('ni,nij->nj',comb,Z[j,3:])
                normal=(invG[j]@(t@acc[:,:,None]))[:,:,0]
                f=2*kk[:,None]*xx+2*self.b2*nn
                gradient=[f]
                for a in range(2):
                    gradient.append(-(ww*normal[:,a]+2*common[j,a])[:,None]*nn
                                    -(2*ww*kk*vec[:,a])[:,None]*tt)
                gradient.extend((ww*comb[:,a])[:,None]*nn for a in range(3))
                row=self.bv.local(j,gradient)
            else:
                m=mode-2;kk=ksec[j,m];end=feet[j,m];dd=d[j,m]
                r=r2[j,m]
                if np.any(r<1e-15):raise ArithmeticError('degenerate selected distant chord')
                normal=(invG[j]@(t@dd[:,:,None]))[:,:,0]
                endpoint=(2*ww/r)[:,None]*(nn-kk[:,None]*dd)
                fp=2*kk[:,None]*xx+2*self.b2*nn-endpoint
                direct=[fp]+[-(2*ww*normal[:,a]/r+2*common[j,a])[:,None]*nn for a in range(2)]
                row=self.bv.local(j,direct)+self.bv.local(end,[endpoint])
            transformed=truek[j,mode]*self.s
            out[take]=sgn[mode]*eps/self.s*(row+.5*transformed[:,None]*self.da)
        return ratio[ids],out,ids,feet

    def periods(self,vs):
        ph=self.ph;a=[];D=[]
        for v in vs:
            alpha=ph.D@v;q=(ph.inverse@alpha[...,None]);norm=(alpha*q[...,0]).sum(-1)
            en=np.mean(ph.density*norm);stress=.5*norm[...,None,None]*ph.inverse-q@q.swapaxes(-1,-2)
            row=(2*ph.density[...,None,None]*(stress@self.hT)/(ph.density.size*en)).reshape(-1,2,3)
            D.append(self.bh.global_row([None,row[:,0],row[:,1]]));a.append(np.log(en))
        return np.array(a),np.stack(D)

    def diam(self,pairs=None):
        x=self.Z[:,0];w,_=coordinates(self.b,x)
        z=self.s*(x-(x*x).sum(1)[:,None]*self.b)/w[:,None]
        if pairs is None:
            ab=set()
            for i in np.linspace(0,len(z)-1,24,dtype=int):
                for k in range(5):
                    j=int(np.argmax(((z-z[i])**2).sum(1)));ab.add(tuple(sorted((int(i),j))));i=j
            pairs=np.array(sorted(ab))
        i,j=pairs.T;d=x[j]-x[i];d2=(d*d).sum(1);dd=np.linalg.norm(z[j]-z[i],axis=1)
        wx=2*(self.b2*x-self.b)
        a=-d/d2[:,None]-.5*wx[i]/w[i,None];b=d/d2[:,None]-.5*wx[j]/w[j,None]
        row=self.bv.local(i,[a])+self.bv.local(j,[b])-.5*self.da
        return dd,dd[:,None]*row,pairs
