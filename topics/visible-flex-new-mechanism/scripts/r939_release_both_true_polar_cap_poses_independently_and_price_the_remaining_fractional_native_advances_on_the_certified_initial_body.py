"""Use separate upper/lower six-parameter cap poses, a tested fractional shoulder phase, and actual path/contact exchange."""
import argparse
import json
import time
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from flint import ctx

import r939_choose_an_actual_tilted_round_cap_and_translated_pole_at_a_smaller_native_material_advance_under_marked_paths_and_hard_rolling_balls as first

rigid=first.rigid;v=first.v;I=first.I;SIG=first.SIG
HALF=np.array([-1.,-1.,1.,-1.,-1.,1.])


class Pair(first.Model):
    def __init__(self,wide,U,q):
        super().__init__(wide,U,q//20);self.q=q;self.p=q/20
        X,_=v.hard_native(wide,0,960,Q(0))
        self.wt=first.w.roll(X,-q)[::5]
        self.rt,_=v.hard_native(wide,23,48,Q(q,240))
        self.y=self.rt.mid()
        self.trueU=I(U);self.paths=U*np.sqrt(1.000001/.999999)
        self.cp=self.normal_disk

    def check_source(self):
        M=first.w.distance(self.rt,self.rt,3).sq()-v.f.wrap(Q(1000001,999999))*self.trueU[:48,:48].sq()
        return float(M.l[~np.eye(48,dtype=bool)].max())

    def target(self,x,interval=False):
        p,q=x.reshape(2,6)
        if interval:
            A=first.turned(self.c1,p);B=first.turned(self.c1,q)*I(SIG)
            return rigid.cat(self.wt,self.rt,self.rt*I(SIG),A,B,I(np.stack((p[:3],q[:3]*SIG))))
        return np.concatenate((self.wt.mid(),self.y,self.y*SIG,self.z@first.orient(p).T+p[:3],
                               (self.z@first.orient(q).T+q[:3])*SIG,[p[:3],q[:3]*SIG]))

    def one(self,p):
        R=first.orient(p);axis=R[:,2];O=p[:3]-first.S*axis;Z=self.z@R.T+p[:3]
        return axis,O,Z,self.cp@R.T

    def slacks(self,x):
        p,q=x.reshape(2,6);a,O,A,na=self.one(p);b,P,B,nb=self.one(q)
        B=B*SIG;P=P*SIG;b=b*SIG;nb=nb*SIG
        rows=[]
        def path(i,j,A,B):
            D=np.sum(A*A,axis=-1)[:,None]+np.sum(B*B,axis=-1)[None,:]-2*A@B.T
            rows.append((self.paths[i*48:i*48+48,j*48:j*48+48]**2-D).ravel())
        path(0,1,self.y,A);path(2,1,self.y*SIG,A);path(0,3,self.y,B);path(2,3,self.y*SIG,B);path(1,3,A,B)
        def contact(V,N,ax):
            r,S=first.RADIUS,first.S;h=first.cap_dot(V,ax);d=np.sum(V*V,axis=-1)
            for sign in (1.,-1.):
                rows.append(d+S*S+2*sign*r*S-2*(S+sign*r)*h)
                D=V+sign*r*N
                rows.append(np.sum(D*D,axis=-1)+S*S-2*S*first.cap_dot(D,ax)-r*r)
        contact(self.native-O,self.normals,a)
        contact(self.native-P,self.normals,b)
        contact(P+first.S*nb-O,nb,a)
        contact(O+first.S*na-P,na,b)
        for par,ax in ((p,a),(q,b*SIG)):
            rows.append(np.array([par[2]+first.S*((np.cos(first.CUT)-1)*ax[2]-np.sin(first.CUT)*np.hypot(*ax[:2]))-.015]))
        return rows

    def pose_score(self,x,steps=40):
        return rigid.rms_proposal(self.xs,self.target(x),steps)


def improve(model,x0):
    x=x0.copy();history=[];ids=[set() for r in model.slacks(x)]
    phase=2*np.pi*model.p/48
    box=2*[(-.80,.80),(-.80,.80),(.57,1.61),(-.88,.88),(-.88,.88),(phase-.76,phase+.76)]
    for j in range(12):
        rows=model.slacks(x)
        for row,idx in zip(rows,ids):idx.update(map(int,np.argsort(row)[:4]))
        key=[np.array(sorted(s)) for s in ids]
        _,weights=model.pose_score(x,190);mean=model.xs-weights@model.xs
        def score(xx):
            Y=model.target(xx);Y-=weights@Y
            C=(mean*weights[:,None]).T@Y
            return weights@(np.sum(mean*mean,axis=1)+np.sum(Y*Y,axis=1))-2*np.linalg.svd(C,compute_uv=False).sum()
        def constraints(xx):return np.concatenate([r[k] for r,k in zip(model.slacks(xx[:12]),key)])+xx[-1]
        # A squared slack of 2e-4 is a design margin on the actively priced hard conditions.
        def con(xx):return constraints(xx)-.0002
        def obj(xx):return -score(xx[:12])+250*xx[-1]+1e-5*np.sum((xx[:12]-x0)**2)
        ss=max(0.,-min(con(np.r_[x,0.])))
        sol=minimize(obj,np.r_[x,ss],method='SLSQP',bounds=box+[(0.,3.)],constraints=[dict(type='ineq',fun=con)],
                     options=dict(maxiter=39,ftol=2e-9))
        xx=sol.x[:12];errs=[float(d.min()) for d in model.slacks(xx)]
        step=float(np.linalg.norm(xx-x));x=xx
        history.append(dict(pose=x.tolist(),slacks=errs,step=step,work_slack=float(sol.x[-1]),status=int(sol.status)))
        if step<2e-5 and min(errs)>=.0002-sol.x[-1]-2e-7:break
    return x,history


def main(args,cfg):
    tic=time.perf_counter();ctx.prec=160;op=cfg['independent_poles']
    raw=v.yaw.receiver.op.prior.before.read(args.input/'native',cfg['native']['samples'])
    wide=v.yaw.receiver.old.ports.world.Wide(raw,2)
    arr=np.load(args.input/'graph_return'/cfg['graph_return']['paths']['name']);U=arr['upper']/int(arr['scale'])
    old=json.loads((args.input/'pose_return'/cfg['pose_return']['history']['name']).read_bytes())
    result=dict(status='running',phases=[],candidates=[])
    hist=[]
    def save():
        result['seconds']=time.perf_counter()-tic
        (args.out/'summary.json').write_text(json.dumps(result,allow_nan=False)+'\n')
    save()
    for q in op['native_nodes']:
        model=Pair(wide,U,q);violation=model.check_source()
        rec=dict(native_node=q,phase_of_48=q/20,real_native_only_excess=violation);result['phases'].append(rec)
        if violation>0:continue
        seeds=[]
        for st in old['states']:
            for tag in ('height_stage','amplitude_stage'):
                row=st[tag]
                if min(row['slacks'])<-.002:continue
                for sign in (np.ones(6),HALF):
                    seed=np.array(row['pose'])*sign
                    seed[-1]+=(model.p-st['lower_phase'])*2*np.pi/48
                    seeds.append(seed)
        # Pair only distinct actual transferred attitudes; no re-evaluation of the earlier one-pole fit.
        seeds=np.unique(np.round(seeds,12),axis=0)
        options=[]
        for i,l in enumerate(seeds):
            for jj,rr in enumerate(seeds):
                if jj<i:continue
                x=np.r_[l,rr];margin=min(d.min() for d in model.slacks(x));score,_=model.pose_score(x,25)
                options.append((score-3*max(0.,-margin),i,jj,x))
        options.sort(key=lambda r:r[0],reverse=True)
        chosen=[]
        for _,i,j,x in options:
            if all(np.linalg.norm(x-t)>.08 for t in chosen):chosen.append(x)
            if len(chosen)==op['starts']:break
        rec['seeds']=len(options)
        for start in chosen:
            x,history=improve(model,start);target=model.target(x,True);_,ww=model.pose_score(x,520)
            lower=rigid.certify_rms(model.src,target,ww);errs=[float(a.min()) for a in model.slacks(x)]
            result['candidates'].append(dict(node=q,pose=x.tolist(),hard_macro_floor=lower,slacks=errs,exchanges=len(history)))
            hist.append(history);save()
    pp=args.out/'independently-tilted-caps.json'
    pp.write_text(json.dumps(dict(candidates=result['candidates'],history=hist),separators=(',',':'))+'\n')
    result.update(status='complete',field=v.f.donor.digest(pp));save()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('input','out','config'):p.add_argument('--'+k,type=Path,required=True)
    args=p.parse_args();args.out.mkdir(exist_ok=True);main(args,json.loads(args.config.read_bytes()))
