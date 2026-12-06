"""Finite Cartesian deformations of the actual saved fields driven by both boundary energy orders."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from scipy.spatial import cKDTree
from stable import recover,LAYOUTS
from sew import basis,PH,RR
from ribbon import forms,spin,jj
from energies import Space,branch,analytic_test

def audit(y,G0,rim,tables):
    G,n,area,k,v=forms(y);b=np.linalg.inv(np.linalg.cholesky(G0));val,vec=np.linalg.eigh(b@G@b.swapaxes(1,2))
    rays=b.swapaxes(1,2)@vec
    p=np.r_[y[:,0],rim[0]];N=np.r_[n,rim[1]];tree=cKDTree(p);gaps=[]
    for sign in (-1.,1.):
        d,idx=tree.query(p+sign*RR*N)
        i=int(np.argmin(d));gaps.append([float(d[i]-RR),i,int(idx[i])])
    pairs=((1,0,1),(-1,0,1),(0,1,1),(0,-1,1),(1,-1,2),(-1,1,2))
    lower=[float(jj.near_static(y[:,0]+a*RR*n,tables[b]).min()-f*RR) for a,b,f in pairs]
    obs=dict(metric=float(abs(val-1).max()),k=float(abs(k).max()),area=float(area.min()),gaps=gaps,lower=lower)
    return obs,(G,n,k,v,val,rays)

class Site:
    def __init__(self,pack,model,order,idx,reference):
        self.idx=idx
        self.x=pack['x'];self.u=pack['u']
        fields=pack['actual'];self.y0=fields[0];self.y=fields[idx]
        xx,uu=np.meshgrid(self.x,self.u,indexing='ij')
        self.B=basis(xx,uu,model);self.shape=self.B.shape[-1],3
        self.space=Space(model,self.x,self.u,order)
        with np.load(reference) as certified:
            if not np.array_equal(self.x,certified['x']) or not np.array_equal(self.u,certified['u']):
                raise ArithmeticError('a different material grid was supplied')
            if not np.array_equal(self.y0,certified['actual_six']):
                # A preceding physical fit may move the actual reference. Re-read only in this case.
                self.initial=self.space.solve(self.y0)
            else:self.initial=dict(U=certified['upper'],L=certified['lower'])
        self.cache_key=None;self.cached=None
        P=self.y0[:,1:3];self.G0=P@P.swapaxes(1,2)
        h,n=jj.hard(model.c,30,181);self.rim=(spin(h,PH[idx]),spin(n,PH[idx]))
        self.tabs=jj.meridians(model.c,119)
    def run(self,c,energy=True):
        key=c.tobytes()
        if energy and key==self.cache_key:return self.cached
        y=self.y+np.einsum('ins,sj->nij',self.B,c);row,geometry=audit(y,self.G0,self.rim,self.tabs)
        if not energy:return y,row,geometry,None
        current=self.space.solve(y);base=self.initial
        # Each eigenvector refers to the entire boundary trace, with both angular phases and both ends.
        fwd,v=branch(current['L'],base['U']);rev,w=branch(base['L'],current['U'])
        row.update(forward=fwd,reverse=rev,dual_slack=float(current['ordering']))
        self.cache_key=key;self.cached=(y,row,geometry,(current,v,w))
        return self.cached
    def direction(self,c,trust):
        y,o,(g,N,k,vr,lam,rays),(data,v,w)=self.run(c);A=[];r=[]
        err=max(o['metric'],1e-8);e=max(o['forward']-1,o['reverse']-1,.002)
        def add(J,b,ep=0.):
            J=J.reshape(-1,c.size);A.append(np.column_stack([J,np.broadcast_to(ep,len(J))]));r.extend(np.broadcast_to(b,len(J)).tolist())
        ids=np.argsort(abs(lam-1).ravel())[-360:]
        ids=np.unique(np.r_[ids,np.arange(0,lam.size,max(1,lam.size//1550))])
        i,j=np.unravel_index(ids,lam.shape);a,b=rays[i,:,j].T
        V=a[:,None]*y[i,1]+b[:,None]*y[i,2]
        D=a[:,None]*self.B[1,i]+b[:,None]*self.B[2,i]
        J=2*D[:,:,None]*V[:,None,:]
        for sg in (-1.,1.):add(sg*J/err,-sg*(lam[i,j]-1)/err,-1.)
        rmax=max(1/RR,o['k'])
        tight=np.flatnonzero(abs(k.ravel())>1.85)
        if len(tight):
            ids=np.unique(np.r_[tight[np.argsort(abs(k).ravel()[tight])[-450:]],tight[::max(1,len(tight)//480)]])
            i,j=np.unravel_index(ids,k.shape);a,b=vr[i,:,j].T
            V=a[:,None]*y[i,1]+b[:,None]*y[i,2]
            Q=a[:,None]**2*y[i,3]+2*(a*b)[:,None]*y[i,4]+b[:,None]**2*y[i,5]
            conn=np.linalg.solve(g[i],y[i,1:3]@Q[:,:,None])[:,:,0]
            D=a[:,None]*self.B[1,i]+b[:,None]*self.B[2,i]
            H=a[:,None]**2*self.B[3,i]+2*(a*b)[:,None]*self.B[4,i]+b[:,None]**2*self.B[5,i]
            H-=conn[:,0,None]*self.B[1,i]+conn[:,1,None]*self.B[2,i]
            J=H[:,:,None]*N[i,None,:]-2*k[i,j,None,None]*D[:,:,None]*V[:,None,:]
            for sg in (-1.,1.):add(sg*J,rmax-sg*k[i,j]+1e-9)
        forward=self.space.stress(data,v,'stream',self.B)
        reverse=-o['reverse']*self.space.stress(data,w,'h',self.B)
        add(forward/e,(1-o['forward'])/e,-1.);add(reverse/e,(1-o['reverse'])/e,-1.)
        z=np.zeros(c.size+1);z[-1]=1.
        res=linprog(z,A_ub=csr_matrix(np.vstack(A)),b_ub=r,bounds=[(-trust,trust)]*c.size+[(0.,None)],method='highs',
                    options={'time_limit':110,'primal_feasibility_tolerance':1e-8,'dual_feasibility_tolerance':1e-8})
        return (res.x[:-1].reshape(c.shape) if res.success else None),dict(status=int(res.status),rows=len(r),
          prediction=float(res.fun) if res.success else None,first_stress_norms=[float(np.linalg.norm(forward)),float(np.linalg.norm(reverse))])
    def finite_check(self):
        rng=np.random.default_rng(32+self.idx)
        c=np.zeros(self.shape);d=rng.normal(size=c.shape);d/=np.linalg.norm(d)
        y,o,_,(data,v,w)=self.run(c);h=8e-6
        jj=np.einsum('ins,sj->nij',self.B,d)
        plus=self.space.solve(y+h*jj);minus=self.space.solve(y-h*jj)
        fd1=float(v@(plus['L']-minus['L'])@v/(2*h))
        fd2=-float(o['reverse']*w@(plus['U']-minus['U'])@w/(2*h))
        d1=float(np.sum(self.space.stress(data,v,'stream',self.B)*d))
        d2=float(-o['reverse']*np.sum(self.space.stress(data,w,'h',self.B)*d))
        if max(abs(fd1-d1),abs(fd2-d2))>2e-5*(1+max(abs(d1),abs(d2))):raise ArithmeticError(('true energy derivatives',fd1,d1,fd2,d2))
        return [fd1,d1,fd2,d2]

def main(cfg,src,out,idx):
    out.mkdir(exist_ok=True,parents=True);model=recover(cfg)
    print('FLAT_CYLINDER_DUAL',analytic_test(),flush=True)
    sites=[]
    for name,q,*_ in LAYOUTS:
        f=next(src.rglob(name+'-assembled-five.npz'))
        reference=next(src.rglob(name+'-true-lobe-harmonic-material-fields.npz'))
        with np.load(f) as pack:sites.append(Site(pack,model,q,idx,reference))
    c=np.zeros(sites[0].shape);fd=sites[0].finite_check();print('TRUE_SPATIAL_ENERGY_FD',idx,fd,flush=True)
    def read(c):return [s.run(c)[1] for s in sites]
    first=read(c);rows=first;hist=[]
    def scalar(rows,key):return max(float(v[key]) for v in rows)
    def gaps(rows):return min(min(z[0] for z in o['gaps']) for o in rows),min(min(o['lower']) for o in rows)
    def write():
        for s,(name,*_) in zip(sites,LAYOUTS):
            y,o,_,(data,v,w)=s.run(c)
            np.savez_compressed(out/(name+f'-actual-registered-shape-{idx}.npz'),x=s.x,u=s.u,actual=y,coef=c,
                 initial_upper=s.initial['U'],initial_lower=s.initial['L'],upper=data['U'],lower=data['L'],forward_trace=v,reverse_trace=w,
                 primal=data['coefficients'],stream=data['stream_coefficients'])
        (out/f'physical-period-stress-{idx}.json').write_text(json.dumps(dict(first=first,final=rows,history=hist,derivative=fd),allow_nan=False))
    write()
    print('BOTH_ACTUAL_BOUNDARY_SPECTRA',idx,json.dumps(first),flush=True)
    for it in range(2):
        d,status=sites[0].direction(c,.022/(1+.2*it))
        if d is None:hist.append(status);break
        oldg=scalar(rows,'metric');oldk=max(1/RR,scalar(rows,'k'));oldE=max(scalar(rows,'forward'),scalar(rows,'reverse'))
        oldgap,oldlower=gaps(rows);best=None
        for step in [1.,.5,.25,.125,.03125,.0078125,.001953125,.00048828125]:
            cnew=c+step*d
            bare=[s.run(cnew,False)[1] for s in sites]
            ng=scalar(bare,'metric');nk=scalar(bare,'k');bg,bl=gaps(bare)
            if ng>=oldg-1e-8 or nk>oldk+2e-8 or bg<min(-2e-8,oldgap)-2e-8 or bl<min(-2e-8,oldlower)-2e-8:continue
            trial=read(cnew);ne=max(scalar(trial,'forward'),scalar(trial,'reverse'))
            if ne>max(1.,oldE)+2e-8:continue
            score=ng/oldg+ne/max(1.,oldE)
            if best is None or score<best[0]:best=score,step,trial
        if best is None:hist.append(dict(rejected=True,**status));break
        _,step,rows=best;c+=step*d;hist.append(dict(step=step,**status))
        print('ACCEPTED_TRUE_DN_SHAPE',idx,it,step,max(scalar(rows,'forward'),scalar(rows,'reverse')),scalar(rows,'metric'),flush=True)
        write()
    write()
if __name__=='__main__':main(*map(Path,sys.argv[1:4]),int(sys.argv[4]))
