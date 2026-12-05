"""Fit actual scalar radius fields with all transverse two-jets from the prescribed metric on the spindle."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import spsolve

import r939_solve_for_whole_reference_band_replacements_with_the_measured_twelve_spindle_worlds_and_one_frozen_metric as bd

belt=bd.belt
md=bd.md
tr=belt.tr
patch=belt.patch


class ScalarBasis:
    def __init__(self,s,u,knots,na):
        ip=md.mer.Interpolator(s,u,knots,na);nr=len(knots)-5
        self.dim=(nr-6)*na
        columns=(ip.ir[:,:,None]-3)*na+ip.ia[:,None,:]
        rows=np.broadcast_to(np.arange(len(s))[:,None,None],columns.shape)
        valid=(columns>=0)&(columns<self.dim)
        self.m=[]
        for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
            data=ip.r[i][:,:,None]*ip.u[j][:,None,:]
            take=valid & (data!=0)
            self.m.append(sparse.coo_matrix((data[take],(rows[take],columns[take])),shape=(len(s),self.dim)).tocsr())

    def evaluate(self,c):return np.stack([m@c.T for m in self.m])


def targets(Y,H,c):
    pos=Y[0]-c;rho=np.linalg.norm(pos,axis=1);wi=pos/np.maximum(rho,.01)[:,None]
    C=tr(np.linalg.inv(np.linalg.cholesky(H)))
    P=md.core.cap.tangent(Y)@C
    grad=np.einsum('ni,nij->nj',wi,P)
    projected=P-wi[:,:,None]*grad[:,None,:]
    b,E=np.linalg.eigh(tr(projected)@projected)
    if b[:,-1].min()<1e-10:raise ArithmeticError('degenerate observed spherical projection')
    ratio=1/np.sqrt(b[:,-1]);f=ratio-1.
    low=E[:,:,0]
    g=np.maximum(0.,1-b[:,0]/b[:,-1])
    prod=np.einsum('ni,ni->n',low,grad)
    dR=low*np.copysign(np.sqrt(g),prod)[:,None]
    df=(dR-ratio[:,None]*grad)/np.maximum(rho,.01)[:,None]
    # The gradient on a repeated eigenspace is zero for an exact realization.
    df=np.einsum('ni,nij->nj',df,np.linalg.inv(C))
    conf=np.clip(abs(prod)/.12,0,1)
    valid=(rho>.32)&(rho<7)&np.isfinite(f)&(abs(f)<.3)
    return f,df,conf,valid,dict(min_radius=float(rho.min()),max_radius_adjustment=float(np.max(abs(rho*f))),
                                min_projected_rank=float(b[:,0].min()),usable=int(valid.sum()))


def fit(z,cfg,out,report,save):
    end=cfg['ray_end'];e=np.linspace(-end,end,cfg['ray_cells']+1);k=np.r_[[e[0]]*4,e,[e[-1]]*4]
    na=cfg['ray_angles'];keep=np.flatnonzero(abs(z['s'])<end-.04)
    mat=ScalarBasis(z['s'][keep],z['u'][keep],k,na);B,S,U,SS,SU,UU=mat.m
    J=z['label_jac'];H=tr(J)@z['fixed_anchor_at_mapped_point']@J
    C=np.array(cfg['centers']);records=[];allc=[]
    for ti,t in enumerate(z['times']):
        modes=[];diag=[]
        for center in C:
            f,df,conf,use,rec=targets(z['physical_world'][ti][:,keep],H[ti,keep],center)
            a=use.astype(float)
            for gsize,rough in cfg['fit_scales']:
                w=gsize*a*conf
                matrices=[B.multiply(a[:,None]),S.multiply(w[:,None]),U.multiply(w[:,None]),
                          rough**2*SS,(rough**2)*SU,rough**2*UU]
                M=sparse.vstack(matrices,format='csr');rhs=np.r_[a*f,w*df[:,0],w*df[:,1],np.zeros(3*len(keep))]
                if t==.5:c=np.zeros(mat.dim)
                else:c=spsolve((M.T@M+1e-6*sparse.eye(mat.dim)).tocsc(),M.T@rhs)
                modes.append(c)
                diag.append(dict(**rec,control=float(np.max(abs(c))),
                    rms_value=float(np.sqrt(np.mean((a*(B@c-f))**2))),
                    rms_gradient=float(np.sqrt(np.mean((w*(S@c-df[:,0]))**2+(w*(U@c-df[:,1]))**2)))))
        allc.append(modes);records.append(diag)
        np.savez_compressed(out/'three-center-radial-controls.npz',times=z['times'][:ti+1],knots=k,
                            na=na,c=np.asarray(allc),centers=C)
        report['ray_fit']=records;save()
    return z['times'],k,np.array(allc)


def adjust(t,Y,scalar,center,cfg):
    q=Y.copy();q[0]-=center
    d=patch.vector_product(scalar,q);a=Y+d;cen=np.array([2433437,-159725,-75724])/1048576.
    relax=patch.smooth(min(1.,t/.30))
    w=np.zeros_like(scalar);w[0]=1.
    if relax<1:
        y0=Y.copy();a0=a.copy();y0[0]-=cen;a0[0]-=cen
        product=patch.pose.product(patch.taper(patch.square(y0),cfg['ball_flat']**2,cfg['ball_stop']**2),
                                   patch.taper(patch.square(a0),cfg['ball_flat']**2,cfg['ball_stop']**2))
        w=(1-relax)*product;w[0]+=relax
    if t>0:
        rate=patch.smooth(min(1.,t/.50))
        cut=patch.taper(patch.square(d),cfg['terminal_flat']**2,cfg['terminal_stop']**2)
        cut*=rate;cut[0]+=1-rate;w=patch.pose.product(w,cut)
    return patch.vector_product(w,d)


def extend(f,model,cfg):
    ts,knots,ctrl=model;ids=np.flatnonzero(abs(f.s)<cfg['ray_end'])
    if f.t==.5 or not len(ids):
        for k in range(2*ctrl.shape[1]):f.comp.append((np.array([],dtype=int),np.empty((6,0,3))))
    else:
        basis=ScalarBasis(f.s[ids],f.u[ids],knots,cfg['ray_angles'])
        vals=basis.evaluate(md.mer.at_time(f.t,ts,ctrl))
        for j in range(ctrl.shape[1]):
            center=np.array(cfg['centers'][j//len(cfg['fit_scales'])])
            for sign in (1.,-1.):
                d=adjust(f.t,f.Y[:,ids],sign*vals[:,:,j],center,cfg)
                f.comp.append((ids,d))
    f.dim=2*len(f.comp);f.bump=[None]*(f.dim-12)
    return f
