"""Reconstitute only the implicit R809 physical position missing from its chosen accepted-state receipt.

The original two true rings, complete accepted pair, native frame, and
R792 material are immutable operands. No old trial, J, SVD, QR or shell is run.
"""
import hashlib,io,json
import numpy as np
from scipy.interpolate import PPoly
from r785_actual_nonlinear_cap_continuation_20261128 import authenticated
from r785_actual_matched_pose_search import arrays
from r792_fourier_body_and_anchored_pose import restricted_master
from r809_conducted_material_frame import hat,chart_rr,radial_velocity_jet
from r809_one_frame_world_surface import Surface
from r809_paid_rational_rings_and_two_true_seams import TrueRing,SewnSurface,jets_after_pose
from r809_true_parent_frame_fields import Design
from r809_frame_complete_physical_operator import identifier


def file(root,spec):
    return authenticated(root/spec['name'],spec['bytes'],spec['sha256'])


def from_npz(data):
    with np.load(io.BytesIO(data),allow_pickle=False) as t:return {k:t[k] for k in t.files}


def stored_ring(r,h,j,num,lower):
    v=TrueRing.__new__(TrueRing);v.r=float(r);v.h=h;v.j=j;v.num=num;v.j_lower=float(lower)
    v.f=np.fft.fftfreq(len(h),1/len(h));v.node=2*np.pi*np.arange(len(h))/len(h)
    return v


def restore(book,root,pins):
    root=root/'r809';src=pins['r809']
    final=json.loads(file(root,src['members']['final']))
    prev=json.loads(file(root,pins['r792_final']))
    master=from_npz(file(root,pins['r792_master']))
    cfg=json.loads(file(root,src['members']['config']))
    if final['kind'] not in ('terminal','paid_partial') or final['fingerprint']!=src['fingerprint']:
        raise ValueError('R809 must have naturally ended with the selected physical state.')
    units={}
    for line in file(root,src['members']['units']).splitlines():
        item=json.loads(line);k=item['key']
        if item['fingerprint']!=src['fingerprint'] or k in units:raise ValueError('Wrong or duplicate R809 original unit.')
        units[k]=item
    if len(units)!=final['retained_units']:raise ValueError('Incomplete original R809 science ledger.')
    sel=src['selected'];pair=sel['pair_key'];st=sel['stage']
    resolved=json.loads((root/'r825-resolved-original-operands.json').read_bytes())
    accept=resolved['accepted_key'];tag=pair.rsplit('_q_',1)[0]
    if (resolved['original_fingerprint']!=final['fingerprint'] or resolved['pair_key']!=pair
            or not accept.startswith(tag+f"_i{sel['iteration']}_")
            or units[accept]['data']!=final['last_accepted']):
        raise ValueError('The exact original stage, accepted iteration, or full terminal record differs.')
    acc=units[accept]['data'];x=np.asarray(acc['x'],dtype='<f8')
    if not accept.endswith('_accepted') or not np.array_equal(x,final['last_accepted']['x']):
        raise ValueError('The requested R809 state is not the last genuine acceptance.')
    tag=accept.split('_i')[0]
    if not tag.startswith(f'r809_s{st}_mixture_') or pair!=tag+'_q_'+identifier(x)+'_pair':
        raise ValueError('Different accepted stage, full parameters, positive baseline or true material.')
    if len(x)!=sel['dimension'] or hashlib.sha256(x.tobytes()).hexdigest()!=sel['x_sha256']:
        raise ValueError('The complete and selected native R809 vector differs.')
    def saved(k):
        rec=units[k]['data'];name='a_'+hashlib.sha256(k.encode()).hexdigest()+'.npz'
        if rec['kind']!='npz' or rec['name']!=name:raise ValueError('Wrong native R809 material key.')
        return from_npz(file(root,rec))
    z=saved(pair);base=saved(tag+'_native_full_rotation_grid')
    if not bool(z['regular']) or not bool(base['regular']) or not np.array_equal(z['original_x'],x):
        raise ValueError('A selected full physical native object differs from that acceptance.')
    for k,p in (('work_summary','work'),('independent_summary','independent')):
        if json.loads(bytes(z[k]))!=acc['observation'][p]:raise ValueError('R809 accepted physical summaries differ.')
    mat=restricted_master(master,2);ordinary=mat['r'][1:-1];source=final['prior']['last_true_independent_read']
    C=np.asarray(source['true_center']);spin=source['actual_primary_cap_twist']
    theta=final['prior']['last_true_independent_read']['theta'] if 'theta' in source else prev['actual']['theta']
    if abs(float(np.sin(theta))+.275)>1.e-12:raise ValueError('Lost original true finite inner tilt.')
    cuts=[]
    for i in (1,len(mat['r'])-2):
        obj=saved(f'r809_true_source_two_vectors_r_{i}')
        if float(obj['r'])!=mat['r'][i]:raise ValueError('Wrong physical R809 inner/outer seam radius.')
        cuts.append(stored_ring(obj['r'],obj['native_map'],obj['native_j'],obj['native_fraction_numerators'],obj['native_lower']))
    r=base['r'];psi=base['psi'];R0,R0r,R0p,R0rr=base['values']
    def build():
        stage=cfg['stages'][st];space=Design(ordinary[0],ordinary[-1],stage['spans'],stage['order'])
        pose,p=space.split(x)
        angles=np.stack([np.ones_like(psi)]+[f(j*psi) for j in range(1,space.k+1) for f in (np.cos,np.sin)],axis=-1)
        yrr=np.einsum('ri,uj,ijc->ruc',space.spline(r,nu=2),angles,p,optimize=True)
        y,yr=z['actual_coordinate'],z['actual_coordinate_r']
        D=np.linalg.inv(np.eye(3)-hat(y));Rr=(2*D@hat(yr)@D)@R0+(2*D-np.eye(3))@R0r
        Rrr=chart_rr(R0,R0r,R0rr,y,yr,yrr)
        fields={k:z['analytic_base_'+k] for k in ('r','m','mr','R','ar','z')}
        fields['Rr']=Rr
        zr,vr=radial_velocity_jet(fields,Rrr)
        rad,m=fields['r'],fields['m'];P,T=fields['R'][...,0],fields['R'][...,1]
        V=m[...,None]*P+(rad*fields['z'])[...,None]*T
        velocity=np.concatenate((fields['z'][...,None],V),axis=-1)
        deriv=np.concatenate((zr[...,None],vr),axis=-1)
        poses=[(np.eye(3),pose[1:],pose[0]),(np.eye(3),np.zeros(3),0.)];ends=[]
        for ring,pp in zip(cuts,poses,strict=True):
            truth,_=jets_after_pose(ring,psi,pp)
            ja=np.zeros((3,len(psi),4));ja[...,1:]=truth[:,0];ends.append(ja)
        core=Surface(r,velocity,deriv,*ends,*cfg['seam_widths'])
        sewn=SewnSurface(core,*cuts,*cfg['seam_widths'],*poses);out=dict(
             coeff=core.vel.c,primitive=core.integral.c,r=r,freq=core.frequency,
             outer=core.outer0,jump=core.jump,left=core.left,right=core.right,
             width=cfg['seam_widths'],pose=pose)
        for k,(_,_,built,_,_) in enumerate(sewn.cuts):
            out['map'+str(k)]=built.h;out['j'+str(k)]=built.j;out['num'+str(k)]=built.num
            out['lower'+str(k)]=np.asarray(built.j_lower)
        return out
    out=arrays(book,'r825_reconstruct_actual_R809_velocity_second_trace_and_two_cuts_'+identifier(x),build)
    core=Surface.__new__(Surface);core.r=out['r'];core.a,core.b=core.r[[0,-1]];core.iw,core.ow=out['width']
    core.frequency=out['freq'];core.vel=PPoly.construct_fast(out['coeff'],core.r,extrapolate=False)
    core.integral=PPoly.construct_fast(out['primitive'],core.r,extrapolate=False);core.outer0=out['outer']
    core.jump,core.left,core.right=(out[k] for k in ('jump','left','right'))
    surface=SewnSurface.__new__(SewnSurface);surface.base=core;pose=out['pose'];surface.cuts=[]
    poses=[(np.eye(3),pose[1:],pose[0]),(np.eye(3),np.zeros(3),0.)]
    for k,(side,ring,width,pp) in enumerate(zip((-1,1),cuts,out['width'],poses,strict=True)):
        other=stored_ring(ring.r,out['map'+str(k)],out['j'+str(k)],out['num'+str(k)],out['lower'+str(k)])
        surface.cuts.append((side,ring,other,width,pp))
    observed=acc['observation']['independent']
    if (not np.array_equal(C+pose[1:],observed['center']) or float(spin+pose[0])!=observed['actual_primary_cap_twist']
            or float(theta)!=observed['theta']):
        raise ValueError('Restored R809 actual center, proper spin, or tilt differs from its independent physical report.')
    info=dict(prior_final=final,source_npz=src['selected'],x=x,kind=final['kind'],next=final['next'],
              accepted_source_work=acc['observation'],material=mat,original_792=prev,
              theta=float(theta),center=C+pose[1:],spin=float(spin+pose[0]),
              physical_length=float(master['target_length']),zerr=float(master['zerr']))
    return surface,info
