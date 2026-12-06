"""Reconstruct source-group factors, added positive area roots, and finite compact directional fields on the whole movie."""
from fractions import Fraction
from math import isqrt
from pathlib import Path
import json,sys
import numpy as np
import r940_refit_the_inherited_compact_focal_groups_at_their_true_source_on_two_full_material_neighborhoods_of_the_spindle as fit
import r940_retain_the_exact_normal_ball_endpoint_motion_of_a_compact_directional_curvature_field_with_two_flat_inner_slabs as compact
from r939_bound_the_distance_to_an_entire_true_moving_spindle_cap_by_its_material_quadrilaterals_and_normal_curvature import Cover

old=fit.physical
core=old.initial.axial.parent


def upper_sqrt(x):
    scale=1<<96
    numerator=x.numerator*scale*scale
    k=isqrt(numerator//x.denominator)
    return Fraction(k+int(k*k*x.denominator<numerator),scale)


def smooth(x):
    t=np.clip(x,0,1)
    return t**3*(10+t*(-15+6*t))


class Movie:
    def __init__(self,cfg,src,parent=None):
        self.parent=old.Movie(cfg,src) if parent is None else parent
        self.ts=self.parent.ts;self.initial=self.parent.initial;self._cache=None
        self.first={};self.strips={};self.last={}
        for path in cfg.get('resolved_arc_speed_replacements',[]):
            a=np.load(Path(src)/path);j=list(self.ts).index(float(a['time']))
            self.parent.replaced[j]=old.StoredSpeed(a['knots'],a['coeff'],a['root_band'])
        for path in cfg.get('inherited_source_group_replacements',[]):
            with np.load(Path(src)/path) as a:
                j=int(a['index']);scale=a['scale'];where=a['stage_group'];co=float(a['extra_axial'])
                if j not in (3,8) or self.ts[j]!=float(a['time']) or j in self.first:raise ValueError("Wrong anchor for curvature group refit")
                target=self.parent.parent.parent if j==3 else self.parent.parent
                subs=[i for i,s in enumerate(target.stages) if s[0]==j]
                if len(scale)!=len(where) or len(set(map(tuple,where)))!=len(scale) or not np.all((0<=scale)&(scale<=1)):
                    raise ArithmeticError("Source group scales must reduce the original certified absolute coefficient bounds")
                for (s,k),v in zip(where,scale):
                    idx=subs[int(s)];jj,fs,owners,oldco,groups=target.stages[idx]
                    if k<0 or k>=len(groups) or not np.any(owners==k):raise ArithmeticError("Unknown saved support group")
                    newco=oldco.copy();newco[owners==k]*=v
                    target.stages[idx]=(jj,fs,owners,newco,groups)
                if abs(co)>.0200000001:raise ArithmeticError("Extra physical speed exceeds its bounds")
                self.first[j]=co;target._cache=None
        for path in cfg.get('two_width_strip_replacements',[]):
            with np.load(Path(src)/path) as a:
                j=int(a['index'])
                if self.ts[j]!=float(a['time']) or j in self.strips:raise ValueError("Wrong directional curvature anchor")
                fields=[]
                for C,e,v,lo,hi,R,ann,tau in zip(*(a[k] for k in ('center','direction','axis','inner','outer','radius','core','transverse'))):
                    f=compact.CoreStrip(C,e,v,lo,hi,R,ann,tau) if ann else compact.strip.Strip(C,e,v,lo,hi,R)
                    # The mathematical axis is the normalized vector specified by the saved dyadic triple.
                    if abs(np.dot(v,v)-1)>2e-12:raise ArithmeticError("Invalid recorded unit axial direction")
                    if f.C[2]-f.height_extent<=.051999:raise ArithmeticError("A strip approaches the lower hard neighborhood")
                    fields.append(f)
                cc=a['coeff'];bound=sum((abs(Fraction(float(v)))*upper_sqrt(f.bounds()['gradient_squared'])*upper_sqrt(sum(Fraction(float(t))**2 for t in f.e)) for v,f in zip(cc,fields)),Fraction(0))
                if bound>=1 or str(bound)!=str(a['global_gradient_bound']):raise ArithmeticError("Changed directional global Lipschitz constant")
                self.strips[j]=(fields,cc);self.last[j]=float(a['extra_height'])
                if abs(self.last[j])>.0200000001:raise ArithmeticError("Extra directional speed exceeds its bounds")

    def active(self,t):
        if self._cache is not None and self._cache[0]==t:return self._cache[1]
        if not self.ts[0]<=t<=self.ts[-1]:raise ValueError("Outside the registered time interval")
        k=int(np.clip(np.searchsorted(self.ts,t,side='right')-1,0,len(self.ts)-2))
        v=smooth((t-self.ts[k])/(self.ts[k+1]-self.ts[k]));ww={k:1-v,k+1:v}
        if not any(a and (j in self.first or j in self.strips) for j,a in ww.items()):
            self._cache=t,(0.,[],np.array([]),0.);return self._cache[1]
        H=self.parent.hard(t);X,N=H[:2]
        def height_guard(cloud):
            cap,rad=self.parent.measure.old.field.lower_cap_clearance(cloud,1.49,.723,192,29)
            return smooth((float(np.min(cap[:,2])-rad)-.672)/.003)
        b0=height_guard((X,N))*sum(a*self.first.get(j,0.) for j,a in ww.items())
        Y=X.copy();Y[:,2]+=b0*old.initial.axial.profile(X[:,2],.25,.67)[2]
        cover=Cover((Y,N));fs=[];cc=[]
        for j,a in ww.items():
            if not a or j not in self.strips:continue
            fields,co=self.strips[j]
            for f,c in zip(fields,co):
                g=smooth((cover.lower(f.C,f.r+.004)-f.r-.0003)/.0007)
                if g*c:fs.append(f);cc.append(a*g*c)
        b1=height_guard((Y,N))*sum(a*self.last.get(j,0.) for j,a in ww.items())
        self._cache=t,(b0,fs,np.array(cc),b1);return self._cache[1]

    def hard(self,t):
        X,N,*extra=self.parent.hard(t);Y=X.copy();b0,_,_,b1=self.active(t)
        for c in (b0,b1):
            if not c:continue
            b,bp,q=old.initial.axial.profile(Y[:,2],.25,.67)
            if np.max(abs(b))+np.max(abs(bp))>1e-13:raise ArithmeticError("A hard point entered the nonrigid height region")
            Y[:,2]+=c*q
        return Y,N,*extra

    def eval(self,t,x,u,second=True):
        obj=self.parent.eval(t,x,u,True);b0,fs,c,b1=self.active(t)
        W=core.pack(obj)
        for d,stage in ((b0,True),(b1,False)):
            if d:
                V,K,F=old.initial.axial.profile(W[0,:,2],.25,.67);Y=W.copy();Y[0,:,2]+=d*F;Y[1:3,:,2]*=1+d*V
                for m,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):
                    Y[m,:,2]=(1+d*V)*W[m,:,2]+d*K*W[i,:,2]*W[j,:,2]
                W=Y
            if stage and fs:W=fit.layer(W,fs,c)
        f,_,_=core.area.forms(W,obj['N']);obj.update(f,frame=f['T'],I=f['G'])
        if not second:obj.pop('acc',None)
        return obj

def main(cfg,src,out):
    import time
    tic=time.perf_counter();data=json.loads((Path(__file__).resolve().parents[1]/cfg['full_config']).read_text())
    M=Movie(data,src);errors=[];contacts=[]
    for j,path in cfg['neighborhoods'].items():
        k=int(j);t=M.ts[k];r=np.load(Path(src)/path)
        W=r['W'];K=r['K'];q=r['coordinate']
        idx=np.unique(np.r_[np.linspace(0,len(q)-1,48,dtype=int),np.unravel_index(np.argmax(abs(K)),K.shape)[0]])
        F=M.eval(t,q[idx,0],q[idx,1]%(2*np.pi),True)
        computed=core.pack(F);actual=fit.geometry(computed,F['N'])[0]
        err=float(np.max(abs(computed-W[:,idx])));ke=float(np.max(abs(actual-K[idx])))
        if max(err,ke)>3e-8:raise ArithmeticError(("The full source reassembly differs from the accepted physical field",k,err,ke))
        H0=M.parent.hard(t);H=M.hard(t);v=H[0]-H0[0];cut=192*29
        if np.max(abs(v[:cut]))>2e-13 or np.max(abs(v[cut:]-v[-1]))>2e-13:
            raise ArithmeticError("The additional source release root changed the hard geometry")
        errors.append(dict(time_index=k,points=len(idx),jet_error=err,curvature_error=ke,pole_shift=v[-1].tolist(),peak=float(abs(K).max())))
        with open(Path(src)/cfg['chords'][j]) as f:test=json.load(f)
        ws=[w for c in test['near'] for w in c['signed'] if w is not None]
        ws.extend(c['witness'] for c in test['far'] if c['witness'] is not None)
        for w in ws:
            contacts.append(dict(anchor=k,witness=w))
    report=dict(seconds=time.perf_counter()-tic,actual=errors,contacts=contacts)
    (out/'summary.json').write_text(json.dumps(report,allow_nan=False))
    print('REGISTERED_COMPLETE_SOURCE_RELEASE',json.dumps(report,allow_nan=False),flush=True)

if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
