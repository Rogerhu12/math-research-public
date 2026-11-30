"""Three-dimensional meridians with a prescribed downward middle tangent and a free positive terminal angle."""
import numpy as np
from scipy.interpolate import BPoly
from r935_spatially_rounded_meridians_between_a_tilted_disk_and_a_round_rim import MeridianField, primitive, step
from r935_two_positive_spatial_turn_handles_between_the_actual_material_endpoint_frames import SpatialTurns


class SlopeRay(MeridianField):
    weight = SpatialTurns.weight

    def __init__(self, body, params):
        super().__init__(body)
        self.params = list(params)+[0.]*(7-len(params))
        n = body['slope_clock_nodes']
        self.angles = np.linspace(-2*np.pi, 4*np.pi, 3*n+1)
        dat = self.state(self.angles)
        self.lifts = dat['lift']
        partial = np.diff(self.angles+self.lifts)/np.diff(self.angles)
        inner, middle, outer = dat['lengths'].T
        self.reading = dict(smallest_angular_secant=float(np.min(partial)),
            minimum_inner_open=float(inner.min()-self.e*self.gap),
            minimum_actual_middle=float(middle.min()),
            minimum_outer_open=float(outer.min()-self.e*self.gap),
            minimum_turn_sine=float(min(np.sin(dat['chi1']).min(),np.sin(dat['chi2']).min())),
            parameters=list(params), whole_circle_proven=False)
        if (self.reading['smallest_angular_secant']<=.001 or
            self.reading['minimum_inner_open']< -1e-12 or
            min(self.reading['minimum_actual_middle'],self.reading['minimum_outer_open'])<=1e-6 or
            self.reading['minimum_turn_sine']<=1e-5 or np.max(np.abs(self.lifts))>=np.pi-.01):
            raise ValueError('downward-slope route fails a sampled geometric or circle condition: '+str(self.reading))

    def state(self,v):
        v=np.asarray(v).ravel(); c=np.cos(v);s=np.sin(v);ct=np.cos(self.theta);st=np.sin(self.theta)
        T=np.stack((ct*c,s,-st*c),axis=1);d=np.hypot(ct*c,s);E=T[:,:2]/d[:,None];JE=E[:,::-1]*[-1.,1.]
        U0=np.stack((c,s),axis=1)
        pull,radial,twist,side,extension,flatten,spread=self.params
        # At the compressed bearings independently spread the endpoint direction,
        # move the whole line radially, and rotate its horizontal direction.
        m=pull*(U0-E)+(radial*s*s)[:,None]*E+(twist*np.sin(2*v)+side*s*s)[:,None]*JE
        if flatten or spread:
            from r935_spatially_rounded_meridians_between_a_tilted_disk_and_a_round_rim import angle_clock
            chi=np.arctan2(d,-T[:,2]);old=self.weight(chi);j=np.zeros_like(s);jp=np.zeros_like(s)
            for lo,hi in [(0.,self.ramp),(self.ramp,1-self.ramp),(1-self.ramp,1.)]:
                u=(lo+hi)/2+(hi-lo)/2*self.nodes;g=angle_clock(u,self.ramp)-.5
                j+=(hi-lo)/2*(np.cos(chi[:,None]*g)@self.weights)
                jp-=(hi-lo)/2*((np.sin(chi[:,None]*g)*g)@self.weights)
            wp=self.rho/(2*(1-self.ramp)*np.cos(chi/2))*(j+chi*jp+.5*chi*j*np.tan(chi/2))
            a0=self.a+self.e*self.gap+old;q0=self.height+a0*T[:,2]-self.body['repair_height']
            cr=q0-d*wp;r0=a0*d
            wanted=s[:,None]**2*(flatten*(self.body['repair_radius']-r0)[:,None]*E+spread*r0[:,None]*(U0-E))
            ray=(wanted*E).sum(axis=1);trans=(wanted*JE).sum(axis=1);mu=self.body['inverse_width']
            m+=((ray*cr/(cr*cr+mu*mu))[:,None]*E+(trans*q0/(q0*q0+mu*mu))[:,None]*JE)
        V=np.column_stack((m,-np.ones(len(s))));V/=np.linalg.norm(V,axis=1)[:,None]
        dot=(T*V).sum(axis=1);chi1=np.arctan2(np.linalg.norm(np.cross(T,V),axis=1),dot)
        w1=self.weight(chi1);first=self.e*self.gap+extension*(.25+.75*s*s)
        A=self.a+first+w1;L=(self.height+A*T[:,2])/(-V[:,2])
        H=A[:,None]*T[:,:2]+L[:,None]*V[:,:2];Hlen=np.linalg.norm(H,axis=1)
        if np.min(Hlen)<1e-8:raise ValueError('terminal bearing is undefined at a physical handle')
        U=np.column_stack((H/Hlen[:,None],np.zeros(len(s))))
        chi2=np.arctan2(np.linalg.norm(np.cross(V,U),axis=1),(V*U).sum(axis=1))
        w2=self.weight(chi2);middle=L-w1-w2;last=self.b-Hlen-w2
        lift=np.arctan2(c*U[:,1]-s*U[:,0],c*U[:,0]+s*U[:,1])
        return dict(T=T,U=U,V=V,chi1=chi1,chi2=chi2,lift=lift,lengths=np.column_stack((first,middle,last)),
                    line_origin_xy=A[:,None]*T[:,:2],line_origin_z=self.height+A*T[:,2],first_weight=w1,slope=m)

    def material(self,y,p):
        # Start with precisely the parent's bearing registration. The middle change
        # is conjugated by that old map, so zero slope reproduces the same labels.
        cp=np.cos(p);sp=np.sin(p);g0,g1=self.body['bearing_clock'];w=step((y-g0)/(g1-g0))
        ar=1+(np.cos(self.theta)-1)*w
        v0=np.arctan2(ar*sp,cp)
        z0=np.arctan2(np.sin(v0),np.cos(self.theta)*np.cos(v0))
        lift0=np.arctan2(np.sin(z0-v0),np.cos(z0-v0));target=v0+w*lift0
        # This finite implementation explicitly uses the monotone linear lift of the
        # sampled terminal clock as an inverse predictor, then corrects the exact lift.
        v=np.empty_like(p)
        for b in np.unique(w):
            ii=np.flatnonzero(w==b);v[ii]=np.interp(target[ii],self.angles+b*self.lifts,self.angles)
        tol=self.body['clock_difference']
        for _ in range(2):
            mid=self.state(v)['lift'];plus=self.state(v+tol)['lift'];minus=self.state(v-tol)['lift']
            jac=1+w*(plus-minus)/(2*tol)
            if np.min(jac)<=.0005:raise ValueError('nonpositive material inverse derivative on a used label')
            v-=(v+w*mid-target)/jac
        return v,target,w

    def position(self,y,p,details=False):
        y,p=np.broadcast_arrays(y,p);sh=y.shape;y=y.ravel();p=p.ravel()
        v,target,w=self.material(y,p);data=self.state(v)
        T,U,V=data['T'],data['U'],data['V'];c1,c2=data['chi1'],data['chi2']
        f,l,g=data['lengths'].T
        if np.min(f)<self.e*self.gap-1e-12 or np.min(l)<=0 or np.min(g)<=self.e*self.gap:
            raise ValueError('actual meridian segment shorter than its required open collar')
        l1=self.rho*c1/(1-self.ramp);l2=self.rho*c2/(1-self.ramp)
        total=f+l1+l+l2+g
        arc=self.gap*y+(total-self.gap)*step((y-self.e)/(1-2*self.e))
        def turn(a,b,angle,length,along):
            sin=np.sin(angle)
            if np.min(sin)<=1e-6:raise ValueError('numerically singular turn pair')
            e=(b-a*np.cos(angle)[:,None])/sin[:,None]
            z=primitive(np.clip(along/length,0.,1.),np.zeros_like(angle),angle,length,
                        self.ramp,self.nodes,self.weights)
            return z.real[:,None]*a+z.imag[:,None]*e
        start=np.array([0.,0.,self.height])+self.a*T
        X=start+np.minimum(arc,f)[:,None]*T+turn(T,V,c1,l1,arc-f)
        X+=np.clip(arc-f-l1,0.,l)[:,None]*V+turn(V,U,c2,l2,arc-f-l1-l)
        X+=np.clip(arc-f-l1-l-l2,0.,g)[:,None]*U
        if details:
            return X.reshape(*sh,3),dict(maximum_clock_residual=float(np.max(abs(v+w*data['lift']-target))),
                                          shortest_s=float(np.min(total)),longest_s=float(np.max(total)),**self.reading)
        return X.reshape(*sh,3)


class SpatialTable:
    def __init__(self,body,params,baseline):
        self.body=body;route=SlopeRay(body,params);self.report=route.reading
        n=body['slope_angles'];p=np.arange(n)*2*np.pi/n
        e=body['open_fraction'];ys=np.linspace(e,1-e,body['slope_radii']);h=body['slope_difference']
        self.k=np.arange((n+1)//2)
        if n%2!=1:raise ValueError('an odd angular table is required')
        # Finite tensor field defined by shared coefficient values and first two radial derivatives.
        def physical(y):
            return np.fft.rfft(route.position(y,p)-baseline.position(y,p),axis=0)/n
        jets=[];debts=[]
        for i,y in enumerate(ys):
            Z=physical(y)
            if i==0 or i==len(ys)-1:
                debts.append(float(np.max(abs(Z))))
                jets.append([np.zeros_like(Z),np.zeros_like(Z),np.zeros_like(Z)])
                continue
            left2,left,right,right2=(physical(y+j*h) for j in (-2,-1,1,2))
            jets.append([Z,(left2-8*left+8*right-right2)/(12*h),(-left2+16*left-30*Z+16*right-right2)/(12*h*h)])
        self.poly=BPoly.from_derivatives(ys,jets)
        self.report['endpoint_position_roundoff']=debts
        uu,pp=np.meshgrid(np.linspace(.02,.98,31),2*np.pi*(np.arange(83)+.331)/83,indexing='ij')
        direct,checks=route.position(uu,pp,True)
        err=direct.reshape(-1,3)-baseline.position(uu,pp).reshape(-1,3)-self.six(uu,pp)[:,0]
        self.report.update(checks);self.report['maximum_separate_value_error']=float(np.linalg.norm(err,axis=1).max())

    def six(self,y,p):
        y,p=np.broadcast_arrays(y,p);y=y.ravel();p=p.ravel()
        out=np.zeros((len(y),6,3));e=self.body['open_fraction']
        active=np.flatnonzero((y>e)&(y<1-e))
        for first in range(0,len(active),256):
            ii=active[first:first+256];x,ind=np.unique(y[ii],return_inverse=True)
            co=[self.poly(x,j)[ind] for j in range(3)]
            phase=np.exp(1j*p[ii,None]*self.k);phase[:,1:]*=2
            for j,(a,b) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                out[ii,j]=np.einsum('nk,nkd->nd',phase*(1j*self.k)**b,co[a]).real
        return out


def vertical_section_reading(route, count, offset, heights):
    """Read both principal curvatures and a signed pair on the true ruled portion, at common real heights."""
    from scipy.spatial import cKDTree
    v=(np.arange(count)+offset)*(2*np.pi/count)
    data=route.state(v);m=data['slope'];V=data['V']
    who=np.arange(count);k=np.fft.fftfreq(count,1/count)
    def derivative(X,j):
        return np.fft.ifft((1j*k[:,None])**j*np.fft.fft(X,axis=0),axis=0).real
    dm=derivative(m,1);Tz=np.column_stack((-m,np.ones(count)));Pvz=np.column_stack((-dm,np.zeros(count)))
    records=[];worst=0.;gap=np.inf
    for z in heights:
        line=(z-data['line_origin_z'])/V[:,2]
        good=(line>data['first_weight']+.0001)&(line<data['first_weight']+data['lengths'][:,1]-.0001)
        if good.sum()<3:continue
        P=np.column_stack((data['line_origin_xy']+(data['line_origin_z']-z)[:,None]*m,np.full(count,z)))
        Pv=derivative(P,1);Pvv=derivative(P,2);Tan=np.stack((Pv,Tz),axis=1)[good]
        W=np.cross(Tan[:,0],Tan[:,1]);size=np.linalg.norm(W,axis=1)
        if size.min()<1e-9:raise ValueError('sampled straight portion has a singular transverse chart')
        N=W/size[:,None];mat=Tan@Tan.swapaxes(1,2)
        H=np.zeros_like(mat);H[:,0,0]=np.einsum('ij,ij->i',N,Pvv[good])
        H[:,0,1]=H[:,1,0]=np.einsum('ij,ij->i',N,Pvz[good])
        L=np.linalg.inv(np.linalg.cholesky(mat));K=np.linalg.eigvalsh(L@H@L.swapaxes(1,2))
        flat=np.unravel_index(np.argmax(abs(K)),K.shape);at=who[good][flat[0]]
        kg=float(.4*abs(K[flat]));C=P[good];tree=cKDTree(C)
        local=None
        for sign in (-1,1):
            _,ij=tree.query(C+sign*.4*N,k=2)
            near=np.where(ij[:,0]==np.arange(len(C)),ij[:,1],ij[:,0])
            delta=C[near]-C;g=np.einsum('ij,ij->i',delta,delta)-.8*sign*np.einsum('ij,ij->i',delta,N)
            i=int(np.argmin(g));r=dict(gap=float(g[i]),source_v=float(v[who[good][i]]),
                target_v=float(v[who[good][near[i]]]),sign=sign)
            if local is None or r['gap']<local['gap']:local=r
        worst=max(worst,kg);gap=min(gap,local['gap'])
        records.append(dict(height=z,in_line_points=int(good.sum()),k_times_point_four=kg,angle=float(v[at]),pair=local))
    if not records:raise ValueError('no sampled middle straight segment meets the requested planes')
    return dict(maximum_k_tau_lower=worst,minimum_gap=gap,sections=records)
