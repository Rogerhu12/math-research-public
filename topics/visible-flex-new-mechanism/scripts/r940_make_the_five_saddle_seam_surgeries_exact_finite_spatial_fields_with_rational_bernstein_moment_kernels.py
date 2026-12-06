"""A finite ruled-moment splice on five actual material seams, with exact two-jets."""
import json,math,sys
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from sew import SmoothLobe,Movie,grid,smooth,basis,PH
ORDER=8
def plus(a,b):
    return [(a[i] if i<len(a) else Q(0))+(b[i] if i<len(b) else Q(0)) for i in range(max(len(a),len(b)))]
def times(a,b):
    c=[Q(0)]*(len(a)+len(b)-1)
    for i,s in enumerate(a):
        for j,t in enumerate(b):c[i+j]+=s*t
    return c
def der(a):return [i*a[i] for i in range(1,len(a))]
def prim(a):return [Q(0)]+[v/(i+1) for i,v in enumerate(a)]
def table(rows):
    n=max(len(p) for p in rows)-1
    return np.array([[float(sum((p[j]*math.comb(i,j)/math.comb(n,j) for j in range(min(i+1,len(p)))),Q(0)))
                        for p in rows] for i in range(n+1)])
def readout(tab,z):
    n=len(tab)-1
    a=np.stack([math.comb(n,j)*z**j*(1-z)**(n-j) for j in range(n+1)],axis=1)
    return a@tab
def kernels(n):
    chi=list(map(Q,[0,0,0,0,0,126,-420,540,-315,70]))
    cp=der(chi);cpp=der(cp)
    pts=[Q(j,n) for j in range(n+1)];ell=[];AA=[];BB=[]
    for j,p in enumerate(pts):
        v=[Q(1)]
        for k,q in enumerate(pts):
            if k!=j:v=times(v,[-q/(p-q),1/(p-q)])
        ell.append(v)
        AA.append(prim(times(v,plus([Q(0)]+[-w for w in cpp],[-2*w for w in cp]))))
        BB.append(prim(times(v,cpp)))
    assert all(sum(p[i] for p in ell)==int(i==0) for i in range(n+1))
    return np.array(list(map(float,pts))),[table(f) for f in (ell,[der(p) for p in ell],AA,BB)]
class FiniteLobe(SmoothLobe):
    def __init__(self,c,n=ORDER):
        super().__init__(c);self.fixed,self.mats=kernels(n)
    def local(self,i,z,u):
        y=self.mapped(i,z,u);d=self.delta[i];w=self.tail[i];active=z<w
        if not active.any():return y
        a=z[active];v=u[active];ang,inv=np.unique(v,return_inverse=True)
        D=[]
        for node in self.fixed:
            x=np.full_like(ang,d*node)
            D.append((self.mapped(i,x,ang)-self.extend(i,x,ang))[:,[0,2,5]])
        D=np.stack(D)
        t=np.minimum(a/d,1.);values=[readout(m,t) for m in self.mats]
        val,interps,A,B=[sum(arr[:,j,None,None]*D[j,inv] for j in range(len(self.fixed))) for arr in values]
        interps/=d;B/=d;K=A+a[:,None,None]*B
        thin=a<d
        Y=y[active].copy()
        if thin.any():
            h=smooth(t[thin]);hp=smooth(t[thin],1)/d;hpp=smooth(t[thin],2)/d**2
            l=self.extend(i,a[thin],v[thin]);diff=Y[thin]-l;f=l+h[:,None,None]*diff
            f[:,[0,2,5]]+=K[thin]
            f[:,[1,4]]+=B[thin,:2]+hp[:,None,None]*(diff[:,[0,2]]-2*val[thin,:2])
            f[:,3]+=2*hp[:,None]*(diff[:,1]-interps[thin,0])+hpp[:,None]*(diff[:,0]-val[thin,0])
            Y[thin]=f
        if (~thin).any():
            k=~thin;vx=(a[k]-d)/(w-d);h=1-smooth(vx);hp=-smooth(vx,1)/(w-d);hpp=-smooth(vx,2)/(w-d)**2
            Y[k]+=np.stack([h[:,None]*K[k,0],hp[:,None]*K[k,0]+h[:,None]*B[k,0],
                         h[:,None]*K[k,1],hpp[:,None]*K[k,0]+2*hp[:,None]*B[k,0],
                         hp[:,None]*K[k,1]+h[:,None]*B[k,1],h[:,None]*K[k,2]],axis=1)
        y[active]=Y
        return y
def field(world,z,u,t,choice,coeff):
    y=world.evaluate(z,u,choice,t);idx=min(3,int(np.floor(t/(np.pi/8))));s=8*t/np.pi-idx
    a=smooth(s);c=(1-a)*coeff[idx]+a*coeff[idx+1]
    return y+np.einsum('ink,kj->nij',basis(z,u,world),c)
def main(config,previous,out):
    out.mkdir(exist_ok=True,parents=True);c=json.loads(config.read_text())
    result=json.loads(next(previous.rglob('summary.json')).read_text());choice=result['choice']
    files=list(previous.rglob('sewn-actual-free-physical-update-work.npz')) or list(previous.rglob('sewn-before-free-physical-update-work.npz'))
    coeff=np.load(files[0])['coeff']
    w=FiniteLobe(c);u0=(np.arange(49)+.219)*2*np.pi/49
    checks=[];near=[]
    for i in range(1,6):
        err=lambda a,b:float(np.max(abs(a-b)/(1+abs(b))))
        s=np.zeros_like(u0);seam=err(w.local(i,s,u0),w.raw(i-1,s+w.W[i-1],u0))
        rows=[]
        for f in (.1875,.47656,.8125):
            s[:]=w.delta[i]*f
            y=w.local(i,s,u0);h=1.e-3*w.delta[i];yp=w.local(i,s+h,u0);ym=w.local(i,s-h,u0)
            a=2.e-5;ya=w.local(i,s,u0+a);yb=w.local(i,s,u0-a)
            rows.append([f,err((yp[:,1]-ym[:,1])/(2*h),y[:,3]),err((ya[:,1]-yb[:,1])/(2*a),y[:,4]),
                         err((ya[:,2]-yb[:,2])/(2*a),y[:,5])])
        checks.append(dict(seam=seam,finite_differences=rows))
    print('EXACT_FINITE_PRIMITIVES',json.dumps(checks),flush=True)
    # New physical layout of the finite map. No previous metric steps are repeated.
    x,u=grid(3,91,w,.392);m=Movie(w,(x,u),choice)
    base=m.y[0]+np.einsum('ink,kj->nij',m.B,coeff[0]);P=base[:,1:3];g0=P@P.swapaxes(1,2)
    inv=np.linalg.inv(np.linalg.cholesky(g0))
    for i,t in enumerate(np.linspace(0,np.pi/2,9)):
        even=i%2==0
        if even:y=m.y[i//2]+np.einsum('ink,kj->nij',m.B,coeff[i//2])
        else:y=field(w,x,u,t,choice,coeff)
        p=y[:,1:3];lam=np.linalg.eigvalsh(inv@(p@p.swapaxes(1,2))@inv.swapaxes(1,2))
        if not even:
            cp,cn=m.hard[0];m.hard.append((__import__('ribbon').spin(cp,t),__import__('ribbon').spin(cn,t)))
        au=m.audit(y,i//2 if even else len(m.hard)-1)
        row=dict(phase=float(t),error=float(abs(lam-1).max()),**au)
        near.append(row)
        np.savez_compressed(out/f'finite-closed-sphere-{i}.npz',s=x[:,0],u=u[0],jets=y,coeff=coeff,t=t,choice=choice)
        print('NINE_FINITE_CLOSED_SPHERES',i,row['error'],au['curvature'],min(z[0] for z in au['self_and_hard_gaps']),flush=True)
    (out/'nine-exact-finite-seams.json').write_text(json.dumps(dict(rows=near,checks=checks,previous=files[0].name,
               interpolation_nodes=len(w.fixed),phase_clock=choice,phase_controls=coeff.shape),allow_nan=False))
if __name__=='__main__':main(*[Path(x) for x in sys.argv[1:]])
