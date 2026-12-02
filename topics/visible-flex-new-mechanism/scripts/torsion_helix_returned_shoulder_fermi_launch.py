"""Launch the intrinsic normal geodesics of the two returned shoulder strips from all true material stations."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path
import time
import numpy as np


def sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def dot(a,b):
    return np.einsum('ni,ni->n',a,b)


def hermite(t,h,d):
    # Endpoint values and physical first derivatives respectively. The two entries index left/right.
    if d==0:return np.array([1-3*t*t+2*t**3,3*t*t-2*t**3]),h*np.array([t-2*t*t+t**3,-t*t+t**3])
    if d==1:return np.array([-6*t+6*t*t,6*t-6*t*t])/h,np.array([1-4*t+3*t*t,-2*t+3*t*t])
    return np.array([-6+12*t,6-12*t])/(h*h),np.array([-4+6*t,-2+6*t])/h


class Strip:
    def __init__(self,data,side,inner,outer,L):
        self.side=side;self.L=L
        self.s=np.unique(data['s']);self.u=np.unique(data['u'][(side*data['u']>=inner)&(side*data['u']<=outer)])
        self.hs=L/len(self.s)
        if len(self.s)<8 or len(self.u)<3 or np.max(abs(np.diff(self.s)-self.hs))>1e-11:
            raise ValueError('Unsupported source sampling grid')
        nodes={(float(a),float(b)):k for k,(a,b) in enumerate(zip(data['s'],data['u']))}
        order=np.asarray([[nodes[float(s),float(u)] for u in self.u] for s in self.s])
        self.X=np.stack([data[k][order] for k in ('x','Xs','Xu','Xsu','Xss','Xuu')],axis=-2)
    def jets(self,s,u,method):
        ind=(s-self.s[0])/self.hs;sid=np.floor(ind).astype(int);sv=ind-sid;sid%=len(self.s)
        uid=min(len(self.u)-2,max(0,int(np.searchsorted(self.u,u,side='right'))-1))
        h=self.u[uid+1]-self.u[uid];uv=(u-self.u[uid])/h
        if uv< -1e-10 or uv>1+1e-10:raise ValueError('Transverse query left the measured strip')
        sb=[hermite(sv,self.hs,d) for d in range(3)];ub=[hermite(uv,h,d) for d in range(3)]
        if method=='stored':
            q=np.zeros((len(s),6,3))
            for i,wi in enumerate([1-sv,sv]):
                for j,wj in enumerate([1-uv,uv]):q+=(wi*wj)[:,None,None]*self.X[(sid+i)%len(self.s),uid+j]
            return [q[:,k] for k in (0,1,2,4,3,5)]
        def evaluate(dx,dy):
            v=np.zeros((len(s),3))
            for i in (0,1):
                for j in (0,1):
                    rr=self.X[(sid+i)%len(self.s),uid+j]
                    for m,(tx,ty) in enumerate(((0,0),(1,0),(0,1),(1,1))):
                        v+=(sb[dx][tx][i]*ub[dy][ty][j])[:,None]*rr[:,m]
            return v
        return [evaluate(a,b) for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
    def flow(self,u,q,method,physical=False):
        s,al,V,j,jv=q.T
        x,xs,xu,xss,xsu,xuu=self.jets(s,u,method);E=dot(xs,xs);F=dot(xs,xu);G=dot(xu,xu)
        cross=np.cross(xs,xu);det=dot(cross,cross)
        if det.min()<.05:raise ArithmeticError('Interpolated shoulder Jacobian too small')
        nr=cross/np.sqrt(det)[:,None]
        K=(dot(nr,xss)*dot(nr,xuu)-dot(nr,xsu)**2)/det
        e=al[:,None]*xs+xu;ell=np.linalg.norm(e,axis=1)
        e=self.side*e/ell[:,None]
        if physical:return x,e,xs,nr,K
        v=xss*al[:,None]**2+2*xsu*al[:,None]+xuu
        a=dot(xs,v);b=dot(xu,v)
        sdot=(G*a-F*b)/det;udot=(-F*a+E*b)/det
        fac=self.side*ell
        return np.stack([al,-sdot+al*udot,fac,fac*jv,-fac*K*j],axis=1)
    def integrate(self,method,refine):
        us=self.u if self.side==1 else self.u[::-1];s0=self.s;n=len(s0)
        init=np.sqrt(1+us[0]**2)
        q=np.stack([s0,np.zeros(n),np.zeros(n),np.full(n,init),np.full(n,abs(us[0])/init)],axis=1)
        minj=float(np.min(q[:,3]))
        for low,high in zip(us,us[1:]):
            h=(high-low)/refine
            for k in range(refine):
                u=low+k*h
                f=self.flow(u,q,method);g=self.flow(u+h/2,q+h*f/2,method)
                j=self.flow(u+h/2,q+h*g/2,method);a=self.flow(u+h,q+h*j,method)
                q=q+h*(f+2*g+2*j+a)/6
                if not np.all(np.isfinite(q)):raise ArithmeticError('Non-finite shoulder geodesic')
                minj=min(minj,float(q[:,3].min()))
        x,e,xs,nr,K=self.flow(us[-1],q,method,True)
        der=lambda a:(np.roll(a,-1)-np.roll(a,1))/(2*self.hs)
        srate=1+der(q[:,0]-s0);t=xs*srate[:,None]
        Jpull=np.linalg.norm(np.cross(e,t),axis=1)
        return dict(s0=s0,s_out=q[:,0],ds_du=q[:,1],travel=q[:,2],jacobi=q[:,3],jacobi_v=q[:,4],
                    x=x,e=e,normal=nr,K=K,first_variation=dot(e,t)-der(q[:,2]),
                    jacobi_minus_endpoint_jacobian=q[:,3]-Jpull,jacobi_min_observed=np.array(minj))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('shoulder-return','shoulder','cloud','output'):p.add_argument('--'+k,required=True)
    p.add_argument('--addresses',required=True);o=p.parse_args();beg=time.perf_counter_ns()
    received={key:sha(getattr(o,key.replace('-','_'))) for key in ('shoulder-return','shoulder','cloud')}
    if json.loads(Path(o.addresses).read_text())!=received:raise ValueError('Inputs differ from released hashes')
    report=json.loads(Path(o.shoulder_return).read_text())
    rec,=[r for r in report['rows'] if r['state_sha256']==received['shoulder']]
    with np.load(o.cloud,allow_pickle=False) as z:L=4*float(z['quarter_length'])
    output=Path(o.output);output.mkdir(parents=True,exist_ok=True)
    result=dict(addresses=received,angular_period=L,rows=[])
    def save():
        result['science_ns']=time.perf_counter_ns()-beg
        (output/'return.json').write_text(json.dumps(result,sort_keys=True,allow_nan=False,separators=(',',':'))+'\n')
    with np.load(o.shoulder,allow_pickle=False) as data:
        for side in (-1,1):
            op=Strip(data,side,rec['protected_width'],rec['width'],L)
            cmp=None;states={}
            for md in ('stored','hermite'):
                before=None
                for ref in (1,2,4):
                    z=op.integrate(md,ref)
                    delta=None if before is None else {k:float(np.max(abs(z[k]-before[k]))) for k in ('s_out','e','x','travel','jacobi','jacobi_v')}
                    before=z
                    delta_model=None if md!='hermite' or ref!=4 else {k:float(np.max(abs(z[k]-cmp[k]))) for k in ('s_out','e','x','travel','jacobi','jacobi_v')}
                    result['rows'].append(dict(side=side,method=md,substeps_per_returned_cell=ref,
                        step_difference=delta,model_difference=delta_model,s_out_minus_s0_range=np.ptp(z['s_out']-z['s0']).item(),
                        travel_range=[float(z['travel'].min()),float(z['travel'].max())],jacobi_range=[float(z['jacobi'].min()),float(z['jacobi'].max())],
                        min_observed_jacobi=float(z['jacobi_min_observed']),max_first_variation_error=float(max(abs(z['first_variation']))),
                        max_J_endpoint_error=float(max(abs(z['jacobi_minus_endpoint_jacobian'])))))
                    save()
                if md=='stored':cmp=before
                states.update({md+'_'+k:v for k,v in before.items()})
            filename='outgoing_true_side_%s.npz'%('positive' if side==1 else 'negative')
            np.savez_compressed(output/filename,**states)
            result.setdefault('states',{})[filename]=sha(output/filename);save()
    result['scope']='Two different interpolants of the actually returned physical shoulder jets, with aligned transverse step refinement. The Hermite maps are C1 at cell boundaries and their piecewise Jacobi integrations are diagnostics. The unchanged analytic exterior and every full return condition remain unevaluated by this entry.'
    save();print('ACTUAL_SHOULDER_FERMI_LAUNCH '+json.dumps(result,sort_keys=True),flush=True)


if __name__=='__main__':main()
