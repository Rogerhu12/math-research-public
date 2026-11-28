"""R772 full physical three-Gram, three-curl, two high-circle and two-cap observations."""
from types import SimpleNamespace
import numpy as np
from r703_material_geometry_observer import cones,barrier
from r738_negative_tail_and_macro_source import THETA,FIRST,RATIO,A0,B0
from r748_single_height_development import RadialGrid
from r748_nested_true_material_height import grid_edges
from r758_material_jet_and_angles import vecjet
from r761_unrestricted_frame_and_solid import dot,cap_fields,projected_geodesic_rows
from r766_codazzi_physical_rows import physical,admissible
from r766_single_hermite_physical_surface import all_six,compared
from r767_integrated_material_rows import nested_labels,landmarks,digest
from r772_true_cap_rows import augmented_labels
from r772_full_development import canonical
from r772_polar_hermite_cap_bounds import cap_report


class Space:
    def __init__(self,stage):
        self.K=stage['K'];self.spans=stage['spans']
        self.native=nested_labels(self.K,stage['native_radial_labels'])
        self.labels=augmented_labels(self.native);self.size=4+len(self.labels)
    def prolong(self,old,x):
        table=dict(zip(old.labels,x[4:]))
        if not set(table)<=set(self.labels):raise ValueError('A previously paid material coordinate disappeared.')
        return np.r_[x[:4],[table.get(k,0.) for k in self.labels]]


def signed_vector(geo,key,i,k,shape):
    return vecjet(geo[key],i,k,shape)


class Frame:
    def __init__(self,source,sp,grid,phi,opt,order,depth):
        self.grid,self.r,self.phi=grid,grid.r,phi
        mat,self.cal=source.grid(grid,sp.native,opt,order,depth)
        self.original=SimpleNamespace(mat=mat)
    def read(self,sp,x):
        m=self.original.mat
        if not 1.e-5<x[3].real<.01:raise FloatingPointError('Actual nonzero high-circle interval left.')
        geo=canonical(self.grid,self.phi,m['w'],m['wp'],m['E'],m['Ep'],THETA,sp.labels,x[3:],self.cal)
        rr=self.r[:,None];mm=m['m'][:,None]
        f=lambda i,k:np.stack([signed_vector(geo,name,i,k,geo['shape']) for name in ('P','T','n')],axis=-1)
        R=tuple(f(0,k) for k in range(3));Sr=tuple(f(1,k) for k in range(3))
        P,T,N=[R[0][...,i] for i in range(3)];pp,tp=R[1][...,0],R[1][...,1]
        av=dot(Sr[0][...,0],N);ell=rr/mm*dot(Sr[0][...,1],N);k=dot(tp,N)
        return dict(rotation=R,rotation_slopes=Sr,a=av,ell=ell,k=k,
                    literal_Gauss=geo['literal_Jacobian_difference'],
                    actual_Xphi_errors=(pp-T/mm[...,None]-ell[...,None]*N,tp+P/mm[...,None]-k[...,None]*N),
                    polar_mask=geo['pure_polar_mask'],polar_radial_rows=geo['polar_radial_rows'],
                    signed_scale=geo['actual_scale'] if not np.iscomplexobj(x) else
                        -x[3]*geo['signed_lambert_scale'],canonical=geo)


class Field:
    def __init__(self,book,source,opt,stage,detail,sp):
        self.source,self.book,self.sp,self.detail=source,book,sp,detail
        h=opt['high_zero_window'];self.depth=opt['tail_depths'][detail]
        knots=list(landmarks(sp.native,h,THETA))
        for side,rim in ((-1,A0),(1,B0)):
            norm=RATIO[side]*np.ldexp(1/512,-FIRST[side])
            knots.extend(rim-side*norm*t for t in (.84,.90))
        self.grid=RadialGrid(grid_edges(opt,stage,detail,knots),opt['radial_orders'][detail])
        self.r=self.grid.r
        self.phi=np.arange(opt['angles'][detail])*(2*np.pi/opt['angles'][detail]);self.phi[len(self.phi)//2]=np.pi
        self.order=opt['generator_orders'][detail];self.opt=opt
        self.frame=Frame(source,sp,self.grid,self.phi,opt,self.order,self.depth);self.halved=None
        self.w=np.zeros(len(self.r));self.width=(np.r_[0.,np.diff(self.r)]+np.r_[np.diff(self.r),0.])/2
        for i,j,h in self.grid.cells:self.w[i+1:j]=h*self.grid.w
    def save_physical(self,frame,st,x,sp,which):
        key='r772_physical_'+which+'_'+digest(frame.r)+'_'+digest(frame.phi)+'_'+digest(x)
        g=st['frame'];geo=g['canonical']
        def pack():
            return dict(x=x,r=frame.r,phi=frame.phi,labels=sp.labels,actual_six=st['actual_six'],
                        design_P=st['design_P'],design_T=st['design_T'],design_n=st['design_n'],
                        actual_Gram=st['actual_Gram'],complete_curl=st['complete_curl'],
                        c=st['normal_scalar'],c_phi=st['normal_scalar_phi'],raw_rim=st['inner_and_outer_unadjusted_six'],
                        actual_H=geo['actual_H'].value,actual_D=geo['actual_D'].value,
                        H_r=geo['actual_H_r_fixed_raw_angle'],H_rr=geo['actual_H_rr_fixed_raw_angle'],
                        D_r=geo['actual_D_r_fixed_raw_angle'],D_tt=geo['actual_D_tt_fixed_radius'],
                        polar_chart=g['polar_mask'],canonical_variable=geo['actual_raw_t'].value,
                        genuine_g_evaluation=frame.original.mat,original_material=frame.cal['r767_receipt']['key'])
        if not self.book.has(key):self.book.once(key,'read',pack)
        return key
    def independent(self,sp,x,coarse):
        if self.halved is None:
            r=np.sort(np.r_[self.r,(self.r[:-1]+self.r[1:])/2])
            g=SimpleNamespace(r=r,independent_order=self.opt['independent_mass_order'])
            self.halved=Frame(self.source,sp,g,self.phi,self.opt,self.opt['independent_generator_order'],self.depth)
        half=self.halved;new=all_six(half,sp,x);report=compared(self.frame,half,coarse,new)
        deep=[cap_report(s,self.depth,half.r,half.original.mat,new['frame'],x[:3]) for s in (-1,1)]
        report['independent_bisected_shell']=physical(half.grid,self.phi,new,x,half.original.mat,deep)
        report['paid_full_bisected_physical_state']=self.save_physical(half,new,x,sp,'bisected')
        return report
    def evaluate(self,sp,x,opt,physical_read=True):
        arr=all_six(self.frame,sp,x);v=arr['actual_six'];g=arr['frame'];rad=self.r[:,None]
        m=self.frame.original.mat['m'];N=len(self.phi)
        rw=np.sqrt(self.width*self.r*m/np.sum(self.width*self.r*m));w=rw[:,None]/np.sqrt(N)
        rows=[];masks=[]
        def add(y,on=None):
            rows.append(y*w);masks.append(np.ones(y.shape,bool) if on is None else on)
        a,b,c=arr['actual_Gram'];emph=1+(a*a+2*b*b+c*c)/opt['peak_scale']**2
        for z in (a,np.sqrt(2)*b,c):add(z*emph)
        for z in np.moveaxis(arr['complete_curl'],-1,0):add(opt['curl_weight']*z)
        for i,z in enumerate(cones(v,THETA)[0]):
            threshold=opt['cone_guard'] if i<4 else opt['axis_guard']
            add(opt['geometry_weight']*barrier(threshold-z,.004),z.real<threshold)
        hi=[int(np.argmin(abs(self.r-u))) for u in (.085,.21)]
        if not np.array_equal(self.r[hi],np.array([.085,.21])):
            raise ArithmeticError('True R764 high circles are missing.')
        scale=g['signed_scale'];hs=[arr[k][hi]/scale for k in ('normal_scalar','normal_scalar_phi')]
        period=arr['design_T'].mean(axis=1);glob=[(rw[:,None]*period).ravel()]
        glob.extend(opt['high_weight']*z.ravel()/np.sqrt(N) for z in hs)
        for end in arr['inner_and_outer_unadjusted_six']:
            for rho,group in zip((8.,1.2,.08),end):
                for j,q in zip((1.,.4,.08),group):glob.append(rho*j*q.ravel()/np.sqrt(N))
        S=self.w@m;lg,lm=projected_geodesic_rows(S,x[:3],opt['length_meridians'],opt['length_directions'],opt['length_weight'])
        glob.append(lg);glob=np.concatenate(glob);rows=np.column_stack(rows);mask=np.column_stack(masks)
        read=None
        if physical_read:
            geo=g['canonical']
            deep=[cap_report(s,self.depth,self.r,self.frame.original.mat,g,x[:3]) for s in (-1,1)]
            read=physical(self.grid,self.phi,arr,x,self.frame.original.mat,deep)
            read.update(cap_six=arr['cap_six'],source_curvature_angle_connection=arr['diagnostics'],
                raw_rim_max=float(max(abs(z).max() for e in arr['inner_and_outer_unadjusted_six'] for t in e for z in t)),
                actual_center=x[:3],actual_high_physical_scale=scale,period_max=float(abs(period).max()),
                high_circle_periods=period[hi],high_c_over_e=[float(abs(z).max()) for z in hs],
                target_geodesic_bound_margin=lm,target_meridian_integral=float(S),
                all_three_complete_curl_component_peaks=np.max(abs(arr['complete_curl']),axis=(0,1)),
                all_three_actual_Gram_peaks=[float(abs(z).max()) for z in (a,b,c)],
                actual_caps_and_generator_margins=geo['canonical_positive_bounds'],actual_bridge=geo['bridge_chart_bounds'],
                implicit_jet_residuals=geo['implicit_jet_residuals'],
                true_ray_observation_summary=self.frame.cal['r772_ray_packet'][1],
                paid_radii=len(self.r),paid_material_angles=N,actual_row_layout=rows.shape,
                actual_normal_curl_and_phi_peaks=[float(abs(arr[k]).max()) for k in ('normal_scalar','normal_scalar_phi')])
            if self.detail==2:
                read['paid_full_cross_physical_state']=self.save_physical(self.frame,arr,x,sp,'cross')
                read['independent_halfstep_and_actual_ODE_defect']=self.independent(sp,x,arr)
        return dict(rows=rows,active=mask,global_rows=glob,read=read,
                    norm=float(np.linalg.norm(np.r_[rows.real.ravel(),glob.real])))


def strict(o,opt):
    return (o['shell_pass'] and o['target_geodesic_bound_margin']>=0 and
            max(o['eta'],o['raw_rim_max'],o['period_max'],*o['high_c_over_e'],
                *o['all_three_complete_curl_component_peaks'],
                *o['source_curvature_angle_connection']['complete_frame_angular_connection'])<opt['goal']
            and max(max(z) for z in o['cap_six'])<opt['rim_tolerance'])
