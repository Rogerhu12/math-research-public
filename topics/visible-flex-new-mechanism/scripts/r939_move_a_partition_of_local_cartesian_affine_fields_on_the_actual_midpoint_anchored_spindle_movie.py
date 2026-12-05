"""A bounded partition of actual Cartesian affine changes against one fixed induced midpoint metric."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
import r939_move_both_exact_spindle_cap_shapes_and_poses_together_with_spatial_stretch_fields_on_the_retained_sphere as prior

prev=prior.prev
mul=prior.multiply
P=prior.tangent


def select(z,X,count,radius):
    s,u=z['s'],z['u'];times=z['times'];jmid=len(times)//2;out=[]
    for ti,other in [(0,1),(-1,0)]:
        j=z['world'][ti];vals,ev=prior.metric_info(j,z['reference']);Err=abs(vals-1);order=np.argsort(-Err.max(axis=1))
        p=P(j);picked=[]
        for k in order:
            if (X.pole-abs(s[k]))/X.S<1.32:continue
            if any(np.linalg.norm(j[0,k]-j[0,h])<radius*.54 for h in picked):continue
            picked.append(k);d0=p[k]@ev[k,:,0];d0/=np.linalg.norm(d0)
            n=np.cross(j[2,k],j[1,k]);n/=np.linalg.norm(n)
            d1=np.cross(n,d0);coords=[z['world'][idx,0,k] for idx in (0,jmid,-1)]
            out.append(np.r_[int(ti!=0),radius,s[k],u[k],*coords,d0,d1,n])
            if len(picked)==count:break
    return np.array(out)


def inverse(y):
    v,a,b,aa,ab,bb=y;iv=1/v
    return np.stack([iv,-a*iv**2,-b*iv**2,2*a*a*iv**3-aa*iv**2,
                     2*a*b*iv**3-ab*iv**2,2*b*b*iv**3-bb*iv**2])


def field(X,J,s,t,sites,coeff,want_cols=False):
    n=len(s);weights=[];offsets=[]
    total=np.zeros((6,n));total[0]=.45
    for row in sites:
        side,r=row[:2];tb=max(0.,(2*t-1) if side else (1-2*t))
        if tb<=0:weights.append(None);offsets.append(None);continue
        a,m,b=row[4:13].reshape(3,3)
        center=(1-t)*(1-2*t)*a+4*t*(1-t)*m+t*(2*t-1)*b
        q=J.copy();q[0]-=center
        f=-sum(mul(q[:,:,k],q[:,:,k]) for k in range(3))/r**2
        f[0]+=1.
        v,ds,du,ss,su,uu=f;h=np.maximum(v,0.)
        w=(tb*tb*(3-2*tb))*np.stack([h**4,4*h**3*ds,4*h**3*du,12*h*h*ds*ds+4*h**3*ss,
                                  12*h*h*ds*du+4*h**3*su,12*h*h*du*du+4*h**3*uu])
        total+=w;weights.append(w);offsets.append(q)
    anchor_gate=prior.gates(X,s,1.18,1.68)
    g=np.zeros((6,n));g[0],g[1],g[3]=anchor_gate
    den=mul(inverse(total),g)
    output=np.zeros_like(J)
    cols=[]
    for i,(row,raw,q) in enumerate(zip(sites,weights,offsets)):
        if raw is None:
            if want_cols:cols.extend([np.zeros_like(J) for _ in range(8)])
            continue
        w=mul(raw,den)
        basis=row[13:].reshape(3,3);a,b,nor=basis
        A=np.stack([np.outer(a,a),np.outer(b,b),.5*(np.outer(a,b)+np.outer(b,a)),np.outer(nor,a),np.outer(nor,b)])
        if want_cols:
            cols.extend([w[:,:,None]*v for v in basis])
            for mat in A:
                y=q@mat.T
                cols.append(np.stack([mul(w,y[:,:,k]) for k in range(3)],axis=-1))
        else:
            mat=np.einsum('k,kij->ij',coeff[i,3:],A)
            y=q@mat.T;y[0]+=coeff[i,:3]@basis
            output+=np.stack([mul(w,y[:,:,k]) for k in range(3)],axis=-1)
    return np.stack(cols) if want_cols else J+output


def fixed_tensor_system(X,zz,sites,plan):
    nv=len(sites)*8
    fixed=[];bend_rows=[];bend_b=[];col_data=[]
    for z in zz:
        tm=z['times'];s,u=z['s'],z['u'];G=z['reference']
        for it in sorted(set(range(0,len(tm),3))|{len(tm)-1}):
            t=float(tm[it])
            if t==.5:continue
            j=z['world'][it];val,vec=prior.metric_info(j,G);ks,kv,Pt,g,n=prev.shape.principal(j)
            idx=np.unique(np.r_[np.argsort(1-val[:,0])[-40:],np.argsort(val[:,1]-1)[-40:],
                                np.argsort(-ks[:,0])[-13:],np.argsort(ks[:,1])[-13:],
                                np.arange(2,len(s),max(1,len(s)//80))])
            d=field(X,j[:,idx],s[idx],t,sites,None,True)
            D=d[:,1:3].transpose(0,2,3,1)
            inv=prior.transpose(np.linalg.inv(np.linalg.cholesky(G[idx])))
            V=Pt[idx]@inv;W=D@inv[None]
            fixed.append((V,W))
            for ip,sg in [(0,-1),(1,1)]:
                sel=np.argsort(sg*ks[idx,ip])[-14:];si=idx[sel];v=kv[si,:,ip];p=Pt[si]
                y=(p@v[:,:,None])[:,:,0];vv=np.stack([v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2],axis=1)
                acc=np.einsum('inj,ni->nj',j[3:,si],vv)
                gamma=np.linalg.solve(g[si],prior.transpose(p)@acc[:,:,None])[:,:,0]
                dj=np.einsum('cinj,ni->cnj',d[:,1:3,sel],v)
                cov=np.einsum('cinj,ni->cnj',d[:,3:,sel],vv)-np.einsum('cinj,ni->cnj',d[:,1:3,sel],gamma)
                b=np.einsum('cnj,nj->nc',cov,n[si])-2*ks[si,ip,None]*np.einsum('cnj,nj->nc',dj,y)
                bend_rows.append(sg*b);bend_b.append(plan['bend_linear']-sg*ks[si,ip])
    bounds=np.tile([.035,.035,.026,.077,.077,.079,.051,.051],len(sites))
    R=np.eye(nv)*.45
    for (V,W) in fixed:
        E=prior.transpose(V)@V-np.eye(2)
        d=prior.transpose(V)[None]@W;d+=np.swapaxes(d,-1,-2).copy()
        weight=(1+10*(np.max(abs(np.linalg.eigvalsh(E)),axis=1)/.136)**4)
        d=d.reshape(nv,-1,4)*np.sqrt(weight)[None,:,None]
        v=E.reshape(-1,4)*np.sqrt(weight)[:,None]
        M=d.reshape(nv,-1);R+=M@M.T
        col_data.append(M@v.ravel())
    R+=np.diag(.003/bounds**2)
    xls=np.linalg.solve(R,-np.sum(col_data,axis=0))
    xls/=max(1,np.max(abs(xls)/bounds))
    A=np.concatenate(bend_rows);rhs=np.concatenate(bend_b)
    AA=[np.column_stack([A,np.zeros(len(A))])];bb=[rhs];x=np.zeros(nv)
    candidates={'least_squares':xls};records=[]
    for rep in range(4):
        actual=0.
        for V,W in fixed:
            D=np.einsum('i,injk->njk',x,W);Y=V+D
            Q=prior.transpose(Y)@Y
            for sg,M in [(1,Q),(-1,Q-prior.transpose(D)@D)]:
                ev,U=np.linalg.eigh(M)
                j=1 if sg==1 else 0
                err=sg*(ev[:,j]-1);ind=np.argsort(err)[-15:]
                v=U[ind,:,j];Z=Y if sg==1 else V
                ray=np.einsum('nij,nj->ni',Z[ind],v)
                T=2*sg*np.einsum('knij,nj,ni->nk',W[:,ind],v,ray)
                AA.append(np.column_stack([T,-np.ones(len(ind))]));bb.append(T@x-err[ind])
                actual=max(actual,float(err[ind[-1]]))
        res=linprog(np.r_[np.zeros(nv),1.],A_ub=np.concatenate(AA),b_ub=np.concatenate(bb),
                    bounds=[(-v,v) for v in bounds]+[(0,None)],method='highs',options={'time_limit':95.})
        records.append([rep,actual,str(res.message),float(res.fun) if res.success else None])
        if not res.success:break
        x=res.x[:-1].copy()
        candidates['convex_band']=x.copy()
    if 'convex_band' in candidates:candidates['averaged']=(x+xls)/2
    return candidates,records


def measure(X,z,sites,c,iters,r,full=False):
    vals=[];allj=[]
    for it in iters:
        j=field(X,z['world'][it],z['s'],float(z['times'][it]),sites,c)
        eig,_=prior.metric_info(j,z['reference'])
        k=float(abs(prev.shape.principal(j)[0]).max())
        e=float(abs(eig-1).max());gap=prev.prev.pair_gap(j,z['poles'][it],z['pole_normals'][it],r)
        vals.append((e,k,gap))
        if full:allj.append(j)
    return list(map(float,np.max(vals,axis=0))),np.stack(allj) if full else None


def run(cfg,out):
    prev.mod.native.fit.f.wide.setup(.048);X=prior.base.Movie.load('input/movie-0.npz')
    zz=[prev.loadz(f'new/family-0-six-{i}.npz') for i in range(4)]
    report=dict(parent=cfg['source_run'],stages=[])
    def save():(out/'summary.json').write_text(json.dumps(report,indent=2,default=lambda x:x.item())+'\n')
    save()
    for stage,plan in enumerate(cfg['plans']):
        # Seed a new local basis from both endpoint strain fields and carry the site through the old true midpoint.
        sites=select(zz[stage%2],X,plan['count'],plan['radius']);nv=len(sites)*8
        idx=[np.unique(np.r_[np.arange(0,len(z['times']),3),len(z['times'])-1]) for z in zz[:2]]
        peak=max(float(abs(prior.metric_info(z['world'][it],z['reference'])[0]-1).max())
                 for z,ii in zip(zz[:2],idx) for it in ii)
        dirs,hist=fixed_tensor_system(X,zz[:2],sites,plan)
        rec=dict(plan=plan,sites=len(sites),variables=nv,history=hist,before=peak,tests=[],accepted=None)
        report['stages'].append(rec);save()
        best=peak;winner=None
        for key,c in dirs.items():
            c=c.reshape(-1,8);np.savez_compressed(out/f'direction-{stage}-{key}.npz',sites=sites,coefficients=c)
            for scale in [1.,.48,.20,.08]:
                d=c*scale
                values=[measure(X,z,sites,d,ii,cfg['target_reach'])[0] for z,ii in zip(zz[:2],idx)]
                e,k,gap=np.max(values,axis=0);rec['tests'].append([key,scale,values])
                if e<best-2e-7 and k<plan['bend_test'] and gap<2e-8:
                    winner=d.copy();best=e;rec['accepted']=[key,scale]
                save()
        print('PARTITION_STAGE',stage,rec['before'],rec['accepted'],best,flush=True)
        if winner is not None:
            np.savez_compressed(out/f'used-{stage}.npz',sites=sites,coefficients=winner)
            for k,z in enumerate(zz):
                val,J=measure(X,z,sites,winner,range(len(z['times'])),cfg['target_reach'],True)
                z['world']=J
                rec.setdefault('all_layouts',[]).append(val)
                np.savez_compressed(out/f'stage-{stage}-six-{k}.npz',**z)
                print('PARTITION_ACCEPTED_WORLD',stage,k,json.dumps(val),flush=True)
            save()
    report['final']=[]
    for i,z in enumerate(zz):
        block=prev.prev.field.Block(z,cfg,1)
        data=block.evaluate((z['world'],z['poles'],z['pole_normals']),.5)
        data['opposed']=float(prev.prev.all_gaps((z['world'],z['poles'],z['pole_normals']),cfg['target_reach']))
        data['extrema']=prior.worst(X,z,z['world'],z['reference'])
        report['final'].append(data)
        np.savez_compressed(out/f'final-six-{i}.npz',**z);save()
        print('PARTITION_FINAL',i,json.dumps(data),flush=True)


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
