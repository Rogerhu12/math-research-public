#!/usr/bin/env python3
"""One authenticated, small nonlinear SL(2) leaf experiment on the actual signed 2336 shoulder."""
import argparse
import hashlib
import json
from pathlib import Path
import time

import numpy as np
from scipy.integrate import solve_ivp

import r938_local_cubic_fifth_adjoint_on_a_frozen_inverse_shoulder as local

signed = local.signed
ports = signed.ports
I2 = np.eye(2)
SIGNED = '7792413fdebdd140ae59700037e09c299c74bd59092854aececf48df11754d13'
ADJOINT = '612d49dd03ac6cb44840447460846c1154f024c89144909180a09d3e2def9b99'
STATE = 'e957ae63ca10a249e990077b90d84eeaba0c933954ef5b7fab484a153a78373f'


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def solve(rhs, y, tol, dense=False):
    result = solve_ivp(rhs, (0.,1.), y, method='DOP853', rtol=tol,
                       atol=.003*tol, max_step=.12, dense_output=dense)
    if not result.success:
        raise ArithmeticError(result.message)
    return result


class Shoulder:
    def __init__(self, case, adj):
        mat = signed.Material(case['parameters'])
        self.old = np.array(case['fixed_controls'])
        self.material = mat
        self.base = mat.scalar(self.old)
        comparison = adj['comparison']
        cfg = adj['measurements'][0]
        self.centers = np.array(cfg['compact_bump_centers'])
        self.radii = np.array(comparison['fixed_bump_halfwidths'])
        if not np.array_equal(self.radii, np.array(cfg['compact_bump_halfwidths'])):
            raise ValueError('the five selected supports differ')
        if not np.allclose(self.centers, mat.ends[1]+mat.widths[1]*np.array(comparison['selected_fractions']),
                           rtol=0., atol=2e-15):
            raise ValueError('the five received centers do not lie at their material labels')
        self.amp = np.array(comparison['linearized_joint_step']['coefficient'])
        self.M = np.array(comparison['reordered_fine_matrix'])
        self.row_scale = np.array(comparison['common_fine_row_scales'])
        self.comp = np.linalg.svd(self.M[:3]/self.row_scale[:3,None],full_matrices=False)[2].T
        self.bounds = []
        s = 0.
        for _, coeff in self.base.blocks:
            width, _ = coeff(.5)
            right = s+width
            cuts = np.r_[s,right,self.centers-self.radii,self.centers+self.radii]
            cuts = np.unique(cuts[(cuts>=s)&(cuts<=right)])
            for a,b in zip(cuts[:-1],cuts[1:]):
                if b-a<1e-16:
                    raise ValueError('ambiguous material subdivision')
                active = bool(np.any(abs((a+b)*.5-self.centers)<self.radii))
                self.bounds.append((a,b,s,width,coeff,active))
            s=right
        self.base_transfer = {}
        y=I2.ravel().copy()
        for i,block in enumerate(self.bounds):
            a,b,_,_,_,active = block
            if a>=max(self.centers+self.radii)+1e-14:
                break
            def rhs(t,y,block=block):
                q=self.values(block,t)[0]
                return (b-a)*(np.array([[0.,1.],[q,0.]])@y.reshape(2,2)).ravel()
            sol=solve(rhs,y,2e-13,active)
            if active:
                self.base_transfer[i]=sol.sol
            y=sol.y[:,-1]

    def values(self,block,t):
        a,b,oldstart,oldwidth,coeff,active=block
        s=a+(b-a)*t
        _,q=coeff((s-oldstart)/oldwidth)
        if not active:
            return q,0.,None,None,None
        mat=self.material
        x=(s-mat.ends[1])/mat.widths[1]
        w=mat.lo[1]+(mat.hi[1]-mat.lo[1])*x**3*(10-15*x+6*x*x)
        for weight,(lo,hi,kind) in zip(self.old,signed.SUPPORTS):
            size=(hi-lo)*mat.span
            z=(s-mat.floor-lo*mat.span)/size
            if 0<z<1:
                w-=.5*weight*signed.BUBBLES[kind][1](z)/size
        z=(s-self.centers)/self.radii
        valid=abs(z)<1
        z=np.clip(z,-1,1)
        c=35/(32*self.radii)
        phi=c*(1-z*z)**3*valid
        first=-6*c*z*(1-z*z)**2/self.radii*valid
        second=c*(-6+36*z*z-30*z**4)/(self.radii**2)*valid
        return q,w,phi,first,second

    def qpair(self,block,t,theta,amp):
        q,w,_,first,second=self.values(block,t)
        if first is None:
            return q,0.
        fp=first@amp
        return q,.25*(second@amp)-w*fp+.25*theta*fp*fp

    def material_at(self,theta,amp):
        class Physical:
            def lens(self,delta):
                return np.zeros(1)
        m=Physical()
        m.blocks=[]
        for block in self.bounds:
            def coefficient(t,block=block):
                q,dq=self.qpair(block,t,theta,amp)
                return block[1]-block[0],q+theta*dq
            m.blocks.append((None,coefficient))
        return m

    def relative_transfer(self,theta,amp,dirs,tol):
        # D=(T0^-1 Ttheta-I)/theta, with initial D=0. Each other
        # block is the derivative of that finite D with respect to one coefficient.
        n=len(dirs)
        state=np.zeros((1+n,2,2))
        for i,old in self.base_transfer.items():
            block=self.bounds[i]
            width=block[1]-block[0]
            def rhs(t,y):
                q,w,phi,first,_=self.values(block,t)
                A=np.array([[0.,1.],[q,0.]])
                B=np.array([[.25,0.],[-w,-.25]])
                Bp=np.array([[0.,0.],[-2*(w*w-q),0.]])
                C=np.array([[0.,0.],[.1875,0.]])
                T=old(t).reshape(2,2)
                def interaction(weights):
                    f=phi@weights
                    fp=first@weights
                    if theta:
                        v=theta*f/4
                        Sd=np.sinh(v)/theta
                        Cd=2*np.sinh(v/2)**2/theta
                    else:
                        Sd=f/4
                        Cd=0.
                    Ediv=Cd*I2+4*Sd*B
                    E=I2+theta*Ediv
                    Einv=(1+theta*Cd)*I2-4*theta*Sd*B
                    delta=Einv@(A@Ediv-Ediv@A+theta*fp*fp*C@E-4*Sd*Bp)
                    return np.linalg.solve(T,delta@T)
                G=interaction(amp)
                D=y.reshape(1+n,2,2)
                eye=I2+theta*D[0]
                out=[G@eye]
                for k,direction in enumerate(dirs,1):
                    DG=interaction(amp+1j*1e-20*direction).imag*1e20
                    out.append(DG@eye+theta*G@D[k])
                return width*np.asarray(out).ravel()
            state=solve(rhs,state.ravel(),tol).y[:,-1].reshape(1+n,2,2)
        rows=np.stack((state[:,1,0],-state[:,0,0],-state[:,0,1]),axis=1)
        return rows[0],rows[1:].T,state[0]

    def corrected(self,theta,tol):
        z=np.zeros(3)
        log=[]
        for _ in range(7):
            amp=self.amp+self.comp@z
            err,jac,D=self.relative_transfer(theta,amp,self.comp.T,tol)
            reduced=err/self.row_scale[:3]
            log.append(float(np.max(abs(reduced))))
            if log[-1]<2e-8:
                return amp,dict(transfer_over_step=D.tolist(),normalized=log,correction=z.tolist(),
                                det_error=float(np.linalg.det(I2+theta*D)-1))
            step=np.linalg.solve(jac/self.row_scale[:3,None],-reduced)
            if not np.all(np.isfinite(step)) or np.linalg.norm(z+step)>5*np.linalg.norm(self.amp):
                break
            z+=step
        raise ValueError('finite transfer correction did not converge: '+str(log))


class Diff:
    """Exact algebra of two values represented by the first and the finite divided difference."""
    __slots__=('v','d')
    __array_priority__=1000
    step=0.
    def __init__(self,v,d=0.):
        self.v,self.d=v,d
    def __add__(self,x):
        return Diff(self.v+x.v,self.d+x.d) if isinstance(x,Diff) else Diff(self.v+x,self.d)
    __radd__=__add__
    def __neg__(self):
        return Diff(-self.v,-self.d)
    def __sub__(self,x):
        return self+(-x)
    def __rsub__(self,x):
        return x+(-self)
    def __mul__(self,x):
        if isinstance(x,Diff):
            return Diff(self.v*x.v,self.v*x.d+self.d*x.v+self.step*self.d*x.d)
        return Diff(self.v*x,self.d*x)
    __rmul__=__mul__
    def reciprocal(self):
        return Diff(1/self.v,-self.d/(self.v*(self.v+self.step*self.d)))
    def __truediv__(self,x):
        return self*(x.reciprocal() if isinstance(x,Diff) else 1/x)
    def __rtruediv__(self,x):
        return self.reciprocal()*x
    def __pow__(self,n):
        if int(n)!=n:
            raise ValueError('the polar powers must be integral')
        if n<0:
            return self.reciprocal()**(-n)
        if n==0:
            return Diff(1.)
        y=self**(int(n)//2)
        return y*y*self if n%2 else y*y


def pair_integrate(world,theta,amp,initial,rhs,tol):
    y=np.array([[x.v,x.d] for x in initial]).ravel()
    for block in world.bounds:
        def fn(t,y,block=block):
            z=[Diff(v,d) for v,d in y.reshape(-1,2)]
            q=Diff(*world.qpair(block,t,theta,amp))
            val=rhs(z,q)
            return (block[1]-block[0])*np.array([[v.v,v.d] for v in val]).ravel()
        y=solve(fn,y,tol).y[:,-1]
    return [Diff(v,d) for v,d in y.reshape(-1,2)]


def paired_outputs(world,theta,amp,case,tol):
    Diff.step=theta
    ks=(1,2,4,6,8,10)
    def hom(z,q):
        return [v for j,k in enumerate(ks) for v in (k*z[2*j+1],k*q*z[2*j])]
    z=pair_integrate(world,theta,amp,[Diff(float(i%2==0)) for i in range(12)],hom,tol)
    Y,V=z[:2]
    d=Y*Y-V*V
    x=(Y-V)/(Y+V)
    H={k:k*(z[2*j]+z[2*j+1]) for j,k in enumerate(ks)}
    low=case['final_independent']
    hi=case['actual_fixed_upper']
    waist=[Diff(low['waist4']),Diff(hi['waist']['3']['6']),Diff(hi['waist']['4']['4'])]
    history=[]
    for j in range(4):
        initial=[Diff(0.) for _ in range(local.SIZE)]
        initial[0]=initial[2]=Diff(1.)
        for i,v in zip(local.WAIST_COLUMNS,waist):
            initial[i]=v
        Z=pair_integrate(world,theta,amp,initial,lambda z,q:local.forward_rhs(z,q,d),tol)
        out=local.outputs(Z,x)
        history.append([[float(e.v),float(e.d)] for e in out[:3]])
        if j<3:
            waist[j]=waist[j]-out[j]/H[(4,6,4)[j]]
    return dict(baseline=[float(v.v) for v in out],divided_difference=[float(v.d) for v in out],
                change=[float(theta*v.d) for v in out],initial_waist_and_divided_difference=[[v.v,v.d] for v in waist],
                corrected_three_constraints=history,geometric_d_and_divided_difference=[d.v,d.d],
                geometric_x_and_divided_difference=[x.v,x.d],first_Robin_and_divided_difference=[H[2].v,H[2].d],
                other_Robins={k:[H[k].v,H[k].d] for k in ks[2:]})


def compact(c,theta,radii):
    return dict(log_max=float(theta*max(abs(c)*35/(32*radii))),
                log_derivative_max=float(theta*max(abs(c)*35*96/(32*25*np.sqrt(5)*radii**2))),
                log_second_max=float(theta*max(abs(c)*35*6/(32*radii**3))))


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ('signed','state','adjoint','output'):
        ap.add_argument('--'+name,required=True)
    args=ap.parse_args()
    start=time.perf_counter_ns()
    if digest(args.adjoint)!=ADJOINT or digest(args.state)!=STATE:
        raise ValueError('the received local response or signed material state differs')
    case=local.fixed_case(args.signed,args.state,SIGNED,'2336')
    adj=json.loads(Path(args.adjoint).read_bytes())
    if adj['state']!=case['checkpoint'] or adj['status']!='fixed support comparison':
        raise ValueError('the first actual shoulder response was not completed on this signed material')
    out=Path(args.output)
    out.mkdir(parents=True,exist_ok=True)
    record=dict(status='entered',signed_sha256=SIGNED,adjoint_sha256=ADJOINT,base_state_sha256=STATE,
                original_fixed_controls=case['fixed_controls'],original_parameters=case['parameters'],
                waist_halfheight=.005,old_trace_searches=0,new_adjoint_solves=0,attempts=[])
    def save():
        record['elapsed_ns']=time.perf_counter_ns()-start
        temp=out/'summary.tmp'
        temp.write_text(json.dumps(record,allow_nan=False)+'\n')
        temp.replace(out/'summary.json')
    save()
    previous=ports.WAIST
    try:
        ports.WAIST=.005
        world=Shoulder(case,adj)
        _,read,_=world.relative_transfer(0.,np.zeros(5),np.eye(5),3e-12)
        err=float(np.linalg.norm((read-world.M[:3])/world.row_scale[:3,None],2))
        record['recovered_transfer_matrix_relative_error']=err
        record['received_response_matrix']=world.M.tolist()
        if err>2e-5:
            raise ValueError('independent gauged linear response differs from the archived five fixed windows')
        save()
        unit=adj['comparison']['linearized_joint_step']['bump_log_second_derivative_sup_bound']
        # One direction. Backtrack its true physical curvature scale if needed.
        for trial,target in enumerate((2.,.5,.125,.03125),1):
            theta=target/unit
            row=dict(theta=theta,target_second_log_bound=target)
            record['attempts'].append(row)
            save()
            try:
                amp,trans=world.corrected(theta,2e-12)
                fine,_,D=world.relative_transfer(theta,amp,[],5e-13)
                row.update(amplitudes=(theta*amp).tolist(),signed_direction=amp.tolist(),transfer=trans,
                           fine_relative_transfer=(fine/world.row_scale[:3]).tolist(),finite_transfer=(theta*D).tolist(),
                           analytic_log_bounds=compact(amp,theta,world.radii))
                if np.max(abs(fine/world.row_scale[:3]))>1e-7:
                    raise ValueError('fixed-control independent transfer refinement failed')
                model=world.material_at(theta,amp)
                low=ports.direct(model,[0.],2e-12,True)
                row['independent_short_initial_material']=low
                if not (low['kappa_D_over_10']<1 and abs(low['H2'])<1e-7 and min(abs(low['H'+str(k)]) for k in (4,6,8,10))>1e-8):
                    raise ValueError('new sampled short-waist geometry or true harmonic chart failed')
                fname=out/f'new_leaf_controls_{trial}.npz'
                np.savez_compressed(fname,parameters=case['parameters'],base_controls=world.old,
                    centers=world.centers,radii=world.radii,amplitudes=theta*amp,theta=theta,
                    original_sha256=STATE,adjoint_sha256=ADJOINT,waist_halfheight=.005)
                row['checkpoint']=dict(name=fname.name,sha256=digest(fname))
                save()
                high=signed.all_upper(model,low,2e-12,64)
                row['independent_complete_upper']=high
                save()
                probe=[]
                row['stable_finite_divided_differences']=probe
                for tol in (5e-12,1e-12):
                    probe.append(paired_outputs(world,theta,amp,case,tol))
                    save()
                coarse,fine=probe
                u=np.asarray(coarse['divided_difference'][3:])
                v=np.asarray(fine['divided_difference'][3:])
                gaps=np.asarray([low['I3']-fine['baseline'][3],high['I5']-fine['baseline'][4]])
                row['independent_direct_vs_paired_absolute_change']=gaps.tolist()
                row['resolution_comparison']=dict(relative_divided_change=(abs(v-u)/(1+abs(v))).tolist(),
                    finite_direct_disagreement=(gaps-theta*v).tolist(),full_transfer_tested=True,
                    both_functionals_decrease_at_two_tolerances=bool(np.all(u<0) and np.all(v<0)))
                row['status']='physically sampled actual corrected material and two paired readings'
                stable=bool(np.max(abs(v-u)/(1+abs(v)))<.02)
                row['resolution_comparison']['relative_divided_refinement_below_two_percent']=stable
                if stable and np.all(u<0) and np.all(v<0):
                    record['status']='a finite sampled leaf step decreases both functionals at both precisions'
                    save()
                    break
                row['status']='finite step measured; backtracking the same direction'
                save()
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as failure:
                row['stop']=f'{type(failure).__name__}: {failure}'
                save()
                if 'checkpoint' in row:
                    raise
        else:
            record['status']='fixed backtracks exhausted without a resolved joint decrease'
        record['scope']='Complete exterior transfer and fifth conditional trace are floating measurements. The old directed tube and old terminal exclusion are not transferred to a changed material. No nonzero closed isometric motion is inferred.'
        save()
    except Exception as failure:
        record['status']='partial'
        record['stop']=f'{type(failure).__name__}: {failure}'
        save()
        raise
    finally:
        ports.WAIST=previous


if __name__=='__main__':
    main()
