"""Continue from a saved whole surface; test the old near-mirror witnesses in both working layouts."""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import time
import traceback
import numpy as np
import r938_release_both_interior_spindle_mirrors_while_filtering_only_the_difference_from_the_two_true_rims as release
prev=release.prev
Q=release.Q


def pjet(reference,s):
    q=Fraction.from_float(float(s))
    j=min(max(prev.bisect_right(reference.knots,q)-1,0),len(reference.coefficients)-1)
    h=reference.knots[j+1]-reference.knots[j];t=(q-reference.knots[j])/h
    c=reference.coefficients[j];out=[]
    for k in range(3):
        z=Fraction(0)
        for w in reversed(c):z=z*t+w
        out.append(float(z/h**k));c=[i*v for i,v in enumerate(c)][1:]
    return out


def derivative(a,x,axis,n,cyclic=False):
    Z=np.moveaxis(a,axis,0);out=np.zeros_like(Z);N=len(x)
    for i in range(N):
        start=i-n//2 if cyclic else min(max(i-n//2,0),N-n)
        jj=np.arange(start,start+n);off=x[jj%N]+(np.floor_divide(jj,N)*2*np.pi if cyclic else 0)-x[i]
        h=max(abs(off));v=np.arange(n)
        w=np.linalg.solve((off[None,:]/h)**v[:,None],(v==1)/h)
        out[i]=np.tensordot(w,Z[jj%N],axes=1)
    return np.moveaxis(out,0,axis)


def audit(W,s,u,radius,targets):
    P,V,A=np.array([pjet(radius,t) for t in s]).T;P=P[:,None];V=V[:,None];K=(-A[:,None]/P)
    X,T,U,TT,TU,UU=W;N=np.cross(U,T)
    N/=np.linalg.norm(N,axis=-1)[...,None]
    dot=lambda x,y:np.sum(x*y,axis=-1)
    n=dot(TT,N);m=dot(TU,N)/P;ell=dot(UU,N)/P**2
    E=dot(T,T);F=dot(T,U)/P;G=dot(U,U)/P**2
    gram=np.stack((E,F,F,G),axis=-1).reshape((*E.shape,2,2))
    form=np.stack((n,m,m,ell),axis=-1).reshape(gram.shape)
    Linv=np.linalg.inv(np.linalg.cholesky(gram))
    val,evec=np.linalg.eigh(Linv@form@Linv.swapaxes(-1,-2))
    ray=Linv.swapaxes(-1,-2)@evec;selected=np.argmax(np.abs(val),axis=-1)
    derivs=[]
    for order in (3,5):
        d1=derivative(P*ell,s,0,order)-derivative(m,u,1,order,True)-V*n
        d2=(derivative(P**2*m,s,0,order)-P*derivative(n,u,1,order,True))/P
        derivs.append((d1,d2))
    pos=np.unravel_index(np.argmax(np.max(abs(val),axis=-1)),selected.shape)
    reads=[('absolute_principal_peak',*pos)]
    for i,(ss,uu) in enumerate(targets):
        ix=int(np.argmin(abs(s-ss)));iu=int(np.argmin(abs((u-uu+np.pi)%(2*np.pi)-np.pi)))
        reads.append(('requested_'+str(i),ix,iu));reads.append(('its_mirror_'+str(i),ix,
            int(np.argmin(abs(u-round(uu/Q)*Q)))))
    def item(key,i,j):
        k=selected[i,j];r=ray[i,j,:,k];r=r/np.linalg.norm(r)
        return dict(site=key,s=float(s[i]),u=float(u[j]),principal_values=val[i,j].tolist(),
            principal_direction_in_target_orthonormal_basis=r.tolist(),target_normalized_first_form=gram[i,j].tolist(),
            target_normalized_second_form=form[i,j].tolist(),intrinsic_target_K=float(K[i,0]),
            geometric_Gaussian=float(np.prod(val[i,j])),target_Gauss_residual=float(n[i,j]*ell[i,j]-m[i,j]**2-K[i,0]),
            target_Codazzi_3point=[float(v[i,j]) for v in derivs[0]],target_Codazzi_5point=[float(v[i,j]) for v in derivs[1]])
    return [item(*row) for row in reads]


def sites(spec,op,stored,extra):
    nr,nu,rs,ru=spec
    grids=[np.linspace(0.,1.,nr+1)[1:-1]+(rs-.5)/nr]
    L=float(stored[-1]);ext_s=[a+d for a,b in op['paid_peaks'] for d in extra['radial_neighbors']]
    samples=stored if extra['all_stored_radial'] else stored[::extra['radial_stride']]
    s=np.unique(np.r_[0.,L,L*grids[0],samples,ext_s,op['other_stations']])
    if s[0]<0 or s[-1]>L:raise ValueError('Physical guard outside the retained meridian')
    offs=np.array(extra['mirror_offsets']);axes=np.arange(4)*Q
    u=np.unique(np.r_[2*np.pi*(np.arange(nu)+ru)/nu,axes,((axes[:,None]+offs)%(2*np.pi)).ravel(),
        ((axes[:,None]-offs)%(2*np.pi)).ravel(),[b for _,b in op['paid_peaks']]])
    return s,u


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','parent','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());op=cfg['operator'];out=args.out
    out.mkdir(exist_ok=True,parents=True);start=time.perf_counter_ns()
    doc=dict(status='enter',old_axis_solves=0,repeated_old_LP=0,repeated_old_amplitudes=0,new_donor_solves=0,seeds=[],steps=[],held=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(doc,allow_nan=False,default=prev.jsonvalue)+'\n');tmp.replace(out/'summary.json')
    save()
    try:
        loc=lambda i:args.parent/cfg['files'][i].get('as_name',cfg['files'][i]['name'])
        for i,pin in enumerate(cfg['files']):
            with loc(i).open('rb') as f:
                if loc(i).stat().st_size!=pin['bytes'] or hashlib.file_digest(f,'sha256').hexdigest()!=pin['sha256']:
                    raise ValueError('Stored input identity changed: '+pin['name'])
        with np.load(loc(2),allow_pickle=False) as z:axes={k:z[k].copy() for k in z.files}
        radius=prev.FixedRadius(json.loads(str(axes['rational_radius_definition'])))
        L=float(axes['L']);H=float(axes['height'])
        if radius.knots[-1]!=Fraction.from_float(L):raise ValueError('Different rational and physical endpoint')
        summary=json.loads(loc(3).read_bytes());rec=summary['fixed_input'];P=rec['final_radius'];R=rec['working_ball']
        oldrep=json.loads(loc(8).read_bytes())
        if (oldrep['fixed_input']!=rec or oldrep['status']!='complete_two_independent_world_reads'
                or oldrep['fixed_length_ray']!=op['frozen_ray'] or rec['length']!=L or rec['pole_height']!=H):
            raise ValueError('Different previous complete position or metric')
        with np.load(loc(5),allow_pickle=False) as z:
            coeff=z['control'].copy()
        old=[]
        for i in (6,7):
            with np.load(loc(i),allow_pickle=False) as z:row={k:z[k].copy() for k in z.files}
            if not np.array_equal(row['control'],coeff):raise ValueError('Mismatched physical holding state')
            old.append(row)
        doc.update(fixed_input=rec,spindle_trace_interval_read=oldrep['true_spindle_six'],
            previous_complete_map_rows=[audit(q['six'],q['s'],q['u'],radius,op['paid_peaks']) for q in old]);save()
        with np.load(loc(0),allow_pickle=False) as z:
            cf=z['shoulder_primary_coefficients'][-1].copy();lower=z['six_at_labels'].transpose(1,0,2,3).copy()
        with np.load(loc(1),allow_pickle=False) as z:
            cap,ruled=prev.root.prior.receiver(z);upper=z['physical_covered_cap_six'].copy();labels=z['material_u'].copy()
        end=ruled.jet((P-cap.P)/cap.v,labels,arrival=True)[0]
        with np.load(loc(4),allow_pickle=False) as z:
            E=end.copy();E[0,0,:,2]+=H-cap.H
            if np.max(abs(E-z['nine']))>1e-10 or not np.array_equal(z['u'],labels):raise ValueError('Changed frozen receiving rim')
        keep=np.linspace(cap.P,.75,19)<P
        upper=np.concatenate((upper[:,:28],upper[:,28:][:,keep],prev.root.prior.parent.six(end)[:,None,::2]),axis=1)
        waist=prev.root.prior.parent.prev.relief.Waist(cfg['design'],160)
        body=prev.SelectedRim(P,prev.carrier.geom.lift.MirrorLift(axes),cf,waist,cap,ruled,(lower,upper),op,{})
        rims=release.TwoRims(body,L,op)
        src=release.Return(old[1],rims,op);bsp=release.radial_space(L,op['release_breaks'])
        donors=[(lower,0.),(upper,H-cap.H)]
        short=release.real.FixedMaterial.donor_cloud([(w[:,::2,::3],a) for w,a in donors],H)
        full=release.real.FixedMaterial.donor_cloud(donors,H)
        def layout(pair,spec,detail,hard):
            s,u=sites(spec,op,old[1]['s'],detail);W=src.position(s,u,*pair)
            pp=np.array([radius(float(v)) for v in s]);hd=body.ends(u)
            er=[np.max(np.linalg.norm(W[:,i]-prev.root.prior.parent.six(d),axis=-1),axis=1).tolist()
                for i,d in zip((0,-1),hd,strict=True)]
            if np.max(er)>1e-7:raise ValueError('A released interior changed a hard end jet')
            return release.Released(s,u,pp,W,bsp,op['release_modes'],hard,H),dict(seams=er,radial=len(s),angles=len(u))
        doc.update(status='ready',endpoint_fourier_residual=src.endpoint_error,original_parity_residual=src.omitted)
        save();best=None
        score=lambda v:float(np.asarray(op['weights'])@np.log1p(v/np.array(op['peak_offsets'])))
        for pair in op['candidates']:
            try:
                work,lo=layout(pair,op['work'],op['work_detail'],short)
                check,hi=layout(pair,op['selection'],op['selection_detail'],short)
                z=np.zeros(work.n);a=work.inspect(z,R,False,op)[0];b=check.inspect(z,R,False,op)[0]
                values=np.maximum(release.peaks(a),release.peaks(b));val=score(values)
                record=dict(profile=pair,layouts=[lo,hi],physical=[a,b],merit=val if np.isfinite(val) else None)
                if np.isfinite(val) and (best is None or val<best[0]):best=(val,pair,work,check,values)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:record=dict(profile=pair,failed=repr(e))
            doc['seeds'].append(record);save()
        if best is None:doc['status']='no_regular_released_seed';save();return
        val,pair,work,check,budgets=best;z=np.zeros(work.n)
        doc.update(profile=pair,initial_peaks=budgets.tolist(),physical_columns=work.n);save()
        for trust in op['physical_trusts']:
            dy,step=release.direction([('work',work),('guard',check)],z,op,R,trust)
            step.update(center=z.tolist(),direction=None if dy is None else dy.tolist(),trials=[],accepted=0.)
            doc['steps'].append(step);save()
            if dy is None:continue
            chosen=(val,z.copy(),budgets.copy(),0.)
            for amt in op['fractions']:
                y=z+amt*dy
                try:
                    read=[g.inspect(y,R,False,op)[0] for g in (work,check)]
                    peak=np.max([release.peaks(v) for v in read],axis=0)
                    merit=score(peak);safe=bool(np.all(peak<=budgets+np.array(op['peak_offsets'])*op['pareto_step']))
                    step['trials'].append(dict(factor=amt,physical=read,acceptable_family_drift=safe,merit=merit if np.isfinite(merit) else None))
                    if safe and merit<chosen[0]-1e-9:chosen=(merit,y,peak,amt)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:step['trials'].append(dict(factor=amt,failed=repr(e)))
                save()
            val,z,budgets,step['accepted']=chosen
            step['merit']=val;step['selected']=z.tolist()
            prev.root.prior.archive(out/'last-released-controls.npz',control=z,profile=np.array(pair),length=L,height=H);save()
        for i,spec in enumerate(op['held']):
            g,label=layout(pair,spec,op['held_detail'][i],full);stat,_,W=g.inspect(z,R,False,op)
            oldx=old[1];m=np.arange(4)*Q;iold=np.searchsorted(oldx['u'],m)
            ix=np.searchsorted(g.s,oldx['s']);iu=np.searchsorted(g.u,m)
            if not np.array_equal(g.s[ix],oldx['s']) or not np.array_equal(g.u[iu],m):raise ValueError('Missing actual mirror registration')
            delta=W[:,ix][:,:,iu]-oldx['six'][:,:,iold]
            label['six_changes_on_released_old_mirrors']=np.max(np.linalg.norm(delta,axis=-1),axis=(1,2)).tolist()
            audit_now=audit(W,g.s,g.u,radius,op['paid_peaks']) if stat.get('regular') else []
            data=prev.root.prior.archive(out/('new-released-complete-spindle-%d.npz'%i),s=g.s,u=g.u,p=g.p,six=W,control=z,profile=np.array(pair),length=L,height=H)
            doc['held'].append(dict(registered=label,physical=stat,mirror_and_peak=audit_now,archive=data));save()
        doc.update(status='complete_two_independent_world_reads',scope='One explicitly clamped complete Cartesian position is read in the original material coordinates. The interior mirrors are free spatial curves. The retained two rim six-jets are preserved. The inside axes of the preceding interval certificate no longer describe these changed full latitudes; physical form, signed ball and finite-difference Codazzi reads are numerical.');save()
    except Exception as e:
        doc.update(status='failed',error=repr(e),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()
