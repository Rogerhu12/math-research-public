"""Physical two-jet requests at timed curvature peaks, true rolling pairs, and both ends of a material chord."""
import numpy as np
from scipy.optimize import linprog
from scipy.linalg import eigh
from r940c_the_actual_fixed_metric_laplacian_and_quadratic_hopf_rows_on_the_whole_sphere import metric_reference
from r940c_corotating_material_neighborhoods_and_opposed_spatial_phase_rates import site
from r940_sparse_five_material_label_chords_for_two_changing_endpoints import five_material_chord
from r940c_space_time_hermite_corrections_on_the_marked_material_sphere import PeriodicHermite
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def label(d,i):return (str(d.names[i]),*map(float,d.material[i]))


def inverse_sqrt(H):
    w,u=eigh((H+H.T)/2)
    if w[0]<=0:raise ArithmeticError('singular material or physical tangent')
    return (u*(1./np.sqrt(w)))@u.T


class Active:
    @measured('R940C_actual_space_time_sites_old_chord_diameter_and_two_endpoint_affine_functional')
    def __init__(self,grids,records):
        self.nodes=[];self.contacts=[];self.chords=[];self.sources=[];self.seed_mass_designs=[];self.D=max(r['D'] for r in records)
        def take(d,j,i):
            j=int(j);i=int(i);mid=int(d.shift(np.array([i]),j)[0]);S=d.sphere[mid];beta=2*np.pi*j/d.angles
            for k,v in enumerate(self.nodes):
                if np.linalg.norm(S[0]-v['sphere'][0])<1.e-10 and abs(np.angle(np.exp(1j*(beta-v['phase']))))<1.e-10:return k
            y=d.base(np.array([i]),j)[0]
            g=d.target(np.array([i]),j,False)[0];nm=np.asarray([d.names[mid]]);mt=d.material[mid:mid+1]
            ref=metric_reference(nm,mt)[0];T=ref[1:3]
            if np.max(abs(g-T@T.T)/(1+abs(g)))>3.e-7:raise ArithmeticError('reference tangent and selected physical metric disagree')
            n=np.cross(y[1],y[2]);n/=np.linalg.norm(n)
            self.nodes.append(dict(sphere=S.copy(),phase=beta,raw=label(d,i),material=label(d,mid),y=y,g=g,ref=ref,
                normal=n,oriented=n*d.orientation[i],curvature=False,metric=False));return len(self.nodes)-1
        for d,r in zip(grids,records,strict=True):
            for kind,field in (('curvature','curvature_site'),('eta','metric_site')):
                chosen=[]
                for h in sorted(r['phases'],key=lambda x:-x[kind]):
                    i=site(d.names,d.material,h[field]);mid=int(d.shift(np.array([i]),h['j'])[0])
                    loc=d.sphere[mid,0];phase=2*np.pi*h['j']/d.angles
                    if any(np.linalg.norm(loc-x)<.07 and abs(np.angle(np.exp(1j*(phase-z))))<.55 for x,z in chosen):continue
                    chosen.append((loc,phase));ind=take(d,h['j'],i)
                    self.nodes[ind]['curvature' if kind=='curvature' else 'metric']=True
                    if len(chosen)==3:break
            known=set()
            ranked=sorted(((p['defect'],h['j'],p) for h in r['phases'] for p in h['pairs']),key=lambda z:-z[0])
            for f,j,p in ranked:
                if f<min(0.,ranked[0][0])-.00025:break
                i=site(d.names,d.material,p['source']);k=site(d.names,d.material,p['target'])
                a=take(d,j,i);b=take(d,j,k);key=(a,b,int(p['sign']))
                if a==b or key in known:continue
                self.contacts.append(key);known.add(key)
                if len(known)==3:break
            j,orig,tail,comps=r['alignment']
            if d is grids[-1]:
                if not np.array_equal(d.shift(tail,j),orig):
                    raise ValueError('two material endpoints are not on the same labeled source sphere')
                self.seed_mass_designs=[(int(j),np.asarray(orig)[np.asarray(c['indices'],int)],
                    np.asarray(c['weights'],float),int(c['parity'])) for c in comps]
            y=d.base(tail,j)[:,0];x=d.base(orig,0)[:,0]
            ch,_=five_material_chord(x,y)
            if ch is not None:
                ids=ch['indices'];u=[take(d,0,orig[i]) for i in ids];v=[take(d,j,tail[i]) for i in ids]
                self.chords.append((u,v,ch['weights'],ch['direction']))
        self.contacts=list(dict.fromkeys(self.contacts));self.S=np.stack([v['sphere'] for v in self.nodes])
        self.beta=np.array([v['phase'] for v in self.nodes])
        self.public=[{k:z[k] for k in ('phase','raw','material','curvature','metric')} for z in self.nodes]

    @measured('R940C_simultaneous_true_world_endpoint_positions_and_both_signs_of_the_contact_ball')
    def translations(self,cap,amount,macro,fixed_initial):
        n=len(self.nodes);dim=3*n;rows=[];rhs=[]
        def add(offsets,b,band):
            v=np.zeros(dim+2)
            for i,g in offsets:v[3*i:3*i+3]+=g
            v[dim+band]=-1.;rows.append(v);rhs.append(b)
        D=self.D;t=.1*D
        for i,j,sign in self.contacts:
            u,v=self.nodes[i],self.nodes[j];d=v['y'][0]-u['y'][0];normal=sign*u['oriented']
            deficit=2*t*normal@d-d@d
            # A single physical radius is used for the linear model. Each accepted candidate measures its own D.
            grad=2*(t*normal-d)/D
            add([(i,-grad),(j,grad)],(-deficit-amount*min(1.,np.linalg.norm(d)/D))/D,0)
        for a,b,w,direction in self.chords:
            x=np.array([self.nodes[i]['y'][0] for i in a]);y=np.array([self.nodes[i]['y'][0] for i in b])
            xm=w@(x-x[0]);ym=w@(y-y[0])
            for sig in np.array(np.meshgrid([-1.,1.],[-1.,1.],[-1.,1.])).reshape(3,-1).T:
                terms=[(i,ww*sig) for i,ww in zip(a,w,strict=True)]+[(i,-ww*direction) for i,ww in zip(b,w,strict=True)]
                add(terms,direction@ym-sig@xm-(np.linalg.norm(ym)-np.linalg.norm(xm)+macro*D),1)
        if not rows:return np.zeros((n,3)),{}
        # Penalize the actual l1 position changes after the physical deficiencies.
        A=np.asarray(rows);extra=np.zeros((2*dim,2*dim+2));E=np.eye(dim)
        extra[:dim,:dim]=E;extra[dim:,:dim]=-E;extra[:dim,dim+2:]=-E;extra[dim:,dim+2:]=-E
        A=np.vstack((np.column_stack((A,np.zeros((len(A),dim)))),extra));b=np.r_[rhs,np.zeros(2*dim)]
        xyz_bounds=[(0.,0.) if fixed_initial and v['phase']==0. else (-cap,cap) for v in self.nodes for _ in range(3)]
        sol=linprog(np.r_[np.zeros(dim),8.,1.,np.full(dim,.002)],A_ub=A,b_ub=b,
                    bounds=xyz_bounds+[(0.,None)]*(dim+2),method='highs')
        if not sol.success:raise ArithmeticError('finite contact and material endpoint program: '+str(sol.message))
        return sol.x[:dim].reshape(n,3),dict(contact_slack=sol.x[dim],chord_slack=sol.x[dim+1],position_limit=cap)

    def target(self,repair,tilt,cap,amount,macro,fixed_initial):
        disp,detail=self.translations(cap,amount,macro,fixed_initial);ans=[]
        for k,v in enumerate(self.nodes):
            if fixed_initial and v['phase']==0.:
                ans.append(np.zeros((6,3)));continue
            y=v['y'];T=y[1:3];H=T@T.T;g=v['g'];n=v['normal'];lg=np.linalg.cholesky(g);u=np.linalg.solve(lg,T)
            T1=(1.-tilt)*T+tilt*lg@inverse_sqrt(u@u.T)@u
            H1=T1@T1.T;l=np.linalg.cholesky(H);l1=np.linalg.cholesky(H1)
            ii=(y[3:]@n)[[0,1,1,2]].reshape(2,2);sh=np.linalg.solve(l,ii)@np.linalg.inv(l.T)
            eig,frame=eigh((sh+sh.T)/2);bound=.98/(.1*self.D)
            kb=(1-repair)*eig+repair*np.clip(eig,-bound,bound)
            newII=l1@(frame*kb)@frame.T@l1.T
            oldgamma=np.linalg.solve(H,T@y[3:].T).T;ref=v['ref'];rgamma=np.linalg.solve(g,ref[1:3]@ref[3:].T).T
            hs=((1-tilt)*oldgamma+tilt*rgamma)@T1+newII.ravel()[[0,1,3],None]*n
            ans.append(np.vstack((disp[k],T1-T,hs-y[3:])))
        return np.stack(ans),detail

    def split_requests(self,kernel,meta):
        # Split physical jet data before interpolation, so each mode has the complete joint active-node meaning.
        tr=meta['position_program'];locked=kernel.fixed_initial
        desired,_=self.target(meta['requested_curvature_fraction'],meta['requested_Gram_fraction'],tr['position_limit'],
                              meta['contact_margin'],meta['material_gain'],locked)
        modes=[];norms=[];eye=np.eye(3)
        for k in range(9):
            y=np.zeros_like(desired)
            if k<3:y[:,0]=desired[:,0]*eye[k]
            elif k==3:y[:,1:3]=desired[:,1:3]
            elif k<7:
                j=k-4
                for i,v in enumerate(self.nodes):
                    n=v['normal'];y[i,j+3]=(desired[i,j+3]@n)*n
            elif k==7:
                for i,v in enumerate(self.nodes):
                    n=v['normal'];H=desired[i,3:]
                    y[i,3:]=H-(H@n)[:,None]*n
            else:
                for i,v in enumerate(self.nodes):
                    if v['curvature']:y[i,3:]=desired[i,3:]
            c,rec=kernel.fit(y,meta['nominal_RKHS_norm_budget'])
            if rec['norm_squared']>1.e-14:modes.append(c);norms.append(np.sqrt(rec['norm_squared']))
        return np.stack(modes),np.array(norms)

    @measured('R940C_width_and_whole_kernel_norm_control_with_spatial_and_temporal_derivative_neighborhoods')
    def directions(self):
        out=[]
        for width,clock,fraction,tilt,cap,amount,macro,budget,locked in (
                (.09,.48,1.,.04,.007,.0002,.0002,.55,False),(.17,.82,1.,.14,.025,.0004,.0013,1.2,True),
                (.29,1.15,.88,.38,.08,.0006,.0045,2.5,False),(.21,.64,.98,.18,.045,.0003,.0025,1.8,False)):
            k=PeriodicHermite(self.S,self.beta,width,clock,locked)
            y,r=self.target(fraction,tilt,cap,amount,macro,locked)
            coef,meta=k.fit(y,budget);a=width**-2;m1=np.sqrt(a);m2=np.sqrt(a+3*a*a);m3=np.sqrt(a+15*a*a+15*a**3)
            B=np.sqrt(max(0.,meta['norm_squared']))
            meta.update(position_program=r,requested_curvature_fraction=fraction,requested_Gram_fraction=tilt,contact_margin=amount,material_gain=macro,
                       derivative_norm_model=[B,B*m1,B*m2],spatial_Hessian_variation_rate=B*(4.5*m3+2*m1/3),
                       time_Hessian_variation_rate=B*m2/clock)
            out.append((k,coef,meta))
        return out
