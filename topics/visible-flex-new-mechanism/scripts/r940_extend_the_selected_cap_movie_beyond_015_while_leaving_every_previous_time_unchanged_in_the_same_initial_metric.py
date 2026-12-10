"""Extend the already selected cap movie on a new time interval; every previous phase is retained."""
from pathlib import Path
import json
import sys
import numpy as np
import clarabel
from scipy import sparse
from r940_move_the_terminal_cap_and_every_interior_phase_toward_one_initial_metric_with_the_true_waist_and_an_explicit_time_remainder import Joined,FinalPair,Chart,TAU,metrics,allowed,direction,guard
from r940_continue_the_sixth_short_cap_movie_with_integrable_world_fields_guided_by_the_two_endpoint_orthonormal_tangent_frames import Family
from r940_join_the_two_attained_worlds_along_the_true_waist_homotopy_and_correct_the_interior_phases_in_one_fixed_material_metric import lift_waist,price,curvature,selection

class Forward:
    increments=Family.increments
    varying=Family.varying
    scan=Family.scan
    exchange=Family.exchange
    def __init__(self,root,world,chart,C,ys,us,qv,m):
        s0=.95;old=Joined(root,world,chart,C,ys,us,[s0,1.],m);seed,=root.rglob('actual-moving-terminal-full-short-movie.json');old_info=json.loads(seed.read_text())
        U=np.zeros((2,len(old.P.centers),3))
        if old_info['best'] is not None:
            a,=root.rglob('terminal-and-interior-fixed-metric-field.npz');z=np.load(a);U=z['coeff']
            if not np.array_equal(z['centers'],old.P.centers):raise ValueError('different true terminal controls')
        for key in ('y','u','s','P','w','r','us','p','waist','left','poleL','pole_basis','shape'):setattr(self,key,getattr(old,key))
        self.s=np.array(qv);extra=old.increments(U);self.original=old;self.original_fields=extra;self.original_coefficients=U;self.start=old.base[-1]+old.varying(extra,1.);self.prev=old.base[0]+old.varying(extra,s0)
        self.startpole=old.pole(U,1.);self.prevpole=old.pole(U,s0);self.end_priority=1.
        self.w0=self.waist.jets(us,.15)[:3];self.wprev=self.waist.jets(us,.15*s0)[:3]
        self.select(.015,0.)
    def temporal_weights(self,q):return q,4*q*(1-q)
    def peak_weight(self,q):return 1+(self.end_priority-1)*q**5
    def guide_fraction(self,q):return (.15+self.dt*q)/(.15+self.dt)
    def target_stretch(self,q,S):return np.eye(2)
    def select(self,dt,lam):
        self.dt,self.lam=dt,lam;self.base=[self.at(q) for q in self.s];self.right=self.base[-1]
    def at(self,q,ids=None):
        if q==0:return self.start if ids is None else self.start[ids]
        if ids is None:us=self.us;left,prev=self.w0,self.wprev;rep=self.shape[0];ids=slice(None)
        else:us=self.u[ids];left=self.waist.jets(us,.15)[:3];prev=self.waist.jets(us,.1425)[:3];rep=1
        wt=self.waist.jets(us,.15+self.dt*q)[:3];d=self.lam*q*self.dt/.0075
        load=[np.tile((x-a-d*(a-b))*self.p.scale,(rep,1)) for x,a,b in zip(wt,left,prev)]
        return self.start[ids]+d*(self.start[ids]-self.prev[ids])+lift_waist(self.p,self.y[ids],[v[ids] for v in self.w],load)
    def pole(self,C,q):
        return self.startpole+self.lam*q*self.dt/.0075*(self.startpole-self.prevpole)+self.varying([self.pole_basis@v for v in C],q)

def geometry_step(M,Z,F,trust):
    add=M.increments(Z);rows=[];rhs=[];n=Z.size
    for j,q in enumerate(M.s):
        if q==0:continue
        X=M.base[j]+M.varying(add,q);ix=selection(M,F[j],6);B=M.P[ix];h,b=M.temporal_weights(q);B=np.concatenate((h*B,b*B),axis=2)
        a,c=curvature(X[ix],B,M.r)
        if len(c):rows.append(a);rhs.append(c)
        T=X[ix,1:3];N=np.cross(T[:,1],T[:,0]);N/=np.linalg.norm(N,axis=1)[:,None];v=X[ix,0];support=np.einsum('ij,ij->i',v,N)
        small=support<M.r+.06
        if small.any():
            bcoef=np.linalg.solve(T@T.swapaxes(1,2),(T@v[:,:,None]))[:,:,0]
            dN=B[:,0]-(bcoef[:,:,None]*B[:,1:3]).sum(axis=1);gradient=dN[:,:,None]*N[:,None]
            rows.append(-gradient[small].reshape(-1,n));rhs.append((support-M.r-.012)[small])
    if not rows:return None
    A=np.concatenate(rows);b=np.concatenate(rhs);I=sparse.eye(n,format='csc')
    Q=sparse.diags(np.r_[np.full(n,.75),.001],format='csc');mat=sparse.vstack((sparse.csc_matrix(np.column_stack((A,-np.ones(len(b))))),sparse.hstack((I,sparse.csc_matrix((n,1)))),sparse.hstack((-I,sparse.csc_matrix((n,1)))),sparse.csc_matrix(([ -1.],([0],[n])),shape=(1,n+1))),format='csc')
    lim=np.r_[b,np.full(2*n,trust),0.];st=clarabel.DefaultSettings();st.verbose=False;ans=clarabel.DefaultSolver(Q,np.r_[np.zeros(n),1.],mat,lim,[clarabel.NonnegativeConeT(len(lim))],st).solve()
    if str(ans.status) not in ('Solved','AlmostSolved'):return None
    return np.asarray(ans.x[:-1]).reshape(Z.shape)

def debt(g,r):return max(0.,g[0]-.995,r+.01-g[1],g[2]-1.00001,.99999-g[3])
def candidate(M,Z,dt,lam):
    M.select(dt,lam);rr,ee,ff=M.scan(Z,True);p,t,g=metrics(rr);gp=max(0.,g[0]-1.,M.r-g[1],g[2]-1.00001,.99999-g[3]);return (gp,p,t),rr,ee,ff

def main(root,out):
    out.mkdir(exist_ok=True);f,=root.rglob('actual-distributed-global-two-cap-fields.npz');world=FinalPair(root,f);f,=root.rglob('actual-regular-complete-material-disk-on-the-selected-cap-worlds.npz');C=np.load(f)['chart'];chart=Chart()
    ys=np.unique(np.r_[0.,(np.arange(81)+.397)/81,np.arange(57,512,6)/512,1-2.5e-7]);us=TAU*(np.arange(101)+.419)/101;ts=np.linspace(0,1,7)
    f,=root.rglob('actual-moving-terminal-full-short-movie.json');saved_meta=json.loads(f.read_text());retained=[q['where'] for q in saved_meta['final'] if q['where'][0]<1]
    ys=np.unique(np.r_[ys,[v[0] for v in retained]]);us=np.unique(np.r_[us,[v[1] for v in retained]])
    M=Forward(root,world,chart,C,ys,us,ts,4);Z=np.zeros((2,len(M.P.centers),3));choices=[]
    # Run 48468552334 selected this physical predictor before the first correction solve.
    dt,lam=.0075,.35;_,rows,E,F=candidate(M,Z,dt,lam);start=metrics(rows)
    if abs(start[0]-.032290198453493124)>2e-8 or abs(start[2][0]-.9977920041175397)>2e-8:raise ValueError(('saved predictor mismatch',start))
    np.savez_compressed(out/'restored-zero-field-forward-predictor.npz',coeff=Z,dt=dt,blend=lam,centers=M.P.centers,m=4,D0=world.D)
    print('RESTORED THE ACTUAL SELECTED FORWARD PREDICTOR',dt,lam,start,flush=True)
    trust=.0018;stack=[];history=[];added=[]
    for j in range(12):
        if j in (0,5,9):
            ex=M.exchange(Z);added.extend(ex)
            if ex:rows,E,F=M.scan(Z,True)
        pk,tip,bg=metrics(rows);M.end_priority=max(1,pk/max(tip,1e-10));phase1=debt(bg,M.r)>1e-7;d=geometry_step(M,Z,F,trust) if phase1 else direction(M,Z,E,F,trust);yes=False
        if d is not None:
            for k in range(9):
                v=Z+2.**-k*d;rr,ee,ff=M.scan(v,False);p=max(x['peak'] for x in rr[1:]);t=rr[-1]['peak']
                if phase1:
                    if p>max(.06,1.18*start[0]):continue
                elif p>=max(x['peak'] for x in rows[1:])-1e-7 or max(max(x['focal']) for x in rr)>max(.993,bg[0])+1e-9:continue
                rr,ee,ff=M.scan(v,True);_p,t,g=metrics(rr)
                if phase1:
                    if debt(g,M.r)>=debt(bg,M.r)-1e-7:continue
                elif not allowed(g,bg):continue
                Z,rows,E,F=v,rr,ee,ff;stack.append(Z.copy());np.savez_compressed(out/('accepted-forward-cap-%02d.npz'%len(stack)),coeff=Z,dt=dt,blend=lam,centers=M.P.centers,m=4,D0=world.D);history.append((j,k,p,t,g));yes=True;print('FORWARD CAP STEP',history[-1],flush=True);break
        trust=np.clip(trust*(1.15 if yes else .47),.00002,.0026)
    yy=np.unique(np.r_[0.,(np.arange(123)+.713)/123,np.arange(512)[::4]/512,1-1.8e-7]);uu=TAU*(np.arange(131)+.719)/131
    full=Forward(root,world,chart,C,yy,uu,np.unique(np.r_[np.linspace(0,1,15),M.s]),4);full.select(dt,lam)
    base,_,_=full.scan(np.zeros_like(Z),True);p,tip,g=metrics(base);best=None;held=[];final=base;coeff=np.zeros_like(Z);best_interior=max(x['peak'] for x in base[1:])
    for j,D in enumerate(stack):
        rr,_,_=full.scan(D,True);p,t,g1=metrics(rr);inside=max(x['peak'] for x in rr[1:]);held.append((j,p,t,g1,max(rr,key=lambda x:x['peak'])['where'],rr[-1]['where']))
        if debt(guard(final),world.D/10)>1e-7:
            take=debt(g1,world.D/10)<debt(guard(final),world.D/10)-1e-7
        else:take=inside<best_interior and allowed(g1,guard(final),.995)
        if take:best_interior,tip,best,final,coeff=inside,t,j,rr,D
    p,t,g=metrics(final);geometric=(g[0]<1 and g[1]>world.D/10 and g[2]<1.00001 and g[3]>.99999)
    if geometric:np.savez_compressed(out/'selected-forward-short-waist-interval.npz',coeff=coeff,dt=dt,blend=lam,centers=full.P.centers,m=4,D0=world.D)
    result=dict(original_time=.15,new_time=.15+dt,secant_blend=lam,candidates=choices,base=metrics(base),best=best,accepted=history,held=held,final=final,retained_times=added,new_held_geometry_pass=geometric)
    (out/'actual-extended-short-waist-interval.json').write_text(json.dumps(result));print('INDEPENDENT FORWARD INTERVAL',json.dumps(result),flush=True)
def recover(root,out):
    """Independently compare the stored physical fields without repeating the optimization."""
    import hashlib
    out.mkdir(exist_ok=True)
    f,=root.rglob('actual-distributed-global-two-cap-fields.npz')
    world=FinalPair(root,f)
    f,=root.rglob('actual-regular-complete-material-disk-on-the-selected-cap-worlds.npz')
    reg=np.load(f)['chart']
    files=sorted(root.rglob('accepted-forward-cap-*.npz'))
    if len(files)!=12:raise ValueError(('expected 12 actual physical fields',len(files)))
    fields=[]
    hashes=[]
    for j,f in enumerate(files):
        a=np.load(f)
        if float(a['dt'])!=.0075 or float(a['blend'])!=.35 or int(a['m'])!=4:raise ValueError(f.name)
        fields.append(a['coeff'])
        hashes.append(hashlib.sha256(f.read_bytes()).hexdigest())
    ys=np.unique(np.r_[0.,(np.arange(65)+.591)/65,np.arange(51,512,9)/512,1-4e-7])
    us=TAU*(np.arange(83)+.679)/83
    work=Forward(root,world,Chart(),reg,ys,us,np.linspace(0,1,13),4)
    work.select(.0075,.35)
    extra=work.exchange(fields[-1])
    times=np.unique(np.r_[np.linspace(0,1,21),work.s])
    yy=np.unique(np.r_[0.,(np.arange(123)+.713)/123,np.arange(512)[::4]/512,1-1.8e-7])
    uu=TAU*(np.arange(131)+.719)/131
    fine=Forward(root,world,Chart(),reg,yy,uu,times,4)
    fine.select(.0075,.35)
    if not np.array_equal(np.load(files[0])['centers'],fine.P.centers):raise ValueError('different achieved spatial basis')
    checked=[]
    selected=None
    best=(np.inf,np.inf)
    parent=None
    final=None
    for j,C in enumerate([np.zeros_like(fields[0])]+fields):
        rows,_,_=fine.scan(C,True)
        e,last,g=metrics(rows)
        excess=max(0.,g[0]-1.,world.D/10-g[1],g[2]-1.00001,.99999-g[3])
        at=max(rows,key=lambda x:x['peak'])
        checked.append((j,e,last,g,.15+.0075*at['s'],at['where'],rows[-1]['where']))
        if j==0:parent=metrics(rows)
        if (excess,e)<best:
            best=(excess,e)
            selected=j
            final=rows
            if excess==0:
                np.savez_compressed(out/'selected-forward-short-waist-interval.npz',coeff=C,dt=.0075,blend=.35,centers=fine.P.centers,m=4,D0=world.D)
        print('INDEPENDENT STORED CAP',checked[-1],flush=True)
    data=dict(original_time=.15,new_time=.1575,secant_blend=.35,base=parent,best=selected,held=checked,final=final,retained_times=extra,new_held_geometry_pass=bool(best[0]==0),source_members=hashes)
    (out/'actual-extended-short-waist-interval.json').write_text(json.dumps(data))
    print('RECOVERED FORWARD INTERVAL',json.dumps(data),flush=True)

if __name__=='__main__':
    run=recover if len(sys.argv)==4 and sys.argv[3]=='--held-only' else main
    run(Path(sys.argv[1]),Path(sys.argv[2]))
