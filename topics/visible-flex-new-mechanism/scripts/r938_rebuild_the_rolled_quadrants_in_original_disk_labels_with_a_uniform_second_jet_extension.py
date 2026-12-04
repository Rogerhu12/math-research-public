"""A new whole position in the original material angle of the registered rolled polar disks."""
import json
import hashlib
import sys
import time
from pathlib import Path

import numpy as np
from scipy.interpolate import BPoly, CubicSpline
import r938_read_one_quarter_turned_rolled_sphere_in_one_registered_material_chart as old


class Jet:
    """Value and physical (s,u,ss,su,uu) derivatives of a scalar field."""
    __array_priority__=1000
    def __init__(self,a,s=0.,u=0.,ss=0.,su=0.,uu=0.):
        self.x=(a,s,u,ss,su,uu)
    @staticmethod
    def cast(b):
        return b if isinstance(b,Jet) else Jet(b)
    def __add__(self,b):
        return Jet(*(x+y for x,y in zip(self.x,self.cast(b).x)))
    __radd__=__add__
    def __neg__(self): return Jet(*[-v for v in self.x])
    def __sub__(self,b): return self+(-self.cast(b))
    def __rsub__(self,b): return self.cast(b)+(-self)
    def __mul__(self,b):
        a,s,u,ss,su,uu=self.x
        b,t,v,tt,tv,vv=self.cast(b).x
        return Jet(a*b,s*b+a*t,u*b+a*v,ss*b+2*s*t+a*tt,su*b+s*v+u*t+a*tv,uu*b+2*u*v+a*vv)
    __rmul__=__mul__
    def compose(self,val,d,dd):
        _,s,u,ss,su,uu=self.x
        return Jet(val,d*s,d*u,dd*s*s+d*ss,dd*s*u+d*su,dd*u*u+d*uu)
    def __pow__(self,n):
        x=self.x[0]
        return self.compose(x**n,n*x**(n-1),n*(n-1)*x**(n-2))


def cos(j):
    x=j.x[0]
    return j.compose(np.cos(x),-np.sin(x),-np.cos(x))


def sin(j):
    x=j.x[0]
    return j.compose(np.sin(x),np.cos(x),-np.sin(x))


def Q(j):
    return j.compose(*old.step_derivatives(j.x[0]))


def sj(values):
    v,d,dd=[np.atleast_1d(x)[:,None] for x in values]
    return Jet(v,s=d,ss=dd)


def field(components):
    return np.array([np.stack(np.broadcast_arrays(*(j.x[i] for j in components)),-1) for i in range(6)])


def restore(directory,cfg,disk):
    a=np.load(directory/'frozen-clock-and-axis.npz')
    sr=json.loads((directory/'summary.json').read_text())
    m=old.Meridian.__new__(old.Meridian);m.disk=disk
    m.germ,m.ramp=cfg["true_axis_germ"],cfg["axis_ramp"]
    m.t0=old.HALF-(1-.006)/old.R;m.t1=-old.HALF;m.delta=float(a["delta"])
    m.j,m.dwell=float(a['j']),float(a['dwell'])
    m.cuts,m.pars=m.pieces(m.j,m.dwell)
    m.L=m.cuts[-1];m.coefW=float(sr['positive_band_coefficient'])
    m.axis=BPoly(a['axis_coeff'],a['axis_knots']);m.nodes=a['s'];m.breaks=a['breaks']
    m.hnodes=a['half_knots'];m.cum0=a['half_primitive'];m.cum1=a['half_moment']
    if abs(m.L-sr['L'])>1e-13 or np.max(abs(m.axis(m.nodes)-a['axis']))>1e-11:
        raise ValueError("Wrong original two registered meridians")
    p,v,K=m.metric(m.nodes)
    if max(np.max(abs(x-y)) for x,y in zip((p,v,K),(a['p'],a['dp'],a['p2'])))>1e-11:
        raise ValueError("Changed frozen metric")
    return m


class Native:
    def __init__(self,m,params,amp=0.):
        self.axis,self.disk,self.L=m,m.disk,m.L
        self.model=params; self.rwidth=params['transition'];self.hcore=.00035
        self.amp=amp;self.axwidth=params['jet_width']; self.lam=params['smoothing_length']
        self.curves=[]
        # The same scalar correction field is sampled once, then integrated twice.
        # No derivative of an independently interpolated jet enters the extension.
        a=m.nodes
        for k in range(2):
            raw=self.base(a,np.array([k*old.HALF]))[5,:,0]
            desired=m.edges(a,k)[2,0]
            C=desired-raw
            C[(a<=self.hcore)|(m.L-a<=self.hcore)]=0.
            C[:,1-k]=0.
            C0=CubicSpline(a,C,axis=0,bc_type='clamped')
            self.curves.append([C0,C0.antiderivative(),C0.antiderivative(2)])
        self.seed_knots=m.nodes

    def template(self,x,y,z,w,p,u):
        cu,su=cos(u),sin(u);k=self.model['edge_power']
        return [cu*(x+(p-x)*su**k),su*(y+(p-y)*cu**k),
                z*cu**2+w*su**2]

    def base(self,s,u):
        m=self.axis
        A=m.axis(s);B=m.axis(self.L-s)
        def axisj(k,i):
            t=s if i==0 else self.L-s
            return sj([m.axis(t,nu=d)[:,k]*(-1)**(i*d+i*k) for d in range(3)])
        uJ=Jet(u[None,:],u=1.)
        S=Jet(s[:,None],s=1.)
        p=sj(m.metric(s))
        comps=self.template(axisj(0,0),axisj(0,1),axisj(1,0),axisj(1,1),p,uJ)
        for upper in (True,False):
            loc=S if upper else self.L-S
            cutoff=1-Q((loc-.002)*(1/(self.rwidth-.002)))
            # A smooth saturating continuation of the donor's radial chart past .10.
            # The free annulus only uses it as an angular shape correction.
            x=loc.x[0]; y=np.maximum(x-.10,0.); w=.15
            z=(y/w)**4
            r=loc.compose(1+np.minimum(x,.10)+y/(1+z)**.25,
                          (1+z)**-1.25,-5*(y/w)**3/w*(1+z)**-2.25)
            c,sn=cos(uJ),sin(uJ)
            a=r*(c if upper else sn);b=r*(sn if upper else c)
            cc,dd=self.disk.curve(a.x[0])
            xb=a.compose(*cc);zb=a.compose(*dd)
            xyz=[xb,b,old.H-zb] if upper else [b,xb,-old.H+zb]
            rr,zz=self.disk.curve(r.x[0]);xr=r.compose(*rr);zr=r.compose(*zz)
            templ=(self.template(xr,r,old.H-zr,Jet(old.H),r,uJ) if upper else
                   self.template(r,xr,Jet(-old.H),-old.H+zr,r,uJ))
            comps=[v+cutoff*(D-Z) for v,D,Z in zip(comps,xyz,templ)]
        # Genuine signed spatial freedom with zero first jets on both meridians.
        t=S*(1/self.L)
        comps[2]+=self.amp*(25*np.sqrt(5)/16)*sin(Jet(np.pi)*t)**4*sin(2*uJ)**4*cos(2*uJ)
        out=field(comps)
        # Ultimate literal C² donor germs, before the C² extension from both mirrors.
        wts=[old.cutoff(s,self.hcore,self.axis.germ*.70),old.cutoff(self.L-s,self.hcore,self.axis.germ*.70)]
        wts[1][1]*=-1
        D=[self.disk.surface(np.minimum(s,.002),u,True,self.L),
           self.disk.surface(np.maximum(s,self.L-.002),u,False,self.L)]
        return old.World.blend(out,D,wts,2)

    def evaluate(self,s,u):
        s,u=np.atleast_1d(s),np.atleast_1d(u)
        v=old.reflected(u);Y=self.base(s,v);sj0=Jet(s[:,None],s=1.)
        for i,(C,F,G) in enumerate(self.curves):
            h=v-old.HALF*i;hj=Jet(h[None,:],u=1.)
            # Triangular convolution in s. It has exactly C(s) as its central
            # second u derivative but its Hessian costs only value differences.
            b=self.lam*h[None,:];ss=s[:,None]
            def ev(poly,t):
                cl=np.clip(t,0,self.L);res=poly(cl)
                if poly is G:
                    res=res+(t-cl)[...,None]*F(cl)
                if poly is C:
                    res=np.where(((t>=0)&(t<=self.L))[...,None],res,0.)
                return res
            gp,gm=ev(G,ss+b),ev(G,ss-b)
            fp,fm=ev(F,ss+b),ev(F,ss-b)
            cp,cm=ev(C,ss+b),ev(C,ss-b)
            z=2*self.lam**2
            vv=(gp+gm-2*G(ss))/z
            vs=(fp+fm-2*F(ss))/z
            vu=(fp-fm)/(2*self.lam)
            vss=(cp+cm-2*ev(C,ss))/z
            vsu=(cp-cm)/(2*self.lam)
            vuu=(cp+cm)/2
            mag=(hj*hj+.0001**2)**.5
            win=(1-Q((mag*(1/self.axwidth)-.35)*(1/.65)))
            scale=(self.lam*mag)**(-1)
            win=win*Q((sj0-self.hcore)*scale)*Q((self.L-self.hcore-sj0)*scale)
            correction=[win*Jet(*(z[...,k] for z in (vv,vs,vu,vss,vsu,vuu))) for k in range(3)]
            Y=Y+field(correction)
        x=np.where(np.cos(u)>=0,1.,-1.);y=np.where(np.sin(u)>=0,1.,-1.)
        for i,k in enumerate((0,0,1,0,1,2)):
            Y[i]*=((x*y)**k*np.array([x,y,np.ones_like(x)])).T[None,:,:]
        return Y

def circlelength(world,s,n):
    u=2*np.pi*np.arange(n)/n
    vals=[]
    for t in np.array_split(s,max(1,int(np.ceil(len(s)/20)))):
        U=world.evaluate(t,u)[2]
        vals.extend(2*np.pi*np.mean(np.linalg.norm(U,axis=-1),axis=1))
    return np.asarray(vals)


def field_measures(world,t,u):
    allrates=[];allk=[];allg=[];allrad=[];allare=[]
    for s in np.array_split(t,max(1,int(np.ceil(len(t)/16)))):
        J=world.evaluate(s,u)
        p=world.axis.metric(s)[0]
        ph=old.physical(J,p,s,u)
        allrates.extend(np.mean(np.linalg.norm(J[2],axis=-1),axis=1)/p)
        allk.append(float(np.nanmax(ph['curvature'])))
        allg.append(float(np.max(ph['gram'])))
        allrad.append(float(np.max(np.linalg.norm(J[0],axis=-1))))
        allare.append(float(np.min(ph['area'])))
    rates=np.array(allrates)
    i=np.argmax(abs(rates**2-1))
    return dict(fixed_leaf_angular_lower=abs(rates[i]**2-1),worst_ring_s=t[i],min_ratio=min(rates),
                max_ratio=max(rates),max_gram=max(allg),max_kappa=max(allk),
                max_radius=max(allrad),min_area=min(allare))


def main():
    start=time.time_ns();cfg=json.loads(Path(sys.argv[1]).read_text());d=Path(sys.argv[2]);out=Path(sys.argv[3])
    out.mkdir(parents=True,exist_ok=True)
    m=restore(d,cfg,old.Disk());parent=json.loads((d/'summary.json').read_text())
    prior=np.load(d/'model-0-held.npz')
    pu=prior['u']; ps=prior['s'];pp=prior['p'];U=prior['jets'][2]
    ratio=np.mean(np.linalg.norm(U,axis=-1),axis=1)/pp
    k=np.argmax(abs(ratio**2-1))
    result=dict(status="working",parent_summary_sha256=hashlib.sha256((d/'summary.json').read_bytes()).hexdigest(),
                parent_held_angular_only=dict(sample_relative_lower=abs(ratio[k]**2-1),s=ps[k],
                    midpoint_ratio=ratio[np.argmin(abs(ps-m.L/2))]),L=m.L,j=m.j,dwell=m.dwell,
                parents_repeated=dict(axis_displacement_roots=0,old_surface_builds=0,old_Green_or_PDE=0),
                scope="One frozen half-meridian reference, real polar disks and two physical axial splines. Finite geometry and balls on the new whole chart. No transfer of a diameter or normal certificate from another interpolation.")
    W=Native(m,cfg['field'])
    ss=np.unique(np.r_[old.make_stations(m,34,.38),m.L/2,.014,.043,.092,.17,.27,.39,
                        m.L-np.array([.014,.043,.092,.17,.27,.39])])
    u=2*np.pi*(np.arange(64)+.21)/64
    tests=[]
    # The same meridian height amplitude is free only away from the full donor and
    # the two axial two-jets. At the midpoint the complete circle length is convex
    # in this amplitude because its entire position is affine.
    def center(a):
        W.amp=a
        return circlelength(W,np.array([m.L/2]),256)[0]/(2*np.pi*m.metric(np.array([m.L/2]))[0][0])-1
    from scipy.optimize import brentq
    z0=center(0.); candidates=[0.]
    shots=[]
    for sign in (-1.,1.):
        end=sign*cfg['amp_limit']
        ze=center(end)
        shots.append([end,ze])
        if z0*ze<0:
            root=brentq(center,min(0,end),max(0,end),xtol=3.e-11)
            candidates.extend([.5*root,root])
        else:
            candidates.append(end)
    for amp in candidates:
        W.amp=float(amp)
        q=field_measures(W,ss,u)
        # Comparable dimensionless errors against the same g and same geometry budgets.
        score=max(q['max_gram'],max(0.,.273*q['max_kappa']-1.),
                  max(0.,q['max_radius']/1.555-1.))
        tests.append(dict(amplitude=amp,score=score,**q))
    best=min(tests,key=lambda item:item['score'])
    W.amp=best['amplitude']
    result.update(center_parent_amplitude_gap=z0,center_brackets=shots,amplitude_trials=tests,best=best)
    np.savez_compressed(out/'frozen-native-material-chart.npz',L=m.L,amplitude=W.amp,
                        field_parameters=json.dumps(cfg['field']),axis_nodes=m.nodes,
                        second_angular_residual0=W.curves[0][0].c,second_angular_residual1=W.curves[1][0].c,
                        residual_breaks=W.curves[0][0].x,frozen_clock_coef=m.coefW)
    old.write_json(out/'progress.json',result)
    for key,num,numu,shift,off in (('work',cfg['coarse_radial'],cfg['coarse_angles'],.32,0.),
                                    ('independent',cfg['held_radial'],cfg['held_angles'],.66,.43)):
        s=old.make_stations(m,num,shift)
        s=np.unique(np.r_[s,m.L/2,.015,.045,.095,.15,.26,.38,.48,
                          m.L-np.array([.015,.045,.095,.15,.26,.38,.48])])
        U=2*np.pi*(np.arange(numu)+off)/numu
        result[key]=old.read_layout(W,s,U,out,'native-'+key)
        rr=circlelength(W,s,numu)/ (2*np.pi*m.metric(s)[0])
        np.savez_compressed(out/('complete-ring-lengths-'+key+'.npz'),s=s,ratio=rr)
        i=np.argmax(abs(rr**2-1))
        result[key]['fixed_leaf_angular_lower']=dict(value=abs(rr[i]**2-1),s=s[i],
                                                    midpoint_ratio=rr[np.argmin(abs(s-m.L/2))])
        old.write_json(out/'progress.json',result)
    result['seams']=old.seam_and_axes(W,cfg)
    result['ordered']=old.ordered(W,cfg,out,0)
    D=result['ordered']['records']['diameter']['value']
    result['sampled_D_times_worst_curvature']=D*max(result[q]['max_curvature']['value'] for q in ('work','independent'))
    result['macro_unchanged']=parent['macro_quarter_turn_lower_from_donors']
    result['status']='complete';result['elapsed_ns']=time.time_ns()-start
    old.write_json(out/'summary.json',result)
    print('ROLLED_NATIVE_RETURN '+(out/'summary.json').read_text(),flush=True)
    for f in sorted(out.iterdir()):
        print('MEMBER',f.name,f.stat().st_size,hashlib.sha256(f.read_bytes()).hexdigest())


if __name__=='__main__':
    main()
