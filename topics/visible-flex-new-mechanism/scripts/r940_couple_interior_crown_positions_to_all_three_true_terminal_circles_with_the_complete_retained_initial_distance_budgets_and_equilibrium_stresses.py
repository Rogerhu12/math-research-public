"""Joint convex compatibility for actual initial material points at the accepted lambda=4/5 boundary."""
import json,sys,time
from pathlib import Path
import clarabel
import numpy as np
from scipy.sparse import csc_matrix,diags,load_npz
from scipy.sparse.csgraph import dijkstra
def norm(v):return np.linalg.norm(v,axis=-1)
def reflection(s):
    return np.column_stack((np.ones(len(s)),s,np.ones(len(s))))
def make_edges(df,uf,fh,hh,mid,cut):
    n=len(df);m=len(mid);ii,jj=np.indices((n,3*m))
    I=[ii.ravel()];J=[n+jj.ravel()];U=[fh.ravel()];S=[np.ones(ii.size,dtype=np.int8)]
    rr,cc=np.triu_indices(n,1);I.append(rr);J.append(cc);U.append(df[rr,cc]);S.append(np.ones(len(rr),dtype=np.int8))
    rr,cc=np.triu_indices(n,0);I.append(rr);J.append(cc);U.append(uf[rr,cc]);S.append(-np.ones(len(rr),dtype=np.int8))
    i,j,u,sign=[np.concatenate(x) for x in (I,J,U,S)]
    if u.min()<=1.e-8:raise ArithmeticError('duplicate distance budget')
    return i,j,u,sign
class Joint:
    def __init__(self,edges,hard,seed):
        self.i,self.j,self.u,self.sign=edges;self.ref=reflection(self.sign);self.seed=seed;self.n=len(seed);self.hard=hard
        self.free=self.j<self.n;self.hfix=np.zeros((len(self.j),3));k=~self.free
        self.hfix[k]=hard[self.j[k]-self.n]
    def d(self,y,ix=None):
        i=self.i if ix is None else self.i[ix];j=self.j if ix is None else self.j[ix];ref=self.ref if ix is None else self.ref[ix]
        free=j<self.n;fixed=self.hfix if ix is None else self.hfix[ix];v=y[i]-fixed
        v[free]-=ref[free]*y[j[free]]
        return v
    def solve(self,ids,fit,kfixed):
        n=self.n;m=len(ids);nv=3*n+(not fit)
        i=self.i[ids];j=self.j[ids];u=self.u[ids];fr=j<n
        offset=int(not fit);b=np.zeros(offset+4*m)
        if offset:b[0]=-1.
        t=offset+4*np.arange(m);line=t[:,None]+np.arange(1,4)
        row=[line.ravel()];col=[(3*i[:,None]+np.arange(3)).ravel()];val=[np.repeat(-1/u,3)]
        row.append(line[fr].ravel());col.append((3*j[fr,None]+np.arange(3)).ravel());val.append((self.ref[ids][fr]/u[fr,None]).ravel())
        b[line]=-self.hfix[ids]/u[:,None]
        if fit:
            b[t]=kfixed
            P=diags(np.ones(nv),format='csc');c=-self.seed.ravel()
        else:
            row.append(np.r_[0,t]);col.append(np.full(m+1,nv-1));val.append(-np.ones(m+1))
            P=csc_matrix((nv,nv));c=np.r_[np.zeros(nv-1),1.]
        A=csc_matrix((np.concatenate(val),(np.concatenate(row),np.concatenate(col))),shape=(len(b),nv))
        cones=([clarabel.NonnegativeConeT(1)] if offset else [])+[clarabel.SecondOrderConeT(4)]*m
        settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=160;settings.time_limit=100.;settings.max_threads=1
        settings.tol_feas=2.e-9;settings.tol_gap_abs=2.e-9;settings.tol_gap_rel=2.e-9
        sol=clarabel.DefaultSolver(P,c,A,b,cones,settings).solve()
        x=np.array(sol.x);dual=np.asarray(sol.z);slack=np.asarray(sol.s)
        y=x[:3*n].reshape(n,3);k=kfixed if fit else x[-1]
        physical=dual[offset:].reshape(-1,4)[:,1:]/u[:,None]
        # The cone dual is polar to the positive signed displacement; its negative is
        # the force pairing with Y_i - J Y_j. Retain every cone with that convention.
        force=-physical;balance=np.zeros((n,3));np.add.at(balance,i,force)
        np.add.at(balance,j[fr],-self.ref[ids][fr]*force[fr])
        hard_work=-np.einsum('ij,ij->',force[~fr],self.hfix[ids][~fr])
        anchor_dist=np.min(self.u[:n*len(self.hard)].reshape(n,-1),axis=1)
        size=np.max(norm(self.hard))+1.000002*anchor_dist
        residual_budget=float(size@norm(balance))
        forcecost=float(self.u[ids]@norm(force))
        raw=dict(status=str(sol.status),iter=int(sol.iterations),max_primal_eq=float(np.max(abs(A@x+slack-b))),
             stationarity=float(np.max(abs(P@x+c+A.T@dual))),primal_obj=float(sol.obj_val),dual_obj=float(sol.obj_val_dual),
             max_balance=float(norm(balance).max()),boundary_work=float(hard_work),forcecost=forcecost,residual_budget=residual_budget,
             exclusion_margin=float(hard_work-residual_budget-np.sqrt(1.000001/.999999)*forcecost))
        return y,float(k),raw,(x,dual,slack,force,balance)
    def run(self,ids,out,tag,fit=False,kfixed=1.):
        k=0.;history=[]
        for itr in range(16):
            y,k,rep,raw=self.solve(ids,fit,kfixed);d=norm(self.d(y))/self.u
            excess=d-k;bad=np.flatnonzero(excess>5.e-9)
            rep.update(round=itr,active=len(ids),new_full_max=float(d.max()),k=k,all_bad=len(bad))
            history.append(rep)
            print('JOINT_CROWN_ROUND',tag,itr,len(ids),rep['status'],k,d.max(),len(bad),flush=True)
            if (rep['status'] not in ('Solved','AlmostSolved')) or (len(bad)==0) or itr==15:break
            unseen=np.setdiff1d(bad,ids)
            if len(unseen)==0:break
            add=unseen[np.argsort(excess[unseen])[-650:]]
            ids=np.union1d(ids,add)
        x,dual,slack,force,balance=raw
        np.savez_compressed(out/f'{tag}-primal-dual-active-edges-and-full-violations.npz',selected_edges=ids,
            Y=y,k=k,primal=x,cone_dual=dual,cone_slack=slack,force=force,balance=balance,full_ratio=d)
        return y,k,ids,history
def main(src,out):
    start=time.perf_counter();A=load_npz(src/'new-all-circle-augmented-initial-BLW-graph.npz')
    f=np.load(src/'all-circle-augmented-nodes.npz',allow_pickle=False);X=f['xyz'];tags=f['part'];l=f['l'];mid=f['selected'];up=f['upper'];m=len(l)
    oldfree=np.load(src/'new-free-source-budgets-to-all-three-labelled-circles.npz')['selected']
    z=np.load(src/'all-new-terminal-circles-and-upper-path-costs.npz');phase=int(np.argmin(abs(z['lambda_grid']-.8)))
    Y=z['physical'][phase];hard=np.vstack((Y,Y+[0,.30,0],Y-[0,.30,0]));U0=z['U']
    ids=[]
    for part,n in [('wall',160),('fan',150),('roof',130)]:
        v=np.setdiff1d(np.flatnonzero((tags==part)&(X[:,1]>.34)),oldfree)
        ids.extend(v[np.linspace(0,len(v)-1,n,dtype=int)])
    ids=np.array(ids);n=len(ids);columns=np.r_[ids,mid,up];d=np.empty((n,len(columns)))
    for ii in np.array_split(np.arange(n),(n+13)//14):d[ii]=dijkstra(A,indices=ids[ii],directed=True)[:,columns]
    near=d[:,:n];md=d[:,n:n+m];top=d[:,n+m:]
    fk=np.full_like(top,np.inf);fa=np.full_like(near,np.inf)
    for h in range(m):
        fk=np.minimum(fk,md[:,h,None]+U0[h,None,m:])
        fa=np.minimum(fa,md[:,h,None]+md[:,h])
    fh=np.column_stack((md,top,fk))
    weights=np.exp(-(md-md.min(axis=1)[:,None])/.65);weights/=weights.sum(axis=1)[:,None]
    seed=X[ids]+weights@(Y-X[mid])
    selected_edges=make_edges(near,fa,fh,U0,mid,.8);model=Joint(selected_edges,hard,seed)
    i,j,u,sg=selected_edges
    # Force every free site to keep several actual source-to-hard bounds; add nearest genuine free edges
    # and the constraints most stretched by the boundary-interpolated spatial seed.
    keep=np.concatenate([v*len(hard)+np.argsort(fh[v])[:5] for v in range(n)])
    fr=np.flatnonzero((j<n)&(sg==1))
    choose=[fr[(i[fr]==v)|(j[fr]==v)] for v in range(n)]
    local=np.concatenate([ix[np.argsort(u[ix])[:6]] for ix in choose])
    ratio=norm(model.d(seed))/u;active=np.unique(np.r_[keep,local,np.argsort(ratio)[-700:]])
    np.savez_compressed(out/'physical-vertices-and-every-original-labelled-edge-budget.npz',
        free_indices=ids,initial=X[ids],p1=f['p1'][ids],p2=f['p2'][ids],part=tags[ids],hard=hard,seed=seed,l=l,i=i,j=j,U=u,mirror_y=sg)
    y,k,active,res=model.run(active,out,'minimum-scale')
    fit=[];target_limit=np.sqrt(1.000001/.999999)
    if res[-1]['status'] in ('Solved','AlmostSolved') and res[-1]['new_full_max']<target_limit:
        y2,k2,a2,fit=model.run(active,out,'closest-short-spatial-extension',True,target_limit)
    rec=dict(phase=.8,new_free_material_sources=n,hard_count=len(hard),all_edges=len(u),no_old_geometry_evaluations=True,
        init_seed_max=float(ratio.max()),minimum_scale=res,nearby_feasible_seed=fit,elapsed=time.perf_counter()-start,
        scope='Simultaneous finite necessary edge-shortness problem. The symmetry-averaged graph is permissible because its target values on both prescribed circles are exact reflections. A compatible short map need not be immersed or isometric.')
    (out/'summary.json').write_text(json.dumps(rec,indent=2)+'\n')
    print('JOINT_CROWN_FINAL',json.dumps(rec),flush=True)
if __name__=='__main__':main(Path(sys.argv[2]),Path(sys.argv[3]))
