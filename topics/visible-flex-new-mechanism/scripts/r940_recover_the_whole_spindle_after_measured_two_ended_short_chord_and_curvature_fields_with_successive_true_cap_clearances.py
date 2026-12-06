"""Restore successive time-dependent physical fields selected from actual short-chord and curvature measurements."""
from fractions import Fraction
from pathlib import Path
import json,sys,time
import numpy as np
import r940_restore_the_complete_spindle_after_revising_inherited_spatial_groups_and_adding_two_width_directional_curvature_fields as base
import r940_change_a_short_normal_chord_with_a_source_tilt_or_a_midpoint_flat_quadratic_and_check_its_finite_two_endpoint_law as shapes


def height(W,c):
    if not c:return W
    v,k,f=base.old.initial.axial.profile(W[0,:,2],.25,.67)
    out=W.copy();out[0,:,2]+=c*f;out[1:3,:,2]*=1+c*v
    for m,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):out[m,:,2]=(1+c*v)*W[m,:,2]+c*k*W[i,:,2]*W[j,:,2]
    return out


def read(path):
    with np.load(path) as a:
        fs=[]
        for tag,C,e,v,A,B,R,lam,tau in zip(*(a[k] for k in ('kind','center','direction','axis','inner','outer','radius','axial_core','transverse_core'))):
            tag=str(tag)
            if tag=='Tilt':f=shapes.Tilt(C,e,v,R)
            elif tag=='Strip':f=shapes.flat.strip.Strip(C,e,v,A,B,R)
            elif tag=='CoreStrip':f=shapes.flat.CoreStrip(C,e,v,A,B,R,lam,tau)
            else:raise ValueError(("Unavailable source type",tag))
            if abs(v@v-1)>3e-12 or f.C[2]-f.height_extent<=.05199999:raise ValueError("Invalid physical axis or lower hard clearance")
            fs.append(f)
        co=a['coeff'].copy();r=float(a['extra_height'])
        lips=sum((abs(Fraction(float(c)))*base.upper_sqrt(f.bounds()['gradient_squared'])*base.upper_sqrt(sum(Fraction(float(a))**2 for a in f.e)) for f,c in zip(fs,co)),Fraction(0))
        if lips>=1 or str(lips)!=str(a['bound']) or abs(r)>.02000001:raise ValueError("Changed finite global speed or gradient certificate")
        return int(a['index']),float(a['time']),fs,co,r


class Movie:
    def __init__(self,cfg,src,parent=None):
        self.parent=base.Movie(cfg,src) if parent is None else parent
        self.ts=self.parent.ts;self.initial=self.parent.initial
        self.stages=[read(Path(src)/n) for n in cfg.get('measured_two_ended_spatial_steps',[])]
        if any(t!=self.ts[i] or i==0 for i,t,*unused in self.stages):raise ValueError("Incorrect physical time of the compact layer")
        self.cache=None

    def active(self,t):
        if self.cache is not None and self.cache[0]==t:return self.cache[1]
        if not self.ts[0]<=t<=self.ts[-1]:raise ValueError("Outside the physical movie")
        k=int(np.clip(np.searchsorted(self.ts,t,side='right')-1,0,len(self.ts)-2))
        t0=base.smooth((t-self.ts[k])/(self.ts[k+1]-self.ts[k]));weight={k:1-t0,k+1:t0}
        X,N,*extra=self.parent.hard(t);Y=X.copy();ops=[]
        for j,_,fs,c,r in self.stages:
            a=weight.get(j,0.)
            if not a:continue
            cover=base.Cover((Y,N))
            g=np.array([base.smooth((cover.lower(f.C,f.r+.004)-f.r-.0003)/.0007) if u else 0. for f,u in zip(fs,c)])
            cap,rad=self.parent.parent.measure.old.field.lower_cap_clearance((Y,N),1.49,.723,192,29)
            b=a*r*base.smooth((float(np.min(cap[:,2])-rad)-.672)/.003)
            ops.append((fs,a*g*c,b))
            if b:
                v,k0,f=base.old.initial.axial.profile(Y[:,2],.25,.67)
                if np.max(abs(v))+np.max(abs(k0))>1e-13:raise ArithmeticError("A real hard point enters the nonrigid axial speed")
                Y[:,2]+=b*f
        self.cache=(t,(ops,(Y,N,*extra)))
        return self.cache[1]

    def hard(self,t):return self.active(t)[1]

    def eval(self,t,x,u,second=True):
        obj=self.parent.eval(t,x,u,True);W=base.core.pack(obj)
        for fs,c,b in self.active(t)[0]:
            W=height(base.fit.layer(W,fs,c),b)
        F,_,_=base.core.area.forms(W,obj['N']);obj.update(F,frame=F['T'],I=F['G'])
        if not second:obj.pop('acc',None)
        return obj


def main(cfg,src,out):
    tic=time.perf_counter();pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=Movie(pc,src);cases=[]
    for row in cfg['checks']:
        t=M.ts[row['index']]
        with np.load(src/row['field']) as a:
            uv=a['coordinate'];K=a['K'];ids=np.unique(np.r_[np.argmax(abs(K).max(axis=1)),np.linspace(0,len(uv)-1,47,dtype=int)])
            read=M.eval(t,uv[ids,0],uv[ids,1],True)
            W=base.core.pack(read);error=float(abs(W-a['W'][:,ids]).max())
            kerr=float(abs(read['K']-K[ids]).max())
            if max(error,kerr)>3e-8:raise ArithmeticError(("Physical finite-field reconstruction changed",error,kerr))
            cases.append(dict(index=row['index'],points=len(ids),six_jet_error=error,curvature_error=kerr,range=[float(K.min()),float(K.max())]))
    data=dict(seconds=time.perf_counter()-tic,stages=len(M.stages),anchors=cases)
    (out/'summary.json').write_text(json.dumps(data));print('REGISTERED_TWO_ENDED_PHYSICAL_MOVIE',json.dumps(data),flush=True)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
