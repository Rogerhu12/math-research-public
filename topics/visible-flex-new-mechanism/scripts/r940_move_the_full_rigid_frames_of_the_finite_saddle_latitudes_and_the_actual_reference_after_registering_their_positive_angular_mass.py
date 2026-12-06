"""Independent finite rotations/translations of every complete registered latitude."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from scipy.spatial import cKDTree
from ribbon import forms,spin
from sew import grid,RR,PH
from arc_lats import Arc,FiniteLobe
PIVOT=np.array([0.,0.,1.20])
def rotations(a,axis,theta):
    co=np.cos(theta)[:,None];si=np.sin(theta)[:,None]
    proj=np.sum(a*axis,axis=1)[:,None]*axis
    return proj+co*(a-proj)+si*np.cross(axis,a)
def layer(y,D,c):
    v=y.copy();v[:,0]-=PIVOT
    axis=np.eye(3)
    for j in range(3):
        th,td,tdd=[d@c[:,3+j] for d in D]
        v=np.stack([rotations(v[:,k],axis[j],th) for k in range(6)],axis=1)
        s=np.cross(axis[j],v[:,0]);ss=np.cross(axis[j],s)
        v[:,3]+=2*td[:,None]*np.cross(axis[j],v[:,1])+tdd[:,None]*s+td[:,None]**2*ss
        v[:,4]+=td[:,None]*np.cross(axis[j],v[:,2]);v[:,1]+=td[:,None]*s
    v[:,0]+=PIVOT+D[0]@c[:,:3];v[:,1]+=D[1]@c[:,:3];v[:,3]+=D[2]@c[:,:3]
    return v
class Worlds:
    def __init__(self,model,m,n,off,atlas=None):
        x,u=grid(m,n,model,off);self.x=x.ravel();self.u=u.ravel();self.m=m
        self.ang=u[0];self.xs=x[:,0];self.shape=x.shape;self.atlas=atlas or Arc(model,self.xs)
        br=np.unique(np.r_[model.X, (model.X[:-1]+model.X[1:])/2]);kn=np.r_[[0.]*5,br,[br[-1]]*5]
        b=BSpline(kn,np.eye(len(kn)-6)[:,3:-3],5);self.D=[b(self.x,nu=i) for i in range(3)];self.nb=self.D[0].shape[1]
        self.hard=[];import ribbon
        hp,hn=ribbon.jj.hard(model.c,30,181)
        self.tabs=ribbon.jj.meridians(model.c,119)
        self.hard=[(spin(hp,t),spin(hn,t)) for t in PH]
        self.ensembles={}
    def setup(self,choice):
        if choice not in self.ensembles:
            self.ensembles[choice]=np.stack([self.atlas.field(self.ang,t,choice) for t in PH])
        self.baseline=self.ensembles[choice]
    def evaluate(self,layers):
        y=self.baseline
        for c in layers:y=np.stack([layer(y[t],self.D,c[t]) for t in range(5)])
        return y
    def read(self,layers,pairs=False):
        Y=self.evaluate(layers);F=[forms(y) for y in Y];G=F[0][0];ch=np.linalg.inv(np.linalg.cholesky(G))
        rows=[];rays=[]
        for i,(g,n,area,k,vk) in enumerate(F):
            val,v=np.linalg.eigh(ch@g@ch.transpose(0,2,1));v=ch.transpose(0,2,1)@v;rays.append((val,v))
            j,kc=np.unravel_index(np.argmax(abs(k)),k.shape)
            row=dict(metric=float(abs(val-1).max()),curvature=float(abs(k).max()),
                     angular_metric_error=float(abs(g[:,1,1]/G[:,1,1]-1).max()),min_area=float(area.min()),
                     curvature_location=[float(self.x[j]),float(self.u[j])])
            if pairs:
                import ribbon
                hp,hn=self.hard[i];pos=np.r_[Y[i,:,0],hp];nn=np.r_[n,hn];tree=cKDTree(pos);bs=[]
                for sign in [-1,1]:
                    dd,js=tree.query(pos+sign*RR*nn);ix=int(dd.argmin())
                    bs.append([float(dd[ix]-RR),ix,int(js[ix])])
                row['hard_and_self_signed_gaps']=bs
                orders=((1,0,1),(-1,0,1),(0,1,1),(0,-1,1),(1,-1,2),(-1,1,2))
                row['lower_static_envelopes']=[float(ribbon.jj.near_static(Y[i,:,0]+a*RR*n,self.tabs[b]).min()-h*RR) for a,b,h in orders]
            rows.append(row)
        return Y,F,rays,rows
    def direction(self,layers,trust,limit):
        Y,F,R,obs=self.read(layers);nb=self.nb;nvar=5*nb*6;rows=[];cols=[];values=[];rhs=[]
        def block(g,t):
            m=coo_matrix(g.reshape(len(g),-1))
            rows.extend((len(rhs)+m.row).tolist());cols.extend((t*nb*6+m.col).tolist());values.extend(m.data.tolist())
        def epi(n):
            rows.extend(range(len(rhs),len(rhs)+n));cols.extend([nvar]*n);values.extend([-1.]*n)
        for t in range(1,5):
            val,v=R[t];p=np.argsort(abs(val-1).ravel())[-320:];ids=np.unique(np.r_[p,np.arange(0,val.size,17)])
            id,j=np.unravel_index(ids,val.shape);a,b=v[id,:,j].T
            for sign in (-1,1):
                for f,coef in [(t,np.ones(len(a))),(0,-val[id,j])]:
                    y=Y[f,id];T=a[:,None]*y[:,1]+b[:,None]*y[:,2]
                    direction=2*a[:,None]*np.c_[T,np.cross(y[:,0]-PIVOT,T)]
                    block(sign*coef[:,None,None]*self.D[1][id,:,None]*direction[:,None,:],f)
                epi(len(a));rhs.extend((-sign*(val[id,j]-1.)).tolist())
        for t,(g,n,ar,k,rays) in enumerate(F):
            active=np.flatnonzero(abs(k.ravel())>1.85)
            if not len(active):continue
            severe=active[np.argsort(abs(k).ravel()[active])[-260:]]
            active=np.unique(np.r_[severe,active[::max(1,len(active)//420)]])
            id,j=np.unravel_index(active,k.shape);a,b=rays[id,:,j].T;kk=k[id,j];y=Y[t,id];N=n[id]
            T=a[:,None]*y[:,1]+b[:,None]*y[:,2]
            Q=a[:,None]**2*y[:,3]+2*(a*b)[:,None]*y[:,4]+b[:,None]**2*y[:,5]
            conn=np.linalg.solve(g[id],(y[:,1:3]@Q[:,:,None]))[:,0,0]
            w=-conn[:,None]*N-2*(kk*a)[:,None]*T;r=y[:,0]-PIVOT
            W=np.c_[w,np.cross(r,w)+2*a[:,None]*np.cross(T,N)]
            W2=a[:,None]**2*np.c_[N,np.cross(r,N)]
            J=self.D[1][id,:,None]*W[:,None,:]+self.D[2][id,:,None]*W2[:,None,:]
            for sign in [-1.,1.]:
                block(sign*J,t);rhs.extend((limit-sign*kk).tolist())
        A=coo_matrix((values,(rows,cols)),shape=(len(rhs),nvar+1)).tocsr()
        # Each control is a genuine finite translation or a rotation angle.
        c=np.zeros(nvar+1);c[-1]=1.
        opt=linprog(c,A_ub=A,b_ub=np.array(rhs),bounds=[(-trust,trust)]*nvar+[(0.,None)],method='highs',
                    options={'time_limit':70,'dual_feasibility_tolerance':1.e-8,'primal_feasibility_tolerance':1.e-8})
        if not opt.success:return None,dict(status=int(opt.status),message=opt.message,rows=len(rhs))
        return opt.x[:-1].reshape(5,nb,6),dict(pred=float(opt.x[-1]),rows=len(rhs))
def main(cfg,out):
    out.mkdir(parents=True,exist_ok=True);model=FiniteLobe(json.loads(cfg.read_text()))
    work=Worlds(model,1,33,.219)
    profiles=[]
    for choice in (0.,.45,.85):
        work.setup(choice);obs=work.read([])[-1];profiles.append((choice,max(a['metric'] for a in obs)))
    choice=min(profiles,key=lambda a:a[1])[0];work.setup(choice);work.ensembles={choice:work.baseline}
    held=Worlds(model,2,49,.571);held.setup(choice);fine=Worlds(model,3,83,.317);fine.setup(choice)
    maps=[work,held,fine];layers=[]
    def save(name):
        obj={}
        for tag,m in zip(['work','held','independent'],maps):
            Y,_,_,obs=m.read(layers,True);obj[tag]=obs
            np.savez_compressed(out/(name+'-'+tag+'.npz'),s=m.xs,u=m.ang,actual_six=Y,
                                phases=PH,layers=np.array(layers),phase_clock=choice)
            print('ARC_LATITUDE_FRAMES',name,tag,json.dumps([[v['metric'],v['angular_metric_error'],v['curvature'],min(r[0] for r in v['hard_and_self_signed_gaps'])] for v in obs]),flush=True)
        return obj
    first=save('first-positive-circle-clocks');history=[]
    def summary(rows):
        return max(d['metric'] for a in rows for d in a),max(d['curvature'] for a in rows for d in a)
    for it in range(4):
        prev=summary([m.read(layers)[-1] for m in [work,held]])
        lim=max(1/RR,prev[1])+1.e-8
        direction,stat=work.direction(layers,.035/(1+.15*it),lim);best=None
        if direction is not None:
            for f in (1.,.5,.25,.125,.0625,.015625,.00390625):
                candidate=[*layers,f*direction]
                g,k=summary([m.read(candidate)[-1] for m in [work,held]])
                if g<prev[0]-1.e-6 and k<=lim+2.e-8 and (best is None or g<best[0]):best=g,f,k
        if best is None:history.append(dict(rejected=True,**stat));break
        g,f,k=best;layers.append(f*direction);history.append(dict(factor=f,metric=g,curvature=k,**stat))
        print('GENUINE_SIX_POSE_STEP',history[-1],flush=True)
    final=save('true-rigid-latitude-motion') if layers else first
    (out/'whole-latitude-frames.json').write_text(json.dumps(dict(first=first,final=final,history=history,profiles=profiles,
        density_min=[m.atlas.min_density for m in maps],choice=choice,
        scope='Five sampled physical closed maps. Distinct true rigid motion of each latitude and a common material circle coordinate. Finite spatial and time tests.'),allow_nan=False))
if __name__=='__main__':main(*[Path(x) for x in sys.argv[1:]])
