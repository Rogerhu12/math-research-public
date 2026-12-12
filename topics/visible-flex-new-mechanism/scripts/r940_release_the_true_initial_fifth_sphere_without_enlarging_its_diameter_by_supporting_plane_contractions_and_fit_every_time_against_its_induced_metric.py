"""Change the attained fifth sphere's initial metric while retaining its diameter bound and hard macro witnesses."""
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
import r940_repair_the_fifth_sphere_affine_metric_witnesses_by_a_three_coordinate_world_field_that_fixes_its_whole_hard_cylinder as local

aff=local.affine
mid=local.mid
sec=local.sec
keys=('gram','focal','ordinary','cylinder','all_angle_deficit','hard_focal')


def score_rows(row):
    z=row['rows']
    return max(v['gram'] for v in z)+1.6*max(0.,max(max(v[k] for k in keys[1:4]) for v in z)-1)+3*max(0.,max(v['all_angle_deficit'] for v in z))


def recover(world,first,middle,axis,affine_report,nonlinear,score):
    ax,_,_=aff.restore(world,first,middle,axis,score)
    j=json.loads(Path(nonlinear).read_text());parent_id=j['parent']
    affine_rows=json.loads(Path(affine_report).read_text())['independent']
    w=next(x for x in affine_rows if x['focal_cap']==parent_id and x['rows'] and x['rows'][-1]['t']==1.)
    tk=np.array(w['knots']);P=np.array(w['symmetric_metric'])
    def broad(t,q):return ax(t,q)@np.linalg.cholesky(aff.matrix(aff.interpolate(t,tk,P)))
    a=min((x for x in j['independent'] if x['rows'] and x['rows'][-1]['t']==1.),key=score_rows)
    ck=np.array(j['knots']);co=np.asarray(j['controls']);box=j['box']
    def shape(t,q):
        i=np.clip(np.searchsorted(ck,t,side='right')-1,0,len(ck)-2);u=(t-ck[i])/(ck[i+1]-ck[i])
        cv=a['gain']*((1-u)*co[i]+u*co[i+1]);H=broad(t,np.zeros((1,2)))[0,0,2]
        return local.world(t,q,broad,cv,box,H)
    return shape,w,a


def exterior_planes(z):
    p,nn,H,edge,ss,_,_=mid.perimeter(z);next_normal=np.roll(nn,-1,axis=0)
    tangent=nn[:,::-1]*np.array([-1.,1.])
    divisor=np.sum(tangent*next_normal,axis=1)
    if min(abs(divisor))<1e-6:raise ArithmeticError('singular adjacent support lines')
    vertex=p+tangent*(np.sum(edge*next_normal,axis=1)/divisor)[:,None]
    result=[]
    for tilt,phase in ((.12,.17),(.34,.39),(.60,.14)):
        for a in np.arange(7)*2*np.pi/7+phase:
            n=np.array([tilt*np.cos(a),tilt*np.sin(a),np.sqrt(1-tilt**2)])
            handle=np.max(vertex@n[:2])+n[2]*H+1e-7
            for width,margin in ((.20,.0),(.39,.035)):
                result.append((n,handle+margin,width))
    return result


def field(z,planes):
    fields=[]
    for n,b,w in planes:
        v=np.zeros_like(z)
        for mirror in (1.,-1.):
            d=n*np.array([1.,1.,mirror]);u=(z[:,0]@d-b)/w;x=np.clip(u,0.,1.)
            # f''=[4x(1-x)]^3, positive and at most one. Its primitive is
            # constant from x=1 on. The first two derivatives vanish on the hard body.
            f1=64*w*(x**4/4-3*x**5/5+x**6/2-x**7/7)
            f2=(4*x*(1-x))**3
            f3=192*x*x*(1-x)**2*(1-2*x)/w
            a=z[:,1:]@d
            amp=np.empty((len(z),6));amp[:,0]=f1;amp[:,1:]=f2[:,None]*a
            amp[:,3]+=f3*a[:,0]**2;amp[:,4]+=f3*a[:,0]*a[:,1];amp[:,5]+=f3*a[:,1]**2
            v-=amp[:,:,None]*d
        fields.append(v)
    return np.asarray(fields)


def temporal(t):
    return np.array([(1-t)**2,2*t*(1-t),t*t])


def load_rows(z,ref,D,D0,r,t,aux):
    T=z[:,1:3];T0=ref[:,1:3];G=T@T.swapaxes(1,2);G0=T0@T0.swapaxes(1,2)
    A=np.linalg.inv(np.linalg.cholesky(G));A0=np.linalg.inv(np.linalg.cholesky(G0))
    n=aux['N'];rows=[];values=[];clock=temporal(t)
    def add(d,d0,v):
        arr=d[:,None,:]*clock[None,:,None]
        if d0 is not None:arr[:,0]+=d0
        rows.extend(arr.reshape(len(v),-1));values.extend(v)
    def top(a):
        return np.argsort(a)[-min(15,len(a)):]
    lam,U=np.linalg.eigh(A0@G@A0.swapaxes(1,2))
    def dg(d,T,v,i):
        return 2*np.einsum('pi,cpij,pj->pc',v,d[:,i,1:3],np.einsum('pi,pij->pj',v,T[i]))
    for sg,k in ((1,1),(-1,0)):
        e=sg*(lam[:,k]-1);i=top(e);v=np.einsum('pji,pj->pi',A0[i],U[i,:,k])
        add(sg*dg(D,T,v,i),-sg*lam[i,k,None]*dg(D0,T0,v,i),e[i])
    II=np.einsum('pkd,pd->pk',z[:,3:],n)[:,[0,1,1,2]].reshape(-1,2,2);cur,V=np.linalg.eigh(A@II@A.swapaxes(1,2))
    dual=np.linalg.solve(G,T)
    for k in range(2):
        e=r*abs(cur[:,k]);i=top(e);v=np.einsum('pji,pj->pi',A[i],V[i,:,k])
        vv=np.c_[v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2]
        orig=np.einsum('pj,pjd->pd',vv,z[i,3:]);tan=np.einsum('pjd,pd->pj',dual[i],orig)
        ret=np.einsum('pj,cpjd->cpd',vv,D[:,i,3:])-np.einsum('pj,cpjd->cpd',tan,D[:,i,1:3])
        dk=np.einsum('cpd,pd->pc',ret,n[i])-cur[i,k,None]*dg(D,T,v,i)
        add(1.6*r*np.sign(cur[i,k,None])*dk,None,1.6*(e[i]-1))
    order=aux['endpoint'];i=top(aux['dscore']);j=order[i];parity=np.ones((len(j),3));parity[j>=len(z),2]=-1
    y=z[j%len(z),0]*parity;d=y-z[i,0];sq=np.sum(d*d,axis=1);ok=sq>4e-8
    if ok.any():
        j=j[ok];i=i[ok];p=parity[ok];d=d[ok];sq=sq[ok]
        dy=D[:,j%len(z),0]*p[None,:,:]-D[:,i,0];tangent=np.einsum('pid,pd->pi',dual[i],d)
        off=dy-np.einsum('pi,cpid->cpd',tangent,D[:,i,1:3]);dot=np.sum(d*n[i],axis=1)
        ds=2*r*np.sign(dot)[:,None]*(np.einsum('cpd,pd->pc',off,n[i])/sq[:,None]-
                 2*(dot/sq**2)[:,None]*np.einsum('cpd,pd->pc',dy,d))
        add(1.6*ds,None,1.6*(2*r*abs(dot)/sq-1))
    return np.array(rows),np.array(values)


def check_joint_metric(z,ref,D,D0):
    rng=np.random.default_rng(48113);a=rng.normal(size=len(D))/len(D);b=rng.normal(size=len(D))/len(D)
    U=z[:,1:3];U0=ref[:,1:3];d=np.einsum('c,cpjd->pjd',a,D[:,:,1:3]);d0=np.einsum('c,cpjd->pjd',b,D0[:,:,1:3])
    def spectrum(T,M):
        w=np.linalg.inv(np.linalg.cholesky(M@M.swapaxes(1,2)))
        return np.linalg.eigh(w@(T@T.swapaxes(1,2))@w.swapaxes(1,2)),w
    (eig,V),w=spectrum(U,U0);keep=(eig[:,1]-eig[:,0])>.02
    if not keep.any():raise ArithmeticError('no simple generalized eigenvalues for the joint derivative')
    v=np.einsum('pji,pj->pi',w,V[:,:,1]);q=np.einsum('pi,pid->pd',v,U);q0=np.einsum('pi,pid->pd',v,U0)
    exact=2*(np.einsum('pd,pid,pi->p',q,d,v)-eig[:,1]*np.einsum('pd,pid,pi->p',q0,d0,v))
    h=8e-6
    plus=spectrum(U+h*d,U0+h*d0)[0][0][:,1];minus=spectrum(U-h*d,U0-h*d0)[0][0][:,1]
    e=float(np.max((abs((plus-minus)/(2*h)-exact)/(1+abs(exact)))[keep]))
    if e>2e-7:raise ArithmeticError(('joint physical numerator and actual initial denominator derivative',e))
    return e


def solve(rows,vals,n):
    A=np.vstack(rows);b=np.concatenate(vals);m=3*n
    # All three time controls have 2 sum|a| <= .72. At t=0 the potential is convex.
    I=np.eye(m);G=np.repeat(np.eye(3),n,axis=1)
    B=np.vstack((np.c_[A,np.zeros((len(b),m)),-np.ones(len(b))],
                 np.c_[I,-I,np.zeros(m)],np.c_[-I,-I,np.zeros(m)],
                 np.c_[np.zeros_like(G),2*G,np.zeros(3)]))
    rhs=np.r_[-b,np.zeros(2*m),np.full(3,.72)]
    bounds=[(0.,.10)]*n+[(-.10,.10)]*(2*n)+[(0.,.10)]*m+[(0.,None)]
    sol=linprog(np.r_[np.zeros(m),np.full(m,2e-5),1.],A_ub=B,b_ub=rhs,bounds=bounds,method='highs')
    if not sol.success:raise ArithmeticError(sol.message)
    return sol.x[:m].reshape(3,n)


def run(world,first,middle,axis,affine_report,nonlinear,grid,cylinder,contact,r,folder,times,score):
    orig,affrow,old=recover(world,first,middle,axis,affine_report,nonlinear,score)
    hot=[max(old['rows'],key=lambda q:q[k]) for k in keys];labels=[]
    for row in hot:
        p=row['material_feet'];labels.extend([*p[:4],p[5],*p[6]])
    times=np.unique(np.r_[times,[v['t'] for v in hot]])
    q=sec.canonical(grid(16,35,.329,labels));rim=np.c_[np.zeros(96),np.arange(96)/96]
    p0=exterior_planes(orig(0.,rim));ref=orig(0.,q);D0=field(ref,p0);rows=[];vals=[]
    for t in times:
        z=orig(t,q);p=exterior_planes(orig(t,rim));D=field(z,p)
        _,aux=sec.contact(z,ref,r,cylinder(t,q),q,t,orig,contact)
        a,b=load_rows(z,ref,D,D0,r,t,aux);rows.append(a);vals.append(b)
        if t==1.:print('TRUE CHANGING INITIAL METRIC DERIVATIVE',check_joint_metric(z,ref,D,D0),flush=True)
    co=solve(rows,vals,len(p0));folder=Path(folder);folder.mkdir(parents=True,exist_ok=True)
    out=folder/'true-nonexpanding-initial-fifth-sphere-and-its-full-time-supporting-plane-physical-metrics.json'
    obj=dict(affine_parent=affrow['focal_cap'],spatial_parent=old['gain'],coefficients=co.tolist(),independent=[])
    q=sec.canonical(grid(25,53,.713,labels));fine=np.c_[np.zeros(508),np.arange(508)/508]
    gains=(0.,.2,.5,.8,1.);initial=orig(0.,q);rr=field(initial,p0)
    refs=[initial+g*np.einsum('i,ipjk->pjk',co[0],rr) for g in gains]
    S=initial[:,1:3];W=np.linalg.inv(np.linalg.cholesky(S@S.swapaxes(1,2)))
    for g,ref_new in zip(gains,refs):
        S=W@ref_new[:,1:3]
        err=float(np.max(abs(np.linalg.eigvalsh(S@S.swapaxes(1,2))-1)))
        obj['independent'].append(dict(gain=g,actual_initial_tensor_change=err,rows=[]))
    tt=np.unique(np.r_[times,.37*times[:-1]+.63*times[1:],.8*times[:-1]+.2*times[1:]])
    for t in tt:
        planes=exterior_planes(orig(t,rim));hard=mid.perimeter(orig(t,fine));cv=temporal(t)@co;cache={}
        def actual(s,qq,g):
            if s!=t:raise ArithmeticError('unexpected physical time')
            key=(qq.shape,np.ascontiguousarray(qq).tobytes())
            if key not in cache:
                z=orig(t,qq);cache[key]=(z,np.einsum('i,ipjk->pjk',cv,field(z,planes)))
            z,v=cache[key];return z+g*v
        zero=lambda zz:(0.,{'material':[0.,0.]})
        for row,g,reference in zip(obj['independent'],gains,refs):
            def deform(s,qq):return actual(s,qq,g)
            z=deform(t,q);pk,a=sec.contact(z,reference,r,zero,q,t,deform,contact)
            cyl,i=mid.cylinder_ratio(z[:,0],a['N'],hard,r);gap,hs,k0=mid.cylinder_test(z,a['N'],hard,r)
            j=int(np.argmax(a['dscore']));other=int(a['endpoint'][j]);N=len(q)
            row['rows'].append(dict(t=float(t),gram=float(pk[0]),focal=float(pk[1]),ordinary=float(pk[2]),cylinder=cyl,
                         all_angle_deficit=gap,hard_focal=k0,material_feet=[q[np.argmax(a['gram_error'])].tolist(),
                         q[np.argmax(a['focal'])].tolist(),q[j].tolist(),q[other%N].tolist(),bool(other>=N),q[i].tolist(),[q[u].tolist() for u in hs]]))
        local.save(out,obj)
    for row in obj['independent']:
        print('CHANGED FIFTH INITIAL SURFACE AND ITS ACTUAL INDUCED COMPARISON METRIC',row['gain'],
              row['actual_initial_tensor_change'],2*np.sum(abs(row['gain']*co[0])),{k:max(v[k] for v in row['rows']) for k in keys},flush=True)
    return obj
