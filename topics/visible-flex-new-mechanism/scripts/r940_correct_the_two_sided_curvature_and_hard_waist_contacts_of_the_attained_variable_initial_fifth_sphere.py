"""Correct the measured geometry of the changed fifth sphere at fixed attained initial metric."""
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, hstack, vstack, eye

import r940_release_the_true_initial_fifth_sphere_without_enlarging_its_diameter_by_supporting_plane_contractions_and_fit_every_time_against_its_induced_metric as previous

local, mid, sec = previous.local, previous.mid, previous.sec
keys = previous.keys


def restore(world, first, middle, axis, affine, nonlinear, initial, merit):
    shape, _, old = previous.recover(world,first,middle,axis,affine,nonlinear,merit)
    raw=json.loads(Path(initial).read_text())
    row=next(x for x in raw['independent'] if x['gain']==.2 and x['rows'] and x['rows'][0]['t']==0. and x['rows'][-1]['t']==1.)
    if old['gain']!=raw['spatial_parent'] or row['actual_initial_tensor_change']<.03:
        raise ArithmeticError('the genuine changed initial metric is required')
    coeff=np.array(raw['coefficients'])
    rim=np.c_[np.zeros(96),np.arange(96)/96]
    last=[None,None]
    def position(t,q):
        if t!=last[0]:
            last[:]=[t,previous.exterior_planes(shape(t,rim))]
        z=shape(t,q)
        return z+.2*np.einsum('i,ipjk->pjk',previous.temporal(t)@coeff,previous.field(z,last[1]))
    return position,row


def raw_basis(x,H,box):
    eye3=np.eye(3,dtype=int)
    b,sign=local.basis(x,H,box,[0,0,0])
    parity=np.stack((np.ones(len(x)),np.ones(len(x)),sign),axis=1)
    grad=np.stack([local.basis(x,H,box,d)[0] for d in eye3],axis=2)
    return b,parity,grad


def top(data,n=64):
    return np.argsort(data)[-min(n,len(data)):]


def cylinder_feet(x,N,hard,r):
    p,nc,height,_,_,_,_=hard
    result=[]
    for offset in range(0,len(x),48):
        xx=x[offset:offset+48];nn=N[offset:offset+48]
        dy=p[None,:,:]-xx[:,None,:2];D=np.sum(dy*dy,axis=2);A=np.einsum('ijd,id->ij',dy,nn[:,:2]);B=nn[:,2:3]
        l=-height-xx[:,2:3];u=height-xx[:,2:3];v=-A-np.copysign(np.hypot(A,B*np.sqrt(D)),A)
        v1=np.divide(v,B,out=np.full_like(A,np.inf),where=B!=0)
        v2=np.divide(-B*D,v,out=np.zeros_like(D),where=v!=0)
        cap=[np.broadcast_to(l,D.shape),np.broadcast_to(u,D.shape),np.clip(v1,l,u),np.clip(v2,l,u)]
        for kind,heights in [('cap',cap),('waist',[np.broadcast_to(np.clip(0.,l,u),D.shape)])]:
            vals=[]
            for zz in heights:
                num=A+B*zz if kind=='cap' else np.einsum('ijd,jd->ij',dy,nc)
                den=D+zz*zz
                vals.append(np.divide(2*r*num,den,out=np.zeros_like(den),where=den>1e-12))
            vals=np.stack(vals);count=vals.shape[2]
            ii=np.arange(len(xx));best=np.argmax(abs(vals.transpose(1,0,2)).reshape(len(xx),-1),axis=1)
            h,j=best//count,best%count
            yy=np.c_[p[j],xx[:,2]+np.stack(heights)[h,ii,j]]
            result.append((kind,ii+offset,yy,np.c_[nc[j],np.zeros(len(j))],vals[h,ii,j]))
    return result


def rows(z,ref,aux,hard,r,H,box,forced=None):
    T=z[:,1:3];x=z[:,0];N=aux['N']
    b,p,grad=raw_basis(x,H,box)
    def prod(i,s,v):
        return (s[:,:,None]*(v*p[i])[:,None,:]).reshape(len(i),-1)
    def dotgrad(i,v):return np.einsum('pki,pi->pk',grad[i],v)
    def bases(T,Y):
        W=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
        val,V=np.linalg.eigh(W@Y@W.swapaxes(1,2))
        return val,W.swapaxes(1,2)@V
    out=[];err=[];which=[]
    extra=np.array([] if forced is None else forced[0],dtype=int)
    def sites(x):return np.unique(np.r_[top(x),extra])
    def add(A,e,tag):
        out.append(csr_matrix(A));err.extend(e);which.extend([tag]*len(e))
    vals,vv=bases(ref[:,1:3],T@T.swapaxes(1,2))
    for k,sg in ((0,-1),(1,1)):
        e=sg*(vals[:,k]-1);i=sites(e)
        w=np.einsum('pi,pid->pd',vv[i,:,k],T[i])
        add(2*sg*prod(i,dotgrad(i,w),w),e[i],0)
    II=np.einsum('pkd,pd->pk',z[:,3:],N)[:,[0,1,1,2]].reshape(-1,2,2)
    cur,vec=bases(T,II);unit=np.eye(3,dtype=int)
    for k,sg in ((0,-1),(1,1)):
        e=r*sg*cur[:,k];i=sites(e)
        w=np.einsum('pi,pid->pd',vec[i,:,k],T[i]);hh=np.zeros_like(b[i])
        for l in range(3):
            for m in range(l+1):
                hh+=((1 if l==m else 2)*w[:,l]*w[:,m])[:,None]*local.basis(x[i],H,box,unit[l]+unit[m])[0]
        dv=prod(i,hh+cur[i,k,None]*dotgrad(i,N[i]),N[i])-2*cur[i,k,None]*prod(i,dotgrad(i,w),w)
        add(sg*r*dv,e[i],1)
    def contact(i,y,kind,nn):
        if len(i)==0:return
        d=y-x[i];sq=np.sum(d*d,axis=1);keep=sq>1e-10
        i,d,y,sq,nn=i[keep],d[keep],y[keep],sq[keep],nn[keep]
        if len(i)==0:return
        dx=b[i,:,None]*p[i,None,:]
        if kind=='surface':
            by,py,_=raw_basis(y,H,box)
            dy=by[:,:,None]*py[:,None,:]-dx
        else:dy=-dx
        val=2*r*np.einsum('pd,pd->p',d,nn)/sq
        if kind=='waist':
            linear=2*r*dy*nn[:,None,:]/sq[:,None,None]
        else:
            linear=2*r*(dy-dotgrad(i,d)[:,:,None]*p[i,None,:])*nn[:,None,:]/sq[:,None,None]
            linear+=val[:,None,None]*dotgrad(i,nn)[:,:,None]*(nn*p[i])[:,None,:]
        linear-=2*val[:,None,None]*dy*d[:,None,:]/sq[:,None,None]
        add((np.sign(val)[:,None,None]*linear).reshape(len(i),-1),abs(val),1)
    i=top(aux['dscore']);j=aux['endpoint'][i];y=x[j%len(x)].copy();y[j>=len(x),2]*=-1
    contact(i,y,'surface',N[i])
    if forced is not None:
        for src,dst,mirror in forced[1]:
            j=np.array([src]);p2=x[[dst]].copy()
            if mirror:p2[:,2]*=-1
            contact(j,p2,'surface',N[j])
        for kind,src,point,normal in forced[2]:
            j=np.array([src])
            contact(j,np.asarray(point)[None,:],kind,N[j] if kind=='cap' else np.asarray(normal)[None,:])
    groups=cylinder_feet(x,N,hard,r)
    for kind in ('cap','waist'):
        g=[row for row in groups if row[0]==kind]
        ii,yy,nn,val=(np.concatenate([v[k] for v in g]) for k in range(1,5))
        j=top(abs(val));i=ii[j]
        contact(i,yy[j],kind,nn[j] if kind=='waist' else N[i])
    return vstack(out).tocsr(),np.array(err),np.array(which)


def solve(model,box,gram_limit):
    A,c,kind=model;n=A.shape[1]
    cap=.46/(2*np.sqrt(3*np.sum(1/np.square(box[2:]))))
    # Geometry owns its own slack. A larger Gram violation cannot hide a
    # normal contact, as in a single unscaled minimax epigraph.
    C=hstack((A,-csr_matrix((kind==0)[:,None],dtype=float),-csr_matrix((kind==1)[:,None],dtype=float),csr_matrix((len(c),n)))).tocsr()
    I=eye(n);zeros=csr_matrix((n,2))
    A=vstack((C,hstack((I,zeros,-I)),hstack((-I,zeros,-I)))).tocsr()
    ub=np.r_[np.where(kind==0,gram_limit,.972)-c,np.zeros(2*n)]
    rhs=np.r_[np.zeros(n),2.5,6.,np.full(n,.002)]
    sol=linprog(rhs,A_ub=A,b_ub=ub,bounds=[(-cap,cap)]*n+[(0,None)]*2+[(0,cap)]*n,method='highs')
    if not sol.success:raise ArithmeticError(sol.message)
    return sol.x[:n].reshape(-1,3),sol.x[n:n+2].tolist()


def labels(row):
    p=row['material_feet']
    return [*p[:4],p[5],*p[6]]


def measured(z,ref,q,t,actual,contact,r,hard):
    zero=lambda a:(0.,{'material':[0.,0.]})
    pk,a=sec.contact(z,ref,r,zero,q,t,actual,contact)
    cyl,i=mid.cylinder_ratio(z[:,0],a['N'],hard,r);gap,h,k=mid.cylinder_test(z,a['N'],hard,r)
    j=int(np.argmax(a['dscore']));other=int(a['endpoint'][j])
    row=dict(t=float(t),gram=float(pk[0]),focal=float(pk[1]),ordinary=float(pk[2]),cylinder=cyl,
             all_angle_deficit=gap,hard_focal=k,material_feet=[q[np.argmax(a['gram_error'])].tolist(),
             q[np.argmax(a['focal'])].tolist(),q[j].tolist(),q[other%len(q)].tolist(),bool(other>=len(q)),q[i].tolist(),[q[u].tolist() for u in h]])
    return row,a


def run(world,first,middle,axis,affine,nonlinear,initial,grid,contact,r,folder,merit):
    orig,old=restore(world,first,middle,axis,affine,nonlinear,initial,merit)
    hot=[max(old['rows'],key=lambda x:x[k]) for k in keys]
    base_labels=[p for row in hot for p in labels(row)]
    times=np.unique(np.r_[np.linspace(0,1,11),[x['t'] for x in hot]])
    data=json.loads(Path(nonlinear).read_text());box=data['box']
    folder=Path(folder);folder.mkdir(parents=True,exist_ok=True)
    out=folder/'separated-focal-and-hard-contact-correctors-on-the-changed-fifth-initial-metric.json'
    obj=dict(initial_parent=.2,box=box,knots=times.tolist(),controls=[],exchange=[],independent=[])
    rim=np.c_[np.zeros(197),np.arange(197)/197]
    for t in times:
        hard=mid.perimeter(orig(t,rim));H=hard[2];q=sec.canonical(grid(16,33,.445,base_labels))
        ref=orig(0.,q);z=orig(t,q);row,aux=measured(z,ref,q,t,orig,contact,r,hard)
        if t==0:
            co=np.zeros((144,3));obj['exchange'].append(dict(initial=row))
            print('FIXED ACTUALLY CHANGED INITIAL FIFTH SURFACE',row,flush=True)
        else:
            model=rows(z,ref,aux,hard,r,H,box)
            co,slack=solve(model,box,.572)
            def proposal(s,p):return local.world(s,p,orig,co,box,H)
            extra=sec.canonical(grid(21,45,.801,base_labels));re=orig(0.,extra)
            Z=proposal(t,extra)
            trial,aux_trial=measured(Z,re,extra,t,proposal,contact,r,hard)
            actual_cylinder=[]
            for kind in ('cap','waist'):
                hits=[z for z in cylinder_feet(Z[:,0],aux_trial['N'],hard,r) if z[0]==kind]
                dots=np.concatenate([z[4] for z in hits]);idx=np.concatenate([z[1] for z in hits])
                pts=np.concatenate([z[2] for z in hits]);ns=np.concatenate([z[3] for z in hits])
                for h in top(abs(dots),8):
                    actual_cylinder.append((kind,extra[idx[h]].tolist(),pts[h].tolist(),ns[h].tolist()))
            selected=top(aux_trial['dscore'],12)
            ordinary=[(extra[u].tolist(),extra[aux_trial['endpoint'][u]%len(extra)].tolist(),bool(aux_trial['endpoint'][u]>=len(extra))) for u in selected]
            extra_src=labels(trial)+[v[1] for v in actual_cylinder]+[p for a,b,_ in ordinary for p in (a,b)]
            # Put independently located rejections back into the same finite LP.
            mult=sec.canonical(np.r_[q,np.array(extra_src)]);zz=orig(t,mult);re=orig(0.,mult)
            _,au=measured(zz,re,mult,t,orig,contact,r,hard)
            def index(point):
                d=mult-np.asarray(point);d[:,1]-=np.rint(d[:,1]);k=np.argmin(np.sum(d*d,axis=1))
                if np.max(abs(d[k]))>2e-9:raise ArithmeticError('lost independent contact')
                return int(k)
            forced=([index(p) for p in extra_src],[(index(a),index(b),m) for a,b,m in ordinary],
                    [(kind,index(p),y,n) for kind,p,y,n in actual_cylinder])
            newmodel=rows(zz,re,au,hard,r,H,box,forced)
            joined=(vstack((model[0],newmodel[0])),np.r_[model[1],newmodel[1]],np.r_[model[2],newmodel[2]])
            co,slack2=solve(joined,box,.572)
            obj['exchange'].append(dict(t=float(t),old=row,proposal=trial,slack=slack,second=slack2))
        obj['controls'].append(co.tolist());local.save(out,obj)
    C=np.array(obj['controls']);q=sec.canonical(grid(26,55,.653,base_labels))
    ref=orig(0.,q);rim=np.c_[np.zeros(513),np.arange(513)/513]
    for g in (0.,.125,.25,.5,.75,1.):obj['independent'].append(dict(gain=g,rows=[]))
    for t in np.unique(np.r_[times,.33*times[:-1]+.67*times[1:],.73*times[:-1]+.27*times[1:]]):
        hard=mid.perimeter(orig(t,rim));H=hard[2];i=np.clip(np.searchsorted(times,t,side='right')-1,0,len(times)-2)
        f=(t-times[i])/(times[i+1]-times[i]);co=(1-f)*C[i]+f*C[i+1];cache={}
        def base(s,p):
            key=(s,p.shape,np.ascontiguousarray(p).tobytes())
            if key not in cache:cache[key]=orig(s,p)
            return cache[key]
        for item in obj['independent']:
            def actual(s,p):return local.world(s,p,base,co*item['gain'],box,H)
            row,_=measured(actual(t,q),ref,q,t,actual,contact,r,hard);item['rows'].append(row)
        local.save(out,obj)
    for item in obj['independent']:
        print('FIFTH CHANGED INITIAL METRIC WITH SEPARATE CURVATURE AND CYLINDER LIMITS',item['gain'],{k:max(s[k] for s in item['rows']) for k in keys},flush=True)
    return obj
