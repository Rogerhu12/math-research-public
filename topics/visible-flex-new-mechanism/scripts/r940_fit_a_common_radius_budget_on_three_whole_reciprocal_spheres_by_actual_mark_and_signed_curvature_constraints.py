"""Fit finite analytic reciprocal radii under convex sufficient full-tube bounds."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.linalg import qr
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from r940_construct_hersch_centered_green_charts_on_the_three_complete_nonconvex_rolling_spheres import sphere,unit,local_frame
from r940_jointly_change_the_three_physical_nonconvex_rolling_spheres_and_their_positive_material_charts import repair_values,axial
from scipy.spatial import cKDTree


def legendre(l,x):
    a=np.ones_like(x);da=np.zeros_like(x);dda=da
    if l==0:return a,da,dda
    b=x;db=a;ddb=da
    for n in range(1,l):
        k=2*n+1
        c=(k*x*b-n*a)/(n+1)
        dc=(k*(b+x*db)-n*da)/(n+1)
        ddc=(k*(2*db+x*ddb)-n*dda)/(n+1)
        a,da,dda,b,db,ddb=b,db,ddb,c,dc,ddc
    return b,db,ddb


class Model:
    def __init__(self,degree):
        pool=sphere(2)[0];Z=pool@pool.T;self.centers=[]
        for l in range(degree+1):
            P=legendre(l,Z)[0]
            ids=qr(P,mode='economic',pivoting=True)[2][:2*l+1]
            self.centers.append(pool[ids])
        self.degree=degree
    def tab(self,p):
        E=local_frame(p);U=[];G=[];A=[]
        for l,c in enumerate(self.centers):
            z=p@c.T;y,d,dd=legendre(l,z);k=np.einsum('nij,ki->nkj',E,c)
            U.append(y);G.append(d[:,:,None]*k)
            A.append(dd[:,:,None,None]*k[:,:,:,None]*k[:,:,None,:]+(y-d*z)[:,:,None,None]*np.eye(2))
        return np.hstack(U),np.concatenate(G,axis=1),np.concatenate(A,axis=1)


def evaluated(tab,a):
    U,G,A=tab;u=U@a;q=np.einsum('nki,k->ni',G,a);S=np.einsum('nkij,k->nij',A,a)
    ev,V=np.linalg.eigh(S);w=np.sqrt(u*u+np.sum(q*q,axis=1))
    return u,q,S,ev,V,w


def radial_value(d,n,r,f):
    tree=cKDTree(unit(n[f].sum(axis=1)));ids=tree.query(d,k=25)[1]
    inverse=np.linalg.inv(n[f].transpose(0,2,1));coeff=np.einsum('nkij,nj->nki',inverse[ids],d)
    inside=np.min(coeff,axis=2);pick=inside.argmax(axis=1);i=ids[np.arange(len(d)),pick]
    return np.sum(np.einsum('nij,nj->ni',inverse[i],d)/r[f][i],axis=1)


def target_data(green,b,repair,joint):
    n=green['raw_directions'];C=b['center'];rho=np.linalg.norm(green['x']-C,axis=1)+repair_values(n,repair)
    if joint is not None:rho+=axial(n,joint['centers'],joint['radii'])@joint['coeff']
    return n,rho


def fit(model,q,j,body,repair,joint,width,saddle,green,targets,out):
    n,r=target_data(green,body,repair,joint);f=green['faces'];C=body['center'];R=q['tube']
    d=sphere(q['objective_level'])[0];fine=sphere(q['exchange_level'])[0]
    tb=model.tab(d);fv=model.tab(fine);nc=tb[0].shape[1];true=radial_value(d,n,r,f)
    U,G,A=tb
    # The two endpoint signed witnesses will be repriced at the actual output radii.
    mark=n[-10:];data_mark=1/r[-10:];mt=model.tab(mark)[0];dc=C-np.array(q['diameter_center'])
    def ball_bound(u):
        cu=u@dc;return 1/(-cu+np.sqrt(cu*cu+q['initial_ball']**2-dc@dc))
    A0=[];b0=[]
    def add(a,b,fit=0.,geo=0.):
        a=np.asarray(a).reshape(-1,nc);sz=len(a)
        A0.append(np.c_[a,np.broadcast_to(fit,sz),np.broadcast_to(geo,sz)]);b0.append(np.broadcast_to(b,sz))
    add(U,true,-1);add(-U,-true,-1)
    add(-U,-q['positive_floor'])
    if j==0:add(-U,-ball_bound(d))
    if j==2:
        # True axial separation is a sum of two positive radii; bound those
        # radial coordinates independently to preserve the explicit width.
        uy=width[:,1];s=float(body['scale']);a=float(body['parallel'])
        end=s*np.array([4.683,-4.758])+np.array([a,-a]);rad=end/uy
        add(model.tab(width)[0],1/rad)
    sm=model.tab(saddle[None])[2][0]
    add(sm[:,0,0],-q['negative']);add(-sm[:,1,1],-q['positive'])
    # Begin with all cosine/sine directions of a four-line fan.
    for theta in np.arange(4)*np.pi/4:
        v=np.array([np.cos(theta),np.sin(theta)])
        z=np.einsum('i,nkij,j->nk',v,A,v)
        add(R*z,0.,geo=-1);add(-R*z,0.,geo=-1)
    add(R*U,0.,geo=-1)
    if q['mark_tol']>0:
        add(mt,data_mark+q['mark_tol']);add(-mt,-data_mark+q['mark_tol']);eq=None;eb=None
    else:
        eq=np.c_[mt,np.zeros((len(mt),2))];eb=data_mark
    best=None;hist=[]
    for it in range(q['passes']):
        res=linprog(np.r_[np.zeros(nc),q['value_weight'],1.],A_ub=csr_matrix(np.vstack(A0)),b_ub=np.concatenate(b0),A_eq=eq,b_eq=eb,
                    bounds=[(-q['coefficient_bound'],q['coefficient_bound'])]*nc+[(0,None),(0,None)],method='highs')
        if not res.success:
            print('UNRESOLVED FINITE CONVEX INPUT',j,it,res.message,flush=True);break
        a=res.x[:nc];fval,_,_,ev,V,w=evaluated(fv,a);peak=np.maximum(abs(ev).max(axis=1),w)
        uv=fv[0];floor=np.maximum(0,q['positive_floor']-fval)
        if j==0:floor=np.maximum(floor,ball_bound(fine)-fval)
        obj=res.x[-1]+q['value_weight']*res.x[-2];full=R*peak.max()+q['value_weight']*res.x[-2]+20*max(0.,floor.max())
        hist.append([it,float(res.x[-2]),float(res.x[-1]),float(R*peak.max()),float(floor.max()),float(full)])
        if best is None or full<best[0]:best=(full,a.copy(),hist[-1])
        active=np.argsort(R*peak-res.x[-1])[-q['cut_count']:];extra=0
        for k in active:
            for h in (0,1):
                if R*abs(ev[k,h])>res.x[-1]+2e-7:
                    v=V[k,:,h];row=R*np.sign(ev[k,h])*np.einsum('i,kij,j->k',v,fv[2][k],v)
                    add(row,0.,geo=-1);extra+=1
            if R*w[k]>res.x[-1]+2e-7:
                z0=fv[1][k].T@a;row=(fval[k]*uv[k]+fv[1][k]@z0)/w[k]
                add(R*row,0.,geo=-1);extra+=1
        for k in np.argsort(floor)[-q['cut_count']//2:]:
            if floor[k]>2e-7:
                bound=max(q['positive_floor'],ball_bound(fine[k:k+1])[0] if j==0 else 0.)
                add(-uv[k],-bound);extra+=1
        if extra==0:break
    if best is None:return None
    _,a,_=best
    S=evaluated(model.tab(saddle[None]),a);rv,_,_,ev,V,w=evaluated(fv,a)
    report=dict(phase=j,degree=model.degree,steps=hist,peak_norm=float(R*np.max(w)),peak_A=float(R*np.max(abs(ev))),min_U=float(rv.min()),
                fit=float(np.max(abs(tb[0]@a-true))),mark_error=float(np.max(abs(1/(mt@a)-r[-10:]))),
                saddle_eigen=S[3][0].tolist(),actual_initial_ball=float(np.linalg.norm(C+fine/rv[:,None]-np.array(q['diameter_center']),axis=1).max()),objective=best[2])
    np.savez_compressed(out/f'analytic-reciprocal-sphere-{model.degree}-{j}.npz',coeff=a,axes=np.vstack(model.centers),center=C,saddle=saddle,
                        marks=mark,width=width,sampled_rays=fine,sampled_reciprocal=rv)
    report['steps']=hist[-3:];print('ACTUAL ANALYTIC RECIPROCAL SPHERE',json.dumps(report),flush=True)
    return report


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    gr,raw,rr,jnt,prev=map(Path,sys.argv[3:8]);charts=sorted(gr.rglob('physical-green-chart-2-*.npz'))
    bs=sorted(raw.rglob('phase-*-complete-material-rays.npz'));pa=sorted(raw.rglob('physical-nonconvex-*.npz'));rs=sorted(rr.rglob('repaired-smooth-rolling-section-*.npz'))
    js=sorted(jnt.rglob('joint-physical-and-positive-sphere-clock-*.npz'));ls=sorted(prev.rglob('new-spatial-spectrum-and-curvature-phase-*.npz'))
    assert len(charts)==len(bs)==len(rs)==len(pa)==3 and len(js)==len(ls)==2
    saddle=np.load(pa[0])['center'];saddle=saddle/np.linalg.norm(saddle);rec=[]
    for degree in cfg['degrees']:
        m=Model(degree)
        for j in (0,1,2):
            width=np.load(ls[-1])['width_dirs'] if j==2 else np.empty((0,3))
            rec.append(fit(m,cfg,j,np.load(bs[j]),np.load(rs[j]),np.load(js[j-1]) if j else None,width,saddle,np.load(charts[j]),None,out))
            (out/'reciprocal-sphere-measurements.json').write_text(json.dumps(rec,indent=2))


if __name__=='__main__':main()
