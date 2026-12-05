"""Actual spherical-metric screw caps against both changed waist curves; angular-domain and curvature bounds before any pose update."""
import argparse
import json
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from flint import arb,ctx

import r939_release_the_two_terminal_spherical_material_disks_by_independent_nonround_spindle_bendings_off_axis_subdisks_and_world_poses as cap
import r939_change_the_actual_terminal_waist_by_positive_curvature_radius_fields_of_equal_perimeter_and_price_its_registered_positions_on_the_contracted_spindles as curves
from r939_extend_equal_perimeter_waist_curves_to_a_complete_closed_spindle_by_their_actual_material_arcs_and_a_height_dependent_planar_deformation import Curve

S=1.10;CUT=.832;BEND=1.68;R=.29628;SIG=cap.SIG
nodes,weights=leggauss(16);xx=(nodes+1)/2;ww=weights/2


def Qmaterial(x,v):
    a=np.sqrt(1-x*x-v*v);M=np.array([[0,-x,0],[x,0,v],[0,-v,0]])
    return np.eye(3)+M+M@M/(1+a)


def state(q):
    u,v=q[8:10];A=Qmaterial(u,v)
    eta=CUT+abs(np.arcsin(v));d=np.cos(eta)**2
    K=S*BEND-1/(S*BEND);a=1+K*K*d*(1-d);b=2+K*K*d
    gap=np.sqrt(b*b-4*a);H=(b+q[6]*gap)/(2*a)
    pitch2=(K*K*H*d*(1-H*(1-d))-(1-H)**2)/(H*(K*K+4))
    if not(eta<np.pi/2 and pitch2>0):raise ArithmeticError('Invalid complete screw cap')
    return np.sqrt(H),q[7]*np.sqrt(pitch2),A


def values(eta,S,h,l):
    sn=np.sin(eta);cs=np.cos(eta);root=np.sqrt(cs*cs-l*l)
    r=S*h*root;r1=-S*h*sn*cs/root;j=np.sqrt(S*S-r1*r1)
    z1=root*j/cs;b1=-S*l*h*z1/r**2
    return r,r1,j,z1,b1


def disk(P,q,order=None):
    h,l,Qm=state(q);O=np.asarray(cap.rotations(q[4],q[3],q[5]))
    a=np.vstack((P,[0,0,1]))@Qm.T
    eta=-np.arcsin(a[:,1]);v=np.arctan2(a[:,0],a[:,2]);r,r1,j,_,_=values(eta,S,h,l)
    nodes,w=(xx,ww) if order is None else order
    _,_,_,zp,bp=values(eta[:,None]*nodes,S,h,l)
    z=eta*(zp@w)+S*l*v;az=v/h+eta*(bp@w)
    sn=np.sin(az);cs=np.cos(az);A=S*np.cos(eta)
    X=np.c_[z,r*sn,r*cs-S*h*np.sqrt(1-l*l)]
    N=np.c_[-r*r1/(h*S*A),(j/S)*sn+l*r1/A*cs,(j/S)*cs-l*r1/A*sn]
    return (X[:-1]-X[-1])@O.T+q[:3],N[:-1]@O.T


def source_bounds(L,H,marks,U):
    I=curves.I;hard=I(L,H);half=len(L)//2
    rows=np.r_[np.arange(48),half+np.arange(48)]
    req=hard[rows];sh=hard[marks]
    limits=curves.old.waist.distance(req,sh,3).h
    # Initial body already has certified reach >= 2979/10000.
    connect=np.full(limits.shape,np.inf);r=arb(2979)/10000
    for i,j in zip(*np.nonzero(limits<.55)):
        t=arb(float(limits[i,j]));connect[i,j]=np.nextafter(float((2*r*(t/(2*r)).asin()).upper()),np.inf)
    f=np.nextafter(np.min(connect[:,:,None]+U[None,:,:],axis=1),np.inf)
    new=np.nextafter(np.min(connect[:,:,None]+f.T[None,:,:],axis=1),np.inf)
    cp=np.r_[48+np.arange(48),144+np.arange(48)];shid=np.r_[np.arange(48),96+np.arange(48)]
    return f[:,cp],U[np.ix_(cp,cp)],new, np.block([[new,f[:,shid]],[f[:,shid].T,U[np.ix_(shid,shid)]]])


class Objective:
    def __init__(self,c,x48,n48,target,hard,paths,opp,dense=False):
        self.x=x48;self.n=n48;self.target=target;self.hard=hard;self.port=cap.sphere(np.full(48,.83),np.arange(48)*np.pi/24)
        phi=(np.arange(88 if dense else 40)+(.351 if dense else 0))*2*np.pi/(88 if dense else 40)
        rad,angle=np.meshgrid(np.linspace(.0001,CUT,8 if dense else 5),phi)
        self.samples=np.vstack((self.port,cap.sphere(rad.ravel(),angle.ravel()),[0,0,1]))
        self.limit=(paths**2)*(1000001/999999);self.opp=opp[0:48,48:]**2*(1000001/999999);self.selfrim=np.minimum(opp[:48,:48],opp[48:,48:])**2*(1000001/999999);np.fill_diagonal(self.selfrim,np.inf)
        self.gate=np.r_[np.full(3,-.9),-1.1,-1.1,-3.16,-.95,-.98,-.78,-.34]
        self.gate[:3]=[-.95,-.95,.40]
        self.upper=np.r_[[.95,.95,1.8],1.1,1.1,3.16,.95,.98,.78,.34]
        self.quad=None
        if dense:
            n,w=leggauss(25);self.quad=((n+1)/2,w/2)
        self.tree=cKDTree(self.x)

    def screen(self,q,ids=None):
        X,N=disk(self.samples,q,self.quad)
        rim=X[:48];bot=rim*SIG;full=np.r_[rim,bot]
        if ids is None:
            ans=[]
            def worst(A,count):
                ix=np.argsort(A,axis=None)[:count]
                ans.append((float(A.ravel()[ix[0]]),ix))
            worst(self.limit-np.sum((self.x[:96,None]-full[None,:])**2,axis=2),14)
            worst(self.opp-np.sum((rim[:,None]-bot[None,:])**2,axis=2),8)
            worst(self.selfrim-np.sum((rim[:,None]-rim[None,:])**2,axis=2),8)
            for sign in (-1,1):
                target=cKDTree(X)
                dc,jc=target.query(self.x+sign*R*self.n)
                ia=np.argsort(dc)[:8];ans.append((float(dc[ia[0]]**2-R**2),np.c_[ia,jc[ia]]))
                ds,js=self.tree.query(X+sign*R*N)
                ib=np.argsort(ds)[:8];ans.append((float(ds[ib[0]]**2-R**2),np.c_[ib,js[ib]]))
                opp=cKDTree(X*SIG);de,je=opp.query(X+sign*R*N)
                ie=np.argsort(de)[:8];ans.append((float(de[ie[0]]**2-R**2),np.c_[ie,je[ie]]))
            worst(X[:,2]-.017,3)
            return ans
        out=[];i,j=np.unravel_index(ids[0],self.limit.shape)
        out.extend(self.limit[i,j]-np.sum((self.x[i]-full[j])**2,axis=1))
        i,j=np.unravel_index(ids[1],self.opp.shape);out.extend(self.opp[i,j]-np.sum((rim[i]-bot[j])**2,axis=1))
        i,j=np.unravel_index(ids[2],self.selfrim.shape);out.extend(self.selfrim[i,j]-np.sum((rim[i]-rim[j])**2,axis=1))
        for count,sg in enumerate((-1,1)):
            for m in range(3):
                i,j=ids[3+3*count+m].T
                if m==0:d=self.x[i]+sg*R*self.n[i]-X[j]
                elif m==1:d=X[i]+sg*R*N[i]-self.x[j]
                else:d=X[i]+sg*R*N[i]-X[j]*SIG
                out.extend(np.sum(d*d,axis=1)-R*R)
        out.extend(X[ids[-1],2]-.017)
        return np.asarray(out)


def optimize(model,held,seed):
    scale=np.array([.095,.095,.085,.12,.12,.21,.16,.22,.21,.11]);I=np.eye(len(seed))
    q=seed.copy();history=[];trust=1.;calls=0
    for step in range(60):
        a=model.screen(q);b=held.screen(q)
        current=min(v for v,k in a+b)
        if current>.00012:break
        ix=[k for v,k in a];jx=[k for v,k in b]
        f=lambda t:np.r_[model.screen(t,ix),held.screen(t,jx)]
        z=f(q);eps=1.e-5
        J=np.stack([(f(q+e*eps)-f(q-e*eps))/(2*eps) for e in I],axis=1)
        sz=trust*scale;ab=np.c_[-J*sz,np.ones(len(z))]
        bounds=list(zip(np.maximum(-1.,(model.gate-q)/sz),np.minimum(1.,(model.upper-q)/sz)))+[(None,.0003)]
        sol=linprog(np.r_[np.zeros(len(q)),-1.],A_ub=ab,b_ub=z,bounds=bounds,method='highs')
        if not sol.success:raise ArithmeticError(sol.message)
        dq=sol.x[:-1]*sz;winner=None
        for f0 in (1.,.65,.40,.23,.12,.06,.025):
            p=q+f0*dq
            aa=model.screen(p);bb=held.screen(p);calls+=1
            real=min(y for y,k in aa+bb)
            if real>current+1.e-9 and (winner is None or real>winner[0]):winner=real,f0,p
        if winner is None:
            trust*=.5
            if trust<.012:break
        else:
            real,f0,q=winner;trust=min(1.,trust*(1.12 if f0>.6 else .90))
        history.append(dict(step=step,former=current,accepted=None if winner is None else winner[0],trust=trust))
    aa=model.screen(q);bb=held.screen(q);h,l,Qm=state(q)
    return dict(q=q.tolist(),h=float(h),pitch=float(l*S),work=[v for v,k in aa],held=[v for v,k in bb],calls=calls,trace=history)

def solve(a,c):
    tic=time.perf_counter();ctx.prec=160
    raw=curves.v.yaw.receiver.op.prior.before.read(a.input/'native',c['native']['samples'])
    wide=curves.v.yaw.receiver.old.ports.world.Wide(raw,2)
    doc=json.loads((a.input/'waist_partial'/'summary.json').read_bytes())
    with np.load(a.input/'waist_partial'/'new-waist-certified-fields.npz') as ar:clouds={k:ar[k] for k in ar.files}
    with np.load(a.input/'graph_return'/c['graph_return']['vertices']['name']) as ar:L,H,marks=[ar[k] for k in ('lo','hi','marks')]
    with np.load(a.input/'graph_return'/c['graph_return']['paths']['name']) as ar:U=ar['upper']/int(ar['scale'])
    lim,cd,nn,mix=source_bounds(L,H,marks,U)
    indices=np.r_[np.arange(48),144+np.arange(48),96+np.arange(48),240+np.arange(48)]
    Unew=np.zeros((288,288),dtype=np.int64);Unew[np.ix_(indices,indices)]=np.ceil(mix*curves.SCALE).astype(np.int64)
    v=curves.v;I=curves.I;free=curves.free
    free.R=v.f.wrap(Q(29627,100000))
    oldpoints=free.data(wide,0)[0];native,_=v.hard_native(wide,0,48,Q(0))
    sj=np.arange(48)*2*np.pi/48
    cap0=v.cap_sites(48,Q(0),arb(S),.69,1.44,.83,0.)[0].mid()
    source=np.r_[oldpoints[:48].mid(),oldpoints[144:192].mid(),cap0,cap0*SIG]
    out=dict(status='screening the new clean waist',reference='exactly shared clean spindle',prices=[],poses=[])
    def flush():
        out['seconds']=time.perf_counter()-tic;(a.out/'summary.json').write_text(json.dumps(out,allow_nan=False)+'\n')
    records=[];old=native.mid()
    for row in doc['retained']:
        f=Q(row['phase']);key=f'{row["template"]}_{f.numerator}_{f.denominator}';fine=I(clouds['lo_'+key],clouds['hi_'+key])
        X=fine[::4];B=free.cat(X,X,X,X*I(SIG),X*I(SIG),X*I(SIG));N=B*0
        ok=[]
        for pair in c['new_waists']['pairs']:
            ok.append(free.witness((oldpoints,B,N),Unew,pair,0,False,[0,3],Q(1,1000000)))
        witness=max(ok,key=lambda x:x['excess_lower'])
        price=dict(template=row['template'],phase=str(f),waist_mark=row['marked_lower'],free_pair=witness)
        records.append((row,fine,witness['excess_lower']))
        out['prices'].append(price)
    flush()
    records=[x for x in records if x[2]<=0];records.sort(key=lambda k:k[0]['marked_lower'],reverse=True)
    chosen=[]
    for row,xx,gap in records:
        if len(chosen)==3:break
        if all(row['template']!=r[0]['template'] for r in chosen):chosen.append((row,xx))
    for row,fine in chosen:
        f=Q(row['phase']);X=fine[::4].mid();wt=np.asarray(row['weights'])/2**28
        m=Curve(wide,wt,f,19)
        phi=np.linspace(0,2*np.pi,241)[:-1]
        p,rate,xy=curves.polar(phi,m.P,m.c,m.s);orient=np.array([1.,m.sign])
        hh=np.c_[xy*orient,np.full(len(phi),float(X[0,2]))];no=np.c_[np.cos(phi),m.sign*np.sin(phi),np.zeros(len(phi))]
        # The cap rolls against both real waist circles and the full measured seam mesh.
        xp=np.r_[X,X*SIG,hh,hh*SIG];nn0=np.c_[np.cos(phi),m.sign*np.sin(phi),np.zeros(len(phi))]
        # Use actual arclength normals at the 48 material anchors.
        ar0=m.arc[np.arange(0,m.n,20)]
        _,ee,*_=m.field(ar0,np.ones(len(ar0)));nm=np.c_[ee[:,1],-m.sign*ee[:,0],np.zeros(len(ee))]
        ns=np.r_[nm,nm*SIG,nn0,nn0*SIG]
        M=Objective(c,xp,ns,None,None,lim,cd);D=Objective(c,xp,ns,None,None,lim,cd,True)
        oc=old[:,:2]-np.mean(old[:,:2],axis=0);yc=X[:,:2]-np.mean(X[:,:2],axis=0);C=oc.T@yc
        angle=np.arctan2(C[0,1]-C[1,0],np.trace(C))
        start=[];rng=np.random.default_rng(19+row['template'])
        for k in range(80):
            z=rng.uniform(-1.,1.,10)
            z=z*np.array([.32,.32,.31,.5,.5,.7,.73,.60,.55,.22])+np.array([0,0,1.00,0,0,angle,0,0,0,0])
            z[5]=np.arctan2(np.sin(z[5]),np.cos(z[5]));val=min(vv for vv,ix in M.screen(z));start.append((val,z))
        start.sort(reverse=True,key=lambda k:k[0]);best=[]
        for val,z in start:
            if all(np.linalg.norm(z-x)>1. for x in best):best.append(z)
            if len(best)==2:break
        rec=dict(template=row['template'],phase=str(f),waist_mark=row['marked_lower'],fits=[]);out['poses'].append(rec)
        for z in best:
            fit=optimize(M,D,z)
            Z,N=disk(M.port,np.array(fit['q']),D.quad)
            src=np.r_[old,old*SIG,cap0,cap0*SIG];target=np.r_[X,X*SIG,Z,Z*SIG]
            val,w=curves.old.rms_proposal(src,target,700)
            fit['sampled_full_mark']=float(np.sqrt(max(0.,val)));rec['fits'].append(fit);flush()
    out['status']='complete';flush()

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for key in ('input','out','config'):p.add_argument('--'+key,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);solve(a,json.loads(a.config.read_bytes()))
