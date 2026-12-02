"""Compare physical torus shapes through two fixed marked harmonic coordinates.

The input is an actual matched NPZ from torsion_helix_skin_full_material_equation.
The native skin, labels, both cochains and every marked chart are reconstructed.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile
import time
for name in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[name]=os.environ.get('TORUS_BLAS_THREADS','1')
import numpy as np
from scipy.linalg import eigvalsh
from scipy.optimize import minimize,LinearConstraint,Bounds
from scipy.spatial import ConvexHull
from scipy.spatial.distance import pdist
from torsion_helix_skin_actual_state import State,read
from torsion_helix_skin_flat_coordinates import Chart,marking,cross2
from torsion_helix_skin_full_material_equation import Native,RoundCore
from torsion_helix_skin_mesh_hodge import Triangles
import torsion_helix_skin_membrane as mem
from torsion_helix_whitney_global_skin import MATERIAL
from torsion_helix_whitney_weighted_lifts import Powers
from torsion_helix_true_band_minimax import ScientificCheckpoint,json_safe


def qtile(x):
    return np.quantile(x,[0,.5,.95,.99,1]).tolist()


def gram_error(g0,g1):
    L=np.linalg.inv(np.linalg.cholesky(g0))
    eig=np.linalg.eigvalsh(L@g1@L.swapaxes(-1,-2))
    return np.max(abs(eig-1),axis=-1)


def translation_metrics(A,B,grid,shift,D):
    i,w,x,l=A.flat_values(grid);j,v,y,k=B.flat_values(grid+shift)
    err=gram_error(A.gram[i],B.gram[j])
    sub=np.linspace(0,len(x)-1,min(430,len(x)),dtype=int)
    xc=x[sub]-x[sub].mean(axis=0);yc=y[sub]-y[sub].mean(axis=0)
    u,_,vt=np.linalg.svd(xc.T@yc)
    diff=np.linalg.norm(xc@(u@vt)-yc,axis=1)
    lower=max(np.sqrt(np.mean(diff**2)),.5*np.max(abs(pdist(x[sub])-pdist(y[sub]))))
    def G(c):
        return np.array([[c.P*c.P,c.P*c.Q],[c.P*c.Q,1+c.Q*c.Q]])
    ge=eigvalsh(G(B),G(A))
    ratio=A.lam[i]/B.lam[j]
    scalar=np.max(abs(ratio[:,None]*ge-1),axis=1)
    return dict(shift=np.asarray(shift).tolist(),samples=len(i),physical_gram_error=qtile(err),
                physical_sample_material_lower=lower,material_lower_over_D=lower/D,
                full_O3_RMS_lower=np.sqrt(np.mean(diff**2)),tested_alignment_sample_max=diff.max(),
                cofactor_eigenvalues=ge.tolist(),face_scalar_predictor=qtile(scalar),
                smoothed_log_advection=qtile(abs(l-k)),harmonic_chart=not(A.positive or B.positive))


def grid_points(n):
    x,y=np.meshgrid((np.arange(n)+.17317)/n,(np.arange(n)+.37129)/n,indexing='ij')
    return np.stack((x.ravel(),y.ravel()),axis=1)


def sat(first,others):
    # Clockwise triangle interiors are right of all three directed edges.
    e=np.roll(first,-1,axis=0)-first
    d=others[:,None,:,:]-first[None,:,None,:]
    left=np.max(np.min(cross2(e[None,:,None,:],d),axis=2)/np.linalg.norm(e,axis=1),axis=1)
    v=np.roll(others,-1,axis=1)-others
    a=first[None,None,:,:]-others[:,:,None,:]
    right=np.max(np.min(cross2(v[:,:,None,:],a),axis=2)/np.linalg.norm(v,axis=2),axis=1)
    return np.maximum(left,right)


def exact_overlay(A,B,shift):
    # Floating finite-triangle enumeration, with separate uncertain contacts.
    if B.bins is None:B.prepare_bins()
    nb=B.nb;positive=0;uncertain=0;tested=0;peak=0.;possible=0.;worst=None
    for i,orig in enumerate(A.uv):
        tri=orig+shift
        lo=np.floor(tri.min(axis=0)*nb-1.e-10).astype(int)
        hi=np.floor(tri.max(axis=0)*nb+1.e-10).astype(int)
        pool=set()
        for k in range(lo[0],hi[0]+1):
            for l in range(lo[1],hi[1]+1):
                for j,s,t in B.bins.get((k%nb,l%nb),()):
                    pool.add((j,k//nb-s,l//nb-t))
        if not pool:raise ArithmeticError("Missing candidate when comparing complete chart triangles")
        rows=np.asarray(sorted(pool),dtype=int);ids=rows[:,0]
        boxes=B.uv[ids]+rows[:,None,1:]
        box=(boxes.max(axis=1)>=tri.min(axis=0)-1.e-12).all(axis=1)&(
                 boxes.min(axis=1)<=tri.max(axis=0)+1.e-12).all(axis=1)
        ids=ids[box];boxes=boxes[box];tested+=len(ids)
        gap=sat(tri,boxes)
        inside=gap< -4.e-13;maybe=gap<=4.e-13
        positive+=int(inside.sum());uncertain+=int((maybe&~inside).sum())
        if np.any(maybe):
            err=gram_error(A.gram[i],B.gram[ids[maybe]])
            possible=max(possible,float(err.max()))
            good=inside[maybe]
            if np.any(good) and err[good].max()>peak:
                pos=np.flatnonzero(good)[np.argmax(err[good])]
                peak=float(err[pos]);worst=[i,int(ids[maybe][pos])]
    return dict(shift=np.asarray(shift).tolist(),candidate_boxes=tested,positive_area_overlaps=positive,
                near_boundary_pairs=uncertain,physical_Gram_peak_positive_pairs=peak,
                peak_including_boundary_uncertainty=possible,worst_faces=worst)


def anchors(A,st):
    vv,bc,dist=mem.closest_anchors(A.m,st.p)
    lookup={tuple(k):i for i,k in enumerate(A.m.f)}
    fi=np.asarray([lookup[tuple(k)] for k in vv],int)
    angles,h=st.labels.T
    _,T,N,_,_=st.core.frame(angles)
    U=T-h[:,None]*N
    return fi,bc,dist,U


def pull_vertex(values,mesh,fi,w):
    return np.einsum('ni,ni...->n...',w,values[mesh.f[fi]])


def rate_grid(A,W,fi,bc,af,aw,loggrad):
    e,p,v,face_rate=A.differential(W)
    chart_v=pull_vertex(p,A.m,fi,bc)
    scalar=pull_vertex(v,A.m,fi,bc)-np.einsum('ni,ni->n',loggrad,chart_v)
    # For U relative to physical transport W the anchor speed condition is
    # xi - dphi + dchi(W) = dchi(U).
    w_anchor=pull_vertex(W,A.m,af,aw)
    mark=-pull_vertex(p,A.m,af,aw)+np.einsum('nai,ni->na',A.forms[af],w_anchor)
    return e,scalar,mark,p,v,face_rate


def fit(A,grid,M,st,anchor_weight,limits,guide=None):
    if guide is None:guide=A
    fi,bc=guide.locate(grid)
    m=A.m
    # A folded harmonic chart only furnishes local shape equations. The verified
    # positive guide supplies the global mesh sampling and finite physical comparison.
    dA=(A.uv[fi,1:]-A.uv[fi,:1]).transpose(0,2,1)
    scale=np.linalg.norm(dA,axis=(1,2))**2
    good=(A.jac[fi]<0)&(abs(np.linalg.det(dA))>1.e-10*scale)
    fi=fi[good];bc=bc[good]
    if len(fi)<max(12,len(grid)//3):raise ArithmeticError('Insufficient regular harmonic faces for a local shape derivative')
    loggrad=np.einsum('ni,nij->nj',A.logv[m.f[fi,1:]]-A.logv[m.f[fi,:1]],np.linalg.inv(dA[good]))
    count=len(fi)
    af,aw,dist,U=anchors(A,st)
    target=np.einsum('nai,ni->na',A.forms[af],U)
    nr=2+count;nc=M.shape[1]
    H=np.zeros((nr+target.size,nc+2))
    cols=[]
    for k in range(nc):
        W=M[:,k].toarray().reshape(-1,3)
        e,scalar,mark,_,_,_=rate_grid(A,W,fi,bc,af,aw,loggrad)
        H[:,k]=np.r_[e[1,1]/A.P,-e[0,1]/A.P,
                      scalar/np.sqrt(count),(anchor_weight*mark/np.sqrt(len(af))).ravel()]
    H[2:nr,-2:]=loggrad/np.sqrt(count)
    H[nr:,-2:]=np.tile(np.eye(2),(len(af),1))*anchor_weight/np.sqrt(len(af))
    y=np.r_[np.zeros(nr),anchor_weight*target.ravel()/np.sqrt(len(af))]
    out={}
    for mode,start in [('translation_only',nc),('moving_skin',0),('feasible_moving_skin',0)]:
        h=H[:,start:]
        scale=np.linalg.norm(h,axis=0)
        use=scale>1.e-11
        hs=h[:,use]/scale[use]
        reg=np.zeros(h.shape[1])
        if start==0:reg[:-2]=.002/st.D
        reg=reg[use]/scale[use]
        sol=np.linalg.lstsq(np.vstack((hs,np.diag(reg))),np.r_[y,np.zeros(sum(use))],rcond=1.e-8)[0]
        x=np.zeros(nc+2);x[start+np.flatnonzero(use)]=sol/scale[use]
        status=None
        if mode=='feasible_moving_skin':
            G,bound=limits
            ridge=np.r_[np.full(nc,.002/st.D),0.,0.]
            mat=H.T@H+np.diag(ridge**2);rhs=H.T@y
            constraints=LinearConstraint(G,-bound,np.inf) if len(G) else ()
            ans=minimize(lambda z:.5*z@(mat@z)-rhs@z,np.zeros(nc+2),jac=lambda z:mat@z-rhs,
                 constraints=constraints,bounds=Bounds(np.r_[np.full(nc,-1.),-4.,-4.],
                                                       np.r_[np.ones(nc),4.,4.]),
                 method='SLSQP',options={'maxiter':220,'ftol':2.e-12})
            x=ans.x
            status=dict(success=bool(ans.success),message=str(ans.message),
                        linear_constraints=len(G),minimum_slack=float(np.min(G@x+bound)) if len(G) else None)
        resid=H@x-y
        out[mode]=dict(constrained_solver=status,global_harmonic_chart=A.home,used_grid_points=count,requested_grid_points=len(grid),total_rms_norm=np.linalg.norm(resid),P_rate_over_P=resid[0],Q_rate_over_P=resid[1],
                       physical_anchors=len(af),anchor_source_offset=qtile(dist),
                       marked_anchor_velocity_error=qtile(np.linalg.norm(resid[nr:].reshape(-1,2),axis=1)*
                                                          np.sqrt(len(af))/anchor_weight),
                       smoothed_advected_loglambda_rate=qtile(abs(resid[2:nr])*np.sqrt(count)),
                       stationary_center_columns=int(nc-np.sum(np.linalg.norm(H[:,:nc],axis=0)>1.e-11)),
                       translation_velocity=x[-2:],aux_center_velocity=x[:nc].reshape(-1,3))
        cols.append(x)
    return out,cols[-1]


def mesh_from(p,f,n):
    m=Triangles(p,f,n)
    if not np.array_equal(m.f,f):raise ArithmeticError("Independent projection changed the marked orientation")
    return m


def compare(A,B,grid,shifts,D,overlay):
    out=[translation_metrics(A,B,grid,s,D) for s in shifts]
    if overlay:
        for i in sorted(set([0,int(np.argmin([r['physical_gram_error'][-1] for r in out]))])):
            out[i]['complete_overlay']=exact_overlay(A,B,np.asarray(shifts[i]))
    return out


def paired_charts(a,b,co):
    A,B=Chart(a,co),Chart(b,co)
    # Reduce the shear in the INITIAL marked chart by changing the common integral pair once.
    k=int(np.rint(A.Q/A.P))
    if k:
        co=co.copy();co[:,0]+=k*co[:,1]
        A,B=Chart(a,co),Chart(b,co)
    return A,B,co,k


def control(n):
    R,a=1.,.32;ns,nv=28,20
    t,v=np.meshgrid(2*np.pi*(np.arange(ns)+.271)/ns,2*np.pi*(np.arange(nv)+.351)/nv,indexing='ij')
    normals=np.stack((np.cos(t)*np.cos(v),np.sin(t)*np.cos(v),np.sin(v)),axis=-1).reshape(-1,3)
    p=np.stack(((R+a*np.cos(v))*np.cos(t),(R+a*np.cos(v))*np.sin(t),a*np.sin(v)),axis=-1).reshape(-1,3)
    idx=np.arange(len(p)).reshape(ns,nv);ri=np.roll(idx,-1,axis=0);up=np.roll(idx,-1,axis=1)
    dg=np.roll(ri,-1,axis=1)
    f=np.vstack([np.stack(x,axis=-1).reshape(-1,3) for x in ((idx,ri,dg),(idx,dg,up))])
    m=Triangles(p,f,normals)
    co,mark=marking(m,RoundCore(R,a),2*(R+a),84)
    A,B,co,k=paired_charts(m,m,co)
    if not A.home:raise ArithmeticError('Round torus did not give a globally invertible harmonic chart')
    g=grid_points(n)
    phi=.143;rot=np.array([[np.cos(phi),-np.sin(phi),0],[np.sin(phi),np.cos(phi),0],[0,0,1.]])
    p1=p@rot.T+[.04,-.07,.02];B=Chart(mesh_from(p1,m.f,normals@rot.T),co)
    rigid=translation_metrics(A,B,g,np.zeros(2),2*(R+a))
    W=np.cross([.13,-.21,.31],p)+np.array([-.32,.13,.19])
    e,dp,v,dl=A.differential(W)
    jac=dict(energy=np.max(abs(e)),potentials=np.max(abs(dp)),log_lambda=np.max(abs(dl)))
    affine=dilation=None
    h=2.e-5
    # Isotropic dilation and an anisotropic smooth material perturbation test distinct Jacobian components.
    W2=p*np.array([.18,-.11,.07])
    C=Chart(mesh_from(p+h*W2,m.f,normals),co)
    e,dp,v,dl=A.differential(W2)
    affine=dict(moduli_forward_absolute_error=np.max(abs((C.energy-A.energy)/h-e)),
             material_face_log_lambda_forward_error=np.max(abs((np.log(C.lam)-np.log(A.lam))/h-dl)),
             potential_forward_error=np.max(abs((C.phi-A.phi)/h-dp)))
    S=Chart(mesh_from((1+h)*p,m.f,normals),co)
    dilation=translation_metrics(A,S,g,np.zeros(2),2*(R+a))
    expected=(1+h)**2-1
    if max(jac.values())>3.e-8 or rigid['physical_gram_error'][-1]>4.e-8 or max(affine.values())>4.e-4 or abs(dilation['physical_gram_error'][-1]-expected)>2.e-8:
        raise ArithmeticError('Independent rigid, anisotropic or dilational chart oracle failed')
    return dict(marking=mark,harmonic=A.stats(),rigid=rigid,rigid_derivative=jac,
                anisotropic_derivative=affine,dilation=dilation,expected_dilation_error=expected)



def legal_velocity_cone(c,n,q2,t,r,h):
    base=c[:len(n)];extra=c[len(n):];rows=[];limits=[]
    facets=ConvexHull(base).equations
    for j,v in enumerate(extra):
        d=v-base
        sat=t*np.sum(d*d,axis=1)-2*r*np.einsum('ki,ki->k',d,n)+r*r-q2[len(n)+j]
        jets=2*t*d-2*r*n
        walls=-facets[:,:3];distance=-(facets[:,:3]@v+facets[:,3])
        for v0,s0 in ((jets,sat),(walls,distance)):
            keep=s0<h*np.sum(abs(v0),axis=1)+2.e-9
            for axis,slack in zip(v0[keep],s0[keep]):
                row=np.zeros(3*len(extra)+2);row[3*j:3*j+3]=axis
                rows.append(row);limits.append(max(0.,float(slack))/h)
    return np.asarray(rows).reshape(-1,3*len(extra)+2),np.asarray(limits)


def band_phase(A,B,st,phase):
    t,u=st.labels.T
    p,_,_,binorm,_=st.core.frame(t+phase/st.core.d)
    target=p+u[:,None]*binorm
    def taking(C,xyz):
        v,bc,d=mem.closest_anchors(C.m,xyz)
        ix={tuple(k):i for i,k in enumerate(C.m.f)}
        fi=np.array([ix[tuple(k)] for k in v])
        return np.einsum('nij,ni->nj',C.uv[fi],bc),d
    x,d0=taking(A,st.p);y,d1=taking(B,target)
    delta=y-x
    mu=np.mean(np.exp(2j*np.pi*delta),axis=0)
    shift=np.angle(mu)/(2*np.pi)
    err=(delta-shift+.5)%1.-.5
    _,_,mapped,_=B.flat_values(x+shift)
    return shift,dict(phase=phase,chart_translation=shift,concentration=abs(mu),
                true_physical_endpoint_band_errors=qtile(np.linalg.norm(mapped-target,axis=1)),
                translation_scatter=qtile(np.linalg.norm(err,axis=1)),
                start_band_offsets=qtile(d0),target_band_offsets=qtile(d1))


def endpoint(A,B,st,grid,phase,D,overlay):
    if not (A.home and B.home):
        return dict(unavailable='The candidate flat chart is not globally invertible')
    shift,band=band_phase(A,B,st,phase)
    shifts=[np.zeros(2),shift,-shift,.5*shift]
    return dict(band=band,comparisons=compare(A,B,grid,shifts,D,overlay))


def go():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--input-checkpoint',required=True);ap.add_argument('--equal-repair',required=True)
    ap.add_argument('--weighted-repair',required=True);ap.add_argument('--radius-return',required=True)
    ap.add_argument('--mesh-helper',required=True)
    ap.add_argument('--cartesian-helper',help='Independent bracketing query executable (recommended baseline)')
    ap.add_argument('--cartesian-grid',type=int,default=54)
    ap.add_argument('--cartesian-offset',type=float,nargs=3,default=[.217,.419,.713])
    ap.add_argument('--matched-state',help='Optional public labelled NPZ; a native fixed-state run is supported independently')
    ap.add_argument('--subdivision',type=int,default=0);ap.add_argument('--grid',type=int,default=25)
    ap.add_argument('--push-segments',type=int,default=180)
    ap.add_argument('--anchor-weight',type=float,default=3.)
    ap.add_argument('--physical-steps',type=float,nargs='+',default=[.0005,.0025])
    ap.add_argument('--complete-overlay',action='store_true')
    ap.add_argument('--checkpoint-file',default='fixed_chart_shape_checkpoints.jsonl')
    ap.add_argument('--save-state',help='Optional directory for a feasible new physical endpoint and fixed cochains')
    o=ap.parse_args()
    if (o.grid<8 or o.push_segments<30 or min(o.physical_steps)<=0 or o.subdivision<0 or o.cartesian_grid<18):
        ap.error('Invalid surface or continuation resolution')
    cp=ScientificCheckpoint(o.checkpoint_file);start=time.perf_counter_ns()
    try:
        ctrl=control(min(19,o.grid));cp.save('fixed_marking_round_torus_control',ctrl)
        st=State(o.input_checkpoint,o.equal_repair,o.weighted_repair)
        rec=read(o.radius_return)['best'];r=rec['r'];t=st.t
        c,q2,meta=st.build(r,fraction_scale=np.asarray(rec['all_weight_scales']))
        D=meta['D'];st.D=D
        if (np.max(abs(c[len(st.p):]-rec['extra_sites']))>1.e-8 or
            np.max(abs(q2[len(st.p):]-rec['extra_q2']))>1.e-8 or abs(D-rec['D'])>1.e-8):
            raise ValueError('The archived physical source shape failed reconstruction')
        marks={k:hashlib.sha256(Path(k).read_bytes()).hexdigest() for k in
               [o.input_checkpoint,o.equal_repair,o.weighted_repair,o.radius_return, o.mesh_helper]+([o.cartesian_helper] if o.cartesian_helper else [])+
                ([o.matched_state] if o.matched_state else [])}
        cp.save('restored_fixed_source_input',dict(hashes=marks,D=D,r=r,t=t))
        with tempfile.TemporaryDirectory(prefix='markedskin_') as temp:
            native=Native(o.mesh_helper,temp)
            if o.matched_state:
                with np.load(o.matched_state,allow_pickle=False) as dat:
                    p=dat['initial_points'];p1=dat['advected_points'];f=dat['triangles']
                    moved=dat['actual_centers'];h=float(dat['h'])
                    if (dat['squared_radii'].shape!=q2.shape or np.max(abs(dat['squared_radii']-q2))>1.e-9
                        or np.max(abs(moved[:len(st.p)]-c[:len(st.p)]))>1.e-9):
                        raise ValueError('The NPZ does not use the restored source centers and weights')
                pp,n,sup,_=native.run('project',c,q2,t,points=p)
                gap=native.last_gradient_norm/(2*(1.-t))
                pp1,n1,_,_=native.run('project',moved,q2,t,points=p1)
                er=max(np.max(np.linalg.norm(pp-p,axis=1)),np.max(np.linalg.norm(pp1-p1,axis=1)))
                if er>6.e-8:raise ValueError('Matched material vertices fail the actual native quadratic checks')
            elif o.cartesian_helper:
                from torsion_helix_skin_cartesian_surface import extract
                p,n,sup,f,gap,stat=extract(o.cartesian_helper,native,c,q2,t,D,o.cartesian_grid,
                                           o.cartesian_offset,temp)
                cp.save('independent_embedded_cartesian_physical_mesh',stat)
                p1=p;n1=n;h=0.;er=0.
            else:
                p,n,sup,ff=native.run('mesh',c,q2,t,level=o.subdivision)
                gap=native.last_gradient_norm/(2*(1.-t));f=Triangles(p,ff,n).f
                p1=p;n1=n;h=0.;er=0.
            m=mesh_from(p,f,n);m.skin_gap=gap
            geomdot=np.einsum('ni,ni->n',m.normal,n[m.f].mean(axis=1))
            if o.save_state:
                dst=Path(o.save_state);dst.mkdir(parents=True,exist_ok=True)
                np.savez_compressed(dst/'initial_physical_skin.npz',initial_points=p,advected_points=p,
                    triangles=m.f,actual_centers=c,squared_radii=q2,h=0.)
            cp.save('independent_baseline_geometry_and_saved_indices',dict(geometry=m.stats(),
                    face_normal_sign_failures=int(np.sum(geomdot<=0)),minimum_normal_dot=geomdot.min()))
            if o.cartesian_helper and not o.matched_state:
                rho=float(rec['whole_skin_reach']);spacing=D/o.cartesian_grid;dcell=np.sqrt(3.)*spacing
                df=np.max(m.length[m.eid],axis=1)
                if dcell>=rho:raise ArithmeticError('Grid diameter exceeds the available whole-skin radius')
                # Stable form of rho-sqrt(rho**2-df**2/3).
                eps=(df*df/3)/(rho+np.sqrt(rho*rho-df*df/3))
                slack=geomdot-(df+eps)/rho
                cp.save('global_cartesian_coverage_and_one_sheet_margin',dict(
                    source_R=rho,cell_diameter=dcell,physical_face_diameter=qtile(df),
                    maximum_two_sided_Hausdorff_formula=float(eps.max()),
                    one_sheet_normal_projection_margin=qtile(slack),failed_faces=int(sum(slack<=0)),
                    worst_face=int(np.argmin(slack)),floating_all_faces_pass=bool(np.all(slack>0)),
                    hypotheses='True root locations, grid signs, analytic normals and whole radius presently represented in floating point.'))
            if o.cartesian_helper and not o.matched_state and np.any(geomdot<=0):
                raise ArithmeticError('Cartesian extraction has a true-normal orientation failure; the initial indexed state has been saved')
            end=mesh_from(p1,f,n1);grid=grid_points(o.grid)
            co,mark=marking(m,st.core,D,o.push_segments)
            cp.save('fixed_integral_marking',dict(mark=mark,geometry=m.stats(),NPZ_native_offset=er))
            A,B,co,k=paired_charts(m,end,co)
            if o.save_state:
                np.savez_compressed(Path(o.save_state)/'fixed_integer_marking.npz',edges=m.edges,cochains=co,initial_shear=k)
            pair=dict(source=A.stats(),endpoint=B.stats(),initial_integral_shear=k)
            cp.save('fixed_harmonic_chart_coordinates',pair)
            phase=MATERIAL[st.rank][1]
            tests=endpoint(A,B,st,grid,phase,D,o.complete_overlay)
            cp.save('actual_marked_harmonic_metric_and_material',tests)
            fallback=None;C=None
            if not (A.home and B.home):
                C=Chart(m,co,True);E=Chart(end,co,True)
                fallback=dict(source=C.stats(),endpoint=E.stats(),actual=endpoint(C,E,st,grid,phase,D,o.complete_overlay))
                cp.save('positive_graph_chart_direct_physical_metric_only',fallback)
            rates=None;trials=[];check=None
            if h>0:
                e,dp,v,dl=A.differential((p1-p)/h)
                check=dict(h=h,energy_finite_rate=(B.energy-A.energy)/h,
                    energy_forward_mismatch=(B.energy-A.energy)/h-e,
                    vertex_potential_tangent_error=qtile(np.linalg.norm((B.phi-A.phi)/h-dp,axis=1)),
                    material_loglambda_forward_mismatch=qtile(abs((np.log(B.lam)-np.log(A.lam))/h-dl)))
                cp.save('actual_matched_forward_shape_derivative',check)
            guide=A if A.home else C
            if guide is not None and guide.home:
                jac,sens=mem.motion_matrix(m,sup,c,q2,t,len(st.p))
                J=jac[:,2*len(p):].tocsc()
                limits=legal_velocity_cone(c,st.n,q2,t,r,max(o.physical_steps))
                rates,sol=fit(A,grid,J,st,o.anchor_weight,limits,guide)
                cp.save('physical_center_and_flat_translation_jacobian',dict(rates=rates,native_sensitivity=sens))
                aux=sol[:-2].reshape(-1,3);speed=sol[-2:]
                for step in o.physical_steps:
                    legal=mem.feasibility(c[:len(st.p)],st.n,c[len(st.p):],q2[len(st.p):],t,r,aux,step)
                    row=dict(step=step,legality=legal)
                    if legal['legal']:
                        cnew=c.copy();cnew[len(st.p):]+=step*aux
                        pp,nn,_,_=native.run('project',cnew,q2,t,points=p)
                        M=mesh_from(pp,f,nn);cc=Chart(M,co)
                        lev=Powers(cnew,q2,t).level()
                        row.update(chart=cc.stats(),whole_skin_reach=lev['reach'],D=D,
                            whole_skin_reach_over_D=lev['reach']/D,weighted_body_betti=lev['betti'],
                            actual_auxiliary_centers=cnew[len(st.p):],translation=step*speed)
                        dest=cc if guide is A else Chart(M,co,True)
                        row['actual_guide_kind']='harmonic' if guide is A else 'positive_graph'
                        if dest.home:
                            row.update(physical_metrics=translation_metrics(guide,dest,grid,step*speed,D))
                            srcface,srcw,srcdist,_=anchors(guide,st)
                            ax=np.einsum('nij,ni->nj',guide.uv[srcface],srcw)
                            _,_,mapped,_=dest.flat_values(ax+step*speed)
                            ang,uu=st.labels.T
                            tgt,_,_,bb,_=st.core.frame(ang+step/st.core.d)
                            base=np.einsum('nij,ni->nj',A.m.p[A.m.f[srcface]],srcw)
                            goal=tgt+uu[:,None]*bb
                            row['true_band_physical_label_error']=qtile(np.linalg.norm(mapped-goal,axis=1))
                            row['increment_band_label_rate_error']=qtile(np.linalg.norm((mapped-base)-(goal-st.p),axis=1)/step)
                            if o.complete_overlay:row['complete_overlay']=exact_overlay(guide,dest,step*speed)
                        if o.save_state:
                            dst=Path(o.save_state);dst.mkdir(parents=True,exist_ok=True)
                            np.savez_compressed(dst/f'marked_h_{step:.9g}.npz',initial_points=p,
                                advected_points=pp,triangles=f,actual_centers=cnew,squared_radii=q2,h=step,
                                integral_cochains=co,marked_translation=step*speed)
                    cp.save('actual_geometry_after_marked_center_update',row);trials.append(row)
            result=dict(rank=st.rank,D=D,r=r,control=ctrl,marking=mark,actual_source_and_endpoint=pair,
                   two_shape_tests=tests,positive_fallback=fallback,actual_NPZ_derivative=check,
                   physical_shape_jacobian=rates,finite_new_shapes=trials,source_hashes=marks,
                   science_ns=time.perf_counter_ns()-start)
            print(json.dumps(json_safe(result),sort_keys=True,allow_nan=False),flush=True)
    finally:
        cp.close();print('FIXED_MARKED_CHART_EXECUTION_NS',time.perf_counter_ns()-start,flush=True)


if __name__=='__main__':
    go()
