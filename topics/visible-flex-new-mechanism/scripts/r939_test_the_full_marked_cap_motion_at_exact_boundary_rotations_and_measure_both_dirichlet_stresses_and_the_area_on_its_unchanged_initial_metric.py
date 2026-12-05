"""Use exact marked boundary rotations on one continuous spindle motion and its retained initial quadrature."""
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.linalg import eigh
from scipy.optimize import brentq
import r939_compare_true_initial_annular_dirichlet_energies_under_the_simultaneous_hard_circle_rotations_forced_by_two_spatial_mirrors as dn
import r939_change_the_complete_marked_spindle_cap_anisotropy_by_a_globally_invertible_triangular_map_of_space_and_differentiate_its_full_two_jet as cap


def scalar(value):
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, np.generic):
        return value.item()
    raise TypeError(type(value).__name__)


def symmetric(a):
    return (a+a.T)/2


def ease(t):
    return t**3*(10+t*(-15+6*t))


class Mesh:
    def __init__(self, archive, config):
        self.d=archive
        self.P=archive['hard_trace']
        self.na=len(self.P)//2
        self.n=len(archive['radial_grid'])*self.na
        self.tri=archive['triangle']
        self.grad=archive['gradient']
        self.w=archive['weights']
        self.area=archive['area']
        self.nq=len(self.w)//len(self.area)
        if not np.allclose(self.w.reshape(-1,self.nq),self.area[:,None]/self.nq,rtol=3e-14,atol=0):
            raise ValueError('The archived equal local quadrature weights differ')
        self.U0=archive['upper']
        self.L0=archive['lower']
        self.gp=self.gradient(archive['primal'])
        self.gs=self.gradient(archive['stream'])
        self.gs[:,1]+=archive['flux']
        model=cap.Replacement(config['S'],config['initial_h'],config['cut'],config['H'],0.,
                              config['h_range'],config['shape_window'],config['open_pad'])
        old=dict(X=archive['X'],T=archive['physical_T'],acc=archive['physical_acc'],N=archive['N'])
        self.chart=model.bind(old)
        self.h0=model.h0
        self.window=config['world_window']
        self.J=archive['physical_J']
        self.rows=np.repeat(self.tri,3,axis=1).ravel()
        self.cols=np.tile(self.tri,(1,3)).ravel()
        g=archive['G']
        initial_density=np.sqrt(np.linalg.det(g))
        self.area0=self.w@initial_density
        self.initial_A=(initial_density[:,None,None]*np.linalg.inv(g)).reshape(-1,self.nq,2,2).mean(axis=1)
        self.origincheck=float(abs(g-(self.J@old['T'])@(self.J@old['T']).transpose(0,2,1)).max())
        if self.origincheck>2e-11:
            raise ArithmeticError('The saved physical and material tangent frames disagree')

    def gradient(self, array):
        return np.einsum('tki,tkm->tim',self.grad,array[self.tri],optimize=True)

    def rotate(self, step):
        # On the original physical chart the new boundary datum at eta is p(eta-delta).
        if self.na%64:
            raise ValueError('The hard polygon does not retain the original 64 marked vertices')
        n=step*(self.na//64)
        P=np.concatenate([np.roll(edge,n,axis=0) for edge in np.split(self.P,2)])
        R=np.linalg.lstsq(self.P,P,rcond=None)[0]
        gap=float(abs(P-self.P@R).max())
        if gap>2e-12:
            raise ArithmeticError('This hard material rotation leaves the nine-dimensional trace space')
        return P,R,gap

    def geometry(self, s, endpoint, variations=False):
        h=self.h0+s*(endpoint[0]-self.h0)
        lift=s*endpoint[1]
        if variations:
            F,Fh=self.chart.read(h,True)
        else:
            F=self.chart.read(h)
        x,y,z=cap.coordinates(F)
        w,wp=cap.gate(z,*self.window)
        Y=cap.form(cap.unpack((x,y,z+lift*w)),F)
        T=self.J@Y['T']
        G=T@T.transpose(0,2,1)
        d=np.sqrt(np.linalg.det(G)); inv=np.linalg.inv(G)
        A=(d[:,None,None]*inv).reshape(-1,self.nq,2,2).mean(axis=1)
        result=dict(X=Y['X'],T=T,G=G,d=d,inv=inv,A=A,area=float(self.w@d),
                    II=self.J@Y['II']@self.J.transpose(0,2,1),N=Y['N'],K=Y['K'])
        if variations:
            dx,dy,dz=cap.coordinates(Fh)
            delta_h=cap.unpack((s*dx,s*dy,s*(dz+lift*wp*dz)))
            Tlift=np.zeros_like(F['T']);Tlift[:,:,2]=s*w.a[1:3].T
            result['dT']=np.stack((self.J@delta_h['T'],self.J@Tlift))
        return result

    def update(self,g,A):
        return np.einsum('t,tim,tik,tkn->mn',self.area,g,A,g,optimize=True)

    def trials(self,A,R):
        da=A-self.initial_A
        return (symmetric(R.T@(self.U0+self.update(self.gp,da))@R),
                symmetric(R.T@(self.L0-self.update(self.gs,da))@R))

    def solve(self,A,P):
        local=self.area[:,None,None]*np.einsum('tki,tij,tlj->tkl',self.grad,A,self.grad,optimize=True)
        stiffness=sparse.coo_matrix((local.ravel(),(self.rows,self.cols)),shape=(self.n,self.n)).tocsc()
        c=np.zeros(self.n)
        np.add.at(c,self.tri.ravel(),(self.area[:,None]*np.einsum('tki,ti->tk',self.grad,A[:,:,1])).ravel())
        return dn.solve(stiffness,c,self.area@A[:,1,1],P,self.na)

    def spectral(self,U,L):
        forward=eigh(L,self.U0)
        reverse=eigh(self.L0,U)
        return [(float(e[-1]),v[:,-1],float(e[-1]-e[-2])) for e,v in (forward,reverse)]

    def stress(self,Y,gradient,coefficient):
        g=np.repeat(gradient,self.nq,axis=0)
        p=np.einsum('nij,nj->ni',Y['inv'],g)
        norm=np.einsum('ni,ni->n',p,g)
        Q=(coefficient*.5*self.w*Y['d'])[:,None,None]*(norm[:,None,None]*Y['inv']-2*p[:,:,None]*p[:,None,:])
        load=2*np.einsum('nij,nij->n',Q,Y['II'])
        param=np.einsum('nij,knij->k',2*Q@Y['T'],Y['dT'],optimize=True)
        return Q,load,param


def read_level(path,label,config,endpoint,out,emit):
    with np.load(path) as saved:
        archive={k:saved[k] for k in saved.files}
    mesh=Mesh(archive,config)
    stages=[]
    zero=mesh.geometry(0.,endpoint)
    err=float(abs(zero['G']-archive['G']).max())
    if err>3e-11:
        raise ArithmeticError(f'The no-motion transformation changed the initial Gram by {err}')
    emit('initial',dict(level=label,source=path.name,points=len(mesh.w),area=mesh.area0,
         physical_to_saved_gram=mesh.origincheck,initial_transform_gram=err))
    del zero
    for j in range(1,17):
        s=j/16
        P,R,phase_error=mesh.rotate(j)
        Y=mesh.geometry(s,endpoint)
        U,L=mesh.trials(Y['A'],R)
        test=mesh.spectral(U,L)
        row=dict(step=j,time=brentq(lambda t:ease(t)-s,0,1),level=label,
                 trace_reproduction=phase_error,area=Y['area'],area_ratio=Y['area']/mesh.area0,
                 forward=test[0][0],reverse=test[1][0],sample_k=float(abs(Y['K']).max()))
        stages.append(row)
        np.savez_compressed(out/f'fixed-traces-{label}-{j}.npz',upper=U,lower=L,
                            rotation=R,hard_trace=P,area=Y['area'],time=row['time'])
        emit('retained_witness',row)
    # Select the strongest retained feasible fields and one well-separated earlier time.
    jmax=max(stages,key=lambda v:max(v['forward'],v['reverse']))['step']
    earlier=max([v for v in stages if abs(v['step']-jmax)>=4 and v['step']<16],
                key=lambda v:max(v['forward'],v['reverse']))['step']
    for j in sorted({jmax,earlier,16}):
        s=j/16
        P,R,_=mesh.rotate(j)
        Y=mesh.geometry(s,endpoint,True)
        U,L,pot,stream,flux,algebra=mesh.solve(Y['A'],P)
        upper,lower=mesh.trials(Y['A'],R)
        weakening=max(float(eigh(U-upper,eigvals_only=True)[-1]),float(eigh(lower-L,eigvals_only=True)[-1]))
        if weakening>2e-8:
            raise ArithmeticError('Optimized fields disagree with the retained feasible spaces')
        results=mesh.spectral(U,L)
        np.savez_compressed(out/f'optimized-{label}-{j}.npz',upper=U,lower=L,primal=pot,stream=stream,
            flux=flux,hard_trace=P,rotation=R,X=Y['X'],T=Y['T'],N=Y['N'],G=Y['G'],II=Y['II'],K=Y['K'],
            time=stages[j-1]['time'],**{k:archive[k] for k in ('x','u','triangle','gradient','radial_grid','area','weights','barycentric')})
        gpr=mesh.gradient(pot); gdu=mesh.gradient(stream);gdu[:,1]+=flux
        area_param=np.einsum('nij,knij->k',(mesh.w*Y['d'])[:,None,None]*(Y['inv']@Y['T']),Y['dT'],optimize=True)
        records=[]
        for order,(ratio,v,gap) in enumerate(results):
            g=(gdu if order==0 else gpr)@v
            Q,load,params=mesh.stress(Y,g,-1. if order==0 else -ratio)
            np.savez_compressed(out/f'physical-stress-{label}-{j}-{order}.npz',
                 Q=Q,normal=load,coefficient_derivatives=params,v=v,ratio=ratio,area_derivatives=area_param)
            records.append(dict(ratio=ratio,top_gap=gap,parameters=params,normal_L1=float(abs(load).sum())))
        fd={}
        if j==16:
            direction=np.array([.38,-.61]);eps=1.5e-5
            new=[mesh.geometry(s,endpoint+n*eps*direction) for n in (1,2)]
            delta=(-3*Y['A']+4*new[0]['A']-new[1]['A'])/(2*eps)
            fd['area']=abs((-3*Y['area']+4*new[0]['area']-new[1]['area'])/(2*eps)-area_param@direction)
            for order,(ratio,v,gap) in enumerate(results):
                grad=((gdu if order==0 else gpr)@v)[:,:,None]
                frozen=mesh.update(grad,delta)[0,0]*(-1. if order==0 else -ratio)
                fd[str(order)]=abs(frozen-records[order]['parameters']@direction)
            if max(fd.values())>8e-6:
                raise ArithmeticError(f'Fixed-field physical area or energy derivative failed: {fd}')
        emit('optimized',dict(level=label,step=j,time=stages[j-1]['time'],area_ratio=Y['area']/mesh.area0,
            area_parameters=area_param,orders=records,finite_difference_errors=fd,largest_trial_gap_violation=weakening,
            primal_residual=algebra['primal_free_residual'],period_schur=algebra['flux_period_schur']))
    return dict(peak_area=max(abs(v['area_ratio']-1) for v in stages),
                peak_retained=max(max(v['forward'],v['reverse']) for v in stages))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    records=[]
    def emit(kind,data):
        records.append(dict(kind=kind,**data))
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(dict(rows=records),default=scalar,allow_nan=False))
        tmp.replace(out/'summary.json')
        print('WHOLE_SPINDLE_BOUNDARY',kind,json.dumps(data,default=scalar,allow_nan=False),flush=True)
    start=time.perf_counter()
    with np.load(folder/'whole-interval-tangent-screened-polar-definition.npz') as d:
        endpoint=np.array([float(d['h']),float(d['lift'])])
        if abs(float(d['phase'])-np.pi/2)>1e-14 or abs(float(d['yaw']))>1e-14:
            raise ValueError('The physical yaw or the relative material boundary rotation has changed')
    summaries=[read_level(folder/f'bounded-reference-{lev}-mesh-0.npz',lev,cfg['single_movie'],endpoint,out,emit)
               for lev in ('coarse','fine')]
    files=[dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
           for p in sorted(out.glob('*.npz'))]
    emit('complete',dict(seconds=time.perf_counter()-start,initial_pde_solves=0,
        true_initial_geometric_points_recomputed=0,endpoint=endpoint,levels=summaries,files=files))


if __name__=='__main__':
    main()
