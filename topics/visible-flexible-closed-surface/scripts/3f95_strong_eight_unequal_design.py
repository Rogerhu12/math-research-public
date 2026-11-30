"""Choose unequal exactly orthogonal packet pairs and a new clamped longitudinal envelope."""
from pathlib import Path
import importlib.util,itertools
import numpy as np
from scipy.optimize import linprog
HERE=Path(__file__).resolve().parent
def mod(n):
    s=importlib.util.spec_from_file_location(n,HERE/(n+'.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
S=mod('3f95_strong_packet_balanced_envelope');F=mod('3f95_strong_eight_curved_envelope')
def values(N,ny):
    x,base,B=S.shape(N);u,I,D=S.tables(4,ny)
    def eval(h,jac=False):
        a,v,w=base+B@h[:7];r=h[7]
        b=np.array([1.,-1j,1j*r,-r]);dv=np.array([0,0,1j,-1])
        P=b@I;Z=(b*b)@D;A=a*w+v*v;H=-a*w/2
        f=1e6*(np.outer(A,Z)+np.outer(H,P*P))
        if not jac:return f
        dA=B[0]*w[:,None]+B[2]*a[:,None]+2*B[1]*v[:,None]
        dH=-(B[0]*w[:,None]+B[2]*a[:,None])/2
        d=1e6*(dA[:,None,:]*Z[None,:,None]+dH[:,None,:]*(P*P)[None,:,None])
        return f,np.dstack((d,1e6*(np.outer(A,(2*b*dv)@D)+np.outer(H,2*P*(dv@I)))))
    return eval,base,B
def fit():
    f,raw,B=values(241,80);h=np.r_[F.ENVELOPE,2/3]
    for j in range(25):
        z,d=f(h,True);sz=abs(z).ravel();g=d.reshape(-1,8);v=z.ravel();axes=set(np.argsort(sz)[-160:]);best=None
        for k in range(12):
            p=np.array(list(axes));unit=np.conj(v[p])/np.maximum(abs(v[p]),1e-30)
            A=np.c_[(g[p]*unit[:,None]).real,-np.ones(len(p))];b=-abs(v[p])
            av,vel,acc=raw+B@h[:7]
            bound=.05
            G=np.r_[B[0],-B[0],B[1],-B[1],B[2],-B[2]];R=np.r_[1-av,av,-vel+1e-10,7+vel,255-acc,255+acc]
            A=np.r_[A,np.c_[G,np.zeros((len(G),2))]];b=np.r_[b,R+1e-11]
            q=linprog([0]*8+[1],A_ub=A,b_ub=b,bounds=[(-bound,bound)]*7+[(-min(bound,h[-1]),min(bound,1-h[-1])),(0,None)],method='highs')
            if not q.success:break
            d0=q.x[:8];pred=abs(v+g@d0);old=len(axes);axes.update(np.argsort(pred)[-90:])
            if len(axes)==old:break
        if not q.success:break
        for a in (1,.7,.4,.2,.1,.05,.025):
            h1=h+a*d0;peak=float(np.max(abs(f(h1))))
            if peak<sz.max()-1e-7 and (best is None or peak<best[0]):best=(peak,h1,a)
        if not best:break
        val,h,al=best;print(j+1,val,al,h.tolist(),flush=True)
    print('check',abs(values(501,160)[0](h)).max(),h.tolist(),flush=True)
if __name__=='__main__':fit()
