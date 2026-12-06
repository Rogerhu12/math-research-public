"""Two true C2 caps with radius-one curvature room, continuous phase poses, and hard mark witnesses."""
import json
import sys
from collections import namedtuple
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.spatial import cKDTree
from scipy.spatial.distance import cdist, pdist
from scipy.optimize import minimize

Turn=namedtuple('Turn','x y angle length c')
def quarter(angle,n=51):
    # Unit minimum radius of curvature. The turn rate and its first derivative vanish at the edge.
    e=.024
    def arc(t):
        t=np.asarray(t)
        def A(s):
            s=np.clip(s,0,1);return s**3-.5*s**4
        m=np.where(t<e,e*A(t/e),np.where(t<1-e,t-e/2,1-e-e*A((1-t)/e)))
        return angle*m/(1-e)
    l=angle/(1-e)
    sol=solve_ivp(lambda t,p:l*np.array([np.cos(arc(t)),np.sin(arc(t))]),(0,1),[0,0],
                  rtol=2e-12,atol=2e-14,max_step=.01,dense_output=True)
    t=np.linspace(0,1,n);X,Y=sol.sol(t)
    return Turn(X,Y,arc(t),l,float(Y[-1]))


def curves(Q,O,p):
    b,H,l,dx,rturn,rnose,rout,theta=p
    nose=Q.c*rnose;shoulder=Q.c*rturn;flat=.045 if rturn>0 else 0.
    a=flat+shoulder+nose
    straight=l-shoulder-nose
    if straight<.02:return None
    s=np.linspace(0,straight,21)
    x=np.r_[0.,0.,rturn*Q.y[1:],shoulder+s[1:],shoulder+straight+rnose*Q.x[1:]]
    y=np.r_[a,a-flat,a-flat-rturn*Q.x[1:],np.full(len(s)-1,nose),nose-rnose*Q.y[1:]]
    y[-1]=0.
    gam=np.r_[0.,0.,Q.angle[1:],np.full(len(s)-1,np.pi/2),np.pi/2-Q.angle[1:]]
    if rturn==0:
        # Here the inner boundary is a genuine cylinder with meridian tangent along its axis.
        # The terminal nose and all material angles are still rigidly carried by the same moving cap.
        x=np.r_[s,straight+rnose*Q.x[1:]]
        y=np.r_[np.full_like(s,nose),nose-rnose*Q.y[1:]]
        y[-1]=0.
        gam=np.r_[np.full(len(s),np.pi/2),np.pi/2-Q.angle[1:]]
    orad=b+rout*O.x;oz=-rout*O.y
    tf=np.linspace(b,0,31)[1:]
    # The true fixed bottom may be given a small localized, negative height marker after this screen.
    return (x,y,np.cos(gam),np.sin(gam)),(np.r_[orad,tf],np.r_[oz,np.full_like(tf,oz[-1])],
        np.r_[np.sin(O.angle),np.zeros_like(tf)],np.r_[np.cos(O.angle),-np.ones_like(tf)]),a


def inner_cloud(s,p,ang):
    x,y,nx,ny=s;b,H,l,dx,rt,rn,ro,theta=p
    X=x[:,None];R=y[:,None];c=np.cos(ang);s0=np.sin(ang)
    e=np.array([np.sin(theta),0.,np.cos(theta)])
    f=np.array([np.cos(theta),0.,-np.sin(theta)])
    g=np.array([0,1.,0]);w=c[:,None]*f+s0[:,None]*g
    return (np.array([dx,0,H])+X[:,:,None]*e+R[:,:,None]*w,
            nx[:,None,None]*e+ny[:,None,None]*w)


def signed_cross(IN,outer,r=1.):
    X,N=IN;X=X.reshape(-1,3);N=N.reshape(-1,3)
    R,Z,NR,NZ=outer;O=np.stack((R,Z),axis=1)
    def project(P):return np.stack((np.linalg.norm(P[:,:2],axis=1),P[:,2]),axis=1)
    tree=cKDTree(O)
    one=[float(tree.query(project(X+sg*r*N))[0].min()-r) for sg in (-1,1)]
    tree=cKDTree(project(X));two=[]
    for sg in (-1,1):
        centers=np.stack((abs(R+sg*r*NR),Z+sg*r*NZ),axis=1)
        two.append(float(tree.query(centers)[0].min()-r))
    return one+two


def diem(IN,out):
    P=IN.reshape(-1,3);rho=np.linalg.norm(P[:,:2],axis=1);R,Z,_,_=out
    cross=np.sqrt(np.max((rho[:,None]+R)**2+(P[:,2,None]-Z)**2))
    outer=(R[:,None]+R)**2+(Z[:,None]-Z)**2
    # Inner self diameter uses its own axial meridian shape (evaluated separately by caller).
    return max(cross,float(np.sqrt(outer.max())))


def marks(IN,out,ang,lo,p):
    b,H,l,dx,rt,rn,ro,theta=p
    P=IN.reshape(-1,3);axis=np.array([0.,1.,0.])
    c=np.cos(2*theta);s=np.sin(2*theta)
    # T_pi = R_y(-2 theta), including the rotated center. This is material motion.
    R=np.array([[c,0,-s],[0,1,0],[s,0,c]])
    d=np.array([dx,0,H]);C=np.array([-dx,0,H]);B=(P-d)@R.T+C
    r,z,_,_=out
    # Outer witness circles are sampled at x positive and negative and at y positive and negative.
    Q=np.vstack([np.stack((s1*r,s2*r,z),axis=1) for s1,s2 in [(1,0),(-1,0),(0,1),(0,-1)]])
    n=len(P);nq=len(Q)
    D=abs(cdist(P,Q)-cdist(B,Q))/2
    ix=np.unravel_index(np.argmax(D),D.shape)
    simple=float(D[ix])
    opts=[]
    for i in (0,len(IN)//4,len(IN)//2,len(IN)*3//4,len(IN)-1):
        opts.extend(range(i*len(ang),(i+1)*len(ang),max(1,len(ang)//6)))
    ids=np.unique(np.r_[opts,ix[0]]);jo=np.unique(np.r_[np.arange(0,nq,5),ix[1]])
    PA=np.vstack((P[ids],Q[jo]));PB=np.vstack((B[ids],Q[jo]))
    # All weights are nonnegative. Any individual weight vector gives a lower bound,
    # even when the concave maximum is not found or the matrix is singular.
    count=len(PA);w=np.full(count,1/count)
    def pro(w):
        ca=w@PA;cb=w@PB
        x=PA-ca;y=PB-cb
        U,_,V=np.linalg.svd(x.T@(w[:,None]*y))
        V0=U@V
        resid=np.sum((x@V0-y)**2,axis=1)
        return float(w@resid),resid
    for k in range(45):
        z,e=pro(w);j=int(np.argmax(e))
        if e[j]<z*1.00001:break
        d0=-w;d0[j]+=1
        if not np.any(d0):break
        # exact concavity gives a safe monotone scalar search
        ll,rr=0.,1.
        for _ in range(11):
            t=(ll+rr)/2
            if pro(w+t*d0)[1]@d0>=0:ll=t
            else:rr=t
        ww=w+(ll+rr)/2*d0
        if pro(ww)[0]>z:w=ww
        else:break
    rms=np.sqrt(pro(w)[0])
    return dict(pair_lower=simple,pair=[P[ix[0]].tolist(),B[ix[0]].tolist(),Q[ix[1]].tolist()],
                weighted_RMS_lower=float(rms)),(w,PA,PB)


def run(cfg,root):
    from itertools import product
    root.mkdir(exist_ok=True,parents=True)
    n=cfg['curve_nodes'];Q=quarter(np.pi/2,n);O=quarter(np.pi,n)
    angles=np.linspace(0,2*np.pi,cfg['angular_nodes'],endpoint=False)
    # At each hard cap the meridian and azimuth eigenvalues stay below one in magnitude.
    # The normalized reference tube has radius 1, hence the full initial diameter budget 10.
    best=[];allrows=[]
    for vals in product(*[cfg[k] for k in ('outer_opening','height','axial_tip','center','shoulder_radius',
                                             'nose_radius','outer_radius','tilt')]):
        p=tuple(float(a) for a in vals);c=curves(Q,O,p)
        if c is None:continue
        inn,out,a=c;X,N=inner_cloud(inn,p,angles);d=diem(X,out)
        x,y,_,_=inn;d=max(d,np.sqrt(np.max((x[:,None]-x)**2+(y[:,None]+y)**2)))
        cross=signed_cross((X,N),out)
        # The inner tip arc sweep provides a simple true material diamond with
        # each fixed outer sample; it is a lower bound for the full minimax.
        Dsi=abs(np.sqrt((p[3]+p[2]*np.sin(p[7])-out[0])**2+
                          (p[1]+p[2]*np.cos(p[7])-out[1])**2)-
                np.sqrt((p[3]+p[2]*np.sin(p[7])+out[0])**2+
                          (p[1]+p[2]*np.cos(p[7])-out[1])**2)).max()/2
        row=dict(params=p,opening=a,hard_initial_diameter=float(d),cross_four=cross,tip_fixed_chord=float(Dsi))
        allrows.append(row)
        if min(cross)>cfg['rough_cross_margin'] and d<cfg['rough_diameter'] and Dsi/d>.21:best.append(row)
    (root/'all-pose-screens.json').write_text(json.dumps(allrows))
    best.sort(key=lambda q:q['tip_fixed_chord']/q['hard_initial_diameter'],reverse=True)
    # Prevent a single shoulder/nose family from taking all retained designs.
    selected=[];used=set()
    for row in best:
        key=tuple(row['params'][i] for i in (0,1,2,3,4,7))
        if key in used:continue
        used.add(key);selected.append(row)
        if len(selected)>=cfg['keep']:break
    Q1=quarter(np.pi/2,97);O1=quarter(np.pi,97)
    ang=2*np.pi*np.arange(96)/96;ans=[]
    def save():(root/'continuation.json').write_text(json.dumps(dict(total=len(allrows),passed=len(best),final=ans),indent=2)+'\n')
    save()
    for k,row in enumerate(selected):
        p=row['params'];inn,out,a=curves(Q1,O1,p);X,N=inner_cloud(inn,p,ang)
        # Only sixteen uniform bearing marks go into the Procrustes calculation.
        rr,arrays=marks(X[:,::6],out,ang[::6],0,p)
        d=diem(X,out);x,y,_,_=inn
        d=max(d,np.sqrt(np.max((x[:,None]-x)**2+(y[:,None]+y)**2)))
        row.update(fine_hard_diameter=float(d),fine_cross=signed_cross((X,N),out),**rr)
        ans.append(row);save()
        np.savez_compressed(root/f'hard-cap-pair-{k}.npz',params=p,arclength_samples=Q1.length,
            inner_profile=np.array(inn),outer_profile=np.array(out),inner_x=X,inner_n=N,
            procrustes_w=arrays[0],pair_initial=arrays[1],pair_terminal=arrays[2],inner_angular=ang)
        print('NEW_LONG_TILTED_HARD_CAP_PAIR',json.dumps(row),flush=True)
    print('WHOLE_HARD_POSE_SCREEN',json.dumps(dict(total=len(allrows),passed=len(best),kept=len(ans))),flush=True)
if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
