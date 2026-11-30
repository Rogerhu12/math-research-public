"""Continue a prescribed physical gripper center while eliminating planar and scalar interior variables."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess

import numpy as np
from scipy.linalg import cho_factor,cho_solve

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location('prices',HERE/'3f95_short_cooriented_darboux_peak_exchange.py')
E=importlib.util.module_from_spec(sp);sp.loader.exec_module(E)
H,D=E.H,E.D
ORIG_PLANE=H.plane


def centers():
    source=HERE/'3f95_strong_unequal_packet_shifted_nonruled_grip.cjs'
    code=("const q=require(process.argv[1]).make(200,64);"
          "console.log(JSON.stringify([0,1,2,3,4].map(k=>{const v=q.section(k*Math.PI/4,[.005]);"
          "return [v.t,v.grip_center_in_static_shell,v.grip_basis];})))")
    return json.loads(subprocess.check_output(['node','-e',code,str(source)]))


def lock_plane(J,grid,j,c,derivative=False):
    result=ORIG_PLANE(J,grid,j,c,derivative);e=J.grip_lift
    if derivative:
        dc,W=result
        return dc-e[:,None]*dc[-1],W-e[None,:,None]*W[:,-1:, :]
    return result-e[:,None]*result[-1]


def solve_directions(grid,j,c,P,b,jb,dz):
    A,rhs,ma,rma,curv,dc,W=H.candidates(grid,j,c,P,True)
    actual=[E.active(g,q,c,dc,W) for g,q in [(grid,j),(b,jb)]]
    rows=np.concatenate([v[0] for v in actual]);inter=np.concatenate([v[1] for v in actual])
    out=[]
    for reg in (3e-5,1.2e-4):
        mat=A.copy();rr=rhs.copy();mat[:-1,:-1]+=(2e-5)**2*ma+reg*reg*curv;rr[:-1]-=(2e-5)**2*rma
        sc=1/np.sqrt(np.maximum(mat.diagonal(),mat.diagonal().max()*1e-25))
        fac=cho_factor(mat*sc[:,None]*sc[None,:]+1e-6*np.eye(len(sc)),lower=True)
        def inv(v):return sc*cho_solve(fac,sc*v)
        ei=np.zeros(len(sc));ei[-2]=1.
        v=inv(ei);nz=v[-2]
        if nz<=0:raise ArithmeticError('positive conditional compliance')
        lift=v*(dz/nz);other=inv(rr);other-=v*(other[-2]/nz)
        JJ=cho_solve(fac,(rows*sc).T).T*sc
        JP=JJ-np.outer(JJ[:,-2]/nz,v)
        K=rows@JP.T;K=(K+K.T)*.5
        b0=inter+rows@lift
        median=np.median(np.maximum(np.diag(K)[b0>.45*b0.max()],1e-23))
        out.append(('conditional-energy',reg,lift,other,dc))
        for factor in (1.,5.):
            rho=max(b0.max(),1e-7)*factor/median
            w,_,_=E.dual(K,b0,rho)
            out.append(('conditional-peak-'+str(factor),reg,lift,-rho*(w@JP),dc))
    return out


def restore(path,n,t):
    if path is None:return np.zeros((n,3)),None
    src=[]
    for line in path.read_text().splitlines():
        if '"stage": "signed_height_position"' not in line:continue
        v=json.loads(line[line.index('{'):])
        if v['t']!=t:continue
        co=np.asarray(v['controls'],dtype='<f8')
        if co.shape!=(n,3) or hashlib.sha256(co.tobytes()).hexdigest()!=v['sha']:raise ArithmeticError('actual prior controls')
        src.append((co,v['sha']))
    if not src:raise ArithmeticError('missing actual prior phase')
    return src[-1]


def main(args):
    seed=D.SEED.build();space=E.Space(7);grids=[D.Grid(seed,space,v) for v in range(3)];a,b,h=grids
    P=H.Project(a.m);e=np.zeros(a.n);e[-1]=1.
    basis=P.scale*P.L.solve(P.scale*e);P.grip_lift=basis/basis[-1]
    H.plane=lock_plane
    def emit(stage,**kw):print(json.dumps(dict(stage=stage,**kw)),flush=True)
    aims=centers();ends={}
    for kk in (0,4):
        t,goal,basis=aims[kk];goal=np.array(goal)
        js=[D.parent(q.x,q.y,t) for q in grids];j,jb,jh=js
        hj=D.parent(np.array([0.]),np.array([.005]),t);p0=hj[0,0];angle=float(np.arctan2(hj[2,0,2],hj[2,0,1]))
        delta=goal-p0
        c,oldhash=restore(args.old_log,a.n,t)
        emit('actual_relative_pose_definition',t=t,other_mat_coordinate=.005,own_center=p0.tolist(),other_center=goal.tolist(),
             original_delta=delta.tolist(),own_angle=angle,other_basis=basis,restored=oldhash,old_translation=c[-1].tolist())
        for scale in (.0625,.125,.25,.5,.75,1.):
            target=scale*delta
            for iteration in range(args.correct+1):
                # The physical plane's two grip translations are prescribed first,
                # with the minimum Dirichlet-energy extension to the outer rim.
                work=c.copy();work[:,:2]+=P.grip_lift[:,None]*(target[:2]-c[-1,:2])[None,:]
                jump=target[2]-work[-1,2];rows=[]
                for method,reg,lift,free,dc in solve_directions(a,j,work,P,b,jb,jump):
                    for fac in (0.,.125,.5,1.):
                        d=lift+fac*free;v=work.copy();v[:,2]+=d[:-1]
                        true=H.plane(P,a,j,v)
                        v[:,:2]+=true-dc+d[-1]*dc
                        pe=float(abs(v[-1]-target).max())
                        if pe>3e-10:raise ArithmeticError(('lost physical grip',pe,v[-1],target))
                        oa=a.view(j,v);ob=b.view(jb,v);worst=max(oa['K'],ob['K'])
                        score=max(oa['gram'],ob['gram'])+7e-5*max(0.,worst-9.032)
                        rows.append((score,max(oa['gram'],ob['gram']),worst,method,fac,reg,v,[oa,ob]))
                if iteration:
                    oa=a.view(j,c);ob=b.view(jb,c);ka=max(oa['K'],ob['K'])
                    rows.append((max(oa['gram'],ob['gram'])+7e-5*max(0.,ka-9.032),max(oa['gram'],ob['gram']),ka,'retain',0.,0.,c,[oa,ob]))
                chosen=min(rows,key=lambda z:z[0]);_,_,_,method,fc,reg,c,obs=chosen
                emit('conditional_true_pose',phase=t,fraction=scale,iteration=iteration,method=method,free_scale=fc,smoothing=reg,
                     physically_required_shift=target.tolist(),center=(p0+c[-1]).tolist(),selected=obs,third=h.view(jh,c),
                     least_trial_K=min(v[2] for v in rows),least_trial_gram=min(v[1] for v in rows),
                     sha=hashlib.sha256(c.astype('<f8').tobytes()).hexdigest())
                if method=='retain':break
            if scale in (.25,1.):
                emit('actual_pose_coefficients',phase=t,fraction=scale,sha=hashlib.sha256(c.astype('<f8').tobytes()).hexdigest(),controls=c.tolist())
        ends[kk]=(p0+c[-1],angle)
    (p0,ang0),(pf,angf)=ends[0],ends[4];ang=ang0-angf
    support=(.70960-p0[1])*np.sin(ang)-2*.228056473465*np.sin(ang/2)**2+p0[2]*np.cos(ang)-pf[2]
    emit('both_specified_pose_support',held=float(support),spatial_centers=[p0.tolist(),pf.tolist()])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--correct',type=int,default=1);p.add_argument('--old-log',type=Path)
    main(p.parse_args())
