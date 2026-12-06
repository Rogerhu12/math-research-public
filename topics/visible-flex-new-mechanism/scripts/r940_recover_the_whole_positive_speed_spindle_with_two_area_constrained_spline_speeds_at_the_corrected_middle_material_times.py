"""Recover both accepted multi-coefficient positive height fields in the complete area-corrected spindle."""
from fractions import Fraction
from pathlib import Path
import json,sys,time
import numpy as np
from scipy.interpolate import BSpline
import r940_recover_the_complete_spatial_spindle_with_eight_measured_area_roots_and_verify_all_material_anchors_and_true_caps as initial


class StoredSpeed:
    def __init__(self,knots,coeff,band):
        self.knots=np.asarray(knots)
        self.lo,self.hi=float(knots[5]),float(knots[-6])
        if not (np.all(knots[:6]==self.lo) and np.all(knots[-6:]==self.hi) and np.min(np.diff(knots[5:-5]))>0):
            raise ArithmeticError("Invalid registered quintic axial speed")
        n=len(knots)-6
        if len(coeff)!=n-5 or not self.lo<self.hi:raise ValueError("Wrong speed control count")
        complete=np.r_[np.zeros(3),coeff[:-1],np.zeros(3)]
        self.s=BSpline(knots,complete,5,extrapolate=False)
        self.primitive=self.s.antiderivative()
        self.c=float(coeff[-1]);self.band=tuple(map(float,band))
        self.floor=Fraction(1)+min(Fraction(0),*(Fraction(float(v)) for v in complete))+min(Fraction(0),Fraction(self.c))
        total=sum((Fraction(float(c))*(Fraction(float(knots[i+6]))-Fraction(float(knots[i])))/6 for i,c in enumerate(complete)),Fraction(0))
        self.translation=total+Fraction(self.c)*Fraction(16,35)*(Fraction(self.band[1])-Fraction(self.band[0]))
        if self.floor<Fraction(3,5) or abs(self.translation)>Fraction(18,1000):raise ArithmeticError("The measured physical speed left its global box")

    def read(self,z):
        x=np.clip(abs(z),self.lo,self.hi);sg=np.sign(z)
        b,p,f=initial.axial.profile(z,*self.band)
        return self.s(x)+self.c*b,sg*self.s(x,1)+self.c*p,sg*(self.primitive(x)-self.primitive(self.lo))+self.c*f


class Movie(initial.Movie):
    def __init__(self,cfg,src,parent=None):
        super().__init__(cfg,src,parent);self.replaced={}
        for name in cfg['multiple_area_speed_fields']:
            with np.load(Path(src)/name) as f:
                j=self.ts.index(float(f['time'])) if isinstance(self.ts,list) else list(self.ts).index(float(f['time']))
                if j not in (3,5) or j in self.replaced:raise ValueError("Wrong time of an area-constrained speed")
                self.replaced[j]=StoredSpeed(f['knots'],f['coeff'],f['root_band'])
        if set(self.replaced)!={3,5}:raise ValueError("Both independent physical speed fields are required")

    def coefficients(self,t):
        if self._cache is not None and self._cache[0]==t:return self._cache[1]
        if t<self.ts[0] or t>self.ts[-1]:raise ValueError("Invalid physical time")
        i=int(np.clip(np.searchsorted(self.ts,t,side='right')-1,0,len(self.ts)-2))
        s=(t-self.ts[i])/(self.ts[i+1]-self.ts[i]);a=s**3*(10+s*(-15+6*s));active=[]
        cloud=None
        for j,w in ((i,1-a),(i+1,a)):
            if w==0 or j not in self.anchors:continue
            if cloud is None:
                cloud=self.parent.hard(t);cap,rad=self.measure.old.field.lower_cap_clearance(cloud,1.49,.723,192,29)
                ceiling=float(cap[:,2].min()-rad)
            if j in self.replaced:
                f=self.replaced[j];gap=ceiling-max(f.hi,f.band[1])
                s=float(np.clip((gap-.0007)/.0025,0,1));guard=s**3*(10+s*(-15+6*s))
                if w*guard:active.append((w*guard,f,0.,0.))
            else:
                op=self.anchors[j];lo=op['low'];hi=min(op['requested_high'],ceiling-.004)
                if hi-lo<=.075:continue
                s=min(1.,(hi-lo-.075)/.035)
                active.append((w*op['coefficient']*s**3*(10+s*(-15+6*s)),None,lo,hi))
        self._cache=t,tuple(active);return self._cache[1]

    def law(self,t,z):
        speed=np.ones_like(z);second=np.zeros_like(z);shift=np.zeros_like(z)
        for co,field,lo,hi in self.coefficients(t):
            b,p,f=initial.axial.profile(z,lo,hi) if field is None else field.read(z)
            speed+=co*b;second+=co*p;shift+=co*f
        return speed,second,shift


def main(cfg,src,out):
    t0=time.perf_counter();cases=cfg['audit_multi'];base=initial.StoredFrame(cfg['shared_read']['times'])
    M=Movie(cfg,src,base);stats=[]
    for j0,op in cases.items():
        j=int(j0);t=base.ts[j];hard=initial.axial.parent.area.read(src,op['hard']);base.cloud[t]=hard['X'],hard['N']
        if not(len(M.coefficients(t))==1 and M.coefficients(t)[0][0]==1.):
            raise ArithmeticError("The actual positive-time cap did not clear the selected physical support")
        X,N=M.hard(t)
        diff=X[:,2]-hard['X'][:,2]
        if max(abs(diff[:192*29]))>2e-14 or np.max(abs(diff[192*29:]-float(M.replaced[j].translation)))>3e-14:
            raise ArithmeticError("The full polar disk failed its rigid height motion")
        for k,(a,b) in enumerate(zip(op['before'],op['after'])):
            d=initial.axial.parent.area.read(src,a);f=initial.axial.parent.area.read(src,b)
            if not all(np.array_equal(d[v],f[v]) for v in ('x','u','reference_G')):raise ValueError("The complete material labels changed")
            if np.median(np.einsum('ni,ni->n',f['N'],d['N']))<0:d['N']=-d['N']
            ids=np.unique(np.r_[np.linspace(0,len(d['x'])-1,87,dtype=int),np.argmax(abs(f['K']).max(axis=1)),np.argmax(np.linalg.norm(d['W'][0]-f['W'][0],axis=1))])
            base.seed=d,ids;v=M.eval(t,d['x'][ids],d['u'][ids],True)
            err=[float(np.max(abs(x-y))) for x,y in ((initial.axial.parent.pack(v),f['W'][:,ids]),(v['N'],f['N'][ids]),(v['II'],f['II'][ids]),(v['K'],f['K'][ids]))]
            if max(err)>3e-10:raise ArithmeticError(("Retained area-constrained speed",j,k,err))
            stats.append(dict(index=j,layout=k,n=len(ids),errors=err))
    summary=dict(seconds=time.perf_counter()-t0,fields=stats,minimum_speeds={j:str(v.floor) for j,v in M.replaced.items()},
                 pole_displacements={j:str(v.translation) for j,v in M.replaced.items()},bare_calls=0,root_solves=0)
    (out/'summary.json').write_text(json.dumps(summary));print('REGISTERED_SPLINE_AREA_MOVIE',json.dumps(summary),flush=True)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
