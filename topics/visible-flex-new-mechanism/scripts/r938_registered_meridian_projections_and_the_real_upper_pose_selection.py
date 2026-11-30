"""Select real rigid motions with both registered meridians, then measure complete tilted trial shells."""
import numpy as np
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation
from scipy.stats import qmc
from r938_a_continuously_bent_marked_disk_and_the_complete_reference_sphere import field,poles,EXT,layout,R,MARKS
from r938_all_three_pieces_of_the_actual_bent_disk_against_each_return_label import disk_jet

def unit(x):return x/np.maximum(np.linalg.norm(x,axis=-1,keepdims=True),1.e-90)

def support_directions():
    a=np.arange(72)*2*np.pi/72
    ring=np.stack((np.cos(a),np.zeros_like(a),np.sin(a)),axis=1)
    i=np.arange(54);z=(2*i+1)/len(i)-1;p=i*np.pi*(3-np.sqrt(5.));r=np.sqrt(1-z*z)
    return np.vstack((np.eye(3),-np.eye(3),ring,np.stack((r*np.cos(p),r*np.sin(p),z),axis=1)))

def arc_tables(mesh):
    end=layout()[4]-1;s=np.unique(np.r_[EXT,mesh.s[(mesh.s>EXT)&(mesh.s<end)],end])
    ph=np.array([0.,np.pi])
    lengths=[]
    for k in [8,16]:
        u,w=np.polynomial.legendre.leggauss(k);d=np.diff(s);x=(s[:-1]+s[1:])[:,None]/2+d[:,None]*u/2
        X=field(x.ravel(),ph,0.)[:,:,1];v=np.linalg.norm(X,axis=2).reshape(len(d),k,2)
        lengths.append(np.einsum('ikp,i,k->p',v,d/2,w))
    return lengths[-1],abs(lengths[0]-lengths[-1])

def endpoints(t):
    p=np.array([0.,np.pi])
    upper=field(np.array([EXT]),p,0.)[0];lower=field(np.array([layout()[4]-1]),p,t)[0]
    return upper[:,0],unit(-upper[:,1]),lower[:,0],unit(-lower[:,1])

def turn_debit(v):
    v=np.clip(v,-1.,1.);return np.arccos(v)-np.sqrt(np.maximum(0.,1-v*v))

def arc_margins(data,Q,b,r,L,dirs):
    U,T,B,V=data;d=U@Q.T+b-B;T=T@Q.T;out=[]
    for j in range(2):
        E=np.vstack((dirs,unit(d[j]),unit(d[j]-r*(V[j]+T[j]))))
        aa=E@V[j];bb=E@T[j];length=E@d[j]+r*(turn_debit(aa)+turn_debit(bb))
        ok=r*(np.arccos(np.clip(aa,-1.,1.))+np.arccos(np.clip(bb,-1.,1.)))<=L[j]
        k=int(np.argmax(np.where(ok,length,-np.inf)));out.append((float(length[k]-L[j]),E[k]))
    return out

def disk_tables(t):
    # Include entire curved generator and both horizontal boundary branches, plus the true mark centers.
    u=np.unique(np.r_[np.linspace(-R,R,15),np.linspace(-.1,.46,9),-1.,1.])
    ys=np.sqrt(np.maximum(R*R-u*u,0.));y=(ys[:,None]*np.array([-1.,-.55,0.,.55,1.])).ravel()
    u=np.repeat(u,5);u=np.r_[u,[x[0] for x in MARKS]];y=np.r_[y,[x[1] for x in MARKS]]
    X,N=disk_jet(u,y,t);p=np.arange(16)*2*np.pi/16
    Y=field(np.array([.16,.34,EXT]),p,0.).reshape(-1,6,3);P,M=poles(0.)
    return np.vstack((Y[:,0],P[0])),np.vstack((unit(np.cross(Y[:,1],Y[:,2])),M[0])),X,N

def disk_margins(data,Q,b,r):
    U,M,B,N=data;U=U@Q.T+b;M=M@Q.T
    d=U[:,None,:]-B[None,:,:];d2=(d*d).sum(axis=2)
    dm=np.einsum('ijk,ik->ij',d,M);dn=np.einsum('ijk,jk->ij',d,N);mn=M@N.T
    def gap(target,dist2):return target-np.sqrt(max(0.,float(np.min(dist2))))
    return [gap(r,d2+r*r-2*r*abs(dm)),gap(r,d2+r*r-2*r*abs(dn)),
            gap(2*r,d2+2*r*r*(1+mn)-2*r*abs(dm+dn))]

def select_rigid(mesh,r):
    L,error=arc_tables(mesh);D=support_directions();ts=(.45,.74,1.)
    table=[(endpoints(t),disk_tables(t)) for t in ts]
    def eval_pose(v,detail=False):
        obs=[]
        for t,(end,cap) in zip(ts,table,strict=True):
            Q=Rotation.from_rotvec(t*v[:3]).as_matrix();b=t*v[3:]
            arcs=arc_margins(end,Q,b,r,L,D);disk=disk_margins(cap,Q,b,r)
            obs.append([arcs[0][0],arcs[1][0],*disk])
        a=np.asarray(obs);x=a.ravel()
        if detail:return a.tolist()
        return float(np.max(x)+.15*np.mean(np.maximum(x,0.))+.00012*(v@v))
    bounds=np.array([[-2.5,2.5],[-2.9,2.9],[-3.12,3.12],[-.75,.75],[-.98,.98],[-1.2,-.15]])
    sob=qmc.Sobol(6,scramble=True,seed=938).random_base2(9)
    seeds=list(bounds[:,0]+sob*(bounds[:,1]-bounds[:,0]))
    for a in [.72,1.,1.32,1.57,2.1]:
        for x,z in [(-.12,-.86),(.12,-.63),(.28,-.43),(-.14,-.82),(.34,-.4),(.03,-.68)]:
            for y in [0.,.48]:seeds.append(np.array([0.,a,0.,x,y,z]))
    history=[];rank=sorted([(eval_pose(v),j,v) for j,v in enumerate(seeds)],key=lambda e:e[0]);starts=[]
    for o,j,v in rank:
        if all(np.linalg.norm(v-w)>.42 for w in starts):starts.append(v)
        if len(starts)>=4:break
    candidates=[]
    for v in starts:
        res=minimize(eval_pose,v,method='Powell',bounds=bounds,options={'maxfev':295,'xtol':.002,'ftol':.001})
        w=np.asarray(res.x);cost=eval_pose(w)
        if eval_pose(v)<cost:w=v;cost=eval_pose(v)
        candidates.append((cost,w))
        history.append(dict(input=v.tolist(),pose=w.tolist(),merit=cost,evals=int(res.nfev),samples=eval_pose(w,True)))
    # Both actual terminal meridians must survive these projection tests before a seed re-enters the full shell.
    # Filter the whole inexpensive list, including the explicit two-meridian seed, before choosing by hard-disk merit.
    candidates.extend((o,v) for o,j,v in rank);out=[]
    terminal=table[-1][0]
    candidates=[(o,v) for o,v in candidates if max(x[0] for x in arc_margins(terminal,
        Rotation.from_rotvec(v[:3]).as_matrix(),v[3:],r,L,D))<=0.]
    surviving_count=len(candidates)
    for cost,v in sorted(candidates,key=lambda entry:entry[0]):
        if all(np.linalg.norm(v-w)>.15 for w in out):out.append(v)
        if len(out)==2:break
    return out,dict(registered_lengths=L.tolist(),quadrature_difference=error.tolist(),times=list(ts),radius=r,
                    seed_count=len(seeds),surviving_count=surviving_count,improvements=history,chosen=[w.tolist() for w in out])
