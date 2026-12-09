"""Repair the actual 77th lid with its three paid material maps and new world directions."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import r940_bend_the_actual_high_excess_annulus_at_finite_amplitude_and_fit_all_three_metric_entries_on_its_world as core
import r940_continue_the_actual_finite_high_excess_annulus_with_a_free_pose_and_its_own_diameter as free
from r940_release_both_material_coordinates_of_the_actual_77th_outward_world_at_its_frozen_metric import Layer,metric_profile


class RefinedWorld(free.World):
    def __init__(self,ref,r,t,cfg,old_co,chart):
        raw=core.make_columns(ref,r,t,16,6)
        self.offset=core.delta(np.zeros((len(r),6,3)),raw,old_co)
        super().__init__(ref,r,t,cfg)
        basis,layers=chart
        rr,tt,J=r,t,np.tile(np.eye(2),(len(r),1,1))
        for step in layers:rr,tt,J=basis.apply(rr,tt,J,step)
        E,_=metric_profile(ref.true,rr)
        h=E[:,None,None]*J[:,0,:,None]*J[:,0,None,:]+rr[:,None,None]**2*J[:,1,:,None]*J[:,1,None,:]
        scale=np.stack((np.hypot(1.,ref.dh(r)),r),axis=1)
        h/=scale[:,:,None]*scale[:,None,:]
        val,V=np.linalg.eigh(h)
        self.invh=(V*(1/np.sqrt(val))[:,None,:])@V.transpose(0,2,1)
    def evaluate(self,pose,co):
        return self.offset+super().evaluate(pose,co)


def measure(world,j,pose,co,marks,S,nn,cfg):
    D,feet=free.diameter_feet(j[:,0]);rho=cfg['ratio']*D
    m=core.evaluate(j,world.r,world.ref.dh(world.r))
    val,V=np.linalg.eigh(world.invh@m['g']@world.invh)
    m['lam']=val;m['v']=world.invh@V
    v=core.calc_values(m,rho)
    W=marks.value(pose,co);gram=float(v[:,:2].max());focal=float(v[:,2:].max())
    ball=core.ball_defect(j[:,0],m['N'],S,nn,rho)
    a=max(0.,focal-cfg['safe_focal']);b=max(0.,4*ball/rho-.00008)
    mm=max(0.,cfg['macro_margin']-W/D)
    return m,v,feet,dict(gram=gram,focal=focal,ball=ball,diameter=D,radius=rho,
                         marked_lower=W,ratio=W/D,rank=float(m['area'].min()),
                         score=gram+cfg['focal_cost']*a+cfg['ball_cost']*b+cfg['macro_cost']*mm)


def geometry_feet(w,j,m,report,S,nn):
    focal=report['radius']*abs(m['curv'])
    a,k=np.unravel_index(np.argmax(focal),focal.shape)
    _,_,pairs=core.ball_rows(j[:,0],m,S,nn,report['radius'],40)
    def addr(n):
        if n<len(w.r):return ['lid',float(w.r[n]),float(w.t[n]),j[n,0].tolist()]
        return ['stationary shell',S[n-len(w.r)].tolist()]
    worst=max(pairs,key=lambda p:p[-1]) if pairs else None
    return dict(focal=[addr(a),int(k),float(focal[a,k])],
                ball=None if worst is None else [addr(worst[0]),addr(worst[1]),worst[2],worst[3]])


def main():
    cfgp,refp,worldp,marksp,chartp,out=map(Path,sys.argv[1:])
    cfg=json.loads(cfgp.read_text());out.mkdir(exist_ok=True)
    for path,key in [(worldp,'world_sha'),(marksp,'marks_sha'),(chartp,'chart_sha')]:
        if hashlib.sha256(path.read_bytes()).hexdigest()!=cfg[key]:raise ValueError(key)
    raw=np.load(worldp);ref=core.FrozenProfile(refp,cfg['reference_parameters'])
    pose,oldco=raw['pose'].copy(),raw['coefficients']
    saved=np.load(chartp);chart=(Layer(len(saved['knot'])-7,int(saved['modes'])),saved['layers'])
    if not np.array_equal(chart[0].k,saved['knot']):raise ValueError('chart spline definition')
    dat=np.load(marksp)
    marks=free.Marks(ref,dat,cfg)
    mv=dat['moving'];rmark=dat['r'][mv];tmark=dat['t'][mv]
    marks.left=RefinedWorld(ref,rmark,tmark,cfg,oldco,chart)
    marks.right=RefinedWorld(ref,rmark,tmark+float(dat['phase']),cfg,oldco,chart)
    # Retain the previous independent grid and add the material chart's independent grid.
    grids=[ref.bank(134,152,.671),ref.bank(148,168,.757)]
    r=np.concatenate([x[0] for x in grids]);t=np.concatenate([x[1] for x in grids])
    w=RefinedWorld(ref,r,t,cfg,oldco,chart);co=np.zeros(len(w.soft))
    fixed,nn,_,_=core.shell(168);j=w.evaluate(pose,co)
    m,v,ft,last=measure(w,j,pose,co,marks,fixed,nn,cfg)
    print('TRUE_RESTORED_WORLD_CHART_RATIO',len(r),json.dumps(last),json.dumps(geometry_feet(w,j,m,last,fixed,nn)),flush=True)
    kept=[set() for _ in range(4)];history=[]
    for it in range(cfg['iterations']):
        dx,which,msg=free.propose(w,j,pose,co,marks,m,v,ft,last,kept,fixed,nn,cfg)
        if dx is None:
            print('SOLVER',msg,flush=True);break
        work=False
        for idx in range(13):
            f=.68**idx;p2=pose+f*dx[:4];c2=co+f*dx[4:]
            if p2[0]<.1 or p2[1]<.1:continue
            j2=w.evaluate(p2,c2)
            mm,vv,ff,res=measure(w,j2,p2,c2,marks,fixed,nn,cfg)
            for k in range(4):kept[k].update(map(int,np.argpartition(vv[:,k],-12)[-12:]))
            # Preserve the actual common-phase four-mark margin while repairing the surface.
            if res['ratio']<.30025 or res['rank']<.05 or res['score']>=last['score']-8.e-7:continue
            j,pose,co,m,v,ft,last=j2,p2,c2,mm,vv,ff,res
            history.append(dict(factor=f,pose=pose.tolist(),**last))
            print('RICHER_WORLD_WITH_ACTUAL_MAP',len(history),f,json.dumps(last),flush=True)
            np.savez_compressed(out/'enriched-outward-world-with-the-returned-map.npz',
                                pose=pose,base_coefficients=oldco,coefficients=co,history=json.dumps(history))
            work=True;break
        if not work and all(kept[k].issubset(set(map(int,which[k]))) for k in range(4)):break
    R,T=ref.bank(cfg['audit_radial'],cfg['audit_angles'],.287)
    audit=RefinedWorld(ref,R,T,cfg,oldco,chart);S,N,_,_=core.shell(cfg['audit_angles'])
    J=audit.evaluate(pose,co);au,_,_,res=measure(audit,J,pose,co,marks,S,N,cfg)
    path=out/'enriched-outward-world-with-the-returned-map.npz'
    np.savez_compressed(path,pose=pose,base_coefficients=oldco,coefficients=co,
                        history=json.dumps(history),audit=json.dumps(res),chart_sha=cfg['chart_sha'])
    print('INDEPENDENT_ACTIVE_WORLD_AND_CHART',len(history),len(R),json.dumps(res),json.dumps(geometry_feet(audit,J,au,res,S,N)),hashlib.sha256(path.read_bytes()).hexdigest(),flush=True)

if __name__=='__main__':
    main()
