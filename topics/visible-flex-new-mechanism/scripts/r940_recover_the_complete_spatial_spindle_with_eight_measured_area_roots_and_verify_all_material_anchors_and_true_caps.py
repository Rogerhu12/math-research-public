"""Compose independently chosen positive vertical speeds with a complete physical spindle movie."""
import json,sys,time
from pathlib import Path
from fractions import Fraction
import numpy as np
import r940_restore_the_complete_moving_spindle_with_all_the_flattened_focal_contact_and_area_changes_on_its_three_new_physical_frames as physical
import r940_solve_a_positive_vertical_speed_for_the_closed_area_of_each_actual_spindle_and_check_its_full_material_and_rolling_ball_responses as axial


def weights(times,t,anchors):
    if t<times[0] or t>times[-1]:
        raise ValueError("Time outside the registered spindle movie")
    i=min(len(times)-2,max(0,np.searchsorted(times,t,side='right')-1))
    s=(t-times[i])/(times[i+1]-times[i])
    b=s**3*(10+s*(-15+6*s))
    return [(j,w*anchors[j]['coefficient']) for j,w in ((i,1-b),(i+1,b))
            if w!=0 and j in anchors and anchors[j]['coefficient']!=0]


class PhysicalAreaMovie:
    def __init__(self,parent,anchors,field,measure):
        self.parent=parent
        self.initial=parent.initial
        self.ts=parent.ts
        self.anchors=anchors
        self.field=field
        self.measure=measure
        self._cache=None

    def coefficients(self,t):
        if self._cache is not None and self._cache[0]==t:
            return self._cache[1]
        active=weights(self.ts,t,self.anchors)
        if not active:
            self._cache=t,()
            return ()
        cloud=self.parent.hard(t)
        cap,cover=self.measure.old.field.lower_cap_clearance(cloud,1.49,.723,192,29)
        ceiling=float(np.min(cap[:,2])-cover-.004)
        result=[]
        for j,c in active:
            op=self.anchors[j]
            lo=op['low'];hi=min(op['requested_high'],ceiling)
            # Protect the complete cap and smoothly turn off a profile if its band disappears.
            width=hi-lo
            if width<=.075:continue
            s=min(1.,(width-.075)/.035)
            result.append((c*s**3*(10+s*(-15+6*s)),lo,hi))
        if 1+sum(min(0.,co) for co,_,_ in result)<=0:
            raise ArithmeticError("The global positive speed bound changed")
        self._cache=t,tuple(result)
        return self._cache[1]

    def law(self,t,z):
        speed=np.ones_like(z);second=np.zeros_like(z);shift=np.zeros_like(z)
        for co,lo,hi in self.coefficients(t):
            B,Bz,F=self.field.profile(z,lo,hi)
            speed+=co*B;second+=co*Bz;shift+=co*F
        return speed,second,shift

    def hard(self,t):
        data=self.parent.hard(t)
        X,N=data[:2]
        speed,second,d=self.law(t,X[:,2])
        if np.any(speed!=1) or np.any(second!=0):
            raise ValueError("A registered hard point entered the active speed band")
        old=X.copy();old[:,2]+=d
        return (old,N,*data[2:])

    def eval(self,t,x,u,second=True):
        obj=self.parent.eval(t,x,u,True)
        if not self.coefficients(t):
            if not second:obj.pop('acc',None)
            return obj
        W=self.measure.pack(obj)
        v,second_z,d=self.law(t,W[0,:,2])
        out=W.copy()
        out[0,:,2]+=d
        out[1:3,:,2]*=v
        for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
            out[k,:,2]=v*W[k,:,2]+second_z*W[i,:,2]*W[j,:,2]
        fields,_,_=self.measure.area.forms(out,obj['N'])
        obj.update(fields,frame=fields['T'],I=fields['G'])
        if not second:obj.pop('acc',None)
        return obj

class Movie(PhysicalAreaMovie):
    def __init__(self,cfg,src,parent=None):
        base=parent if parent is not None else physical.Movie(cfg,src)
        anchors={}
        for name in cfg['whole_area_roots']['profiles']:
            with np.load(Path(src)/name) as data:
                j=int(data['index'])
                if j in anchors or j<=0 or float(data['time'])!=base.ts[j]:
                    raise ValueError("The registered area coefficient belongs to a different material time")
                anchors[j]={q:float(data[q]) for q in ('coefficient','low','requested_high')}
                if float(data['high'])>anchors[j]['requested_high'] or not -.16<=anchors[j]['coefficient']<=.16:
                    raise ArithmeticError("Unexpected physical area root")
        if sorted(anchors)!=list(range(1,len(base.ts))):raise ValueError("A positive material time has no selected physical speed")
        super().__init__(base,anchors,axial,axial.parent)


class StoredFrame:
    def __init__(self,times):
        self.ts=times;self.initial=None;self.cloud={};self.seed=None
    def hard(self,t):
        return self.cloud[t]
    def eval(self,t,x,u,second=True):
        d,i=self.seed
        if not np.array_equal(d['x'][i],x) or not np.array_equal(d['u'][i],u):
            raise ArithmeticError("The true material points changed")
        F,_,_=axial.parent.area.forms(d['W'][:,i],d['N'][i])
        return dict(**F,frame=F['T'],I=F['G'])


def main(cfg,src,out):
    t0=time.perf_counter()
    cases=cfg['whole_area_roots']['audit'];base=StoredFrame(cfg['shared_read']['times'])
    obj=Movie(cfg,src,base);report=[]
    for case in cases:
        j=case['index'];t=base.ts[j]
        h=axial.parent.area.read(src,case['hard'])
        base.cloud[t]=(h['X'],h['N'])
        co,lo,hi=obj.coefficients(t)[0]
        band=obj.anchors[j]
        if (co,lo)!=(band['coefficient'],band['low']) or abs(hi-case['actual_hi'])>2e-15:
            raise ArithmeticError("A selected area root changed under the moving hard-cap guard")
        X,N=obj.hard(t)
        cut=192*29;shift=X[cut:,2]-h['X'][cut:,2]
        if any([np.max(abs(X[:cut]-h['X'][:cut]))>5e-15,np.ptp(shift)>2e-14,not np.array_equal(N,h['N'])]):
            raise ArithmeticError("The full lower and upper registered donors did not receive their prescribed rigid motions")
        for lay,(before,after) in enumerate(zip(case['before'],case['after'])):
            d=axial.parent.area.read(src,before);target=axial.parent.area.read(src,after)
            for key in ['x','u','reference_G']:
                if not np.array_equal(d[key],target[key]):raise ArithmeticError("Source/ref material array mismatch")
            ids=np.unique(np.r_[np.linspace(0,len(d['x'])-1,89,dtype=int),np.argmax(abs(target['K']).max(axis=1)),
                np.argmin(abs(d['W'][0,:,2]-(lo+hi)/2)),np.argmin(abs(d['W'][0,:,2]-lo)),np.argmin(abs(d['W'][0,:,2]-hi))])
            base.seed=d,ids
            z=obj.eval(t,d['x'][ids],d['u'][ids],True)
            err=[float(np.max(abs(left-right))) for left,right in [(axial.parent.pack(z),target['W'][:,ids]),
                 (z['N'],target['N'][ids]),(z['II'],target['II'][ids]),(z['K'],target['K'][ids])]]
            if max(err)>8e-10:raise ArithmeticError(("Physical area six-jet mismatch",j,lay,err))
            report.append(dict(index=j,layout=lay,points=len(ids),errors=err,pole_shift=float(shift[0])))
    if obj.coefficients(base.ts[0])!=():raise ArithmeticError("The movie altered the actual common initial body")
    exact=[]
    for a in obj.anchors.values():
        c=Fraction(a['coefficient']);L=Fraction(a['requested_high'])-Fraction(a['low'])
        exact.append((1+min(Fraction(),c),abs(c)*L*Fraction(16,35)))
    bounds=[str(min(z[0] for z in exact)),str(max(z[1] for z in exact))]
    summary=dict(seconds=time.perf_counter()-t0,audit=report,all_time_minimum_speed_and_upper_absolute_pole_shift=bounds,
                 total_points=sum(r['points'] for r in report),original_surface_evals=0,area_roots_resolved=0)
    (out/'summary.json').write_text(json.dumps(summary,allow_nan=False))
    print("REGISTERED_EIGHT_AREA_ANCHORS",json.dumps(summary,allow_nan=False),flush=True)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
