"""Predict a single physical graph from the registered radial metric and test actual complete-disk prices."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.interpolate import CubicSpline
from joined_material import member
from signed_fitted_height import BLOCKS
from curved_material_quadratic import make_rows
from curved_green_stress import cov,apply,dot,new_price,independent_adjoint
from whole_round_green import stable_sech
from complete_soft_height import missing_fields
from global_height_inclusion import vertical_work
from tilted_height_world import ROT,Speed,pack,changed
from ray_graph_world import Functions,source_frame,geodesic,mat_frame,physical,spectrum,ray_six,graph_metric,forced_height,A


class Replay:
    radius=.07
    def __init__(self,area,tensor):
        self.area,self.A=area,tensor;self.pos=0
    def tensors(self,k,x,t):
        j=self.pos;self.pos+=len(x)
        return self.A[j:self.pos],self.area[j:self.pos],[0.,0.,0.]


def rows_for(lv,area,Ainv):
    replay=Replay(area,Ainv)
    z=make_rows(replay,lv['angles'],[(k,lv[k]) for k in BLOCKS[:8]],3)
    if len(area)!=replay.pos:raise ArithmeticError('incomplete material metric bank')
    return z[:4]


def chunked(P,fn,chunk=18000):
    return np.concatenate([fn(P[i:i+chunk]) for i in range(0,len(P),chunk)])


def actual(level,fun,c):
    area,Ainv=graph_metric(level['X'],level['D'],fun,c)
    rows,n,waist,tail=rows_for(level,area,Ainv)
    u,p=missing_fields(rows,n,waist,tail,level['green'],level['test'])
    adj,J=independent_adjoint(rows,n,waist,u,p)
    return J,u,p,adj


def load_pressure(level,P,bodycoords,angles,old,c0,d0,out,tag):
    X,D,err=mat_frame(P,level)
    Drot=D@ROT.T;u=level['u'];v=level['v']
    pu=old.values(u,c0)[1];pv=old.values(v,c0)[1]
    Drot[:,:,1]*=pu[:,None];Drot[:,:,2]*=pv[:,None]
    D=Drot@ROT
    W=chunked(P,lambda x:pack(changed(geodesic(x),old,c0)))
    X=W[:,:3]@ROT
    ar=np.linalg.norm(np.cross(D[:,0],D[:,1]),axis=1);G=D@D.transpose(0,2,1);Ai=ar[:,None,None]*np.linalg.inv(G)
    rows,n,waist,tail=rows_for(level,ar,Ai)
    u,p=missing_fields(rows,n,waist,tail,level['green'],level['test'])
    adj,J=independent_adjoint(rows,n,waist,u,p)
    values=[];speed=[];weights=[]
    for ids,T,B,w,g,area in rows:
        dv=cov(B,u,ids);values.append((u[ids]@T.T).ravel())
        speed.append(np.sqrt(dot(dv,apply(g,dv))/area).ravel());weights.append((area*w).ravel())
    y=np.concatenate(values);z=np.concatenate(speed);mass=np.concatenate(weights)
    # Each of the three contractions is an evaluation of the same complete material stress.
    one=np.ones(len(ar));U=np.column_stack((one,np.zeros(len(ar))));V=U[:,::-1]
    mu=[vertical_work(rows,dict(E=q),one,u,p,adj) for q in (U,V,U+V)]
    S=np.empty_like(G);S[:,0,0]=mu[0]/2;S[:,1,1]=mu[1]/2
    S[:,0,1]=S[:,1,0]=(mu[2]-mu[0]-mu[1])/4
    dire=2*np.einsum('nij,nij->n',S,(D*A)@D.transpose(0,2,1))
    beta=np.einsum('nki,ni->nk',D,X*A)
    gvec=2*np.einsum('nki,nkl,nl->ni',D,S,beta)
    # A volume dilation in all spatial directions must have derivative 2J.
    trace=2*np.einsum('nij,nij->',S,G)
    if abs(trace-2*J)>2e-8:raise ArithmeticError(('complete stress dilation audit',trace,2*J))
    lv=dict(level,X=X,D=D,area=ar,A=Ai,green=u,test=p,adjoint=adj,price=np.asarray(J),value=y,speed=z,mass=mass,
            work_value=dire,work_gradient=gvec,registered=bodycoords)
    np.savez_compressed(out/f'accepted-mirror-sphere-whole-Green-field-and-scalar-flow-stress-{tag}.npz',**lv)
    print('ACTUAL_MIRRORED_PARENT_MATERIAL_FRAME_AND_GLOBAL_SHAPE_STRESS',tag,len(ar),err,J,float(trace-2*J),flush=True)
    return lv,W


def radial_predictor(lv,P,fun):
    u=lv['value'];w=lv['mass'];logfactor=2*(np.log(stable_sech(u))+np.log(lv['speed']))
    if not np.all(np.isfinite(logfactor)):raise ArithmeticError('singular sampled Green material factor')
    # A provisional one-variable target is estimated on the richer grid. The physical trial must still solve its own Green problems.
    edges=np.linspace(0,10,54);j=np.clip(np.digitize(u,edges)-1,0,len(edges)-2)
    totals=np.bincount(j,weights=w,minlength=len(edges)-1);keep=totals>1e-16
    centers=np.bincount(j,weights=w*u,minlength=len(edges)-1)[keep]/totals[keep]
    values=-np.bincount(j,weights=w*logfactor,minlength=len(edges)-1)[keep]/totals[keep]
    if len(centers)<8 or np.min(np.diff(centers))<=0:raise ArithmeticError('unresolved actual Green levels')
    rad=CubicSpline(centers,values,bc_type='natural')
    target=rad(np.clip(u,centers[0],centers[-1]))+logfactor
    h,e=forced_height(P,np.exp(np.clip(target,-.16,.16)))
    D=fun.design(lv['X']);q=w/w.sum();K=(D*q[:,None]).T@D
    reg=3e-4*np.trace(K)/max(1,len(K));fit=np.linalg.solve(K+reg*np.eye(len(K)),D.T@(q*h))
    return fit,K,dict(height_root_log_error=e,raw_log_density_rms=float(np.sqrt(q@(target*target))),
                      clipped_predictor_rms=float(np.sqrt(q@(h*h))),projected_rms=float(np.sqrt(q@((D@fit-h)**2))),
                      radial_nodes=centers.tolist(),radial_log_values=values.tolist(),clipped_area_fraction=float(q@(np.abs(target)>.16)))


def gradients(levels,fun):
    result=[]
    for lv in levels:
        row=[]
        for c in np.eye(fun.n):
            f,df=fun.jets(lv['X'],c,1)
            row.append((lv['work_value']@f+np.einsum('ni,ni->',lv['work_gradient'],df))/float(lv['price']))
        result.append(row)
    return np.asarray(result)


def polar_geometry_bound(P,mat,ids,fun):
    # Material block and mirror quadrant remain explicit in every retained foot.
    if len(P)!=len(mat):raise ArithmeticError('changed material registry')
    return mat[ids].tolist()


def search(P,mat,fun,levels,grad,fit,K,d0,out):
    zero=np.zeros(fun.n);base=spectrum(P,d0);mins=base.min(0)
    if min(mins)<1.7e-5:raise ArithmeticError(('accepted mirrored geometry not restored',mins.tolist()))
    p0=np.array([float(v['price']) for v in levels])
    active=set()
    for group in np.unique(mat[:,0]):
        for block in np.unique(mat[mat[:,0]==group,1]):
            I=np.flatnonzero((mat[:,0]==group)&(mat[:,1]==block))
            for k in range(6):
                if base[I,k].min()<.7:active.update((int(i),k) for i in I[np.argsort(base[I,k])[:5]])
    prices=[];history=[];done=set();R=1.0e-5
    for stage,bound in enumerate((.002,.0006,.006,.00016)):
        for exchange in range(8):
            rows=np.array(sorted(active),int);ids=np.unique(rows[:,0]);ii=np.searchsorted(ids,rows[:,0]);jj=rows[:,1]
            activeP=P[ids];v0=base[rows[:,0],jj];J=np.empty((len(rows),fun.n+1))
            units=np.eye(fun.n)
            for j,e in enumerate(units):
                h=2.e-7;J[:,j]=(physical(activeP,fun,h*e,d0)[ii,jj]-physical(activeP,fun,-h*e,d0)[ii,jj])/(2*h)
            h=2e-6;J[:,-1]=(spectrum(activeP,d0+h)[ii,jj]-spectrum(activeP,d0-h)[ii,jj])/(2*h)
            kj=K@fit;kj/=max(np.max(np.abs(kj)),1e-20)
            sol=linprog(np.r_[-.012*kj,0.,1.],A_ub=np.vstack((np.column_stack((-J,np.zeros(len(J)))),np.column_stack((grad,np.zeros(2),-np.ones(2))))),
                        b_ub=np.r_[v0-R,0.,0.],bounds=[(-bound,bound)]*fun.n+[(-.025,.025),(-.1,.1)],method='highs')
            if not sol.success:
                print('REGISTERED_SPECTRAL_HEIGHT_LINEAR_DIAGNOSTIC',stage,exchange,sol.message,flush=True);break
            c,dd=sol.x[:fun.n],float(sol.x[-2]);model=grad@c
            if max(model)>=-1.e-8:break
            need=[]
            for alpha in (1.,.5,.25,.125,.0625,.03125):
                trial=c*alpha;d=d0+dd*alpha
                z=chunked(P,lambda b:physical(b,fun,trial,d),12000);m=z.min(0);arg=np.argmin(z,axis=0)
                rec=dict(stage=stage,exchange=exchange,alpha=alpha,cut=len(rows),d=d,trial=trial.tolist(),slacks=m.tolist(),registered_feet=polar_geometry_bound(P,mat,arg,fun),model_slopes=(alpha*model).tolist())
                if alpha==1 and min(m)<R:need=[(int(i),k) for k in range(6) for i in np.argsort(z[:,k])[:9] if z[i,k]<R]
                if min(m)>2.e-6 and tuple(np.round(trial,13)) not in done:
                    done.add(tuple(np.round(trial,13)))
                    real=[actual(lv,fun,trial) for lv in levels];val=np.array([a[0] for a in real]);rec['J']=val.tolist()
                    if np.all(val<p0*(1-2.e-8)):
                        for k,(j,u,p,adj) in enumerate(real):
                            np.savez_compressed(out/f'new-real-exponential-sphere-harmonic-stress-fields-{k}.npz',J=j,green=u,test=p,adjoint=adj)
                        np.savez_compressed(out/'accepted-physical-spectral-height-on-the-entire-mirrored-sphere.npz',coefficients=trial,span=fun.span,degree=fun.degree,d=d,J=val,
                                            baseline=p0,raw_six_margins=m,physical_matrix=A,material_feet=mat[arg],focal_parent=mins)
                        print('ACTUAL_TRANSVERSE_SPECTRAL_CLOSED_SPHERE_BOTH_NEW_ELLIPTIC_PRICES',json.dumps(rec),flush=True)
                        history.append(rec);(out/'whole-spectral-height-trials.json').write_text(json.dumps(history));return
                history.append(rec);(out/'whole-spectral-height-trials.json').write_text(json.dumps(history))
            oldlen=len(active);active.update(need)
            if oldlen==len(active):break
    print('NO_FULL_REGISTERED_SPECTRAL_PROPOSAL_PASSED_BOTH_ACTUAL_OBJECTIVES_AND_ALL_RETAINED_GEOMETRY',flush=True)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    arc=root/str(cfg['actual_tilt_archive'])
    with np.load(member(arc,'accepted-complete-mirror-height-pair-and-two-real-Green-prices.npz')) as f:
        c=f['c'];d0=float(f['d']);oldJ=f['J'];old=Speed(float(f['lo']),float(f['hi']),len(c)+3)
        if not np.array_equal(old.q.t,f['knots']):raise ArithmeticError('wrong accepted tilted world law')
    with np.load(member(arc,'complete-mirror-pair-geometry-and-actual-new-neighbour-coordinates.npz')) as f:
        oldP=f['data'];M=f['materials']
    levels=[];pressure_frames=[]
    for j in range(2):
        with np.load(member(arc,f'tilted-entire-real-parent-fields-and-pressure-{j}.npz')) as f:lv={k:f[k] for k in f.files}
        I=np.flatnonzero(M[:,0]==2*j)
        lv,cur=load_pressure(lv,oldP[I],M[I],lv['angles'],old,c,d0,out,j)
        if abs(float(lv['price'])-oldJ[j])>3e-8:raise ArithmeticError('accepted Green price recovery')
        levels.append(lv);pressure_frames.append(cur)
    P=chunked(oldP,lambda b:pack(changed(geodesic(b),old,c)))
    X=P[:,:3]@ROT
    span=1.02*np.maximum(np.max(np.abs(X),axis=0),.2);fun=Functions(span,degree=4)
    grad=gradients(levels,fun)
    fit,K,report=radial_predictor(levels[-1],pressure_frames[-1],fun)
    report['dimension']=fun.n;report['both_true_relative_gradient_norms']=np.linalg.norm(grad,axis=1).tolist();report['diameter_parameter']=d0
    print('SINGLE_RADIAL_GREEN_DENSITY_AND_POINTWISE_REGISTERED_SPD_FLOW_HEIGHT',json.dumps(report),flush=True)
    np.savez_compressed(out/'whole-sphere-spectral-root-and-physical-stress-response.npz',span=span,fit=fit,K=K,grad=grad)
    (out/'global-registered-height-before-the-physical-step.json').write_text(json.dumps(report))
    search(P,M,fun,levels,grad,fit,K,d0,out)

if __name__=='__main__':main()
