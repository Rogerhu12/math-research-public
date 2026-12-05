"""Keep the real angular support and change only a refined positive physical height speed."""
import argparse
import json
import time
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
import r939_close_the_actual_failed_intermediate_mirror_curvature_with_zero_moment_accelerations_and_remeasure_both_rolling_sides_and_the_complete_material_metric as run

m=run.m;p=run.p;yaw=run.yaw;prev=run.prev;times=run.times;B=1/.597


def refine(law,heights):
    c=law.c.copy();t=law.spline_t.copy();sp=BSpline(t,c,5);src=law.source
    inside=lambda z:(np.asarray(z)-src.zl)/src.L
    extra=np.unique(np.r_[inside(np.linspace(.192,.234,16)),inside(heights)])
    for x in extra:
        if .001<x<.99 and np.min(np.abs(sp.t-x))>1e-8:sp=sp.insert_knot(x)
    knots=sp.t;n=len(knots)-6
    test=np.unique(np.r_[knots,np.linspace(0,1,309)])
    residual=[float(np.max(abs(BSpline(t,c,5)(test,i)-sp(test,i)))) for i in (0,1,2)]
    if residual[0]>2e-11 or residual[1]>1e-7:raise ArithmeticError('Height knot insertion changed the restored physical speed')
    law.spline_t=knots;law.n=n;law.c=sp.c.copy();law.basis=BSpline(knots,np.eye(n),5)
    law.integral=law.basis.antiderivative();law.mass=src.L*(knots[6:]-knots[:-6])/6
    law.free=np.flatnonzero((knots[:n]>=t[6]-1e-14)&(knots[6:]<=t[-7]+1e-14))
    law.bump=np.zeros(n);law.bump[law.free]=1.
    return residual


class View:
    def __init__(self,law,z,ang):
        self.z=np.unique(z);self.phi=np.unique(np.asarray(ang)%yaw.PER)
        Z,U=np.meshgrid(self.z,self.phi,indexing='ij');s=law.source
        h=[]
        for a in range(0,Z.size,1024):
            h.append(s.center(Z.ravel()[a:a+1024],U.ravel()[a:a+1024]))
        self.H=np.concatenate(h,axis=1).reshape(6,*Z.shape)
        self.bs,self.dd,_=law.tables(self.z)
    def report(self,law,c):
        l=self.bs@c;d=self.dd@c;H=law.transform(self.H,l[:,None],d[:,None])
        ev,outer,E=yaw.spectra(H.reshape(6,-1),law.r)
        a,b=np.unravel_index(int(ev.argmin()),H.shape[1:])
        return dict(center=float(ev.min()),radius=float(1/abs(outer).max()),
                    site=[float(self.z[a]),float(self.phi[b])],height=float(E.min()))
    def rows(self,law,trust):
        l=(self.bs@law.c)[:,None];lp=(self.dd@law.c)[:,None]
        h,pv,k,_,b,rho=self.H;T=np.hypot(l,pv)
        # Positive B5 partition gives l_new >= l-trust. Each frozen y
        # is in the proven convexity interval over this entire step.
        yy=np.maximum(0.,2*(l-trust));y=np.clip(b/(l/T+B*rho),-yy,yy)
        F=T**3-l*l*y*y/T+(2*b*y-B*rho*y*y)*l
        dF=3*l*T-y*y*l*(l*l+2*pv*pv)/T**3+2*b*y-B*rho*y*y
        gap=(k*l-pv*lp-B*F)/T**3
        order=np.argsort(gap,axis=1)[:,-3:];zid=np.arange(len(self.z))[:,None]
        ind=np.unique(np.r_[np.ravel_multi_index((np.broadcast_to(zid,order.shape),order),gap.shape).ravel(),
                            np.argsort(gap.ravel())[-192:]])
        j,u=np.unravel_index(ind,gap.shape);bb=self.bs[j][:,law.free];dd=self.dd[j][:,law.free]
        A=((k[j,u]-B*dF[j,u])[:,None]*bb-pv[j,u,None]*dd)/T[j,u,None]**3
        return A,-gap[j,u]


def main(args,cfg):
    tic=time.perf_counter();op=cfg['target_speed'];path,wide,n=prev.start(args,cfg);t=op['time']
    old=yaw.outer.before.Archive(args.input/'interstitial')
    row=next(v for v in old.summary['frames'] if v['time']==t);inc=old.member(row['controls'])
    paid=yaw.outer.before.Archive(args.input/'acceleration');last=paid.summary;u=paid.member(last['controls'])
    original,labels,base=path.actual(t);initial,initial_labels,_=path.actual(0.)
    s=m.Field(original.source,row['focus']['original_height'])
    if not np.array_equal(u['knots'],s.t) or not np.array_equal(u['scale'],s.scale):
        raise ArithmeticError('The retained support acceleration basis changed')
    s.co=u['coefficients'].copy();labels.co=u['labels'].copy()
    law=p.Law(s);law.c=u['height'].copy()
    if not (np.array_equal(base.weights,inc['old_frame_weights']) and np.array_equal(s.source.co,inc['density'])):
        raise ArithmeticError('Original physical center anchor changed')
    heights=[j['new_focus']['original_height'] for j in last['steps'] if 'new_focus' in j]
    angles=[j['new_focus']['angle'] for j in last['steps'] if 'new_focus' in j]
    error=refine(law,heights)
    knots=np.unique(np.r_[s.src.curve.x,s.zl+s.L*s.knots,s.zl+s.L*s.src.spline.t,
                           s.zl+s.L*law.spline_t,s.zl+s.src.d,s.zr-s.src.d])
    x=np.unique(np.r_[knots,(knots[:-1,None]+np.diff(knots)[:,None]*np.array([.124,.473,.887])).ravel()])
    second=np.unique(np.r_[heights,np.linspace(.193,.228,109),knots[(knots>.190)&(knots<.238)]])
    near=np.unique(np.r_[angles,np.linspace(1.417,1.752,157)])
    work=View(law,x,yaw.PER*(np.arange(113)+.463)/113)
    zoom=View(law,second,np.r_[near,near+np.pi])
    q=p.Quadrature(law,4,97,.481);target=p.Quadrature(initial,4,97,.481).area(initial.c,'parts')
    views=[work,zoom]
    def evaluate(c):return [v.report(law,c) for v in views]
    def merit(d):return min(x['center'] for x in d)
    doc=dict(status='working',time=t,restored_refined=last['actual_focus'],exact_insertion_errors=error,
             n_height_controls=law.n,movable=len(law.free),work=[v.H.shape[1:] for v in views],steps=[])
    def flush():
        doc['seconds']=time.perf_counter()-tic
        (args.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    best=evaluate(law.c);doc['baseline']=best
    doc['source_layouts']=[run.save(args.out,f'retained-late-lattice-{j}.npz',z=v.z,angle=v.phi,H=v.H,B=v.bs,D=v.dd) for j,v in enumerate(views)]
    flush()
    bestf=last['actual_focus']['refined']
    for j in range(op['stages']):
        trust=.13 if j<2 else .085;cc=law.c.copy()
        blocks=[v.rows(law,trust) for v in views];A=np.vstack([b[0] for b in blocks]);rhs=np.concatenate([b[1] for b in blocks])
        aa,ag=q.area(cc,'parts',True);e=np.eye(len(law.free));M=len(e)
        ineq=np.block([[A,-np.ones((len(A),1)),np.zeros((len(A),1))],
                       [e,np.zeros((M,1)),-np.ones((M,1))],
                       [-e,np.zeros((M,1)),-np.ones((M,1))]])
        limits=[(max(-trust,.46-cc[k]),min(trust,2.35-cc[k])) for k in law.free]
        sol=linprog(np.r_[np.zeros(M),1.,.001],A_ub=ineq,b_ub=np.r_[rhs,np.zeros(2*M)],
                    A_eq=np.r_[ag[law.free],0.,0.][None,:],b_eq=[target-aa],
                    bounds=limits+[(0,None),(0,trust)],method='highs-ipm')
        rec=dict(working_rows=len(A),new_angular_peaks=[],trials=[],lp=sol.message);doc['steps'].append(rec)
        if not sol.success:break
        rec['slacks']=sol.x[-2:].tolist();taken=False
        rec['proposal']=run.save(args.out,f'height-proposal-{j}.npz',delta=sol.x[:M],base=cc,free=law.free);flush()
        for scale in (1.,.67,.37,.17):
            c=cc.copy();c[law.free]+=scale*sol.x[:M];root=p.close_area(law,q,c,target)
            if root is None:rec['trials'].append(dict(scale=scale,area_root=False));continue
            c,delta=root;test=evaluate(c);record=dict(scale=scale,area_root=delta,fields=test)
            rec['trials'].append(record)
            if merit(test)<=merit(best)+.00015:continue
            law.c=c;focus=times.focus(law);record['supplied_independent_peak']=focus;flush()
            new=View(law,[focus['original_height']],[focus['angle']])
            views.append(new);rec['new_angular_peaks'].append(focus['angle'])
            best=evaluate(cc)
            if min(focus['refined'],merit(evaluate(c)))>min(bestf,merit(best))+.00015 and focus['refined']>bestf+.00005:
                best=evaluate(c);bestf=focus['refined'];rec['chosen']=scale;rec['focus']=focus;taken=True;break
            law.c=cc
        if not taken:
            law.c=cc
            if not rec['new_angular_peaks']:break
        flush()
    doc['final_views']=evaluate(law.c)
    doc['controls']=run.save(args.out,'refined-height-speed.npz',knots=law.spline_t,height=law.c,
                              acceleration=s.co,acceleration_knots=s.t,labels=labels.co)
    if any('chosen' in q for q in doc['steps']):
        cloud,field,pairs=times.both(law,n,wide,t);doc['geometry']=cloud;doc['contacts']=pairs
        doc['outer']=run.save(args.out,'complete-late-height-outer.npz',**field)
        for i,(order,na,phase) in enumerate(((3,61,.293),(4,83,.582))):
            X,U=prev.layout(order,na,phase);w,g,aux=run.mix.material(law,wide,labels,X,U)
            _,g0,_=run.mix.material(initial,wide,initial_labels,X,U)
            doc.setdefault('material',[]).append(dict(eigen=prev.old.error_spectrum(g0,g)[0],aux=aux,
                member=run.save(args.out,f'whole-material-{i}.npz',x=X,u=U,W=w,G=g,G0=g0)))
        doc['independent_area_difference']=p.Quadrature(law,6,173,.619).area(law.c,'parts')-p.Quadrature(initial,6,173,.619).area(initial.c,'parts')
    doc['status']='complete';flush()

if __name__=='__main__':
    cli=argparse.ArgumentParser()
    for key in ('config','input','out'):cli.add_argument('--'+key,type=Path,required=True)
    args=cli.parse_args();args.out.mkdir(exist_ok=True);main(args,json.loads(args.config.read_bytes()))
