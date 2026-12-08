"""One scalar per physical meridian plus one scalar per pitch; use actual Cartesian derivatives throughout."""
from pathlib import Path
import numpy as np,json
from scipy.optimize import brentq
from scipy.integrate import cumulative_simpson
import scalar_graph as g
import physical_area as pa
import reduce_initial as old
from sections import local,signed_witness,log_metric

T=2*np.pi
def clamp(w):
    z=w.a[0];a=.12;d=1.40;y=np.clip((abs(z)-a)/d,0,1)
    return g.W.chain(w,y**3*(10+y*(-15+6*y)),np.sign(z)*30*y*y*(1-y)**2/d,60*y*(1-y)*(1-2*y)/d**2)
def product(b,P):
    f,d,h=b
    out=P*f[...,None,None]
    out[...,1,:]+=d[...,None]*P[...,0,:]
    out[...,3,:]+=2*d[...,None]*P[...,1,:]+h[...,None]*P[...,0,:]
    out[...,4,:]+=d[...,None]*P[...,2,:]
    return out
class Row:
    def __init__(self,p,v,n=145,order=6,bins=35):
        self.p=p;self.model=pa.build(dict(par=p.tolist(),side=1),v,p[9],4096);self.R=p[9]
        angle=np.arange(1536)*T/1536;du=self.model['G'](angle,nu=1);duu=self.model['G'](angle,nu=2)
        speed=(du*du).sum(-1);K=duu/speed[:,None]-du*((du*duu).sum(-1)/speed**2)[:,None]
        ah=np.fft.rfft(K,axis=0);ah[161:]=0
        self.curv=g.curve(np.fft.irfft(ah,n=len(K),axis=0))
        q,w=pa.profile_angles(order,bins)
        # Integrate on separate panels at the two additional C^2 cutoffs in each sign.
        from numpy.polynomial.legendre import leggauss
        cm=np.array([.00008,.00016,.00016+.055*(.62-.00016),.00016+(1/np.sqrt(2)-.0275)*(.62-.00016),.00016+(1/np.sqrt(2)+.0275)*(.62-.00016),.00016+.945*(.62-.00016),.62,.12,1.52])
        edges=np.unique(np.r_[-np.pi,0.,np.pi,np.linspace(-np.pi,np.pi,bins+1),cm,-cm]);nodes,ws=leggauss(order)
        q=((edges[1:,None]+edges[:-1,None])/2+(edges[1:,None]-edges[:-1,None])*nodes/2).ravel()
        self.weights=((edges[1:,None]-edges[:-1,None])*ws/2).ravel()
        self.u=np.arange(n)*T/n
        self.work=self.components(self.u[:,None],q[None,:])
    def components(self,u,w):
        u,w=np.broadcast_arrays(u,w);Z=g.field(self.model,u,w,8e-5,.62,False)[0]
        U,W=g.J(u,1,0),g.J(w,0,1);n=g.get(self.model['N'],U);b=g.get(self.model['B'],U);cur=g.get(self.curv,U)
        er=[g.W.cs(W)*x+g.W.sn(W)*y for x,y in zip(n,b)];M=clamp(W);kw=g.dots(cur,er)
        return Z,g.asarray([M*kw*x for x in er],u.shape),g.asarray([M*x for x in er],u.shape)
    def fiber(self,s):
        Z,Q,P=self.work;V=Z[...,2,:]+s*Q[...,2,:];W=P[...,2,:];b=np.zeros(len(self.u))
        for _ in range(9):
            X=V+b[:,None,None]*W;l=np.linalg.norm(X,axis=-1);res=l@self.weights-T*self.R
            slope=((X*W).sum(-1)/l)@self.weights
            if np.min(slope)<.05:raise ValueError('meridian scalar derivative')
            if np.max(abs(res))<2e-13:break
            b-=np.clip(res/slope,-.024,.024)
        if max(abs(res))>1e-10:raise ValueError('meridian equality failed')
        B=g.curve(b);bb=tuple(B(self.u,nu=k)[:,None] for k in range(3));Y=Z+s*Q+product(bb,P)
        area=float((np.linalg.norm(np.cross(Y[...,1,:],Y[...,2,:]),axis=-1)@self.weights).mean()*T)
        return area,B,b,float(slope.min())
    def solve(self,target):
        a=self.fiber(0.)[0]-target
        if abs(a)<1e-12:s=0.
        else:
            cand=[]
            for sz in (.00008,.00032,.0012,.004,.012,.032,.06):
                for t in (-sz,sz):
                    try:
                        x=self.fiber(t)[0]-target
                        if x*a<=0:cand.append((min(t,0),max(t,0)))
                    except ValueError:pass
                if cand:break
            if not cand:raise ValueError('coupled whole area bracket empty')
            lo,hi=cand[0];s=float(brentq(lambda y:self.fiber(y)[0]-target,lo,hi,xtol=3e-14))
        ar,B,b,grad=self.fiber(s)
        return s,B,b,ar,grad
    def actual(self,u,w,s,B):
        u,w=np.broadcast_arrays(u,w);Z,Q,P=self.components(u,w)
        return Z+s*Q+product(tuple(B(u%T,nu=k) for k in range(3)),P)
def shear_window(row,s,B):
    u=np.arange(83)*T/83;q=np.unique(np.r_[np.linspace(0,T,475),0.,T,np.geomspace(1e-6,.62,31),T-np.geomspace(1e-6,.62,31)])
    qq=((q+np.pi)%T-np.pi);Y=row.actual(u[:,None],qq[None,:],s,B);Tu,Tw=Y[...,1,:],Y[...,2,:]
    E=(Tu*Tu).sum(-1);F=(Tu*Tw).sum(-1);G=(Tw*Tw).sum(-1);l=np.sqrt(G);lu=(Tw*Y[...,4,:]).sum(-1)/l
    I=cumulative_simpson(l,x=q,axis=1,initial=0.);Ip=cumulative_simpson(lu,x=q,axis=1,initial=0.)
    L=I[:,-1:];Lp=Ip[:,-1:];tdu=T*(Ip/L-I*Lp/L**2)
    height=np.sqrt(E-F*F/G);b=F/(L/T*l)-tdu
    lo=np.zeros(len(u));hi=np.max(abs(b)*(L/T)/height,axis=1)+1e-7
    for _ in range(34):
        mid=(lo+hi)/2;t=mid[:,None]*height/(L/T);pos=np.max(b-t,axis=1)<=np.min(b+t,axis=1)
        hi=np.where(pos,mid,hi);lo=np.where(pos,lo,mid)
    return dict(merid_low=float(L.min()/np.sqrt(1+hi.max()**2)),merid_up=float(L.min()),worst_shear=float(hi.max()),merid_cubic_mismatch=float(np.max(abs(L-T*row.R))))
def main():
    prev=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    oldfit=json.loads((prev/'fixed-radius-and-common-hard-shape.json').read_text());p=np.array(oldfit['selected'])
    initial=oldfit['actual_held'][0]['pitch'];terminal=oldfit['actual_held'][-1]['pitch']
    stages=np.linspace(initial,terminal,17)
    # The preliminary zero-perimeter-correction areas determine a common target, with the same physical driver at every time.
    rough=[]
    for v in stages:
        f=Row(p,float(v),n=77,order=4,bins=24);rough.append(f.fiber(0.)[0])
    target=float((max(rough)+min(rough))/2);record=dict(parameters=p.tolist(),zero_area=rough,target=target,held=[]);grams=[];marks=[]
    def save():(out/'coupled-physical-area-and-meridians.json').write_text(json.dumps(record,indent=1))
    save()
    for i,v in enumerate(stages):
        f=Row(p,float(v),n=145,order=6,bins=36);s,B,b,area,grad=f.solve(target)
        h=2e-6;ga=(f.fiber(s+h)[0]-f.fiber(s-h)[0])/(2*h)
        u=(np.arange(177)+.31)*T/177;q=np.unique(np.r_[(np.arange(203)+.27)*T/203-np.pi,np.geomspace(9e-6,.66,29),-np.geomspace(9e-6,.66,29),0.,np.linspace(.00008,.00016,7),-np.linspace(.00008,.00016,7)])
        W=f.actual(u[:,None],q[None,:],s,B);D=old.diameter(W,None,None,None,False)
        if i==0:old.RHO=D/10
        bs=old.balls(W);k=float(local(W)[2].max())
        f2=Row(p,float(v),n=171,order=8,bins=47);Z,Q,P=f2.work;u2=f2.u
        Wa=Z+s*Q+product(tuple(B(u2,nu=j)[:,None] for j in range(3)),P)
        ar=(np.linalg.norm(np.cross(Wa[...,1,:],Wa[...,2,:]),axis=-1)@f2.weights).mean()*T
        mer=np.linalg.norm(Wa[...,2,:],axis=-1)@f2.weights
        shear=shear_window(f,s,B)
        uu,ww=np.meshgrid(np.arange(65)*T/65,np.unique(np.r_[np.arange(75)*T/75-np.pi,0.,1e-6,-1e-6]),indexing='ij');U,V=g.material_map(f.model,g.J(uu,1,0),g.J(ww,0,1));actual=f.actual(U.a[0],V.a[0],s,B)
        tu=actual[...,1,:]*U.a[1][...,None]+actual[...,2,:]*V.a[1][...,None]
        tw=actual[...,1,:]*U.a[2][...,None]+actual[...,2,:]*V.a[2][...,None]
        grams.append(np.stack([(tu**2).sum(-1),(tu*tw).sum(-1),(tw**2).sum(-1)],-1))
        if i in (0,len(stages)-1):marks.append(actual[...,0,:].reshape(-1,3)[::5])
        exact=g.asarray(g.hard(f.model,g.J(uu,1,0),g.W.scale*g.J(ww,0,1)),uu.shape);inside=abs(ww)<1.1e-6
        err=max(float(abs(z[inside]-exact[...,j,:][inside]).max()) for j,z in enumerate((actual[...,0,:],tu,tw)))
        record['held'].append(dict(v=float(v),sigma=s,b_min=float(b.min()),b_max=float(b.max()),b=b.tolist(),D=D,kappa=k,rk=k*old.RHO,balls=bs,independent_area=float(ar),independent_meridian_error=float(np.max(abs(mer-T*p[9]))),fiber_derivative=grad,whole_area_derivative=ga,hard=err,**shear))
        print('actual simultaneous meridian and area',i,v,s,ar-target,np.max(abs(mer-T*p[9])),k*old.RHO,min(bs),shear,flush=True);save()
        if i in (0,len(stages)-1):np.savez_compressed(out/f'actual-complete-double-conservation-{i}.npz',u=u,q=q,W=W.astype(np.float32),parameters=p,b=b,sigma=s,v=v)
    pro=[signed_witness(*marks,sg) for sg in (1,-1)]
    record.update(marked=min(a['lower'] for a in pro)/record['held'][0]['D'],unmarked=abs(record['held'][-1]['D']-record['held'][0]['D'])/2,full_log=max(float(log_metric(a,b).max()) for i,a in enumerate(grams) for b in grams[:i]),signed=pro)
    print('coupled total',record['marked'],record['unmarked'],record['full_log'],max(a['rk'] for a in record['held']),min(min(a['balls']) for a in record['held']),flush=True)
    save()
if __name__=='__main__':main()
