"""Change the actual paired Hu caps at independent time knots, including their common reference section."""
from pathlib import Path
import json
import sys

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,block_diag,eye,hstack,vstack
from scipy.spatial import cKDTree

import r940_move_the_filtered_hu_cap_with_a_shared_signed_rigid_motion_witness_and_both_actual_principal_curvatures as old

angular=old.angular
disks=old.disks
shared=old.shared
TIME=np.array([0.,.24,.53,.79,1.])


def clock(t):
    i=np.clip(np.searchsorted(TIME,t,side='right')-1,0,len(TIME)-2);f=(t-TIME[i])/(TIME[i+1]-TIME[i]);f=f*f*(3-2*f)
    b=np.zeros(len(TIME));b[i]=1-f;b[i+1]=f
    return b


def basis(r,nu):
    t=2*np.pi*np.arange(nu)/nu;A=[np.ones(nu)];D=[np.zeros(nu)];DD=[np.zeros(nu)]
    for k in range(1,5):
        a=np.cos(k*t);b=np.sin(k*t)
        A.extend([a,b]);D.extend([-k*b,k*a]);DD.extend([-k*k*a,-k*k*b])
    ang=np.array(A).T;der=np.array(D).T;dd=np.array(DD).T
    out=[[] for _ in range(6)]
    for m,h in ((.158,.127),(.34,.227),(.56,.31),(.76,.255),(.914,.129)):
        s=(r-m)/h;p=np.maximum(1-s*s,0.)
        b=p**4;d=-8*s*p**3/h;d2=(-8*p**3+48*s*s*p**2)/h**2
        for branch,(v,col) in enumerate(((b,ang),(d,ang),(b,der),(d2,ang),(d,der),(b,dd))):
            out[branch].append((v[:,None,None]*col[None,:,:]).reshape(len(r)*nu,-1))
    return np.stack([np.column_stack(rows) for rows in out])


def restore(parent,make,rad):
    name='hu-signed-rigid-witness-and-full-shape-on-the-attained-angular-world.json'
    F=json.loads(next(parent.rglob(name)).read_text())
    base,sites,knots,chosen=old.recover(parent,make,rad);first=F['initial_gain'];ps=F['fields']
    if not F['independent']:raise ValueError('the genuinely assessed signed loads are required')
    def merit(m):
        v=angular.peaks(m['sections']);s=m['sections'][-1]['signed']
        return np.log1p(v['gram'])+.6*np.log1p(v['focal'])+.32*np.log1p(v['ordinary'])+4.*max(0.,.810777-min(s))
    end=max(F['independent'],key=lambda v:min(v['sections'][-1]['signed']));coeff=end['coefficients']
    def world(n,nu,r,times):
        z,r=base(n,nu,r,times,first)
        for t,y in z.items():z[t]=old.build(y,r,nu,t,ps,coeff)
        return z,r
    return world,sites,knots,end


def registered_world(z,P,t,C):
    v=np.einsum('k,kcd->cd',clock(t),C)
    return z+P@v


def station_rows(z,ref,P,t,rad,flag,nu,count):
    T=z[1:3].transpose(1,0,2);T0=ref[1:3].transpose(1,0,2)
    W=old.coframe(T);W0=old.coframe(T0);N=flag*np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    G=T@T.swapaxes(1,2);B=np.einsum('qpj,pj->pq',z[3:],N)[:,[0,1,1,2]].reshape(-1,2,2)
    ev,evv=np.linalg.eigh(W0@G@W0.swapaxes(1,2));kap,kdir=np.linalg.eigh(W@B@W.swapaxes(1,2))
    tvec=clock(t);tinitial=clock(0.);mats=[];rhs=[];kinds=[]
    def add(D,src,targ,kind,zero=None):
        block=tvec[:,None,None,None]*D[None]
        if zero is not None:block+=tinitial[:,None,None,None]*zero[None]
        mats.extend(block.transpose(1,0,2,3).reshape(len(src),-1));rhs.extend(src-targ);kinds.extend([kind]*len(src))
    check=0.<t<1. and not hasattr(station_rows,'checked')
    if check:
        pattern=np.sin(np.arange(len(TIME)*P.shape[2]*3)*.621).reshape(len(TIME),P.shape[2],3)*.009
        d0=P@np.einsum('k,kcd->cd',tinitial,pattern);d1=P@np.einsum('k,kcd->cd',tvec,pattern);small=8e-6
    for axis,sg in ((0,-1),(1,1)):
        values=sg*(ev[:,axis]-1);i=old.top(values,count)
        v=np.einsum('pji,pj->pi',W0[i],evv[i,:,axis]);pv=np.einsum('kpc,pk->pc',P[1:3,i],v)
        u=np.einsum('pi,pij->pj',v,T[i]);u0=np.einsum('pi,pij->pj',v,T0[i])
        add(2*sg*pv[:,:,None]*u[:,None],values[i],0.,'gram',-2*sg*ev[i,axis,None,None]*pv[:,:,None]*u0[:,None])
        if check:
            def true_g(step):
                a=np.einsum('pk,kpj->pj',v,(z+step*d1)[1:3,i]);b=np.einsum('pk,kpj->pj',v,(ref+step*d0)[1:3,i])
                return sg*(np.sum(a*a,axis=1)/np.sum(b*b,axis=1)-1)
            fd=(true_g(small)-true_g(-small))/(2*small);computed=np.asarray(mats[-len(i):])@pattern.ravel()
            err=np.max(abs(fd-computed)/(1+abs(fd)))
            if err>2e-6:raise ArithmeticError(('joint registered reference derivative',err))
            print('HU INDEPENDENT INITIAL AND TEMPORAL GRAM DERIVATIVE',sg,err,flush=True)
    invT=np.linalg.solve(G,T)
    for axis in (0,1):
        val=rad*abs(kap[:,axis]);i=old.top(val,count);v=np.einsum('pji,pj->pi',W[i],kdir[i,:,axis])
        k=kap[i,axis];pv=np.einsum('kpc,pk->pc',P[1:3,i],v);vv=np.c_[v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2]
        tangent=np.einsum('pi,pij->pj',v,T[i]);H=np.einsum('pk,kpj->pj',vv,z[3:,i])
        V=np.einsum('pkj,pj->pk',invT[i],H)
        pvv=np.einsum('kpc,pk->pc',P[3:,i],vv)-np.einsum('kpc,pk->pc',P[1:3,i],V)
        grad=rad*np.sign(k)[:,None,None]*(pvv[:,:,None]*N[i,None,:]-2*k[:,None,None]*pv[:,:,None]*tangent[:,None,:])
        add(grad,val[i],1.,'focal')
    X=z[0];ang=2*np.pi*np.arange(192)/192
    rim=np.vstack([np.c_[disks.prev.PORT*np.cos(ang),disks.prev.PORT*np.sin(ang),np.full(len(ang),h)] for h in (-disks.prev.H,disks.prev.H)])
    for kind,other in (('ordinary',X),('opposite',-X),('rim',rim)):
        _,jj=cKDTree(other).query(X,k=7);d=other[jj]-X[:,None];d2=np.sum(d*d,axis=2)
        ns=np.einsum('pki,pi->pk',d,N);vals=np.divide(2*rad*abs(ns),d2,out=np.zeros_like(d2),where=d2>1e-16)
        ix=vals.argmax(1);v=vals[np.arange(len(X)),ix];i=old.top(v,count);j=jj[i,ix[i]]
        ds=d[i,ix[i]];den=d2[i,ix[i]];dot=ns[i,ix[i]];dg=np.einsum('pkj,pj->pk',invT[i],ds)
        shift=-P[0,i].copy()
        if kind=='ordinary':shift+=P[0,j]
        elif kind=='opposite':shift-=P[0,j]
        base=shift-np.einsum('kpc,pk->pc',P[1:3,i],dg)
        grad=2*rad*np.sign(dot)[:,None,None]*(base[:,:,None]*N[i,None,:]/den[:,None,None]-
                     2*(dot/den**2)[:,None,None]*shift[:,:,None]*ds[:,None,:])
        add(grad,v[i],1.,kind)
    if check:station_rows.checked=True
    return np.stack(mats),np.asarray(rhs),np.array(kinds)


def pose_rows(z,P,nvar,mode):
    x,y=shared.marks(z[0.][0],z[1.][0]);far=np.zeros((len(x)-len(z[0.][0]),P.shape[2]));B=np.vstack((P[0],far));out=[];debts=[]
    for sign in (1,-1):
        X=x.copy();X[:,2]*=sign;abc=old.whole_pose.coefficients(x,y,sign);ix=old.whole_pose.select_bank(abc,.34)
        target,_,_=old.whole_pose.solve_pose(abc,ix,.40)
        for p in [target,np.zeros(3),*(np.eye(3)*.19),*(-np.eye(3)*.19)]:
            angle=np.linalg.norm(p)
            S=old.Rotation.from_rotvec(2*np.arctan(angle)*p/angle).as_matrix() if angle else np.eye(3)
            R=S@np.diag([1.,1.,sign]);rot=x@R.T;d=y-rot;sq=np.sum(d*d,axis=1);i=int(np.argmax(sq))
            W=np.zeros((len(TIME),P.shape[2],3));W[-1]=2*B[i,:,None]*d[i];W[0]=-2*B[i,:,None]*(d[i]@R)
            out.append(-mode*W.ravel());debts.append(mode*(.810777**2-sq[i]))
    return np.asarray(out),np.asarray(debts)


def propose(z,P,r,nu,C,rad,flag,trust,macro):
    current={t:registered_world(y,P,t,C) for t,y in z.items()}
    data=[station_rows(y,current[0.],P,t,rad,flag,nu,10) for t,y in current.items()]
    A,b,ty=(np.concatenate(a) for a in zip(*data));scales=dict(gram=1.,focal=.67,ordinary=.62,opposite=.65,rim=1.)
    weight=np.array([scales[a] for a in ty]);A*=weight[:,None];b*=weight
    ap,bp=pose_rows(current,P,C.size,macro)
    A=np.vstack((A,ap));b=np.r_[b,bp];n=C.size
    robust=hstack((csr_matrix(A),csr_matrix((len(A),n)),-np.ones((len(A),1))))
    pos=hstack((eye(n),-eye(n),csr_matrix((n,1))));neg=hstack((-eye(n),-eye(n),csr_matrix((n,1))))
    tk=block_diag([np.ones((1,C.shape[1]*3))]*len(TIME))
    lim=hstack((csr_matrix((len(TIME),n)),tk,csr_matrix((len(TIME),1))))
    eq=vstack((robust,pos,neg,lim),format='csr')
    cost=np.r_[np.zeros(n),np.full(n,.008),1.]
    rhs=np.r_[-b,np.zeros(2*n),np.r_[min(trust,.022),np.full(len(TIME)-1,trust)]]
    bounds=[(None,None)]*n+[(0.,None)]*n+[(None,None)]
    x,y=shared.marks(current[0.][0],current[1.][0]);ps=np.vstack((P[0],np.zeros((len(x)-len(P[0]),P.shape[2]))))
    record=[]
    for sign in (1,-1):
        w=shared.make_weights(x,y,sign,84);idx=np.flatnonzero(w>0.)
        record.append((sign,w[idx],x[idx],y[idx],ps[idx],shared.signed_rms(x,y,sign,w)))
    for advance in (.007,.003,0.,-.001):
        E=eq;D=rhs;step=np.zeros_like(C);cert=False
        for k in range(24):
            cuts=[];bb=[];cert=k>0
            for sg,w,X,Y,S,orig in record:
                goal=min(.8111,orig+advance)
                dx=S@step[0];dy=S@step[-1]
                cross=(w[:,None]*Y).T@X+(w[:,None]*dy).T@X+(w[:,None]*Y).T@dx
                U,_,V=np.linalg.svd(cross);R=(U*np.array([1.,1.,sg*np.linalg.det(U@V)]))@V
                residual=Y-X@R.T;squared=float(w@np.sum(residual**2,axis=1))
                grad=np.zeros_like(C);grad[-1]=2*S.T@(w[:,None]*residual);grad[0]=-2*S.T@(w[:,None]*(residual@R))
                value=squared+np.sum(grad*step)
                if value<goal**2-2e-8 or k==0:
                    cuts.append(np.r_[-grad.ravel(),np.zeros(n+1)]);bb.append(squared-goal**2);cert=False
            if cert:break
            E=vstack((E,csr_matrix(cuts)),format='csr');D=np.r_[D,bb]
            body=linprog(cost,A_ub=E,b_ub=D,bounds=bounds,method='highs')
            if not body.success:break
            step=body.x[:n].reshape(C.shape)
        if cert:return step,float(body.x[-1])
    return np.zeros_like(C),float(max(b))


def run(settings,parent,make,geom,saved):
    rad=settings['tube'];flag=settings['flag'];scene,tags,knots,prior=restore(parent,make,rad)
    hot=[max(prior['sections'],key=lambda row:row[k])['t'] for k in ('gram','focal','ordinary','opposite','rim')]
    times=np.unique(np.r_[TIME,hot]);cent=np.array([v[0] for v in tags]);ranges=np.array(settings['Plate'].SPANS).ravel()
    path=settings['out']/'independent-time-cartesian-hu-field-coefficients-and-their-shared-initial-metric.json'
    payload=dict(parent=prior['coefficients'],knots=TIME.tolist(),steps=[],independent=[])
    def save():
        tmp=path.with_suffix('.partial');tmp.write_text(json.dumps(payload,separators=(',',':')));tmp.replace(path)
    def audit(z,P,r,n,C):
        ref=registered_world(z[0.],P,0.,C);rows=[]
        for t,Y in z.items():
            k=disks.measures(registered_world(Y,P,t,C),ref,r,n,rad,flag,t==1.);k['t']=float(t);rows.append(k)
        return rows
    def merit(rows):
        v=angular.peaks(rows);s=rows[-1]['signed'];area=max(0.,rows[-1]['forced']-rows[0]['positive_area'])
        return v['gram']+.75*max(0.,v['focal']-1)+.45*max(0.,v['ordinary']-1)+.25*max(0.,v['opposite']-1)+12*max(0.,.810777-min(s))+2*area
    rr=np.unique(np.r_[cent,ranges,saved,np.linspace(.0014,1.058,68)]);z,r=scene(129,64,rr,times);P=basis(r,64)
    C=np.zeros((len(TIME),P.shape[2],3));best=merit(audit(z,P,r,64,C));attained=[C.copy()]
    for step,(trust,macro) in enumerate(((.037,18.),(.045,45.),(.036,11.),(.053,32.),(.040,65.),(.034,14.))):
        d,lp=propose(z,P,r,64,C,rad,flag,trust,macro);cases=[]
        for f in (1.,.5,.25,.08):
            cc=C+f*d
            if np.sum(abs(cc[0]))>.022:continue
            rows=audit(z,P,r,64,cc);cases.append((merit(rows),f,cc,rows))
        if not cases:continue
        value,f,cc,rows=min(cases,key=lambda q:q[0]);ok=value<best-1e-8
        payload['steps'].append(dict(step=step,accepted=bool(ok),gain=f,coefficients=cc.tolist(),peak=angular.peaks(rows),
                                     sections=rows,lp=lp,merit=value));save()
        print('INDEPENDENT TIME-KNOT HU CARTESIAN STEP',step,ok,f,value,angular.peaks(rows),rows[-1]['signed'],flush=True)
        if ok:C=cc;best=value;attained.append(cc.copy())
        if not np.any(d):continue
    fine=np.unique(np.r_[rr,np.linspace(.00111,1.059,101)]);tt=np.unique(np.r_[times,knots,.47*knots[:-1]+.53*knots[1:]])
    z,r=scene(211,192,fine,tt);P=basis(r,192)
    for cc in [attained[0],attained[-1]]:
        if len(payload['independent']) and not np.any(cc):break
        rows=audit(z,P,r,192,cc);xx,yy=shared.marks(registered_world(z[0.],P,0.,cc)[0],registered_world(z[1.],P,1.,cc)[0])
        poses=[old.whole_pose.evaluate(xx,yy,sg) for sg in (1,-1)]
        payload['independent'].append(dict(coefficients=cc.tolist(),sections=rows,poses=poses,merit=merit(rows)));save()
        print('INDEPENDENT REFINED HU FULL TIME-KNOT FIELD',np.linalg.norm(cc),angular.peaks(rows),rows[0]['positive_area'],
              rows[-1]['signed'],[(v['grid_upper'],v['decision']) for v in poses],flush=True)


if __name__=='__main__':
    p=Path(sys.argv[-1])
    def start(c):
        c['capture_complete_material_jets']=True
        return disks.actual.run(c,p,continuation=run)
    disks.actual.world.main(sys.argv[1:-1],experiment=start)
