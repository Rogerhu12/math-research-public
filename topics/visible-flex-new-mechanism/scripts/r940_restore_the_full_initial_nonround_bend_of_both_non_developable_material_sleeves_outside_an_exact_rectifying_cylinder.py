"""Restore the actual nondevelopable initial elbow and nose outside a fitted isometric strip."""
import json
import sys
from pathlib import Path

import numpy as np
import entire
import rect


def straight(o,x,u):
    x0=o.edges[4];uc=np.cos(u)[:,None];us=np.sin(u)[:,None]
    er=-uc*entire.EZ+us*entire.EY;et=us*entire.EZ+uc*entire.EY
    c=(o.xe+x-x0)[:,None]*entire.EX+o.ze*entire.EZ
    J=np.zeros((len(x),len(u),6,3));J[:,:,0]=c[:,None]+o.a*er;J[:,:,1]=entire.EX
    J[:,:,2]=o.a*et;J[:,:,5]=-o.a*er
    return J


def fit_rotation(o,C,R,B,L,u):
    X=straight(o,o.edges[4:6],u)
    Y=rect.pose(C.jets([0.,L],u),R,B)
    Q,_=rect.proper(X[:,:,0].reshape(-1,3),Y[:,:,0].reshape(-1,3),
             .35*X[:,:,1:3].reshape(-1,3),.35*Y[:,:,1:3].reshape(-1,3))
    return Q


def corrected(work,X0,C,R,B,Q,x,u,o,w0,w1):
    x0,x1=o.edges[4:6]
    bending=(X0-straight(o,x,u))@Q
    return rect.use(work-bending,None,C,R,B,x,u,x0,x1,w0,w1)+bending


def run(cfg,prior,out):
    out.mkdir(parents=True,exist_ok=True)
    o=entire.Body(cfg['joint']['old']);r=o.cfg['ball_radius'];L=o.lengths[4]
    stat=entire.complements(o,cfg['angles']);results=[]
    for t in cfg['joint']['times']:
        f=np.load(next(prior.rglob(f'true-isometric-flat-band-and-its-two-real-sleeves-{t:.8f}.npz')))
        xx=[f['x0'],f['x1']];uu=[f['u0'],f['u1']]
        J=[o.sample(x,u) for x,u in zip(xx,uu)]
        # Reconstruct previous held fields from their exact saved coefficients,
        # without any circle fitting, score fitting, or old LP iteration.
        opt=entire.Body(dict(cfg['joint']['old'],modes=cfg['joint']['modes'],radial_knots=cfg['joint']['radial_knots']))
        orig=[];hp=[]
        for x,u,x0 in zip(xx,uu,J):
            E=entire.Mesh(o,x,u);T=entire.Mesh(opt,x,u)
            v=E.evaluate(f['old'])+np.stack([b@f['previous'] for b in T.B],axis=1)
            orig.append(v.reshape(x0.shape));hp.append((np.linalg.norm(x0[:,:,1],axis=-1).ravel(),np.linalg.norm(x0[:,:,2],axis=-1).ravel()))
        cc=f['b'];ang=2*np.pi*np.arange(cfg['quadrature'])/cfg['quadrature']
        C=rect.Strip(rect.trig(cc,ang),o.a,cfg['quadrature'],len(cc)-1)
        R=f['R'];B=f['B'];u=2*np.pi*np.arange(cfg['angles'])/cfg['angles'];Q=fit_rotation(o,C,R,B,L,u)
        before=[rect.geom(v,*p,stat,r) for v,p in zip(orig,hp)];best=None
        for wl in cfg['left']:
            for wr in cfg['right']:
                Y=corrected(orig[0],J[0],C,R,B,Q,xx[0],uu[0],o,wl,wr)
                val=rect.geom(Y,*hp[0],None,r)
                key=val[0]/max(before[0][0],1e-8)+val[1]/before[0][1]
                if best is None or key<best[0]:best=(key,wl,wr)
        _,wl,wr=best
        Y=[corrected(old,ref,C,R,B,Q,x,u,o,wl,wr) for old,ref,x,u in zip(orig,J,xx,uu)]
        actual=[rect.geom(v,*p,stat,r) for v,p in zip(Y,hp)]
        prior_vals=[rect.geom(f['actual'+str(j)],*p,stat,r) for j,p in enumerate(hp)]
        edge=straight(o,o.edges[4:6],u)
        err=float(np.max(abs(edge-o.sample(o.edges[4:6],u))))
        if err>1e-9:raise ValueError(('old physical six-jet at both actual seams',err))
        row=dict(t=t,reference_zero_jet=err,scale_reconstruction=float(np.max(abs(C.c-cc))),old=before,
                 original_direct_cutoff=prior_vals,new_true=actual,left=wl,right=wr)
        results.append(row);print('RESTORED_ACTUAL_REFERENCE_BEND_IN_BOTH_OUTER_SLEEVES',json.dumps(row),flush=True)
        np.savez_compressed(out/f'rectified-original-bend-sleeves-{t:.8f}.npz',
              b=C.c,R=R,B=B,reference_rotation=Q,first_coeff=f['old'],second_coeff=f['previous'],
              width=[wl,wr],x0=xx[0],x1=xx[1],u0=uu[0],u1=uu[1],true0=Y[0],true1=Y[1])
        (out/'two-true-reference-curvatures-retained-in-the-extended-strip.json').write_text(json.dumps(results,indent=1)+'\n')


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
