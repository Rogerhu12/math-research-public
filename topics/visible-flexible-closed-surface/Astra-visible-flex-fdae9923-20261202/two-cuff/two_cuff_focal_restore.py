"""Target the necessary focal bound on a fixed metric with independently capped physical debts."""
import argparse
import resource
from collections import defaultdict
import numpy as np
from scipy.optimize import linprog
from two_cuff_enriched_shape import RichProblem,scan
from two_cuff_fixed_shape import meshes,digest

def run(a):
    inp=np.load(a.parent);x=inp['coeff'];keys=inp['keys'];j,m=keys[:,:2].max(0)
    p=RichProblem(a.source,a.target,(j+1,m));grids=meshes(True);caps=np.array([a.gram,a.halfspan,a.gauss]);geom=p.geom
    trust=a.trust/(1+keys[:,0]/5+keys[:,1]/5)
    for step in range(a.steps):
        old,obs,contact=scan(p,x,grids,a.keep)
        print('origin',step,digest(x),old.tolist(),'cap',caps.tolist(),'rssKiB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
        if old[3]<=a.goal:break
        groups=defaultdict(list)
        for k,v,y,u,w in contact:groups[y].append((k,v,u,w))
        rows=[];rhs=[];kind=[]
        for y,entries in groups.items():
            us=np.unique([q for _,_,u,w in entries for q in (u,w) if q>=0]);cart={}
            for block in np.array_split(us,(len(us)+a.price_block-1)//a.price_block):
                q=p.batch(x,np.array([y]),block,True)
                for i,u in enumerate(block):cart[u]=[row[i].copy() for row in q]
            for k,v,u,w in entries:
                g=cart[u][k]
                if k==1:g=(g-cart[w][k])/2
                rows.append(g*trust);kind.append(k)
                rhs.append((caps[k]-v) if k<3 else (old[3]-v if k==3 else a.sign_tol-v))
        A=np.array(rows);rhs=np.array(rhs);kind=np.array(kind)
        # Pick only active physical columns for this LP, reevaluating every column on the next step.
        ranks=[]
        for k,w in enumerate((.9,.75,.75,1.6,.15)):
            g=np.abs(A[kind==k]);s=g.max(0)/max(g.max(),1e-15)
            ranks.append(w*s)
        score=np.sum(ranks,axis=0);choose=np.argsort(-score)[:min(a.columns,len(x))]
        signed=(kind==3).astype(float)
        matrix=np.c_[A[:,choose],-signed]
        bounds=[(-1,1)]*len(choose)+[(None,0)]
        fit=linprog(np.r_[np.zeros(len(choose)),1.],A_ub=matrix,b_ub=rhs,bounds=bounds,method='highs',
                    options={'threads':1,'parallel':False})
        print('priced',len(rows),len(choose),'rssKiB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
              'predicted focal change',fit.fun if fit.success else fit.message,flush=True)
        if not fit.success:break
        dx=np.zeros_like(x);dx[choose]=trust[choose]*fit.x[:-1];found=False
        for a0 in 2.**(-np.arange(14)):
            trial=x+a0*dx;peak,ob,_=scan(p,trial,grids,0)
            if np.all(peak[:3]<=caps) and peak[3]<old[3] and all(s[2]<=t[2] for s,t in zip(ob,obs)):
                x=trial;found=True
                np.savez(a.output,keys=keys,coeff=x,length=geom[0],width=geom[1],b=geom[2])
                print('accepted',step+1,a0,peak.tolist(),'bad',[s[2] for s in ob],digest(x),flush=True);break
        if not found:print('no accepted finite step',peak.tolist(),flush=True);break

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--source',default='active456.npz');a.add_argument('--target',default='target_fixed.npz')
    a.add_argument('--parent',default='rich900.npz');a.add_argument('--output',default='focal900.npz')
    a.add_argument('--steps',type=int,default=6);a.add_argument('--keep',type=int,default=100);a.add_argument('--columns',type=int,default=270)
    a.add_argument('--price-block',type=int,default=4);a.add_argument('--trust',type=float,default=.0016);a.add_argument('--goal',type=float,default=2.69)
    a.add_argument('--gram',type=float,default=.05134485);a.add_argument('--halfspan',type=float,default=.866204);a.add_argument('--gauss',type=float,default=.8763775)
    a.add_argument('--sign-tol',type=float,default=3e-7);run(a.parse_args())
