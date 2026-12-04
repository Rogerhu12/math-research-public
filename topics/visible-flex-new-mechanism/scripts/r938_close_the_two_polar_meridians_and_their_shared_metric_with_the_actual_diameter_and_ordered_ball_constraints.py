"""Select actual unit-speed polar meridians, one intrinsic radius and a world reach scale in the same finite problem."""
import functools
import hashlib
import json
import sys
import time
import traceback
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
import r938_close_both_real_polar_axis_positions_before_solving_the_two_shared_metric_moments as frames

# The quarter-frame reference uses the same constant 32-node rule at every station and trial.
frames.gauss = functools.lru_cache(maxsize=8)(frames.gauss)
sp = frames.d.old.spatial


def plain(x):
    if isinstance(x,dict):
        return {k:plain(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):
        return [plain(v) for v in x]
    if isinstance(x,np.ndarray):
        return plain(x.tolist())
    if isinstance(x,np.generic):
        return x.item()
    return x


def tables(knots,x):
    """Linear hats and their first and second integrals on normalized physical arclength."""
    x=np.asarray(x)
    width=np.diff(knots)
    y=np.clip(x[:,None]-knots[:-1],0,width)
    after=np.maximum(x[:,None]-knots[1:],0)
    linear=y/width
    hat=np.zeros((len(x),len(knots)))
    k=np.clip(np.searchsorted(knots,x,side='right')-1,0,len(knots)-2)
    hat[np.arange(len(x)),k]=1-linear[np.arange(len(x)),k]
    hat[np.arange(len(x)),k+1]=linear[np.arange(len(x)),k]
    mass=np.zeros_like(hat);first=np.zeros_like(hat)
    mass[:,:-1]+=y-y*y/(2*width)
    mass[:,1:]+=y*y/(2*width)
    first[:,:-1]+=y*y/2-y**3/(6*width)+after*width/2
    first[:,1:]+=y**3/(6*width)+after*width/2
    return hat,mass,first


class Design:
    def __init__(self,knots,old,definition,settings):
        self.k=np.array(knots)
        self.angles=definition['angles'].copy()
        self.Pj=float(definition['Pj']);self.vj=float(definition['vj'])
        self.ell=definition['ell'].copy()
        self.position=np.column_stack((definition['D'][:,0],float(definition['H'])-definition['D'][:,1]))
        self.old=old;self.op=settings
        self.m=len(knots)-4
        if self.m<=0 or not np.all(np.diff(self.k)>0) or self.k[0]!=0 or self.k[-1]!=1:
            raise ValueError('Bad shared physical partition')

    def seed(self):
        old=self.old; sx=old['s']/old['s'][-1]
        # This only seeds new rates. Height, length, reach and both polar rates are free variables.
        H,R,r=self.op['starting_geometry']
        n=np.stack([np.interp(self.k,sx,old['n'][:,i]) for i in range(2)],axis=1)
        rates=np.clip(n,0.002,1/r-.08)
        mu=np.interp(self.k,sx,old['K']*old['P'])
        end=max(.006,min(.27,rates[-2,0],rates[-2,1]*self.ell[1]/self.ell[0]))
        vec=np.r_[H,R,r,rates[0],end,rates[2:-2,0],rates[2:-2,1],np.maximum(.0002,mu[2:-2])]
        bounds=[tuple(b) for b in self.op['geometry_bounds']]+[(.045,4.4)]*2+[(.0008,.4)]+[(.00012,4.5)]*(2*self.m)+[(.000005,7.)]*self.m
        return vec,bounds

    def controls(self,y):
        H,R,r,n0,n1,a=y[:6];m=self.m
        n=np.vstack((np.tile([n0,n1],(2,1)),np.column_stack((y[6:6+m],y[6+m:6+2*m])),
                     [a,a*self.ell[0]/self.ell[1]],[0.,0.]))
        # These four endpoint controls fix smooth polar product and both limiting rim shapes.
        mu=np.r_[0.,R*self.k[1]*n0*n1,y[6+2*m:],self.Pj*self.ell[0]*a,0.]
        return H,R,r,n,mu


class Grid:
    def __init__(self,problem,requested,order,hard):
        self.problem=problem
        self.x=np.unique(np.r_[0.,problem.k,requested,1.])
        self.h,self.I,self.II=tables(problem.k,self.x)
        g,w=frames.gauss(order)
        dx=np.diff(self.x);gaussian=self.x[:-1,None]+dx[:,None]*g
        self.ang=tables(problem.k,gaussian.ravel())[1]
        self.w=dx[:,None]*w;self.order=order
        self.hard=hard
        self.cache=None

    def state(self,y):
        if self.cache is not None and np.array_equal(self.cache[0],y):
            return self.cache[1]
        pr=self.problem;H,R,r,nodes,acc=pr.controls(y)
        nr=self.h@nodes;th=R*self.I@nodes
        thg=(R*self.ang@nodes).reshape(len(self.x)-1,self.order,2)
        w=R*self.w[:,:,None]
        step=np.stack((np.sum(w*np.cos(thg),axis=1),np.sum(w*np.sin(thg),axis=1)),axis=-1)
        pos=np.concatenate((np.zeros((1,2,2)),np.cumsum(step,axis=0)))
        mu=self.h@acc;P=R*self.x-R*R*(self.II@acc);v=1-R*(self.I@acc)
        # Finite trial evaluations outside the positive cone still have to return finite residuals.
        kp=mu[1:]/np.maximum(P[1:],.002*self.x[1:])
        K=np.r_[nr[0].prod(),kp];le=np.zeros_like(nr);le[0]=nr[0,::-1]
        le[1:-1]=K[1:-1,None]/np.maximum(nr[1:-1],1e-11)
        # For an unclosed trial P(1) may differ from the registered Pj.
        le[-1]=pr.ell*pr.Pj/max(P[-1],.002)
        pp=np.maximum(P,.002*self.x)
        quarter=frames.quarter(self.x,pp,v,K,th,pos,1/r)
        target=np.column_stack((pr.position[:,0],H-pr.position[:,1]))
        end=np.r_[th[-1]-pr.angles,(pos[-1]-target).ravel(),P[-1]-pr.Pj,v[-1]+pr.vj]
        sx=np.sin(th);sz=np.cos(th)
        X=[];N=[]
        for j in range(2):
            for sign in [1.,-1.]:
                rad=sign*pos[:,j,0];zero=np.zeros_like(rad);nrad=sign*sx[:,j]
                X.append(np.column_stack((rad if j==0 else zero,rad if j else zero,H-pos[:,j,1])))
                N.append(np.column_stack((nrad if j==0 else zero,nrad if j else zero,sz[:,j])))
        X=np.vstack((*X,self.hard[0]));N=np.vstack((*N,self.hard[1]))
        flip=np.array([1.,1.,-1.]);X=np.vstack((X,X*flip));N=np.vstack((N,N*flip))
        # Horizontal half-turn and height reflection provide the antipodal point of every curved axis.
        # For the fixed finite cloud the origin ball is a sufficient upper bound, even on off-phase grids.
        radius=pos[:,:,0]**2+(H-pos[:,:,1])**2
        state=dict(H=H,R=R,r=r,n=nr,ell=le,mu=mu,K=K,P=P,v=v,angle=th,position=pos,
                   quarter=quarter,end=end,X=X,N=N,radius=radius,nodes=nodes,acc=acc)
        self.cache=(np.copy(y),state)
        return state

    def global_rows(self,z):
        r=z['r'];pr=self.problem
        # Product of cubic Bernstein P and linear n against r*mu on every full subinterval.
        # Nonnegative coefficients suffice for the transverse shape bound, including both endpoint limits.
        ds=z['R']*np.diff(self.x);P=z['P'];v=z['v'];mu=z['mu'];n=z['n']
        cubic=np.stack((P[:-1],P[:-1]+ds*v[:-1]/3,P[1:]-ds*v[1:]/3,P[1:]),axis=1)
        cubic=np.pad(cubic,((0,0),(1,1)))
        t=np.arange(5)[None,:,None]/4
        pn=(1-t)*cubic[:,1:,None]*n[:-1,None,:]+t*cubic[:,:-1,None]*n[1:,None,:]
        rmu=r*((1-t)*mu[:-1,None,None]+t*mu[1:,None,None])
        shape=(rmu-pn)/np.maximum(.03,np.maximum(rmu,pn))
        # A whole unit-speed subarc lies within n_max ds^2/8 of its chord.
        upper=np.maximum(np.sqrt(z['radius'][1:]),np.sqrt(z['radius'][:-1]))+np.maximum(n[1:],n[:-1])*ds[:,None]**2/8
        return np.r_[(r*z['n']-1).ravel(),(r*z['ell']-1).ravel(),shape.ravel(),
            upper.ravel()/(5*r)-1,
            np.max(np.sum(self.hard[0]**2,axis=1))/(25*r*r)-1,
            .002-z['P'][1:]/self.x[1:],z['quarter'].ravel()]

    def contact_scan(self,z,number):
        X=z['X'];N=z['N'];r=z['r'];stretch=self.problem.op['ball_scale_floor']**2
        candidates=[]
        for start in range(0,len(X),32):
            D=X[None,:,:]-X[start:start+32,None,:]
            ss=np.einsum('ijk,ijk->ij',D,D)
            nd=np.einsum('ik,ijk->ij',N[start:start+32],D)
            for sg in [-1,1]:
                val=(2*sg*r*nd-ss)/np.maximum(ss,stretch)
                val[ss<1e-20]=-np.inf
                count=min(number,val.size)
                ids=np.argpartition(val.ravel(),-count)[-count:]
                i,j=np.unravel_index(ids,val.shape)
                candidates.extend((float(val[a,b]),int(a+start),int(b),sg) for a,b in zip(i,j))
        candidates.sort(reverse=True)
        # Curvature at nearly neighboring points is tested separately and many reflected pairs tie.
        unique=[];witnessed=set()
        for val,i,j,sg in candidates:
            xyz=lambda k:tuple(np.round(abs(X[k])/.015).astype(int))
            key=(xyz(i),xyz(j),sg,tuple(np.signbit(X[i]*X[j])))
            if key in witnessed:continue
            witnessed.add(key);unique.append((val,i,j,sg))
            if len(unique)==number:break
        return unique

    def contact_rows(self,z,cuts):
        if not cuts:return np.empty(0)
        ij=np.array(cuts,dtype=int);i,j,sg=ij.T
        D=z['X'][j]-z['X'][i];l2=np.einsum('ij,ij->i',D,D)
        return (2*sg*z['r']*np.einsum('ij,ij->i',z['N'][i],D)-l2)/np.maximum(l2,self.problem.op['ball_scale_floor']**2)

    def read(self,y):
        z=self.state(y);ct=self.contact_scan(z,12)
        cap=float(np.sqrt(max(np.max(z['radius']),np.max(np.sum(self.hard[0]**2,axis=1)))))
        delta=z['R']*(self.x[None,:]-self.x[:,None])
        mask=delta>0.035
        rr=float(np.sqrt(np.max(z['radius'])))/5
        needed=2*rr*np.sin(np.minimum(np.sqrt(1-1e-6)*np.maximum(delta,0)/(2*rr),np.pi/2))
        chord=np.linalg.norm(z['position'][None,:,:,:]-z['position'][:,None,:,:],axis=-1)
        gaps=np.where(mask[:,:,None],needed[:,:,None]-chord,-np.inf)
        ai,bi,mi=np.unravel_index(np.argmax(gaps),gaps.shape)
        n=len(self.x)
        pq=z['quarter'];idx=np.argmax(pq,axis=1)
        hh=z['radius'];i,j=np.unravel_index(np.argmax(hh),hh.shape)
        return dict(stations=n,height=z['H'],length=z['R'],reach=z['r'],curvature_limit=1/z['r'],
                    actual_largest_n=np.max(z['n'],axis=0),actual_largest_ell=np.max(z['ell'],axis=0),
                    radius_witness=[self.x[i],int(j),float(np.sqrt(hh[i,j]))],diameter_enclosure=[2*float(np.sqrt(hh[i,j])),2*cap],
                    radius_over_5r=cap/(5*z['r'])-1,all_ordered_both_sign_ball_max=ct[0][0],worst_contacts=ct[:5],
                    radial_chord_excess_using_observed_diameter=float(gaps[ai,bi,mi]),
                    radial_chord_material_witness=[int(mi),float(self.x[ai]*z['R']),float(self.x[bi]*z['R'])],
                    signed_quarter_max=np.max(pq,axis=1),quarter_peak_fractions=self.x[idx+1],
                    end_errors=z['end'],max_end=float(np.max(abs(z['end']))),min_P_over_x=np.min(z['P'][1:]/self.x[1:]),
                    true_polar_curvature_product_error=z['K'][0]-z['n'][0].prod(),
                    terminal_shape_errors=z['ell'][-1]-self.problem.ell,
                    worst_sampled_physical_gate=max(max(self.global_rows(z)),ct[0][0],float(gaps[ai,bi,mi])) )


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    op=cfg['operator'];start=time.perf_counter_ns();log=dict(status='entered',accepted=[],history=[],
        repeated_old_radius_or_endpoint_searches=0,repeated_failed_world_extensions=0)
    def save():
        log['inner_ns']=time.perf_counter_ns()-start
        p=out/'summary.tmp';p.write_text(json.dumps(plain(log),allow_nan=False)+'\n');p.replace(out/'summary.json')
    def emit(k,z):print(k,json.dumps(plain(z),allow_nan=False),flush=True)
    def grab(k):
        p=tmp/cfg['input_objects'][k]['name'];q=cfg['input_objects'][k]
        with p.open('rb') as f:assert p.stat().st_size==q['bytes'] and hashlib.file_digest(f,'sha256').hexdigest()==q['sha256']
        with np.load(p,allow_pickle=False) as f:return {k:f[k].copy() for k in f.files}
    def field(name,**kw):
        p=out/name;np.savez_compressed(p,**kw)
        with p.open('rb') as f:return dict(name=name,bytes=p.stat().st_size,sha256=hashlib.file_digest(f,'sha256').hexdigest())
    try:
        save()
        definition=grab('definition');old=grab('selected_held');native=grab('native')
        problem=Design(op['radial_fraction_knots'],old,definition,op)
        # This is the existing complete angular donor. Evaluating the actual ruled collar does not redo its Cauchy evolution.
        ruling=sp.NativeRuling.restore(grab('state'))
        def hard(n):
            u=np.r_[2*np.pi*np.arange(n)/n,0.,np.pi/2]
            points=[native['X'][::max(1,len(native['X'])//n)]]
            normals=[native['N'][::max(1,len(native['N'])//n)]]
            for t in op['open_ruling_stations']:
                w=ruling.rectangle(t,u)[0];nn=np.cross(w[0,1],w[1,0]);nn/=np.linalg.norm(nn,axis=-1,keepdims=True)
                points.append(w[0,0]);normals.append(nn)
                if t==op['open_ruling_stations'][-1]:
                    if np.max(abs(np.column_stack((w[0,0,-2:,0]*[1,0]+w[0,0,-2:,1]*[0,1],w[0,0,-2:,2]))-problem.position))>2e-8:
                        raise ValueError('New position variables address a different hard meridian')
            return np.vstack(points),np.vstack(normals)
        x0,lims=problem.seed()
        degrees=op['grids'];q=degrees[0];work=Grid(problem,np.arange(1,q[0])/q[0],q[1],hard(q[2]))
        base=x0.copy();cutset=set()
        retained=None;best=np.inf;seen=set()
        for stage,cap in enumerate(op['step_limits']):
            zz=work.state(x0);current_rows=work.contact_scan(zz,op['working_pairs'])
            cutset.update((i,j,sg) for _,i,j,sg in current_rows)
            cuts=sorted(cutset)
            def rows(y):
                z=work.state(y)
                return np.r_[work.global_rows(z),work.contact_rows(z,cuts)]
            def eq(v):return work.state(v[:-1])['end']
            def ineq(v):return v[-1]-rows(v[:-1])
            a0=np.r_[x0,max(.001,max(rows(x0))+.001)]
            # All original positions and the eight exact-data target equations are paid at full weight in every solve.
            def obj(v):
                dv=v[:-1]-base
                return v[-1]+op['regularization']*np.mean(dv*dv)
            def objjac(v):
                return np.r_[2*op['regularization']*(v[:-1]-base)/len(base),1.]
            last_j=[None,None]
            def mat(v):
                if last_j[0] is not None and np.array_equal(v,last_j[0]):return last_j[1]
                y=v[:-1];ee=eq(v);gg=rows(y);de=[];dg=[]
                for j,(l,h) in enumerate(lims):
                    dy=2e-7*max(1,abs(y[j]))*(1 if y[j]<(l+h)/2 else -1)
                    e=y.copy();e[j]+=dy
                    de.append((work.state(e)['end']-ee)/dy)
                    dg.append((gg-rows(e))/dy)
                de.append(np.zeros_like(ee));dg.append(np.ones_like(gg))
                last_j[:]=[v.copy(),(np.array(de).T,np.array(dg).T)]
                return last_j[1]
            sls=minimize(obj,a0,jac=objjac,method='SLSQP',bounds=lims+[(-.03,50.)],
                constraints=[dict(type='eq',fun=eq,jac=lambda v:mat(v)[0]),dict(type='ineq',fun=ineq,jac=lambda v:mat(v)[1])],
                options=dict(maxiter=cap,ftol=op['optimizer_tolerance'],disp=False))
            y=sls.x[:-1];rep=work.read(y)
            rank=rep['worst_sampled_physical_gate']+12*rep['max_end']
            fp=hashlib.sha256(y.tobytes()).hexdigest()
            active_at_y=work.contact_scan(work.state(y),op['working_pairs'])
            added=sum((i,j,sg) not in cutset for _,i,j,sg in active_at_y)
            item=dict(stage=stage,iterations=int(sls.nit),success=bool(sls.success),evaluations=int(sls.nfev),
                status=str(sls.message),epigraph=float(sls.x[-1]),work=rep,rank=float(rank),added_pairs=added,
                parameter_sha256=fp,active_pairs=len(cutset),candidate=y)
            log['history'].append(item);emit('GEOMETRY_COUPLED_REAL_POLAR_STAGE',item);save()
            if rank<best:
                best=rank;retained=y.copy()
            if fp in seen or (added==0 and sls.success) or (rep['max_end']<op['terminal_tolerance'] and rep['worst_sampled_physical_gate']<op['gate_tolerance']):
                break
            seen.add(fp)
            if np.max(abs(y-x0))<2e-8 and not added:break
            x0=y
        if retained is None:raise ValueError('No finite joint solve returned')
        y=retained;H,R,r,n,mu=problem.controls(y)
        log['definition']=field('new-world-radius-and-two-shared-length-polar-bending-functions.npz',H=H,R=R,r=r,knots=problem.k,
            n=n,mu=mu,Pj=problem.Pj,vj=problem.vj,ell=problem.ell,angles=problem.angles,hard_position=problem.position,
            actual_variables=y,source_definition=cfg['input_objects']['definition']['sha256'])
        for i,(stations,order,angular,phase) in enumerate(degrees[1:]):
            grid=Grid(problem,np.r_[.0002,.00053,.0014,(np.arange(stations)+phase)/stations],order,hard(angular))
            z=grid.state(y);rep=grid.read(y);rep['archive']=field('new-joint-world-polar-axes-on-independent-layout-%d.npz'%i,
                x=grid.x,s=grid.x*R,theta=z['angle'],n=z['n'],ell=z['ell'],mu=z['mu'],P=z['P'],P_rho=z['v'],K=z['K'],
                pos=z['position'],quarter=z['quarter'],fixed_X=grid.hard[0],fixed_N=grid.hard[1])
            log['accepted'].append(rep);emit('GEOMETRY_COUPLED_REAL_POLAR_HELD',rep);save()
        log['both_finite']=all(z['max_end']<op['terminal_tolerance'] and z['worst_sampled_physical_gate']<op['gate_tolerance'] for z in log['accepted'])
        log['status']='complete';save()
    except BaseException as e:
        log.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
    finally:emit('GEOMETRY_COUPLED_REAL_POLAR_FINAL',dict(status=log['status'],inner_ns=log['inner_ns'],error=log.get('error'),both_finite=log.get('both_finite')))
if __name__=='__main__':main()
