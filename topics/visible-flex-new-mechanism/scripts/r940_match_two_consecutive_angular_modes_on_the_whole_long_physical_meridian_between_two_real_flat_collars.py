"""Retain two natural angular modes on a fixed long, single-valued physical meridian."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import root

import r940_match_two_actual_flat_tail_natural_lines_of_a_physical_radial_annulus_by_moving_its_two_central_spectral_controls as core


def smooth(t):
    return t**3*(10+t*(-15+6*t)), 30*(t*(1-t))**2


def eased(t,e):
    if t<=e:
        y=t/e
        return e*y**3*(1-.5*y)/(1-e), y**2*(3-2*y)/(1-e)
    if t>=1-e:
        val,der=eased(min(1-t,e),e)
        return 1-val,der
    return (t-e/2)/(1-e),1/(1-e)


def forward_map(n,dx,logs,slopes):
    # Normalize the physical flux by the geometric mean of the two endpoint slopes.
    # The cubic endpoint log jets agree with the adjoining physical profiles.
    l,r=logs
    kl,kr=slopes
    center=.5*(l+r)
    def rhs(t,F):
        chi,_=smooth(t)
        q=np.exp((1-chi)*(l+kl*dx*t)+chi*(r+kr*dx*(t-1))-center)
        j=n*n
        a=np.array([[j,1/q],[-j*(j-1)*q,1-j]])
        return (dx*a@F.reshape(2,2)).ravel()
    f=solve_ivp(rhs,(0,1),np.eye(2).ravel(),method='DOP853',rtol=1e-12,
                atol=3e-15,max_step=.08)
    if not f.success:
        raise ArithmeticError(f.message)
    h=np.exp((l-r)/2)
    return np.diag([1.,h])@f.y[:,-1].reshape(2,2)@np.diag([1.,h])


def pull(mat,line):
    h,d=line
    return core.unit(np.array([mat[1,1]*h-mat[0,1]*d,mat[0,0]*d-mat[1,0]*h]))


class Mountain:
    def __init__(self,cfg):
        self.R=cfg['virtual_inner_radius']
        self.rise,self.flat,self.fall,self.fade=cfg['physical_widths']
        self.a=self.R+self.rise
        self.b=self.a+self.flat
        self.c=self.b+self.fall
        self.end=self.c+self.fade
        self.e=cfg['ramp_smoothing_fraction']
        self.zmin=cfg['plateau_radial_speed']**2
        self.pmax=np.sqrt(1-self.zmin)
        self.psmall=cfg['small_normal_component']
        self.lsmall=np.log(self.psmall/np.sqrt(1-self.psmall**2))
        self.ltail=-cfg['tail_power']*np.log(2.)
        self.width=cfg['tail_shape_width']
        self.first=cfg['tail_first_cell']
        self.tail_span=(4*self.width*2**(-self.first)
                        +2*self.width*2.**(-12*self.first)/(1-2.**-12))

    def profile(self,seg,t):
        # Return r, dr/dt, log w, d(log w)/dt, Z=1/(1+w^2), P=sin(gamma).
        if seg=='rise':
            f,df=eased(t,self.e)
            p=self.pmax*f
            dp=self.pmax*df
            z=(1-p)*(1+p)
            return self.R+self.rise*t,self.rise,np.log(p)-.5*np.log(z),dp/(p*z),z,p
        if seg=='plateau':
            return self.a+self.flat*t,self.flat,np.log(self.pmax)-.5*np.log(self.zmin),0.,self.zmin,self.pmax
        if seg=='fall':
            # Evaluate both complementary quantities directly near either endpoint.
            f,df=eased(t,self.e)
            rev=eased(1-t,self.e)[0]
            p2=rev*self.pmax**2+f*self.psmall**2
            z=rev*self.zmin+f*(1-self.psmall**2)
            zt=(1-self.psmall**2-self.zmin)*df
            r=np.sqrt(self.b**2+t*(self.c**2-self.b**2))
            return r,(self.c**2-self.b**2)/(2*r),.5*np.log(p2/z),-.5*zt/(z*p2),z,np.sqrt(p2)
        chi,der=smooth(t)
        l=self.lsmall+chi*(self.ltail-self.lsmall)
        w=np.exp(l)
        z=1/(1+w*w)
        return self.c+self.fade*t,self.fade,l,der*(self.ltail-self.lsmall),z,w*np.sqrt(z)

    def line(self,n,offset,natural,steps):
        j=n*n
        theta=np.arctan2(natural[1],natural[0])
        history=[]
        def solve(rhs,t0,t1,th):
            a=solve_ivp(rhs,(t0,t1),[th],method='DOP853',rtol=3e-12,atol=2e-13,
                        max_step=min(.12 if abs(t1-t0)>2 else 1/steps,abs(t1-t0)/4))
            if not a.success:
                raise ArithmeticError(a.message)
            return float(a.y[0,-1])
        for seg in ('fade','fall','plateau','rise'):
            lo=self.e if seg=='rise' else 0.
            def rhs(t,y):
                r,dr,l,dl,z,p=self.profile(seg,t)
                h,d=np.cos(y),np.sin(y)
                return dr/r*(-j*(j-1)*h*h+(1-2*j)*h*d-d*d)-dl*h*d
            theta=solve(rhs,1.,lo,theta)
            history.append((seg,np.cos(theta),np.sin(theta)))
        # At a positive cubic ramp foot the natural singular basis is (h, (r-R)D/r).
        # Its projective limit stays conditioned when R+offset rounds to R.
        x0=self.e*self.rise
        theta=np.arctan2((x0/(self.R+x0))*np.sin(theta),np.cos(theta))
        def scaled(logx,y):
            x=np.exp(logx)
            r,dr,l,dldt,z,p=self.profile('rise',x/self.rise)
            a=x/r
            h,d=np.cos(y),np.sin(y)
            return -a*a*j*(j-1)*h*h+(1-2*a*j-dldt*x/self.rise)*h*d-d*d
        theta=solve(scaled,np.log(x0),np.log(offset),theta)
        h,d=np.cos(theta),np.sin(theta)
        line=core.unit(np.array([offset/(self.R+offset)*h,d]))
        return line,history,[float(h),float(d)]

    def geometry(self):
        rows=[]
        for seg in ('rise','plateau','fall','fade'):
            z=[]
            for t in np.linspace(1e-8,1.,2001):
                r,dr,l,dl,s2,p=self.profile(seg,t)
                k=dl*p*s2/dr
                z.append((r,s2,p,k,p/r,k*p/r))
            tab=np.array(z)
            length=quad(lambda t:self.profile(seg,t)[1]/np.sqrt(self.profile(seg,t)[4]),
                        0,1,points=[self.e,1-self.e],epsabs=1e-12)[0]
            height=quad(lambda t:self.profile(seg,t)[1]*np.exp(self.profile(seg,t)[2]),
                        0,1,points=[self.e,1-self.e],epsabs=1e-12)[0]
            rows.append(dict(section=seg,length=length,height=height,
                             measured_abs_principal=float(np.max(np.abs(tab[:,3:5]))),
                             measured_gauss=[float(tab[:,5].min()),float(tab[:,5].max())]))
        return rows


def state(tr,y,n,q):
    u,du,v,dv,_=tr.end(y)
    W=du*v-u*dv
    return core.unit(np.array([u*q[0],du*q[0]-(q[1]+n*n*q[0])*W/v]))


class Fit:
    def __init__(self,cfg,m,raw,exponent,steps):
        self.m=m
        self.cfg=cfg
        self.M=np.exp2(-float(exponent))
        self.offset=self.M**.2
        self.join=500*self.M**.5
        self.inner_gap=np.exp2(-cfg['tail_power']/2)
        self.lines={}
        self.transfer_rows=[]
        for n in cfg['modes']:
            self.lines[n,-1]=raw[n,-1]
            adjusted,history,scaled=m.line(n,self.offset,raw[n,1],steps)
            self.lines[n,1]=adjusted
            self.transfer_rows.append(dict(n=n,steps=steps,scaled_at_ramp_foot=scaled,
                                           line_at_ramp_foot=adjusted.tolist(),stage_lines=history))

    def residual(self,e,save=False):
        cfg,m=self.cfg,self.m
        tr=core.Transfer(e,cfg['positive_end'],cfg['slope_gap'],1.,cfg['modes'],cfg['dispersion'])
        tr.radius_scale=m.R
        all_ends=[]
        result=[]
        ui,dui,vi,dvi,F=tr.end(tr.T)
        ri=m.R*vi/ui
        for idx,n in enumerate(cfg['modes']):
            ends=[]
            for y,sg in ((tr.T,-1),(0.,1)):
                u,du,v,dv,_=tr.end(y)
                W=du*v-u*dv
                r=m.R*v/u
                wc=self.M*m.R*W
                kl=-(u*v/W)**2
                if sg==-1:
                    dx=-np.log1p(self.inner_gap/r)
                    M=forward_map(n,dx,(np.log(wc),m.ltail),(kl,0.))
                    q=pull(M,self.lines[n,sg])
                else:
                    dx1=np.log1p((self.offset-self.join)/r)
                    dx2=np.log1p(self.join/(r+self.offset-self.join))
                    _,dr,l,dl,*_=m.profile('rise',self.offset/m.rise)
                    kr=dl*(r+self.offset)/dr
                    M=forward_map(n,dx2,(np.log(wc)+kl*dx1,l),(kl,kr))
                    q=pull(M,self.lines[n,sg])
                    M=forward_map(n,dx1,(np.log(wc),np.log(wc)+kl*dx1),(kl,kl))
                    q=pull(M,q)
                ends.append(state(tr,y,n,q))
                all_ends.append(q)
            f=F[2+idx]@ends[1]
            result.append(np.linalg.det(np.array([f,ends[0]])))
        if save:
            return np.array(result),ri,np.array(all_ends),tr.table()
        return np.array(result)


def main(cfg,out):
    m=Mountain(cfg); all_rows=[]
    archive=Path(cfg['restored_member'])
    with np.load(archive) as z:
        raw={(n,sg): z[f'cells_{n}_{sg}_0'][-1,1:3].copy() for n in cfg['modes'] for sg in (-1,1)}
    geometry=m.geometry()
    print('MOUNTAIN_GEOMETRY',json.dumps(geometry),flush=True)
    for exponent,steps in cfg['new_models']:
        design=Fit(cfg,m,raw,exponent,steps)
        initial=np.square(cfg['modes']).astype(float)
        initial_residual=design.residual(initial)
        sol=root(design.residual,initial,tol=2e-11)
        wr,ri,ends,table=design.residual(sol.x,True)
        delta=0.00002
        jac=np.column_stack([(design.residual(sol.x+delta*v)-design.residual(sol.x-delta*v))/(2*delta)
                             for v in np.eye(2)])
        row=dict(exponent=exponent,steps=steps,actual_core_radii=[ri,m.R],
                 tail_flat_end_radii=[ri*np.exp(-m.tail_span-design.inner_gap/ri),
                                      m.end*np.exp(m.tail_span)],
                 open_flat_hardware_radii=cfg['hard_rims'],
                 physical_ramp_offset=design.offset,physical_ramp_join=design.join,
                 finite_inserted_energies=sol.x.tolist(),initial_return=initial_residual.tolist(),
                 final_return=wr.tolist(),finite_return_jacobian=jac.tolist(),
                 jacobian_singular_values=np.linalg.svd(jac,compute_uv=False).tolist(),
                 transfer_rows=design.transfer_rows,mountain=geometry,
                 length_on_plateau=m.flat/np.sqrt(m.zmin),
                 length_from_virtual_rise_to_outer_tail=sum(x['length'] for x in geometry),
                 physical_height_from_virtual_rise_to_outer_tail=sum(x['height'] for x in geometry),
                 restored_tail_fields=4,recomputed_tail_fields=0)
        np.savez_compressed(out/f'whole-meridian-two-natural-modes-{exponent}.npz',
                            raw_inner=np.array([raw[n,-1] for n in cfg['modes']]),
                            raw_outer=np.array([raw[n,1] for n in cfg['modes']]),
                            core_boundary_lines=ends,response=jac,**table)
        all_rows.append(row)
        (out/'continuation.json').write_text(json.dumps(all_rows,indent=2))
        print('LONG_MERIDIAN_RETURN',json.dumps(row),flush=True)


if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
