"""Trace actual surface feet through physical cap, rolloff and body regions; optimize time inside each clock interval."""
import json,time
from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar,minimize
from scipy.spatial import cKDTree
from capsule import data,alpha,curvature,pose,cap_profile,H,S,ELL,R0,DIST,chart
from ambient_basis import WholeAmbientBasis
import joint
R=joint.R
def sites(n,m):
    P=[]
    for g,vs in ((0,np.linspace(0,1,n)),(1,[.12,.35,.50,.65,.88]),(2,[.20,.8]),(3,[.02,.25,.5,.75,.98]),(4,np.linspace(.003,1,n//2+1))):
        for sign in (-1,1):
            for v in vs:
                if g==0 and v==0 and sign<0:continue
                for u in 2*np.pi*(np.arange(m)+.193)/m:P.append((g,sign,v,u))
    return np.array(P)
def frame(t,addr):
    g=addr[:,0].astype(int);sign=addr[:,1];v=addr[:,2];u=addr[:,3]
    a,L,K,k=data(t);s=sign*np.select([g==0,g==1,g==2],[v*(L/2-2*ELL),L/2-2*ELL+ELL*v,L/2-ELL+ELL*v],L/2)
    C,T,n=pose(s,L,k);B=np.zeros_like(T);B[:,2]=1
    cu=np.cos(u);su=np.sin(u);A=cu[:,None]*n+su[:,None]*B;E=-su[:,None]*n+cu[:,None]*B
    ka,kp=curvature(s,L,k);N=A.copy();V=T.copy();X=C+a*A;k1=-ka*cu/(1-a*ka*cu);k2=np.full(len(s),1/a)
    z=g>=3
    if z.any():
        vv=np.where(g[z]==3,v[z]*H,H+v[z]*(S-H));rad,d,sn,cs,kr=cap_profile(vv)
        X[z]=C[z]+(sign[z]*a*d)[:,None]*T[z]+(a*rad)[:,None]*A[z]
        N[z]=(sign[z]*sn)[:,None]*T[z]+cs[:,None]*A[z]
        V[z]=cs[:,None]*T[z]-(sign[z]*sn)[:,None]*A[z]
        k1[z]=kr/a
        k2[z]=np.where(vv>=H,R0/a,cs/(a*np.maximum(rad,1e-20)))
    # This orthonormal frame has outward cross product. Its geodesic normal-chart acceleration is -II N.
    return np.stack([X,V,-E,-k1[:,None]*N,np.zeros_like(N),-k2[:,None]*N],1)
def backward(t,qu):
    # Recover genuine world feet from the old fixed-q audit before identifying their physical feature.
    q=qu[:,0];u=qu[:,1];a,L,K,k=data(t);bound=(L-a*K)/2;sg=np.where(q>=0,1.,-1.);qa=abs(q)
    z=np.minimum(qa,bound)/(1-a*k)
    for _ in range(7):
        c,_=curvature(z,L,k);z=np.clip(z-(z-a*alpha(z,L,k)-np.minimum(qa,bound))/(1-a*c),0,L/2)
    v=(qa-bound)*R0/a
    g=np.select([qa>bound+a*H/R0,qa>bound,z>L/2-ELL,z>L/2-2*ELL],[4,3,2,1],0).astype(int)
    x=np.select([g==4,g==3,g==2,g==1],[(v-H)/(S-H),v/H,(z-L/2+ELL)/ELL,(z-L/2+2*ELL)/ELL],z/(L/2-2*ELL))
    return np.stack([g,sg,np.clip(x,0,1),u],1)
class Shape:
    def __init__(self,a):
        self.h=[a['previous_centers'],a['new_centers']];self.c=[a['previous_coefficients'],a['new_coefficients']]
        self.o=[a['previous_origin'],a['new_origin']];self.rad=[3.1,2.85];self.bg=[.003,.005]
    def field(self,t,addr,scale=1.):
        w=frame(t,addr);tt=joint.TIME(t)
        for j,(cc,org,rad,bg,c) in enumerate(zip(self.h,self.o,self.rad,self.bg,self.c)):
            b=WholeAmbientBasis(w,cc,rad,origin=org,linear_scale=4.,background=bg)
            w=w+(scale if j else 1.)*b.eval(np.einsum('i,ijk->jk',tt,c))
        return w
    def item(self,t,tag,A,B,scale=1.):
        p=A[None,:] if B is None else np.stack([A,B])
        w=self.field(t,p,scale);G,N,K,ar=joint.metrics(w);X=w[:,0]
        if tag=='negative':return -R*K[0,0]-1
        if tag=='positive':return R*K[0,1]-1
        if tag=='opposed':return 1-np.linalg.norm(X[0]+R*N[0]-X[1]+R*N[1])/(2*R)
        return 1-np.linalg.norm(X[0]+(1 if tag=='ordinary_plus' else -1)*R*N[0]-X[1])/R
def cloud(obj,t,pts,scale=1.,nf=3):
    w=obj.field(t,pts,scale);G,N,K,ar=joint.metrics(w);X=w[:,0];out={}
    def add(tag,vals,others=None):
        score=vals.copy();lst=[];ids=np.arange(len(X))
        for _ in range(nf):
            i=int(np.argmax(score))
            if not np.isfinite(score[i]):break
            j=int(others[i]) if others is not None else None
            lst.append(dict(t=float(t),kind=tag,margin=float(score[i]),A=pts[i].tolist(),B=None if j is None else pts[j].tolist(),
               xyz=X[i].tolist(),other_xyz=None if j is None else X[j].tolist()))
            score[np.linalg.norm(X-X[i],axis=1)<.35]=-np.inf
        out[tag]=lst
    add('negative',-R*K[:,0]-1);add('positive',R*K[:,1]-1)
    for tag,centers,tgt,rr in (('ordinary_plus',X+R*N,X,R),('ordinary_minus',X-R*N,X,R),('opposed',X+R*N,X-R*N,2*R)):
        d,j=cKDTree(tgt).query(centers,k=min(20,len(X)))
        # Explicitly remove duplicate feet and tiny local chords from this remote-foot column. They remain covered by the focal column, not by a global theorem here.
        mask=np.linalg.norm(X[j]-X[:,None],axis=-1)>.080
        dd=np.where(mask,d,np.inf);ix=np.argmin(dd,1);i=np.arange(len(X))
        add(tag,1-dd[i,ix]/rr,j[i,ix])
    return out
def native_old(data,obj):
    original=np.r_[joint.grid(22,36,.61),joint.sections()]
    tags=[]
    for t,indices in data['geometry']['bad_sites']:
        a=np.r_[backward(t,original),[[4.,-1.,1.,0.],[4.,1.,1.,0.]]]
        z=cloud(obj,t,a,1.,1)
        for tag,b in z.items():tags+=b
    return sorted(tags,key=lambda d:-d['margin'])
def collect(obj,times,pts,scale):
    L=[]
    for t in times:
        for tag,z in cloud(obj,t,pts,scale).items():L+=z
    return L
def polish(obj,records,scale):
    sel=[]
    for j in range(4):
        lo=j/4;hi=(j+1)/4
        for tag in ('negative','positive','ordinary_plus','ordinary_minus','opposed'):
            group=sorted([a for a in records if lo-1e-10<=a['t']<=hi+1e-10 and a['kind']==tag],key=lambda q:-q['margin'])
            if not group:continue
            seen=[]
            for rec in group:
                a=np.array(rec['A']);b=None if rec['B'] is None else np.array(rec['B'])
                if any(abs(a[0]-x[0])<.01 and a[1]==x[1] and abs(a[2]-x[2])<.12 and abs(np.angle(np.exp(1j*(a[3]-x[3]))))<.45 for x in seen):continue
                seen.append(a)
                def score(t):return float(obj.item(t,tag,a,b,scale(t) if callable(scale) else scale))
                ts=np.linspace(lo,hi,7);gg=np.array([score(t) for t in ts]);best=(ts[gg.argmax()],gg.max())
                for k in range(1,len(ts)-1):
                    if gg[k]>=max(gg[k-1],gg[k+1]):
                        opt=minimize_scalar(lambda f:-score(f),bounds=(ts[k-1],ts[k+1]),method='bounded',options=dict(xatol=3e-7))
                        if -opt.fun>best[1]:best=(opt.x,-opt.fun)
                sel.append(dict(kind=tag,clock_interval=[lo,hi],t=float(best[0]),margin=float(best[1]),sample=float(rec['margin']),A=a.tolist(),B=None if b is None else b.tolist()))
                if len(seen)>=2:break
    return sorted(sel,key=lambda d:-d['margin'])
def spatial(obj,sel,scale):
    ret=[]
    for p in sel:
        lo,hi=p['clock_interval'];tag=p['kind'];a=np.array(p['A']);b=None if p['B'] is None else np.array(p['B'])
        initial=[p['t'],a[2],a[3]]+([] if b is None else [b[2],b[3]])
        limits=[(lo,hi),(0,1),(a[3]-.55,a[3]+.55)]+([] if b is None else [(0,1),(b[3]-.55,b[3]+.55)])
        def calc(var):
            av=a.copy();av[2:]=var[1:3];bv=None
            if b is not None:bv=b.copy();bv[2:]=var[3:5]
            return obj.item(var[0],tag,av,bv,scale(var[0]) if callable(scale) else scale)
        op=minimize(lambda x:-calc(x),initial,method='L-BFGS-B',bounds=limits,options=dict(maxiter=26,ftol=3e-12,gtol=1e-7))
        var=op.x if -op.fun>=p['margin'] else np.array(initial);v=calc(var)
        av=a.copy();av[2:]=var[1:3]
        if b is not None:b[2:]=var[3:5]
        ret.append(dict(**{k:y for k,y in p.items() if k not in ('t','margin','A','B')},t=float(var[0]),margin=float(v),
             A=av.tolist(),B=None if b is None else b.tolist(),old_t=p['t'],old_margin=p['margin']))
    return sorted(ret,key=lambda d:-d['margin'])
def main():
    out=Path('result');out.mkdir(exist_ok=True);tic=time.monotonic()
    src=next(Path('prior').rglob('complete-joint-variable-initial-physical-capsule-and-full-nonlinear-material-longitudes.npz'))
    info=json.loads((src.parent/'summary.json').read_text());obj=Shape(np.load(src));points=sites(17,55)
    old=native_old(info,obj)
    print('CAPSULE_EXACT_FEATURES_OF_OLD_HELD_FAILURE',json.dumps(old[:3]),flush=True)
    raw=collect(obj,np.linspace(0.,1.,17),points,1.)
    p=spatial(obj,polish(obj,raw+old,1.),1.)
    print('CAPSULE_CONTINUOUS_TIME_EXTREMA_AT_FREE_FEET',json.dumps(p[:5]),flush=True)
    records=[];scores=[]
    # A compact C² time gate is selected using exact one-dimensional maxima of the unscaled path. It can fully release each responsible neighborhood.
    bad=[q for q in p if q['margin']>1e-6]
    knots=sorted(set(round(q['t'],6) for q in bad))
    def gate(t,amplitude,width):
        v=1.
        for g in knots:
            x=min(1.,abs(t-g)/width)
            v=min(v,x**3*(10+x*(-15+6*x)))
        return 1-amplitude*(1-v)
    # This finite minimum is continuous in time, which suffices for continuity in C²(M).
    for amp,width in ((.25,.17),(.45,.20),(.65,.24),(.85,.28),(1.,.35),(1.,1e5)):
        fun=lambda t:gate(t,amp,width)
        selected=[]
        for r in p:
            a=np.array(r['A']);b=None if r['B'] is None else np.array(r['B'])
            z=obj.item(r['t'],r['kind'],a,b,fun(r['t']))
            selected.append(float(z))
        # Test all original analytic extrema along the repaired clock even if their old positions now look harmless.
        if max(selected)>1e-5:
            scores.append([amp,width,max(selected),None]);continue
        test=[]
        for t in np.unique(np.r_[np.linspace(0,1,13),knots]):
            for tag,z in cloud(obj,t,points,fun(t),2).items():test+=z
        pr=polish(obj,test+p,fun)
        pp=spatial(obj,pr[:16],fun)
        worst=pp[0]['margin']
        scores.append([amp,width,max(selected),worst]);records.append(dict(parameters=[amp,width],extrema=pp))
        if worst<2e-6:break
    summary=dict(runtime=time.monotonic()-tic,old=old,original_extrema=p,repair_centers=knots,repair_trials=scores,revalidated=records,
       geometry_address=dict(columns=['feature','side','local fraction','angle radians'],features=['constant-curvature tube','axial curvature rolloff','straight axial lip','cap curvature onset','round cap to pole']),
       scope='Continuous one-dimensional extremum search within every time spline interval and bounded spatial refinement of true registered feet. This algorithm does not enclose all other surface points or prove global reach.')
    (out/'true-time-and-free-foot-extrema-of-the-two-physical-capsule-maps.json').write_text(json.dumps(summary,indent=2)+'\n')
    print('AUDITED_CAPSULE_TIME_AND_FOOT_REPAIR',json.dumps(dict(runtime=summary['runtime'],initial_top=p[0],centers=knots,trials=scores,
        best=None if not records else records[-1]['extrema'][0])),flush=True)
if __name__=='__main__':main()
