"""Change the attained Hu cap with one finite field, simultaneously testing its two signed witnesses and registered Gram."""
from pathlib import Path
import json
import sys

import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation

import r940_average_actual_rotated_material_longitudes_of_the_returned_hu_world_with_a_fixed_positive_kernel as angular

import r940_test_all_global_rigid_poses_on_the_returned_hu_cap_by_true_antipodal_mark_quadratics as whole_pose

disks=angular.disks
shared=disks.shared


def recover(parent,make,rad):
    previous=json.loads(next(parent.rglob('positive-averages-of-the-attained-moving-hu-longitudes-and-their-own-initial-metrics.json')).read_text())
    if len(previous['independent'])<2:raise ValueError('the completed independent Hu fields are required')
    def score(field):
        p=angular.peaks(field['sections']);signed=field['sections'][-1]['signed']
        return np.log1p(p['gram'])+.60*np.log1p(p['focal'])+.32*np.log1p(p['ordinary'])+5.0*max(0.,.810777-min(signed))
    candidates=[q for q in previous['independent'] if q['parameters'][0]]
    chosen=min(candidates,key=score)
    base,tags,knots,_=angular.recover(parent,make,rad)
    width,turn,amp,inner,outer=chosen['parameters']
    def world(n,nu,r,times,first=1.):
        z,r=base(n,nu,r,times);w=angular.weight(r,inner,outer)
        for t,y in z.items():
            z[t]=angular.combine(y,angular.difference(y,r,nu,width,turn),r,nu,w,amp*(first+(1-first)*t*t*(3-2*t)))
        return z,r
    return world,tags,knots,chosen


def parameters():
    units=np.eye(3);rows=[]
    for band in (0,1):
        for axis in range(3):
            for sign in (-1.,1.):
                rows.append((band,0,(sign*.42*units[axis]).tolist(),[0.,0.,0.]))
                rows.append((band,0,[0.,0.,0.],(sign*.21*units[axis]).tolist()))
        for shift in (-9,-4,4,9):
            rows.append((band,shift,[0.,0.,float(-2*np.pi*shift/64)],[0.,0.,0.]))
    return rows


def delta(z,r,nu,t,p):
    band,shift,axis,translation=p
    if nu%64:raise ValueError('literal translate absent')
    Q=Rotation.from_rotvec(axis).as_matrix()
    rr=z.reshape(6,len(r),nu,3)
    d=np.roll(rr,-shift*(nu//64),axis=2)@Q.T-rr
    d[0]+=np.asarray(translation)
    w=angular.weight(r,.17 if band==0 else .45,.64 if band==0 else .90)
    return angular.combine(np.zeros_like(z),d,r,nu,w,t*t*(3-2*t))


def build(z,r,nu,t,p,coeff):
    y=z.copy()
    for q,v in zip(p,coeff):
        if abs(v)>1e-13:y+=v*delta(z,r,nu,t,q)
    return y


def top(values,count=9):
    k=min(len(values),count)
    return np.argpartition(values,-k)[-k:]


def coframe(T):
    return np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))


def linearize(z,ref,r,nu,t,rad,flag,params):
    T=z[1:3].transpose(1,0,2);X=z[0];g=T@T.swapaxes(1,2)
    W=coframe(T);W0=coframe(ref[1:3].transpose(1,0,2))
    n=flag*np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    B=np.einsum('qik,ik->iq',z[3:],n)[:,[0,1,1,2]].reshape(-1,2,2)
    grad_normal=np.linalg.solve(g,T)
    val,vec=np.linalg.eigh(W0@g@W0.swapaxes(1,2))
    curv,u=np.linalg.eigh(W@B@W.swapaxes(1,2))
    choices=[]
    def add(kind,q,v=None,sign=1,foot=None):
        i=top(q)
        choices.append((kind,i,q[i],None if v is None else v[i],sign,foot))
    for k,sg in ((0,-1),(1,1)):
        v=np.einsum('qji,qj->qi',W0,vec[:,:,k])
        add('gram',sg*(val[:,k]-1),v,sg)
    for k in (0,1):
        v=np.einsum('qji,qj->qi',W,u[:,:,k])
        add('focal',rad*abs(curv[:,k]),v,k)
    tree=cKDTree(X)
    theta=np.arange(128)*2*np.pi/128
    circle=np.vstack([np.c_[disks.prev.PORT*np.cos(theta),disks.prev.PORT*np.sin(theta),np.full(len(theta),h)] for h in (-disks.prev.H,disks.prev.H)])
    for kind,other in (('ordinary',X),('opposite',-X),('rim',circle)):
        tr=tree if kind=='ordinary' else cKDTree(other)
        _,jj=tr.query(X,k=6)
        d=other[jj]-X[:,None,:];dd=np.sum(d*d,axis=2)
        ratio=np.divide(2*rad*abs(np.einsum('pki,pi->pk',d,n)),dd,out=np.zeros_like(dd),where=dd>1e-16)
        col=np.argmax(ratio,axis=1);idx=jj[np.arange(len(X)),col]
        add(kind,ratio[np.arange(len(X)),col],foot=(idx,other))
    mats=[];ids=[];bases=[];fields=[delta(z,r,nu,t,p) for p in params]
    for kind,i,base,v,sg,foot in choices:
        H=z[3:,i,:];Ti=T[i];ni=n[i]
        if v is not None:
            Tv=np.einsum('pi,pij->pj',v,Ti)
            vv=np.stack((v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2),axis=1)
            Hvv=np.einsum('pk,kpj->pj',vv,H)
        if foot is not None:
            j=foot[0][i];d=foot[1][j]-X[i];d2=np.sum(d*d,axis=1)
            dot=np.sum(ni*d,axis=1)
        col=[]
        for D in fields:
            DT=D[1:3,i].transpose(1,0,2)
            dn=-np.einsum('pij,pj,pik->pk',DT,ni,grad_normal[i])
            if v is not None:
                dTv=np.einsum('pi,pij->pj',v,DT)
                dG=2*np.sum(Tv*dTv,axis=1)
                if kind=='gram':der=sg*dG
                else:
                    dHvv=np.einsum('pk,kpj->pj',vv,D[3:,i])
                    k=curv[i,sg]
                    der=rad*np.sign(k)*(np.sum(dn*Hvv+ni*dHvv,axis=1)-k*dG)
            else:
                dj=-D[0,i].copy()
                if kind=='ordinary':dj+=D[0,j]
                if kind=='opposite':dj-=D[0,j]
                den=np.maximum(1e-16,d2)
                der=2*rad*np.sign(dot)*(np.sum(dn*d+ni*dj,axis=1)/den-2*dot*np.sum(d*dj,axis=1)/den**2)
            col.append(der)
        mats.extend(np.stack(col,axis=1));bases.extend(base);ids.extend([kind]*len(i))
        if not hasattr(linearize,'audited'):
            # Evaluate each retained signed contact directly from the two true position jets.
            ctest=np.cos(np.arange(len(fields))*.61+.28)/len(fields)
            V=np.einsum('a,aqpj->qpj',ctest,fields)
            def true_values(e):
                p=z+e*V;T1=p[1:3,i].transpose(1,0,2)
                N1=flag*np.cross(T1[:,0],T1[:,1]);N1/=np.linalg.norm(N1,axis=1)[:,None]
                if v is not None:
                    v1=np.einsum('pi,pij->pj',v,T1);den=np.sum(v1*v1,axis=1)
                    if kind=='gram':return sg*(den-1.)
                    bv=np.einsum('pq,qpj->pj',vv,p[3:,i])
                    return rad*np.abs(np.sum(bv*N1,axis=1)/den)
                ds=-p[0,i].copy()
                if kind=='ordinary':ds+=p[0,j]
                elif kind=='opposite':ds-=p[0,j]
                else:ds+=foot[1][j]
                return 2*rad*abs(np.sum(ds*N1,axis=1))/np.maximum(1e-16,np.sum(ds*ds,axis=1))
            h=2e-5
            est=(true_values(h)-true_values(-h))/(2*h)
            analytic=np.stack(col,axis=1)@ctest
            err=np.max(abs(est-analytic)/(1+abs(analytic)))
            print('HU SIGNED FIELD DERIVATIVE',kind,int(sg),float(err),flush=True)
            if err>5e-4:raise ArithmeticError(('registered spatial load derivative',kind,err))
    linearize.audited=True
    return np.array(mats),np.asarray(bases),np.array(ids)


def marked(z0,z1,r,nu,ps):
    x,y=shared.marks(z0[0],z1[0])
    D=np.stack([np.vstack((delta(z1,r,nu,1.,p)[0],np.zeros((len(x)-len(z0[0]),3)))) for p in ps])
    return x,y,D


def pose(x,y,w,sign):
    u,_,v=np.linalg.svd((w[:,None]*y).T@x)
    return (u*np.array([1.,1.,sign*np.linalg.det(u@v)]))@v


def constraints(x,y,D,w,sg,c):
    trial=y+np.einsum('c,cpj->pj',c,D)
    R=pose(x,trial,w,sg);d=y-x@R.T
    return w@np.sum(d*d,axis=1),2*np.einsum('p,pj,cpj->c',w,d,D)


def select(A,b,kind,x,y,D,trust,penalty):
    lim={k:max(.04,float(b[kind==k].max())) for k in set(kind)}
    scale=np.array([lim[k] for k in kind]);target=np.array([1. if k in ('focal','ordinary','opposite','rim') else 0. for k in kind])
    factor=np.array([1. if k=='gram' else .55 for k in kind]);M=(A/scale[:,None])*factor[:,None]
    rows=np.c_[M,-np.ones(len(b))];rhs=-(b-target)/scale*factor
    n=len(D);c=np.zeros(n);ws=[shared.make_weights(x,y,sg,48) for sg in (1,-1)]
    cost=np.r_[np.full(n,.002),1.]
    poses={}
    if penalty>10:
        for sg in (1,-1):
            abc=whole_pose.coefficients(x,y,sg);ids=whole_pose.select_bank(abc,.34)
            witness,_,_=whole_pose.solve_pose(abc,ids,.40)
            poses[sg]=[np.zeros(3),witness,*(np.eye(3)*.20),*(-np.eye(3)*.20)]
    for iteration in range(8 if poses else 20):
        extra=[];bounds=[]
        for sg,w in zip((1,-1),ws):
            if not poses:
                s,ds=constraints(x,y,D,w,sg,c)
                extra.append(np.r_[-penalty*ds,-1.]);bounds.append(penalty*(s-.810777**2))
                continue
            X=x.copy();X[:,2]*=sg;trial=y+np.einsum('a,apj->pj',c,D)
            if iteration:
                abc=whole_pose.coefficients(x,trial,sg);ids=whole_pose.select_bank(abc,.34)
                weakest,_,_=whole_pose.solve_pose(abc,ids,.40)
                poses[sg]=[weakest]
            for h in poses[sg]:
                RX=X+2*(np.cross(h,X)+np.cross(h,np.cross(h,X)))/(1+h@h)
                sq=np.sum((trial-RX)**2,axis=1);j=int(np.argmax(sq))
                diff=y[j]-RX[j]
                ds=2*(D[:,j]@diff);s=diff@diff
                extra.append(np.r_[-penalty*ds,-1.]);bounds.append(penalty*(s-.810777**2))
        rows=np.vstack((rows,extra));rhs=np.r_[rhs,bounds]
        answer=linprog(cost,A_ub=np.vstack((rows,np.r_[np.ones(n),0.])),b_ub=np.r_[rhs,trust],
                       bounds=[(0.,trust)]*n+[(None,None)],method='highs')
        if not answer.success:raise ArithmeticError(answer.message)
        cc=answer.x[:-1]
        if np.max(abs(cc-c))<1e-11:break
        c=cc
    return answer.x[:-1],float(answer.x[-1])


def run(settings,parent,make,geom,saved):
    rad=settings['tube'];world,tags,knots,chosen=recover(parent,make,rad);ps=parameters();flag=settings['flag']
    centers=np.array([v[0] for v in tags]);ranges=np.array(settings['Plate'].SPANS).ravel()
    hot=[max(chosen['sections'],key=lambda row:row[k])['t'] for k in ('gram','focal','ordinary','opposite','rim')]
    times=np.unique(np.r_[0.,.25,.5,.75,1.,hot])
    rwork=np.unique(np.r_[saved,centers,ranges,np.linspace(.002,1.058,61)])
    evaluated=[]
    for gain in (0.,.32,.70,1.):
        z,r=world(111,64,rwork,[0.,.5,1.],gain)
        pre=[]
        for t,Z in z.items():
            rr=disks.measures(Z,z[0.],r,64,rad,flag,t==1.);rr['t']=float(t);pre.append(rr)
        pk=angular.peaks(pre);gap=max(0.,pre[-1]['forced']-pre[0]['positive_area'])
        merit=np.log1p(pk['gram'])+.5*np.log1p(pk['focal'])+.25*np.log1p(pk['ordinary'])+5*max(0.,.810777-min(pre[-1]['signed']))+4.0*gap
        evaluated.append(dict(gain=gain,sections=pre,merit=float(merit)))
        print('ACTUAL INITIAL HU FILTER RELEASE',gain,pk,pre[0]['positive_area'],pre[-1]['signed'],flush=True)
    first=min(evaluated,key=lambda row:row['merit'])['gain']
    z,r=world(119,64,rwork,times,first)
    payload={'parent':chosen['parameters'],'initial_gain':first,'initial_worlds':evaluated,'fields':ps,'fits':[],'independent':[]}
    out=settings['out']/'hu-signed-rigid-witness-and-full-shape-on-the-attained-angular-world.json'
    def save():
        tmp=out.with_suffix('.partial');tmp.write_text(json.dumps(payload,separators=(',',':')));tmp.replace(out)
    data=[linearize(y,z[0.],r,64,t,rad,flag,ps) for t,y in z.items() if t>0]
    A,b,kind=(np.concatenate(a) for a in zip(*data));x,y,D=marked(z[0.],z[1.],r,64,ps)
    def audit(z,r,nu,co):
        rows=[]
        for t,Y in z.items():
            new=build(Y,r,nu,t,ps,co)
            m=disks.measures(new,z[0.],r,nu,rad,flag,t==1.);m['t']=float(t);rows.append(m)
        return rows
    coeff=[]
    for trust in (.16,.40,.73):
        for penalty in (3.,14.,60.):
            co,lp=select(A,b,kind,x,y,D,trust,penalty)
            if any(np.max(abs(co-x0))<1e-9 for x0 in coeff):continue
            coeff.append(co);rows=audit(z,r,64,co)
            payload['fits'].append(dict(coefficients=co.tolist(),trust=trust,penalty=penalty,lp=lp,sections=rows));save()
            print('TRUE ASYMMETRIC HU LOAD AND TWO ROTATION SIGNS',trust,penalty,angular.peaks(rows),rows[-1]['signed'],flush=True)
    del D,z
    nonzero=[p for p in payload['fits'] if sum(p['coefficients'])>1e-9]
    selected=[np.zeros(len(ps)).tolist()]
    if nonzero:
        for k in ('gram','focal','ordinary'):
            obj=min(nonzero,key=lambda u:angular.peaks(u['sections'])[k]);selected.append(obj['coefficients'])
        selected.append(max(nonzero,key=lambda u:min(u['sections'][-1]['signed']))['coefficients'])
    rt=np.unique(np.r_[saved,centers,ranges,np.linspace(.00107,1.059,103)])
    ft=np.unique(np.r_[times,knots,.43*knots[:-1]+.57*knots[1:]])
    z,r=world(203,192,rt,ft,first)
    for co in dict.fromkeys(map(tuple,selected)):
        rows=audit(z,r,192,co)
        end=build(z[1.],r,192,1.,ps,co)
        xx,yy=shared.marks(z[0.][0],end[0]);rg=[whole_pose.evaluate(xx,yy,sign) for sign in (1,-1)]
        payload['independent'].append(dict(coefficients=co,sections=rows,rigid_pose_windows=rg));save()
        print('ALL RIGID POSES OF THE MEASURED HU CAP',[(a['sign'],a['grid_upper'],a['decision'],a['near_optimum']) for a in rg],flush=True)
        print('INDEPENDENT WHOLE HU SIGNED LOAD',sum(co),angular.peaks(rows),rows[0]['positive_area'],rows[-1]['signed'],flush=True)


if __name__=='__main__':
    p=Path(sys.argv[-1])
    def start(c):
        c['capture_complete_material_jets']=True
        return disks.actual.run(c,p,continuation=run)
    disks.actual.world.main(sys.argv[1:-1],experiment=start)
