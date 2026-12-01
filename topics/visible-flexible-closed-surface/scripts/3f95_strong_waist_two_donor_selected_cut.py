"""Run an actual two-ended fit after releasing the old outer Cauchy cut, with the true native Cartesian guide."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import PchipInterpolator
from scipy.spatial.transform import Rotation

spec=importlib.util.spec_from_file_location('scan',Path(__file__).with_name('3f95_strong_waist_two_donor_cut_survey.py'))
S=importlib.util.module_from_spec(spec);spec.loader.exec_module(S)
B=S.B
NativeDonors=B.Donors


class Selected(NativeDonors):
    def __init__(self,folder,physical,top,time,result):
        super().__init__(folder,physical,top,time)
        knot=result['knot'];self.shift=float(result['pose_and_material_origin'][6])
        self.newpose=np.asarray(result['pose_and_material_origin'][:6]);self.selector=result
        self.row=np.fromfile(folder/'physical.bin',dtype='<f8').reshape(217,3,3,41)[knot].copy()
        self.cut=float(np.fromfile(folder/'knots.bin',dtype='<f8')[knot])
        if self.cut!=result['v']:raise ValueError('cut coordinate mismatch')
        rg=np.linspace(self.rb,1.12,1025);E,G,_,kl=self.leftmetric.parts(rg)
        ls=cumulative_simpson(E,x=rg,initial=0)
        v=np.unique(np.r_[np.linspace(0,self.cut,4097),.045]);x=1-v if top else v
        target,gamma,kg=self.reference.geometry(self.rightchart,x,np.array([.163]))
        sp=np.sqrt(target[:,0,0,0]);rs=ls[-1]+cumulative_simpson(sp,x=v,initial=0)
        self.ss=np.r_[ls,rs[1:]];self.ff=np.r_[G,np.sqrt(target[1:,0,1,1])]
        self.length=float(rs[-1]);self.fv=PchipInterpolator(self.ss,self.ff)
        self.right_speed=float(sp[-1]);self.right_speed_v=self.native_sign*float(gamma[-1,0,0,0])*sp[-1]
        self.chart_split=ls[-1]/self.length;self.Kg=PchipInterpolator(self.ss,np.r_[kl,kg[1:,0]])
        positive=np.r_[kl,kg[1:,0]]>1e-10
        bounds=np.flatnonzero(np.diff(np.r_[False,positive,False].astype(int))).reshape(-1,2)
        self.positive_components=[(float(self.ss[i]),float(self.ss[j-1]),self.end_signs[0 if m==0 else 1]) for m,(i,j) in enumerate(bounds)]
        self.left_coord=PchipInterpolator(ls,rg);self.right_coord=PchipInterpolator(rs,v)
    def traces(self,u):
        a,b=super().traces(u)
        if not getattr(self,'shift',0.):return a,b
        _,b=super().traces(u+self.shift)
        rot=Rotation.from_rotvec([0.,0.,-self.shift]).as_matrix()
        return a,b@rot.T
    def place(self):
        self.placed=self.newpose.copy()
        a,b=self.traces(np.linspace(0,2*np.pi,281,endpoint=False))
        return [float(z.max()) for z in self.chord_test(a,b,np.zeros(6))],[float(z.max()) for z in self.chord_test(a,b,self.placed)]
    def guide(self,s,u):
        out=np.empty((6,len(s),len(u),3));mid=self.chart_split*self.length;flat=s<=mid
        for part,mask in ((True,flat),(False,~flat)):
            if not np.any(mask):continue
            if part:
                j=1 if self.upper else 4
                r=self.left_coord(np.clip(s[mask],0.,mid))
                x=(1.12-r)/.12 if self.upper else (r-1)/.12
            else:
                j=self.rightchart;v=self.right_coord(np.clip(s[mask],mid,self.length));x=1-v if self.upper else v
            z=np.moveaxis(self.reference.old.jets(j,x,u,self.time*np.pi/3),-2,0)
            target,gamma,_=self.reference.geometry(j,x,np.array([.132]))
            e=target[:,0,0,0];rate=self.native_sign/np.sqrt(e);acc=-gamma[:,0,0,0]/e
            out[:,mask]=B.W.H.S.apply_radial(z,rate,acc)
        return out
    def baseline(self,s,u):
        left,right=self.traces(u);left=self.moved(left,self.placed)
        n=24;sample=2*np.pi*np.arange(n)/n
        at=self.guide(np.asarray([0.,self.length]),sample)
        k=np.arange(9);E=np.exp(1j*u[:,None]*k);E[:,1:]*=2
        for endpoint,table in enumerate((left,right)):
            for i,idx in enumerate((0,1,3)):
                co=np.fft.rfft(at[idx,endpoint],axis=0)[:len(k)]/n
                for j in range(3):table[i,j]-=((E*(1j*k)**j)@co).real
        tab=np.concatenate((left,right));L=self.length
        out=self.guide(s,u)
        for n,(i,j) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
            poly=np.polynomial.polynomial.polyder(B.HERMITE,m=i,axis=0)
            vals=np.polynomial.polynomial.polyval(s/L,poly)*L**(np.tile(np.arange(3),2)[:,None]-i)
            out[n]+=np.einsum('kr,kuv->ruv',vals,tab[:,j])
        return out


def run(args):
    d=Selected(args.outer,args.collar,args.side=='upper',args.fraction,args.row)
    d.place()
    def make(rad,ang,off):
        s=d.length*np.unique(np.r_[0.,1.,d.chart_split,(np.arange(rad)+off)/rad])
        u=2*np.pi*(np.arange(ang)+off)/ang
        return B.Grid(d,s,u,args.spans,args.modes)
    a=make(args.rad,args.angular,.313);b=make(args.rad+13,args.angular+22,.745);c=make(args.rad+24,args.angular+44,.481)
    C=np.zeros((a.A[0].shape[1],3))
    report=lambda v:[g.values(v) for g in (a,b,c)]
    obs=report(C)
    def score(v):
        return [max(s['gram'] for s in v),max(0,max(s['curvature'] for s in v)-2.59),max(s['positive_K_cone_debt'] for s in v)]
    start=np.maximum(score(obs),[.00001,.01,.005]);price=lambda o:max(np.asarray(score(o))/start)
    print(json.dumps(dict(stage='native-guide-true-joint',cut=d.cut,upper=d.upper,time=d.time,pose=d.placed.tolist(),
                          registration=d.shift,grids=obs,binding=[B.sha(args.collar),B.D2_ID])),flush=True)
    for it in range(args.steps):
        accepted=None;best=price(obs);now=np.asarray(score(obs))
        for kw in (.035,.10,.30,.80):
            step=a.direction(C,kw)
            for scale in (1.,.55,.28,.14,.07,.035,.0125):
                trial=C+scale*step;o=report(trial);trialscore=np.asarray(score(o));p=price(o)
                if p<best-1e-9 and np.all(trialscore<=(now+np.asarray([1e-8,.0002,.0001]))):
                    best=p;accepted=(trial,o,kw,scale)
        if accepted is None:break
        C,obs,kw,scale=accepted
        print(json.dumps(dict(stage='simultaneous-joint-step',number=it+1,weight=kw,scale=scale,grids=obs)),flush=True)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(args.output,C=C,pose=d.placed,cut_knot=d.selector['knot'],shift=d.shift,side=args.side,fraction=args.fraction,
                        spans=args.spans,modes=args.modes,outer=B.D2_ID,collar=B.sha(args.collar),source=B.sha(__file__))
    independent=make(args.rad+33,args.angular+68,.823).values(C)
    print(json.dumps(dict(stage='independent-cut-joint',field=B.sha(args.output),cut=d.cut,gram=independent['gram'],
                          curvature=independent['curvature'],positive_cone_debt=independent['positive_K_cone_debt'],
                          minimum_root=independent['oriented_minimum_positive_K'])),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('collar',type=Path);p.add_argument('outer',type=Path);p.add_argument('survey',type=Path)
    p.add_argument('output',type=Path);p.add_argument('--side',choices=['upper','lower'],required=True);p.add_argument('--fraction',type=float,required=True)
    p.add_argument('--spans',type=int,default=12);p.add_argument('--modes',type=int,default=8)
    p.add_argument('--common-survey',type=Path,nargs='+');p.add_argument('--rad',type=int,default=31);p.add_argument('--angular',type=int,default=73);p.add_argument('--steps',type=int,default=6)
    a=p.parse_args();q=json.loads(a.survey.read_text())
    if q['outer']!=B.D2_ID or q['collar']!=B.sha(a.collar) or q['upper']!=(a.side=='upper') or q['fraction']!=a.fraction:
        raise ValueError('survey input mismatch')
    ordered=sorted(q['rows'],key=lambda z:z['v'])
    feasible=[z for z in ordered if z['independent_debt']<-.003]
    if a.common_survey:
        scans=[json.loads(o.read_text()) for o in a.common_survey]
        if any(t['collar']!=q['collar'] or t['outer']!=q['outer'] for t in scans):
            raise ValueError('different common survey fields')
        def common_debt(k):
            return max(next(v['independent_debt'] for v in other['rows'] if v['knot']==k) for other in scans)
        feasible=[v for v in ordered if common_debt(v['knot'])<-.003]
        a.row=feasible[0] if feasible else min(ordered,key=lambda v:common_debt(v['knot']))
    else:
        a.row=feasible[0] if feasible else min(ordered,key=lambda z:z['independent_debt'])
    run(a)
