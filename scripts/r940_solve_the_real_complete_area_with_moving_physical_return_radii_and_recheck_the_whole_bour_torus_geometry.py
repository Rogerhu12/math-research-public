"""Release the physical return radius at each time and solve the full surface area before testing the other metric entries."""
from pathlib import Path
import json
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq
from scipy.interpolate import PchipInterpolator
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import pdist
import balanced as bal
import scalar_graph as G
from sections import local,signed_witness,log_metric
T=2*np.pi
BASE=.2683941618330342
def profile_angles(order,bins):
    a=8e-5;w=.62;d=.055;span=w-2*a;b=1/np.sqrt(2)-d/2
    keys=np.unique(np.r_[-np.pi,np.pi,np.linspace(-np.pi,np.pi,bins+1),(np.array([1.,-1.])[:,None]*np.array([a,2*a,2*a+d*span,2*a+b*span,2*a+(b+d)*span,2*a+(1-d)*span,w,.30])).ravel()].ravel())
    x,y=leggauss(order);q=((keys[:-1,None]+keys[1:,None])/2+(keys[1:,None]-keys[:-1,None])*x/2).ravel()
    weights=((keys[1:,None]-keys[:-1,None])*y/2).ravel()
    return q,weights
def build(z,v,R,res):
    p=dict(z);p['par']=list(z['par']);p['par'][9]=float(R)
    return bal.build(p,float(v),res)
def load_field(m,us,ws):
    u,q=np.broadcast_arrays(us,ws)
    W=G.field(m,u,q,8e-5,.62,False)[0]
    U=G.J(u,1,0);Q=G.J(q,0,1);raw=np.cos(.30)-G.W.cs(Q)
    h=np.maximum(raw.a[0],0);cut=G.W.chain(raw,h**3,3*h*h,6*h)/(1+np.cos(.30))**3
    n=G.get(m['N'],U);b=G.get(m['B'],U);co=G.W.cs(Q);si=G.W.sn(Q)
    radial=[cut*(x*co+y*si) for x,y in zip(n,b)]
    labels=[(0,0.,0.),(1,.8,0.),(1,.8,np.pi),(2,.8,np.pi/2)]
    fields=[]
    for freq,amplitude,angle in labels:
        scale=1+amplitude*G.W.cs(freq*U-angle)
        fields.append(G.asarray([a*scale for a in radial],u.shape))
    return W,fields
def d0(X):
    X=X.reshape(-1,3);return float(pdist(X[ConvexHull(X).vertices]).max())
def sleeve(m,nu,q,wq):
    u=np.arange(nu)*T/nu;W,L=load_field(m,u[:,None],q[None,:]);aw=wq[None,:]*(T/nu)
    return u,W,L,aw
class Area:
    def __init__(self,W,L,aw):
        u,v=W[:,:,1,:],W[:,:,2,:];p,q=L[:,:,1,:],L[:,:,2,:]
        self.a=np.cross(u,v);self.b=np.cross(p,v)+np.cross(u,q);self.c=np.cross(p,q);self.w=aw
    def evaluate(self,s,der=False):
        A=self.a+s*(self.b+s*self.c);l=np.linalg.norm(A,axis=-1)
        val=float(np.sum(l*self.w))
        if not der:return val
        return val,float(np.sum(self.w*(A*(self.b+2*s*self.c)).sum(-1)/l))
    def solve(self,target):
        lo,hi=-.055,.055
        if not self.evaluate(lo)<target<self.evaluate(hi):return None
        return float(brentq(lambda t:self.evaluate(t)-target,lo,hi,xtol=2e-15))
def physical_report(W,L,control,r=None):
    f=W+control*L;_,N,k,d=local(f)
    X=f[:,:,0].reshape(-1,3);res=dict(curvature=float(k.max()),diameter=d0(X),minimum_area=float(d.min()))
    if r is not None:
        nx=N.reshape(-1,3);P=X+r*nx;M=X-r*nx;tree=cKDTree(X)
        res['balls']=[float(tree.query(P,workers=2)[0].min()-r),float(tree.query(M,workers=2)[0].min()-r),float(cKDTree(P).query(M,workers=2)[0].min()-2*r)]
    return res
def main():
    root=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    doc=json.loads((root/'all-balanced-physical-graphs.json').read_text());z=doc['z']
    v=[]
    for f in sorted(root.glob('scalar-normal-complete-order-256-phase-*.npz')):
        with np.load(f) as y:v.append(float(y['v']))
    assert len(v)==7
    q,wq=profile_angles(3,18);prev=[]
    for vv in v:
        m=build(z,vv,BASE,2048);_,W,L,aw=sleeve(m,64,q,wq)
        prev.append(Area(W,L[0],aw).evaluate(0))
    targets=np.linspace(min(prev)-.018,max(prev)+.028,11)
    radii=BASE+np.array([-.003,-.0015,0,.0015,.003,.0045,.006,.008,.010,.012])
    D=[]
    for it,vv in enumerate(v):
        cand={}
        for R in radii:
            m=build(z,vv,R,2048);u,W,L,aw=sleeve(m,64,q,wq)
            for k,LL in enumerate(L):
                area=Area(W,LL,aw)
                for j,target in enumerate(targets):
                    s=area.solve(target)
                    if s is None:continue
                    geo=physical_report(W,LL,s)
                    row=dict(time=it,radius=float(R),soft_bulge=s,profile=k,target=float(target),area_derivative=area.evaluate(s,True)[1],**geo)
                    cand.setdefault((k,j),[]).append(row)
        D.append(cand)
    choices=[]
    for key in D[0]:
        if any(key not in d for d in D):continue
        later=[min(d[key],key=lambda x:x['curvature']) for d in D[1:]]
        for initial in D[0][key]:
            profile=[initial,*later];r=initial['diameter']/10
            deficit=max(a['curvature'] for a in profile)*r-1
            # One smooth radial design is interpolated through the whole interval in the subsequent held test.
            choices.append((deficit,key,profile))
    choices.sort(key=lambda row:row[0])
    pick=choices[0];print('new physical full-area candidate families',len(choices),'base areas',prev,'best',pick,flush=True)
    record=dict(previous_areas=prev,working=[dict(score=x[0],family=x[1],phases=x[2]) for x in choices[:20]])
    (out/'true-full-area-radius-continuation.json').write_text(json.dumps(record,indent=1))
    q,wq=profile_angles(6,36);qh0=np.unique(np.r_[q,np.arange(253)*T/253-np.pi,0.,np.linspace(8e-5,16e-5,13),-np.linspace(8e-5,16e-5,13)])
    winner=pick[2];target=winner[0]['target'];k=winner[0]['profile']
    Rcurve=PchipInterpolator(np.array(v)[::-1],np.array([a['radius'] for a in winner])[::-1])
    vtest=np.array(sorted(set(v+[(x+y)/2 for x,y in zip(v[:-1],v[1:])]),reverse=True))
    rows=[];marks=[];allG=[];checks=[]
    for i,vv in enumerate(vtest):
        R=float(Rcurve(vv));m=build(z,vv,R,4096)
        u,W,L,aw=sleeve(m,139,q,wq);area=Area(W,L[k],aw)
        s=area.solve(target)
        if s is None:raise ValueError('no physical area continuation')
        qind,wind=profile_angles(8,46);ui,Wi,Li,awi=sleeve(m,171,qind,wind)
        independent=Area(Wi,Li[k],awi).evaluate(s)
        u=np.arange(181)*T/181
        W,L=load_field(m,u[:,None],qh0[None,:]);geo=physical_report(W,L[k],s)
        if i==0:radius=geo['diameter']/10
        geo=physical_report(W,L[k],s,radius)
        rows.append(dict(time=i,pitch=float(vv),radius=R,soft_bulge=s,actual_area=area.evaluate(s),independent_area=independent,area_derivative=area.evaluate(s,True)[1],radius_times_curvature=radius*geo['curvature'],**geo))
        print('full actual equal-area shape',i,rows[-1],flush=True)
        # Price the physical material collar and every remote label after the real radius and normal frame change.
        uu,qq=np.meshgrid(np.arange(65)*T/65,np.unique(np.r_[np.arange(73)*T/73-np.pi,0.,1e-6,-1e-6]),indexing='ij');U=G.J(uu,1,0);Q=G.J(qq,0,1)
        A,V=G.material_map(m,U,Q);a=A.a[0];b=V.a[0]
        raw,lf=load_field(m,a,b);F=raw+s*lf[k]
        T1=F[:,:,1,:]*A.a[1][...,None]+F[:,:,2,:]*V.a[1][...,None]
        T2=F[:,:,1,:]*A.a[2][...,None]+F[:,:,2,:]*V.a[2][...,None]
        hardmask=np.abs(qq)<1.1e-6
        true=G.asarray(G.hard(m,U,G.W.scale*Q),uu.shape)
        rows[-1]['hard_position_and_tangent_error']=float(max(np.max(abs(F[:,:,0,:][hardmask]-true[:,:,0,:][hardmask])),np.max(abs(T1[hardmask]-true[:,:,1,:][hardmask])),np.max(abs(T2[hardmask]-true[:,:,2,:][hardmask]))))
        allG.append(np.stack([(T1*T1).sum(-1),(T1*T2).sum(-1),(T2*T2).sum(-1)],axis=-1))
        if i in (0,len(vtest)-1):marks.append(F[:,:,0,:].reshape(-1,3)[::5])
        record.update(held=rows)
        (out/'true-full-area-radius-continuation.json').write_text(json.dumps(record,indent=1))
        if i in (0,len(vtest)-1):
            np.savez_compressed(out/f'new-actual-area-controlled-physical-endpoint-{i}.npz',u=u,q=qh0,W=(W+s*L[k]).astype(np.float32),radius=R,soft=s)
    pro=[signed_witness(*marks,ss) for ss in (1,-1)]
    pair_log=max(float(log_metric(x,y).max()) for i,x in enumerate(allG) for y in allG[:i])
    record.update(r=radius,physical_marked=min(o['lower'] for o in pro)/(10*radius),procrustes=pro,pair_log=pair_log,unmarked_diameter_difference=abs(rows[-1]['diameter']-rows[0]['diameter'])/2)
    print('true complete area continuation',max(abs(r['independent_area']-target) for r in rows),min(r['area_derivative'] for r in rows),max(r['radius_times_curvature'] for r in rows),min(min(r['balls']) for r in rows),record['physical_marked'],pair_log,flush=True)
    (out/'true-full-area-radius-continuation.json').write_text(json.dumps(record,indent=1))
if __name__=='__main__':main()
