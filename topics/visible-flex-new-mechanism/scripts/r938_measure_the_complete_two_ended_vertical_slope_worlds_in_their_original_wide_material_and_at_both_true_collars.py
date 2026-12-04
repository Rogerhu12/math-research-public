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

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());o=cfg['green'];out=args.out;out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='recovering two paid references',old_cone_programs=0,old_twist_programs=0,old_positive_steps=0,candidates=[])
    def read(slot,k):
        pin=cfg[slot][k];f=args.input/slot/pin['name'];v=f.read_bytes()
        if len(v)!=pin['bytes'] or hashlib.sha256(v).hexdigest()!=pin['sha256']:raise ValueError('Source identity changed')
        if f.suffix=='.json':return json.loads(v)
        with np.load(f,allow_pickle=False) as c:return {x:c[x] for x in c.files}
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;(out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def archive(name,**fields):
        f=out/name;np.savez_compressed(f,**fields);v=f.read_bytes()
        return dict(name=name,bytes=len(v),sha256=hashlib.sha256(v).hexdigest())
    save()
    try:
        ctx.prec=142;n=read('native','samples');definition=read('native','definition');old=read('positive_return','summary');proof=read('control_return','summary')
        if old['status']!='complete' or proof['status']!='complete':raise ValueError('The two original support controls were not fully verified')
        source=port.whole_native(n);t0=n['t'][50];v=proof['candidates'][0]
        doc['first_fixed_world']=prev.previous_chain(v['cap'],v['L'],v['material'][1]['fixed_gap_chain']['points']);save()
        for j,prior in enumerate(old['candidates']):
            p=read('positive_return','field'+str(j));base=enclosure.restore(p);pc=p['c']
            cap=prior['cap'];L=prior['L'];z0=float(p['z0']);z1=float(p['z1']);S,H,theta,h,axis,_=cap
            if cap!=p['cap'].tolist() or abs(L-float(p['L']))>1e-13:raise ValueError('The original metric or positive world has changed')
            oldfloor=Q(proof['candidates'][j]['control_proof']['minimum_lower'])
            row=dict(cap=cap,L=L,proposals=[],material=[],collar=[],bare=[]);doc['candidates'].append(row);save()
            try:
                ls=port.Section(source,source.arc[0],source.arc[-1],z0,o['pilot'])
                capfn=port.cap_source(cap);rs=port.Section(capfn,1-S*.32,1+S*.21,z1,o['pilot'])
                builder=prev.before.ref.build;st=p['metric']
                prof=builder.Profiles(builder.Edges(definition['controls'],Q(float(t0)),L,S,theta),p['metric_knots'],10.42)
                law=BPoly(np.array([v@st[1] for v in prof.B]).T,prof.x)
                raw=n['jets'][:51,:,::13];G=np.moveaxis(raw,1,0).reshape(6,-1,3);ln,_,_,lk,_=prev.prior.diam.fit.W.geometry(G)
                belt=G[0,:raw.shape[2]].copy();belt[:,2]=0.;uh=ls.u[:-1]
                tt,uu=np.meshgrid(np.linspace(0,theta,33),uh[::4],indexing='ij');xc,nc=prev.prior.old.old.actual_disk(S,H,h,int(axis),tt,uu)
                fixed=(np.vstack((G[0],belt,xc.reshape(-1,3))),np.vstack((ln,ln[:len(belt)],nc.reshape(-1,3))))
                kh=max(float(abs(lk).max()),float(np.sqrt(1-h*h*np.sin(theta)**2)/(S*h*np.cos(theta))))
                hard=(source(np.full_like(uh,t0),uh)[0],capfn(np.ones_like(uh),uh)[0]);pool=[]
                for ix,recipe in enumerate(cfg['slopes']['recipes']):
                    hrec=dict(i=ix,recipe=recipe);row['proposals'].append(hrec)
                    try:
                        nextshape=slopes.Primitive(p,recipe,cfg['slopes']['source_angles'],cfg['slopes']['degree'],cfg['slopes']['radial'])
                        best,log,diag=fit.select(base,pc,nextshape,hard,L,o['radius'])
                        hrec.update(closure=nextshape.info,trials=log,base_and_new=diag)
                        pool.append((best[0],ix,best[1],nextshape))
                    except (ValueError,ArithmeticError) as e:hrec['issue']=str(e)
                    save()
                if not pool:continue
                _,winner,reco,P=min(pool,key=lambda u:u[0])
                certified=bound.primitive(P,cfg['slopes']['certificate_grid']);floor=Q(certified['lower'])
                mix=Q(float(reco));wanted=Q(1,80)
                if floor<oldfloor:mix=min(mix,(oldfloor-wanted)/(oldfloor-floor))
                mix=Q(np.nextafter(float(mix),0)) if mix!=1 else mix
                if mix<=0:raise ArithmeticError('The exact horizontal interpolation has no strictly positive component')
                row.update(choice=winner,proposed_factor=reco,factor=float(mix),primitive_certificate=certified,
                    complete_positive_radius_floor=str((1-mix)*oldfloor+mix*floor),
                    canonical=archive(f'closed-wide-normalized-slope-world-{j}.npz',z=P.z,acc=P.acc,pos=P.pos,velocity=P.vel,modes=P.m,
                        factor=float(mix),cap=cap,L=L,metric=st,metric_knots=prof.x))
                model=fit.Mixed(base,pc,P,float(mix));c=None;save()
                for ir,(_,nu,off) in enumerate(o['held']):
                    levels=np.unique(np.r_[P.z,base.zgrid(3+ir,.15*ir), (P.z[:-1]+P.z[1:])/2])
                    u=2*np.pi*(np.arange(nu)+off)/nu;hh=model.field(levels,u,c);mm,X=fit.ray_motion(hh,levels,u,o['radius'])
                    if mm['rho_min']<=0:raise ArithmeticError('A sampled section is inconsistent with the directed lower bound')
                    field0,az=first.raw(hh,u,levels)
                    row['bare'].append(dict(geometry=mm,actual=prev.prior.physical(field0,levels,u,fixed,kh),
                        file=archive(f'actual-closed-wide-slope-support-{j}-{ir}.npz',z=levels,u=u,h=hh)));save()
                mat=label.Material(model,c,ls,rs,source,capfn,t0,L,o['material_angles'],o['collar_width'])
                for i,(ny,na,off) in enumerate(o['material']):
                    y=(1-np.cos(np.linspace(0,np.pi,ny)))/2;u=2*np.pi*(np.arange(na)+off)/na
                    W,info=field(mat,L*y[:,None],u[None,:]);E,F,G1,k,tr,orientation=prev.rings.geom.measurements(W)
                    eds=[]
                    for ii,wd in ((0,source(np.full_like(u,t0),u)),(-1,capfn(np.ones_like(u),u))):
                        eds.append(abs(W[:,ii]-wd).max(axis=(1,2)).tolist())
                    rec=dict(actual=prev.prior.physical(W,y,u,fixed,kh),chart=info,minimum_transverse=float(tr.min()),
                        relative=float(prev.rings.geom.spectral(E,F,G1,law(y)).max()),phase=prev.s.phase_threshold(W,y,u,law(y),L),
                        fixed_gap_chain=prev.rings.geom.chains(W[0],H/5),seam=eds,archive=archive(f'positive-wide-original-material-{j}-{i}.npz',field=W,y=y,u=u))
                    row['material'].append(rec);save()
                for i,zcut in enumerate((z0,z1)):
                    u=2*np.pi*(np.arange(o['thin_angles'])+.389)/o['thin_angles']
                    zs=zcut+(1-2*i)*o['collar_width']*np.r_[0,.075,.15,.185,.211,.27,.34,.42,.5,.6,.71,.789,.86,.92,.976,1.,1.09]
                    ul,ur=(p(u)[0] for p in mat.edge)
                    ss=label.clock((z0,z1),zs[:,None],ul,ur)[0]
                    W,info=field(mat,ss,u[None,:]);N,_,_,K,_=prev.prior.diam.fit.W.geometry(W.reshape(6,-1,3))
                    row['collar'].append(dict(physical_height=zcut,minimum_transverse=info,curvature=float(abs(K).max()),
                        archive=archive(f'positive-wide-open-donor-blend-{j}-{i}.npz',s=ss,z=zs,u=u,field=W)));save()
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
                row.update(issue=repr(e),trace=traceback.format_exc());save()
        doc.update(status='complete',scope='The canonical finite Fourier field is the double primitive of its continuous angular acceleration. Both angular terminal moments, a directed radius-of-curvature lower bound for every mixed support, the actual two moving normal balls, original fixed reference metric, material phase options and two narrowly sampled true grafts have separate readings.');save()
    except BaseException as e:
        doc.update(status='partial',error=repr(e),trace=traceback.format_exc());save();raise
if __name__=='__main__':main()
