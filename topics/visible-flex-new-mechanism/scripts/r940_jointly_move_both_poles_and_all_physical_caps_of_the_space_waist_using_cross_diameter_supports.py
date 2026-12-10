"""Both signed lifts of one spatial waist with whole-body support costs."""
from pathlib import Path
import numpy as np
from scipy import sparse as sp
from scipy.spatial.distance import cdist
import json,sys,hashlib
from r940_lift_the_two_positive_winding_mouth_and_its_reverse_side_to_separate_signed_physical_disks_with_a_common_first_ring import Grid,Rim,solve,hits,check,log,norm

def directions():
    a,b=np.meshgrid(np.linspace(0,np.pi/2,16),np.linspace(-np.pi/2,np.pi/2,25))
    a=a.ravel();b=b.ravel()
    D=np.array([np.cos(a)*np.cos(b),np.sin(a)*np.cos(b),np.sin(b)]).T
    D=np.unique(D.round(12),axis=0)
    return D/norm(D)[:,None]

class Supports:
    def __init__(self,rim,cfg,y,ix):
        self.obj=Grid(rim,cfg,y,ix,False)
        self.rim=rim
        self.n=self.obj.n
    def trace(self,x,D,jac):
        obj=self.obj
        X=obj.jets(x)[0][0]
        X=np.vstack([X,[[0.,0.,x[0]]],self.rim.X[::16]])
        local=D.copy();local[:,2]*=self.rim.cfg["side"]
        Y=X.copy();Y[:,:2]=abs(Y[:,:2])
        score=Y@local.T
        i=score.argmax(axis=0)
        h=score[i,np.arange(len(i))]
        if not jac:return h,None
        local[:,:2]*=np.sign(X[i,:2])
        a=np.where(i<self.n,i,0)
        mask=(i<self.n)[:,None]
        P=np.einsum("ij,ijt->it",local*mask,obj.P[0,a])
        P[i==self.n,0]+=local[i==self.n,2]
        parts=[sp.csr_matrix(P),sp.csr_matrix((len(i),obj.nu-3))]
        for j in range(3):
            parts.append(obj.ops[j][0][a].multiply(mask*local[:,j,None]))
        return h,sp.hstack(parts,format='csr')

class Joint:
    def __init__(self,rims,cfg):
        self.cfg=cfg
        n=cfg['nodes']
        self.D=directions()
        y=hits(np.array(cfg['knots']),cfg['off'])
        y=np.unique(np.r_[y,cfg['ys']])
        ix=np.unique(np.r_[np.rint(np.linspace(0,n//4,cfg['angles']+1)),np.rint(np.array(cfg['xs'])*n/8),
                 np.arange(0,n//100,n//2048),n//4-np.arange(0,n//100,n//2048)]).astype(int)
        self.objs=[Grid(r,r.cfg,y,ix,True) for r in rims]
        self.cut=self.objs[0].total
        self.n=self.objs[0].n
        self.sup=[Supports(r,r.cfg,np.unique(np.r_[y[::3],.002,.997]),np.unique(np.r_[ix[::3],n//4])) for r in rims]
    def evaluate(self,x,jac=False,info=False):
        pair=[x[:self.cut],x[self.cut:]]
        f=[u.evaluate(v,jac,info) for u,v in zip(self.objs,pair)]
        if info:
            return {key:[h['spec'][0],h['focal'][0],h['pole'][0],h['flow']] for key,h in zip(['north','south'],f)}
        D=self.D
        both=np.vstack([D,D*[1.,1.,-1.]])
        traces=[p.trace(v,both,jac) for p,v in zip(self.sup,pair)]
        a,b=[t[0] for t in traces]
        m=len(D)
        h=np.maximum(a,b)
        span=h[:m]+h[m:]
        weights=self.cfg['span_price']*np.sqrt(self.n/m)
        diff=(span-self.cfg['cap_diam'])/.006
        cost=.006*weights*np.logaddexp(diff,0.)
        axial=(pair[0][0]+pair[1][0]-self.cfg["cap_diam"])/.005
        tax=self.cfg["span_price"]*.13*np.sqrt(self.n)
        ax=tax*.005*np.logaddexp(axial,0.)
        if not jac:return np.r_[f[0],f[1],cost,ax]
        A,B=[t[1] for t in traces]
        AA=sp.hstack([A.multiply((a>=b)[:,None]),B.multiply((b>a)[:,None])],format="csr")
        HH=(AA[:m]+AA[m:]).multiply((weights*np.exp(-np.logaddexp(-diff,0.)))[:,None])
        top=sp.csr_matrix(([tax*np.exp(-np.logaddexp(-axial,0.))]*2,([0,0],[0,self.cut])),shape=(1,len(x)))
        op=sp.vstack([sp.block_diag([p[1] for p in f],format='csr'),HH,top],format='csr')
        op.eliminate_zeros()
        return np.r_[f[0][0],f[1][0],cost,ax],op

def pairs(pieces,signs):
    rows=[]
    for i,j in [(0,0),(0,1),(1,1)]:
        X,N=pieces[i];Y,M=pieces[j]
        P=0.;tip=[];low=1.e9;witness=[]
        for sign in signs:
            U=Y*sign;V=M*sign
            for k in range(0,len(X),128):
                A=X[k:k+128];B=N[k:k+128]
                D=cdist(A,U,'sqeuclidean')
                idx=np.unravel_index(D.argmax(),D.shape)
                if D[idx]>P:
                    P=D[idx];tip=[k+int(idx[0]),int(idx[1]),sign]
                e=abs(B@U.T-(A*B).sum(axis=1)[:,None])
                h=abs(A@V.T-(U*V).sum(axis=1)[None,:])
                W=D/np.maximum(2*np.maximum(e,h),1.e-22)
                W[D<1.e-10]=np.inf
                idx=np.unravel_index(W.argmin(),W.shape)
                if W[idx]<low:
                    low=W[idx];witness=[k+int(idx[0]),int(idx[1]),sign]
        k,m,s=witness
        rows.append(dict(caps=[i,j],diameter=float(P**.5),ends=tip,contact=float(low),foot=witness,
                         location=[X[k].tolist(),(Y[m]*s).tolist()]))
    return rows

def measure(rims,x,cfg):
    y=np.linspace(.0003,.9997,83);ix=np.linspace(0,cfg['nodes']//4,71).astype(int)
    pieces=[]
    for r,u in zip(rims,x):
        obj=Grid(r,r.cfg,y,ix,False)
        X,N=obj.evaluate(u,points=True)
        X=np.vstack([X,r.X[::16],[[0.,0.,u[0]]]])*[1,1,r.cfg["side"]]
        N=np.vstack([N,r.N[::16],[[0.,0.,1.]]])*[1,1,r.cfg["side"]]
        pieces.append([X,N])
    return pairs(pieces,[[1,1,1],[-1,1,1],[1,-1,1],[-1,-1,1]])

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    pair=[];rims=[]
    for j,s in enumerate(cfg['sources']):
        assert hashlib.sha256(Path(s['input']).read_bytes()).hexdigest()==s["sha"]
        data=np.load(s['input'],allow_pickle=False)
        cp=dict(cfg['profiles'][j],**{k:v for k,v in cfg.items() if k!='profiles'})
        assert np.array_equal(data["knots"],cp["knots"]) and int(data["angles"])==cp["na"] and float(data["scale"])==cp["scale"]
        rims.append(Rim(cp))
        pair.append(data["x"])
    log("UNCOUPLED",parts=measure(rims,pair,cfg))
    x=np.concatenate(pair);rows=[]
    for k,st in enumerate(cfg['schedule']):
        cfg.update(st)
        for r in rims:r.cfg.update(st)
        obj=Joint(rims,cfg)
        log("JOIN_START",stage=k,**obj.evaluate(x,info=True))
        x=solve(obj,x,cfg)
        pair=list(np.split(x,[obj.cut]));del obj
        file=dest/f'unified-tilted-lids-{k}.npz'
        np.savez_compressed(file,north=pair[0],south=pair[1],knots=cfg["knots"],na=cfg["na"])
        sha=hashlib.sha256(file.read_bytes()).hexdigest()
        log("JOIN_SHA",stage=k,sha=sha)
        fine=[]
        for j,(r,z) in enumerate(zip(rims,pair)):
            row=check(r,r.cfg,z)
            for key in ["spec","focal"]:
                _,v,t,_=row[key]
                cfg["ys"].append(v);cfg["xs"].append(t)
            fine.append(row)
        out=dict(stage=k,north=fine[0],south=fine[1],parts=measure(rims,pair,cfg),sha=sha)
        rows.append(out)
        (dest/'common-world.json').write_text(json.dumps(rows))
        log("WHOLE_OBJECT",**out)
if __name__=='__main__':main()
