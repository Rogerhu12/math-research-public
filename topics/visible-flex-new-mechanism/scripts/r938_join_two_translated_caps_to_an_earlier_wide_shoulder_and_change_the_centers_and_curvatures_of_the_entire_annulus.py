"""Recover both paid reference metrics, construct positive support sections and measure the joined world in its original marks."""
import argparse
import hashlib
import json
import time
import traceback
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly
from flint import ctx
import r938_build_an_entire_wide_support_from_positive_horizontal_curvature_controls_and_the_original_donor_jets as green
import r938_build_two_ended_horizontal_slope_primitives_and_pay_both_full_angular_support_moments as slopes
import r938_mix_a_closed_vertical_slope_primitive_with_the_positive_wide_world_and_measure_the_actual_gradient_path_curvature as fit
import r938_enclose_the_canonical_twice_integrated_wide_support_by_all_its_exact_cubic_bernstein_controls as bound
import r938_read_the_positive_wide_material_register_by_a_fixed_bracket_in_each_true_horizontal_section as label
import r938_enclose_every_horizontal_curvature_of_the_two_stored_wide_support_control_nets as enclosure
import r938_join_two_real_horizontal_wide_donor_sections_by_one_nonconvex_support_and_compare_every_measured_spatial_bend as first
port=first.port
prev=first.prev

def field(material,s,u):
    S,U=np.broadcast_arrays(s,u);w=[];rec=[]
    for idx in np.array_split(np.arange(S.size),max(1,(S.size+239)//240)):
        F,read=material.geometry(S.ravel()[idx],U.ravel()[idx]);w.append(F)
        if read:rec.append(read)
    summary={}
    for k in rec[0] if rec else []:
        vals=[z[k] for z in rec];summary[k]=min(vals) if k.startswith('minimum') else sum(vals) if k=='middle_points' else max(vals)
    return np.concatenate(w,axis=1).reshape(6,*S.shape,3),summary

import r938_reconstruct_the_earlier_wide_shoulder_and_shifted_cap_sections_with_a_directed_positive_sharp_angular_spectrum as edges
import r938_translate_each_complete_wide_horizontal_section_and_vary_its_curvature_against_actual_two_sided_rolling_balls as centered
import r938_preserve_the_earlier_translated_wide_sections_with_a_common_positive_clamped_cubic_support as scaffold
ref=prev.before.ref

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());o=cfg['shifted'];f=cfg['center_field'];out=args.out;out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='restoring the earlier true lower support and the first admitted metric',new_bodies=[],repeated_phase_tables=0,old_shape_steps=0)
    def read(slot,k):
        pin=cfg[slot][k];p=args.input/slot/pin['name'];v=p.read_bytes()
        if len(v)!=pin['bytes'] or hashlib.sha256(v).hexdigest()!=pin['sha256']:raise ValueError('Source identity changed')
        if p.suffix=='.json':return json.loads(v)
        with np.load(p,allow_pickle=False) as c:return {x:c[x] for x in c.files}
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;(out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def archive(name,**fields):
        file=out/name;np.savez_compressed(file,**fields);v=file.read_bytes()
        return dict(name=name,bytes=len(v),sha256=hashlib.sha256(v).hexdigest())
    def port_range(lo,hi,z):return type('Range',(),dict(lo=float(lo),hi=float(hi),z=float(z)))()
    save()
    try:
        ctx.prec=149;n=read('native','samples');definition=read('native','definition');pre=read('earlier_return','summary')
        left=read('earlier_return','lower');ring=o['ring'];t0=n['t'][ring];z0=float(left['z0']);source=port.whole_native(n,*o['native_interval'])
        if pre['status']!='complete' or pre['ring']!=ring or t0!=float(left['t0']):raise ValueError('The original shoulder was not restored')
        ls=port_range(source.arc[0],source.arc[-1],z0);u=2*np.pi*(np.arange(o['pilot'])+.113)/o['pilot']
        mesh=n['jets'][:ring+1,:,::13];shoulder=np.moveaxis(mesh,1,0).reshape(6,-1,3)
        ln,_,_,lk,_=prev.prior.diam.fit.W.geometry(shoulder);belt=shoulder[0,:mesh.shape[2]].copy();belt[:,2]=0.
        for j in (1,0):
            cap,shift=o['pairs'][j];S,H,theta,h,axis,_=cap;shift=np.r_[shift,0.]
            row=dict(cap=cap,shift=shift.tolist(),recipes=[],bare=[],material=[],collar=[]);doc['new_bodies'].append(row);save()
            try:
                center_cap=port.cap_source(cap)
                def moving_cap(s,u):
                    X=center_cap(s,u);X[0]+=shift;return X
                if j==1:
                    right=read('earlier_return','upper');metric=read('earlier_return','clock')
                    if list(metric['cap'])!=cap or not np.array_equal(metric['shift'],shift[:2]):raise ValueError('The translated hard clock changed')
                    L=float(metric['length']);st=metric['metric'];knots=metric['knots'];z1=float(right['z1'])
                    rs=port_range(1-S*.32,1+S*.21,z1)
                else:
                    # This cap previously failed before any contracted spectrum or angle envelope was computed.
                    z1=float(center_cap(np.ones_like(u),u)[0,:,2].min()-o['collar'])
                    rs=port.Section(center_cap,1-S*(min(1.50,theta+.70)-theta),1+S*.21,z1,o['pilot'])
                    edge=edges.Edge(rs,o['source_angles'],o['degree'],o['audit'],.683)
                    right=dict(upper=edge.C);row.update(recovered_edge=edge.info,phase_trials=[]);save()
                    M=o['phase_cells'][0];raw,den,env=ref.phase.geom_envelope(n,cap,ring,1/512,1.,M)
                    a=ref.phase.a;pad=int(np.ceil(float((den*(a(Q(float(shift[0])))**2+a(Q(float(shift[1])))**2).sqrt()).upper())))+1
                    raw=[int(v)+pad for v in raw];row.update(envelope=archive('complete-new-first-cap-phase.npz',raw=raw,den=den,cap=cap,shift=shift))
                    for L in o['lengths']:
                        test=dict(L=L);row['phase_trials'].append(test)
                        try:
                            prof,st,des=ref.design(definition['controls'],t0,cap,L);test['mean_excludes']=des['actual_signed_mean']['strict']
                            if test['mean_excludes']:continue
                            tab=ref.phase.cells(prof,st,5,Q(1,5));ok,margin,_=ref.phase.certificate(tab,Q(0),Q(1042,100))
                            test.update(gauss=ok,curvature_margin=margin)
                            if not ok:continue
                            ok,gap,site=ref.lower_by_phase(tab,prof.bounds[1][1][0],M,raw,den,49);test.update(phase=ok,gap=gap,offset=site)
                            if ok:knots=prof.x;row['mean']=des['actual_signed_mean'];break
                        except (ValueError,ArithmeticError) as e:test['issue']=repr(e)
                        finally:save()
                    else:raise ArithmeticError('No new physical metric was admitted to this first cap')
                row['L']=L
                prof=ref.build.Profiles(ref.build.Edges(definition['controls'],Q(float(t0)),L,S,theta),knots,10.42)
                law=BPoly(np.array([v@st[1] for v in prof.B]).T,prof.x)
                uh=2*np.pi*np.arange(f['hard_rim_angles'])/f['hard_rim_angles']
                angles=2*np.pi*np.arange(f['hard_cap_angles'])/f['hard_cap_angles'];tt,uu=np.meshgrid(np.linspace(0,theta,31),angles,indexing='ij')
                xc,nc=prev.prior.old.old.actual_disk(S,H,h,int(axis),tt,uu)
                fixed=(np.vstack((shoulder[0],belt,xc.reshape(-1,3)+shift)),np.vstack((ln,ln[:len(belt)],nc.reshape(-1,3))))
                kh=max(float(abs(lk).max()),float(np.sqrt(1-h*h*np.sin(theta)**2)/(S*h*np.cos(theta))))
                hard=(source(np.full_like(uh,t0),uh)[0],moving_cap(np.ones_like(uh),uh)[0])
                packed=dict(z0=z0,z1=z1,lower=left['lower'],upper=right['upper']);pool=[]
                for ir,recipe in enumerate(f['recipes']):
                    test=dict(recipe=recipe,readings=[]);row['recipes'].append(test)
                    try:
                        P=slopes.Primitive(packed,recipe,f['source_angles'],f['degree'],f['radial'])
                        S0=scaffold.compatible(P,[v[:,:f['degree']+1] for v in (packed['lower'],packed['upper'])]);test['angular_roots']=P.info
                        for mix in (1.,.76,.40,.08,0.):
                            Y=scaffold.mixed(P,S0,mix)
                            model=centered.Translated(Y,shift[:2],f['knots'],f['directions'])
                            z=np.unique(np.r_[Y.z,(Y.z[:-1]+Y.z[1:])/2]);uu=2*np.pi*(np.arange(111)+.431)/111
                            reading,X,N=centered.spatial.measures(model.field(z,uu),uu,z,H/5)
                            test['readings'].append(dict(fraction=mix,reading=reading))
                            if reading['rho_min']<np.linalg.norm(shift)+.028 or reading['h_min']<=.08 or reading['k'] is None:continue
                            site=np.round(np.linspace(0,len(z)-1,11)).astype(int)
                            length,_=centered.chain([hard[0],*[X[i] for i in site],hard[1]],H/5)
                            score=np.log1p(H/5*reading['k'])+2.6*(max(0.,L-length) if length is not None else 0)+4*max(0.,reading['radius']-H)
                            pool.append((score,ir,mix,Y))
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:test['issue']=repr(e)
                    save()
                if not pool:raise ArithmeticError('All new slope fields missed the horizontal support or closure screening')
                for _,ir,mix,P in sorted(pool,key=lambda t:t[0]):
                    proof=bound.primitive(P,f['certificate_grid']);floor=Q(proof['lower'])
                    row.setdefault('certificates',[]).append(dict(recipe=ir,mix=mix,certificate=proof));save()
                    if float(floor)>np.linalg.norm(shift)+.012:break
                else:raise ArithmeticError('No candidate supplied the all-domain positive support margin')
                model=centered.Translated(P,shift[:2],f['knots'],f['directions'])
                small=(fixed[0][::f['hard_stride']],fixed[1][::f['hard_stride']])
                c,log=centered.optimize(model,hard,small,L,H,float(floor),f);model.freeze(c)
                row.update(recipe=ir,mix=mix,fit=log,selected=archive(f'translated-all-height-support-{j}.npz',z0=z0,z1=z1,
                    lower=packed['lower'],upper=packed['upper'],z=P.z,acc=P.acc,vel=P.vel,pos=P.pos,m=P.m,shift=shift,cap=cap,L=L,
                    knobs=model.opt,spline_knots=model.t,angular_modes=model.F,addition=model.ref,metric=st,metric_knots=knots));save()
                extra=enclosure.verify(np.vstack((model.ref,model.ref[:1]*0)),f['certificate_grid']);real_floor=floor+Q(extra['minimum_lower'])
                # Centerless support is centrally symmetric; its support dominates its minimum curvature radius.
                # The net of free first-harmonic translations is enclosed by the largest control norm.
                trbound=float(np.linalg.norm(shift))+float(np.linalg.norm(model.ref[:,1].view(float).reshape(-1,2),axis=1).max()) if model.ref[:,1].flags.c_contiguous else float(np.linalg.norm(shift))+float(abs(model.ref[:,1]).max())
                row.update(full_section_radius=str(real_floor),section_radius_adjustment=extra,h_floor_numeric=float(real_floor)-trbound)
                if not real_floor>0 or float(real_floor)-trbound<=1e-6:raise ArithmeticError('The selected stored physical support loses its full positive margin')
                for ii,(na,off) in enumerate(f['held']):
                    levels=np.unique(np.r_[P.z,(P.z[:-1]+P.z[1:])/2,model.lo.z+model.span*np.linspace(0,1,49+ii*18)])
                    uu=2*np.pi*(np.arange(na)+off)/na;hh=model.field(levels,uu);rr,X=fit.ray_motion(hh,levels,uu,H/5)
                    F,az=first.raw(hh,uu,levels);idx=np.round(np.linspace(0,len(levels)-1,15)).astype(int)
                    length,path=centered.chain([hard[0],*[X[i] for i in idx],hard[1]],H/5)
                    row['bare'].append(dict(geometry=rr,physical=prev.prior.physical(F,levels,uu,fixed,kh),finite_BLW=length,
                        file=archive(f'translated-wide-support-field-{j}-{ii}.npz',z=levels,phi=uu,h=hh)));save()
                mat=label.Material(model,None,ls,rs,source,moving_cap,t0,L,f['material_angles'],f['width'])
                for ii,(ny,na,off) in enumerate(f['material']):
                    y=(1-np.cos(np.linspace(0,np.pi,ny)))/2;uu=2*np.pi*(np.arange(na)+off)/na
                    W,info=field(mat,L*y[:,None],uu[None]);E,F,G,k,tr,ori=prev.rings.geom.measurements(W)
                    end=[]
                    for i,hardW in ((0,source(np.full_like(uu,t0),uu)),(-1,moving_cap(np.ones_like(uu),uu))):end.append(abs(W[:,i]-hardW).max(axis=(1,2)).tolist())
                    row['material'].append(dict(actual=prev.prior.physical(W,y,uu,fixed,kh),chart=info,minimum_transverse=float(tr.min()),
                        relative=float(prev.rings.geom.spectral(E,F,G,law(y)).max()),phase=prev.s.phase_threshold(W,y,uu,law(y),L),
                        fixed_chain=prev.rings.geom.chains(W[0],H/5),seam=end,file=archive(f'translated-wide-original-material-{j}-{ii}.npz',W=W,y=y,u=uu)));save()
                for ii,zc in enumerate((z0,z1)):
                    uu=2*np.pi*(np.arange(f['thin_angles'])+.393)/f['thin_angles'];z=zc+(1-2*ii)*f['width']*np.r_[0,.043,.098,.16,.211,.28,.35,.43,.50,.59,.68,.77,.789,.85,.922,.973,1.,1.07]
                    cl,cr=(p(uu)[0] for p in mat.edge);ss=label.clock((z0,z1),z[:,None],cl,cr)[0];W,info=field(mat,ss,uu[None,:])
                    norm,_,_,ks,_=prev.prior.diam.fit.W.geometry(W.reshape(6,-1,3));row['collar'].append(dict(side=ii,peak=float(abs(ks).max()),chart=info,
                        file=archive(f'two-open-physical-translated-collars-{j}-{ii}.npz',W=W,z=z,s=ss,u=uu)));save()
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:row.update(issue=repr(e),trace=traceback.format_exc());save()
        doc.update(status='complete',scope='Fixed original cut planes and cap translations. The new first Fourier mode changes the actual center of each horizontal loop. Independent curvature-radius controls, witnessed diameter, both ordered balls, support-gap paths, metric on original material marks and two narrow open collars are independently measured.');save()
    except BaseException as e:doc.update(status='partial',issue=repr(e),trace=traceback.format_exc());save();raise
if __name__=='__main__':main()
