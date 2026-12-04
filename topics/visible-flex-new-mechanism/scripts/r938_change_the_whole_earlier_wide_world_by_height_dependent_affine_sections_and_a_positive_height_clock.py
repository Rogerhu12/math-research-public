"""Change the entire horizontal section by an invertible affine map at each height and by a monotone height clock."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.spatial.distance import cdist
import r938_differentiate_the_actual_reflected_wide_diameter_inside_the_curvature_and_both_rolling_ball_budgets as diam
import r938_restore_the_earlier_wide_donor_collars_on_true_common_height_and_azimuth_rays as collar

class Deformation:
    def __init__(self,z0,z1,knots):
        self.z0=z0;self.z1=z1;self.knots=np.r_[np.zeros(6),knots,np.ones(6)];self.nb=len(self.knots)-6
        self.b=BSpline(self.knots,np.eye(self.nb)[:,3:-3],5);self.n=7*(self.nb-6)
    def columns(self,F):
        W=F.reshape(6,-1,3);Z=W[:,:,2];x=(Z[0]-self.z0)/(self.z1-self.z0);inside=(x>=0)&(x<=1)
        zz=np.clip(x,0,1);K=[self.b(zz,d)*inside[:,None]/(self.z1-self.z0)**d for d in range(3)]
        one=np.zeros_like(Z);one[0]=1;zero=np.zeros_like(Z)
        columns=[]
        for i in range(self.nb-6):
            B=[K[0][:,i],K[1][:,i]*Z[1],K[1][:,i]*Z[2]]
            for j,k,m in ((1,1,3),(1,2,4),(2,2,5)):B.append(K[1][:,i]*Z[m]+K[2][:,i]*Z[j]*Z[k])
            B=np.array(B);p=collar.product(B,W[:,:,0]);q=collar.product(B,W[:,:,1])
            for trip in ((B,zero,zero),(zero,B,zero),(p,zero,zero),(zero,q,zero),
                         (q,p,zero),(-q,p,zero),(zero,zero,B)):
                columns.append(np.stack(trip,axis=-1))
        return np.array(columns)
    def constraints(self):
        n=self.n;row=[];rhs=[];E=np.eye(n).reshape(n//7,7,n)
        for b in E:
            for j in (2,3):
                for sg in (-1,1):row.append(-b[j]+sg*b[4]);rhs.append(.68)
        v=np.pad(E[:,6],((3,3),(0,0)));D=5*np.diff(v,axis=0)/((self.z1-self.z0)*(self.knots[6:-1]-self.knots[1:-6]))[:,None]
        row.extend(-D);rhs.extend([.69]*len(D));row.extend(D);rhs.extend([1.35]*len(D))
        return np.array(row),np.array(rhs)
    def check(self,c):
        C=np.pad(c.reshape(-1,7),((3,3),(0,0)));A=1+np.minimum(C[:,2],C[:,3])-abs(C[:,4])
        v=1+5*np.diff(C[:,6])/((self.z1-self.z0)*(self.knots[6:-1]-self.knots[1:-6]))
        return dict(horizontal_lower=float(A.min()),vertical_speed_lower=float(v.min()),vertical_speed_upper=float(v.max()),
                    center_control=float(np.linalg.norm(C[:,:2],axis=1).max()))

def routes(F,cols,ix,ringN,r,sectors):
    rings=F[0,:ix[-1,-1]+1][ix];cost=np.zeros(ringN);hist=[]
    for a,b in zip(rings,rings[1:]):
        D=cdist(a,b)/(2*r);v=np.where(D<1,2*r*np.arcsin(np.minimum(D,1)),np.inf)+cost[:,None]
        j=v.argmin(axis=0);cost=v[j,np.arange(ringN)];hist.append(j)
    out=[]
    for last in np.array_split(np.arange(ringN),sectors):
        j=int(last[np.argmin(cost[last])]);L=cost[j]
        if not np.isfinite(L):continue
        path=[j]
        for prev in hist[::-1]:path.append(int(prev[path[-1]]))
        ids=ix[np.arange(len(ix)),path[::-1]];pts=F[0,ids];grad=None
        if cols is not None:
            d=np.diff(pts,axis=0);length=np.linalg.norm(d,axis=1);good=length>1e-13
            weights=d[good]/(length[good]*np.sqrt(1-(length[good]/(2*r))**2))[:,None]
            grad=np.einsum('kpi,pi->k',np.diff(cols[:,0,ids],axis=1)[:,good],weights)
        out.append((float(L),grad,pts))
    return sorted(out,key=lambda x:x[0])

class Problem:
    def __init__(self,W,collars,y,u,law,L,H,body,fixed,opt):
        self.shape=W.shape;self.L=L;self.r=H/5;self.n=body.n;self.body=body;self.o=opt;self.fixed=fixed
        self.F=np.concatenate([A.reshape(6,-1,3) for A in [W,*collars]],axis=1)
        self.J=body.columns(self.F);self.nmat=W.shape[1]*W.shape[2]
        self.P=np.repeat(law(y),len(u));iy=np.unique(np.round(np.linspace(0,len(y)-1,opt['layers'])).astype(int))
        self.ix=iy[:,None]*len(u)+np.arange(len(u));self.nu=len(u)
    def evaluate(self,c,w,diff=False):
        F=self.F+np.tensordot(c,self.J,axes=1)
        J=self.J if diff else None;n=self.n;cap=self.o['active'];B=diam.Budget(F,J,self.fixed,0)
        r=B.r;dr=B.dr if diff else None
        if diff:k,dk,_=diam.fit.W.curvature_rows(F,J)
        else:k=B.k
        report,ball=B.balls(r,dr,cap)
        top=float(abs(k).max());p=self.P
        D=np.stack((F[1,:self.nmat],F[2,:self.nmat]/p[:,None]),axis=-1)
        gram=D.transpose(0,2,1)@D;mu,V=np.linalg.eigh(gram)
        if mu.min()<=1e-11:raise ArithmeticError('The spatial trial is singular on its original material')
        route=routes(F,J,self.ix,self.nu,self.r,self.o['sectors'])
        if not route:raise ArithmeticError('No tested path joins the marked boundary rows')
        loss=np.array([max(0.,r*top-1),max(0.,*(v['penetration']/r for v in report)),
            max(0.,1-route[0][0]/self.L),max(0.,r*self.o['hard_bend']-1),max(abs(.5*np.log(mu)).ravel())])
        result=dict(absolute_curvature=top,finite_diameter=B.D,radius=r,balls=report,short_chain=route[0][0],chain_points=route[0][2].tolist(),
                    sector_lengths=[t[0] for t in route],metric_error=float(abs(mu-1).max()),metric_spectral_bound=[float(mu.min()),float(mu.max())],
                    losses=loss.tolist(),score=float(loss@w))
        if not diff:return result
        groups=[[] for _ in range(5)]
        for j in range(2):
            ids=np.argsort(abs(k[:,j]))[-cap:]
            for i in ids:groups[0].append((r*abs(k[i,j])-1,np.sign(k[i,j])*r*dk[:,j,i]+abs(k[i,j])*dr))
        groups[1].extend(ball)
        for length,grad,_ in route:groups[2].append((1-length/self.L,-grad/self.L))
        groups[3].append((r*self.o['hard_bend']-1,self.o['hard_bend']*dr))
        if B.D<2.01*5*self.r:
            # Stable hard pole pairs can otherwise hide the first rising free diameter on a different pair.
            far=np.linalg.norm(F[0],axis=1);j=np.argsort(far)[-cap:]
            for i in j:groups[3].append(((far[i]/5)*self.o['hard_bend']-1,
                (self.o['hard_bend']/5)*(J[:,0,i]@(F[0,i]/far[i]))))
        for j in (0,1):
            sig=.5*np.log(mu[:,j]);ix=np.argsort(abs(sig))[-cap:]
            for i in ix:
                v=V[i,:,j];tv=D[i]@v
                grad=((v[0]*J[:,1,i]+v[1]/p[i]*J[:,2,i])@tv)/mu[i,j]
                groups[4].append((abs(sig[i]),np.sign(sig[i])*grad))
        return result,groups,F

def solve(problem,options):
    n=problem.n;c=np.zeros(n);G,g=problem.body.constraints();trace=[]
    limits=np.tile(np.array([.75,.75,.65,.65,.58,.95,.20]),n//7)
    for desc in options['schedules']:
        w=np.array(desc['weights']);at,groups,F=problem.evaluate(c,w,True);AA=[];bb=[]
        for j,rows in enumerate(groups):
            for val,grad in rows:
                a=np.zeros(n+5);a[:n]=grad;a[n+j]=-1;AA.append(a);bb.append(-val)
        trust=diam.trust_rows(F,problem.J,desc['trust'],options['trust_sites'])
        A=np.vstack((AA,np.pad(G,((0,0),(0,5))),np.pad(trust,((0,0),(0,5))),np.pad(-trust,((0,0),(0,5)))))
        b=np.r_[bb,g-G@c,np.ones(2*len(trust))];step=desc['coef']
        lp=linprog(np.r_[np.zeros(n),w],A_ub=A,b_ub=b,bounds=list(zip(np.maximum(-step,-limits-c),np.minimum(step,limits-c)))+[(0,None)]*5,method='highs')
        if not lp.success:trace.append(dict(error=lp.message));continue
        d=lp.x[:n];jet,fac=diam.fit.trust(F,np.tensordot(d,problem.J,axes=1),desc['trust']);d*=fac
        trials=[]
        for amp in options['amplitudes']:
            y=c+amp*d;rec=problem.evaluate(y,w);trials.append((rec['score'],amp,y,rec))
        best=min(trials,key=lambda t:t[0]);yes=best[0]<at['score']-1e-9
        if yes:c=best[2]
        trace.append(dict(weights=w.tolist(),trust=jet,scale=fac,objective=float(lp.fun),accepted=bool(yes),amp=best[1],guard=problem.body.check(c),
                          before=at,trials=[x[3] for x in trials]))
    return c,trace
