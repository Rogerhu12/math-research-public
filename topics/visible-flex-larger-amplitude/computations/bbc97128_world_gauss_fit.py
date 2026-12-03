"""Pay the observed intrinsic Gaussian mismatch on the same smooth target and free closed crossed-cap sphere."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import spsolve
from bbc97128_crossed_cap_body import Model as CrossModel,current,CurvedRaw,REF,sha,six
from bbc97128_joint_turning_waist import Joint
from bbc97128_regular_matched_body import GuardBridge
from bbc97128_smooth_joint_body import compact,inspect
from bbc97128_smooth_waist_metric import END
from bbc97128_sparse_free import optimize
from bbc97128_world_gauss_band import oracle,inspect as gauss_audit

WEIGHT=1/(8*3.84**2)
class GaussBridge(GuardBridge):
    def build(self,x,jac=False):
        previous=super().build(x,jac)
        fields,_=self.fields(x);K,gradient=oracle(fields)
        if not jac:return np.r_[previous,self.gauss_weight*(K-self.K_target)]
        derivatives=[sum(gradient[i][c,:,None]*self.b[c][i+1] for i in range(5)) for c in range(3)]
        return np.vstack((previous,self.gauss_weight*np.column_stack(derivatives)))

class GaussJoint(Joint):
    def ring(self,t,opts):
        f,idx=super().ring(t,opts)
        if t>END or self.weight==0:return f,idx
        p=self.reference;q=p.arc.at(t)/p.S
        val=np.polynomial.polynomial.polyval
        w=GaussBridge();w.__dict__.update(vars(f))
        w.gauss_weight=self.weight;w.K_target=-val(q,p.dd)/val(q,p.coeff)
        return w,idx
    def margins(self,z):
        c=self.c0+self.dmat@z[-self.nd:]
        v=c@self.cs;err=np.pi/(4*(self.cs.shape[1]-1))*sum(2*np.arange(len(c))*abs(c))
        return float(v.min()-err),float(v.max()+err)
    def residual(self,z):
        lo,_=self.margins(z)
        if lo<=.06:return np.array([1.e9])
        # The remaining domain guarantees positive turning radius; the existing actual world curvature rows pay reach's focal condition.
        return CrossModel.residual(self,z)

def actual(ref,path,per,nu):
    d=compact(inspect(path,ref,per,nu));g=gauss_audit(ref,path,per,nu)
    d.update(Krms=g['rms_over_physical_meridian'],Kpeak=g['peak'],K_gradient_error=g['finite_difference_gradient_error'])
    return d
def score(a):return a['spectrum']+.012*max(0.,a['kappaD']-10)+.003*a['Krms']
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('ref');p.add_argument('source');p.add_argument('out');p.add_argument('--steps',type=int,default=36);a=p.parse_args()
    if sha(a.ref)!=REF:raise ValueError('incorrect reference')
    ref=CurvedRaw(a.ref);raw=current(a.source,ref);m=GaussJoint(ref,raw.recipe,raw.k,raw.j)
    z=m.start(raw.raw);m.release();z=np.r_[z,np.zeros(m.nd)];m.weight=0.
    out=Path(a.out);path=lambda name:out.with_name(out.stem+'-'+name+'.json')
    m.write(z,path('initial'));err=six(current(path('initial'),ref),raw)
    if max(err['whole'])>1.e-7:raise ArithmeticError('complete restart mismatch')
    initial=actual(ref,path('initial'),6,192);lo,hi=m.margins(z)
    print(json.dumps(dict(initial=initial,restart_six=err['whole'],old_domain_margins=[lo-.257,2.57-hi],lower_radius=lo)),flush=True)
    m.weight=WEIGHT;bridge,ids=m.ring(.2466666666666667,m.settings);coeff=(m.xp+m.T@z)[ids]
    direction=.0001*np.cos(.3+np.arange(len(ids)));h=2.e-5
    actual_j=(bridge.build(coeff+h*direction)[-m.nu:]-bridge.build(coeff-h*direction)[-m.nu:])/(2*h)
    predicted=bridge.build(coeff,True)[-m.nu:]@direction;jerror=float(np.max(abs(actual_j-predicted)))
    if jerror>2.e-6:raise ArithmeticError('world coefficient Gauss Jacobian error '+str(jerror))
    print(json.dumps(dict(complete_coefficient_Gauss_Jacobian_difference=jerror)),flush=True)
    best=z.copy();record=score(initial)
    for label,weight in [('gram-only',0.),('gram-and-Gauss',WEIGHT)]:
        m.weight=weight
        H,g=m.normal(z);D=np.maximum(H.diagonal(),1.e-6)
        dx=spsolve(H+sparse.diags(.005*D,format='csc'),-g)
        base=m.residual(z);cost0=float(np.dot(base,base)/2);accepted=0.;cost=cost0;v=z
        traces=[]
        for f in [1.,.5,.25,.125,.0625,.03125]:
            q=z+f*dx;lo,hi=m.margins(q);rr=m.residual(q);cost=float(np.dot(rr,rr)/2)
            traces.append([f,cost,lo-.257,2.57-hi])
            if cost<cost0:v=q;accepted=f;break
        m.write(v,path(label));u=actual(ref,path(label),6,192)
        print(json.dumps(dict(probe=label,weight=weight,base_cost=cost0,fraction=accepted,attempt_cost_and_old_margins=traces,world=u)),flush=True)
        if score(u)<record:best=v.copy();record=score(u)
    m.weight=WEIGHT;write=m.write
    def save(x,file):
        nonlocal record
        write(x,file);val=actual(ref,file,6,192)
        if score(val)<record:record=score(val);path('best').write_bytes(Path(file).read_bytes())
        print(json.dumps(dict(checkpoint=val,waist_enclosure=m.margins(x))),flush=True)
    write(best,out);path('best').write_bytes(out.read_bytes());m.write=save
    optimize(m,best,a.steps,str(out))
    for file in [out,path('best')]:
        print(json.dumps(dict(file=file.name,dense=actual(ref,file,12,384))),flush=True)
if __name__=='__main__':main()
