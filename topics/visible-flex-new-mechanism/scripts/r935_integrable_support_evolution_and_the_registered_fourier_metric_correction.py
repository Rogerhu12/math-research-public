"""Use the selected physical waist harmonics to produce an integrable spatial central annulus and a wide clamped return."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BPoly

from r935_actual_broad_shoulder_and_shared_closed_material import WAIST,step,step1
from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import A,B,LENGTH,clock
from r935_release_all_arclength_waist_harmonics_on_the_same_metric import parameters,section
from r935_cylindrical_radius_and_two_periodic_closure_equations import Table,controls


class HeatWaist:
    def __init__(self,shape,cfg):
        self.W=shape;self.F=shape.base;self.cfg=cfg
        self.j,a,b=parameters(shape.modes);q=shape.port
        f=1-self.j**2
        self.u=(a*f+q[1::2])/WAIST;self.v=(b*f+q[2::2])/WAIST
        self.anchor=float(q[0]-np.sum(self.v/self.j))
        self.k=np.arange(1,cfg['correct_modes']+1)
        p=np.arange(cfg['angles'])*2*np.pi/cfg['angles']
        w=shape.orbit(np.zeros_like(p),p,0.)['six']
        hard,data=section(p,q,shape.modes,gradient=False)
        center=w[:,0]-hard[:,0];self.center=center.mean(axis=0)
        self.actual_waist_center_spread=float(np.max(abs(center-self.center)))
        self.initial_support_radius_floor=data['curvature_radius_floor']
        self.quad=np.arange(cfg['quadrature_angles'])*2*np.pi/cfg['quadrature_angles']
        self.angles=p;self.smax=float(clock(np.array([cfg['join']]))[0][0])
        if not 0<cfg['join']<=A<B or not 0<self.smax<=LENGTH*(1+1.e-13):
            raise ValueError('the waist evolution must turn within the increasing central region')
        state=np.zeros(2+2*len(self.k),complex)
        self.solution=solve_ivp(self.rhs,(0.,self.smax),state,method='DOP853',rtol=cfg['rtol'],atol=cfg['atol'],
                                max_step=self.smax/cfg['ode_panels'],dense_output=True)
        if not self.solution.success:raise ArithmeticError(self.solution.message)

    def material(self,s):
        x=s/LENGTH;diff=self.F.r1-WAIST;D=WAIST+diff*step(x)
        d=diff*step1(x)/LENGTH;dd=diff*60*x*(1-x)*(1-2*x)/LENGTH**2
        if not (D>0 and abs(d)<1):raise ArithmeticError('vertical speed of the circular comparison is not positive')
        z=np.sqrt(1-d*d)
        return D,d,dd,z,-d*dd/z

    def support(self,D,theta):
        j=self.j;w=np.exp(-(j*j)*np.log(D/WAIST));u=self.u*w;v=self.v*w
        c=np.cos(theta[:,None]*j);sn=np.sin(theta[:,None]*j)
        wave=c*u+sn*v;rot=-sn*u+c*v
        lam=1+wave.sum(axis=1);lp=(rot*j).sum(axis=1);lpp=-(wave*j*j).sum(axis=1)
        if not np.all(lam>0):raise ArithmeticError('numerical inverse-curvature profile lost strict convexity')
        f=1-j*j
        h=D*(1+(wave/f).sum(axis=1));hp=D*(rot*j/f).sum(axis=1)
        lift=theta+(sn@(u/j)-c@(v/j))-self.anchor
        return lam,lp,lpp,h,hp,lift

    def inverse(self,D,p):
        w=np.exp(-(self.j**2)*np.log(D/WAIST));u=w*self.u/self.j;v=w*self.v/self.j
        span=np.sum(np.hypot(u,v))+8.e-14
        lo=p+self.anchor-span;hi=p+self.anchor+span
        for _ in range(52):
            t=(lo+hi)/2;angle=t[:,None]*self.j
            left=t+np.sin(angle)@u-np.cos(angle)@v<p+self.anchor
            lo=np.where(left,t,lo);hi=np.where(left,hi,t)
        return (lo+hi)/2

    def force(self,s,mat):
        D,d,dd,_,_=mat
        la,lp,lpp,_,_,p=self.support(D,self.quad)
        g=d/D
        loss=-.5*d*d*(la*la-1)
        ls=g*(lpp-lp*lp/la)
        slope=-d*dd*(la*la-1)-d*d*la*ls
        # This is the fixed-material derivative of the Fourier coefficient, evaluated by changing variables after differentiation.
        w=np.exp(-1j*p[:,None]*np.r_[0,self.k])*la[:,None]/len(self.quad)
        return loss@w,slope@w

    def rhs(self,s,state):
        n=len(self.k);mat=self.material(s);D,d,dd,z,zs=mat
        A0=self.force(s,mat)[0];V=state[2:2+n];Vs=state[2+n:]
        Vss=(zs/z)*Vs-(self.k**2-1)*dd/(D*z*z)*V-1j*self.k*A0[1:]/D
        return np.r_[z,A0[0].real/z,Vs,Vss]

    def rows(self,s,p):
        D,d,dd,z,zs=self.material(s);a=d/D;ad=dd/D-a*a
        theta=self.inverse(D,p);lam,lp,lpp,h,hp,lift=self.support(D,theta);rho=D*lam
        def axes(t):
            zero=np.zeros_like(t)
            return np.column_stack((np.cos(t),np.sin(t),zero)),np.column_stack((-np.sin(t),np.cos(t),zero))
        n,t=axes(theta);up=np.array([0.,0.,1.]);g=(1j*self.k)
        state=self.solution.sol(s);count=len(self.k);V=state[2:2+count];Vs=state[2+count:]
        A0,As=self.force(s,(D,d,dd,z,zs))
        Vss=zs/z*Vs-(self.k**2-1)*dd/(D*z*z)*V-g*A0[1:]/D
        W=(-D*Vs+d*(1-self.k**2)*V)/(g*z)
        Wr=(A0[1:]+d*g*Vs)/z;Wrr=(As[1:]+dd*g*Vs+d*g*Vss-zs*Wr)/z
        N,E=axes(p+self.anchor);eph=np.exp(1j*p[:,None]*self.k)
        def vec(u,v,w0,w):
            return (2*(eph@u).real)[:,None]*N+(2*(eph@v).real)[:,None]*E+(w0+2*(eph@w).real)[:,None]*up
        def lift_derivatives(V,Vs,Vss,W,Wr,Wrr):
            U=-g*V;Us=-g*Vs;Uss=-g*Vss
            q=vec(U,V,state[1].real,W)
            qs=vec(Us,Vs,A0[0].real/z,Wr)
            qss=vec(Uss,Vss,(As[0].real-zs*A0[0].real/z)/z,Wrr)
            qp=vec(g*U-V,g*V+U,0.,g*W)
            qsp=vec(g*Us-Vs,g*Vs+Us,0.,g*Wr)
            qpp=vec((g*g-1)*U-2*g*V,(g*g-1)*V+2*g*U,0.,g*g*W)
            return np.stack((q,qs,qp,qss,qsp,qpp),axis=1)
        theta_s=-a*lp/lam
        X=self.center+h[:,None]*n+hp[:,None]*t+state[0].real*up
        Xs=(a*rho)[:,None]*n+z*up
        Xp=D*t;Xpp=-(D/lam)[:,None]*n
        Xsp=d*t-(D*theta_s)[:,None]*n
        Xss=(ad*rho+a*a*D*(lam+lpp-lp*lp/lam))[:,None]*n+(a*rho*theta_s)[:,None]*t+zs*up
        H=np.stack((X,Xs,Xp,Xss,Xsp,Xpp),axis=1)
        delta=lift_derivatives(V,Vs,Vss,W,Wr,Wrr)
        # The comparison has the same physical center and the same material anchor. Diagnostics use all three signed entries.
        def components(six):
            e,b=six[:,1],six[:,2]/D
            return np.column_stack((np.sum(e*e,axis=1)-1,np.sum(e*b,axis=1),np.sum(b*b,axis=1)-1))
        cg=components(H+delta)
        tangent=np.stack((Xs,Xp/D),axis=1)
        circular=np.stack((d*N+z*up,E),axis=1)
        radial_motion=np.stack((delta[:,1],delta[:,2]/D),axis=1)
        def product(a,b):return a@b.transpose(0,2,1)
        linear=product(circular,radial_motion)+product(radial_motion,circular)
        remainder=product(tangent-circular,radial_motion)+product(radial_motion,tangent-circular)+product(radial_motion,radial_motion)
        Pi=A0[0].real+2*(eph@A0[1:]).real
        projected=np.zeros_like(linear);projected[:,0,0]=2*Pi
        oldR=product(tangent,tangent)-np.eye(2)
        sumcheck=oldR+projected+remainder
        return H,delta,dict(finite_angular_projection_tail=float(np.max(abs(oldR[:,0,0]+2*Pi))),
                  linearized_three_row_projection_debit=float(np.max(abs(linear-projected))),
                  measured_quadratic_and_cross_remainder=float(np.max(abs(remainder))),
                  whole_jet_identity_debit=float(np.max(abs(sumcheck[:,[0,0,1],[0,1,1]]-cg))),uncorrected_peak=np.max(abs(components(H)),axis=0).tolist(),
                  corrected_peak=np.max(abs(cg),axis=0).tolist(),inverse_debit=float(np.max(abs(lift-p))),
                  corrected_rms=np.sqrt(np.mean(cg*cg,axis=0)).tolist(),curvature_radius_floor=float(rho.min()))

    def bend(self,s,amp,pulse):
        x=s/self.smax
        if pulse:
            t=x*(1-x);l=1-2*x
            return amp*np.array([64*t**3,192*t*t*l/self.smax,(384*t*l*l-384*t*t)/self.smax**2])
        return amp*np.array([step(x),step1(x)/self.smax,60*x*(1-x)*(1-2*x)/self.smax**2])

    def place(self,s,vec,direction,angle,location):
        amp,pulse=angle;alpha,rate,acc=self.bend(s,amp,pulse)
        b=self.material(s)[3];vertical=np.array([0.,0.,1.]);axis=np.cross(vertical,direction)
        def R(v):
            return v*np.cos(alpha)+np.cross(axis,v)*np.sin(alpha)+np.sum(v*axis,axis=-1,keepdims=True)*axis*(1-np.cos(alpha))
        pos=vec[:,0]-(self.center+self.solution.sol(s)[0].real*vertical)
        v=vec[:,1];e=vec[:,2]
        kpos=np.cross(axis,pos);kv=np.cross(axis,v)
        # C'=b R e_z, with a fixed horizontal rotation axis. All derivatives use the same spatial map.
        return np.stack((location+R(pos),R(v+rate*kpos),R(e),
                         R(vec[:,3]+rate*(2*kv-b*np.cross(axis,vertical))+acc*kpos+rate**2*np.cross(axis,kpos)),
                         R(vec[:,4]+rate*np.cross(axis,e)),R(vec[:,5])),axis=1)

    def make_tables(self):
        c=self.cfg;p=self.angles;join=c['join'];lo=np.linspace(0.,join,c['radial_panels']+1)
        hi=np.linspace(join,B,c['return_panels']+1);knots=np.r_[lo,hi[1:]]
        y,pp=np.meshgrid(lo,p,indexing='ij')
        old=self.W.orbit(y,pp,0.)['six'];ss,ms,mys=clock(lo);proto=[];reads=[]
        for s in ss:
            h,delta,info=self.rows(float(s),p);proto.append((h,h+delta));reads.append(info)
        move=old[-1,:,0,:2].mean(axis=0)-proto[-1][0][:,0,:2].mean(axis=0)
        width=float(np.linalg.norm(move));direction=np.r_[move/width if width>1.e-10 else [1.,0.],0.]
        vertical=np.array([0.,0.,1.]);tables=[];costs=[];poses=[];prof=self.W.basis
        for tag,amp,pulse,correct,free in c['variants']:
            if width<=1.e-10:amp=0.
            def rhs(s,_):
                alpha=self.bend(s,amp,pulse)[0];b=self.material(s)[3]
                return b*np.array([np.sin(alpha),np.cos(alpha)])
            center=solve_ivp(rhs,(0.,self.smax),[0.,0.],method='DOP853',rtol=c['rtol'],atol=c['atol'],
                             t_eval=ss,max_step=self.smax/c['ode_panels'])
            if not center.success:raise ArithmeticError(center.message)
            loc=self.center+center.y[0,:,None]*direction+center.y[1,:,None]*vertical
            target=[self.place(float(t),row[int(correct)],direction,(amp,pulse),loc[i])
                    for i,(t,row) in enumerate(zip(ss,proto,strict=True))]
            dcap=np.zeros(prof.count)
            dz=float(np.mean(target[-1][:,0,2]-old[-1,:,0,2]))
            slot=c['pose_slot']
            if free:
                if prof.pairs[slot,1]>=join:raise ValueError('cap has not finished its lift before the central splice')
                dcap[prof.n+slot]=np.clip(dz,self.W.limits[0]-self.W.lift_end,self.W.limits[1]-self.W.lift_end)
            _,lifts=prof.motions(lo,dcap)
            d=[];actual_peaks=[];rmin=np.inf
            for i,z in enumerate(target):
                D=self.material(ss[i])[0];e=z[:,1];f=z[:,2]/D
                g=np.stack((np.sum(e*e,axis=1)-1,np.sum(e*f,axis=1),np.sum(f*f,axis=1)-1),axis=1)
                actual_peaks.append(np.max(abs(g),axis=0))
                rmin=min(rmin,float(np.linalg.norm(np.cross(e,f),axis=1).min()))
                xyz=z[:,0];v=ms[i]*z[:,1];a=ms[i]**2*z[:,3]+mys[i]*z[:,1]
                d.append(np.stack((xyz-old[i,:,0],v-old[i,:,1],a-old[i,:,3]))-lifts[i,:,None,None]*vertical)
            six0=target[0].copy()
            six0[:,1]*=ms[0];six0[:,4]*=ms[0]
            six0[:,3]=ms[0]**2*target[0][:,3]+mys[0]*target[0][:,1]
            initial_six_error=np.max(abs(six0-old[0]),axis=(0,2)).tolist()
            d=np.asarray(d);raw_start=float(np.max(abs(d[0])));d[0]=0.
            a,ay,ayy=d[-1];zero=np.zeros_like(a)
            C=BPoly(np.asarray(controls([a,ay,ayy,zero,zero,zero],B-join))[:,None],[join,B])
            tail=np.stack([C(hi[1:],nu=i) for i in range(3)],axis=1);tail[-1]=0.
            table=Table.from_grid(knots,np.concatenate((d,tail),axis=0));tables.append(table);poses.append(dcap)
            costs.append(dict(method=tag,finite_ode_center_end=loc[-1].tolist(),spatial_axis=direction.tolist(),
                        bend_amplitude=amp,pulse_returns_vertical=bool(pulse),actual_normalized_area_min=rmin,
                        prototype_component_max=np.max(actual_peaks,axis=0).tolist(),cap_lift_requested=dz,
                        measured_cap_lift=float(dcap.sum()),actual_waist_zero_jet_debit=raw_start,all_six_true_waist_traces=initial_six_error,
                        join_spatial_position_first_second=np.max(abs(d[-1]),axis=(1,2)).tolist(),
                        endpoint_spatial_jet_zero=float(np.max(abs(tail[-1])))))
        return tables,poses,dict(actual_ports=self.W.port.tolist(),waist_modes=self.W.modes,central_clock_end=self.smax,
                    center=self.center.tolist(),initial_center_spread=self.actual_waist_center_spread,
                    initial_support=self.initial_support_radius_floor,required_horizontal_splice_displacement=move.tolist(),
                    fixed_material_anchor=self.anchor,panels=c['radial_panels'],angular_nodes=len(p),terminal_join=join,
                    fully_shared_return_endpoint=B,full_model_jet_diagnostics=reads,finite_table_end_debits=costs,
                    ode_evaluations=int(self.solution.nfev),continuous_full_shell=False)


def stages(W,config):
    core=HeatWaist(W,config);tables,poses,meta=core.make_tables()
    from r935_registered_fourier_repair_of_all_three_actual_central_metric_components import CentralResidual
    try:
        response=CentralResidual(core)
        for aligned in (False,True):
            tbl,pose,info=response.stage(aligned)
            tables.append(tbl);poses.append(pose);meta['finite_table_end_debits'].append(info)
    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
        meta['actual_parent_response_error']=repr(exc)
    return tables,poses,meta
