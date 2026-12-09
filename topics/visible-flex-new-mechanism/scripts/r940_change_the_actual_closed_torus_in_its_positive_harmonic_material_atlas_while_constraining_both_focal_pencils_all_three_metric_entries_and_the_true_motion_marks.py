"""Change the actual registered torus images, holding the diameter anchor and both terminal material witnesses, against all three metric entries."""
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix,coo_matrix
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from geometry import Basis
from return_jets import invariants
from canonical_joint_normal import report


def features(x,k):
    z=2*np.pi*x@k.T
    return np.column_stack((np.cos(z),np.sin(z)))


def pairs(X,N,r,number=10):
    tr=cKDTree(X);rr=np.arange(len(X));ans=[]
    for sign in (-1,1):
        _,ix=tr.query(X+sign*r*N,k=5)
        ds=X[ix]-X[:,None]
        den=np.sum(ds*ds,axis=2)
        val=2*r*sign*np.einsum('pid,pd->pi',ds,N)/np.maximum(den,1.e-22);val[ix==rr[:,None]]=-np.inf
        ii=np.argmax(val,axis=1);v=val[rr,ii]
        j=np.argsort(v)[-number:]
        ans.extend(zip(j,ix[j,ii[j]],np.full(len(j),sign),v[j]))
    return ans


class World:
    def __init__(self,p,world_member='same-label-full-physical-two-jets-in-the-positive-harmonic-atlas-of-the-torus.npz',
                 metric_member='common-density-in-the-positive-actual-torus-harmonic-atlas.npz'):
        a=np.load(p/world_member)
        f=np.load(p/metric_member)
        self.base=a['jets'];self.z=a['site'];self.t=a['times'];self.N=int(np.prod(a['grid_shape']))
        self.mark_count=int(a['material_mark_count']) if 'material_mark_count' in a else len(self.z)-self.N
        self.focal_limit=.9990;self.ball_limit=.9992;self.invariant_band=2.e-6
        self.grid=tuple(a['grid_shape']);self.H=a['H'];self.A=float(a['area']);self.r=float(a['radius'])
        self.k=f['frequencies'];self.c=f['coefficients'];self.nc=len(self.c);self.motion=a['signed']
        self.beta=a['shift'];self.phase_shape=(7,9);self.n=63;self.knots=9
        self.b=np.array([v.toarray() for v in Basis(self.z,*self.phase_shape,2).b])
        z=self.t*(self.knots-1)
        self.cell=np.minimum(np.floor(z).astype(int),self.knots-2)
        f=z-self.cell;f=f*f*(3-2*f)
        self.tw=np.column_stack((1-f,f))
        self.q=np.linalg.inv(np.linalg.cholesky(np.linalg.inv(self.H)))
        self.phi=features(self.z,self.k)
        q=(np.indices((101,103)).reshape(2,-1).T+(.13,.37))/(101,103)
        self.gridphi=features(q,self.k)
        self.lap=(2*np.pi)**2*np.tile(np.einsum('ki,ij,kj->k',self.k,self.H,self.k),2)
        self.nw=self.knots*self.n*3;self.size=self.nw+self.nc+1
        self.zero=np.zeros((self.knots,self.n,3))

    def target(self,c):
        e=np.exp(self.gridphi@c);Z=e.mean()
        return self.A*np.exp(self.phi@c)/Z,(e@self.gridphi)/e.sum(),Z

    def curvature(self,c):
        w=np.exp(self.gridphi@c);Z=w.mean();qbar=(w@self.gridphi)/w.sum()
        p=self.gridphi@(self.lap*c);sc=self.r**2*Z/(2*self.A*w);K=sc*p
        J=sc[:,None]*(self.gridphi*self.lap-p[:,None]*(self.gridphi-qbar))
        return K,J

    def jets(self,i,P):
        j=self.cell[i];p=self.tw[i,0]*P[j]+self.tw[i,1]*P[j+1]
        return self.base[i]+np.einsum('spn,nd->psd',self.b,p,optimize=True)

    def append(self,i,local,extra,bound):
        local=np.asarray(local).reshape(-1,self.n*3);extra=np.asarray(extra);bound=np.asarray(bound).reshape(-1)
        A=csr_matrix(local);nz=A.tocoo();offset=len(self.rhs)
        for side,weight in enumerate(self.tw[i]):
            if weight==0:continue
            self.ri.append(nz.row+offset);self.ci.append(nz.col+(self.cell[i]+side)*self.n*3);self.vv.append(nz.data*weight)
        d=coo_matrix(extra);self.ri.append(d.row+offset);self.ci.append(d.col+self.nw);self.vv.append(d.data)
        self.rhs.extend(bound)

    def simple(self,a,b):
        A=coo_matrix(a);offset=len(self.rhs);self.ri.append(A.row+offset);self.ci.append(A.col+self.nw)
        self.vv.append(A.data);self.rhs.extend(b)

    def price(self,P,c,build=False,period=False):
        den,mean,_=self.target(c);highest=0.;fmax=0.;bmax=0.;events=[];Hs=[];worldmax=0.
        if build:self.ri=[];self.ci=[];self.vv=[];self.rhs=[]
        for i in range(len(self.t)):
            W=self.jets(i,P);T=W[:,1:3];G=T@T.transpose(0,2,1)
            Y=self.q@T;val,vec=np.linalg.eigh(Y@Y.transpose(0,2,1))
            cx=np.cross(T[:,0],T[:,1]);N=cx/np.linalg.norm(cx,axis=1)[:,None]
            h=W[:,[3,4,4,5]].reshape(-1,2,2,3);B=np.einsum('pabd,pd->pab',h,N)
            Q=np.linalg.inv(np.linalg.cholesky(G));ev,vv=np.linalg.eigh(Q@B@Q.transpose(0,2,1))
            fmax=max(fmax,float(np.max(abs(ev))*self.r))
            ps=pairs(W[:,0],N,self.r,10);bmax=max(bmax,max(q[-1] for q in ps))
            gerr=val/den[:,None]-1;highest=max(highest,float(np.max(abs(gerr))))
            worldmax=max(worldmax,float(np.max(np.linalg.norm(W[:,0]-self.base[i,:,0],axis=1))))
            if period or build:
                hf,o=invariants(W[:self.N],self.grid);Hs.append(hf)
            if not build:continue
            for col,sg in ((0,-1.),(1,1.)):
                e=sg*gerr[:,col];ix=np.argpartition(e,-18)[-18:]
                w=np.einsum('ij,pj->pi',self.q.T,vec[ix,:,col])
                tangent=np.einsum('pi,pid->pd',w,T[ix]);bdir=np.einsum('pi,ipn->pn',w,self.b[1:3,ix])
                local=(2*sg/den[ix])[:,None,None]*bdir[:,:,None]*tangent[:,None,:]
                ex=np.c_[-(sg*val[ix,col]/den[ix])[:,None]*(self.phi[ix]-mean),-np.ones(len(ix))]
                self.append(i,local,ex,-e[ix])
            invG=np.linalg.inv(G)
            for col,sg in ((0,-1.),(1,1.)):
                v=self.r*sg*ev[:,col];ix=np.argpartition(v,-10)[-10:]
                u=np.einsum('pji,pj->pi',Q[ix],vv[ix,:,col])
                hdir=np.einsum('pi,pj,pijd->pd',u,u,h[ix])
                tan=np.einsum('pi,pid->pd',u,T[ix])
                a=np.einsum('pij,pjd,pd->pi',invG[ix],T[ix],hdir)
                ng=np.einsum('pi,ipn->pn',a,self.b[1:3,ix])
                first=np.einsum('pi,ipn->pn',u,self.b[1:3,ix])
                xx=np.einsum('pi,ipn->pn',np.c_[u[:,0]**2,2*u.prod(axis=1),u[:,1]**2],self.b[3:,ix])
                local=self.r*sg*((xx-ng)[:,:,None]*N[ix,None,:]-
                        (2*ev[ix,col])[:,None,None]*first[:,:,None]*tan[:,None,:])
                self.append(i,local,np.zeros((len(ix),self.nc+1)),self.focal_limit-v[ix])
            for x,y,sg,v in ps:
                d=W[y,0]-W[x,0];ds=d@d
                a=invG[x]@(T[x]@d);r=self.r
                local=(self.b[0,y]-self.b[0,x])[:,None]*(2*(r*sg*N[x]-v*d)/ds)
                local-=(a@self.b[1:3,x])[:,None]*(2*r*sg*N[x]/ds)
                self.append(i,local[None],np.zeros((1,self.nc+1)),[self.ball_limit-v])
            if build:
                # These are actual envelope derivatives of both periods and area in the measured canonical chart.
                GG=o.inverse.reshape(-1,2,2);dd=o.D.reshape(-1,2,2);rho=o.density.ravel()
                for j in range(3):
                    if j==2:M=.5*rho[:,None,None]*GG/rho.mean()
                    else:
                        a=dd[:,:,0];bb=dd[:,:,j]
                        ga=np.einsum('pij,pj->pi',GG,a);gb=np.einsum('pij,pj->pi',GG,bb)
                        M=rho[:,None,None]*(.5*np.sum(a*gb,axis=1)[:,None,None]*GG-
                             .5*(ga[:,:,None]*gb[:,None,:]+gb[:,:,None]*ga[:,None,:]))
                    cov=2*(M@T[:self.N])
                    local=np.einsum('pjd,jpk->kd',cov,self.b[1:3,:self.N])/self.N
                    err=hf[j]-self.startperiod[i,j]
                    self.append(i,np.stack((local,-local)),np.zeros((2,self.nc+1)),[self.invariant_band-err,self.invariant_band+err])
        return np.array([highest,fmax,bmax,worldmax]),np.array(Hs)

    def solve(self,out):
        P=self.zero.copy();c=self.c.copy();baseline,self.startperiod=self.price(P,c,period=True)
        hist=[];trust=.014
        for it in range(8):
            old,_=self.price(P,c,build=True);K,J=self.curvature(c)
            ix=np.argsort(-abs(K))[:240]
            self.simple(np.c_[np.sign(K[ix,None])*J[ix],np.zeros(len(ix))],max(float(np.max(abs(K)))+1e-5,.98)-abs(K[ix]))
            rows=coo_matrix((np.concatenate(self.vv),(np.concatenate(self.ri),np.concatenate(self.ci))),shape=(len(self.rhs),self.size)).tocsr()
            bounds=[(0.,0.)]*(self.n*3)+[(-trust,trust)]*((self.knots-1)*self.n*3)
            bounds+=[(-trust*.15/(1+np.linalg.norm(k)),trust*.15/(1+np.linalg.norm(k))) for k in np.tile(self.k,(2,1))]+[(0,1.2)]
            # Leave every world point supporting either signed motion fixed at t=1.
            aeq=np.zeros((3*self.mark_count,self.size))
            for j in range(3):
                aeq[j::3,(self.knots-1)*self.n*3+j:self.nw:3]=self.b[0,self.N:self.N+self.mark_count]
            lp=linprog(np.r_[np.zeros(self.size-1),1.],A_ub=rows,b_ub=self.rhs,A_eq=csr_matrix(aeq),b_eq=np.zeros(len(aeq)),bounds=bounds,
                       method='highs',options=dict(time_limit=155.,primal_feasibility_tolerance=8e-8))
            if not lp.success:
                hist.append(dict(it=it,accepted=False,solver_message=lp.message));break
            d=lp.x[:-1];dP=d[:self.nw].reshape(P.shape);dc=d[self.nw:]
            best=None
            for h in (1.,.5,.25,.125,.0625):
                pp=P+h*dP;cc=c+h*dc
                geom,Hs=self.price(pp,cc,period=True)
                high=float(np.max(abs(self.curvature(cc)[0])));herr=float(np.max(abs(Hs-self.startperiod)))
                if max(geom[1:3])>=.99996 or geom[0]>=old[0]-2e-6 or high>max(.99965,np.max(abs(K))+5e-5) or herr>3e-4:continue
                if best is None or geom[0]<best[0]:best=(geom[0],h,pp,cc,geom,high,herr)
            if best is None:
                hist.append(dict(it=it,accepted=False,linear=float(lp.x[-1])));trust*=.44
                if trust<.00012:break
                continue
            _,h,P,c,geom,high,herr=best
            markerr=np.max(abs(self.jets(-1,P)[self.N:self.N+self.mark_count,0]-self.base[-1,self.N:,0]))
            entry=dict(it=it,accepted=True,step=h,tensor=float(geom[0]),focal=float(geom[1]),ball=float(geom[2]),
                maximum_physical_displacement=float(geom[3]),curvature=high,hodge_and_log_area_drift=herr,
                actual_mark_position_error=float(markerr),linear=float(lp.x[-1]),rows=rows.shape)
            hist.append(entry);print('actual canonical world torus three-Gram step',entry,flush=True)
            np.savez_compressed(out/'actual-all-world-harmonic-atlas-spline-steps-with-the-same-two-physical-motions.npz',
                world=P,c=c,k=self.k,knot_time=np.linspace(0.,1.,self.knots),shift=self.beta,H=self.H,area=self.A,
                terminal_motion=self.motion,shape=self.phase_shape)
        return dict(baseline=baseline.tolist(),final=self.price(P,c)[0].tolist(),actual_material_witness=self.motion.tolist(),events=hist)


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    w=World(p);ans=w.solve(out)
    report(out,'whole-canonical-harmonic-chart-with-independent-world-controls-and-the-full-common-tensor.json',ans)
    print('whole positive material atlas and actual world deformation final',ans,flush=True)


if __name__=='__main__':main()
