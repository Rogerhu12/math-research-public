"""Apply true harmonic-density and period loads to the full physical normal graph, preserving actual geometry and marked motion."""
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import linprog

import graph
import density
import mass
import periods
import center
from sections import signed_witness

TAU=2*np.pi
NT=9
NC=len(graph.LABELS)
SHIFT=np.array([.04,0.])


class Family:
    def __init__(self,src):
        old=json.loads((src/'released-spatial-axes-and-both-true-periods.json').read_text())
        record=json.loads((src/'constant-normal-holonomy-physical-axes-and-nonround-fields.json').read_text())
        retained=np.load(src/'restored-entire-physical-period-path.npz')
        self.model=mass.Complete(old,next(b for b in record['branches'] if b['target']==1.))
        self.path=PchipInterpolator(retained['control_time'],retained['controls'],axis=0)
        self.cache={}
        x=self.seed(0.).X;tab=graph.tables(99,105,.23)
        self.area=TAU**2*np.mean(np.linalg.norm(np.cross(graph.rectangular(x,tab,1,0),
                                                         graph.rectangular(x,tab,0,1)),axis=-1))

    def seed(self,t):
        if t not in self.cache:
            v=self.path(t)*periods.SCALE
            b,_,_=self.model.axis(t,v[:24],257)
            sec=mass.Section(b,periods.BASE+v[24:],self.model.tar,111,119)
            self.cache[t]=graph.Seed(sec)
        return self.cache[t]

    def states(self,C,ts,shape=(35,41)):
        cp=PchipInterpolator(np.linspace(0,1,len(C)),C,axis=0)
        return [graph.Surface(self.seed(float(t)),cp(t),self.area,shape) for t in ts]


def measured(st,ts,geom=(47,55),world=(13,17),der=False,heat=5):
    gs=[];pos=[];info=[];K=[];ij=[];marg=[]
    mat=mass.grid(*world,.291).reshape(-1,2)/TAU
    for i,(o,t) in enumerate(zip(st,ts)):
        z=o.geom(*geom,.187,None if i==0 else r,der)
        if der:g,dk=z;K.append(dk)
        else:g=z
        if i==0:r=g['D']/10
        x,h,e,j=o.inverse(mat+t*SHIFT);gs.append(h);info.append(g);marg.append((e,j))
        if i in (0,len(st)-1):pos.append(x)
    pp=np.array([o.periods()[0] for o in st])
    shifts=np.array([-o.P.U[0,0]-t*SHIFT for o,t in zip(st,ts)])
    val=density.objective([o.P for o in st],shifts,order=heat,side=2*heat+9,
                          gamma=24,eta=12,loads=der)
    if der:fej,raw,trans=val
    else:fej=val
    D=info[0]['D'];out=dict(focal=max(v['focal'] for v in info),ball=min(v['ball'] for v in info),
                             period_range=np.ptp(pp,axis=0).tolist(),area_check=max(abs(v['area_check']) for v in info),
                             D0=D,D1=info[-1]['D'],macro=[signed_witness(*pos,s)['lower']/D for s in (1,-1)],
                             pair=mass.alt(gs),density_value=fej['value'],density_peak=fej['peak_true_mesh_log_range'],
                             chart_min_det=min(q[1] for q in marg),inverse_res=max(q[0] for q in marg))
    if not der:return out,np.array(gs)
    grad=[]
    for o,l,b in zip(st,raw,trans):
        P=o.P;point=np.zeros(P.shape);point[0,0]=1.
        w=density.adj.gradient(P.solve(point),P.k,P.l)[...,None]*(-b)
        q=w@P.D.swapaxes(-1,-2);A=-(q+q.swapaxes(-1,-2))/2
        tr=np.sum(A*P.C,axis=(-2,-1))
        S=.5*tr[...,None,None]*P.inverse-P.density[...,None,None]*(P.inverse@A@P.inverse)
        grad.append(o.tangent_load(l+2*S@P.T))
    return out,(np.array(grad),K,pp,np.array(gs))


def direction(st,dat,val,trust):
    gradient,curv,per,gs=dat;n=len(st);D=val['D0'];r=D/10
    mean=(per.max(0)+per.min(0))/2;local=[]
    for i,o in enumerate(st):
        A=o.periods()[1];J=A.T@np.linalg.inv(A@A.T+1e-11*np.eye(2))
        grad=gradient[i];q=-(grad-J@(A@grad))
        v=np.column_stack([J,q])
        v/=np.maximum(1e-8,np.max(abs(v),axis=0))
        local.append((v,A@v,grad@v))
    nvar=3*n+3
    bounds=[(-trust,trust)]*(3*n)+[(-.008,.008),(-.008,.008),(0.,None)]
    rows=[];rhs=[];obj=np.zeros(nvar);obj[-1]=12.
    for i,(V,J,g) in enumerate(local):
        sl=slice(3*i,3*i+3);obj[sl]=g
        k,dk,dd=curv[i]
        for j in range(len(k)):
            z=np.zeros(nvar);z[:3]+=.10*k[j]*(curv[0][2]@local[0][0]);z[sl]+=r*(dk[j]@V)
            rows.append(z);rhs.append(.991-r*k[j])
        for j in (0,1):
            for sg in (-1,1):
                z=np.zeros(nvar);z[sl]=sg*J[j];z[3*n+j]=-sg;z[-1]=-1
                rows.append(z);rhs.append(-sg*(per[i,j]-mean[j]))
        if i==0:
            z=np.zeros(nvar);z[sl]=dd@V;rows.append(z);rhs.append(.04)
    sol=linprog(obj,A_ub=np.array(rows),b_ub=np.array(rhs),bounds=bounds,method='highs')
    if not sol.success:return None,dict(status=sol.message)
    return np.array([v@sol.x[3*i:3*i+3] for i,(v,j,g) in enumerate(local)]),dict(
               status=sol.message,cone_rows=len(rhs),period_epigraph=sol.x[-1],
               shape_gradient=float(sum(sol.x[3*i:3*i+3]@g for i,(_,_,g) in enumerate(local))))


def merit(v):return v['density_value']+6*max(v['period_range'])


def main():
    root=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    model=Family(root);C=np.zeros((NT,NC));ts=np.linspace(0,1,NT);hs=np.linspace(0,1,17)
    st=model.states(C,ts);baseline,dat=measured(st,ts,der=True)
    held,_=measured(model.states(C,hs,(47,55)),hs,(61,69),(19,23))
    rep=dict(labels=graph.LABELS,initial=baseline,initial_held=held,accepted=[],controls=C.tolist(),area=model.area)
    file=out/'complete-normal-bour-field-and-all-physical-gates.json'
    def save():file.write_text(json.dumps(rep,indent=1))
    save();print('whole normal physical starting field',held,flush=True)
    # One physical coefficient direction tests the anchor response, the world
    # normal displacement and the two marked period derivatives together.
    i=4;d=np.sin(np.arange(NC)+1.);d/=np.linalg.norm(d);eps=2e-4;fd=[]
    for sign in (1,-1):
        u=list(st);u[i]=graph.Surface(st[i].seed,sign*eps*d,model.area)
        o,_=measured(u,ts);fd.append(np.r_[o['density_value'],u[i].periods()[0]])
    actual=(fd[0]-fd[1])/(2*eps);analytic=np.r_[dat[0][i]@d,st[i].periods()[1]@d]
    rep['physical_fd']=[actual.tolist(),analytic.tolist()];save();print('complete mass and periods actual FD',actual,analytic,flush=True)
    if np.max(abs(actual-analytic))>1e-5:raise ArithmeticError('anchored physical derivative check')
    for step in range(6):
        d,pred=direction(st,dat,baseline,.21)
        print('spatial full-surface proposal',step,pred,flush=True)
        if d is None:break
        moved=False
        for a in (1.,.5,.25,.125,.0625,.03125):
            cc=C+a*d
            try:
                now=model.states(cc,ts);r,_=measured(now,ts)
                if r['focal']>1 or r['ball']<-5e-8 or min(r['macro'])<.305:continue
                hh,_=measured(model.states(cc,hs,(47,55)),hs,(61,69),(19,23))
            except (ArithmeticError,ValueError,np.linalg.LinAlgError):continue
            if hh['focal']>.994 or hh['ball']<-5e-8 or min(hh['macro'])<.303 or hh['D1']-hh['D0']<.080:continue
            if merit(hh)>=merit(held)-1e-6 or hh['pair']>held['pair']+.015:continue
            C=cc;st=now;held=hh;baseline,dat=measured(st,ts,der=True);rep['controls']=cc.tolist()
            rep['accepted'].append(dict(factor=a,held=hh,model=pred));save();moved=True
            print('accepted true complete physical normal field',step,a,hh,flush=True);break
        if not moved:break
    ht=np.linspace(0,1,33);last=model.states(C,ht,(57,65))
    final,metrics=measured(last,ht,(89,101),(27,33),heat=9);rep['final']=final;save()
    np.savez_compressed(out/'whole-physical-normal-graph-metrics-and-same-harmonic-atlas.npz',
                        metric=metrics,time=ht,controls=C,control_time=ts,shift=SHIFT,labels=graph.LABELS,area=model.area)
    print('independent whole normal graph geometry and marked harmonic metric',final,flush=True)


if __name__=='__main__':
    main()
