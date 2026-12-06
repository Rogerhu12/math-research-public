"""An actual C2 upper transition with a variable reference and independent spatial corrections at five phases."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse import coo_matrix, eye, vstack
from scipy.sparse.linalg import lsmr
from scipy.spatial import cKDTree

import r940_build_the_complete_inward_core_as_a_true_graph_and_round_its_actual_saddle_rim_before_fitting_the_whole_ball_conditions as jj
from r940_integrate_one_c2_material_face_from_each_of_four_actual_saddle_fields_and_bound_its_full_metric_and_normal_tube import Face
from r940_develop_four_smooth_characteristic_crescents_on_the_actual_widened_lid_saddle_and_export_their_nonanalytic_material_rim import polar

R=.4999
RR=.4997
L=.48
HEIGHT=2.15
PHASES=np.linspace(0,np.pi/2,5)
MODE=4
DEG=5
BREAKS=np.array([0.,.12,.27,.49,.72,1.])*L
KNOTS=np.r_[[0.]*DEG,BREAKS,[L]*DEG]
BS=BSpline(KNOTS,np.eye(len(KNOTS)-DEG-1)[:,3:],DEG)

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def cross(x,y):
    return [x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]]

def unit(v):
    a=jj.sqrt(dot(v,v))
    return [z/a for z in v]

def data(q,u):
    c,s=jj.cos(u),jj.sin(u);c2,s2=jj.cos(2*u),jj.sin(2*u);c3,s3=jj.cos(3*u),jj.sin(3*u)
    zero=jj.J.const(np.zeros_like(u.a[0]));den=1+q*q
    g=[q*c-q**3/3*c3,q*s+q**3/3*s3,HEIGHT+q*q*c2]
    normal=[(-2*q/den)*c,(2*q/den)*s,zero+(1-q*q)/den]
    er=[(c-q*q*c3)/den,(s+q*q*s3)/den,(2*q/den)*c2]
    gu=[-q*s+q**3*s3,q*c+q**3*c3,-2*q*q*s2]
    nu=[(2*q/den)*s,(2*q/den)*c,zero]
    center=[x-R*n for x,n in zip(g,normal)]
    tangent=unit([x-R*n for x,n in zip(gu,nu)])
    along=cross(tangent,normal)
    alpha=(R*dot(along,er))**-1
    beta=-R*alpha*dot(along,gu)/dot(gu,gu)
    return center,normal,along,alpha,beta

def radial(w):
    p=np.asarray(w).copy()
    for _ in range(7):p-=(p+p**3/3-w)/(1+p*p)
    return p

def spin(a,t):
    z=a.copy();c,s=np.cos(t),np.sin(t)
    z[...,0]=c*a[...,0]+s*a[...,1];z[...,1]=-s*a[...,0]+c*a[...,1]
    return z

def jets(s,u,t,face):
    """s is physical geodesic radius minus the named retained section's radius."""
    s,u=np.broadcast_arrays(s,u);s,u=s.ravel(),u.ravel();q=face.q+.75*face.w
    w=q+q**3/3;p=radial(w+s);b=u+t
    natural=polar(p,b,HEIGHT)
    sj=jj.J.var(s,1);uj=jj.J.var(b,2);_,_,_,alpha,beta=data(q,uj)
    C,N,T,_,_=data(q,uj+sj*beta);ang=sj*alpha
    fan=jj.true_derivatives([a+R*(jj.cos(ang)*n+jj.sin(ang)*v) for a,n,v in zip(C,N,T)])[:6].transpose(1,0,2)
    # A genuine open extension of the nonanalytic incoming Face. The stopped
    # argument stays inside its saved material disk. Only its actual two-jet is used.
    stop=face.q+face.w;span=stop+stop**3/3-w
    m=np.tanh(s/span);x=w+span*m;first=1-m*m;second=-2*m*first/span
    pp=radial(x);D=face.jets(pp,b)-polar(pp,b,face.H)
    A=D.copy();A[:,1]=first[:,None]*D[:,1];A[:,3]=first[:,None]**2*D[:,3]+second[:,None]*D[:,1]
    A[:,4]=first[:,None]*D[:,4]
    # Retain the original hard disk through q, with this same C2 jet at its rim.
    W=jj.smooth(sj/(.60*L));j=natural.copy();d=fan-natural
    y=W.a[0,None].T;yp=W.a[1,None].T;ypp=(2*W.a[3,None]).T
    j+=y[:,None]*d
    j[:,1]+=yp*d[:,0];j[:,3]+=ypp*d[:,0]+2*yp*d[:,1];j[:,4]+=yp*d[:,2]
    j+=A
    return spin(j,t)

def basis(s,u):
    x,u=np.broadcast_arrays(s,u);x,u=x.ravel(),u.ravel()
    m=np.arange(1,MODE+1);theta=u[:,None]*m
    v=[np.c_[np.ones(len(x)),np.cos(theta),np.sin(theta)],
       np.c_[np.zeros(len(x)),-m*np.sin(theta),m*np.cos(theta)],
       np.c_[np.zeros(len(x)),-m*m*np.cos(theta),-m*m*np.sin(theta)]]
    bs=[BS(x,nu=d) for d in range(3)]
    return np.stack([(bs[i][:,:,None]*v[j][:,None,:]).reshape(len(x),-1)
                      for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]])

def forms(y):
    d=y[:,1:3];G=d@d.swapaxes(1,2)
    N=np.cross(d[:,0],d[:,1]);area=np.linalg.norm(N,axis=1);N/=area[:,None]
    A=np.einsum('ni,nji->nj',N,y[:,3:]);h=A[:,[0,1,1,2]].reshape(-1,2,2)
    b=np.linalg.inv(np.linalg.cholesky(G))
    k,v=np.linalg.eigh(b@h@b.swapaxes(1,2))
    return G,N,area,k,b.swapaxes(1,2)@v

def sample(xfrac,n,offset):
    pts=np.unique(np.r_[BREAKS,.60*L,L*np.array([.0001,.0005,.002,.008,.02,.055])])
    g=np.polynomial.legendre.leggauss(xfrac)[0]
    ss=np.unique(np.r_[0.,L,(pts[:-1,None]+np.diff(pts)[:,None]*(g+1)/2).ravel()])
    return np.meshgrid(ss,2*np.pi*(np.arange(n)+offset)/n,indexing='ij')

class All:
    def __init__(self,s,u,face):
        self.s,self.u=s.ravel(),u.ravel();self.B=basis(s,u)
        self.y=np.array([jets(s,u,t,face) for t in PHASES]);self.shape=s.shape
        self.target=self.y[:,:,[0]].copy()
        self.hard=[]
        rad,ang=np.meshgrid(np.linspace(.03,face.q+.70*face.w,20),np.linspace(0,2*np.pi,95,endpoint=False),indexing='ij')
        for t in PHASES:
            f=spin(face.jets(rad,ang+t),t).reshape(-1,6,3);f[:,0,2]+=HEIGHT-face.H
            N=np.cross(f[:,1],f[:,2]);N/=np.linalg.norm(N,axis=1)[:,None];self.hard.append((f[:,0],N))
    def evaluate(self,c):
        return self.y+np.einsum('ink,tkj->tnij',self.B,c)
    def read(self,c,save_pairs=False):
        yy=self.evaluate(c);gs=[forms(y) for y in yy];g0=gs[0][0];inv=np.linalg.inv(np.linalg.cholesky(g0))
        ans=[];ev=[]
        for i,(g,n,area,k,curves) in enumerate(gs):
            val,v=np.linalg.eigh(inv@g@inv.swapaxes(1,2));v=inv.swapaxes(1,2)@v;ev.append((val,v))
            entry=dict(metric=float(abs(val-1).max()),curvature=float(abs(k).max()),min_jac=float(area.min()),
                       max_move=float(np.linalg.norm(yy[i,:,0]-self.y[i,:,0],axis=1).max()))
            if save_pairs:
                pos=np.vstack([yy[i,:,0],self.hard[i][0]]);no=np.vstack([n,self.hard[i][1]])
                tree=cKDTree(pos)
                entry['max_signed_ball_penetration']=float(max(1-tree.query(pos+sig*RR*no)[0].min()/RR for sig in [-1,1]))
            ans.append(entry)
        return yy,gs,ev,ans
    def linear(self,c):
        yy,gs,ev,obs=self.read(c);nb=self.B.shape[-1]*3;nt=len(yy)
        rows=[];cols=[];entries=[];rhs=[];offset=0
        def block(target,J,phase,factor=1.):
            nonlocal offset
            b=coo_matrix(J.reshape(len(J),nb)*factor)
            rows.extend(b.row+offset);cols.extend(b.col+phase*nb);entries.extend(b.data)
        def advance(v):
            nonlocal offset
            rhs.extend(v);offset+=len(v)
        for t in range(1,nt):
            lam,v=ev[t];ids=np.argsort(abs(lam-1).ravel())[-220:]
            # Also carry regularly spaced observations, independent of the active set.
            ids=np.unique(np.r_[ids,np.arange(0,lam.size,11)])
            ind,k=np.unravel_index(ids,lam.shape);direction=v[ind,:,k]
            P=self.B[1,ind]*direction[:,0,None]+self.B[2,ind]*direction[:,1,None]
            for j,factor in [(t,1),(0,-1)]:
                tng=yy[j,ind,1]*direction[:,0,None]+yy[j,ind,2]*direction[:,1,None]
                grad=2*P[:,:,None]*tng[:,None,:]
                if j==0:grad*=lam[ind,k,None,None]
                block(0,grad,j,factor)
            advance(1-lam[ind,k])
        for t,(G,N,area,k,rays) in enumerate(gs):
            ids=np.flatnonzero(abs(k).ravel()>1.90)
            if len(ids)>180:ids=ids[np.argsort(abs(k).ravel()[ids])[-180:]]
            if len(ids):
                i,j=np.unravel_index(ids,k.shape);a,b=rays[i,:,j].T
                T=yy[t,i,1:3];V=T[:,0]*a[:,None]+T[:,1]*b[:,None]
                U=yy[t,i,3]*a[:,None]**2+2*yy[t,i,4]*(a*b)[:,None]+yy[t,i,5]*b[:,None]**2
                coeff=np.linalg.solve(G[i],np.einsum('nki,ni->nk',T,U)[:,:,None])[:,:,0]
                bb=self.B
                h=bb[3,i]*a[:,None]**2+2*bb[4,i]*(a*b)[:,None]+bb[5,i]*b[:,None]**2
                h-=bb[1,i]*coeff[:,0,None]+bb[2,i]*coeff[:,1,None]
                d=bb[1,i]*a[:,None]+bb[2,i]*b[:,None]
                grad=h[:,:,None]*N[i,None,:]-2*k[i,j,None,None]*d[:,:,None]*V[:,None,:]
                block(0,grad,t,.11)
                advance(-.11*np.sign(k[i,j])*(abs(k[i,j])-1.90))
        return coo_matrix((entries,(rows,cols)),shape=(offset,nt*nb)).tocsr(),np.array(rhs),obs

def score(obs):
    return max(v['metric'] for v in obs)+.17*max(0,max(v['curvature'] for v in obs)-1.97)+.35*max(v['max_move'] for v in obs)

def main(facefile,out):
    out.mkdir(parents=True,exist_ok=True);face=Face(facefile)
    w=All(*sample(2,37,.193),face);h=All(*sample(3,61,.547),face);fine=All(*sample(4,97,.317),face)
    c=np.zeros((len(PHASES),w.B.shape[-1],3))
    def save(label):
        stats={}
        for name,obj in [('work',w),('held',h),('independent',fine)]:
            Y,_,_,stats[name]=obj.read(c,True)
            np.savez_compressed(out/(label+'-'+name+'.npz'),s=obj.s,u=obj.u,phases=PHASES,jets=Y,coeff=c,base=obj.y)
        return stats
    checks=[]
    for phase in PHASES:
        u=np.arange(80)*np.pi/40
        p=face.q+.75*face.w
        trace=spin(face.jets(p,u+phase),phase);trace[:,0,2]+=HEIGHT-face.H
        error=float(np.max(abs(jets(np.zeros_like(u),u,phase,face)-trace)))
        if error>1e-8:raise ArithmeticError(('full moving Face two-jet',error))
        eps=2e-5;ss=np.array([.013,.073,.176,.384]);uu=np.array([.16,1.23,2.31,5.58])
        y=jets(ss,uu,phase,face)
        yp=jets(ss+eps,uu,phase,face);ym=jets(ss-eps,uu,phase,face)
        ap=jets(ss,uu+eps,phase,face);am=jets(ss,uu-eps,phase,face)
        diff=np.stack([(yp[:,0]-ym[:,0])/(2*eps),(ap[:,0]-am[:,0])/(2*eps),
                   (yp[:,1]-ym[:,1])/(2*eps),(yp[:,2]-ym[:,2])/(2*eps),(ap[:,2]-am[:,2])/(2*eps)],axis=1)
        jet_error=float(np.max(abs(diff-y[:,1:])/(1+abs(y[:,1:]))))
        if jet_error>5e-5:raise ArithmeticError(('off-grid actual ribbon derivatives',jet_error))
        checks.append([error,jet_error])
    hist=[];original=save('initial-shared-ribbon-input');print('ACTUAL_SEED',json.dumps(original['independent']),flush=True)
    for i in range(5):
        A,b,obs=w.linear(c)
        dx=lsmr(vstack((A,1.5*eye(A.shape[1]))),np.r_[b,np.zeros(A.shape[1])],
                 atol=1e-7,btol=1e-7,maxiter=340)[0].reshape(c.shape)
        mx=np.max(abs(dx));dx*=min(1.,.04/max(mx,1.e-14))
        current=max(score(obs),score(h.read(c)[-1]));best=None
        for amp in [1.,.5,.25,.125,.0625]:
            x=c+amp*dx
            try:v=[w.read(x)[-1],h.read(x)[-1]]
            except np.linalg.LinAlgError:continue
            v0=max(map(score,v))
            if v0<current-2e-7 and (best is None or v0<best[0]):best=(v0,amp)
        if best is None:
            hist.append(dict(rejected=True));break
        cost,amp=best;c+=amp*dx;hist.append(dict(amp=amp,cost=cost));np.savez_compressed(out/'latest-ribbon-controls.npz',coeff=c,phases=PHASES)
        print('ACCEPTED_ACTUAL_FIRST_AND_SECOND_FORM_STEP',i,amp,cost,flush=True)
    final=save('jointly-changed-upper-ribbon')
    result=dict(phases=PHASES.tolist(),width=L,checks=checks,history=hist,initial=original,final=final,
                source_face=facefile.name,retained_radius=face.q+.75*face.w,
                scope='A complete finite-width annular upper collar from one actual C2 Face at five times. All shapes, including the metric reference, may vary. The lower free bands and a common full sphere are open.')
    (out/'true-shared-ribbon.json').write_text(json.dumps(result,allow_nan=False))
    print('PHYSICAL_FIVE_FRAME_RESULTS',json.dumps(final['independent']),flush=True)

if __name__=='__main__':
    main(next(Path(sys.argv[1]).rglob('c2-saddle-64-0.006.npz')),Path(sys.argv[2]))
