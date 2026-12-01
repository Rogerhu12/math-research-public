"""Test timed finite Cartesian jet corrections around the actual shoulder, contacts, and labeled motion."""
import argparse,json
from fractions import Fraction
from pathlib import Path
from time import perf_counter_ns
from tempfile import TemporaryDirectory
import numpy as np
from scipy.spatial import cKDTree
from r940c_restore_the_harmonic_disk_and_take_joint_physical_and_material_steps import current,Meridian,ID
from r940c_corotating_material_neighborhoods_and_opposed_spatial_phase_rates import Repair
from r940c_spatial_fields_at_both_ends_of_the_material_displacement_for_the_nineteen_step_surface import source
from r940c_timelike_lifts_and_global_spatial_boosts_of_the_true_material_sphere import Body
from r940c_replay_the_bipolar_parent_and_integrate_each_actual_normal_force_time import GreenReturn
from r940c_continue_the_actual_green_body_by_a_zero_resultant_scalar_force_and_three_poisson_positions import material_at,keys
from r940c_the_actual_fixed_metric_laplacian_and_quadratic_hopf_rows_on_the_whole_sphere import ForceParent
from r940c_corotating_material_neighborhoods_and_opposed_spatial_phase_rates import site
from r940c_minimax_at_the_true_curvature_and_ordered_shoulder_partner_with_two_alignment_components import observe
from r940c_continue_the_actual_nineteen_step_body_at_the_measured_shoulder_pair_and_material_curvature_peak import small
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940c_space_time_hermite_corrections_on_the_marked_material_sphere import StrongReturn,Correction,tangent_frame
from r940c_physical_space_time_jet_requests_at_curvature_contacts_and_two_moving_endpoints import Active
from r940b_integrable_whole_sphere_cartesian_fields_from_finite_width_asymptotic_normal_requests import FiniteCones,OrderedBallCones,DiameterChange
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import SCIENCE,STACK,measured,listify

from r940c_two_material_moments_in_the_measured_periodic_kernel_after_curvature_repair import signed_moves
from r940c_periodic_whole_position_corrections_from_measured_asymptotic_directions import normal_fields,common_value_modes
from r940c_registered_whole_reference_sphere_and_a_smooth_time_path_of_rigid_alignments import pose_knots,RegisteredReference
from scipy.spatial import ConvexHull
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration,diameter
from r940b_leave_the_stationary_physical_metric_along_a_full_time_quadratic_spatial_path import geometry,label
from r940c_common_integer_material_rotations_of_each_true_spatial_candidate import MODES,Windings
from r938_two_rigid_parities_for_the_labelled_material_amplitude import matrix_lower
from r940c_finite_transverse_world_shears_for_ordered_normal_balls_and_two_jet_repair import proposals as shear_proposals



@measured('R940C_two_rational_material_witnesses_at_the_same_true_positive_phase_and_reference_pole_path_budget')
def conditional_material(d,q,rec):
    # Two components can use different probability measures. Both are on the same time and fixed labels.
    # 4.261 exceeds .3*14.2*sqrt(1+1e-6); the actual binary-to-exact endpoint errors enter additively.
    a=rec['alignment']
    if a is None:return dict(binary_lower_millionths=0,reason='no registered nonzero phase')
    j,source,target,components=a;result=[];parts=d.parts(q)
    for c in components:
        h=np.asarray(c['indices'],int);a0=np.asarray(source)[h];a1=np.asarray(target)[h]
        X=d.value(parts,a0,0,False)[:,0];Y=d.value(parts,a1,j,False)[:,0];w=np.asarray(c['weights'])
        top=max(0,int(np.floor(np.sqrt(max(0.,c['lower_squared']))*1.e6))-1)
        P=int(c['parity'])
        if not matrix_lower(X,Y,P,w,Fraction(top,10**6)):
            low=0;hi=top
            while hi-low>1:
                k=(hi+low)//2
                if matrix_lower(X,Y,P,w,Fraction(k,10**6)):low=k
                else:hi=k
            top=low
        result.append(dict(parity=P,binary_lower_millionths=top,positive_integer_masses=np.rint(w*2**24).astype(int),
            first_labels=[label(d,i) for i in a0],positive_phase_storage_labels=[label(d,i) for i in a1],
            initial_position_binary=X,current_position_binary=Y))
    lo=min(row['binary_lower_millionths'] for row in result)
    return dict(phase_index=j,material_angle_grid=d.angles,binary_lower_millionths=lo,components=result,
        fixed_reference_intrinsic_diameter_upper='71/5',reference_relative_metric_requirement='1000001/1000000',
        available_combined_position_error_millionths_over_4_261=lo-4261000,
        continuous_first_metric_verified=False,position_errors_to_continuous_endpoints_certified=False)

@measured('R940C_registered_geometry_at_one_common_initial_pooled_diameter')
def observe_floor(d,q,steps,full,floor):
    d.prepare_parent(steps)
    if np.any(q):d.prepare_correction(steps)
    ix=np.arange(d.n);parts=d.parts(q);y0=d.value(parts,ix,0,False);P0=y0[:,0];D,dp=diameter(P0)
    active_older=np.linalg.norm(P0[d.oldpair[0]]-P0[d.oldpair[1]])
    if active_older>D+1e-10:raise ArithmeticError('diameter omitted a sampled witness')
    if not d.located:raise ValueError('the recorded diameter pair was not located on this rule')
    safe=max(D,active_older)
    if np.max(abs(q))==0:safe=max(safe,d.old_d)
    safe=max(safe,floor)
    keep=np.unique(np.r_[np.linspace(0,d.n-1,770,dtype=int),np.argmax(P0,axis=0),np.argmin(P0,axis=0),dp,d.oldpair])
    wind=Windings(d,P0,keep,safe)
    rec=dict(D=safe,sampled_D=D,older_chord=active_older,dp=dp,prior_witness_found=d.located,eta=0.,curvature=0.,
             ball=None,lower=0.,upper=0.,phases=[],ratio=0.,alignment=None,angles=d.angles)
    for j in range(0,d.angles,d.angles//steps):
        z=d.value(parts,ix,j,False);E,K,V,L,N=spectra(z,d.target(ix,j,False))
        en=np.max(abs(E),axis=1);kn=np.max(abs(K),axis=1)*(.1*safe);i=int(np.argmax(en));b=int(np.argmax(kn))
        step=dict(j=j,eta=en[i],curvature=kn[b],metric_site=label(d,i),curvature_site=label(d,b),
                  active=np.unique(np.r_[np.argsort(en)[-20:],np.argsort(kn)[-24:],d.hot]))
        rec['eta']=max(rec['eta'],en[i]);rec['curvature']=max(rec['curvature'],kn[b])
        if full:
            r=None
            worst,pairs=geometry(d,z,safe)
            for i,k,sign in d.contact:
                v=z[k,0]-z[i,0];de=float(2*sign*.1*safe*(N[i]*d.orientation[i])@v-v@v)
                pairs.append(dict(kind='carried',sign=sign,source=label(d,i),target=label(d,k),defect=de))
            step['pairs']=pairs;worst=max(pairs,key=lambda x:x['defect'])
            rec['ball']=worst['defect'] if rec['ball'] is None else max(rec['ball'],worst['defect'])
            if j:
                orig=d.shift(keep,j);r=registration(P0[orig],z[keep,0],22)
                if r['lower']>=rec['lower']:rec['lower']=r['lower'];rec['alignment']=(j,orig,keep,r['components'])
                rec['upper']=max(rec['upper'],r['finite_upper'])
            wind.phase(j,z,r)
        rec['phases'].append(step)
    rec['windings']=wind.summaries();rec['winding_keep']=keep
    rec['ratio']=rec['lower']/safe
    return rec



@measured('R940C_actual_initial_diameter_among_all_labels_of_all_eight_rules_with_both_changing_ends')
def pooled_diameters(mesh,rules,selected,outcomes,training):
    keys=[None,*selected];points={k:[] for k in keys};labels={k:[] for k in keys}
    for j,rule in enumerate(rules):
        d=training[j] if j in training else mesh(rule)
        ix=np.arange(d.n);whole=d.base(ix,0);y=whole[:,0]
        for key in keys:
            if key is None:z=y
            else:
                i,s=key;kernel,co=outcomes[i]
                if kernel.fixed_initial:z=y
                elif hasattr(kernel,'zero_positions'):
                    target=kernel.zero_positions(d,ix,co,whole)
                    check=np.array([0,d.n//2,d.n-1])
                    literal=kernel.physical_delta(d,check,0,co,whole[check])[:,0]
                    if not np.allclose(target[check],literal,rtol=3.e-10,atol=3.e-11):
                        raise ArithmeticError('reference zero-phase positions disagree with their physical six')
                    z=y+s*target
                else:
                    target=kernel.position(d.sphere[:,0],0.,co)
                    check=np.array([0,d.n//2,d.n-1])
                    literal=kernel.value(d.sphere[check],0.,co)[:,0]
                    if not np.allclose(target[check],literal,rtol=3.e-10,atol=3.e-11):
                        raise ArithmeticError('zero-phase diameter positions disagree with the full two-jet')
                    z=y+s*target
            h=ConvexHull(z).vertices;points[key].append(z[h])
            labels[key].extend((str(d.names[k]),*map(float,d.material[k])) for k in h)
    ans={}
    remembered=max(training.values(),key=lambda grid:grid.old_d)
    fixed_labels=[label(remembered,i) for i in remembered.oldpair]
    for k in keys:
        P=np.concatenate(points[k]);D,(i,j)=diameter(P)
        pair=[labels[k][i],labels[k][j]]
        if (k is None or outcomes[k[0]][0].fixed_initial) and remembered.old_d>D:
            D=remembered.old_d;pair=fixed_labels
        ans[k]=(D,pair)
    return ans


def union_view(measures,D):
    return dict(D=float(D),eta=max(r['eta'] for r in measures),curvature=max(r['curvature'] for r in measures),
                ball=max(r['ball'] for r in measures),ratio=max(r['lower'] for r in measures)/D)


def small_with_windings(r):
    z=small(r)
    z.pop('winding_keep',None)
    if 'windings' in r:z['windings']=r['windings']
    return z


def metric_and_material_union(readings,D,winding):
    values=list(readings)
    u=union_view(values,D)
    if not winding:return u
    rows=[next(w for w in z['windings'] if w['winding']==winding) for z in values]
    u.update(eta=max(w['eta'] for w in rows),ratio=max(w['lower'] for w in rows)/D)
    return u


@measured('R940C_two_true_rigid_components_on_the_selected_relabelled_material_witness')
def held_material_record(d,q,rec,m):
    if not m:return rec
    found=next(w for w in rec['windings'] if w['winding']==m)
    j=int(found['lower_phase']);idx=rec['winding_keep']
    old=d.shift(idx,(1+m)*j);parts=d.parts(q)
    X=d.value(parts,old,0,False)[:,0];Y=d.value(parts,idx,j,False)[:,0]
    a=registration(X,Y,32)
    return dict(rec,alignment=(j,old,idx,a['components']),true_selected_winding=m,
                selected_winding_held_out=found)


def keeps_earned(r,b):
    return np.isfinite([r[k] for k in ('eta','curvature','ball','ratio')]).all() and (
        b['curvature']>1. or r['curvature']<=1.) and (b['ball']>1.e-8 or r['ball']<=1.e-8)

RULES=((49,64,.413,8),(74,120,.785,24),(86,136,.387,17),(95,152,.619,19),(104,168,.481,21),(115,184,.537,23),(127,200,.369,25))
NEW=(139,216,.719,27)

def score(r):
    return 2*max(0.,r['eta']-1.e-6)+4*max(0.,r['curvature']-1.)+65*max(0.,r['ball'])+1.5*max(0.,.3-r['ratio'])


def useful(r,b):
    return (np.isfinite([r[k] for k in ('eta','curvature','ball','ratio')]).all() and
            (b['ratio']<.3 or r['ratio']>=.3) and score(r)<score(b)-1.e-10)


def actual_sites(st):
    old=st['material_sites'];hot=list(map(keys,old));cp=[(keys(i),keys(j),s) for i,j,s in st['ordered_pairs']]
    rr=(st['updates'][-1]['observations'] if st['updates'] else st['parent_on_augmented_grids'])+[st['held_out']]
    D=-1.
    for rule,r in zip(RULES,rr,strict=True):
        n,k,off,_=rule
        pair=[material_at(n,k,off,old,int(v)) for v in r['dp']];hot.extend(pair)
        if r['sampled_D']>D:dp=pair;D=r['sampled_D']
        v=r['max_pair'];src,dst=keys(v['source']),keys(v['target']);cp.append((src,dst,v['sign']))
        for nm,t,p in (src,dst,keys(r['metric_location']),keys(r['curvature_location'])):
            hot.append((nm,t,p))
            if nm in ('tube','lower','upper'):
                for dt,da in ((-.005,0.),(-.001,0.),(.001,0.),(.005,0.),(0.,-.015),(0.,.015)):
                    if 0<t+dt<(6.5 if nm=='tube' else 1.):hot.append((nm,t+dt,p+da))
    if not st['updates'] and float(st['old_D'])>D:
        dp=[keys(v) for v in st['diameter_labels']];D=float(st['old_D']);hot.extend(dp)
    return list(dict.fromkeys(hot)),list(dict.fromkeys(cp)),dp,D


def best_parity(C,parity):
    u,_,v=np.linalg.svd(C,full_matrices=False)
    s=np.ones(3);s[-1]=parity*(1. if np.linalg.det(u@v)>=0 else -1.)
    return (u*s)@v


class Gallery:
    @measured('R940C_genuine_neighbouring_material_labels_and_noncentral_phases_around_the_new_space_time_jets')
    def __init__(self,d,active,kernel,coef):
        self.d=d;self.training=active.training_parent_grids;self.parts=[];self.pairs=[];self.props=[];self.D=active.D
        if not hasattr(d,'gallery_stencils'):d.gallery_stencils={}
        cache_key=(id(active),kernel.width,kernel.clock,hasattr(kernel,'physical_delta'))
        stored=d.gallery_stencils.get(cache_key)
        if stored is not None:
            base,self.pairs,self.chords,self.mass_designs,self.sizes=stored
            for j,mid,ix,Y,g,ori in base:
                self.parts.append((j,mid,Y,d.delta_at(kernel,coef,ix,j,Y),g,ori))
            return
        tree=cKDTree(d.sphere[:,0]);sets={};phases=[]
        def at(angle):return int(np.rint(angle*d.angles/(2*np.pi)))%d.angles
        def add(j,i):sets.setdefault(j,set()).add(int(i))
        centre_ids=[]
        for v in active.nodes:
            s=v['sphere'][0];u,vv=tangent_frame(s)
            centre_ids.append(site(d.names,d.material,v['material']))
            n=[]
            for dist in (.24*kernel.width,.62*kernel.width):
                for a in (u,-u,vv,-vv,(u+vv)/np.sqrt(2),(-u+vv)/np.sqrt(2)):
                    n.append(np.cos(dist)*s+np.sin(dist)*a)
            _,near=tree.query(n);mid=centre_ids[-1]
            for dt in (-.55*kernel.clock,-.22*kernel.clock,0.,.22*kernel.clock,.55*kernel.clock):
                j=at(v['phase']+dt)
                for i in np.r_[mid,near]:add(j,i)
        for a,b,sign in active.contacts:
            v=active.nodes[a]
            for dt in (-.22*kernel.clock,0.,.22*kernel.clock):
                j=at(v['phase']+dt);i,k=centre_ids[a],centre_ids[b];add(j,i);add(j,k);self.pairs.append((j,i,k,sign))
        self.mass_designs=active.seed_mass_designs
        for j,mid,w,parity in self.mass_designs:
            for i in mid:add(0,i);add(j,i)
        self.chords=[]
        for a,b,w,u in active.chords:
            x=np.array([centre_ids[i] for i in a]);y=np.array([centre_ids[i] for i in b]);j=at(active.nodes[b[0]]['phase'])
            for i in x:add(0,i)
            for i in y:add(j,i)
            self.chords.append((j,x,y,w))
        if hasattr(kernel,'physical_delta'):
            dense=np.unique(np.r_[np.linspace(0,d.n-1,140,dtype=int),d.hot])
            for j in sorted(d.parent_phases)[::4]:
                for i in dense:add(j,i)
        self.sizes={};base=[]
        for j,items in sorted(sets.items()):
            mid=np.array(sorted(items));ix=d.shift(mid,-j);phase=2*np.pi*j/d.angles
            Y=d.base(ix,j);Z=d.delta_at(kernel,coef,ix,j,Y);g=d.target(ix,j,False)
            ori=d.orientation[ix];self.parts.append((j,mid,Y,Z,g,ori));self.sizes[j]=len(mid)
            base.append((j,mid,ix,Y,g,ori))
        d.gallery_stencils[cache_key]=(base,self.pairs,self.chords,self.mass_designs,self.sizes)

    def read(self,s):
        eta=0.;kk=0.;ball=-np.inf;mom=0.;D=self.D;arr={};linear=quad=0.
        for j,mid,Y,Z,g,ori in self.parts:
            q=Y+s*Z;E,K,_,L,N=spectra(q,g);eta=max(eta,float(abs(E).max()));kk=max(kk,float(.1*D*abs(K).max()))
            arr[j]=(mid,q[:,0],N*ori[:,None])
            A=L@Y[:,1:3];dA=s*(L@Z[:,1:3])
            dG=A@dA.swapaxes(1,2)+dA@A.swapaxes(1,2)
            linear=max(linear,float(abs(np.linalg.eigvalsh(dG)).max()))
            quad=max(quad,float(np.linalg.eigvalsh(dA@dA.swapaxes(1,2))[:,-1].max()))
        for j,i,k,sign in self.pairs:
            ids,pos,N=arr[j];a,b=np.searchsorted(ids,[i,k]);v=pos[b]-pos[a]
            ball=max(ball,2*.1*D*sign*N[a]@v-v@v)
        for j,x,y,w in self.chords:
            i0,P,_=arr[0];ij,Q,_=arr[j];xv=P[np.searchsorted(i0,x)];yv=Q[np.searchsorted(ij,y)]
            mom=max(mom,float(abs(np.linalg.norm(w@(yv-yv[0]))-np.linalg.norm(w@(xv-xv[0])))))
        pair_bounds=[]
        for j,ids,w,parity in self.mass_designs:
            p,X,_=arr[0];q,Y,_=arr[j];X=X[np.searchsorted(p,ids)];Y=Y[np.searchsorted(q,ids)]
            X=X-w@X;Y=Y-w@Y
            C=(Y*w[:,None]).T@X
            S=w@(np.sum(X*X,axis=1)+np.sum(Y*Y,axis=1))
            R=best_parity(C,parity)
            pair_bounds.append(float(np.sqrt(max(0.,S-2*np.sum(R*C)))))
        if len(pair_bounds)==2:mom=max(mom,min(pair_bounds))
        return dict(eta=eta,curvature=kk,ball=0. if not np.isfinite(ball) else float(ball),ratio=mom/D,
                    gallery_both_parity_material_lower=pair_bounds,ratio_is_gallery_bound_over_model_diameter=True,full_sampled_linear_Gram=linear,full_sampled_quadratic_Gram=quad)

    @measured('R940C_actual_neighbor_principal_values_and_ordered_ball_normals_in_the_joint_kernel_space')
    def mix(self,kernel,modes,norms,budget):
        from scipy.optimize import linprog
        J=[];rhs=[];classes=[];phase={};cones=[];ball_cones=[]
        diameter_change=None
        if not kernel.fixed_initial:
            blocks=[]
            for d in self.training:
                ix=np.arange(d.n);x=d.base(ix,0)
                if hasattr(kernel,'zero_positions'):
                    cols=[kernel.zero_positions(d,ix,c,x) for c in modes]
                else:
                    cols=[kernel.position(d.sphere[:,0],0.,c) for c in modes]
                blocks.append(np.stack(cols,axis=-1))
            diameter_change=DiameterChange(np.concatenate(blocks))
        pair_labels={}
        for j,a,b,sign in self.pairs:
            pair_labels.setdefault(j,set()).update(((a,b),(b,a)))
        def put(kind,m,b):
            m=np.atleast_2d(m);J.extend(m);rhs.extend(np.broadcast_to(b,(len(m),)));classes.extend([kind]*len(m))
        for j,mid,Y,_,g,ori in self.parts:
            ix=self.d.shift(mid,-j)
            if hasattr(kernel,'several'):
                Z=kernel.several(self.d.sphere[mid],2*np.pi*j/self.d.angles,modes)
            else:Z=np.stack([self.d.delta_at(kernel,c,ix,j,Y) for c in modes],axis=-1)
            phase[j]=(mid,Y,Z,ori);E,K,V,L,N=spectra(Y,g)
            cones.append(FiniteCones(Y,Z,L,V,.1*self.D,diameter_change))
            if j in pair_labels:
                pairs=[tuple(np.searchsorted(mid,list(pair))) for pair in pair_labels[j]]
                ball_cones.append(OrderedBallCones(Y,Z,pairs,self.D,diameter_change))
            T=Y[:,1:3];I=T@T.swapaxes(1,2);A=L@T
            dT=np.einsum('nij,njdk->nidk',L,Z[:,1:3]);_,W=np.linalg.eigh(A@A.swapaxes(1,2))
            for h in range(2):
                v=W[:,:,h];a=np.einsum('ni,nic->nc',v,A);da=np.einsum('ni,nick->nck',v,dT)
                ge=2*np.einsum('nc,nck->nk',a,da)
                wt=V[:,:,h];hh=np.stack((wt[:,0]**2,2*wt[:,0]*wt[:,1],wt[:,1]**2),axis=1)
                B=np.einsum('nh,nhc->nc',hh,Y[:,3:]);oldtan=np.einsum('ng,ngc->nc',wt,T)
                gam=np.linalg.solve(I,(T@B[:,:,None]))[:,:,0]
                dz=np.einsum('nh,nhck->nck',hh,Z[:,3:])-np.einsum('ng,ngck->nck',gam,Z[:,1:3])
                dt=np.einsum('ng,ngck->nck',wt,Z[:,1:3])
                kap=.1*self.D*(np.einsum('nc,nck->nk',N,dz)-2*K[:,h,None]*np.einsum('nc,nck->nk',oldtan,dt))
                for sign in (-1,1):
                    put(0,sign*ge,-sign*E[:,h])
                    put(1,sign*kap,1.-sign*.1*self.D*K[:,h])
        for j,i,k,sign in self.pairs:
            ix,Y,Z,ori=phase[j];a,b=np.searchsorted(ix,[i,k]);gap=Y[b,0]-Y[a,0];v=Y[a,1:3]
            n=np.cross(v[0],v[1]);n*=ori[a]/np.linalg.norm(n);r=.1*self.D
            h=np.linalg.solve(v@v.T,v@gap);dn=-np.einsum('i,d,idk->k',h,n,Z[a,1:3])
            f=2*r*sign*n@gap-gap@gap
            df=2*(r*sign*n-gap)@(Z[b,0]-Z[a,0])+2*r*sign*dn
            scale=max(1.e-4,gap@gap);put(2,df/scale,-f/scale)
        signs=np.array(np.meshgrid([-1.,1.],[-1.,1.],[-1.,1.])).reshape(3,-1).T
        for j,x,y,w in self.chords:
            ix,Y,Z,_=phase[0];iy,W,Q,_=phase[j];a=np.searchsorted(ix,x);b=np.searchsorted(iy,y)
            xx=w@(Y[a,0]-Y[a[0],0]);yy=w@(W[b,0]-W[b[0],0]);u=yy/max(1.e-14,np.linalg.norm(yy))
            dx=np.einsum('n,nck->ck',w,Z[a,0]-Z[a[0],0]);dy=np.einsum('n,nck->ck',w,Q[b,0]-Q[b[0],0])
            if np.linalg.norm(xx)>np.linalg.norm(yy):
                xx,yy,dx,dy=yy,xx,dy,dx
                u=yy/max(1.e-14,np.linalg.norm(yy))
            put(3,(signs@dx-u@dy)/self.D,(u@yy-signs@xx)/self.D-.3)
        mass_pencils=[]
        for j,ids,w,parity in self.mass_designs:
            ix,P,Z,_=phase[0];iy,Q,H,_=phase[j]
            aa=np.searchsorted(ix,ids);bb=np.searchsorted(iy,ids)
            x=P[aa,0];y=Q[bb,0];x=x-w@x;y=y-w@y
            dx=Z[aa,0];dy=H[bb,0];dx=dx-np.einsum('i,ick->ck',w,dx);dy=dy-np.einsum('i,ick->ck',w,dy)
            C=(y*w[:,None]).T@x
            dC=np.einsum('n,nik,nj->ijk',w,dy,x)+np.einsum('n,ni,njk->ijk',w,y,dx)
            S=float(w@(np.sum(x*x,axis=1)+np.sum(y*y,axis=1)))
            dS=2*(np.einsum('n,ni,nik->k',w,x,dx)+np.einsum('n,ni,nik->k',w,y,dy))
            mass_pencils.append((parity,C,dC,S,dS))
        unit=.6*self.D**2
        def support(Q,C,dC,S,dS):
            return (2*np.einsum('ij,ijk->k',Q,dC)-dS)/unit,(S-2*np.sum(Q*C)-(.3*self.D)**2)/unit
        for p,C,dC,S,dS in mass_pencils:
            row,bnd=support(best_parity(C,p),C,dC,S,dS);put(3,row,bnd)
        n=len(modes)
        # Triangle bound on the true kernel norm of a mixed spatial field.
        bounds=np.zeros((2*n+1,2*n+4));bounds[:n,:n]=np.eye(n);bounds[n:2*n,:n]=-np.eye(n)
        bounds[:n,n:2*n]=-np.eye(n);bounds[n:2*n,n:2*n]=-np.eye(n);bounds[-1,n:2*n]=norms
        for it in range(12):
            M=np.column_stack((np.array(J),np.zeros((len(J),n)),-np.eye(4)[np.array(classes)]))
            out=linprog(np.r_[np.zeros(n),np.full(n,.00001),2.,6.,2.,1.5],A_ub=np.vstack((M,bounds)),
                        b_ub=np.r_[rhs,np.zeros(2*n),budget],bounds=[(-2.,2.)]*n+[(0.,None)]*(n+4),method='highs')
            if not out.success:return None,dict(solver_status=int(out.status))
            c=out.x[:n];gap=0.;lower=[]
            for p,C,dC,S,dS in mass_pencils:
                Q=best_parity(C+dC@c,p)
                row,bnd=support(Q,C,dC,S,dS)
                deficit=float(row@c-bnd-out.x[-1]);gap=max(gap,deficit)
                lower.append(dict(parity=p,squared_affine_lower=float(S+dS@c-2*np.sum(Q*(C+dC@c)))))
                if deficit>1.e-8 and it<11:put(3,row,bnd)
            moment_gap=gap;finite_metric_gap=finite_shape_gap=finite_ball_gap=0.
            for cone in cones:
                for kind,value,gradient in cone.maxima(c):
                    error=value-out.x[2*n+kind]
                    if kind==0:finite_metric_gap=max(finite_metric_gap,error)
                    else:finite_shape_gap=max(finite_shape_gap,error)
                    if error>1.e-8 and it<11:put(kind,gradient,float(gradient@c-value))
            for pair in ball_cones:
                item=pair.maximum(c)
                if item is None:continue
                kind,value,gradient=item;error=value-out.x[2*n+kind]
                finite_ball_gap=max(finite_ball_gap,error)
                if error>1.e-8 and it<11:put(kind,gradient,float(gradient@c-value))
            gap=max(gap,finite_metric_gap,finite_shape_gap,finite_ball_gap)
            if gap<=1.e-8:break
        return np.tensordot(c,modes,axes=(0,0)),dict(weights=c,slacks=out.x[-4:],rows=len(J),
            both_parity_affine_moment_lower=lower,remaining_scaled_moment_slack_violation=moment_gap,
            true_finite_metric_support_excess=finite_metric_gap,true_finite_curvature_support_excess=finite_shape_gap,
            true_finite_two_order_two_sign_ball_support_excess=finite_ball_gap,
            finite_ball_diameter_model="original pooled training diameter plus width of the actual initial position increment",
            finite_support_iterations=it+1,weighted_absolute_coefficient_sum=float(abs(c)@norms),
            physical_kernel_norm_upper=None if hasattr(kernel,'physical_delta') else float(abs(c)@norms),
            both_real_ends_included=True,diameter_for_linear_rows=self.D,
            curvature_and_ball_cones_include_initial_diameter_change=not kernel.fixed_initial)


class SelectedBoostBody(Body):
    """Evaluate the fixed saved boost composition on the requested labels only."""
    def current(self,idx,j):
        z=self.old.value(self.parent,idx,j,False)
        for layer in self.stack:z=self.apply(z,2*np.pi*j/self.angles,layer)
        return z


class BaseRules:
    """Reuse the identical expensive original body at each complete labeled rule within this job."""
    def __init__(self,world,hot,shoulder,boost,directory):
        self.world=world;self.hot=hot;self.shoulder=shoulder;self.boost=boost
        self.directory=Path(directory);self.files={};self.reused=[]

    def build(self,n,k,off):
        key=(int(n),int(k),float(off))
        if key not in self.files:
            arrays=source(self.world,n,k,off,self.hot)
            paths=[self.directory/f'rule-{len(self.files)}-{j}.npy' for j in range(len(arrays))]
            if any(np.asarray(x).dtype.hasobject for x in arrays):raise ValueError('unexpected object in original material data')
            t=perf_counter_ns();frame=STACK[-1] if STACK else None
            try:
                for path,value in zip(paths,arrays,strict=True):np.save(path,value,allow_pickle=False)
            finally:
                if frame is not None:frame[0]+=perf_counter_ns()-t
            self.files[key]=paths
        else:
            t=perf_counter_ns();frame=STACK[-1] if STACK else None
            try:arrays=[np.load(path,mmap_mode='c',allow_pickle=False) for path in self.files[key]]
            finally:
                if frame is not None:frame[0]+=perf_counter_ns()-t
            self.reused.append(key)
        base=self.shoulder;latest=self.boost
        old=Repair(arrays,k,base['specifications'],base['origin'])
        result=SelectedBoostBody(old,latest['previous_shoulder'],latest['centres'],latest['ell'],latest['origin'])
        for q in latest.get('layers',[]):result.append(q)
        return result


def main(orig,child,screw,disk,shoulder,boost,green,force,strong,out):
    out.mkdir(parents=True,exist_ok=True);arrays={}
    st=dict(parent=46558820235,original_partial_strong_run=46543301636,fixed_metric=ID,complete=False,proposals=[],full=[],updates=[],
        continuous_metric_verified=False,continuous_material_verified=False,reach_verified=False,
        positive_unlabelled_rigid_gap_verified=False)
    run_clock={}
    def save():
        start=perf_counter_ns();frame=STACK[-1] if STACK else None
        try:
            st['science']=SCIENCE
            settled=sum(x['exclusive_ns'] for x in SCIENCE.values())
            open_ns=max(0,start-run_clock['start']-frame[0]) if frame is not None and frame is run_clock.get('frame') else 0
            st['settled_exclusive_scientific_ns']=settled
            st['open_outer_exclusive_ns_at_checkpoint']=open_ns
            st['exclusive_scientific_ns']=settled+open_ns
            f=out/'summary.tmp';f.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n');f.replace(out/'summary.json')
            f=out/'field.tmp.npz';np.savez_compressed(f,**arrays);f.replace(out/'timed-hermite-positions.npz')
        finally:
            if frame is not None:frame[0]+=perf_counter_ns()-start
    try:
        hp=next(strong.rglob('true-tangential-force.npz'));hs=json.loads(hp.with_name('summary.json').read_text())
        if not hs['complete'] or hs['parent']!=46532535492 or hs.get('resumed_partial_run')!=46543301636 or hs['fixed_metric']!=ID:
            raise ValueError('wrong completed continuation of the marked strong-force field')
        with np.load(hp,allow_pickle=False) as z:qold=z['accepted'] if hs['updates'] else None
        fp=next(force.rglob('normal-force-position.npz'));fr=json.loads(fp.with_name('summary.json').read_text())
        gp=next(green.rglob('whole-sphere-green.npz'));gr=json.loads(gp.with_name('summary.json').read_text())
        if not fr['complete'] or not gr['complete'] or gr['updates'] or fr['fixed_metric']!=ID:raise ValueError('physical parent mismatch')
        retained=None;gain=0.
        if fr['updates']:
            v=fr['updates'][0];gain=v['step']
            with np.load(fp,allow_pickle=False) as z:retained=z[f"profile_{v['index']}"]
        base=json.loads(next(shoulder.rglob('summary.json')).read_text())
        with np.load(next(boost.rglob('boosts.npz')),allow_pickle=False) as z:previous={k:z[k] for k in z.files}
        @measured('R940C_exclusive_remaining_timed_jet_scientific_work_including_all_nonnodal_gallery_candidates')
        def compute(directory):
            run_clock.update(start=perf_counter_ns(),frame=STACK[-1])
            mer=Meridian();w,*_=current(orig,child,screw,disk,mer);hot,cp,dp,D=actual_sites(hs)
            st.update(physical_parent_count=hs['physical_parent_count']+len(hs['updates']),material_sites=hot,
                      ordered_pairs=cp,diameter_labels=dp,old_D=D)
            raw_rules=BaseRules(w,hot,base,previous,directory)
            st['reused_original_rules_in_this_job']=raw_rules.reused
            def mesh(rule):
                n,k,off,_=rule;raw=raw_rules.build(n,k,off)
                b=ForceParent(GreenReturn(raw,mer,gr['basis_degree'],None,0.),mer,fr['basis_degree'],retained,gain)
                d=Correction(StrongReturn(b,mer,hs['centres'],qold),mer)
                d.hot=np.array([site(d.names,d.material,v) for v in hot],int)
                d.oldpair=np.array([site(d.names,d.material,v) for v in dp],int)
                d.contact=[(site(d.names,d.material,i),site(d.names,d.material,j),s) for i,j,s in cp]
                found=float(np.linalg.norm(np.diff(d.base(d.oldpair,0)[:,0],axis=0)))
                if abs(found-D)>1.e-8:raise ArithmeticError('true old diameter endpoints lost')
                d.old_d=found;d.located=True;return d
            zero=np.zeros(1);tids=(0,6);train=[mesh(RULES[i]) for i in tids]
            for d,i in zip(train,tids,strict=True):d.prepare_parent(RULES[i][3])
            full=[observe(d,zero,RULES[i][3],True) for d,i in zip(train,tids,strict=True)]
            parent={i:small(v) for i,v in zip(tids,full,strict=True)}
            st['original_two_rules_before_new_physical_fields']=[(j,parent[j]) for j in sorted(parent)]
            st['stage']='two original training bodies observed';save()
            active=Active(train,full);active.training_parent_grids=train
            active.D=max(active.D,float(diameter(np.vstack([d.base(np.arange(d.n),0)[:,0] for d in train]))[0]))
            st['training_pooled_initial_diameter']=active.D
            st.update(active_nodes=active.public,active_contacts=active.contacts,active_signed_chords=active.chords)
            arrays['sites']=active.S;arrays['times']=active.beta
            st['stage']='physical contact, curvature and material sites selected';save()
            offers=[];outcomes=[];rules=list(active.directions())
            for k,(ker,co,meta) in enumerate(rules):arrays[f'field_{k}']=co
            st['seed_fields']=[r[2] for r in rules];st['stage']='four physical Cartesian jet requests solved';save()
            for index in (0,2):
                kernel,coef,info=rules[index];gal=Gallery(train[1],active,kernel,coef)
                modes,norms=active.split_requests(kernel,info);extra,rep=gal.mix(kernel,modes,norms,info['nominal_RKHS_norm_budget'])
                if extra is not None:
                    actual_norm=float(np.sum(extra.reshape(-1,3)*(kernel.matrix@extra.reshape(-1,3))))
                    a=kernel.width**-2;B=np.sqrt(max(0.,actual_norm));m1=np.sqrt(a);m2=np.sqrt(a+3*a*a);m3=np.sqrt(a+15*a*a+15*a**3)
                    enriched=dict(spatial_width=kernel.width,periodic_time_width=kernel.clock,exactly_fixed_initial_body=kernel.fixed_initial,
                        norm_squared=actual_norm,physical_neighborhood_program=rep,derivative_norm_model=[B,B*m1,B*m2],
                        spatial_Hessian_variation_rate=B*(4.5*m3+2*m1/3),time_Hessian_variation_rate=B*m2/kernel.clock)
                    rules.append((kernel,extra,enriched))
                    arrays[f'field_{len(rules)-1}']=extra;st.setdefault('seed_cone_models',[]).append(enriched);save()
            # New physical proposals on the very same broad repair. Each uses a common kernel norm for both material endpoints.
            kernel,base_curve,initial=rules[2]
            for budget in (.12*active.D,.40*active.D):
                actual=signed_moves(active,kernel,base_curve,active.D,budget)
                if actual:
                    extra,info=actual[0];a=kernel.width**-2;B=np.sqrt(max(0.,info['full_RKHS_norm_squared']))
                    m1=np.sqrt(a);m2=np.sqrt(a+3*a*a);m3=np.sqrt(a+15*a*a+15*a**3)
                    rules.append((kernel,extra,dict(spatial_width=kernel.width,periodic_time_width=kernel.clock,
                        exactly_fixed_initial_body=kernel.fixed_initial,norm_squared=info['full_RKHS_norm_squared'],
                        two_physical_endpoint_moment=info,derivative_norm_model=[B,B*m1,B*m2],
                        spatial_Hessian_variation_rate=B*(4.5*m3+2*m1/3),time_Hessian_variation_rate=B*m2/kernel.clock)))
            wave_rules,wave_reports=normal_fields(train[1],full[1],active.D)
            together=common_value_modes(wave_rules,kernel,base_curve,.58*active.D)
            if together is not None:
                vk,modes,norms,fit=together
                gallery=Gallery(train[1],active,vk,modes[0])
                mixed,rep=gallery.mix(vk,modes,norms,.58*active.D)
                if mixed is not None:
                    rr=dict(kind='joint physical normal waves and a broad shoulder repair',fit_of_broad_repair=fit,
                        source_norms=norms,actual_neighborhood_program=rep,
                        norm_squared=float(np.sum(mixed[:,0]*(vk.matrix@mixed[:,0]))),
                        exactly_fixed_initial_body=False,spatial_width=vk.width,periodic_time_width=vk.clock)
                    wave_rules.append((vk,mixed,rr));wave_reports.append(rr)
            rules.extend(wave_rules)
            knots,rot,trans,logs,pose_data=pose_knots(train[1],active.D)
            arrays.update(reference_pose_angles=knots,reference_pose_rotations=rot,reference_pose_translations=trans,
                          reference_pose_log_increments=logs)
            st['reference_pose_knots_and_actual_residuals']=pose_data
            repair,repair_co,_=rules[2]
            for locked in (False,True):
                op=RegisteredReference(knots,rot,trans,logs,locked,repair,repair_co)
                pure=np.eye(len(op.names))[0]
                data=dict(kind='registered whole fixed reference plus optional measured broad repair',
                          actual_reference_P1_P2='analytic sphere six, material chart and one proper spatial pose per time',
                          rotations_and_translations='persisted closing relative logs and globally C2 quintic phase interpolation',
                          broad_repair_field=2,exactly_fixed_initial_body=locked,actual_weight_functions=op.names,
                          phase_weight='(1-cos(beta))/2' if locked else '1')
                rules.append((op,pure,dict(data,whole_reference_coefficients=pure)))
                gal=Gallery(train[1],active,op,pure)
                proposal,report=gal.mix(op,np.eye(len(op.names)),np.ones(len(op.names)),1.)
                if proposal is not None:
                    rules.append((op,proposal,dict(data,whole_reference_coefficients=proposal,neighborhood_program=report)))
            rules.extend(shear_proposals(active))
            st['unusable_individual_transverse_proposals']=active.transverse_rejected
            st['widths_and_curvatures_of_the_sampled_moving_physical_wave_supports']=wave_reports
            st['stage']='all physical direction families constructed'
            for i,(_,co,_) in enumerate(rules):arrays[f'field_{i}']=co
            save()
            for i,(kernel,coef,info) in enumerate(rules):
                arrays[f'field_{i}']=coef
                if getattr(kernel,'finite_composition',False):
                    arrays[f'transverse_world_layers_{i}']=kernel.serial()
                elif hasattr(kernel,'physical_delta'):
                    arrays[f'broad_repair_for_reference_{i}']=kernel.recovery
                arrays[f'kernel_sphere_{i}']=np.array([c[0] for c in kernel.centres])
                arrays[f'kernel_phase_{i}']=kernel.phases
                gal=Gallery(train[1],active,kernel,coef);before=gal.read(0.)
                row=dict(index=i,interpolation=info,neighborhood_label_counts=gal.sizes,baseline=before,trial=[])
                # A true composition uses gain one; damping already occurs inside each physical factor.
                gains=(1.,) if getattr(kernel,'finite_composition',False) else (.001,.004,.016,.06,.20,.55,1.,-.025)
                for s in gains:
                    g=gal.read(s);row['trial'].append((s,g))
                    if np.isfinite([g[z] for z in ('eta','curvature','ball','ratio')]).all() and (before['curvature']>1. or g['curvature']<=1.) and (before['ball']>1.e-8 or g['ball']<=1.e-8):
                        offers.append((score(g)-score(before),i,s))
                st['stage']='actual spatial and temporal neighborhoods on the original bodies';st['proposals'].append(row);outcomes.append((kernel,coef));save()
            offers.sort();ranked=[]
            for delta,i,s in offers:
                if all(k!=i for k,_ in ranked):ranked.append((i,s))
            def family(i):
                kernel=outcomes[i][0]
                if getattr(kernel,'finite_composition',False):return 'ambient_shear'
                if hasattr(kernel,'physical_delta'):return 'whole_reference'
                if type(kernel).__name__=='ValueKernel':return 'moving_wave'
                return 'timed_hermite'
            # Evaluate a complete candidate from every available construction before spending the run on similar widths.
            selected=[]
            for kind in ('ambient_shear','whole_reference','moving_wave','timed_hermite'):
                pair=next((key for key in ranked if family(key[0])==kind),None)
                if pair is not None:selected.append(pair)
            for key in ranked:
                if len(selected)>=5:break
                if key not in selected:selected.append(key)
            st['shortlist']=selected;st['ranked_gallery_without_full_measurement']=[k for k in ranked if k not in selected];save()
            survivors=list(selected);res={k:[] for k in selected}
            del full
            common=pooled_diameters(mesh,(*RULES,NEW),selected,outcomes,dict(zip(tids,train,strict=True)))
            st['initial_pooled_diameters']=[dict(choice=key,D=v[0],labels=v[1]) for key,v in common.items()]
            parent={}
            for j in (6,0,5,1,3,2,4):
                # Unchanged physical parent remains a new, fully relabelled candidate when every spatial trial has failed.
                if j in tids:d=train[tids.index(j)]
                else:d=mesh(RULES[j])
                parent[j]=small_with_windings(observe_floor(d,zero,RULES[j][3],True,common[None][0]))
                st['measured_parent_on_augmented_grids']=[(k,parent[k]) for k in sorted(parent)]
                save();keep=[]
                for key in survivors:
                    i,s=key;d.set(*outcomes[i]);r=small_with_windings(observe_floor(d,np.array([s]),RULES[j][3],True,common[key][0]))
                    res[key].append((j,r));ok=keeps_earned(r,parent[j])
                    st['full'].append(dict(index=i,gain=s,grid=j,measure=r,kept_earned_physical_bounds=bool(ok)))
                    if ok:keep.append(key)
                    save()
                survivors=keep;st.setdefault('batched_time_kernel_literal_comparisons',[]).append((j,d.kernel_comparisons))
                d.discard_tables();save()
            st['measured_parent_on_augmented_grids']=[(j,parent[j]) for j in sorted(parent)]
            st['unrequested_grids_after_all_rejections']=[j for j in range(len(RULES)) if j not in parent]
            best=None;chosen_winding=0
            orig_union=union_view(parent.values(),common[None][0]);st['parent_union']=orig_union;st['sampled_unions']=[]
            for key in [None,*survivors]:
                readings=parent.values() if key is None else [r for j,r in res[key]]
                for winding in (0,*MODES):
                    if key is None and winding==0:continue
                    candidate=metric_and_material_union(readings,common[key][0],winding)
                    change=score(candidate)-score(orig_union)
                    ok=useful(candidate,orig_union) and keeps_earned(candidate,orig_union)
                    st['sampled_unions'].append(dict(choice=key,winding=winding,measure=candidate,passed=bool(ok)))
                    if ok and (best is None or change<best[0]):best=(change,key);chosen_winding=winding
            held=mesh(NEW)
            if best is None or best[1] is None:q=zero;floor=common[None][0]
            else:
                i,s=best[1];q=np.array([s]);held.set(*outcomes[i]);arrays['accepted']=outcomes[i][1]
                floor=common[(i,s)][0];st['updates']=[dict(index=i,gain=s,spatial=True,material=False,
                    fixed_initial_shape=outcomes[i][0].fixed_initial,physical_kernel_width=outcomes[i][0].width,
                    periodic_kernel_width=outcomes[i][0].clock,accepted_basis_sphere_key=f'kernel_sphere_{i}',
                    accepted_basis_time_key=f'kernel_phase_{i}',field_definition=rules[i][2],
                    bulk_reference_keys=(['reference_pose_angles','reference_pose_rotations','reference_pose_translations',
                        'reference_pose_log_increments',f'broad_repair_for_reference_{i}']
                        if hasattr(outcomes[i][0],'recovery') else []),
                    transverse_world_layer_key=f'transverse_world_layers_{i}' if getattr(outcomes[i][0],'finite_composition',False) else None,
                    observations=[r for j,r in sorted(res[(i,s)])])]
            held_record=observe_floor(held,q,NEW[3],True,floor)
            st['held_out_before_material_rotation']=small_with_windings(held_record)
            held_material=held_material_record(held,q,held_record,chosen_winding)
            st['chosen_material_winding']=int(chosen_winding)
            st['accepted_material_updates']=int(chosen_winding!=0)
            st['selected_material_family']='physical_state(beta, radial, azimuth + winding * beta)'
            st['positive_unlabelled_rigid_gap_verified']=False
            st['held_out']=small_with_windings(held_record)
            if chosen_winding:
                ww=held_material['selected_winding_held_out']
                st['held_out'].update(eta=ww['eta'],metric_location=ww['eta_storage_label'],
                    metric_material_label=ww['eta_label'],metric_winding=chosen_winding,lower=ww['lower'],
                    upper=ww['finite_upper_on_same_labels'],ratio=ww['lower']/held_record['D'])
            st['reference_meridian_conditional_material_witness']=conditional_material(held,q,held_material)
            st['reference_meridian_conditional_material_witness']['winding']=chosen_winding
            st['held_kernel_comparisons']=held.kernel_comparisons;held.discard_tables();st['complete']=True
        with TemporaryDirectory(prefix='r940c-registered-base-') as scratch:compute(scratch)
    except Exception as e:st['error']=type(e).__name__+': '+str(e);raise
    finally:
        save();print(json.dumps({k:st.get(k) for k in ('parent','physical_parent_count','complete','error','updates','chosen_material_winding','accepted_material_updates','held_out','exclusive_scientific_ns')},
                               default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('orig','child','screw','disk','shoulder','boost','green','force','strong','out'):p.add_argument(k,type=Path)
    a=p.parse_args();main(a.orig,a.child,a.screw,a.disk,a.shoulder,a.boost,a.green,a.force,a.strong,a.out)
