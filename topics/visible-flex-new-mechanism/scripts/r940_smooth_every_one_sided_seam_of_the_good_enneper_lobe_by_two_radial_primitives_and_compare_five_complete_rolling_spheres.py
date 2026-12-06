"""One genuine two-primitive smoothing of all five junctions of the thin-lid lobe."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse import eye,vstack
from scipy.sparse.linalg import lsmr
from scipy.spatial import cKDTree
import ribbon
from sewn_native import Lobe, smooth, J, pull
RR=.4997
PH=np.linspace(0,np.pi/2,5)
class SmoothLobe(Lobe):
    def __init__(self,c,order=14):
        super().__init__(c)
        self.nodes,self.weights=np.polynomial.legendre.leggauss(order)
        self.nodes=(1+self.nodes)/2;self.weights/=2
        self.delta=np.r_[0.,np.minimum(2.e-5*self.W[1:],np.array(self.hr[1:])/32)]
        self.tail=.024*self.W
    def extend(self,i,z,u):
        out=0.
        for j,w in [(1,6),(2,-8),(3,3)]:
            f=self.raw(i-1,self.W[i-1]-j*z,u).copy()
            f[:,[1,4]]*=-j;f[:,3]*=j*j;out=out+w*f
        return out
    def moments(self,i,z,u):
        d=self.delta[i];I0=np.zeros((len(z),3,3));I1=np.zeros_like(I0)
        for node,weight in zip(self.nodes,self.weights):
            t=z*node
            delta=(self.mapped(i,t,u)-self.extend(i,t,u))[:,[0,2,5]]
            b=smooth(t/d,1)/d;h=smooth(t/d,2)/d**2
            I0+=weight*(z*(-t*h-2*b))[:,None,None]*delta
            I1+=weight*(z*h)[:,None,None]*delta
        return I0,I1
    def local(self,i,z,u):
        y=self.mapped(i,z,u);d=self.delta[i];w=self.tail[i]
        thin=z<d;trans=(z>=d)&(z<w)
        if trans.any():
            zz,uu=z[trans],u[trans];ang,inv=np.unique(uu,return_inverse=True)
            A,B=self.moments(i,np.full_like(ang,d),ang)
            A,B=A[inv],B[inv];D=A+zz[:,None,None]*B
            s=(zz-d)/(w-d);h=1-smooth(s);hp=-smooth(s,1)/(w-d);hpp=-smooth(s,2)/(w-d)**2
            add=np.stack([h[:,None]*D[:,0],hp[:,None]*D[:,0]+h[:,None]*B[:,0],
                          h[:,None]*D[:,1],hpp[:,None]*D[:,0]+2*hp[:,None]*B[:,0],
                          hp[:,None]*D[:,1]+h[:,None]*B[:,1],h[:,None]*D[:,2]],axis=1)
            y[trans]+=add
        if thin.any():
            zz,uu=z[thin],u[thin];m=self.extend(i,zz,uu);diff=y[thin]-m
            A,B=self.moments(i,zz,uu);D=A+zz[:,None,None]*B;h=smooth(zz/d);hp=smooth(zz/d,1)/d
            new=m+h[:,None,None]*diff
            new[:,[0,2,5]]+=D
            new[:,[1,4]]+=B[:,:2]-hp[:,None,None]*diff[:,[0,2]]
            y[thin]=new
        return y
    def evaluate(self,x,u,choice,t):
        x,u=np.broadcast_arrays(x,u);x,u=x.ravel(),u.ravel()
        # An actual degree-one azimuthal material change, constant on each hard collar.
        a=x/self.X[-1];s=np.sin(np.pi*a);c=np.cos(np.pi*a);scale=np.pi/self.X[-1]
        v=u+t*(1-choice*s**4);v1=-4*t*choice*s**3*c*scale
        v2=-4*t*choice*scale**2*(3*s*s*c*c-s**4)
        y=np.empty((len(x),6,3));piece=np.clip(np.searchsorted(self.X,x,side='right'),1,5)
        for i in np.unique(piece):
            mask=piece==i
            y[mask]=self.local(i,x[mask]-self.X[i-1],v[mask])
        zj=J.var(x,1);uj=J.var(v,2);uj.a[1]=v1;uj.a[3]=v2/2
        return ribbon.spin(pull(y,zj,uj),t)
def grid(m,n,z,shift):
    points=list(z.X)
    for i in range(1,6):
        d=z.delta[i];w=z.W[i];h=z.hr[i];root=z.X[i-1]
        b=np.unique(np.r_[0,d,h,.024*w,.12*w,.28*w,.50*w,.74*w,w])
        nodes=np.polynomial.legendre.leggauss(m)[0]
        points.extend(root+(b[:-1,None]+np.diff(b)[:,None]*(1+nodes)/2).ravel())
    x=np.unique(points);u=2*np.pi*(np.arange(n)+shift)/n
    return np.meshgrid(x,u,indexing='ij')
def basis(x,u,model):
    br=np.unique(np.r_[0.,model.X,[(a+b)/2 for a,b in zip(model.X[:-1],model.X[1:])]])
    kn=np.r_[[0.]*5,br,[br[-1]]*5];rr=BSpline(kn,np.eye(len(kn)-6)[:,3:-3],5)
    x,u=x.ravel(),u.ravel();m=np.arange(1,5);q=u[:,None]*m
    ang=[np.c_[np.ones(len(x)),np.cos(q),np.sin(q)],np.c_[0*x,-m*np.sin(q),m*np.cos(q)],np.c_[0*x,-m**2*np.cos(q),-m**2*np.sin(q)]]
    return np.stack([(rr(x,nu=i)[:,:,None]*ang[j][:,None,:]).reshape(len(x),-1) for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]])
class Movie(ribbon.All):
    def __init__(self,z,grid,choice):
        x,u=grid;self.s=x.ravel();self.u=u.ravel();self.shape=x.shape;self.B=basis(x,u,z)
        self.y=np.stack([z.evaluate(x,u,choice,t) for t in PH]);self.hard=[];self.z=z
        c=z.c;P,N=ribbon.jj.hard(c,30,181);self.table=ribbon.jj.meridians(c,119)
        # The whole source/target hard disk is rotated. Its angular relabel does not change the point set.
        for t in PH:self.hard.append((ribbon.spin(P,t),ribbon.spin(N,t)))
    def audit(self,y,i):
        G,n,a,k,ray=ribbon.forms(y);P=y[:,0];hp,hn=self.hard[i];allp=np.r_[P,hp];nn=np.r_[n,hn]
        tree=cKDTree(allp);balls=[]
        for sg in [-1,1]:
            ds,j=tree.query(allp+sg*RR*nn);h=int(ds.argmin())
            balls.append([float(ds[h]-RR),h,int(j[h]),allp[h].tolist(),allp[j[h]].tolist()])
        ix=int(np.argmax(abs(k))//2);orders=[(1,0,1),(-1,0,1),(0,1,1),(0,-1,1),(1,-1,2),(-1,1,2)]
        low=[float(ribbon.jj.near_static(P+sg*RR*n,self.table[ss]).min()-fac*RR) for sg,ss,fac in orders]
        return dict(curvature=float(abs(k).max()),position=[float(self.s[ix]),float(self.u[ix])],min_jac=float(a.min()),
                    self_and_hard_gaps=balls,outer_static_meridian_envelopes=low)
def main(config,out):
    c=json.loads(config.read_text());out.mkdir(exist_ok=True,parents=True);model=SmoothLobe(c)
    seam=[];angles=np.linspace(0,2*np.pi,65,endpoint=False)+.006
    for i in range(1,6):
        left=model.raw(i-1,np.full_like(angles,model.W[i-1]),angles)
        right=model.local(i,0*angles,angles)
        seam.append(float(np.max(abs(left-right)/(1+abs(left)))))
    if max(seam)>1.e-8:raise ArithmeticError(('six sewn traces',seam))
    print('TRUE_SEAM_CHARTS',json.dumps(dict(rates=model.rates,widths=model.delta.tolist(),seams=seam)),flush=True)
    grids=[grid(1,35,model,.193),grid(2,61,model,.317),grid(3,89,model,.543)]
    profiles=[];probes=[]
    for choice in (0.,.45,.85):
        m=Movie(model,grids[0],choice);c0=np.zeros((5,m.B.shape[-1],3));Y,_,_,stats=m.read(c0)
        probes.append(m);profiles.append([choice,max(d['metric'] for d in stats)])
        print('TRUE_BODY_PHASE_CLOCK',profiles[-1],flush=True)
    choice=min(profiles,key=lambda a:a[1])[0]
    picked=[row[0] for row in profiles].index(choice)
    maps=[probes[picked]]+[Movie(model,g,choice) for g in grids[1:]]
    del probes
    coeff=np.zeros((5,maps[0].B.shape[-1],3))
    def save(tag):
        report={}
        for name,m in zip(('work','held','independent'),maps):
            Y,_,_,obs=m.read(coeff);audit=[m.audit(y,i) for i,y in enumerate(Y)]
            report[name]=dict(metric=obs,audit=audit)
            np.savez_compressed(out/(tag+'-'+name+'.npz'),s=m.s,u=m.u,seams=seam,phases=PH,jets=Y,coeff=coeff,
                                 phase_clock=choice,widths=model.W,transition_widths=model.delta)
            print('ACTUAL_SEWN',tag,name,json.dumps([[o['metric'],a['curvature'],a['position'],min(v[0] for v in a['self_and_hard_gaps']),min(a['outer_static_meridian_envelopes'])] for o,a in zip(obs,audit)]),flush=True)
            (out/(tag+'-intermediate.json')).write_text(json.dumps(report,allow_nan=False))
        return report
    initial=save('sewn-before-free-physical-update');history=[]
    work,held,fine=maps
    for step in range(3):
        A,b,old=work.linear(coeff)
        dc=lsmr(vstack([A,2*eye(A.shape[1])]),np.r_[b,np.zeros(A.shape[1])],maxiter=250,atol=2e-7,btol=2e-7)[0].reshape(coeff.shape)
        dc*=min(1.,.035/max(abs(dc).max(),1.e-14))
        obs=[old,held.read(coeff)[-1]];peak=lambda obs,key:max(d[key] for block in obs for d in block)
        oldg=peak(obs,'metric');oldk=peak(obs,'curvature')
        best=None
        for factor in [1.,.25,.0625,.015625,.00390625,.0009765625]:
            trial=[m.read(coeff+factor*dc)[-1] for m in (work,held)]
            gg=peak(trial,'metric');kk=peak(trial,'curvature')
            if gg<oldg-1.e-7 and kk<max(1/RR,oldk)+2.e-8 and (best is None or gg<best[0]):
                best=gg,factor,kk
        if best is None:history.append(dict(rejected=True));break
        gg,factor,kk=best;coeff+=factor*dc;history.append(dict(factor=factor,metric=gg,curvature=kk))
        print('SEWN_PHYSICAL_STEP',history[-1],flush=True)
    final=save('sewn-actual-free-physical-update') if any('factor' in h for h in history) else initial
    (out/'summary.json').write_text(json.dumps(dict(initial=initial,final=final,phase_clocks=profiles,choice=choice,
                    seam_errors=seam,history=history,scope='Exact integral defines the physical C2 maps. Numerical six-jet values use split Gauss quadrature. Geometry, metric and tube of the new full figures receive finite tests.'),allow_nan=False))
if __name__=='__main__':main(*[Path(x) for x in sys.argv[1:]])
