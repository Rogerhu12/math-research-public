"""Search an off-axis throat plane, retaining exact cross-section angles in signed distances."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import differential_evolution
import search,poses
R=.4651
BUDGET=4.6503936
CASES=[(0,0,0,0,0),(.08,0,0,0,0),(-.08,0,0,0,0),(0,0,0,.055,0),(.08,0,0,.04,0),(-.08,0,0,.04,0)]
def dirs():
    for az in [0,18,-18,36,-36,60,-60,90,-90,180]:
        for el in [0,22,-22,42]:
            a,b=np.deg2rad([az,el])
            e=np.array([np.cos(b)*np.cos(a),np.cos(b)*np.sin(a),np.sin(b)])
            v=np.array([-np.sin(a),np.cos(a),0.])
            yield az,el,e,v,np.cross(e,v)
def projected(X,e,f,g):
    return X@e,X@f,X@g
def least_plane(X,Y,price,e,eps=1e-9):
    d2=np.sum((X[:,None,:]-Y[None,:,:])**2,axis=2)
    xp=(X@e)[:,None];yp=(Y@e)[None,:]
    a=price**2-d2
    c=.5*(xp+yp+np.sqrt(np.maximum(0,(xp-yp)**2+a)))
    c=np.where(a>eps,c,-np.inf)
    ii=np.unravel_index(np.argmax(c),c.shape)
    return float(c[ii]),list(map(int,ii))
def circle_cost(w,pr):
    c,y,z,rad,beta=w
    cb,sb=np.cos(beta),np.sin(beta)
    gap=np.inf
    for si,sj,num in poses.CONSTRAINTS:
        u,v,h=pr[sj+1]
        dist=np.hypot(u-c-si*R*sb,np.hypot(v-y,h-z)-abs(rad+si*R*cb))
        gap=min(gap,float(dist.min())-num*R)
    u,v,h=pr[0]
    diam=max(2*(abs(rad-R*cb)+R),float(np.hypot(u-c+R*sb,np.hypot(v-y,h-z)+abs(rad-R*cb)).max())+2*R)
    return gap,diam
def triangle(X,Y,price,e,f,g,w,n=256):
    c,y,z,rad,beta=w
    ang=2*np.pi*np.arange(n)/n
    C=c*e+(y+rad*np.cos(ang))[:,None]*f+(z+rad*np.sin(ang))[:,None]*g
    hi=np.linalg.norm(C[:,None,:]-X[None,:,:],axis=2)
    lo=np.linalg.norm(C[:,None,:]-Y[None,:,:],axis=2)
    pts=np.empty_like(price);arg=np.empty(price.shape,int)
    for i in range(len(X)):
        d=hi[:,i,None]+lo
        arg[i]=np.argmin(d,axis=0);pts[i]=np.min(d,axis=0)
    # Distance along the circle is Lipschitz for each leg, including coincident endpoints.
    lower=pts-2*rad*np.pi/n
    ij=np.unravel_index(np.argmin(lower-price),price.shape)
    return [float((lower-price)[ij]),list(map(int,ij)),int(arg[ij])]
def run(case,src,out):
    mode=CASES[case];p,u=search.upper_labels()
    X,N=poses.physical(mode,p,u)
    with np.load(src) as d:
        Y=d['lower']*1e-6;M=d['lower_normal']*1e-6
    M/=np.linalg.norm(M,axis=1)[:,None]
    req,pen=poses.prices(mode,p,u,Y,M)
    p0,u0=np.meshgrid(np.linspace(0,search.Q,9),np.arange(48)*np.pi/24,indexing='ij')
    C,Q=poses.physical(mode,p0.ravel(),u0.ravel())
    P=np.r_[C,Y[::4]];K=np.r_[Q,M[::4]]
    p0,u0=np.meshgrid(np.linspace(0,search.Q,24),np.arange(160)*np.pi/80,indexing='ij')
    C,Q=poses.physical(mode,p0.ravel(),u0.ravel())
    EP=np.r_[C,Y];EK=np.r_[Q,M]
    trials=[]
    for ia,(az,el,e,f,g) in enumerate(dirs()):
        pr=[projected(P+s*R*K,e,f,g) for s in (-1,0,1)]
        threshold,ind=least_plane(X,Y,req,e)
        # The first target uses all measured pairs. The second independently targets the two weak marks.
        weak=49+np.array([6,18])
        weakc,wi=least_plane(X[weak],Y,req[weak],e)
        for typ,tar in enumerate((threshold,weakc)):
            def objective(w):
                gap,D=circle_cost(w,pr)
                return -min(gap,BUDGET-D,w[0]-tar)
            sol=differential_evolution(objective,[(-.25,2.8),(-1.4,1.4),(-.5,2.9),(.472,1.15),(-1.50,1.50)],
                  seed=991+case+41*ia+typ,tol=.002,popsize=5,maxiter=31,polish=False,workers=1)
            trial=dict(az=az,el=el,typ=typ,c_all=threshold,c_weak=weakc,ij=ind,
                       w=sol.x.tolist(),cheap=-float(sol.fun))
            trials.append(trial)
    result=[]
    # At least one best geometric proposal for each direction; all are checked on independent hard points.
    for az,el,e,f,g in dirs():
        sub=sorted((t for t in trials if t['az']==az and t['el']==el),key=lambda t:-t['cheap'])
        ep=[projected(EP+s*R*EK,e,f,g) for s in (-1,0,1)]
        for t in sub:
            gap,D=circle_cost(t['w'],ep)
            t.update(held_gap=gap,held_ring_diameter=D)
            t['held']=min(gap,BUDGET-D,t['w'][0]-(t['c_all'] if t['typ']==0 else t['c_weak']))
            result.append(t)
    result.sort(key=lambda x:-x['held'])
    for t in result[:8]:
        e,f,g=next((e,f,g) for az,el,e,f,g in dirs() if az==t['az'] and el==t['el'])
        t['chords']=triangle(X,Y,req,e,f,g,t['w'])
        t['tangent']=triangle(X,Y,pen,e,f,g,t['w'])
        t['center']=(t['w'][0]*e+t['w'][1]*f+t['w'][2]*g).tolist()
    report=dict(mode=mode,r=R,all_plane=max((t for t in result if t['typ']==0),key=lambda t:t['held']),
                weak_plane=max((t for t in result if t['typ']==1),key=lambda t:t['held']),
                best_actual_path=max(result[:8],key=lambda t:min(t['chords'][0],t['held_gap'],BUDGET-t['held_ring_diameter'])),
                all_trials=result)
    out.mkdir(parents=True,exist_ok=True)
    (out/'off-axis-throats.json').write_text(json.dumps(report,separators=(',',':')))
    for k in ('all_plane','weak_plane','best_actual_path'):
        print('SINGLE_SIDE_THROAT',case,k,json.dumps(report[k]),flush=True)
if __name__=='__main__':run(int(sys.argv[3]),Path(sys.argv[1]),Path(sys.argv[2]))
