"""Recover the held waist once and evaluate the entire rounded-and-bulged carrier in regular Cartesian charts."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree

from rounded_disk_source import RoundedReleasedDisk


def report(label,value):
    print(label,json.dumps(value,allow_nan=False),flush=True)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    with np.load(next(root.rglob(cfg['parent_member']))) as z:P=float(z['period'])
    obj=RoundedReleasedDisk(root,P,cfg)
    rr=.89;H=obj.H
    source=dict(fillet_depth=obj.depth,fillet_rise=obj.rise,center_scale=obj.center_scale,true_radius=rr)
    report('EXPLICIT_COMPLETE_GEOMETRY_INPUT',source)
    rows=np.unique(np.r_[np.arange(1,145)/144,
        np.exp(-obj.sigma*np.r_[np.linspace(0,obj.fillet_start,35),
          obj.fillet_start+np.linspace(0,.001,12),obj.fillet_start+np.linspace(.001,obj.fillet_length-.001,69),
          obj.plane_start-np.linspace(0,.001,15),obj.plane_start+np.linspace(0,.012,40),
          obj.plane_start+np.linspace(.012,obj.angle_end,65)])])
    na=512;s=P*np.arange(na)/na;phi=obj.sigma*s
    zmesh=np.r_[0j,(rows[:,None]*np.exp(1j*phi)).ravel()]
    W=np.concatenate([obj.evaluate(zmesh[j:j+8192]) for j in range(0,len(zmesh),8192)])
    T=W[:,1:3];cr=np.cross(T[:,0],T[:,1]);N=-cr/np.linalg.norm(cr,axis=1)[:,None]
    G=np.einsum('nik,njk->nij',T,T);II=np.zeros_like(G)
    for j,(a,b) in enumerate(((0,0),(0,1),(1,1))):
        II[:,a,b]=II[:,b,a]=np.einsum('ni,ni->n',N,W[:,3+j])
    Li=np.linalg.inv(np.linalg.cholesky(G));kappa=np.linalg.eigvalsh(Li@II@Li.swapaxes(1,2))
    eig=np.linalg.eigvalsh(G);log=np.log(eig[1:].reshape(len(rows),na,2))
    lambda_per_ring=log.mean(axis=(1,2));defect=log-lambda_per_ring[:,None,None]
    mu=np.diff(np.sqrt(eig),axis=1).ravel()/np.sqrt(eig).sum(axis=1)
    g,t,gss=obj.gamma(s)
    n=np.cross(t,np.broadcast_to([0.,1.,0.],t.shape))
    if np.mean(np.einsum('ni,ni->n',n,g))<0:n=-n
    X=np.concatenate([W[:,0],W[:,0]*[1,-1,1],*((g+[0,y,0]) for y in np.linspace(-obj.h,obj.h,31)[1:-1])])
    NN=np.concatenate([N,N*[1,-1,1],*([n]*29)])
    C=X-rr*NN;O=X+rr*NN;proj=np.zeros_like(C);proj[:,1]=np.clip(C[:,1],-H,H)
    tree=cKDTree(X);ordinary=min(tree.query(C,workers=-1)[0].min(),tree.query(O,workers=-1)[0].min())-rr
    opposite=cKDTree(C).query(O,workers=-1)[0].min()-2*rr
    foot=np.floor_divide(np.argmax(np.max(abs(defect),axis=2)),na)
    obs=dict(world_points=len(X),D_centered=float(2*np.max(np.linalg.norm(X,axis=1))),
        inside_ball_D=float(2*(rr+np.max(np.linalg.norm(C,axis=1)))),
        min_capsule_support=float(np.min(np.einsum('ni,ni->n',C-proj,NN))),
        min_ordinary_ball=float(ordinary),min_opposite_ball=float(opposite),
        min_gram_eigenvalue=float(eig.min()),max_abs_curvature=float(np.max(abs(kappa))),
        min_gauss=float(np.min(np.prod(kappa,axis=1))),max_gauss=float(np.max(np.prod(kappa,axis=1))),
        max_mu=float(mu.max()),max_abs_log=float(np.max(abs(defect))),worst_log_disk_radius=float(rows[foot]))
    report('TRUE_WHOLE_ROUNDED_BULGED_CARTESIAN_DISK_FIELD',obs)
    angles=np.array([.7,.2,.32,.62,.3,.9,.2])
    heights=np.array([.07,.13,.40,.69,1.02,obj.plane_start+.0032,obj.plane_start+.24])
    test=np.exp(-obj.sigma*heights+1j*angles)
    V=obj.evaluate(test);errors=[]
    for j,w in enumerate((1,1j)):
        step=3e-8
        hi=obj.evaluate(test+step*w);lo=obj.evaluate(test-step*w)
        for a,b in ((0,1+j),(1,3+j),(2,4+j)):
            dx=(hi[:,a]-lo[:,a])/(2*step)
            errors.append(float(np.max(abs(dx-V[:,b])/(1+abs(V[:,b])))))
    if max(errors)>3e-4:raise ArithmeticError(('independent C2 Cartesian jets',errors))
    if obs['max_abs_curvature']>1/.89+1e-6 or obs['min_capsule_support']<=0 or obs['min_gauss']>=0:
        raise ArithmeticError(('continuous rounding cross-check',obs))
    report('INDEPENDENT_CARTESIAN_TWO_DERIVATIVE_PRICES',errors)
    np.savez_compressed(out/'complete-thick-negative-strip-and-both-Cartesian-disks.npz',p=zmesh,north_six=W,north_normal=N,south_six=W*[1,-1,1],south_normal=N*[1,-1,1],radius=rows,angle=phi,waist_s=s,waist_X=g,waist_T=t,waist_second=gss,period=P,waist_parameters=cfg['waist_parameters'],ring_log_density=lambda_per_ring)
    (out/'continuous-rounded-carrier-prices.json').write_text(json.dumps(dict(definition=source,physical=obs,jet_check=errors),indent=2)+'\n')


if __name__=='__main__':main()
