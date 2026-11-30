"""Quadratic keyframes of one labeled B11 sphere with the same fixed phase-zero metric on every segment."""
from math import sqrt
import numpy as np
from scipy.linalg import eigh, cho_factor, cho_solve
from scipy.optimize import brentq
from r940b_rigid_free_cartesian_modes_and_quadratic_acceleration_on_the_physical_B11_metric import (
    bases, sites, block, inner, mixed, pack, metric_time_bounds)
from r940b_leave_the_stationary_physical_metric_along_a_full_time_quadratic_spatial_path import geometry,label
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def subdivide(nodes,acc):
    out=[nodes[0]]
    for a,b,c in zip(nodes[:-1],nodes[1:],acc,strict=True):
        out.extend(((a+b)/2-c/4,b))
    return np.stack(out),np.repeat(acc/4,2,axis=0)


class Atlas:
    @measured('B11_keyframes_frozen_spatial_basis_and_actual_material_measure')
    def __init__(self,g,f,ids):
        self.g=g;self.ids=np.asarray(ids);self.Y=g.Y[self.ids];self.h=g.metric[self.ids]
        self.L=np.linalg.inv(np.linalg.cholesky(self.h))
        self.B=bases(g,self.ids,f['ambient_centres'],f['ambient_widths'],f['coordinate_origin'],float(f['scale']))
        self.D=float(f['scale'])
    def delta(self,q):
        return np.stack([b@q for b in self.B],axis=1)


def carried(g,rows):
    ans=[]
    for r in rows:
        ij=[]
        for k,t,p in (r['source_material'],r['target_material']):
            # Physical angular labels repeat at a seam. Identical material coordinates have identical jets.
            ds=abs(g.material[:,0]-t)+abs(np.angle(np.exp(1j*(g.material[:,1]-p))))
            ds=np.where(g.names==k,ds,np.inf)
            j=int(np.argmin(ds))
            if ds[j]>1.e-12:raise ValueError('missing the original 104-angle material contact')
            ij.append(j)
        ans.append((r['branch'],*ij,r['sign']))
    return ans


@measured('B11_keyframes_real_quartic_segment_metrics_and_spatial_phase_partners')
def observe(a,nodes,acc,angles,coarse=False,carry=()):
    y=a.Y;L=a.L;D=a.D;g=a.g
    # One array for each entire Cartesian keyframe, evaluated in the same frozen chart.
    changes=[a.delta(q) for q in nodes];curves=[a.delta(q) for q in acc]
    select=np.linspace(0,len(y)-1,min(560,len(y)),dtype=int) if coarse else sites(g,650)
    samples=[];peak=-1.;curve=-1.;ball=-np.inf;lower=0.;upper=0.;zero=0.
    for j,(z0,z1,cv) in enumerate(zip(changes[:-1],changes[1:],curves,strict=True)):
        T=L@(y+z0)[:,1:3];U=L@(z1-z0-cv)[:,1:3];V=L@cv[:,1:3]
        coeff=np.stack((inner(T,T)-np.eye(2),mixed(T,U),inner(U,U)+mixed(T,V),mixed(U,V),inner(V,V)))
        caps,_=metric_time_bounds(coeff,1.,3 if coarse else 8)
        k=int(np.argmax(caps))
        if caps[k]>peak:
            peak=float(caps[k]);where=dict(segment=j,material=label(g,int(a.ids[k])))
        for s in np.linspace(0.,1.,angles):
            if s==0 and j:continue
            z=y+(1-s)*z0+s*z1+(s*s-s)*cv
            G,K,_,_,nn=spectra(z,a.h);me=float(np.max(abs(G)));ki=np.max(abs(K),axis=1)*(.1*D)
            if me>peak+5.e-10:raise ArithmeticError('time Gram bound does not contain sampled Gram')
            if j==0 and s==0:zero=me
            ko=int(np.argmax(ki));curve=max(curve,float(ki[ko]))
            clock=lambda t:t**3*(10.+t*(-15.+6.*t))
            local=brentq(lambda t:clock(t)-s,0.,1.) if 0<s<1 else s
            step=dict(time=(j+local)/len(acc),geometric_fraction=s,eta=me,curvature=float(ki[ko]),curvature_site=label(g,int(a.ids[ko])))
            if not coarse:
                worst,partners=geometry(g,z,D);bd=worst['defect'];terms=[]
                for name,i,k0,sign in carry:
                    d=z[k0,0]-z[i,0]
                    e=float(2*sign*.1*D*(nn[i]*g.orientation[i])@d-d@d)
                    bd=max(bd,e);terms.append(dict(name=name,sign=sign,source=label(g,i),target=label(g,k0),defect=e))
                step.update(orders=partners,old_contacts=terms);ball=max(ball,bd)
            if s==1 or not coarse and (s!=0 or j):
                reg=registration(y[select,0],z[select,0],10 if coarse else 25)
                lower=max(lower,reg['lower']);upper=max(upper,reg['finite_upper'])
                step.update(lower=reg['lower'],upper=reg['finite_upper'])
            samples.append(step)
    result=dict(eta=peak,peak=where,curvature=curve,lower=lower,upper_on_selected_labels_and_times=upper,
                amplitude_over_sampled_D=lower/D,phase_zero_eta=zero,phases=samples,nlabels=len(y),
                sections=len(acc),coarse=coarse)
    if not coarse:result['ball']=float(ball)
    if not np.isfinite([peak,curve,lower,upper,zero]+([] if coarse else [ball])).all():
        raise ArithmeticError('nonfinite complete path observation')
    return result


class Model:
    @measured('B11_keyframes_whitened_complete_space_and_gauge_free_coefficient_basis')
    def __init__(self,a):
        self.a=a;n=len(a.Y)
        ev,W=eigh(a.B[0].T@a.B[0]/n)
        ok=ev>max(1.e-9*ev[-1],1.e-14);M=W[:,ok]/np.sqrt(ev[ok])
        self.M=M;self.b=[b@M for b in a.B]
        self.DU=a.L@np.stack(self.b[1:3],axis=1)
        y=a.Y;T=y[:,1:3]
        gamma=np.linalg.solve(a.h,np.einsum('nid,njd->nij',T,y[:,3:])).swapaxes(1,2)
        H=np.stack(self.b[3:],axis=1)-np.einsum('nai,nim->nam',gamma,np.stack(self.b[1:3],axis=1))
        H=H[:,[0,1,1,2]].reshape(n,2,2,-1)
        H=np.einsum('nai,nbj,nijm->nabm',a.L,a.L,H)
        H=np.stack((H[:,0,0],sqrt(2)*H[:,0,1],H[:,1,1]),axis=1).reshape(3*n,-1)
        self.penalty=np.kron(np.eye(3),H.T@H/n)
    def unpack(self,v):return self.M@v.reshape(3,-1).T
    @measured('B11_keyframe_real_Gram_retraction_and_two_rigid_component_amplitude_rows')
    def direction(self,q,growth,curve_weight):
        a=self.a;y=a.Y+a.delta(q);T=a.L@y[:,1:3];b=self.b;U=self.DU
        e=pack(inner(T,T)-np.eye(2));n=len(y)
        J=np.stack((2*block(U[:,0],T[:,0]),sqrt(2)*(block(U[:,0],T[:,1])+block(U[:,1],T[:,0])),
                    2*block(U[:,1],T[:,1])),axis=1)
        mag=np.max(abs(np.linalg.eigvalsh(inner(T,T)-np.eye(2))),axis=1)
        weight=.10+(mag/max(float(mag.max()),1.e-14))**3
        J0=(J*np.sqrt(weight)[:,None,None]).reshape(n*3,-1)
        rhs=-J0.T@(e*np.sqrt(weight)[:,None]).ravel()/n
        H=J0.T@J0/n+(curve_weight*a.D)**2*self.penalty+1.e-7*np.eye(J0.shape[1])
        # The six global rigid gauges of the spatial displacement at this specific node.
        x=y[:,0];dx=x-x.mean(axis=0)
        rigid=np.array([block(b[0],np.broadcast_to(v,x.shape)).mean(axis=0) for v in np.eye(3)]+
                       [block(b[0],np.cross(v,dx)).mean(axis=0)/a.D for v in np.eye(3)])
        H+=10*rigid.T@rigid
        # A fixed old principal direction gives a signed row for each hot physical curvature.
        # Differentiating the normal projects out the tangential old acceleration.
        _,kap,principal,_,normals=spectra(y,a.h)
        hot=np.argwhere(abs(kap)*(.1*a.D)>.73)
        if len(hot):
            ids,which=hot.T;vv=principal[ids,:,which]
            T0=y[ids,1:3];vel=np.einsum('ni,nij->nj',vv,T0)
            w=np.column_stack((vv[:,0]**2,2*vv[:,0]*vv[:,1],vv[:,1]**2))
            hh=np.einsum('ni,nij->nj',w,y[ids,3:])
            gamma=np.linalg.solve(inner(T0,T0),np.einsum('nij,nj->ni',T0,hh)[...,None])[...,0]
            hs=sum(w[:,i,None]*b[3+i][ids] for i in range(3))-sum(gamma[:,i,None]*b[1+i][ids] for i in range(2))
            vs=sum(vv[:,i,None]*b[1+i][ids] for i in range(2))
            C=.1*a.D*(block(hs,normals[ids])-2*kap[ids,which,None]*block(vs,vel))
            H+=.04*C.T@C/len(C)
        fac=cho_factor(H,check_finite=True)
        raw=cho_solve(fac,rhs);reg=registration(a.Y[:,0],x,20);rows=[];floors=[]
        for part in reg['components']:
            ids=part['indices'];w=part['weights'];val=sqrt(max(0.,part['lower_squared']))
            if val<1e-10:continue
            res=x[ids]-(a.Y[ids,0]@part['rotation'].T+part['translation'])
            rows.append((w[:,None]*block(b[0][ids],res)).sum(axis=0)/val)
            floors.append(growth*reg['lower']-val)
        if not rows:raise ArithmeticError('zero amplitude branch needs a different first seed')
        R=np.array(rows);floors=np.array(floors);Z=cho_solve(fac,R.T);S=R@Z
        options=[]
        for mask in range(1<<len(R)):
            active=[k for k in range(len(R)) if (1<<k)&mask]
            add=np.zeros(len(R))
            if active:
                add[active]=np.linalg.lstsq(S[np.ix_(active,active)],(floors-R@raw)[active],rcond=1.e-12)[0]
            v=raw+Z@add
            if min(R@v-floors)>=-1e-8 and min(add)>=-1e-9:options.append((float(add@S@add),v))
        if not options:return None,dict(feasible=False,growth=growth)
        v=min(options,key=lambda z:z[0])[1];d=self.unpack(v)
        # Independent centered derivative for this actual candidate, in the original column convention.
        dT=a.L@a.delta(d)[:,1:3];h=2e-4
        fd=(pack(inner(T+h*dT,T+h*dT))-pack(inner(T-h*dT,T-h*dT)))/(2*h)
        analytic=np.einsum('nij,j->ni',J,v)
        err=float(np.max(abs(fd-analytic))/max(1.e-9,float(np.max(abs(analytic)))))
        return d,dict(growth=growth,feasible=True,fd_error=err,old_branch_bounds=[p['lower_squared'] for p in reg['components']],
                      fixed_weight_linear_slacks=(R@v-floors).tolist())
