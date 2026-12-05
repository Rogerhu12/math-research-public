"""Optimize true full material tensors on five fixed retained area-shaped physical spheres.

No old spatial/area direction or meridian equation is solved.  Every new layer
has a global derivative certificate in (x,u/(2*pi)), independent of the mesh.
"""
import hashlib,json,sys,time
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.optimize import minimize
from scipy.special import logsumexp
import r939_close_the_five_physical_bridge_areas_in_two_actual_curvature_budgets_and_register_the_accepted_surfaces_by_full_positive_area_coordinates as parent

model=parent.prior
old=parent.old
mix=parent.mix
PER=2*np.pi

class Layer(old.graded.GradedField):
    def __init__(self,knots,angular,entry_bound):
        super().__init__(old.flow.Field(8,8),knots,angular)
        self.entry_bound=float(entry_bound)
        denom=self.k[4:self.nr+3]-self.k[1:self.nr]
        # Control j enters the two adjacent derivative coefficients.
        cap=np.array([min(denom[j-1],denom[j])*entry_bound/6 for j in range(3,self.nr-3)])
        cap=np.minimum(cap,entry_bound/(2*self.na))
        self.box=np.repeat(cap,self.na)[:,None]*np.ones((1,2))

    def tensor_basis(self,x,u):
        X=np.clip(x,self.k[3],self.k[-4])
        live=(x>self.k[3])&(x<self.k[-4])
        R=[self.rad(X,nu=k)[:,3:-3]*live[:,None] for k in range(3)]
        t=(u%PER)*self.na/PER
        j=np.floor(t).astype(int);v=t-j
        Q,Q1=old.flow.cardinal(v)
        Q1*=self.na/PER
        Q2=np.column_stack((1-v,3*v-2,1-3*v,v))*(self.na/PER)**2
        ii,jj=np.nonzero((R[0]!=0)|(R[1]!=0)|(R[2]!=0))
        ids=(jj[:,None]*self.na+(j[ii,None]+np.arange(-1,3))%self.na).ravel()
        rows=np.repeat(ii,4)
        def mat(a,b):
            return sparse.csr_matrix(((a[ii,jj,None]*b[ii]).ravel(),(rows,ids)),
                                     shape=(len(x),self.size))
        return tuple(mat(R[a],b) for a,b in ((0,Q),(1,Q),(0,Q1),(2,Q),(1,Q1),(0,Q2)))

    def jet(self,x,u):
        B,Bx,Bu,Bxx,Bxu,Buu=self.tensor_basis(x,u)
        c=self.c*np.array([1.,PER])
        v=B@c
        J=np.stack((Bx@c,Bu@c),axis=1)
        J[:,0,0]+=1.;J[:,1,1]+=1.
        H=np.stack((Bxx@c,Bxu@c,Bxu@c,Buu@c),axis=1).reshape(-1,2,2,2)
        return x+v[:,0],u+v[:,1],J,H

    def certificate(self):
        bound=self.norm_bound()
        if np.any(abs(self.c)>self.box*(1+2e-14)):raise ArithmeticError('Control escaped the global coefficient box')
        C=np.zeros((self.nr,self.na,2));C[3:-3]=self.c.reshape(self.nr-6,self.na,2)
        exact=np.empty(C.shape,dtype=object)
        for ix in np.ndindex(C.shape):exact[ix]=Fraction.from_float(float(C[ix]))
        knots=[Fraction.from_float(float(v)) for v in self.k]
        maxima=[]
        for axis in (0,1):
            maxima.append(max(abs(3*(exact[j+1,k,axis]-exact[j,k,axis])/(knots[j+4]-knots[j+1]))
                              for j in range(self.nr-1) for k in range(self.na)))
        for axis in (0,1):
            maxima.append(max(self.na*abs(exact[j,k,axis]-exact[j,(k-1)%self.na,axis])
                              for j in range(self.nr) for k in range(self.na)))
        square=sum(v*v for v in maxima)
        ceiling=Fraction(69,100)
        if square>=ceiling*ceiling:raise ArithmeticError('Exact global derivative bound failed')
        return dict(normalized_derivative_bound=bound,
                    exact_squared_bound_numerator=str(square.numerator),
                    exact_squared_bound_denominator=str(square.denominator),
                    norm_ceiling_numerator=69,norm_ceiling_denominator=100,
                    determinant_lower_numerator=961,determinant_lower_denominator=10000,
                    hard_identity=[float(self.k[3]),float(self.k[-4])])

def compose(surface,layers,x,u,second=True):
    q=x.copy();a=u.copy()
    J=np.broadcast_to(np.eye(2),(len(x),2,2)).copy()
    H=np.zeros((len(x),2,2,2))
    for f in reversed(layers):
        q,a,D,E=f.jet(q,a)
        if second:
            H=np.einsum('nri,nsj,nijk->nrsk',J,J,E)+np.einsum('nrsj,njk->nrsk',H,D)
        J=J@D
    F=surface.eval(q,a,second)
    T=F['frame']
    A=(np.einsum('nri,nsj,nijk->nrsk',J,J,F['acc'])+
       np.einsum('nrsj,njk->nrsk',H,T)) if second else None
    return dict(X=F['X'],T=J@T,acc=A,N=F['N'],K=F['K'],q=q,a=a,J=J)

def tensor(F):
    return F['T']@F['T'].transpose(0,2,1)

def scalar(value):
    if isinstance(value,np.ndarray):return value.tolist()
    if isinstance(value,np.generic):return value.item()
    raise TypeError(type(value).__name__)

def restore(cfg,folder,emit):
    op=dict(cfg['outer'],**cfg['transport'])
    bodies=[];first_density=None;definitions=[]
    for i in range(5):
        w,body,prev,hard=model.restore(folder,i,cfg,op)
        with np.load(folder/f'meridian-map-{i}.npz') as m:
            if not np.array_equal(prev.c,m['previous']):raise ArithmeticError('Saved preceding material controls differ')
            basis=model.clock.Basis(np.unique(m['knots'])[1:-1],m['cut'])
            density=model.clock.Density(basis,m['coeff'])
            if first_density is None:first_density=density
            transport=model.clock.Transport(first_density,density,float(m['amplitude']))
        with np.load(folder/f'new-outer-and-material-{i}.npz') as m:
            if not np.array_equal(w.inner.weights,m['parent_weights']):raise ArithmeticError('Changed spatial parent')
            f=model.blank(cfg);f.c[:]=m['labels']
        with np.load(folder/f'area-equation-{i}.npz') as m:
            shape=m['shape'];d=m['direction'].reshape(shape.shape)
            error=float(np.max(abs(m['parent']+m['amplitude']*d-shape)))
            if error>5e-14:raise ArithmeticError('Area-shaped coefficients do not reconstruct')
            w.delta=shape
        surface=parent.Registered(mix.Surface(body,prev,transport),f)
        bodies.append(surface)
        definition=dict(frame=i,time=i/4,physical_shape_sha256=hashlib.sha256(w.co.tobytes()).hexdigest(),
                        original_material_sha256=hashlib.sha256(f.c.tobytes()).hexdigest(),
                        reconstruction_error=error,previous_material_global_bound=f.norm_bound())
        definitions.append(definition);emit('restored',definition)
    return bodies,definitions

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder=Path(sys.argv[2]);out=Path(sys.argv[3])
    out.mkdir(exist_ok=True);op=cfg['pure_material'];start=time.perf_counter_ns();book={'rows':[]}
    counters=dict(actual_surface_six_jet_calls=0,actual_surface_six_jet_points=0,
                  repeated_physical_directions=0,repeated_area_roots=0,repeated_meridian_solves=0)
    def emit(tag,row):
        book['rows'].append(dict(kind=tag,**row))
        raw=json.dumps(book,default=scalar,allow_nan=False)
        (out/'summary.tmp').write_text(raw+'\n');(out/'summary.tmp').replace(out/'summary.json')
        print('FIVE_FIXED_SPECTRUM',tag,json.dumps(row,default=scalar,allow_nan=False),flush=True)
    surfaces,definitions=restore(cfg,folder,emit)
    def actual(i,layers,x,u):
        F=compose(surfaces[i],layers,x,u,True)
        counters['actual_surface_six_jet_calls']+=1;counters['actual_surface_six_jet_points']+=len(x)
        return F
    grids=[old.compare.old.layout(*a) for a in op['working']]
    x=np.concatenate([a[0] for a in grids]);u=np.concatenate([a[1] for a in grids])
    boundaries=np.cumsum([0]+[len(a[0]) for a in grids])
    F0=actual(0,[],x,u);G=tensor(F0)
    definition=dict(physical_frame=definitions[0],input_members=cfg['restore'],
                    source_dependencies=cfg['dependency_blobs'],reference='actual_registered_frame_zero',
                    physical_frames_and_original_labels_are_fixed=True)
    refhash=hashlib.sha256(json.dumps(definition,sort_keys=True).encode()).hexdigest()
    book['reference_definition']=definition;book['reference_definition_sha256']=refhash
    np.savez_compressed(out/'fixed-reference-work.npz',x=x,u=u,I=G,X=F0['X'],T=F0['T'],acc=F0['acc'])
    Li=np.linalg.inv(np.linalg.cholesky(G))
    all_layers=[[] for _ in range(5)]
    def measurements(F):
        I=tensor(F)
        return [model.measure(G[a:b],I[a:b]) for a,b in zip(boundaries[:-1],boundaries[1:])]
    for i in range(1,5):
        native=actual(i,[],x,u);native_metrics=measurements(native)
        np.savez_compressed(out/f'native-work-{i}.npz',x=x,u=u,I=tensor(native),X=native['X'],
                            T=native['T'],acc=native['acc'],N=native['N'],K=native['K'])
        emit('native',dict(frame=i,metrics=native_metrics,reference=refhash))
        for stage,beta in enumerate(op['inverse_temperatures']):
            layer=Layer(op['knots'],op['angular'],op['derivative_entry_bound'])
            B,Bx,Bu,*_=layer.tensor_basis(x,u)
            original=native if stage==0 else actual(i,all_layers[i],x,u);baseline=measurements(original)
            best={'peak':max(m['gram'] for m in baseline),'z':np.zeros(layer.c.size),
                  'evaluation':-1,'metrics':baseline}
            serial=0
            def objective(z,track=True):
                nonlocal serial
                layer.c[:]=z.reshape(layer.c.shape)*layer.box
                shift=B@(layer.c*np.array([1.,PER]))
                J=np.stack((Bx@(layer.c*np.array([1.,PER])),Bu@(layer.c*np.array([1.,PER]))),axis=1)
                J[:,0,0]+=1;J[:,1,1]+=1
                F=actual(i,all_layers[i],x+shift[:,0],u+shift[:,1])
                T=J@F['T'];I=T@T.transpose(0,2,1)
                lam,V=np.linalg.eigh(Li@I@Li.transpose(0,2,1))
                if lam.min()<=0:raise ArithmeticError('Actual metric loses positivity')
                e=lam-1.;v=np.concatenate((e.ravel(),-e.ravel()))
                logZ=logsumexp(beta*v);weights=np.exp(beta*v-logZ)
                weights=(weights[:e.size]-weights[e.size:]).reshape(e.shape)
                U=Li.transpose(0,2,1)@V
                W=(U*weights[:,None,:])@U.transpose(0,2,1)
                gradT=2*W@T
                gradJ=np.einsum('nrk,nak->nra',gradT,F['T'])
                gradq=np.einsum('nrk,nrb,nbak->na',gradT,J,F['acc'])
                grad=np.column_stack([B.T@gradq[:,a]+Bx.T@gradJ[:,0,a]+Bu.T@gradJ[:,1,a] for a in (0,1)])
                grad*=np.array([1.,PER]);grad*=layer.box
                metrics=[model.measure(G[a:b],I[a:b]) for a,b in zip(boundaries[:-1],boundaries[1:])]
                peak=max(m['gram'] for m in metrics)
                if track and peak<best['peak']:
                    best.update(peak=peak,z=z.copy(),evaluation=serial,metrics=metrics)
                    np.savez_compressed(out/f'best-layer-{i}-{stage}.npz',coeff=layer.c,knots=layer.k,
                         angular=layer.na,entry_bound=layer.entry_bound,reference=refhash)
                if serial%5==0:emit('objective',dict(frame=i,stage=stage,evaluation=serial,peak=peak,
                    smooth=float((logZ-np.log(len(v)))/beta),best=best['peak'],gradient_norm=np.linalg.norm(grad),purpose='optimization' if track else 'gradient_check'))
                serial+=1
                return float((logZ-np.log(len(v)))/beta),grad.ravel()
            if i==2 and stage==0:
                z=.07*np.sin(np.arange(layer.c.size)*.173+.41);value,g=objective(z,False)
                d=g/np.linalg.norm(g);h=op['gradient_step']
                fp,_=objective(z+h*d,False);fm,_=objective(z-h*d,False)
                fd=(fp-fm)/(2*h);an=float(g@d);relative=abs(fd-an)/max(1e-12,abs(fd),abs(an))
                emit('gradient',dict(step=h,analytic=an,finite_difference=fd,relative=relative))
                if abs(fd-an)>1e-7 and relative>1e-4:raise ArithmeticError('Actual complete material derivative fails')
                best.update(peak=max(m['gram'] for m in baseline),z=np.zeros(layer.c.size),evaluation=-1,metrics=baseline)
            result=minimize(objective,np.zeros(layer.c.size),method='L-BFGS-B',jac=True,
                 bounds=[(-1.,1.)]*layer.c.size,
                 options=dict(maxiter=op['iterations'],maxfun=op['function_limit'],maxls=20,
                              ftol=1e-12,gtol=2e-9,maxcor=12))
            layer.c[:]=best['z'].reshape(layer.c.shape)*layer.box
            cert=layer.certificate()
            improved=best['peak']<max(m['gram'] for m in baseline)-1e-9
            if not improved:layer.c[:]=0
            all_layers[i].append(layer)
            np.savez_compressed(out/f'accepted-layer-{i}-{stage}.npz',coeff=layer.c,knots=layer.k,
                  angular=layer.na,entry_bound=layer.entry_bound,reference=refhash)
            emit('accepted',dict(frame=i,stage=stage,beta=beta,success=bool(result.success),
                 message=str(result.message),iterations=result.nit,function_evaluations=result.nfev,
                 baseline=baseline,selected=best['metrics'] if improved else baseline,
                 improved=improved,certificate=cert,reference=refhash))
    for l,layout in enumerate(op['independent']):
        xx,uu=old.compare.old.layout(*layout)
        ref=actual(0,[],xx,uu);GG=tensor(ref)
        for i in range(5):
            before=actual(i,[],xx,uu);after=actual(i,all_layers[i],xx,uu)
            I=tensor(after);met=model.measure(GG,I);base=model.measure(GG,tensor(before))
            np.savez_compressed(out/f'independent-{l}-{i}.npz',x=xx,u=uu,I=I,reference_I=GG,
                 X=after['X'],T=after['T'],acc=after['acc'],N=after['N'],K=after['K'],
                 material_q=after['q'],material_u=after['a'],new_map_J=after['J'])
            emit('independent',dict(frame=i,time=i/4,layout=layout,native=base,selected=met,
                 point_count=len(xx),minimum_new_map_determinant=np.linalg.det(after['J']).min(),
                 reference=refhash))
    knots=np.asarray(op['knots']);controls=np.zeros((5,len(op['inverse_temperatures']),all_layers[1][0].size,2))
    for i in range(1,5):
        for j,f in enumerate(all_layers[i]):controls[i,j]=f.c
    np.savez_compressed(out/'five-frame-material-family.npz',coeff=controls,knots=knots,angular=op['angular'],
         entry_bound=op['derivative_entry_bound'],times=np.arange(5)/4,reference=refhash)
    emit('complete',dict(reference=refhash,counts=counters,scientific_wall_ns=time.perf_counter_ns()-start,
         time_extension='At each stage interpolate adjacent nodal controls by 10v^3-15v^4+6v^5; zero first and second derivatives at time joins. Convexity preserves the same coefficient boxes for all time.',
         physical_images_unchanged=True,common_metric_tolerance_met=False,
         files=[dict(name=f.name,bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest()) for f in sorted(out.glob('*.npz'))]))
if __name__=='__main__':main()
