"""Refine one literally closed K20 cap directly in its fixed radial metric using actual Cartesian variations."""
from pathlib import Path
import hashlib,json,sys,time
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
from scipy.interpolate import BSpline
import r940_refine_the_frozen_compact_Darboux_cap_in_an_integrated_basis_with_three_exact_vanishing_waist_derivatives as frozen

def scalar(x):return float(x)
def dot(a,b):return np.sum(a*b,axis=-1)

class Bank:
    def __init__(self,knots,modes):
        self.edges=np.array(knots);self.modes=modes
        k=5;t=np.r_[np.repeat(self.edges[0],k),self.edges,np.repeat(self.edges[-1],k)]
        eye=np.eye(len(t)-k-1)[:,3:-3]
        self.sp=BSpline(t,eye,k,extrapolate=False)
        self.n=eye.shape[1];self.nf=3*modes+2
    def radial(self,y):
        # Removing three boundary coefficients in a clamped quintic gives zero value and both jets.
        return tuple(np.nan_to_num(self.sp(y,nu=i)) for i in (0,1))
    def angular(self,theta):
        t=theta[:,None];m=np.arange(self.modes+1)[None,:]*2
        c=np.cos(t*m);s=np.sin(t*m);er=np.c_[np.cos(theta),np.sin(theta),0*theta];et=np.c_[-np.sin(theta),np.cos(theta),0*theta];ez=np.zeros_like(er);ez[:,2]=1
        mul=lambda f,x:f[:,:,None]*x[:,None,:]
        D=np.concatenate((mul(c,er),mul(s[:,1:],et),mul(c,ez)),axis=1)
        Dt=np.concatenate((mul(-m*s,er)+mul(c,et),mul((m*c)[:,1:],et)-mul(s[:,1:],er),mul(-m*s,ez)),axis=1)
        return D,Dt
    def add(self,grid,coef):
        B,By=self.radial(grid.y);A,At=self.angular(grid.theta);coords=B@coef;rad=By@coef
        return tuple(np.einsum("if,tfj->itj",v,a,optimize=True) for v,a in ((coords,A),(rad,A),(coords,At)))
class Grid:
    def __init__(self,vals,world):
        self.y=vals['y'];self.theta=vals['theta'];self.x=vals['xyz'].copy();self.dy=vals['derivative_y'].copy();self.dt=vals['derivative_theta'].copy()
        y=self.y;self.r=np.sqrt((1-y)*(1+y)*(1+y*y));self.a=np.hypot(2*y**3/np.maximum(self.r,1e-50),2*world.mass(y))
    def changed(self,bank,coef):
        import copy
        g=copy.copy(self);p,dy,dt=bank.add(self,coef);g.x=self.x+p;g.dy=self.dy+dy;g.dt=self.dt+dt;return g
    def gram(self):
        P=self.dy[:-1]/self.a[:-1,None,None];Q=self.dt[:-1]/self.r[:-1,None,None]
        G=np.stack((dot(P,P)-1,dot(P,Q),dot(Q,Q)-1),axis=-1)
        spec=abs((G[...,0]+G[...,2])/2)+np.hypot((G[...,0]-G[...,2])/2,G[...,1]);return P,Q,G,spec
    def price(self):
        P,Q,G,spec=self.gram();j=np.unravel_index(np.argmax(spec),spec.shape)
        return dict(peak=scalar(spec[j]),rms=scalar(np.sqrt(np.mean(G*G))),components=abs(G).max(axis=(0,1)).tolist(),
             at=[scalar(self.y[j[0]]),scalar(self.theta[j[1]])],outside=scalar(spec[(self.y[:-1]<=.02)|(self.y[:-1]>=.999)].max()),
             conditional_chord=scalar(np.max(abs(abs(self.x[:,0,2])-abs(self.x[:,len(self.theta)//4,2])))))
def normal(grid,bank):
    B,D=bank.radial(grid.y);wave,dt=bank.angular(grid.theta);P,Q,G,spec=grid.gram();n,nf=bank.n,bank.nf
    blocks=np.zeros((n,6,nf,nf));rhs=np.zeros((n,nf));peak=spec.max()
    for i,(pp,qq) in enumerate(zip(P,Q)):
        active=np.flatnonzero((B[i]!=0)|(D[i]!=0))
        if not len(active):continue
        def product(vec,W):return np.einsum("td,tfd->tf",vec,W,optimize=True)
        pA=product(pp,wave)/grid.a[i];qA=product(qq,wave)/grid.a[i];pB=product(pp,dt)/grid.r[i];qB=product(qq,dt)/grid.r[i]
        zero=np.zeros_like(qA)
        U=np.stack((zero,np.sqrt(2)*pB,2*qB),axis=1);V=np.stack((2*pA,np.sqrt(2)*qA,zero),axis=1)
        measure=np.sqrt(.2+np.minimum(4.,spec[i]/max(.15*peak,1e-30)))[:,None,None]
        U=(measure*U).reshape(-1,nf);V=(measure*V).reshape(-1,nf)
        target=(-(measure[:,:,0]*G[i]*[1,np.sqrt(2),1])).ravel()
        h=U.T@U;j=U.T@V;k=V.T@V;b=U.T@target;d=V.T@target
        for a in active:
            aa,da=B[i,a],D[i,a];rhs[a]+=aa*b+da*d
            for e in active[active>=a]:
                bb,db=B[i,e],D[i,e];blocks[a,e-a]+=aa*bb*h+aa*db*j+da*bb*j.T+da*db*k
    blocks2=[[None for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(i,min(n,i+6)):
            part=sparse.csc_matrix(blocks[i,j-i]);blocks2[i][j]=part
            if i!=j:blocks2[j][i]=part.T
    A=sparse.bmat(blocks2,format="csc")
    sc=1/np.sqrt(np.maximum(A.diagonal(),1e-19));S=sparse.diags(sc);return (S@A@S).tocsc(),sc*rhs.ravel(),sc

def main():
    prefix,out=map(Path,sys.argv[1:3]);out.mkdir(exist_ok=True)
    def read(name):
        f,=[s for s in prefix.rglob(name)]
        with np.load(f) as z:return {a:z[a] for a in z.files}
    z=read("fixed-integral-K20.npz");p=frozen.original.Profile();state=np.r_[z['integral_parameters'].ravel(),z['beta']];world=frozen.IntegratedPosition(p,state,20,288);closed=frozen.HalfTurn(p,state,20,288,position=world)
    grids=[Grid(read("integral-fixed-closed-world-K20-"+str(n)+".npz"),world) for n in [320,488]]
    y=np.r_[0.,.5*(1-np.cos(np.pi*(np.arange(624)+.372)/624)),1.]
    _,v=closed.evaluate(y,384,8);grids.append(Grid(v,world))
    initial=[g.price() for g in grids];records=[];saved={};begin=time.perf_counter()
    edges=np.array([.02,.075,.13,.19,.25,.31,.37,.43,.49,.55,.61,.67,.72,.76,.79,.815,.84,.86,.879,.892,.903,.914,.925,.937,.947,.957,.967,.978,.989,.999])
    for stage,(m,ref,work) in enumerate(((27,1,0),(38,2,1),(46,2,2))):
        e=np.unique(np.r_[edges,(edges[1:]+edges[:-1])*.5]) if ref==2 else edges
        bank=Bank(e,m);A,rhs,sc=normal(grids[work],bank);before=[g.price() for g in grids];tests=[];best=None
        for damping in (1e-7,1e-10,3e-13,1e-15):
            try:
                c=(sc*splu(A+damping*sparse.eye(A.shape[0],format='csc'),permc_spec="MMD_AT_PLUS_A").solve(rhs)).reshape(bank.n,bank.nf)
            except RuntimeError as err:
                tests.append(dict(damping=damping,failed=str(err)));continue
            after=[g.changed(bank,c) for g in grids];values=[g.price() for g in after];maxpeak=max(x['peak'] for x in values)
            tests.append(dict(damping=damping,max_coeff=scalar(abs(c).max()),prices=values))
            if maxpeak<max(x['peak'] for x in before)*.997 and (best is None or maxpeak<best[0]):best=(maxpeak,c,after,damping)
        rec=dict(stage=stage,modes=m,knots=e.tolist(),before=before,trials=tests,accepted=best is not None)
        if best:
            _,coef,grids,dam=best;saved['edges'+str(stage)]=e;saved['coeff'+str(stage)]=coef;saved['modes'+str(stage)]=m;rec['damping']=dam
        records.append(rec);np.savez_compressed(out/'actual-fixed-metric-Cartesian-corrections.npz',**saved)
        info=dict(parent=48413763097,beta=scalar(z['beta']),initial=initial,stages=records,final=[g.price() for g in grids],elapsed=time.perf_counter()-begin)
        (out/'actual-fixed-metric-Cartesian-corrections.json').write_text(json.dumps(info,separators=(',',':'),allow_nan=False))
        print("TRUE CARTESIAN FROZEN METRIC STEP",json.dumps(dict(stage=stage,accepted=rec['accepted'],before=before,final=info['final'],trials=[(x['damping'],x.get('max_coeff'),max([z['peak'] for z in x.get('prices',[])] or [0])) for x in tests]),separators=(',',':')),flush=True)
    # The map and all damping choices are frozen before the last interlaced material grid is generated.
    y=np.r_[0.,.5*(1-np.cos(np.pi*(np.arange(903)+.821)/903)),1.]
    _,v=closed.evaluate(y,532,8);g=Grid(v,world);held_before=g.price()
    for stage in range(len(records)):
        if records[stage]["accepted"]:
            bank=Bank(saved["edges"+str(stage)],int(saved["modes"+str(stage)]));g=g.changed(bank,saved["coeff"+str(stage)])
    info["unseen_905_by_532"]={"before":held_before,"after":g.price()};info["elapsed"]=time.perf_counter()-begin
    (out/'actual-fixed-metric-Cartesian-corrections.json').write_text(json.dumps(info,separators=(',',':'),allow_nan=False))
    np.savez_compressed(out/'independent-closed-world-and-its-actual-two-tangents.npz',y=y,theta=g.theta,xyz=g.x,derivative_y=g.dy,derivative_theta=g.dt)
    print("UNSEEN RECONSTRUCTED CARTESIAN FROZEN METRIC",json.dumps(info["unseen_905_by_532"],separators=(',',':')),flush=True)
if __name__=="__main__":main()
