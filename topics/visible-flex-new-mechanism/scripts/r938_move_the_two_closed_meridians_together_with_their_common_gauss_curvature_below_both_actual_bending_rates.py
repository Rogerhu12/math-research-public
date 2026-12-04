"""Couple the actual positive curvature of two moving meridians to a regular polar clock."""
import hashlib
import json
import sys
import time
import traceback
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.spatial import cKDTree

import r938_integrate_positive_turning_angle_densities_into_two_real_closed_polar_meridians_and_one_shared_radius as curves


def lower_rate(a,b,x):
    # This differentiable common minorant has both true endpoint limits.
    t=.015*(4*x*(1-x))**2
    h=np.hypot(a-b,t*a*b)
    d=a+b+h
    with np.errstate(divide='ignore',invalid='ignore'):
        rate=2*a*b/d
        da=2*b/d-rate/d*(1+np.divide(a-b+t*t*a*b*b,h,out=np.zeros_like(h),where=h>0))
        db=2*a/d-rate/d*(1+np.divide(b-a+t*t*a*a*b,h,out=np.zeros_like(h),where=h>0))
    return np.nan_to_num(rate),np.nan_to_num(da),np.nan_to_num(db)


class JointClock:
    def __init__(self,work,frozen,op):
        self.work=work;self.op=op
        sh=work.shape
        self.n=sh.n;self.dim=work.dim;self.shape=sh;self.d=work.delta
        self.L=(1+self.d)*work.theta[0]+float(sh.mass(1.)@frozen['density'][0])
        self.breaks=np.array(op['clock_control_breaks'])
        self.knots=np.r_[np.zeros(3),self.breaks,np.ones(3)]
        self.nw=len(self.knots)-4;self.wbas=BSpline(self.knots,np.eye(self.nw),3)
        self.size=self.dim+self.nw-3
        self.frozen=frozen;self.left=np.zeros(self.dim)
        self.left[2:2+self.n]=sh.mass(1.)
        self.left_value=self.L-(1+self.d)*work.theta[0]
        self.ell=np.max(work.ell)
        self.geometry=[(X,N) for X,N,j in work.upper]
        R=np.array([1.,1.,-1.])
        self.geometry += [(X*R[None,:,None],N*R) for X,N in self.geometry.copy()]

    def angles(self,y):
        return self.work.theta[:,None]*curves.psi(y)

    def rate(self,i,V,x,jac):
        c=V[2+i*self.n:2+(i+1)*self.n]
        sh=self.shape;f=BSpline(sh.t,c,3)
        anti=f.antiderivative();zero=anti(0.)
        th=self.work.theta[i];y=x.copy();lo=np.zeros_like(x);hi=np.ones_like(x)
        for k in range(60):
            vel=(1+self.d)*th*curves.dpsi(y)+f(y)
            e=(1+self.d)*th*curves.psi(y)+anti(y)-zero-self.L*x
            fixed=abs(e)<1.e-13
            if np.all(fixed):break
            hi=np.where((e>0)&~fixed,y,hi);lo=np.where((e<0)&~fixed,y,lo)
            z=y-e/vel
            y=np.where(fixed,y,np.where((z>lo)&(z<hi),z,(lo+hi)/2))
        error=np.max(abs((1+self.d)*th*curves.psi(y)+anti(y)-zero-self.L*x))
        if error>3e-10:raise ArithmeticError('One true material meridian could not be inverted: '+str(error))
        a=th*curves.dpsi(y);b=f(y);den=(1+self.d)*a+b
        n=a/den
        if not jac:return n,y,None
        dy=-sh.mass(y)/den[:,None]
        # The normalized length L is fixed on the exact tangent space and along the full finite step.
        derivative=(((-3*th*y)*b-a*f.derivative()(y))[:,None]*dy-a[:,None]*sh.bas(y))/den[:,None]**2
        return n,y,derivative

    def rate_and_clock(self,V,x,jac):
        arr=[self.rate(i,V,x,jac) for i in (0,1)]
        a,b=arr[0][0],arr[1][0];common,da,db=lower_rate(a,b,x)
        pole=[self.rate(i,V,np.array([0.]),jac) for i in (0,1)]
        ix=int(pole[1][0][0]>pole[0][0][0])
        w0=pole[ix][0][0];w1=self.ell/V[1]
        wctrl=np.r_[w0,w0,V[self.dim:],w1]
        if len(wctrl)!=self.nw or min(wctrl)<-1.e-8 or max(wctrl)>1+1.e-8:
            raise ValueError('The full scalar multiplier left its structural curvature interval')
        W=self.wbas(x);w=W@wctrl;k=w*common
        if not jac:return k,np.stack((a,b),axis=-1),w,None
        J=np.zeros((len(x),self.size))
        for i,p in enumerate((da,db)):
            sl=slice(2+i*self.n,2+(i+1)*self.n)
            J[:,sl]=(w*p)[:,None]*arr[i][2]
        sl=slice(2+ix*self.n,2+(ix+1)*self.n)
        J[:,sl]+=(common*(W[:,0]+W[:,1]))[:,None]*pole[ix][2]
        J[:,1]=-common*W[:,-1]*w1/V[1]
        J[:,self.dim:]=common[:,None]*W[:,2:-1]
        return k,np.stack((a,b),axis=-1),w,J

    def edges(self,V,cells,extra=()):
        # Material sites at the true angular knots and at regular interior points of every physical density span.
        y=np.unique(np.r_[self.shape.breaks,(self.shape.breaks[:-1]+self.shape.breaks[1:])/2])
        e=[np.linspace(0,1,cells+1),self.breaks,extra]
        for i in (0,1):
            c=V[2+i*self.n:2+(i+1)*self.n]
            e.append(((1+self.d)*self.work.theta[i]*curves.psi(y)+self.shape.mass(y)@c)/self.L)
        s=np.sort(np.clip(np.concatenate(e),0.,1.))
        result=[0.]
        for q in s:
            if q-result[-1]>1e-13 and 1-q>1e-13:result.append(q)
        return np.r_[result,1.]

    def solve_clock(self,V,edges,jac=False):
        x=(edges[1:]+edges[:-1])/2
        k,_,_,J=self.rate_and_clock(V,x,jac)
        dt=self.L*np.diff(edges);w=dt*np.sqrt(np.maximum(k,0.))
        sinc=np.sinc(w/np.pi);cs=np.cos(w);d=dt*sinc
        mats=np.stack((cs,d,-k*d,cs),axis=-1).reshape(-1,2,2)
        Y=np.empty((len(edges),2));Y[0]=[0.,1.]
        for i,mat in enumerate(mats):Y[i+1]=mat@Y[i]
        end=Y[-1]-[self.work.P*V[1],-self.work.v]
        if not jac:return Y,end,None
        g=np.full_like(w,-1/6.)
        far=abs(w)>.015;wf=w[far]
        g[far]=(wf*np.cos(wf)-np.sin(wf))/(2*wf**3)
        g[~far]+=w[~far]**2/60-w[~far]**4/1680
        dd=dt**3*g;dc=-.5*dt*d
        dm=np.stack((dc,dd,-d-k*dd,dc),axis=-1).reshape(-1,2,2)
        back=np.eye(2);sensitivity=np.empty((2,len(k)))
        for i in range(len(k)-1,-1,-1):
            sensitivity[:,i]=back@dm[i]@Y[i];back=back@mats[i]
        der=sensitivity@J;der[0,1]-=self.work.P
        return Y,end,der

    def contact_rows(self,V):
        # X/r is affine at fixed turning label; the two normal directions are fixed there.
        sets=[(W,N,np.einsum('ijk,k->ij',W,np.r_[V[:self.dim],1.])) for W,N in self.geometry]
        rows=[];worst=-np.inf
        for i,(S,N,X) in enumerate(sets):
            for j,(T,M,Y) in enumerate(sets):
                if i==j or (i%5==4 and j%5==4):continue
                tree=cKDTree(Y)
                for sign in (-1.,1.):
                    _,js=tree.query(X+sign*N,k=min(3,len(Y)))
                    for a,ii in enumerate(np.atleast_2d(js)):
                        D=Y[ii]-X[a];d2=np.sum(D*D,axis=1)
                        gap=2*sign*(D@N[a])-d2
                        norm=np.maximum(d2,.02**2);ratio=gap/norm
                        for ix in np.flatnonzero((d2>1e-15)&(ratio>-.09)):
                            worst=max(worst,float(ratio[ix]))
                            row=(2*sign*N[a]-2*D[ix])@(T[ii[ix]]-S[a]);row[-1]+=d2[ix]
                            rows.append((float(ratio[ix]),row/norm[ix]))
        rows.sort(key=lambda z:-z[0])
        return [r for _,r in rows[:self.op['ball_tangent_rows']]],None if not np.isfinite(worst) else worst

    def direction(self,V,end,J,contacts,trust):
        p=self.dim;n=self.size
        axes=np.asarray(self.work.A);b=np.asarray(self.work.b)-axes@V[:p]
        geom=np.column_stack((axes,np.zeros((len(axes),n-p+1))))
        extra=[]
        for a in contacts:
            v=np.zeros(n+1);v[:p]=a[:-1];extra.append((v,-a[-1]-a[:-1]@V[:p]+2e-9))
        for i in range(2):
            for sign in (-1,1):
                row=np.r_[sign*J[i],-1.];extra.append((row,-sign*end[i]))
        # Preserve all the exact affine conditions, including the common normalized total length.
        E=np.vstack((self.work.E,self.left))
        eq=np.column_stack((E,np.zeros((len(E),n-p+1))))
        er=np.r_[self.work.d,self.left_value]-E@V[:p]
        bounds=[]
        for i,(lo,hi) in enumerate(self.work.bounds):
            if i==1:lo=max(lo,self.ell)
            if i==0:w=.35
            elif i==1:w=.30
            elif i==p-1:w=max(2.,abs(V[i])+1.)
            else:w=max(.55,min(120.,.85*(abs(V[i])+1)))
            w*=trust
            bounds.append((max(-w,lo-V[i]) if lo is not None else -w,
                min(w,hi-V[i]) if hi is not None else w))
        for q in V[p:]:bounds.append((max(-q,-trust*.55),min(1.-q,trust*.55)))
        pr=linprog(np.r_[np.zeros(n),1.],A_ub=np.vstack((geom,[v for v,vb in extra])),
            b_ub=np.r_[b,[vb for v,vb in extra]],A_eq=eq,b_eq=er,bounds=bounds+[(0,None)],method='highs')
        if not pr.success:return None,dict(success=False,message=pr.message)
        # Once the linearized endpoint error is minimized, prefer the smallest scaled infinity step.
        widths=np.maximum(1e-9,np.max(np.abs(bounds),axis=1))
        A=np.vstack((geom,[v for v,vb in extra]))
        AA=np.column_stack((A,np.zeros(len(A))))
        box=np.column_stack((np.eye(n),np.zeros(n),-widths))
        bx=np.column_stack((-np.eye(n),np.zeros(n),-widths))
        bnd=bounds+[(0.,pr.x[-1]+max(1e-8,abs(pr.x[-1])*1e-6)),(0.,1.01)]
        sub=linprog(np.r_[np.zeros(n+1),1.],A_ub=np.vstack((AA,box,bx)),
            b_ub=np.r_[b,[vb for v,vb in extra],np.zeros(2*n)],A_eq=np.column_stack((eq,np.zeros(len(eq)))),
            b_eq=er,bounds=bnd,method='highs')
        d=(sub.x[:n] if sub.success else pr.x[:n])
        return d,dict(success=True,minimum_work_residual=float(pr.x[-1]),secondary=bool(sub.success),
                      step_linf=float(max(abs(d))))

    def wd(self,V):
        end=self.rate_and_clock(V,np.array([0.]),False)
        return np.r_[max(end[1][0]),max(end[1][0]),V[self.dim:],self.ell/V[1]]

    def improve(self,V,record,save):
        trust=1.;cells=self.op['work_cells'];best=V.copy()
        for it in range(self.op['maximum_iterations']):
            edges=self.edges(V,cells);Y,end,J=self.solve_clock(V,edges,True)
            old=float(max(abs(end)));tighter=self.solve_clock(V,self.edges(V,cells*2))[1]
            bh,worst=self.contact_rows(V)
            row=dict(iteration=it,initial=end,denser_initial=tighter,contact_max=worst,contact_rows=len(bh),trust=trust,amplitudes=[])
            if it==0:
                # An endpoint-consistent test perturbation for the independent multiplier block.
                j=self.dim+(self.nw-3)//2
                v0=V.copy();v1=V.copy();epsilon=1e-5;v0[j]-=epsilon;v1[j]+=epsilon
                fd=(self.solve_clock(v1,edges)[1]-self.solve_clock(v0,edges)[1])/(2*epsilon)
                row['material_derivative_test']=dict(column=j,calculated=J[:,j],central=fd)
                for i in (0,1):
                    # Two positive interior coefficients give a two-sided derivative while preserving total physical length.
                    offset=2+i*self.n
                    selected=np.flatnonzero(V[offset:offset+self.n][2:-2]>1e-4)+2
                    if len(selected)>=2:
                        p,q=selected[:2];mass=self.shape.mass(1.)
                        dr=np.zeros(self.size);dr[offset+p]=1.;dr[offset+q]=-mass[p]/mass[q]
                        em=min(epsilon,.05*V[offset+q]/abs(dr[offset+q]))
                        fd=(self.solve_clock(V+em*dr,edges)[1]-self.solve_clock(V-em*dr,edges)[1])/(2*em)
                        row['material_derivative_test']['density_'+str(i)]=dict(columns=[int(p),int(q)],calculated=J@dr,central=fd)
            record.append(row);save()
            if old<self.op['initial_discretization_tolerance'] and max(abs(tighter))<self.op['initial_discretization_tolerance']:break
            d,sol=self.direction(V,end,J,bh,trust);row['direction']=sol
            if d is None:
                if trust>.16:trust*=.45;save();continue
                break
            md=float(max(abs(tighter)));win=None
            for a in self.op['amplitudes']:
                w=V+a*d
                if min(w[2:self.dim-1]) < -1e-7 or np.min(w[self.dim:])< -1e-7:continue
                test=self.solve_clock(w,self.edges(w,cells*2))[1]
                err=float(max(abs(test)));row['amplitudes'].append(dict(amplitude=a,end=test))
                if err<md-max(1e-8,md*1e-6):
                    md=err;win=(a,w.copy())
            if win is None:
                row['accepted']=0;trust*=.4
                if trust<.12:save();break
            else:
                row['accepted']=win[0];V=win[1];best=V.copy();trust=min(1.4,max(.15,trust*(1.16 if win[0]>=.7 else .9)))
            save()
        return best

    def measure(self,V,m,phase,order,hard):
        xx=np.unique(np.r_[0.,.00011,(np.arange(m)+phase)/m,.99993,1.])
        edges=self.edges(V,self.op['hold_clock_subdivisions']*m,xx)
        Y,end,_=self.solve_clock(V,edges)
        ix=np.searchsorted(edges,xx);ix=np.clip(ix,0,len(edges)-1)
        near=np.maximum(0,ix-1);ix=np.where(abs(edges[near]-xx)<abs(edges[ix]-xx),near,ix)
        if max(abs(edges[ix]-xx))>1.1e-13:raise ArithmeticError('Independent clock grid did not register the requested physical labels')
        P=Y[ix,0]/V[1];v=Y[ix,1]
        k,rn,w,_=self.rate_and_clock(V,xx,False)
        K=k*V[1]**2
        t=self.work.sample(V[:self.dim],xx,order);rep,field=self.work.read(V[:self.dim],xx,order,None,hard)
        ell=np.vstack((t['n'][0,::-1],V[1]*k[1:-1,None]/rn[1:-1],self.work.ell))
        q=curves.frames.quarter(xx,P,v,K,t['angle'],t['pos'],V[1]) if min(P[1:])>0 else None
        rep.update(physical_endpoint_error=[float(end[0]/V[1]),float(end[1])],minimum_P_over_x=float(min(P[1:]/xx[1:])),
            maximum_transverse=np.max(ell,axis=0),transverse_limit=V[1],maximum_multiplier=float(max(w)),
            quarter_max=np.max(q,axis=1) if q is not None else None,clock_midpoints=len(edges)-1)
        field.update(P=P,P_rho=v,K=K,ell=ell,clock_multiplier=w,r_n=rn)
        if q is not None:field['quarter']=q
        return rep,field


def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();op=cfg['operator']
    record=dict(status='entered',worlds=[],parent_physical_optimizations_repeated=0,parent_transverse_LPs_repeated=0)
    def save():
        record['inner_ns']=time.perf_counter_ns()-start
        p=out/'summary.tmp';p.write_text(json.dumps(curves.plain(record),allow_nan=False)+'\n');p.replace(out/'summary.json')
    def emit(tag,data):print(tag,json.dumps(curves.plain(data),allow_nan=False),flush=True)
    def read(key):
        f=cfg['input_objects'][key];p=tmp/f['name']
        assert p.stat().st_size==f['bytes'] and hashlib.sha256(p.read_bytes()).hexdigest()==f['sha256']
        with np.load(p,allow_pickle=False) as z:return {c:z[c].copy() for c in z.files}
    def archive(name,**fields):
        p=out/name;np.savez_compressed(p,**fields)
        return dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
    try:
        defs=read('definition');native=read('native');ruling=curves.joint.sp.NativeRuling.restore(read('state'))
        def hard(n):
            u=np.unique(np.r_[np.arange(n)*2*np.pi/n,0.,np.pi/2]);step=max(1,len(native['X'])//n)
            X=[native['X'][::step]];N=[native['N'][::step]]
            for s in op['hard_collar']:
                w=ruling.rectangle(s,u)[0];nn=np.cross(w[0,1],w[1,0]);nn/=np.linalg.norm(nn,axis=1)[:,None]
                X.append(w[0,0]);N.append(nn)
            return np.vstack(X),np.vstack(N)
        workcloud=hard(op['work_angles']);held=[hard(a) for m,p,order,a in op['held']]
        for i in (0,1):
            f=read('physical_'+str(i));sh=curves.Integrals(f['breaks'],defs['angles'])
            work=curves.Physical(sh,defs,workcloud,op,np.linspace(0,1,op['working_stations']))
            clock=JointClock(work,f,op)
            V=np.r_[f['parameters'],np.full(clock.nw-3,.82)]
            initial=work.sample(V[:work.dim],np.array([0.,.5,1.]),16)
            if abs(initial['R']-f['R'])>2e-12 or max(abs(initial['lengths'][0]-initial['lengths'][1]),abs(initial['H']-f['H']))>2e-12:
                raise ValueError('Paid complete physical meridian definition changed')
            rec=dict(parent=cfg['input_objects']['physical_'+str(i)],normalized_length=clock.L,iterations=[],held=[])
            record['worlds'].append(rec);save()
            V=clock.improve(V,rec['iterations'],save)
            t=work.sample(V[:work.dim],np.array([0.,1.]),20)
            rec['definition']=archive('one-joint-density-and-structural-common-polar-clock-'+str(i)+'.npz',
                parameters=V,axes=t['coeff'],theta=work.theta,delta=work.delta,breaks=sh.breaks,normalized_length=clock.L,
                multiplier_breaks=clock.breaks,multiplier_controls=clock.wd(V),H=t['H'],R=t['R'],r=t['r'],
                Pj=work.P,vj=work.v,ell=work.ell,positions=work.end)
            for j,((m,p,order,a),cloud) in enumerate(zip(op['held'],held)):
                rep,arr=clock.measure(V,m,p,order,cloud)
                rep['archive']=archive('curvature-overlap-and-the-true-clock-'+str(i)+'-held-'+str(j)+'.npz',**arr)
                rec['held'].append(rep);save()
            emit('PHYSICAL_COMMON_CURVATURE_RESULT',dict(parent=rec['parent'],definition=rec['definition'],held=rec['held'],
                accepted=[r.get('accepted') for r in rec['iterations']],initial=rec['iterations'][0]['initial'],
                derivative_test=rec['iterations'][0]['material_derivative_test']))
        record['status']='complete';save()
    except BaseException as e:
        record.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
    finally:emit('PHYSICAL_COMMON_CURVATURE_FINAL',dict(status=record['status'],inner_ns=record['inner_ns'],error=record.get('error')))
if __name__=='__main__':main()
