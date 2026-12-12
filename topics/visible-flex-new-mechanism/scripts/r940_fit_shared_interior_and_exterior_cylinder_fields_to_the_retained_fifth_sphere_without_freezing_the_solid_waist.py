"""Move actual cap positions on both sides of the protected cylindrical wall."""
from pathlib import Path
import json

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, eye, hstack, vstack

import r940_follow_the_returned_fifth_sphere_contact_feet_with_two_moving_spatial_knot_grids_and_its_fixed_changed_initial_metric as boxes

old,loc,mid,sec=boxes.old,boxes.local,boxes.mid,boxes.sec
keys=old.keys


def restore(world,first,middle,axis,affine,nonlinear,initial,last,saved,merit):
    parent,_,_=boxes.restore(world,first,middle,axis,affine,nonlinear,initial,last,merit)
    doc=json.loads(Path(saved).read_text())
    rows={v['gain']:v['rows'] for v in doc['independent'] if v['rows'] and v['rows'][-1]['t']==1}
    for k in ('focal','ordinary','cylinder'):
        if max(a[k] for a in rows[.25])>=max(a[k] for a in rows[0.]):
            raise ArithmeticError('the genuine accepted two-box quarter step is required')
    ts=np.array(doc['knots']);co=np.array(doc['controls']);bs=np.array(doc['boxes']);H={}
    def actual(t,q):
        if t not in H:H[t]=parent(t,np.zeros((1,2)))[0,0,2]
        return boxes.materialize(t,q,parent,.25*boxes.interpolate(t,ts,co),boxes.interpolate(t,ts,bs),H[t])
    return actual,rows[.25]


def dictionary(hard):
    P,N,H,edges,*_=hard
    # The actual chord polygon is inscribed in the convex waist. Its support
    # distances bound a concentric disk that avoids the lateral wall at every z.
    edge=np.roll(P,-1,axis=0)-P
    center=P.mean(axis=0)
    localP=P-center
    support=(localP[:,0]*edge[:,1]-localP[:,1]*edge[:,0])/np.linalg.norm(edge,axis=1)
    if np.all(support<0):support=-support
    if np.min(support)<=.02:raise ArithmeticError('the inscribed polygon has no resolved core')
    rad=.97*np.min(support);centers=[];widths=[]
    for frac,size,count,phase in ((0.,.91,1,0.),(.36,.59,8,.15),(.65,.335,12,.26),(.82,.165,16,.03)):
        for u in phase+np.arange(count)*2*np.pi/count:
            centers.append(center+rad*frac*np.array([np.cos(u),np.sin(u)]));widths.append(rad*size)
    # Intersections of adjacent outward tangent lines circumscribe the same
    # complete convex cross-section, including the arcs between sampled points.
    tangent=N[:,::-1]*np.array([-1.,1.])
    right=np.roll(N,-1,axis=0);den=np.sum(tangent*right,axis=1)
    if min(abs(den))<=1.e-7:raise ArithmeticError('singular adjacent true support lines')
    circ=P+tangent*(np.sum(edge*right,axis=1)/den)[:,None]
    axes=[];offset=[];scale=[]
    for tilt,phase in ((.13,.16),(.48,.29),(.78,.04),(.96,.21)):
        for alpha in phase+np.arange(12)*2*np.pi/12:
            n=np.array([tilt*np.cos(alpha),tilt*np.sin(alpha),np.sqrt(1-tilt*tilt)])
            b=max(circ@n[:2])+H*n[2]+1.e-7
            for width,delta in ((.14,0.),(.33,.015)):
                axes.append(n);offset.append(b+delta);scale.append(width)
    return np.array(centers),np.array(widths),np.array(axes),np.array(offset),np.array(scale)


def scalar(x,spec,v=None,w=None):
    ctr,width,axis,b,scale=spec
    d=(x[:,None,:2]-ctr[None,:,:])/width[None,:,None]
    q=np.sum(d*d,axis=2);h=np.maximum(1-q,0.)
    f=width*h**4/4
    tz=np.tanh(x[:,2,None]/width);pz=(1-tz*tz)/width
    if v is None:
        even,odd=f,f*tz
    else:
        qv=2*np.einsum('pjk,pk->pj',d,v[:,:2])/width
        fv=-width*h**3*qv
        if w is None:even,odd=fv,fv*tz+f*pz*v[:,2,None]
        else:
            qw=2*np.einsum('pjk,pk->pj',d,w[:,:2])/width
            qvw=2*np.sum(v[:,:2]*w[:,:2],axis=1)[:,None]/width**2
            fw=-width*h**3*qw
            even=3*width*h*h*qv*qw-width*h**3*qvw
            odd=even*tz+pz*(fv*w[:,2,None]+fw*v[:,2,None])-2*f*tz*pz*v[:,2,None]*w[:,2,None]/width
    even_out=odd_out=0.
    for mirror in (1.,-1.):
        n=axis*np.array([1.,1.,mirror]);u=np.clip((x@n.T-b)/scale,0.,1.)
        if v is None:value=64*scale*(u**4/4-3*u**5/5+u**6/2-u**7/7)
        elif w is None:value=(4*u*(1-u))**3*(v@n.T)
        else:value=192*u*u*(1-u)**2*(1-2*u)/scale*(v@n.T)*(w@n.T)
        even_out=even_out+value;odd_out=odd_out+mirror*value
    even=np.c_[even,even_out];odd=np.c_[odd,odd_out]
    return np.stack((even,even,odd),axis=2)


def apply(z,spec,co):
    x=z[:,0];a=z[:,1];b=z[:,2]
    def F(v=None,w=None):return np.einsum('pkd,kd->pd',scalar(x,spec,v,w),co)
    y=z.copy();y[:,0]+=F();y[:,1]+=F(a);y[:,2]+=F(b)
    for j,(v,w) in enumerate(((a,a),(a,b),(b,b)),3):y[:,j]+=F(z[:,j])+F(v,w)
    return y


def rows(z,ref,aux,hard,spec,r,pinned=()):
    T=z[:,1:3];x=z[:,0];N=aux['N'];err=[];kind=[];A=[]
    def add(M,val,tag):
        A.append(csr_matrix(M.reshape(len(val),-1)));err.extend(val);kind.extend([tag]*len(val))
    def sites(val):return np.unique(np.r_[old.top(val,58),np.array(pinned,dtype=int)])
    def eig(E,Y):
        W=np.linalg.inv(np.linalg.cholesky(E@E.swapaxes(1,2)))
        ev,V=np.linalg.eigh(W@Y@W.swapaxes(1,2))
        return ev,W.swapaxes(1,2)@V
    eigG,u=eig(ref[:,1:3],T@T.swapaxes(1,2))
    for k,sg in ((0,-1),(1,1)):
        e=sg*(eigG[:,k]-1);i=sites(e);w=np.einsum('pi,pid->pd',u[i,:,k],T[i])
        add(2*sg*scalar(x[i],spec,w)*w[:,None,:],e[i],0)
    B=np.einsum('pkd,pd->pk',z[:,3:],N)[:,[0,1,1,2]].reshape(-1,2,2)
    es,u=eig(T,B)
    for k,sg in ((0,-1),(1,1)):
        e=sg*r*es[:,k];i=sites(e);w=np.einsum('pi,pid->pd',u[i,:,k],T[i])
        kk=es[i,k,None,None]
        J=(scalar(x[i],spec,w,w)+kk*scalar(x[i],spec,N[i]))*N[i,None,:]-2*kk*scalar(x[i],spec,w)*w[:,None,:]
        add(sg*r*J,e[i],1)
    def foot(i,y,nn,role):
        d=y-x[i];s=np.sum(d*d,axis=1);ok=s>1e-10
        i=i[ok];d=d[ok];s=s[ok];nn=nn[ok];y=y[ok]
        if not len(s):return
        val=2*r*np.sum(d*nn,axis=1)/s
        change=-scalar(x[i],spec)
        if role=='surface':change+=scalar(y,spec)
        J=2*r*change*nn[:,None,:]/s[:,None,None]
        if role!='waist':
            tan=d-nn*np.sum(d*nn,axis=1)[:,None]
            J-=2*r*scalar(x[i],spec,tan)*nn[:,None,:]/s[:,None,None]
        J-=2*val[:,None,None]*change*d[:,None,:]/s[:,None,None]
        add(np.sign(val[:,None,None])*J,abs(val),1)
    i=old.top(aux['dscore'],100);j=aux['endpoint'][i];y=x[j%len(x)].copy();y[j>=len(x),2]*=-1
    foot(i,y,N[i],'surface')
    groups=old.cylinder_feet(x,N,hard,r)
    for role in ('cap','waist'):
        grp=[a for a in groups if a[0]==role]
        ii,y,nn,val=(np.concatenate([a[k] for a in grp]) for k in range(1,5))
        j=old.top(abs(val),80);i=ii[j];foot(i,y[j],N[i] if role=='cap' else nn[j],role)
    return vstack(A).tocsr(),np.array(err),np.array(kind)


def solve(bank):
    A,c,k=bank;n=A.shape[1];I=eye(n);O=csr_matrix((n,2))
    C=hstack((A,-csr_matrix((k==0)[:,None],dtype=float),-csr_matrix((k==1)[:,None],dtype=float),csr_matrix((len(k),n))))
    absbox=vstack((hstack((I,O,-I)),hstack((-I,O,-I)))).tocsr()
    budget=csr_matrix(np.r_[np.zeros(n+2),np.ones(n)][None,:])
    C=vstack((C,absbox,budget)).tocsr()
    rhs=np.r_[np.where(k==0,.552,.969)-c,np.zeros(2*n),.43]
    cost=np.r_[np.zeros(n),4.5,6.,np.full(n,.00022)]
    ans=linprog(cost,A_ub=C,b_ub=rhs,bounds=[(-.10,.10)]*n+[(0,None)]*2+[(0,.10)]*n,method='highs')
    if not ans.success:raise ArithmeticError(ans.message)
    return ans.x[:n].reshape(-1,3)


def run(world,first,middle,axis,affine,nonlinear,initial,last,saved,grid,contact,r,folder,merit):
    orig,history=restore(world,first,middle,axis,affine,nonlinear,initial,last,saved,merit)
    hot=[max(history,key=lambda a:a[k]) for k in keys];labels=[p for a in hot for p in old.labels(a)]
    ts=np.unique(np.r_[np.linspace(0,1,15),[a['t'] for a in hot]])
    rim=np.c_[np.zeros(151),np.arange(151)/151];folder=Path(folder);folder.mkdir(parents=True,exist_ok=True)
    path=folder/'fifth-true-cylinder-interior-and-exterior-world-corrections.json';res=dict(parent_gain=.25,knots=ts.tolist(),controls=[],exchange=[],independent=[])
    for t in ts:
        hard=mid.perimeter(orig(t,rim));spec=dictionary(hard);q=sec.canonical(grid(19,39,.547,labels))
        z=orig(t,q);ref=orig(0.,q);start,aux=old.measured(z,ref,q,t,orig,contact,r,hard)
        nf=len(spec[0])+len(spec[2]);co=np.zeros((nf,3))
        if t!=0.:
            bank=rows(z,ref,aux,hard,spec,r);co=solve(bank)
            def trial(tt,pp):return apply(orig(tt,pp),spec,co)
            fresh=sec.canonical(grid(24,49,.258,labels));Y=trial(t,fresh);R=orig(0.,fresh)
            check,ac=old.measured(Y,R,fresh,t,trial,contact,r,hard)
            extra=old.labels(check)
            for j in old.top(ac['dscore'],28):extra.extend((fresh[j],fresh[ac['endpoint'][j]%len(fresh)]))
            fine=sec.canonical(np.r_[q,np.asarray(extra)])
            zz=orig(t,fine);rr=orig(0.,fine);_,af=old.measured(zz,rr,fine,t,orig,contact,r,hard)
            def nearest(p):
                d=fine-p;d[:,1]-=np.rint(d[:,1]);return np.argmin(np.sum(d*d,axis=1))
            A,b,k=rows(zz,rr,af,hard,spec,r,[nearest(p) for p in extra])
            co=solve((vstack((bank[0],A)),np.r_[bank[1],b],np.r_[bank[2],k]))
            res['exchange'].append(dict(t=float(t),first=start,trial=check))
        else:res['exchange'].append(dict(t=0.,initial=start))
        if np.sum(abs(co))>.430000002:raise ArithmeticError('continuous world map norm budget exceeded')
        res['controls'].append(co.tolist());loc.save(path,res)
    co=np.array(res['controls']);q=sec.canonical(grid(31,67,.817,labels));ref=orig(0.,q)
    for gain in (0.,.125,.25,.5,.75,1.):res['independent'].append(dict(gain=gain,rows=[]))
    for t in np.unique(np.r_[ts,.34*ts[:-1]+.66*ts[1:],.76*ts[:-1]+.24*ts[1:]]):
        hard=mid.perimeter(orig(t,rim));spec=dictionary(hard);cv=boxes.interpolate(t,ts,co)
        hardscan=mid.perimeter(orig(t,np.c_[np.zeros(541),np.arange(541)/541]));cache={}
        def base(p):
            k=(p.shape,np.ascontiguousarray(p).tobytes())
            if k not in cache:cache[k]=orig(t,p)
            return cache[k]
        if t==0 or t==1:
            wz=orig(t,np.c_[np.zeros(537),np.arange(537)/537])
            vv=np.random.default_rng(17).normal(size=cv.shape)*.02
            defect=np.max(abs(apply(wz,spec,vv)-wz))
            if defect>2.e-8:raise ArithmeticError(('the hard material seam changed',defect))
            X=base(q)[::max(1,len(q)//40),0];v=np.tile([.3,-.2,.8],(len(X),1));w=np.tile([-.1,.7,.2],(len(X),1));h=2.e-6
            d1=np.max(abs((scalar(X+h*v,spec)-scalar(X-h*v,spec))/(2*h)-scalar(X,spec,v)))
            d2=np.max(abs((scalar(X+h*w,spec,v)-scalar(X-h*w,spec,v))/(2*h)-scalar(X,spec,v,w)))
            if max(d1,d2)>3.e-6:raise ArithmeticError(('world jets failed centered gate',d1,d2))
        for candidate in res['independent']:
            def section(tt,p):return apply(base(p),spec,cv*candidate['gain'])
            y=section(t,q);row,_=old.measured(y,ref,q,t,section,contact,r,hardscan)
            candidate['rows'].append(row)
        loc.save(path,res)
    for v in res['independent']:
        print('ACTUAL FIFTH SPHERE WITH INDEPENDENT WORLD DIRECTIONS INSIDE AND OUTSIDE THE HARD CYLINDER',v['gain'],
              {k:max(a[k] for a in v['rows']) for k in keys},flush=True)
    return res
