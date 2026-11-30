"""Darboux position recovery on the R416 complete sphere with its original 48-phase R407 metric."""
import argparse
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile

import numpy as np
from scipy.linalg import cho_factor,cho_solve

HERE=Path(__file__).resolve().parent
p=importlib.util.spec_from_file_location('curved',HERE/'3f95_short_nonruled_height_curvature.py')
N=importlib.util.module_from_spec(p)
p.loader.exec_module(N)
E,H,D=N.E,N.H,N.D
TABLE=HERE/'3f95_r262_spatial_wing_closed_knots.cjs'

BATCH="""const fs=require('fs'),src=require(process.argv[1]),cfg=JSON.parse(fs.readFileSync(process.argv[2]));
const phases=cfg.phases,ys=[...new Set(cfg.grids.flatMap(g=>g.y))].sort((a,b)=>a-b);
const xs=[...new Set(cfg.grids.flatMap(g=>g.x))].sort((a,b)=>a-b);
const model=src.create({ys,phases,ng:5,held:false}),lookup=new Map(ys.map((y,i)=>[y,i]));
const plans=cfg.grids.map(g=>({nx:g.x.length,ny:g.y.length,ix:new Map(g.x.map((v,i)=>[v,i])),
 ids:g.y.map(v=>lookup.get(v)),fd:fs.openSync(g.path,'wx'),ft:fs.openSync(g.path+'.target','wx')}));
for(let xi=0;xi<xs.length;xi++){
 const x=xs[xi],row=model.ring(x);
 for(const g of plans){const i=g.ix.get(x);if(i===undefined)continue;
  const gt=Float64Array.from(g.ids.flatMap(k=>row.target[k]));fs.writeSync(g.ft,Buffer.from(gt.buffer),0,gt.byteLength,i*g.ny*24);
  for(let t=0;t<phases.length;t++){const vals=Float64Array.from(g.ids.flatMap(k=>row.jets[t][k].flat()));
   fs.writeSync(g.fd,Buffer.from(vals.buffer),0,vals.byteLength,((t*g.nx+i)*g.ny)*144);}}
 if(xi%20===0)console.error('actual longitudinal entries',xi,xs.length);
}
plans.forEach(p=>{fs.closeSync(p.fd);fs.closeSync(p.ft)});console.log(JSON.stringify(model.register));"""


class Material(N.Fixed):
    def mesh(self,s,k):
        ax=s.FLAT+s.LENGTH*(np.arange((12,15,29)[k])+(.31,.63,.19)[k])/(12,15,29)[k]
        pc=np.array([.04,.125,.25,.375,.46,.5,.54,.625,.75,.875,.96])
        off=(0.,.00023,-.00031)[k]
        x=np.r_[.033,.077,0.,.111,.420,.171118,.252,.2386407692,.358865,.12238,ax,s.FLAT+s.LENGTH*pc+off]
        xx=np.unique(np.round(np.r_[-x,x],13))
        v=(np.array([.00357,.00714,.031,.238,.46886,.476,.5,.524,.53114,.762,.98969,.99286,.99643])
           +np.array([0.,.00007,-.00009])[k]).clip(.00002,.99998)
        y=s.WIDTH*np.ravel(np.arange(-4,4)[:,None]+v)
        width=np.linspace(-4*s.WIDTH,4*s.WIDTH,(41,57,97)[k])
        yy=np.unique(np.round(np.r_[y,width,.00465,.00485,.005,.00505],13))
        return xx,yy


class Table:
    def __init__(self,grids,phases,folder):
        self.phases=np.asarray(phases);self.data={};self.gref={}
        cfg=[dict(x=g.x.tolist(),y=g.y.tolist(),path=str(Path(folder)/str(i))) for i,g in enumerate(grids)]
        fn=Path(folder)/'requests.json';fn.write_text(json.dumps(dict(grids=cfg,phases=self.phases.tolist())))
        self.pose=json.loads(subprocess.check_output(['node','-e',BATCH,str(TABLE),str(fn)]))
        for g,v in zip(grids,cfg):
            self.data[id(g)]=np.memmap(v['path'],mode='r',dtype='<f8',shape=(len(phases),len(g.x)*len(g.y),6,3))
            target=np.fromfile(v['path']+'.target',dtype='<f8').reshape(-1,3)
            err=float(np.max(np.abs(target-np.column_stack((g.g.e,g.g.f,g.g.g)))))
            if err>3e-9:raise ArithmeticError(('original frozen metric check',err))
            print(json.dumps(dict(stage='two_independent_original_targets',size=len(target),max_error=err)),flush=True)
            base=self.data[id(g)][0].transpose(1,0,2)
            self.gref[id(g)]=coorientation(g,base)

    def read(self,t,grids):
        k=int(np.argmin(abs(self.phases-t)))
        if abs(self.phases[k]-t)>1e-13:raise ArithmeticError('physical phase identity')
        reg=self.pose[k];ca,sa=np.cos(reg['angle']),np.sin(reg['angle'])
        p=dict(center=reg['grip'],basis=[[1.,0.,0.],[0.,ca,sa],[0.,-sa,ca]])
        return [self.data[id(g)][k].transpose(1,0,2) for g in grids],p


def coorientation(g,j):
    metric=g.g;z=j[:,:,2]
    h=z[5]-metric.gamma[2,0]*z[1]-metric.gamma[2,1]*z[2]
    # Each index fixes one material sign from one physical phase for all later
    # observations. No connected-component or finite-C0 rigidity is assumed.
    return np.where(h>=0,1.,-1.)


def elliptic(g,j,c,sense):
    M=g.g;p=g.position(j,c);a=p[:,:,2]
    h=a[3:]-np.einsum('kin,in->kn',M.gamma,a[1:3]);sigma=sense
    k=M.f/M.e;d=M.g-k*M.f
    h0=sigma*h[0]/M.e;h1=sigma*(h[1]-k*h[0])/np.sqrt(M.e*d)
    h2=sigma*(h[2]-2*k*h[1]+k*k*h[0])/d
    theta=.5*np.arctan2(-2*h1,-h0+h2)
    co,si=np.cos(theta),np.sin(theta)
    v=co/np.sqrt(M.e)-k*si/np.sqrt(d);u=si/np.sqrt(d)
    K=M.kdet/M.det;face=.997*K/9.033-(h0*co*co+2*h1*co*si+h2*si*si)
    active=np.where(K>1e-5)[0]
    if not len(active):raise ValueError('true elliptic sector required')
    chosen=set(active[np.argsort(face[active])[-90:]])
    nx,ny=len(g.x),len(g.y)
    for ix in np.array_split(np.arange(nx),8):
        for iy in np.array_split(np.arange(ny),11):
            block=(ix[:,None]*ny+iy).ravel();block=block[K[block]>1e-5]
            if len(block):chosen.add(block[np.argmax(face[block])])
    ids=np.array(sorted(chosen));w=np.array([v*v,2*v*u,u*u])[:,ids]
    gamma=np.einsum('kn,kin->in',w,M.gamma[:,:,ids])
    deriv=D.combine([x[ids] for x in g.m[1:]],list(-gamma)+list(w))
    jac=-sigma[ids,None]*deriv.toarray()
    nz=np.sqrt(1-np.einsum('in,ijn,jn->n',a[1:3],M.inv,a[1:3]))
    return np.column_stack((jac,np.zeros(len(ids)))),face[ids],dict(positive=len(active),deficient=int(np.count_nonzero(face[active]>0)),
            opposite_yy=int(np.count_nonzero(sigma[active]*h[2,active]<0)),worst=float(np.max(face[active])),min_target_nz=float(nz.min()))


def main(args):
    N.Fixed=Material;N.PARENT=TABLE;args.parent_name='R416_actual_closed_parent';args.parent_parameters={'native_quadrature':5,'full_true_six_jets':True};tab=None;phase_grid=np.linspace(0,np.pi,2*args.phases-1)
    def read(t,grids):
        nonlocal tab
        if tab is None:tab=Table(grids,phase_grid,folder)
        return tab.read(t,grids)
    def directions(a,j,c,P,b,jb):
        mat,rhs,ma,rma,curv,dc,W=H.candidates(a,j,c,P,True)
        mat[:-1,:-1]+=(3e-5)**2*curv+(2e-5)**2*ma;rhs[:-1]-=(2e-5)**2*rma
        sc=1/np.sqrt(np.maximum(mat.diagonal(),mat.diagonal().max()*1e-25))
        chol=cho_factor(mat*sc[:,None]*sc[None,:]+1e-6*np.eye(len(sc)),lower=True)
        work=((a,j),(b,jb));geom=[E.active(g,p,c,dc,W) for g,p in work];peak=max(z[1].max() for z in geom)
        cvw=max(4e-5,1.5*peak);kr=[N.principal_rows(g,p,c,dc,W,cvw) for g,p in work]
        hs=[elliptic(g,p,c,tab.gref[id(g)]) for g,p in work]
        J0=np.concatenate([z[0] for z in geom+kr]);b0=np.concatenate([z[1] for z in geom]+[peak+z[1] for z in kr])
        print(json.dumps(dict(stage='elliptic_shape_observer',stats=[z[2] for z in hs])),flush=True)
        out=[('l2',H.normstep(mat,rhs))]
        facden=max(z[2]['worst'] for z in hs)
        for branch in (0.,.4,1.1):
            if branch:
                price=branch*peak/max(facden,.002)
                J=np.concatenate([J0]+[price*z[0] for z in hs]);bb=np.concatenate([b0]+[.64*peak+price*z[1] for z in hs])
            else:J=J0;bb=b0
            inv=cho_solve(chol,(J*sc).T).T*sc;Q=J@inv.T;Q=(Q+Q.T)*.5
            med=np.median(np.maximum(np.diag(Q)[:sum(len(q[1]) for q in geom)],1e-24))
            for gain in (.45,2.5):
                rho=peak*gain/med;w,_,_=E.dual(Q,bb,rho)
                out.append(('elliptic-'+str((branch,gain)),-rho*(w@inv)))
        return out,dc
    with tempfile.TemporaryDirectory(prefix='r416-full-heights-') as folder:
        N.read_fields=read;N.directions=directions
        N.main(args)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--phases',type=int,default=5)
    p.add_argument('--steps',type=int,default=3);p.add_argument('--n',type=int,default=7)
    main(p.parse_args())
