"""Planar necessary inequalities at freely placed cap points, including globally coupled source distances."""
import json,sys,time
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from r940_evaluate_the_relative_signed_distance_smoothing_of_the_complete_initial_rolling_sphere_in_orthonormal_physical_tangent_charts import g
K=np.sqrt(1.000001/.999999);R=.997799999999
def rows(p,n,U,candidates):
    m=len(p);th=np.arange(64)*2*np.pi/64
    e=np.stack((np.cos(th),np.sin(th)),axis=1);b=U[None,:]+e@p.T;ids=b.argmin(axis=1)
    N=np.r_[n,-n,e];rhs=np.r_[np.sum(n*p,axis=1)+U**2/(2*R),-np.sum(n*p,axis=1)+U**2/(2*R),b[np.arange(len(e)),ids]]
    labels=np.r_[np.arange(m),np.arange(m),ids];typ=np.r_[np.ones(2*m,int),np.zeros(len(ids),int)]
    for seq in range(20):
        res=linprog([0.,0.,1.],A_ub=np.column_stack((N,-np.ones(len(N)))),b_ub=rhs,bounds=[(None,None)]*3,method='highs')
        if not res.success:raise ArithmeticError(res.message)
        x=res.x[:2];v=x-p;d=np.linalg.norm(v,axis=1);cur=d-U-res.x[2]
        j=np.argmax(cur)
        if cur[j]<1.e-9:break
        w=v[j]/d[j];N=np.vstack((N,w));rhs=np.r_[rhs,U[j]+w@p[j]];labels=np.r_[labels,j];typ=np.r_[typ,0]
    active=np.flatnonzero(-res.ineqlin.marginals>1.e-9)
    # Return exactly the constraints actually solved. If a final untested cut was appended,
    # the active multipliers still refer to the preceding subset with the same leading rows.
    return x,res.x[2],[(int(labels[j]),int(typ[j]),N[j].tolist(),float(rhs[j]),float(-res.ineqlin.marginals[j])) for j in active]
def coupled(p,n,U,fee,direct,init,ids0,record):
    nf,m=U.shape;P=init.copy();constraints={};eps=2.e-9
    def add(i,j,typ,v,b):
        key=(int(i),int(j),typ,round(float(v[0])*1e8),round(float(v[1])*1e8))
        if key in constraints:return
        constraints[key]=(i,j,typ,float(v[0]),float(v[1]),float(b))
    for i,a in enumerate(ids0):
        for j,typ,v,b,w in a:add(i,j,typ,np.array(v),b)
    for ite in range(22):
        r=list(constraints.values());nr=len(r);index=[];col=[];val=[];b=np.array([q[-1] for q in r])
        for h,(i,j,typ,x,y,c) in enumerate(r):
            index.extend((h,h,h));col.extend((2*i,2*i+1,2*nf));val.extend((x,y,-1.))
            if typ==2:index.extend((h,h));col.extend((2*j,2*j+1));val.extend((-x,-y))
        mat=coo_matrix((val,(index,col)),shape=(nr,2*nf+1)).tocsr()
        obj=np.zeros(2*nf+1);obj[-1]=1
        sol=linprog(obj,A_ub=mat,b_ub=b,bounds=[(None,None)]*(2*nf+1),method='highs')
        if not sol.success:raise ArithmeticError(sol.message)
        P=sol.x[:-1].reshape(nf,2);t=sol.x[-1]
        dual=-sol.ineqlin.marginals;active=np.flatnonzero(dual>1.e-9)
        last=dict(slack=float(t),iteration=ite,rows=nr,certificate=[[*r[k],float(dual[k])] for k in active])
        if t>1.e-5:break
        v=P[:,None,:]-p[None,:,:];dist=np.linalg.norm(v,axis=2)
        slab=np.einsum('nmi,mi->nm',v,n);width=U**2/(2*R)
        si,sj=np.nonzero(abs(slab)-width>t+eps);di,dj=np.nonzero(dist-U>t+eps)
        sort=np.argsort((abs(slab)-width)[si,sj])[-500:]
        for h in sort:
            i,j=si[h],sj[h];w=n[j]*np.sign(slab[i,j]);add(i,j,1,w,float(w@p[j]+width[i,j]))
        for h in np.argsort((dist-U)[di,dj])[-500:]:
            i,j=di[h],dj[h];w=v[i,j]/dist[i,j];add(i,j,0,w,float(w@p[j]+U[i,j]))
        a,b=fee;delta=P[a]-P[b];norm=np.linalg.norm(delta,axis=1);ev=norm-direct
        for h in np.argsort(ev)[-750:]:
            if ev[h]<=t+eps:continue
            add(a[h],b[h],2,delta[h]/norm[h],direct[h])
        if len(constraints)==nr:break
    return last,P
def phase(z,t):
    free=z['initial'];n0=len(free);m=len(z['l']);i,j,sg,U=[z[k] for k in ('i','j','mirror_y','U')]
    budget=U[:n0*3*m].reshape(n0,3,m);height=budget.argmin(axis=1);u=K*budget.min(axis=1)
    w=g.Body(float(t)).eval(z['l'],0*z['l']);p=w[0][:,[0,2]];n=w[1][:,[2,0]]*np.array([1.,-1.])
    r=[];pos=[];active=[]
    for h in range(n0):
        x,sl,aa=rows(p,n,u[h],None);r.append(sl);pos.append(x);active.append(aa)
    r=np.array(r);nl=np.linalg.norm(n,axis=1);assert max(abs(nl-1))<3.e-12
    order=np.argsort(-r);h=order[0];best=dict(free=int(h),excess=float(r[h]),rows=active[h],point=pos[h].tolist())
    good=np.flatnonzero((j<n0)&(sg==1))
    glob=None
    if r[h]<1.e-5:
        glob,P=coupled(p,n,u,(i[good],j[good]),K*U[good],np.array(pos),active,None)
        glob['certificate']=[[int(a),int(b),int(ty),x,y,cc,mu] for a,b,ty,x,y,cc,mu in glob['certificate']]
    return dict(phase=float(t),individual=best,number_individually_impossible=int((r>1.e-6).sum()),coupled=glob,
      active_height_at_best=height[h].tolist(),other_positives=[dict(row=int(a),excess=float(r[a]),planes=active[a]) for a in order[:5] if r[a]>1.e-7])
def main(src,out):
    tic=time.perf_counter();z=np.load(src/'physical-vertices-and-every-original-labelled-edge-budget.npz');phases=[]
    for t in (.8,.815,.816,.817,.818,.82,.825):
        ans=phase(z,t);phases.append(ans)
        (out/f'necessary-horizontal-hard-normal-planes-at-{t}.json').write_text(json.dumps(ans,indent=2)+'\n')
        print('HARD_PLANES_PHASE',t,ans['individual']['excess'],ans['number_individually_impossible'],None if ans['coupled'] is None else ans['coupled']['slack'],flush=True)
    rec=dict(phases=phases,seconds=time.perf_counter()-tic,scope='Only necessary convex inequalities; selected finite rows need directed path and hard-normal bounds to establish a geometric impossibility.')
    (out/'summary.json').write_text(json.dumps(rec,indent=2)+'\n');print('HARD_PLANES_RETURN',[(v['phase'],v['individual']['excess']) for v in phases],flush=True)
if __name__=='__main__':main(Path(sys.argv[2]),Path(sys.argv[3]))
