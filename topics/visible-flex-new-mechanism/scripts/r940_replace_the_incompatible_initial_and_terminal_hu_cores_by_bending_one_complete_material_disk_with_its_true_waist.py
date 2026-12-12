"""Bend a complete common material disk, and fit its initial and later transition fields jointly."""
from pathlib import Path
import json
import sys

import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation
from numpy.polynomial.legendre import leggauss

import r940_reorient_the_actual_large_hu_cores_by_a_full_rigid_pose_using_opposite_rolling_balls_and_an_independent_annular_displacement as old

core,shared,broad,net=old.core,old.shared,old.broad,old.net
ab,weight=leggauss(18)
ab=(1+ab)/2
weight=weight/2


def curve(mat,p,frame):
    # Natural Cartesian material coordinates; both handednesses of the actual
    # rim parameter are allowed by the fixed orthogonal calibration frame.
    e=np.array([np.cos(p[6]),np.sin(p[6])]);b=np.array([-e[1],e[0]])
    xx=mat@e;yy=mat@b;x=xx[0]
    kk,cc=p[7:9]
    arg=x[:,None]*ab
    theta=kk*arg+cc*arg**2
    first=x*(np.cos(theta)@weight);height=x*(np.sin(theta)@weight)
    th=kk*x+cc*x*x;cs=np.cos(th);sn=np.sin(th);rate=kk+2*cc*x
    xyz=np.empty((*xx.shape,3))
    xyz[0,:,:2]=first[:,None]*e+yy[0,:,None]*b
    xyz[0,:,2]=height
    for i in range(1,6):
        xyz[i,:,:2]=(cs*xx[i])[:,None]*e+yy[i,:,None]*b
        xyz[i,:,2]=sn*xx[i]
    for i,(a,c) in enumerate(((1,1),(1,2),(2,2)),3):
        q=rate*xx[a]*xx[c]
        xyz[i,:,:2]-=(sn*q)[:,None]*e;xyz[i,:,2]+=cs*q
    out=xyz@frame.T@Rotation.from_rotvec(p[:3]).as_matrix().T
    out[0]+=np.array([0.,0.,.315])+p[3:6]
    return out


def blend(z,mat,w,p,frame):
    cap=curve(mat,p,frame);d=cap-z
    value=z+w[0][None,:,None]*d
    value[1]+=w[1][:,None]*d[0]
    value[3]+=2*w[1][:,None]*d[1]+w[2][:,None]*d[0]
    value[4]+=w[1][:,None]*d[2]
    return value


def eval_rows(y,ref,edges,hard,tube,ii,ifoc,im,iw):
    T=ref[1:3].transpose(1,0,2);LG=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    normal,metric,cur=old.shapes(y,LG)
    i,j=edges.T;N=len(y[0])
    def positions(z):return np.r_[z[0],-z[0],hard,-hard]
    X=positions(ref);Y=positions(y);d=Y[j]-Y[i]
    length=np.linalg.norm(d,axis=1);before=np.linalg.norm(X[j]-X[i],axis=1)
    s=length**2
    ordinary=(2*tube*np.abs(np.einsum('pd,pd->p',d,normal[i]))-s)/np.maximum(.035**2,s)
    kap=np.sqrt(1.000001/.999999)
    lower=2*.27*np.sin(np.minimum(np.pi/2,before/(2*.27*kap)))
    # Above the threshold 2r no upper constraint is inferred from this chord.
    hi=np.full(len(s),np.inf);short=before<.54
    hi[short]=.54*kap*np.arcsin(before[short]/.54)
    hardfac=j>=2*N;nn=np.r_[normal,-normal]
    a=i[~hardfac];b=j[~hardfac];dd=d[~hardfac]
    ball=np.concatenate([1-np.linalg.norm(dd-sign*tube*(nn[b]+normal[a]),axis=1)/(2*tube) for sign in (-1.,1.)])
    x,z=shared.marks(ref[0,im],y[0,im])
    signs=np.array([shared.signed_rms(x,z,sg,u) for sg,u in zip((1,-1),iw)])
    return np.r_[.48*np.maximum(0.,abs(metric[ii]-1.)-.10).ravel(),.98*np.maximum(0.,tube*abs(cur[ifoc])-.91).ravel(),
                 1.4*np.maximum(0.,ordinary-.965),2.2*np.maximum(0.,(lower-length)/.27),
                 1.4*np.maximum(0.,(length-hi)/.27),1.35*np.maximum(0.,ball)],signs


def clock(t,knots,co):
    k=int(np.clip(np.searchsorted(knots,t)-1,0,len(knots)-2));s=(t-knots[k])/(knots[k+1]-knots[k])
    return (1-s)*co[k]+s*co[k+1]


def run(c,folder,make,geometry,saved):
    native,orb,disks,_=core.restore(c,folder,make)
    raw=json.loads(next(folder.rglob('changed-hu-caps-from-the-opposite-label-chord-and-moving-entire-core.json')).read_text())
    previous=json.loads(next(folder.rglob('full-rigid-hu-core-and-independent-annular-displacement-after-the-two-real-opposite-feet.json')).read_text())
    tested=[q for q in previous['independent'] if q['sections'] and q['sections'][-1]['t']==1.]
    if len(tested)!=8 or min(q['sections'][-1]['freely_placed_entire_annulus']['true_lower_ratio'] for q in tested)<1.09:raise ArithmeticError('the eight cut-off core poses did not match the actual input')
    if min(q['sections'][0]['focal'] for q in tested)<2.50:raise ArithmeticError('the measured initial curvature obstruction was lost')
    # Start from the saved small-core field with the best complete geometric
    # price, including its actual (possibly nonzero) rigid correction.
    parent=min(tested,key=lambda q:max(core.plane.parent_law.peaks(q['sections'])[v] for v in ('focal','ordinary','opposite','rim')))
    choice=raw['choices'][parent['choice']];fit=next(f for f in previous['fits'] if f['choice']==parent['choice'])
    origco=parent['gain']*np.array(fit['coefficients']);origknots=np.array(previous['knots']);S=int(abs(orb[0]))
    mid=max(1,int(round(S/2)))/S;knots=np.array([0.,mid,1.])
    if mid>=1.:raise ArithmeticError('the moving Hu material needs an intermediate true section')
    m=192;cases=[(.48,.965),(.68,1.025),(.79,1.025)]
    rad=np.unique(np.r_[np.linspace(.004,1.058,95),np.linspace(.014,1.054,28),np.asarray(cases).ravel(),
                        choice['radii'],raw['witness']['radii'],saved,core.reg.rad,np.asarray(c['Plate'].SPANS).ravel(),
                        [s['radius'] for s in disks]])
    rad=rad[(rad>.001)&(rad<1.0599)]
    native0=native(rad,m,179,0.);old_cache={}
    def restored(t):
        t=float(t)
        if t not in old_cache:
            z=native0 if t==0. else native(rad,m,179,t)
            base=broad.transport(z,native0,rad,m,t,choice)
            old_cache[t]=old.apply(base,rad,m,choice['radii'],clock(t,origknots,origco))
        return old_cache[t]
    start=restored(0.);mat=core.avg.repair.cartesian(rad,m);rr=np.repeat(rad,m)
    ring=np.flatnonzero(rr==rad[-1]);U,_,V=np.linalg.svd(start[0,ring,:2].T@mat[0,ring,:2])
    frame=np.eye(3);frame[:2,:2]=U@V
    tube=max(float(c['tube']),.270259);out=c['out']/'bending-one-whole-common-material-disk-through-a-changed-initial-hu-sphere.json'
    result=dict(parent_choice=int(parent['choice']),parent_gain=parent['gain'],knots=knots.tolist(),frame=frame.tolist(),tube=tube,models=[])
    limit=np.array([1.28,1.28,1.28,.69,.69,.55,2.9,2.7,1.35]);active=np.ones((3,9),dtype=bool);active[0,3:6]=False
    times=np.unique(np.rint(3*S*np.r_[np.linspace(0,1,15),knots]).astype(int))/(3*S)
    def controls(v):
        co=np.zeros((3,9));co[active]=v;return co
    def largest(v,k):
        n=min(k,len(v));return np.argpartition(v,len(v)-n)[-n:]
    for ncase,(a,b) in enumerate(cases):
        W=np.repeat(np.array(broad.cutoff(rad,a,b)),m,axis=1)
        co=np.zeros((3,9))
        # Initialize the actual moving straight disk close to the inherited
        # moving cap in the inner half. Its circle and contact jets still have
        # to satisfy the new static first form and all tube/mark tests.
        ids=np.flatnonzero(rr<=.8*a)[::13]
        for j,t in enumerate(knots[1:],1):
            base=restored(t)[0,ids];xy=curve(mat[:,ids],co[j],frame)[0]
            xm=xy.mean(0);ym=base.mean(0);P,_,Q=np.linalg.svd((base-ym).T@(xy-xm))
            rot=(P*np.array([1.,1.,np.linalg.det(P@Q)]))@Q
            co[j,:3]=np.clip(Rotation.from_matrix(rot).as_rotvec(),-1.,1.)
            co[j,3:6]=np.clip(ym-(rot@(xm-[0,0,.315])+[0,0,.315]),-.45,.45)
        trial=dict(radii=[a,b],prescribed_disk_diameter=2*a,steps=[],independent=[])
        result['models'].append(trial)
        initial_parameters=co.copy()
        for turn,(nr,na) in enumerate(((12,16),(19,24),(24,32))):
            ir=np.unique(np.r_[np.linspace(0,len(rad)-1,nr).astype(int),np.searchsorted(rad,[a,b])]);it=np.arange(na)*(m//na)
            idx=(ir[:,None]*m+(it[None,:]+turn)%m).ravel();r=rad[ir];M=mat[:,idx];w=W[:,idx]
            bas=[restored(t)[:,idx] for t in knots];current=[blend(z,M,w,p,frame) for z,p in zip(bas,co)]
            site=[]
            for j,z in enumerate(current):
                T=current[0][1:3].transpose(1,0,2);L=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
                NN,eg,cc=old.shapes(z,L);pair,hard=old.edges(z[0],z,tube);i,k=pair.T
                allpos=np.r_[z[0],-z[0],hard,-hard];dx=allpos[k]-allpos[i];ss=np.sum(dx*dx,axis=1)
                val=2*tube*abs(np.einsum('pd,pd->p',dx,NN[i]))/np.maximum(1.e-15,ss)
                N=len(z[0]);bad=np.unique(np.r_[largest(val,80),largest(np.where(k>=N,val,-1.),55),
                                              largest(np.where(k>=2*N,val,-1.),52)])
                im=np.arange(0,N,max(1,N//85));x,y=shared.marks(current[0][0,im],z[0,im]);weights=[shared.make_weights(x,y,sg,24) for sg in (1,-1)]
                site.append((pair[bad],hard,largest(np.max(abs(eg-1),axis=1),55),largest(np.max(abs(cc),axis=1),60),im,weights))
            def loads(v):
                pp=controls(v);yy=[blend(z,M,w,p,frame) for z,p in zip(bas,pp)]
                residual=[]
                for j,z in enumerate(yy):
                    pair,h,ii,ic,im,iw=site[j];res,sign=eval_rows(z,yy[0],pair,h,tube,ii,ic,im,iw)
                    residual.extend((res,18*np.maximum(0.,.812*knots[j]**2*(3-2*knots[j])-sign)))
                # A finite-step barrier applies to the actual core curvatures.
                residual.append(3*np.maximum(0.,tube*(abs(pp[:,7])+2*a*abs(pp[:,8]))-.94))
                residual.append(.06*(pp[0]+pp[2]-2*pp[1]))
                return np.concatenate(residual)
            v=co[active];bound=np.broadcast_to(limit,(3,9))[active]
            least=least_squares(loads,v,bounds=(-bound,bound),max_nfev=16,x_scale='jac',ftol=1.e-5,xtol=2.e-5)
            val0=loads(v);val1=loads(least.x);co=controls(least.x);trial['steps'].append([float(val0@val0),float(val1@val1)])
            trial['controls']=co.tolist();core.reg.save(out,result)
        for gain in (0.,.5,1.):
            par=initial_parameters+gain*(co-initial_parameters)
            alt=dict(gain=gain,coefficients=par.tolist(),sections=[])
            trial['independent'].append(alt);ref=blend(start,mat,W,par[0],frame)
            hard=shared.marks(ref[0,:1],ref[0,:1])[0][1:-32]
            graph=net.network(ref,rad,m,a,hard)
            for t in times:
                y=blend(restored(t),mat,W,clock(t,knots,par),frame)
                row=core.plane.parent_law.ang.aligned.inspect(y,ref,rad,m,c['flag'],tube,t==1.)
                T=ref[1:3,:, :].transpose(1,0,2);ix=np.flatnonzero(rr<=a);G0=T[ix]@T[ix].swapaxes(1,2);L=np.linalg.inv(np.linalg.cholesky(G0));T1=y[1:3,ix].transpose(1,0,2)
                row['full_common_disk_error']=float(np.max(abs(np.linalg.eigvalsh(L@T1@T1.swapaxes(1,2)@L.swapaxes(1,2))-1)))
                if row['full_common_disk_error']>2.e-11:raise ArithmeticError(('lost the common exact inner disk',row['full_common_disk_error']))
                pick=np.arange(0,len(y[0]),max(1,len(y[0])//1050));x,Y=shared.marks(ref[0,pick],y[0,pick])
                row['signed_lower']=[shared.signed_rms(x,Y,sg,shared.make_weights(x,Y,sg,26)) for sg in (1,-1)];row['t']=float(t)
                if t==1.:
                    stats=net.solve(graph,y,34);v=stats['certificate']
                    row['free_annulus']=[v['lower'],v['upper'],stats['heuristic_upper']]
                alt['sections'].append(row)
                core.reg.save(out,result)
            print('BOTH NEW HU ENDS, COMMON WHOLE BENT DISK, AND FREE UNKNOWN ANNULUS',ncase,gain,
                  core.plane.parent_law.peaks(alt['sections']), 'INITIAL',core.plane.parent_law.peaks(alt['sections'][:1]),
                  'SIGNED',max(min(s['signed_lower']) for s in alt['sections']),'NETWORK',alt['sections'][-1]['free_annulus'],flush=True)


if __name__=='__main__':
    folder=Path(sys.argv[-1])
    def start(c):
        c['capture_complete_material_jets']=True
        return core.plane.parent_law.ang.aligned.disks.actual.run(c,folder,continuation=run)
    core.plane.parent_law.ang.aligned.disks.actual.world.main(sys.argv[1:-1],experiment=start)
