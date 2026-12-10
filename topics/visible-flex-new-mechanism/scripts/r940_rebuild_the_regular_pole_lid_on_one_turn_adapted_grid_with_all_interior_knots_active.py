"""Full cap with the two moments and the pole determinant eliminated exactly."""
import json,sys,hashlib,time
import numpy as np
from pathlib import Path
from scipy.linalg import helmert,null_space
from scipy import sparse as sp
import r940_release_the_signed_radial_density_of_the_full_disk_using_the_018_true_rim_and_all_preserved_layers as core
import r940_test_both_unit_rotation_slices_and_redevelop_the_newly_created_signed_saddle_after_the_018_port as check
from scipy.special import betaln
class Constrained(core.Density):
    def __init__(self,J,q,cfg,old):
        n=cfg['order'];i=np.arange(n+1)
        self.q=q;self.j=J;self.a=1+i;self.b=2+n-i
        self.m=np.exp(betaln(self.a+.5,self.b)-betaln(self.a,self.b))
        A=np.vstack([np.ones(n+1),self.m,np.eye(n+1)[0]])
        self.right=A.T@np.linalg.inv(A@A.T)
        self.Z=null_space(A)
        self.w0=(1+q)*old["weights"]/old["weights"].sum()
        self.dw=helmert(n+1).T
        self.start=np.r_[old['level2'][:3],np.zeros(n)]
        self.free=np.r_[self.start[:3],J/(self.m@self.w0-q),self.Z.T@self.w0]
        assert np.max(abs(A@self.right-np.eye(3)))<1e-11
    def convert(self,x):
        h,cx,cy,L=x[:4]
        if not 1.28<L<2.46:raise ValueError('radial length')
        z=cx*cy/(2*self.b[0]*L*L)
        m=self.q+self.j/L
        w=self.right@np.array([1+self.q,m,z])+self.Z@x[4:]
        d=np.array([[0.,0.,0.,0.],[0.,0.,0.,-self.j/L**2],
                    [0.,cy/(2*self.b[0]*L**2),cx/(2*self.b[0]*L**2),-2*z/L]])
        dw=np.hstack([self.right@d,self.Z])
        base=np.r_[x[:3],self.dw.T@(w-self.w0)]
        jac=np.vstack([np.eye(3,len(x)),self.dw.T@dw])
        return base,jac,w,dw

class Coupled:
    def __init__(self,cfg,rho,c,layers,y,a):
        self.grid=core.Grid(cfg,rho,c,layers,y,a)
        self.rho=rho;self.cfg=cfg
        self.y=y;self.a=a;self.nu=len(rho.free)
        # Constrain actual density at the outer collar, signed throughout the interior.
        z=np.linspace(.89,.999,33)[:,None]**2
        self.H=np.exp((rho.a-1)*np.log(z)+(rho.b-1)*np.log1p(-z)-betaln(rho.a,rho.b))
        self.H/=self.H.sum(axis=1,keepdims=True)
    def eval(self,x,jac=False,detail=False):
        base,chain,w,dw=self.rho.convert(x[:self.nu])
        p=np.r_[base,x[self.nu:]]
        if detail:
            r=self.grid.eval(p,detail=True)
            r['edge']=float(np.min(self.H@w))
            assert abs(r['pole_gap'])<1.e-10 and abs(r['L']-x[3])<1.e-10
            return r
        cost=self.cfg['collar_cost']*np.sqrt(len(self.a)*len(self.y)/len(self.H))
        term=self.H@w-self.cfg['collar_min']
        extra=cost*np.minimum(term,0.)
        if not jac:return np.r_[self.grid.eval(p),extra]
        f,M=self.grid.eval(p,jac=True)
        dense=M[:,:len(base)]@sp.csr_matrix(chain)
        full=sp.hstack([dense,M[:,len(base):]],format='csr')
        d=cost*(self.H@dw)*(term<0)[:,None]
        extraJac=sp.hstack([sp.csr_matrix(d),sp.csr_matrix((len(extra),len(x)-self.nu))],format='csr')
        return np.r_[f,extra],sp.vstack([full,extraJac],format='csr')

def remesh(layers,rows,cfg):
    # Physical angle along the new rim controls knot density. Project just
    # the free zero-two-jet displacement; the rim lift itself is replaced.
    nr,na=cfg["new_grid"]
    y=core.radial(nr)
    part=rows[:len(rows)//4+1]
    k,m=part.T[:2]
    t=np.linspace(0.,np.pi/2,len(k))
    d=np.linalg.norm(np.diff(np.array([k,2*m,m*m/k]),axis=1),axis=0)
    v=.52*t/(np.pi/2)+.48*np.r_[0.,np.cumsum(d)]/d.sum()
    a=np.interp(np.linspace(0,1,na+1),v,t)
    b=core.SavedLayer((y,a),nr,na)
    py=core.samples(y,[.08,.25,.46,.64,.88],False)
    pa=core.samples(a,[.05,.23,.44,.63,.81,.98],True)
    R=np.linalg.pinv(b.rad(py))
    co=[]
    for i in range(3):
        Z=np.zeros((len(py),len(pa)))
        for q in layers:
            h=np.split(q.coef,np.cumsum(q.sizes)[:2])[i]
            Z+=q.rad(py)@h.reshape(q.rad.c.shape[1],-1)@q.ang[i](pa).T
        a0=b.ang[i](pa)
        X=R@Z@np.linalg.pinv(a0).T
        core.out(component=i,projection_max=float(np.max(abs(b.rad(py)@X@a0.T-Z))))
        co.append(X.ravel())
    b.coef=np.concatenate(co)
    return b

def main():
    start=time.monotonic()
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    raw=Path(cfg["input"]).read_bytes();assert hashlib.sha256(raw).hexdigest()==cfg['sha']
    z=np.load(cfg['input'],allow_pickle=False)
    J,Jp=float(z['J']),float(z['Jp'])
    q=dict(L=J,initial_slope=Jp)
    X,E,V,N=np.split(z['spatial'],4,axis=1)
    k=z['field'][:,0]/J;m=z['field'][:,1]/J**2
    rows=np.column_stack([k,m,X,E,V,-N])
    assert rows.shape==(4096,14) and k.min()>.05
    assert hashlib.sha256(Path(cfg['seed']['input']).read_bytes()).hexdigest()==cfg['seed']['sha']
    print('BOUNDARY_MAPS',json.dumps(check.mirror(X,E,V,N,J,Jp,k,m,cfg["R"],1.47)),flush=True)
    old=np.load(cfg['seed']['input'],allow_pickle=False)
    rho=Constrained(J,Jp,cfg,old);c,sym,xp=core.entry(rows);x=rho.free
    residual=core.length(xp-rho.j*rows[:,5:8]);core.out(rim_Xphi_JT=float(residual.max()),symmetry_projection=sym)
    old=np.load(cfg['seed']['input'],allow_pickle=False)
    layers=[];records=[];saved={}
    for j,(nr,na,_) in enumerate(cfg['grids']):
        b=core.SavedLayer((old[f'radial{j}'],old[f'angular{j}']),nr,na)
        b.coef=old[f'level{j}'][3+cfg['old_order']:]
        assert len(b.coef)==sum(b.sizes)
        layers.append(b)
    b=remesh(layers,rows,cfg);layers=[b]
    family=core.Family(layers);x=np.r_[x,family.coef]
    for level,d in enumerate(cfg['schedule']):
        cfg.update(d)
        z=[.25,.75] if not level else [.147,.46,.822]
        y=np.unique(np.r_[b.r[1:-1],core.samples(b.r,z,False),.899965472,.99317883536,.99971,.8550010977,.99622018,.88196267])
        a=np.unique(np.r_[b.a,core.samples(b.a,z,True),.16202432,.068955045,.2974495276,.138619922,.00005310345])
        obj=Coupled(cfg,rho,c,[family],y,a)
        core.out(level=level,start=obj.eval(x,detail=True))
        x,hist=core.solve(obj,x,cfg['iterations'],cfg['eta'])
        family.unpack(x[obj.nu:])
        train=obj.eval(x,detail=True);del obj
        z=[.001,.054,.298,.611,.779,.944,.999]
        yt=np.unique(np.concatenate([core.samples(b.r,z,False)]+[v.r[1:-1] for v in layers]))
        at=np.unique(np.concatenate([core.samples(b.a,z,True)]+[v.a for v in layers]))
        checks=[]
        for ys in np.array_split(yt,6):
            test=Coupled(cfg,rho,c,[family],ys,at)
            checks.append(test.eval(x,detail=True));del test
        independent={}
        for k0,v in checks[0].items():
            vv=[one[k0] for one in checks]
            if k0=='n':u=sum(vv)
            elif k0 in ('min_target','edge','area','flow','smallest'):u=min(vv)
            elif k0 in ('cost','rms'):u=max(vv)
            else:u=max(vv)
            independent[k0]=u
        record=dict(level=level,steps=len(hist),train=train,independent=independent,seconds=time.monotonic()-start)
        core.out(**record);records.append(record)
        saved.update({f'level{j}':np.r_[x[:len(rho.free)],b0.coef] for j,b0 in enumerate(layers)})
        for j,v in enumerate(layers):
            saved[f'radial{j}']=v.r;saved[f'angular{j}']=v.a
        fn=dest/f'physical-turn-adapted-{level}.npz'
        np.savez_compressed(fn,**saved,w0=rho.w0,weights=np.array(train['weights']),steps=np.array(hist))
        print('JOINT_CAP_ARRAY',hashlib.sha256(fn.read_bytes()).hexdigest(),flush=True)
        (dest/'release-tests.json').write_text(json.dumps(dict(cfg=cfg,records=records),indent=2))
if __name__=='__main__':main()
