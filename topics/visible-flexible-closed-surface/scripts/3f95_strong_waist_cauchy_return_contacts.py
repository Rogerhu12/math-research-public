"""Exchange signed physical Gram and principal-curvature contacts on a Cauchy return."""
import argparse
from importlib import import_module
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import block_diag,eye,hstack,vstack
from scipy.sparse.linalg import splu

S=import_module('3f95_strong_waist_cauchy_return_solve')
P,R,E=S.P,S.R,S.E


def tensor_dots(g,entries):
    return hstack([sum(g.A[deriv].multiply(j[:,i,None]) for deriv,j in entries) for i in range(3)],format='csr')


def values(g,c):
    z=g.z+np.stack([l@c for l in g.A]);_,V,U,A,B,D=z
    T=np.stack((V,U),axis=1)
    I=T@T.swapaxes(1,2)
    whiten=np.array([1/np.sqrt(g.e),1/np.sqrt(g.f)]).T
    diff=I*whiten[:,None,:]*whiten[:,:,None]-np.eye(2)[None]
    lam,y=np.linalg.eigh(diff)
    mrays=whiten[:,:,None]*y
    normal=np.cross(V,U);normal/=np.linalg.norm(normal,axis=1)[:,None]
    ii=np.stack([(normal*t).sum(axis=1) for t in (A,B,B,D)],axis=1).reshape(-1,2,2)
    iv=np.linalg.inv(np.linalg.cholesky(I))
    k,eig=np.linalg.eigh(iv@ii@iv.swapaxes(1,2))
    krays=iv.swapaxes(1,2)@eig
    return z,T,I,whiten,diff,lam,mrays,normal,k,krays


def normal(g,data,peak,reg):
    z,T,I,white,diff,lam,_,n,k,_=data
    e,f=g.e,g.f;V,U=z[1:3]
    a=np.sqrt(2)/np.sqrt(e*f)
    J=vstack((tensor_dots(g,[(1,2*V/e[:,None])]),tensor_dots(g,[(1,U*a[:,None]),(2,V*a[:,None])]),
              tensor_dots(g,[(2,2*U/f[:,None])])),format='csr')
    w=.08+(abs(lam).max(axis=1)/peak)**2
    Q=J.multiply(np.tile(w,3)[:,None]).tocsr()
    bend=[op.multiply(q[:,None]) for op,q in zip(g.A[3:],(1/e,np.sqrt(2)/np.sqrt(e*f),1/f))]
    smooth=sum(l.T@l for l in bend)
    H=J.T@Q+reg*block_diag([smooth]*3,format='csr')
    residual=np.r_[diff[:,0,0],np.sqrt(2)*diff[:,0,1],diff[:,1,1]]
    return H,-Q.T@residual


def row(g,data,group,eig,sgn,sites):
    z,T,I,_,_,_,mrays,n,k,krays=data
    ids=np.asarray(sites,int);a,b=(mrays if group==0 else krays)[ids,:,eig].T
    tangent=a[:,None]*z[1,ids]+b[:,None]*z[2,ids]
    if group==0:
        entries=((1,2*a[:,None]*tangent),(2,2*b[:,None]*tangent))
    else:
        acc=a[:,None]**2*z[3,ids]+(2*a*b)[:,None]*z[4,ids]+b[:,None]**2*z[5,ids]
        tangential=np.linalg.solve(I[ids],T[ids]@acc[...,None])[...,0]
        q1=-tangential[:,0,None]*n[ids]-2*(k[ids,eig]*a)[:,None]*tangent
        q2=-tangential[:,1,None]*n[ids]-2*(k[ids,eig]*b)[:,None]*tangent
        entries=((1,q1),(2,q2),(3,a[:,None]**2*n[ids]),(4,(2*a*b)[:,None]*n[ids]),(5,b[:,None]**2*n[ids]))
    return sgn*hstack([sum(g.A[index][ids].multiply(force[:,axis,None])
                        for index,force in entries) for axis in range(3)],format='csr').toarray()


def ray_tables(grids,datas,old,kcap,extra):
    rows=[];values_=[];targets=[];groups=np.array([old[0],max(.025,kcap-2.6)])
    for j,(g,data) in enumerate(zip(grids,datas)):
        for group,table in enumerate([data[5],data[8]]):
            for eig,sign in ((0,-1.),(1,1.)):
                val=sign*table[:,eig]
                order=np.argsort(val)
                # Keep maxima from distinct latitudes and the current finite exchange sites.
                n=g.A[0].shape[0]//g.nu
                latitude=np.arange(n)*g.nu+np.argmax(val.reshape(n,g.nu),axis=1)
                sites=np.unique(np.r_[order[-7:],latitude[np.argsort(val[latitude])[-7:]],
                                      [i for j0,g0,e0,i in extra if (j0,g0,e0)==(j,group,eig)]]).astype(int)
                rows.append(row(g,data,group,eig,sign,sites)/groups[group])
                values_.extend((val[sites]-(0 if group==0 else kcap))/groups[group])
                targets.extend([float(group==0)]*len(sites))
    return np.vstack(rows),np.array(values_),np.array(targets)


def exchanged(grids,c,reg,kcap,iterations):
    datas=[values(g,c) for g in grids]
    old=np.max([g.value(c) for g in grids],axis=0)
    cap=max(kcap,old[1]+1e-6)
    H=0;rhs=0
    for g,data in zip(grids,datas):
        h,b=normal(g,data,old[0],reg);H+=h;rhs+=b
    H=(H+eye(H.shape[0])*(1e-10*max(H.diagonal()))).tocsc()
    factor=splu(H)
    basic=factor.solve(rhs)
    extra=set();best=None
    for exchange in range(iterations):
        rows,r,obj=ray_tables(grids,datas,old,cap,extra)
        cols=np.column_stack((basic,factor.solve(rows.T)))
        gram=rows@cols;scale=np.maximum(np.max(abs(gram),axis=0),1e-15)
        gram/=scale;cols/=scale
        for trust in (1.,4.):
            m=len(scale)
            sol=linprog(np.r_[np.zeros(2*m),1.],A_ub=np.vstack((np.c_[gram,-gram,-obj],np.r_[np.ones(2*m),0.])),
                        b_ub=np.r_[-r,trust],bounds=[(0,None)]*(2*m+1),method='highs')
            if not sol.success:continue
            dx=(cols@(sol.x[:m]-sol.x[m:2*m])).reshape(3,-1).T
            for alpha in (1.,.55,.25,.1,.04,.014):
                cc=c+alpha*dx
                zs=[values(g,cc) for g in grids]
                gs=np.max([[abs(z[5]).max(),abs(z[8]).max()] for z in zs],axis=0)
                if alpha==1.:
                    for j,z in enumerate(zs):
                        for group,tab in ((0,z[5]),(1,z[8])):
                            for k,sgn in ((0,-1),(1,1)):
                                for i in np.argsort(tab[:,k]*sgn)[-2:]:
                                    extra.add((j,group,k,int(i)))
                if gs[0]<old[0]*(1-1e-7) and gs[1]<=cap and (best is None or gs[0]<best[0][0]):
                    best=gs,cc,trust,alpha,exchange
    return old,best


def validate_rays(g,c):
    data=values(g,c)
    probe=np.sin(np.arange(c.size)*.38196601125+.34).reshape(c.shape)
    probe*=.001/np.max(np.abs(probe))
    step=2e-5
    plus=values(g,c+step*probe);minus=values(g,c-step*probe)
    errors=[]
    for group,k in ((0,5),(1,8)):
        # Distinct eigenvalues give differentiable Rayleigh contacts here.
        well=np.argsort(abs(data[k][:,1]-data[k][:,0]))[-13:]
        for eig,sgn in ((0,-1.),(1,1.)):
            fd=sgn*(plus[k][well,eig]-minus[k][well,eig])/(2*step)
            analytic=row(g,data,group,eig,sgn,well)@probe.T.ravel()
            errors.append(float(np.max(abs(fd-analytic))/max(1.,max(abs(analytic)))))
    if max(errors)>1e-6:raise ArithmeticError(('true signed Rayleigh derivative',errors))
    print(json.dumps(dict(stage='true-signed-Rayleigh-check',relative=errors)),flush=True)


def solve(parent,o):
    des=S.Design(o.spans,o.modes,o.left,o.edge)
    with np.load(o.warm,allow_pickle=False) as w:
        if (str(w['source'])!=P.C.D.C.sha(S.__file__) or str(w['g'])!=parent.original.metric_id
            or str(w['parent'])!=parent.physical or float(w['left'])!=o.left or float(w['edge'])!=o.edge
            or int(w['spans'])!=o.spans or int(w['m'])!=o.modes):raise ValueError('parent or physical basis mismatch')
        coeff=w['c'].copy();time=w['time'].copy()
    if o.subdivide==2:
        fine=np.linspace(time[0],time[-1],2*len(time)-1)
        if not np.array_equal(fine[::2],time):raise ArithmeticError('nested times')
        warm=S.Family(parent,o.warm)
        data=np.empty((2,len(fine),*coeff.shape[2:]))
        data[:,::2]=coeff
        for jn,j in enumerate((0,5)):
            for i in range(1,len(fine),2):data[jn,i]=warm.coeff(j,float(fine[i]))
        time,coeff=fine,data
    out=o.output
    cache=Path(str(out)+'.pieces')
    cache.mkdir(parents=True,exist_ok=True)
    key=dict(warm=P.C.D.C.sha(o.warm),parent=parent.physical,g=parent.original.metric_id,
             source=P.C.D.C.sha(__file__),grid=[o.radial,o.angles],kcap=o.kcap,reg=o.reg,
             spans=o.spans,modes=o.modes,subdivide=o.subdivide,steps=o.steps,exchange=o.exchange)
    for jn,j in enumerate((0,5)):
        for it,h in enumerate(time):
            piece=cache/f'side-{j}-time-{it}.npz'
            expected=json.dumps(dict(key=key,j=int(j),h=float(h)),sort_keys=True)
            if piece.exists():
                with np.load(piece,allow_pickle=False) as prior:
                    if str(prior['identity'])!=expected:raise ValueError('checkpoint identity mismatch')
                    coeff[jn,it]=prior['c']
                continue
            g1=S.Grid(parent,j,h,des,o.radial,o.angles,.31,.718);g1.nu=o.angles
            g2=S.Grid(parent,j,h,des,o.radial+7,o.angles+9,.682,.203);g2.nu=o.angles+9
            grids=[g1,g2];c=coeff[jn,it];steps=[]
            if jn==0 and it==0:validate_rays(g1,c)
            for _ in range(o.steps):
                old,best=exchanged(grids,c,o.reg,o.kcap,o.exchange)
                if best is None:break
                val,c,t,a,ex=best
                steps.append([*val.tolist(),float(t),float(a),int(ex)])
            coeff[jn,it]=c
            staging=piece.with_suffix('.tmp.npz')
            np.savez_compressed(staging,identity=expected,c=c,steps=np.asarray(steps))
            staging.replace(piece)
            print(json.dumps(dict(side=j,h=float(h),steps=steps,terminal=np.max([g.value(c) for g in grids],axis=0).tolist())),flush=True)
    np.savez_compressed(out,c=coeff,time=time,parent=parent.physical,g=parent.original.metric_id,left=o.left,edge=o.edge,
                       spans=o.spans,m=o.modes,source=P.C.D.C.sha(S.__file__),producer=P.C.D.C.sha(__file__),
                       warm=P.C.D.C.sha(o.warm))
    f=S.Family(parent,out)
    print(json.dumps(dict(physical=f.physical,archive=P.C.D.C.sha(out),pieces=2*len(time))),flush=True)
    if o.observe:print(json.dumps(dict(observation=E.whole(f,o.grid))),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('type',choices=('explicit','reaction'))
    p.add_argument('warm',type=Path);p.add_argument('output',type=Path);p.add_argument('inputs',type=Path,nargs='+')
    p.add_argument('--left',type=float,required=True);p.add_argument('--edge',type=float,required=True)
    p.add_argument('--return-type',choices=('short','reflected'),required=True)
    p.add_argument('--spans',type=int,default=12);p.add_argument('--modes',type=int,default=9)
    p.add_argument('--radial',type=int,default=25);p.add_argument('--angles',type=int,default=43)
    p.add_argument('--kcap',type=float,default=2.70);p.add_argument('--reg',type=float,default=1e-7)
    p.add_argument('--steps',type=int,default=3);p.add_argument('--exchange',type=int,default=2)
    p.add_argument('--subdivide',type=int,choices=(1,2),default=1)
    p.add_argument('--grid',nargs=3,type=int,default=(25,49,19))
    p.add_argument('--observe',action='store_true')
    o=p.parse_args();parent=R.build(o.type,o.inputs)
    if o.return_type=='reflected':parent=R.ReflectedReturn(parent,o.left,o.edge)
    solve(parent,o)
