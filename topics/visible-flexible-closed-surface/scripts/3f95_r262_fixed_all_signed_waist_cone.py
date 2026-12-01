"""Price all signed eigen-directions on a sampled fixed-metric waist after a real layer."""
import argparse
from fractions import Fraction
from hashlib import sha256
from importlib import import_module
from pathlib import Path
import json
import sys
import tempfile

import numpy as np
from scipy.optimize import linprog

P=import_module('3f95_r262_enriched_fixed_waist_descent')
M=P.M


def extend(base,definitions,directions):
    if len(definitions)!=len(directions):raise ValueError('missing field definition or direction')
    for definition,archive in zip(definitions,directions):
        row=json.loads(Path(definition).read_bytes())
        if row['parent']!=base.physical or sha256(Path(archive).read_bytes()).hexdigest()!=row['direction_archive']:
            raise ValueError('wrong incoming enrichment')
        base=M.Family(base,archive,Fraction(*row['exact_scale']))
        if base.physical!=row['physical'] or base.original.metric_id!=row['initial_metric']:
            raise ValueError('incoming enriched field or fixed target differs')
    return base


def dot(x,y):return np.sum(x*y,axis=-1)


def extremes(v):
    a,b,c=v.T
    d=np.hypot((a-c)/2,b);s=(a+c)/2
    return s+d,s-d,np.arctan2(2*b,a-c)/2


class Rays:
    def __init__(self,basis,dirs,source,peak):
        rows=[]
        for j,x,u,h,ref,six in source():
            # The Cholesky factors use the true generally nondiagonal
            # tangent Gram of the very same x,u at time zero.
            e0=dot(ref[1],ref[1]);f0=dot(ref[1],ref[2])
            m=1/np.sqrt(dot(ref[2],ref[2])-f0*f0/e0);n=-m*f0/e0
            le=1/np.sqrt(e0)
            v=le[...,None]*six[1];w=n[...,None]*six[1]+m[...,None]*six[2]
            c0=np.stack((dot(v,v)-1,dot(v,w),dot(w,w)-1),axis=-1)/peak
            f=basis.factors(j,x,u,h);dv=[];dw=[]
            for d in dirs:
                av,aw=basis.jets(d,f,((1,0),(0,1)))
                dv.append((le[...,None]*av).reshape(-1,3))
                dw.append((n[...,None]*av+m[...,None]*aw).reshape(-1,3))
            rows.append((c0.reshape(-1,3),v.reshape(-1,3),w.reshape(-1,3),
                         np.stack(dv,axis=1),np.stack(dw,axis=1)))
        self.c0,self.v,self.w,self.dv,self.dw=[np.concatenate(x,axis=0) for x in zip(*rows)]
        self.peak=peak;self.dirs=dirs;self.count=len(dirs)
        scales=[]
        for k in range(len(dirs)):
            av=self.dv[:,k];aw=self.dw[:,k]
            lin=np.stack((2*dot(self.v,av),dot(self.v,aw)+dot(self.w,av),2*dot(self.w,aw)),axis=-1)/peak
            hi,lo,_=extremes(lin);scales.append(max(np.max(hi),-np.min(lo)))
        self.scales=np.array(scales)
        if np.any(~np.isfinite(self.scales)) or self.scales.min()<=0:raise ValueError('nonpositive full-site column scale')
        self.dv/=self.scales[None,:,None];self.dw/=self.scales[None,:,None]

    def price(self,z):
        av=np.einsum('irk,r->ik',self.dv,z);aw=np.einsum('irk,r->ik',self.dw,z)
        lin=np.column_stack((2*dot(self.v,av),dot(self.v,aw)+dot(self.w,av),2*dot(self.w,aw)))/self.peak
        quad=np.column_stack((dot(av,av),dot(av,aw),dot(aw,aw)))/self.peak
        affine=self.c0+lin
        pos,negative,angle=extremes(affine+quad)
        _,neg,angled=extremes(affine)
        upper=np.r_[pos,-neg]
        actual=max(pos.max(),-negative.min())
        if actual>upper.max()+1e-11:raise ArithmeticError('quadratic negative branch violates its Loewner upper')
        return upper,actual,(angle,angled+np.pi/2),av,aw

    def cuts(self,indices,angles,av,aw):
        size=len(self.v);i=indices%size
        positive=indices<size
        theta=np.where(positive,angles[0][i],angles[1][i])
        p=np.cos(theta);q=np.sin(theta)
        J=p[:,None]*self.v[i]+q[:,None]*self.w[i]
        D=p[:,None,None]*self.dv[i]+q[:,None,None]*self.dw[i]
        add=p[:,None]*av[i]+q[:,None]*aw[i]
        signed=np.where(positive,1.,-1.)
        slope=signed[:,None]*2*np.einsum('ik,irk->ir',J+positive[:,None]*add,D)/self.peak
        C=self.c0[i];offset=signed*(p*p*C[:,0]+2*p*q*C[:,1]+q*q*C[:,2])-positive*dot(add,add)/self.peak
        return slope,offset

    def solve(self,radius,loops=28,count=120):
        z=np.zeros(self.count);W=[];b=[];best=np.inf;winner=z.copy()
        ep=0.;report=[]
        for it in range(loops+1):
            upper,actual,angles,av,aw=self.price(z)
            U=float(upper.max())
            if U<best:best=U;winner=z.copy()
            report.append((it,U,float(actual),float(ep)))
            if it and U-ep<2e-7:break
            if it==loops:break
            ids=np.argpartition(upper,-min(count,len(upper)))[-count:]
            ids=ids[upper[ids]>=max(ep+1e-9,U-.12)]
            if not len(ids):ids=np.array([np.argmax(upper)])
            J,c=self.cuts(ids,angles,av,aw);W.extend(J);b.extend(c)
            jj=np.asarray(W);B=np.r_[np.asarray(b)*-1,radius]
            nn=self.count
            cons=np.vstack((np.c_[jj,-jj,-np.ones(len(b))],np.r_[np.ones(2*nn),0.]))
            opt=linprog(np.r_[np.zeros(2*nn),1.],A_ub=cons,b_ub=B,bounds=[(0,None)]*(2*nn)+[(None,None)],method='highs')
            if not opt.success:raise ArithmeticError(opt.message)
            z=opt.x[:nn]-opt.x[nn:2*nn];ep=opt.x[-1]
        upper,actual,*_=self.price(winner)
        c=winner/self.scales
        return np.tensordot(c,self.dirs,axes=(0,0)),dict(actual_linear_model_sites=len(self.v),
            total_signed_sites=2*len(self.v),cut_count=len(b),radius=radius,cone_upper=float(upper.max()),
            model_epigraph_lower_observation=float(ep),numerical_pricing_gap=best-ep,
            true_unit_peak_ratio=float(actual),coordinates=c.tolist(),raw_column_scales=self.scales.tolist(),
            last_rows=report[-2:],full_coefficient_dimension=int(self.dirs[0].size),
            physically_selected_direction_count=self.count)


def real_trials(f,basis,d,specs,alphas):
    peaks=[]
    for spec in specs:
        obs=np.zeros(len(alphas))
        for j,x,u,h,ref,six in P.sample(f,spec):
            av,aw=basis.jets(d,basis.factors(j,x,u,h),((1,0),(0,1)))
            trial=np.copy(six)
            for k,a in enumerate(alphas):
                trial[1]=six[1]+a*av;trial[2]=six[2]+a*aw
                obs[k]=max(obs[k],np.max(M.rows(ref,trial)[0]))
        peaks.append(obs.tolist())
    return np.asarray(peaks)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--definition',type=Path,required=True);p.add_argument('--inputs',nargs='+',type=Path,required=True)
    p.add_argument('--earlier-definition',nargs='*',type=Path,default=[])
    p.add_argument('--earlier-direction',nargs='*',type=Path,default=[])
    p.add_argument('--expected-parent',required=True);p.add_argument('--expected-metric',required=True)
    p.add_argument('--spans',type=int,default=128);p.add_argument('--modes',type=int,default=16);p.add_argument('--order',type=int,default=8)
    p.add_argument('--radius',type=float,default=4.);p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        sys.argv=[sys.argv[0],'--out',tmp]
        base=P.C.load_family(a.definition,*a.inputs)
    f=extend(base,a.earlier_definition,a.earlier_direction)
    if f.physical!=a.expected_parent or f.original.metric_id!=a.expected_metric:raise ValueError('foreign physical parent or comparison metric')
    b=M.Basis(f,a.spans,a.modes,a.order)
    g=[(9,71,4,.37),(13,103,6,.63)]
    def samples():return (x for spec in g for x in P.sample(f,spec))
    peak=max(float(M.rows(x[-2],x[-1])[0].max()) for x in samples())
    print(json.dumps(dict(stage='full signed parent sampled',parent=f.physical,peak=peak,shape=b.shape)),flush=True)
    ds=P.directions(b,samples,peak)
    rays=Rays(b,ds,samples,peak);d,rr=rays.solve(a.radius)
    print(json.dumps(dict(stage='all signed affine/quadratic rays priced',**rr),allow_nan=False),flush=True)
    scales=np.array([0.,1.,.75,.5,.25,.125,.0625,.03125,.015625,.0078125])
    peaks=real_trials(f,b,d,[*g,(19,129,9,.3125)],scales)
    chosen=int(np.argmin(peaks.max(axis=0)))
    row=dict(stage='real nonlinear new fixed trials',fixed=f.original.metric_id,
             grids=[*g,(19,129,9,.3125)],scales=scales.tolist(),peaks=peaks.tolist(),best_index=chosen,
             best_scale=float(scales[chosen]),observer_physical_acceptance_pending=True)
    print(json.dumps(row),flush=True)
    if not chosen:return
    field,ident=b.identity(d)
    np.savez_compressed(a.out,control=d,field=field,identity=json.dumps(ident,sort_keys=True))
    print(json.dumps(dict(direction=field,archive=sha256(a.out.read_bytes()).hexdigest(),**row)),flush=True)


if __name__=='__main__':main()

