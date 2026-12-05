"""Full two-dimensional material maps on nine unchanged, cached physical surfaces.

The physical input is 47520653003 variant A. No old mirror root or physical LP is
repeated. Exact coefficient inequalities certify the new coordinate layers,
not the original physical images or the metric target.
"""
import argparse,hashlib,json,time
from collections import OrderedDict
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.optimize import minimize
from scipy.special import logsumexp
import r939_measure_the_full_moving_wide_family_between_new_shoulder_and_spherical_cuts_and_register_every_positive_outer_parallel_in_orbit_coordinates as cap

PER=2*np.pi
def digest(a):
    h=hashlib.sha256()
    for x in a:
        x=np.ascontiguousarray(x,dtype=np.float64);h.update(str(x.shape).encode());h.update(x.tobytes())
    return h.hexdigest()
def scalar(x):
    if isinstance(x,np.ndarray):return x.tolist()
    if isinstance(x,np.generic):return x.item()
    raise TypeError(type(x).__name__)
def gram(W):
    T=W[1:3].transpose(1,0,2)
    return T@T.transpose(0,2,1)
def metric(G,I):
    L=np.linalg.inv(np.linalg.cholesky(G));e=np.linalg.eigvalsh(L@I@L.transpose(0,2,1))
    return dict(minimum=float(e.min()),maximum=float(e.max()),gram=float(np.max(abs(e-1.))))
def unpack(W):
    T=W[1:3].transpose(1,0,2)
    A=np.stack((W[3],W[4],W[4],W[5]),axis=1).reshape(-1,2,2,3)
    return dict(X=W[0],T=T,acc=A)
def pack(F):
    return np.stack((F['X'],F['T'][:,0],F['T'][:,1],F['acc'][:,0,0],F['acc'][:,0,1],F['acc'][:,1,1]))

class Layer:
    def __init__(self,knots,angular,entry_bound):
        k=np.asarray(knots,dtype=float)
        self.k=np.r_[np.repeat(k[0],3),k,np.repeat(k[-1],3)]
        self.nr=len(self.k)-4;self.na=int(angular);self.size=(self.nr-6)*self.na
        self.rad=BSpline(self.k,np.eye(self.nr),3,extrapolate=False)
        self.c=np.zeros((self.size,2));self.entry_bound=float(entry_bound)
        denom=self.k[4:self.nr+3]-self.k[1:self.nr]
        amplitude=np.array([min(denom[j-1],denom[j])*entry_bound/6 for j in range(3,self.nr-3)])
        amplitude=np.nextafter(np.minimum(amplitude,entry_bound/(2*self.na)),0.)
        self.box=np.repeat(amplitude,self.na)[:,None]*np.ones((1,2))
    def tensor_basis(self,x,u):
        X=np.clip(x,self.k[3],self.k[-4]);live=(x>self.k[3])&(x<self.k[-4])
        R=[self.rad(X,nu=k)[:,3:-3]*live[:,None] for k in range(3)]
        t=(u%PER)*self.na/PER;j=np.floor(t).astype(int);v=t-j
        Q=np.column_stack(((1-v)**3,3*v**3-6*v*v+4,-3*v**3+3*v*v+3*v+1,v**3))/6
        Q1=np.column_stack((-.5*(1-v)**2,1.5*v*v-2*v,-1.5*v*v+v+.5,.5*v*v))*self.na/PER
        Q2=np.column_stack((1-v,3*v-2,1-3*v,v))*(self.na/PER)**2
        ii,jj=np.nonzero((R[0]!=0)|(R[1]!=0)|(R[2]!=0))
        ids=(jj[:,None]*self.na+(j[ii,None]+np.arange(-1,3))%self.na).ravel()
        rows=np.repeat(ii,4)
        def mat(a,b):
            return sparse.csr_matrix(((a[ii,jj,None]*b[ii]).ravel(),(rows,ids)),shape=(len(x),self.size))
        return tuple(mat(R[a],b) for a,b in ((0,Q),(1,Q),(0,Q1),(2,Q),(1,Q1),(0,Q2)))
    def jet(self,x,u):
        B,Bx,Bu,Bxx,Bxu,Buu=self.tensor_basis(x,u);c=self.c*np.array([1.,PER])
        v=B@c;J=np.stack((Bx@c,Bu@c),axis=1);J[:,0,0]+=1;J[:,1,1]+=1
        H=np.stack((Bxx@c,Bxu@c,Bxu@c,Buu@c),axis=1).reshape(-1,2,2,2)
        return x+v[:,0],u+v[:,1],J,H
    def certificate(self):
        if np.any(abs(self.c)>self.box*(1+2e-14)):raise ArithmeticError('Layer control box violated')
        C=np.zeros((self.nr,self.na,2));C[3:-3]=self.c.reshape(self.nr-6,self.na,2)
        exact=np.empty(C.shape,dtype=object)
        for ix in np.ndindex(C.shape):exact[ix]=Fraction.from_float(float(C[ix]))
        knots=[Fraction.from_float(float(v)) for v in self.k];maxima=[]
        for axis in (0,1):
            maxima.append(max(abs(3*(exact[j+1,k,axis]-exact[j,k,axis])/(knots[j+4]-knots[j+1]))
                              for j in range(self.nr-1) for k in range(self.na)))
        for axis in (0,1):
            maxima.append(max(self.na*abs(exact[j,k,axis]-exact[j,(k-1)%self.na,axis])
                              for j in range(self.nr) for k in range(self.na)))
        square=sum(v*v for v in maxima)
        if square>=Fraction(69,100)**2:raise ArithmeticError('Exact global derivative bound fails')
        return dict(exact_squared_numerator=str(square.numerator),exact_squared_denominator=str(square.denominator),
            normalized_derivative_entry_maxima=[float(v) for v in maxima],norm_ceiling=[69,100],
            determinant_lower=[961,10000],hard_identity=[float(self.k[3]),float(self.k[-4])])

class Surface:
    def __init__(self,S,wide,index,out,counters,reader=None):
        self.index=index;self.S=S;self.out=out;self.counters=counters;self.serial=0
        left,right,lo,hi=cap.joint.model.donors(S,wide)
        self.M=cap.joint.model.mat.Material(left,right,.18,lock=.001,stop=.0017,ramp=.0017)
        self.orbit=cap.joint.model.ray.Orbit(S.center if reader is None else reader,S.r,.18,lo,hi,36,63)
        self.counters['inverse_search_tables']+=1
        self.memory=OrderedDict();self.saved={};self.baselines={}
    def seed(self,x,u,W):
        self.baselines[digest((x,u))]=W.copy()
    def raw(self,x,u):
        w,b,info=self.M.labels(x,u)
        src,inv,Z,phi=self.orbit.evaluate(w[0],b[0],return_nodes=True)
        return cap.joint.model.ray.compose(src,w,b),Z,phi
    def eval(self,x,u):
        x=np.asarray(x).ravel();u=np.asarray(u).ravel();key=digest((x,u))
        if key in self.baselines:
            self.counters['baseline_cache_hits']+=1
            return unpack(self.baselines[key])
        if key in self.memory:
            self.counters['new_field_cache_hits']+=1
            W=self.memory.pop(key);self.memory[key]=W;return unpack(W)
        if key in self.saved:
            self.counters['new_field_cache_hits']+=1
            with np.load(self.saved[key]) as z:W=z['W']
        else:
            W,Z,phi=self.raw(x,u)
            if not np.isfinite(W).all():raise ArithmeticError('Nonfinite actual two-jet')
            name=self.out/f'actual-frame-{self.index}-{self.serial:04d}.npz';self.serial+=1
            np.savez_compressed(name,x=x,u=u,W=W,base_z=Z,base_phi=phi,input_key=key)
            self.saved[key]=name
            self.counters['new_actual_six_jet_calls']+=1;self.counters['new_actual_six_jet_points']+=len(x)
        self.memory[key]=W
        while len(self.memory)>12:self.memory.popitem(last=False)
        return unpack(W)

def compose(S,layers,x,u):
    q=x.copy();a=u.copy();J=np.broadcast_to(np.eye(2),(len(x),2,2)).copy();H=np.zeros((len(x),2,2,2))
    for f in reversed(layers):
        q,a,D,E=f.jet(q,a)
        H=np.einsum('nri,nsj,nijk->nrsk',J,J,E)+np.einsum('nrsj,njk->nrsk',H,D)
        J=J@D
    F=S.eval(q,a)
    A=np.einsum('nri,nsj,nijk->nrsk',J,J,F['acc'])+np.einsum('nrsj,njk->nrsk',H,F['T'])
    return dict(X=F['X'],T=J@F['T'],acc=A,q=q,a=a,J=J)
def tensor(F):return F['T']@F['T'].transpose(0,2,1)
def curvature(F):
    T=F['T'];N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    II=-np.einsum('nk,nijk->nij',N,F['acc']);L=np.linalg.inv(np.linalg.cholesky(tensor(F)))
    return np.linalg.eigvalsh(L@II@L.transpose(0,2,1))

def main():
    cli=argparse.ArgumentParser()
    for k in ('config','input','out'):cli.add_argument('--'+k,type=Path,required=True)
    args=cli.parse_args();cfg=json.loads(args.config.read_bytes());op=cfg['pure_material']
    out=args.out;out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    book=dict(status='begin',rows=[]);counters=dict(new_actual_six_jet_calls=0,new_actual_six_jet_points=0,
        inverse_search_tables=0,baseline_cache_hits=0,new_field_cache_hits=0,replayed_mirror_roots=0,
        new_physical_steps=0,old_physical_LPs=0)
    def emit(tag,row):
        book['rows'].append(dict(kind=tag,**row));book['counts']=counters
        (out/'summary.tmp').write_text(json.dumps(book,default=scalar,allow_nan=False)+'\n')
        (out/'summary.tmp').replace(out/'summary.json')
        print('NINE_ROLLING_MATERIAL',tag,json.dumps(row,default=scalar,allow_nan=False),flush=True)
    try:
        def read(k,p):return cap.op.prior.before.read(args.input/k,cfg[k][p])
        native=read('native','samples');nets=[read('joint_return','net'+str(i)) for i in range(5)]
        amp=[read('moment_return','amp'+str(i))['amp'] for i in range(5)]
        family=cap.op.physical.transport.Family(native,cfg['shifted']['ring'],nets,amp,
                    cfg['moving_center_spectra'],.48,cfg['outer_transport'])
        wide=family.wide;s=cfg['recut_disks']['variants'][0];left=cap.old.ports.Donor(wide,False,s['r'])
        family.schedule=dict(cfg['outer_transport'],initial_H=s['H0'],terminal_H=s['H1'])
        xparts=[];uparts=[];surfaces=[];baseline=[]
        for i,t in enumerate(cfg['recut_disks']['times']):
            raw,_,_=family.field(t)
            with np.load(args.input/'recut'/f'recut-mirrors-0-{i}.npz') as saved:
                S=cap.recut.Body(cap.recut.actual_disk(raw.body,s['q']),cfg['round_centers'],t,s,left,cached=saved)
            surf=Surface(S,wide,i,out,counters);Wparts=[]
            for g in range(2):
                with np.load(args.input/'recut'/f'recut-registered-0-{i}-{g}.npz') as z:
                    x=z['x'].ravel();u=z['u'].ravel();W=z['W'].reshape(6,-1,3)
                    if np.max(abs(gram(W)-z['G'].reshape(-1,2,2)))>2e-12:raise ArithmeticError('Cached Gram differs from its actual tangent')
                    if i==0:xparts.append(x);uparts.append(u)
                    elif not(np.array_equal(x,xparts[g]) and np.array_equal(u,uparts[g])):raise ArithmeticError('Cached layouts differ')
                    surf.seed(x,u,W);Wparts.append(W)
            X=np.concatenate(xparts);U=np.concatenate(uparts);W=np.concatenate(Wparts,axis=1)
            surf.seed(X,U,W);surfaces.append(surf);baseline.append(W)
            audit=np.linspace(3,len(X)-4,8).astype(int)
            replay=pack(surf.eval(X[audit],U[audit]));err=np.max(abs(replay-W[:,audit]),axis=(1,2))
            scaled=float(np.max(abs(replay-W[:,audit])/np.maximum(1.,abs(W[:,audit]))))
            emit('restored',dict(frame=i,time=t,baseline_points=len(X),cached_two_jets=2,
                eight_point_reconstruction_errors=err,relative_reconstruction_error=scaled))
            if err[0]>2e-9 or scaled>5e-8:raise ArithmeticError('Actual cached body reconstruction differs')
        x=np.concatenate(xparts);u=np.concatenate(uparts);cuts=np.cumsum([0]+list(map(len,xparts)))
        G=gram(baseline[0]);Li=np.linalg.inv(np.linalg.cholesky(G))
        refhash=digest((x,u,baseline[0]))
        book['reference']=dict(hash=refhash,physical_input=cfg['recut_input'],variant=0,
                               reference='fixed_actual_initial_registered_metric',geometry_unchanged=True)
        np.savez_compressed(out/'fixed-reference-work.npz',x=x,u=u,W=baseline[0],G=G,reference=refhash)
        all_layers=[[] for _ in surfaces]
        def metrics(I):return [metric(G[a:b],I[a:b]) for a,b in zip(cuts[:-1],cuts[1:])]
        for i in range(1,len(surfaces)):
            emit('baseline',dict(frame=i,metrics=metrics(gram(baseline[i])),reference=refhash))
            for stage,beta in enumerate(op['inverse_temperatures']):
                layer=Layer(op['knots'],op['angular'],op['derivative_entry_bound'])
                B,Bx,Bu,*_=layer.tensor_basis(x,u)
                initial=compose(surfaces[i],all_layers[i],x,u);base=metrics(tensor(initial))
                best=dict(peak=max(m['gram'] for m in base),z=np.zeros(layer.c.size),metrics=base);serial=0
                def objective(z,track=True):
                    nonlocal serial
                    layer.c[:]=z.reshape(layer.c.shape)*layer.box;C=layer.c*np.array([1.,PER])
                    shift=B@C;J=np.stack((Bx@C,Bu@C),axis=1);J[:,0,0]+=1;J[:,1,1]+=1
                    F=compose(surfaces[i],all_layers[i],x+shift[:,0],u+shift[:,1])
                    T=J@F['T'];I=T@T.transpose(0,2,1)
                    lam,V=np.linalg.eigh(Li@I@Li.transpose(0,2,1))
                    if lam.min()<=0:raise ArithmeticError('Actual metric loses positivity')
                    e=lam-1;v=np.concatenate((e.ravel(),-e.ravel()))
                    logZ=logsumexp(beta*v);w=np.exp(beta*v-logZ)
                    w=(w[:e.size]-w[e.size:]).reshape(e.shape)
                    U=Li.transpose(0,2,1)@V;Q=(U*w[:,None,:])@U.transpose(0,2,1);P=2*Q@T
                    gJ=np.einsum('nrk,nak->nra',P,F['T'])
                    gq=np.einsum('nrk,nrb,nbak->na',P,J,F['acc'])
                    grad=np.column_stack([B.T@gq[:,a]+Bx.T@gJ[:,0,a]+Bu.T@gJ[:,1,a] for a in (0,1)])
                    grad*=np.array([1.,PER]);grad*=layer.box
                    ms=metrics(I);peak=max(a['gram'] for a in ms)
                    if track and peak<best['peak']:
                        best.update(peak=peak,z=z.copy(),metrics=ms)
                        np.savez_compressed(out/f'best-layer-{i}-{stage}.npz',coeff=layer.c,knots=layer.k,
                            angular=layer.na,entry_bound=layer.entry_bound,reference=refhash)
                    if serial%5==0:emit('objective',dict(frame=i,stage=stage,evaluation=serial,
                        peak=peak,best=best['peak'],gradient_norm=float(np.linalg.norm(grad)),
                        purpose='optimize' if track else 'chain_derivative'))
                    serial+=1
                    return float((logZ-np.log(len(v)))/beta),grad.ravel()
                if i==1 and stage==0:
                    z=.07*np.sin(np.arange(layer.c.size)*.173+.41);v,g=objective(z,False);d=g/np.linalg.norm(g);fdrows=[]
                    for h in op['gradient_steps']:
                        vp,_=objective(z+h*d,False);vm,_=objective(z-h*d,False)
                        fd=(vp-vm)/(2*h);an=float(g@d);rel=abs(fd-an)/max(1e-12,abs(fd),abs(an))
                        fdrows.append(dict(step=h,analytic=an,finite_difference=fd,relative=rel))
                    emit('gradient',dict(frame=i,values=fdrows))
                    if min(r['relative'] for r in fdrows)>2e-4:raise ArithmeticError('True composed two-jet derivative failed')
                result=minimize(objective,np.zeros(layer.c.size),method='L-BFGS-B',jac=True,
                    bounds=[(-1.,1.)]*layer.c.size,options=dict(maxiter=op['iterations'],
                    maxfun=op['function_limit'],maxls=20,ftol=1e-12,gtol=2e-9,maxcor=12))
                improved=best['peak']<max(m['gram'] for m in base)-1e-9
                layer.c[:]=best['z'].reshape(layer.c.shape)*layer.box if improved else 0.
                cert=layer.certificate();all_layers[i].append(layer)
                np.savez_compressed(out/f'accepted-layer-{i}-{stage}.npz',coeff=layer.c,knots=layer.k,
                    angular=layer.na,entry_bound=layer.entry_bound,reference=refhash)
                emit('accepted',dict(frame=i,stage=stage,beta=beta,iterations=int(result.nit),
                    evaluations=int(result.nfev),solver_success=bool(result.success),message=str(result.message),
                    baseline=base,selected=best['metrics'] if improved else base,improved=improved,certificate=cert))
        for l,layout in enumerate(op['independent']):
            xx,uu=cap.joint.layout(*layout);qx=xx.ravel();qu=uu.ravel()
            ref=compose(surfaces[0],[],qx,qu);GG=tensor(ref)
            for i in range(len(surfaces)):
                old=compose(surfaces[i],[],qx,qu);new=compose(surfaces[i],all_layers[i],qx,qu)
                K=curvature(new);met=metric(GG,tensor(new));initial_met=metric(GG,tensor(old))
                W=pack(new).reshape((6,)+xx.shape+(3,))
                area=float(cap.op.prior.area(W,xx))
                np.savez_compressed(out/f'independent-{l}-{i}.npz',x=xx,u=uu,W=W,G=tensor(new).reshape(xx.shape+(2,2)),
                    reference_G=GG.reshape(xx.shape+(2,2)),q=new['q'],angle=new['a'],J=new['J'],curvature=K)
                emit('independent',dict(frame=i,time=cfg['recut_disks']['times'][i],layout=layout,
                    baseline=initial_met,selected=met,area=area,curvature_peak=float(np.max(abs(K))),
                    points=len(qx),minimum_map_determinant=float(np.linalg.det(new['J']).min()),reference=refhash))
        controls=np.zeros((len(surfaces),len(op['inverse_temperatures']),all_layers[1][0].size,2))
        for i in range(1,len(surfaces)):
            for j,L in enumerate(all_layers[i]):controls[i,j]=L.c
        np.savez_compressed(out/'nine-frame-material-family.npz',coeff=controls,knots=op['knots'],
            angular=op['angular'],entry_bound=op['derivative_entry_bound'],times=cfg['recut_disks']['times'],reference=refhash)
        book['status']='complete'
        emit('complete',dict(reference=refhash,counts=counters,scientific_wall_ns=time.perf_counter_ns()-start,
            coordinate_extension='Adjacent coefficients joined by 10v^3-15v^4+6v^5; convex coefficient boxes hold for all time.',
            coordinate_claim_only=True,physical_images_unchanged=True,common_metric_tolerance_met=False,
            files=[dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
                   for p in sorted(out.glob('*.npz'))]))
    except BaseException as e:
        book['status']='partial';emit('failure',dict(error=repr(e),scientific_wall_ns=time.perf_counter_ns()-start));raise
if __name__=='__main__':main()
