"""Fit a real tilted terminal disk against clean initial paths and the two sides of both hard pieces."""
import argparse
import json
import time
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from flint import arb,ctx
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation

import r939_bound_the_material_motion_of_the_complete_certified_waist_and_all_rigidly_registered_polar_caps_at_smaller_shoulder_advances as rigid

w=rigid.waist
v=w.v;I=w.I
RADIUS=.29628
S=1.10
CUT=.83
SIG=np.array([1.,1.,-1.])


def orient(p):
    return Rotation.from_euler('zyx',[p[5],p[3],p[4]]).as_matrix()


def rotor(p):
    ca,cb,cc=[v.ar.arbI(arb(float(t)).cos()) for t in p[[5,3,4]]]
    sa,sb,sc=[v.ar.arbI(arb(float(t)).sin()) for t in p[[5,3,4]]]
    return [[cb*ca,-cb*sa,sb],[cc*sa+sc*sb*ca,cc*ca-sc*sb*sa,-sc*cb],
            [sc*sa-cc*sb*ca,sc*ca+cc*sb*sa,cc*cb]]


def turned(X,p):
    A=rotor(p)
    return v.stack([sum((X[:,j]*A[i][j] for j in range(3)),I(0.))+p[i] for i in range(3)])


def cap_dot(V,axis):
    length=np.linalg.norm(V,axis=-1);h=V@axis
    tang=np.linalg.norm(V-h[...,None]*axis,axis=-1)
    c=np.cos(CUT);s=np.sin(CUT)
    return np.where(h>=c*length,length,c*h+s*tang)


class Model:
    def __init__(self,wide,paths,phase):
        self.p=phase;self.n=48;self.paths=paths*(1.0000015)
        self.wa,_=v.hard_native(wide,0,wide.count,Q(0));self.rim,_=v.hard_native(wide,23,48,Q(0))
        self.wa=self.wa[::5];self.wt=w.roll(self.wa,-phase*len(self.wa.l)//48)
        self.rt=w.roll(self.rim,-phase)
        self.c0,_=v.cap_sites(48,Q(0),S,.69,1.44,CUT,0.)
        self.c1,_=v.cap_sites(48,Q(0),S,1.,0.,CUT,0.)
        self.native=[];self.normals=[]
        for j in (0,4,8,12,16,20,23):
            X,N=v.hard_native(wide,j,96,Q(0));self.native.extend([X.mid(),X.mid()*SIG]);self.normals.extend([N.mid(),N.mid()*SIG])
        self.native=np.concatenate(self.native);self.normals=np.concatenate(self.normals)
        self.x=self.rim.mid();self.y=self.rt.mid();self.z=self.c1.mid()
        self.src=rigid.cat(self.wa,self.rim,self.rim*I(SIG),self.c0,self.c0*I(SIG),I(np.array([[0.,0.,1.44],[0.,0.,-1.44]])))
        self.xs=self.src.mid()
        s,u=np.meshgrid(np.linspace(0,CUT,9),np.arange(96)*2*np.pi/96,indexing='ij')
        self.normal_disk=np.stack([np.sin(s)*np.cos(u),np.sin(s)*np.sin(u),np.cos(s)],axis=-1).reshape(-1,3)

    def hard(self,p,exact=False):
        if exact:
            Z=turned(self.c1,p)
            return rigid.cat(self.wt,self.rt,self.rt*I(SIG),Z,Z*I(SIG),I(np.array([p[:3],p[:3]*SIG])))
        Z=self.z@orient(p).T+p[:3]
        return np.concatenate([self.wt.mid(),self.y,self.y*SIG,Z,Z*SIG,[p[:3],p[:3]*SIG]])

    def slack(self,p):
        R=orient(p);axis=R[:,2];pole=p[:3];O=pole-S*axis;Z=self.z@R.T+pole
        q=[]
        for i,j,A,B in ((0,1,self.y,Z),(2,1,self.y*SIG,Z),(1,3,Z,Z*SIG)):
            dist=(np.sum(A*A,axis=1)[:,None]+np.sum(B*B,axis=1)[None,:]-2*A@B.T)
            q.append((self.paths[i*48:i*48+48,j*48:j*48+48]**2-dist).ravel())
        def add(A,N,axis,O):
            V=A-O;dot=cap_dot(V,axis);sq=np.sum(V*V,axis=-1)
            for sign in (1.,-1.):
                # From the complete continuous round cap to the given points.
                q.append(sq+S*S+2*sign*RADIUS*S-2*(S+sign*RADIUS)*dot)
                # From their rolling centers to the same complete cap.
                D=V+sign*RADIUS*N
                q.append(np.sum(D*D,axis=-1)+S*S-2*S*cap_dot(D,axis)-RADIUS**2)
        add(self.native,self.normals,axis,O)
        # A reflected source cap is sampled in angle, the target is continuous.
        n=(self.normal_disk@R.T)*SIG
        add(O*SIG+S*n,n,axis,O)
        q.append(np.array([pole[2]+S*(axis[2]*np.cos(CUT)-np.hypot(*axis[:2])*np.sin(CUT)-axis[2])-.015]))
        return q

    def worst(self,p):
        return [float(a.min()) for a in self.slack(p)]


def choose(model,start,aim):
    p=np.array(start,dtype=float)
    phase=2*np.pi*model.p/48
    box=[(-.65,.65),(-.65,.65),(.48,1.63),(-.83,.83),(-.83,.83),(phase-.65,phase+.65)]
    path=[]
    catalog=[set() for v in model.slack(p)];weights=None
    for _ in range(9):
        y=model.hard(p);val,weights=rigid.rms_proposal(model.xs,y,120)
        for a,ids in zip(model.slack(p),catalog):
            ids.update(map(int,np.argsort(a)[:6]))
        ii=[np.array(sorted(ids)) for ids in catalog]
        def constraints(x):
            return np.concatenate([a[idx] for a,idx in zip(model.slack(x[:6]),ii)])+x[-1]
        mean=model.xs-weights@model.xs
        def score(pp):
            Y=model.hard(pp);Y-=weights@Y
            C=(mean*weights[:,None]).T@Y
            return weights@(np.sum(mean**2,axis=1)+np.sum(Y**2,axis=1))-2*np.linalg.svd(C,compute_uv=False).sum()
        def objective(x):
            return 300*x[-1]+(x[2] if aim=='lower-height' else -score(x[:6]))+.0001*np.sum((x[:6]-start)**2)
        slack=max(0,-np.min(constraints(np.r_[p,0.])))
        sol=minimize(objective,np.r_[p,slack],method='SLSQP',bounds=box+[(0.,8.)],
             constraints=[dict(type='ineq',fun=constraints)],options=dict(maxiter=45,ftol=5e-10))
        test=sol.x[:6];real=model.worst(test)
        path.append(dict(pose=test.tolist(),slack=real,movement=float(np.linalg.norm(test-p)),status=int(sol.status),
                         work_slack=float(sol.x[-1]),sampled_rigid_rms=float(np.sqrt(max(0,score(test))))))
        move=np.linalg.norm(test-p);p=test
        if move<5e-6 and -min(real)-sol.x[-1]<1.e-7:break
    target=model.hard(p,True);_,wgt=rigid.rms_proposal(model.xs,target.mid(),450)
    return dict(pose=p.tolist(),slacks=model.worst(p),macro_lower=rigid.certify_rms(model.src,target,wgt),path=path)


def main(args,cfg):
    tic=time.perf_counter();ctx.prec=160
    op=cfg['tilted_cap_poses']
    raw=v.yaw.receiver.op.prior.before.read(args.input/'native',cfg['native']['samples'])
    wide=v.yaw.receiver.old.ports.world.Wide(raw,2)
    table=np.load(args.input/'graph_return'/cfg['graph_return']['paths']['name'])
    U=table['upper']/int(table['scale'])
    result=dict(status='running',actual_source='certified shared-jet initial spindle',states=[])
    def save():
        result['seconds']=time.perf_counter()-tic
        (args.out/'summary.json').write_text(json.dumps(result,allow_nan=False)+'\n')
    save()
    for phase in op['lower_phases']:
        m=Model(wide,U,phase)
        for sense,c in ((1,[0.,0.,.88,.06,-.08,.09]),(-1,[.03,-.04,1.02,-.12,.04,-.09])):
            c[-1]+=phase*2*np.pi/48
            first=choose(m,c,'lower-height');second=choose(m,first['pose'],'rigid-displacement')
            result['states'].append(dict(lower_phase=phase,sense=sense,height_stage=first,amplitude_stage=second));save()
    allpaths=args.out/'real-terminal-rigid-pose-exchanges.json'
    allpaths.write_text(json.dumps(result,separators=(',',':'))+'\n')
    for row in result['states']:
        for key in ('height_stage','amplitude_stage'):
            v0=row[key];v0['exchanges']=len(v0.pop('path'))
    result.update(status='complete',history=v.f.donor.digest(allpaths));save()


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    for k in ('input','out','config'):cli.add_argument('--'+k,type=Path,required=True)
    args=cli.parse_args();args.out.mkdir(exist_ok=True);main(args,json.loads(args.config.read_bytes()))
