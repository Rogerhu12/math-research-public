"""Whole fitted waist with stationary rolled Cauchy shoulders, long Hermite traces and exact inner returns."""
import argparse
import hashlib
import importlib.util
import json
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import numpy as np

sp=importlib.util.spec_from_file_location('stationary',Path(__file__).with_name('3f95_strong_waist_rich_stationary_rolled_family.py'))
S=importlib.util.module_from_spec(sp);sp.loader.exec_module(S)
H=S.load('3f95_strong_waist_complete_rolled_shoulder')
R0=1.02


def axis(r,z,u):
    co,sn=np.cos(u),np.sin(u)
    er=np.stack((co,sn,co*0),axis=-1)[None];et=np.stack((-sn,co,co*0),axis=-1)[None]
    r,dr,dd=(v[:,None,None] for v in r)
    out=np.stack((r*er,dr*er,r*et,dd*er,dr*et,-r*er))
    for i,v in ((0,z[0]),(1,z[1]),(3,z[2])):out[i,...,2]+=v[:,None]
    return out


class Whole(S.Family):
    def __init__(self,parent,metric,inputs=(),inside=.48,outside=1.44):
        super().__init__(parent,metric)
        self.rf=self.m.rf;self.flat=self.m.flat;self.width=self.m.width;self.bs=self.m.bs
        self.sleeves=[];self.rb=R0;self.inside=inside;self.outside=outside
        if not .45<inside<.85 or not 1.35<outside<1.47:raise ValueError('outside complete material rings')
        self.identity.update(whole_source=S.sha(__file__),trace_source=S.sha(H.__file__),inside=inside.hex(),outside=outside.hex())
        if inputs:
            upper,lower,report=map(Path,inputs)
            proof=json.loads(report.read_text())
            for top,path in ((True,upper),(False,lower)):
                af=S.sha(path);entry=next((v for v in proof if v['upper']==top and v['archive']==af and v['target']==parent.original.metric_id),None)
                if entry is None:raise ValueError('shoulder side, field or fitted metric differs')
                sleeve=H.R.Shoulder(path)
                if abs(sleeve.radii[0]-R0)>1e-14 or not R0<sleeve.radii[-1]<1.12:raise ValueError('invalid shoulder radial domain')
                self.sleeves.append(sleeve)
            if not np.array_equal(self.sleeves[0].radii,self.sleeves[1].radii):raise ValueError('two boundary radii differ')
            self.rb=float(self.sleeves[0].radii[-1])
            self.identity['sleeves']=[S.sha(upper),S.sha(lower)];self.identity['physical_receipt']=S.sha(report)
        self.physical=S.identity({k:v for k,v in self.identity.items() if k not in ('metric','metric_kind','physical_receipt')})
    @lru_cache(maxsize=8)
    def edges(self,upper,key):
        u=np.frombuffer(key,dtype='<f8')
        if self.sleeves:ang=self.sleeves[0 if upper else 1].angles(u)
        else:ang=(H.R.seam_tables(self.collar.roll,u),None)
        (gamma,e,a),basis=ang
        sign=-1 if upper else 1
        er=np.stack((np.cos(u),np.sin(u),np.zeros_like(u)),axis=-1)
        et=np.stack((-np.sin(u),np.cos(u),np.zeros_like(u)),axis=-1)
        directions=(er,et,-er);out=[]
        for idx,r in ((0,R0),(-1,self.rb)):
            table=np.empty((3,3,len(u),3));l=r-R0
            for j in range(3):
                base=(gamma[j]+l*e[j]+.5*l*l*a[j],e[j]+l*a[j],a[j])
                for i in range(3):
                    fitted=(basis[j]@self.sleeves[0 if upper else 1].co[idx,i]).real if self.sleeves else 0.
                    w=base[i]+fitted
                    w=w.copy();w[:,2]*=sign
                    table[i,j]=w-(r*directions[j] if i==0 else directions[j] if i==1 else 0.)
            out.append(table)
        return ang,out
    def herm(self,r,upper,u,outer):
        edge=self.rb if outer else R0
        scale=self.outside-edge if outer else self.inside-edge
        t=(r-edge)/scale
        _,tables=self.edges(upper,np.asarray(u,dtype='<f8').tobytes())
        z=np.zeros((6,len(r),len(u),3))
        live=(t>=-2e-14)&(t<1)
        if np.any(live):
            table=tables[int(outer)];t=np.clip(t[live],0,1)
            weights=[H.hermite(t,scale,i) for i in range(3)]
            for n,(i,j) in enumerate(H.ORDERS):z[n,live]=np.einsum('mt,muc->tuc',weights[i],table[:,j])
        return z
    def six(self,j,x,u,h=0.):
        x=np.asarray(x);u=np.asarray(u);old=self.base.six(j,x,u,h)
        r,z,_,_,dr,dz,_,_,dd,ddz,*_=self.original.old._data(j,x)
        upper=j<3;outer=j in (0,1,4,5)
        base=axis((r,dr,dd),(z,dz,ddz),u)
        if outer:
            # Multiply the entire actual non-axisymmetric parent excess by a
            # zero-two-jet factor at the new shoulder and by one at the equator.
            scale=self.outside-self.rb
            t=np.clip((r-self.rb)/scale,0,1)
            w=np.stack((t**3*(10-15*t+6*t*t),30*t*t*(1-t)**2/scale,60*t*(1-t)*(1-2*t)/scale**2))
            chart=np.stack((w[0],w[1]*dr,w[2]*dr**2+w[1]*dd))
            result=base+S.multiply(old-base,chart)+S.apply_radial(self.herm(r,upper,u,True),dr,dd)
        else:
            result=old+S.apply_radial(self.herm(r,upper,u,False),dr,dd)
            nodes=(Q(1,5),Q(1,2),Q(2))
            for i,k in enumerate(nodes):
                a,b=[q for q in nodes if q!=k];weight=float((-1-a)*(-1-b)/((k-a)*(k-b)));rate=float(k)
                frozen=1+rate*(1-r);take=(frozen>=1-1e-14)&(frozen<R0)
                if not np.any(take):continue
                rr=np.clip(frozen[take],1.,R0)
                diff=S.bare_difference(rr,u,self.collar,upper)-self.herm(rr,upper,u,False)
                result[:,take]+=weight*S.apply_radial(diff,-rate*dr[take],-rate*dd[take])
        if j in (1,4):
            mask=r<=R0+1e-15
            if np.any(mask):
                actual=np.stack(self.collar.six(np.clip(r[mask],1.,R0),u,0.,upper,True))
                result[:,mask]=S.apply_radial(actual,dr[mask],dd[mask])
            active=(r>R0+1e-15)&(r<=self.rb)
            if self.sleeves and np.any(active):
                ang,_=self.edges(upper,np.asarray(u,dtype='<f8').tobytes())
                sleeve=self.sleeves[0 if upper else 1]
                p=np.stack([sleeve.jets(float(v),ang) for v in r[active]],axis=1)
                p[...,2]*=(-1 if upper else 1);p[0,...,2]+=(1 if upper else -1)*self.m.h
                result[:,active]=S.apply_radial(p,dr[active],dd[active])
        return result


def load_family(position,reference,overlay,height,ray,config,*sleeves):
    base=S.P.load_family(position,reference,overlay,height,ray)
    with np.load(config,allow_pickle=False) as z:
        f=Whole(base,str(z['metric']),sleeves,float(z['inside']),float(z['outside']))
        if str(z['physical'])!=f.physical or str(z['target'])!=f.original.metric_id:raise ValueError('different actor, shoulder field or metric')
    return f



def phase_score(f,nrad=37,nang=79,nphase=11):
    u=2*np.pi*(np.arange(nang)+.263)/nang
    hs=np.linspace(0,np.pi/3,nphase)
    peak={'gram':(-1.,None),'curvature':(-1.,None),'fixed_branch_margin':(1e9,None),'exact_curvature_budget_debt':(-1.,None)}
    def record(key,val,j,x,h,mask=None,small=False):
        if mask is not None and not mask.any():return
        a=val if mask is None else np.where(mask,val,np.inf if small else -np.inf)
        idx=np.unravel_index(np.argmin(a) if small else np.argmax(a),a.shape)
        v=float(a[idx]);old=peak[key][0]
        if (small and v<old) or (not small and v>old):peak[key]=(v,[j,float(x[idx[0]]),float(u[idx[1]]),float(h)])
    for j in range(6):
        x=np.unique(np.r_[np.linspace(0,1,nrad),(np.arange(nrad-1)+.37)/(nrad-1),.045,.21,.81,.979])
        if j in (1,4):
            for r in (1.02,f.rb):
                t=(f.m.rf-r)/f.m.flat if j==1 else (r-1)/f.m.flat
                x=np.unique(np.r_[x,np.clip(t+np.array([-1e-5,0,1e-5]),0,1)])
        g,_,K=f.original.geometry(j,x,u);lg=np.linalg.inv(np.linalg.cholesky(g))
        for hi,h in enumerate(hs):
            z=f.six(j,x,u,h);v=np.stack((z[1],z[2]),axis=-2)
            I=v@v.swapaxes(-1,-2);ia=np.linalg.inv(np.linalg.cholesky(I))
            n=np.cross(z[1],z[2]);n/=np.linalg.norm(n,axis=-1)[...,None]
            ll,mm,nn=[np.sum(n*a,axis=-1) for a in z[3:]]
            II=np.stack((ll,mm,mm,nn),axis=-1).reshape(I.shape)
            eigen=np.linalg.eigvalsh(ia@II@ia.swapaxes(-1,-2))
            if hi==0:sgn=np.where(eigen.sum(axis=-1)>=0,1.,-1.)
            minroot=np.where(sgn>0,eigen[...,0],-eigen[...,1])
            record('curvature',np.max(abs(eigen),axis=-1),j,x,h)
            gram=lg@I@lg.swapaxes(-1,-2)-np.eye(2)
            record('gram',np.max(abs(np.linalg.eigvalsh(gram)),axis=-1),j,x,h)
            record('fixed_branch_margin',minroot,j,x,h,K>1e-10,True)
            record('exact_curvature_budget_debt',np.maximum(0.,K/2.7-minroot),j,x,h,K>1e-10)
    return dict(angular_count=nang,phases=nphase,threshold_target_K=1e-10,curvature_ceiling=2.7,values=peak)

def main():
    p=argparse.ArgumentParser();p.add_argument('files',nargs='*',type=Path);p.add_argument('--base-R395',action='store_true')
    p.add_argument('--sleeves',nargs=3,type=Path);p.add_argument('--metric',choices=['original','fixed-normal-marks'],required=True)
    p.add_argument('--inside',type=float,default=.48);p.add_argument('--outside',type=float,default=1.44)
    o=p.parse_args()
    if o.base_R395:
        if o.files: p.error('raw R395 has no position dependencies')
        base=S.Basic()
    else:
        if len(o.files)!=6:p.error('POSITION REFERENCE OVERLAY HEIGHT RAY CONFIG')
        base=S.P.load_family(*o.files[:5])
    f=Whole(base,o.metric,o.sleeves or (),o.inside,o.outside)
    if not o.base_R395:
        np.savez(o.files[-1],physical=f.physical,target=f.original.metric_id,metric=o.metric,inside=o.inside,outside=o.outside)
        f=load_family(*o.files,*(o.sleeves or ()))
    # Actual checks on all six charts and both sides of each physical join.
    result=S.diagnostics(f,False)
    result.pop('exact_extension_six_seam');result.pop('spatial_six_fd')
    result['actual_complete_chart_seams']=H.checks(f)
    result['independent']=phase_score(f)
    az=np.array([-.17,.018,.49,1.23]);worst=0.
    for h in (0.,np.pi/6,np.pi/3):
        for j in range(6):
            for v in (.038,.161,.442,.801,.976):
                b=np.array([v]);d=1e-6
                zero=f.six(j,b,az,h);xp=f.six(j,b+d,az,h);xm=f.six(j,b-d,az,h)
                yp=f.six(j,b,az+d,h);ym=f.six(j,b,az-d,h)
                for n,hi,lo in ((1,xp[0],xm[0]),(2,yp[0],ym[0]),(3,xp[1],xm[1]),(4,yp[1],ym[1]),(5,yp[2],ym[2])):
                    worst=max(worst,float(np.max(abs((hi-lo)/(2*d)-zero[n]))))
    if worst>2e-5:raise ArithmeticError(('full field finite difference failed',worst))
    result['actual_complete_sixjet_fd']=worst
    print(json.dumps(dict(identity=f.identity,physical=f.physical,observed=result)),flush=True)


if __name__=='__main__':main()
