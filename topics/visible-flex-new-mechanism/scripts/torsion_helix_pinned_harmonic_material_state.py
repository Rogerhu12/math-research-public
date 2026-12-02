"""Read a successful physical cut torus, reconstruct its pinned harmonic conjugate, and vary the true Dirichlet density."""
import os
for name in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[name]=os.environ.get('TORUS_BLAS_THREADS','1')
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
import time
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
from scipy.spatial import ConvexHull,cKDTree
from torsion_helix_native_cut_material_disk import contacts,exact_uv
from torsion_helix_physical_halfturn_carrier_fit import sha
from torsion_helix_whitney_weighted_lifts import Powers


def basis(h,n,der=False):
    q=[np.ones_like(h) if not der else np.zeros_like(h)]
    for k in range(1,n+1):
        t=2*np.pi*k;v=t*h
        q.extend((-t*np.sin(v),t*np.cos(v)) if der else (np.cos(v),np.sin(v)))
    return np.stack(q,axis=1)


def diameter(p):
    h=p[ConvexHull(p).vertices];v=0.
    for i in range(0,len(h),64):
        d=h[i:i+64,None]-h[None];v=max(v,float(np.einsum('ijk,ijk->ij',d,d).max()))
    return np.sqrt(v)


class Dirichlet:
    def __init__(self,p,f,b0,b1):
        self.p=p;self.f=f;self.b0=b0;self.b1=b1;tri=p[f]
        self.E=tri[:,1:]-tri[:,:1];self.g=np.einsum('fai,fbi->fab',self.E,self.E)
        cross=np.cross(self.E[:,0],self.E[:,1]);self.d=np.linalg.norm(cross,axis=1)
        if np.min(self.d)<=0:raise ArithmeticError('An actual physical Dirichlet face collapsed')
        self.normal=cross/self.d[:,None];self.area=self.d/2;self.t=np.array([[-1.,-1.],[1.,0.],[0.,1.]])
        # Inverting the 2x2 Gram by its cross-product determinant avoids
        # subtracting two nearly equal products on skinny Cartesian triangles.
        self.gi=np.empty_like(self.g);self.gi[:,0,0]=self.g[:,1,1];self.gi[:,1,1]=self.g[:,0,0]
        self.gi[:,0,1]=self.gi[:,1,0]=-self.g[:,0,1];self.gi/=self.d[:,None,None]**2
        self.grad0=np.cross(self.normal[:,None],np.roll(tri,-2,axis=1)-np.roll(tri,-1,axis=1))/self.d[:,None,None]
        A=self.area[:,None,None]*np.einsum('fsi,fti->fst',self.grad0,self.grad0)
        ii=np.broadcast_to(f[:,:,None],A.shape).ravel();jj=np.broadcast_to(f[:,None,:],A.shape).ravel()
        self.K=sparse.coo_matrix((A.ravel(),(ii,jj)),shape=(len(p),len(p))).tocsc()
        self.free=np.setdiff1d(np.arange(len(p)),np.r_[b0,b1]);self.lu=splu(self.K[self.free][:,self.free])
        self.H=np.zeros(len(p));self.H[b1]=1;self.H[self.free]=self.lu.solve(-(self.K@self.H)[self.free])
        self.hh=self.H[f];self.hc=self.hh.mean(axis=1);self.grad=np.einsum('fi,fij->fj',self.hh,self.grad0)
        self.speed2=np.einsum('fi,fi->f',self.grad,self.grad);self.cap=float(self.H@(self.K@self.H))
        self.weak=float(abs((self.K@self.H)[self.free]).max())
        if self.speed2.min()<1.e-24:raise ArithmeticError('A pinned harmonic gradient vanished on a face')
        self.log=np.log(self.speed2)
    def profile(self,n):
        V=basis(self.hc,n);w=np.sqrt(self.area/self.area.sum());b=np.linalg.lstsq(w[:,None]*V,w*self.log,rcond=None)[0]
        r=self.log-V@b;return b,r,w,V
    def derivative(self,modes,profile):
        # modes[vertex, column, Cartesian component]; fixed rim and source identities.
        f=self.f;N=len(self.p);K=modes.shape[1];out=[]
        q=np.einsum('fij,fj->fi',self.gi,self.hh[:,1:]-self.hh[:,:1])
        pred=basis(self.hc,(len(profile)-1)//2,True)@profile
        for j in range(K):
            w=modes[f,j];ed=w[:,1:]-w[:,:1];g=np.einsum('fai,fbi->fab',self.E,ed);g+=g.transpose(0,2,1).copy()
            tr=.5*np.einsum('fab,fba->f',self.gi,g)
            A=self.area[:,None,None]*(tr[:,None,None]*self.gi-self.gi@g@self.gi)
            # K' H against every local test function, assembled on the whole annulus.
            local=np.einsum('ia,fab,fb->fi',self.t,A,self.hh[:,1:]-self.hh[:,:1])
            rhs=np.bincount(f.ravel(),weights=local.ravel(),minlength=N)
            dh=np.zeros(N);dh[self.free]=self.lu.solve(-rhs[self.free]);ff=dh[f]
            dlog=(2*np.einsum('fa,fa->f',ff[:,1:]-ff[:,:1],q)-np.einsum('fa,fab,fb->f',q,g,q))/self.speed2
            out.append(dlog-pred*ff.mean(axis=1))
        return np.stack(out,axis=1)


def conjugate(D,disk_uv,disk_faces,src,L):
    f=D.f
    if not np.array_equal(src[disk_faces],f):raise ArithmeticError('Disk and annulus no longer have identical physical face labels')
    base=L*disk_uv[disk_faces,0];basegrad=np.einsum('fi,fij->fj',base,D.grad0)
    rotated=np.cross(D.normal,D.grad)*L/D.cap
    sign=1 if np.sum(D.area*np.einsum('fi,fi->f',rotated,basegrad))>0 else -1
    target=sign*rotated;local=D.area[:,None]*np.einsum('fi,fji->fj',target-basegrad,D.grad0)
    rhs=np.bincount(f.ravel(),weights=local.ravel(),minlength=len(D.p))
    anchor=int(D.b0[0]);free=np.delete(np.arange(len(D.p)),anchor);psi=np.zeros(len(D.p))
    psi[free]=splu(D.K[free][:,free]).solve(rhs[free])
    p=L*disk_uv[:,0]+psi[src];grad=np.einsum('fi,fij->fj',p[disk_faces],D.grad0)
    err=np.linalg.norm(grad-target,axis=1)
    HH=D.H[src];uv=np.stack((p/L,HH),axis=1);ar=exact_uv(uv,disk_faces)
    # The rim correspondence is checked before a cut-annulus translation can be interpreted on the closed torus.
    def rim(vertices):
        b={int(u):float(pp%L) for u,pp in zip(src,p)}
        a=np.array([b[int(i)] for i in vertices]);delta=(np.roll(a,-1)-a+L/2)%L-L/2
        return a,delta
    a,da=rim(D.b0);b,db=rim(D.b1);diff=(b-a+L/2)%L-L/2
    # A circular centering prevents an artificial branch jump in the mismatch report.
    avg=np.angle(np.exp(2j*np.pi*diff/L).mean())*L/(2*np.pi)
    residual=(diff-avg+L/2)%L-L/2
    return p,dict(conjugate_sign=sign,weak_residual=float(np.abs((D.K@psi-rhs)[free]).max()),
        gradient_L2_relative=float(np.sqrt(np.sum(D.area*err**2)/np.sum(D.area*np.einsum('fi,fi->f',target,target)))),
        rim_windings=[float(da.sum()/L),float(db.sum()/L)],least_rim_steps=[float(da.min()),float(db.min())],
        rim_same_label_constant_phase=avg,rim_phase_scatter=float(abs(residual).max()),finite_cut_chart_orientations=ar)


def hull_witness(p,original):
    hull=ConvexHull(original);c=original.mean(axis=0);planes=hull.equations
    heights=-(planes[:,:3]@c+planes[:,3]);yy=[];ww=[];ff=[]
    if np.min(heights)<=0:raise ArithmeticError('The mean of all original centers must lie inside their spatial hull')
    for i in range(0,len(p),128):
        v=p[i:i+128]-c;den=v@planes[:,:3].T
        t=np.full_like(den,np.inf);np.divide(heights[None,:],den,out=t,where=den>1.e-15)
        ids=np.argmin(t,axis=1);tt=t[np.arange(len(v)),ids];finite=np.isfinite(tt);tt=np.where(finite,tt,1.)
        facet=hull.simplices[ids];vert=original[facet];a=vert[:,1]-vert[:,0];b=vert[:,2]-vert[:,0]
        z=(c+tt[:,None]*v)-vert[:,0];aa=np.einsum('ij,ij->i',a,a);bb=np.einsum('ij,ij->i',b,b)
        ab=np.einsum('ij,ij->i',a,b);za=np.einsum('ij,ij->i',z,a);zb=np.einsum('ij,ij->i',z,b)
        det=np.sum(np.cross(a,b)**2,axis=1)
        u=(za*bb-zb*ab)/det;v2=(zb*aa-za*ab)/det
        bary=np.maximum(0.,np.column_stack((1-u-v2,u,v2)));bary/=bary.sum(axis=1)[:,None]
        frac=np.where(finite,np.minimum(1.,1/tt),0.)
        weights=np.column_stack((1-frac,frac[:,None]*bary))
        y=weights[:,:1]*c+np.einsum('ni,nij->nj',weights[:,1:],vert)
        yy.append(y);ww.append(weights);ff.append(facet)
    return np.linalg.norm(p-np.vstack(yy),axis=1),np.vstack(ww),np.vstack(ff)


def supports(p,f,core,rim,cnt,rmax,original,rball):
    centers=np.asarray(core);near=cKDTree(centers);dist=near.query(p)[0]
    raw=np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]]);normal=np.zeros_like(p)
    for j in range(3):np.add.at(normal,f[:,j],raw)
    normal/=np.maximum(np.linalg.norm(normal,axis=1)[:,None],1.e-18)
    dh,witness,faces=hull_witness(p,original)
    # A point on a physical rim segment is within half its length of one endpoint.
    # Protect the actual polygonal rim separately from the sampled genuine core.
    rim_gap=cKDTree(rim).query(p)[0]-.5*np.linalg.norm(np.roll(rim,-1,axis=0)-rim,axis=1).max()
    allowed=np.minimum.reduce((dist-.05,rim_gap-.005,np.full(len(p),rmax),rball-dh-.008))
    ids=[];remain=allowed.copy()
    for j in range(cnt):
        i=int(np.argmax(remain));rad=float(allowed[i])
        if remain[i]<.07 or rad<.085:break
        ids.append((i,rad));remain=np.minimum(remain,np.linalg.norm(p-p[i],axis=1));remain[i]=0.
    if not ids:
        return np.empty((len(p),0,3)),[],dict(min_hull_bound=0.,bary=np.empty((0,4)),vertices=np.empty((0,3),dtype=int),physical_rim_clearance=None,sampled_core_clearance=None)
    V=[]
    for i,rad in ids:
        t=np.sum((p-p[i])**2,axis=1)/rad**2
        b=np.maximum(0.,1-t)**4
        V.append(b[:,None]*normal[i])
    ii=np.array([i for i,_ in ids]);rr=np.array([r for _,r in ids])
    return np.stack(V,axis=1),ids,dict(min_hull_bound=float(np.min(rball-dh[ii]-rr)),bary=witness[ii],vertices=faces[ii],
        physical_rim_clearance=float(np.min(rim_gap[ii]-rr)),sampled_core_clearance=float(np.min(dist[ii]-rr)))


def glued_contacts(p,f,b0,b1):
    remap=np.arange(len(p));remap[b1]=b0
    return contacts(p,remap[f])


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ('native-return','annulus','disk','cloud','material-return','finite-archive','support-return','output'):ap.add_argument('--'+key,required=True)
    ap.add_argument('--profile-order',type=int,default=9);ap.add_argument('--shape-modes',type=int,default=22)
    ap.add_argument('--support-radius',type=float,default=.30);ap.add_argument('--stage-displacement',type=float,default=.003)
    ap.add_argument('--steps',type=int,default=1);o=ap.parse_args()
    folder=Path(o.output);folder.mkdir(parents=True,exist_ok=True);start=time.perf_counter_ns()
    try:
        raw=json.loads(Path(o.native_return).read_text())
        if raw['status']!='complete_positive_PL_chart' or raw['native_cartesian_torus']['physical_intersections']['disjoint_index_triangle_contact_candidates']:
            raise ArithmeticError('A passed whole native physical chart with zero remaining triangle contacts is required')
        if sha(o.annulus)!=raw['actual_cut_annulus']['archive_sha256'] or sha(o.disk)!=raw['whole_physical_material_chart']['archive_sha256']:
            raise ArithmeticError('Native cut archives differ from their complete public return')
        mr=json.loads(Path(o.material_return).read_text())
        if sha(o.cloud)!=raw['source_hashes']['cloud'] or sha(o.material_return)!=raw['source_hashes']['material']:
            raise ArithmeticError('True ribbon or material certificate address differs')
        with np.load(o.cloud,allow_pickle=False) as d:
            ns,nu,S=int(d['ns']),int(d['nu']),int(d['grid_denominator']);L=4*float(d['quarter_length'])
            X=(d['centers_grid']+float(d['support_radius'])*d['normals_grid']).reshape(ns,nu,3)/S
            gamma=(X[:,0]+X[:,-1])/2
        with np.load(o.annulus,allow_pickle=False) as d:
            p=d['p'];f=d['f'];rb=d['rim0'];rt=d['rim1'];saved=d['H']
        with np.load(o.disk,allow_pickle=False) as d:
            uv=d['uv'];df=d['faces'];src=d['source_annulus_vertex']
        Dlimit=float(Q(mr['actual_O3_lower']))/.3
        current=Dirichlet(p,f,rb,rt);pcoord,cg=conjugate(current,uv,df,src,L);baseline_D=diameter(p)
        initial=dict(H_inherited_max_error=float(abs(saved-current.H).max()),weak_residual=current.weak,
            capacity=current.cap,actual_PL_vertex_diameter=baseline_D,material_certified_D_ceiling=Dlimit,conjugate=cg)
        initial_state=folder/'initial_pinned_harmonic_state.npz'
        beta0,r0,w0,_=current.profile(o.profile_order)
        np.savez_compressed(initial_state,H=current.H,disk_conjugate=pcoord,density_profile=beta0,
            source_annulus_sha256=sha(o.annulus),source_disk_sha256=sha(o.disk))
        initial.update(archive_sha256=sha(initial_state),density_RMS=float(np.linalg.norm(w0*r0)),
            density_Linf=float(abs(r0).max()),minimum_face_speed2=float(current.speed2.min()))
        (folder/'initial_pinned_harmonic.json').write_text(json.dumps(initial,allow_nan=False)+'\n')
        print('PINNED_HARMONIC_INITIAL '+json.dumps(initial,allow_nan=False),flush=True)
        if sha(o.finite_archive)!=raw['source_hashes']['finite'] or sha(o.support_return)!=raw['source_hashes']['support']:
            raise ArithmeticError('Corrected finite power state address mismatch')
        support=json.loads(Path(o.support_return).read_text());caps=sorted(support['auxiliary_caps'],key=lambda t:t['site'])
        with np.load(o.finite_archive,allow_pickle=False) as z:
            sites=z['centers'];qold=z['squared_radii'].copy();n0=int(z['original_site_count'])
        sizes=qold.copy()
        for j in range(0,12,4):
            sizes[n0+j:n0+j+4]=min(list(qold[n0+j:n0+j+4])+[float(Q(v['certified_q2_floor'])) for v in caps[j:j+4]])
        if np.any(sizes>qold):raise ArithmeticError('The corrected finite skin must be contained in the addressed old finite solid')
        R0=float(Powers(sites,sizes,.5).level()['reach'])
        # This upper endpoint is from the original exact finite certificate; reducing
        # any squared weights shrinks the half-shrink solid with its fixed centers.
        Dold=float(Q(2194512477457525,10**15));target=Dold/10
        if not np.array_equal(p[rb],p[rt]):raise ArithmeticError('Opposite annulus copies differ on the marked physical rim')
        V,sel,hw=supports(p,f,gamma,p[rb],o.shape_modes,o.support_radius,sites[:n0],float(np.sqrt(qold[:n0].min()))-1.e-12)
        rad=np.array([u for _,u in sel])
        # The selected spherical supports stay away from the physical sampled core.
        # A compact ambient C3 bump (1-|x-c|²/r²)_+^4 times its vector has global
        # first and second operator norm at most 2/r and 8/r² respectively.
        coeff=np.zeros(len(sel));hist=[]
        for stage in range(o.steps):
            if len(sel)<3:
                hist.append(dict(stage=stage,status='insufficient protected inner-hull supports',count=len(sel)));break
            if R0<=target or Dold>=Dlimit:
                hist.append(dict(stage=stage,status='initial_corrected_finite_geometry_guard',floating_new_R0=R0,subset_D_upper=Dold));break
            beta,res,w,F=current.profile(o.profile_order);J=current.derivative(V,beta)
            # No scientific baseline is repeated: only the Jacobian of this new
            # Dirichlet-density equation is checked by a two-sided physical step.
            trialv=np.sin(np.arange(len(sel))+.37);trialv/=np.linalg.norm(trialv);eps=1.e-6
            fd=[]
            for t in (-eps,eps):
                v=Dirichlet(current.p+t*np.einsum('nki,k->ni',V,trialv),f,rb,rt)
                fd.append(v.log-basis(v.hc,o.profile_order)@beta)
            jerr=abs((fd[1]-fd[0])/(2*eps)-J@trialv)
            G=np.column_stack((J,-F));QG=w[:,None]*G;reg=np.diag(np.r_[np.full(len(sel),.0005),np.full(F.shape[1],1.e-9)])
            direction=np.linalg.solve(QG.T@QG+reg,-QG.T@(w*res))[:len(sel)]
            bound=max(float(np.max(abs(direction)))/o.stage_displacement,2*float(np.sum(abs(direction)/rad))/.12,1.)
            direction/=bound;trials=[];accepted=False;old=float(np.linalg.norm(w*res))
            def admissible(frac):
                z=coeff+frac*direction;lip=2*np.sum(abs(z)/rad);hs=8*np.sum(abs(z)/(rad*rad))
                bound=(1-lip)**2/((1+lip)/R0+hs) if lip<1 else 0.
                return lip<.25 and bound>target+2.e-8 and np.sum(abs(z))<hw['min_hull_bound']
            ml,mh=0.,1.
            if admissible(1.):ml=1.
            else:
                for _ in range(34):
                    u=(ml+mh)/2
                    if admissible(u):ml=u
                    else:mh=u
            for frac in (.95*ml,.5*ml,.25*ml,.125*ml,.0625*ml):
                z=coeff+frac*direction;lip=2*np.sum(abs(z)/rad);hessian=8*np.sum(abs(z)/(rad*rad))
                pp=p+np.einsum('nki,k->ni',V,z);D=diameter(pp)
                row=dict(fraction=frac,vertex_D=float(D),ambient_Lip_deformation=float(lip),ambient_Hessian_bound=float(hessian),
                    whole_reach_guard_using_floating_reference=float((1-lip)**2/((1+lip)/R0+hessian)),
                    convex_hull_support_margin=float(hw['min_hull_bound']-np.sum(abs(z))))
                if D>Dlimit or not admissible(frac):
                    row['accepted']=False;row['reason']='whole diameter or injective ambient guard';trials.append(row);continue
                cand=Dirichlet(pp,f,rb,rt);_,r2,w2,_=cand.profile(o.profile_order);value=float(np.linalg.norm(w2*r2));row['density_RMS']=value
                if value>=old-1.e-9:
                    row['accepted']=False;row['reason']='pinned density residual';trials.append(row);continue
                check=glued_contacts(pp,f,rb,rt);row['complete_glued_triangle_check']=check
                if check['disjoint_index_triangle_contact_candidates']:
                    row['accepted']=False;row['reason']='actual reclosed mesh contact';trials.append(row);continue
                coeff=z;current=cand;row['accepted']=True;accepted=True;trials.append(row);break
            hist.append(dict(stage=stage,old_density_RMS=old,old_density_Linf=float(abs(res).max()),
                jacobian_directional_error_quantiles=np.quantile(jerr,[0,.5,.99,1]).tolist(),attempts=trials))
            print('PINNED_HARMONIC_STEP '+json.dumps(hist[-1],allow_nan=False),flush=True)
            if not accepted:break
        pcoord,final_chart=conjugate(current,uv,df,src,L);bb,rr,ww,_=current.profile(o.profile_order)
        state=folder/'pinned_density_actual.npz'
        np.savez_compressed(state,p=current.p,f=f,rim0=rb,rim1=rt,H=current.H,disk_conjugate=pcoord,
            parent_vertex=p,control_indices=np.array([i for i,_ in sel]),support_radii=rad,coefficients=coeff,
            density_profile=bb,old_hull_barycentrics=hw['bary'],old_hull_facets=hw['vertices'],source_annulus_sha256=sha(o.annulus),source_disk_sha256=sha(o.disk))
        result=dict(parent_native_return_sha256=sha(o.native_return),parent_cut_annulus_sha256=sha(o.annulus),parent_disk_sha256=sha(o.disk),
            actual_state_sha256=sha(state),initial=initial,steps=hist,final_conjugate=final_chart,
            physical_rim_support_clearance=hw['physical_rim_clearance'],sampled_core_support_clearance=hw['sampled_core_clearance'],
            corrected_finite_reference_reach_floating=R0,full_convex_hull_diameter_cap=Dold,conditional_full_reach_target=target,
            actual_density_RMS=float(np.linalg.norm(ww*rr)),actual_density_Linf=float(abs(rr).max()),actual_vertex_D=float(diameter(current.p)),
            nominal_shape_modes=len(sel),actual_changed_coefficients=int(np.count_nonzero(coeff)),science_ns=time.perf_counter_ns()-start,
            scope='The actual positive physical chart and its marked cut are used. A PL harmonic gradient and its conjugate may have face jumps or folds. A compatible C2 collar, true whole reach and a continuous exact-density equation are still required.')
        (folder/'return.json').write_text(json.dumps(result,allow_nan=False,sort_keys=True,separators=(',',':'))+'\n')
        print('PINNED_HARMONIC_RETURN '+json.dumps(result,sort_keys=True,allow_nan=False),flush=True)
    finally:print('PINNED_HARMONIC_SCIENCE_NS',time.perf_counter_ns()-start,flush=True)


if __name__=='__main__':main()
