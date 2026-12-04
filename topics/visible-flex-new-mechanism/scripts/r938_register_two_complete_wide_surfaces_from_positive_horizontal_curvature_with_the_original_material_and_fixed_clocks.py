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
import r938_build_an_entire_wide_support_from_positive_horizontal_curvature_controls_and_the_original_donor_jets as green
import r938_minimize_the_actual_wide_support_bends_inside_positive_horizontal_curvature_controls as shape
import r938_restore_both_original_wide_material_collars_and_read_the_relative_metric_on_a_positive_horizontal_support as label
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
    start=time.perf_counter_ns();doc=dict(status='recovering two paid references',old_cone_programs=0,old_twist_programs=0,candidates=[])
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
        ctx.prec=132;n=read('native','samples');definition=read('native','definition');old=read('twist_return','summary')
        doc['preceding_fixed_references']=[prev.previous_chain(r['cap'],r['L'],r['final'][1]['chain']['points']) for r in old['worlds']];save()
        source=port.whole_native(n);u0=np.arange(o['pilot'])*2*np.pi/o['pilot'];ring=50
        l=n['t'][ring];lW=source(np.full_like(u0,l),u0);z0=float(lW[0,:,2].max()+o['height_overlap'])
        ls=port.Section(source,source.arc[0],source.arc[-1],z0,o['pilot'])
        lo=port.Fourier(ls,o['angles'],o['degree'])
        doc['lower_section']=dict(z=z0,pilot=ls.pilot,identity=lo.identity,audit=lo.audit(u0+.113/o['pilot']),
            bank=archive('true-native-horizontal-wide-support-traces.npz',C=lo.C,height=z0));save()
        raw0=n['jets'][:ring+1,:,::12];native=np.moveaxis(raw0,1,0).reshape(6,-1,3)
        ln,_,_,lk,_=prev.prior.diam.fit.W.geometry(native);belt=native[0,:raw0.shape[2]].copy();belt[:,2]=0
        for j,recipe in enumerate(o['caps']):
            if recipe=='second_prior':
                cap=old['worlds'][1]['cap'];L=old['worlds'][1]['L']
            else:cap=recipe;L=None
            S,H,cut,h,axis,_=cap
            row=dict(cap=cap,reference=L,held=[],fit=[]);doc['candidates'].append(row);save()
            try:
                if L is None:
                    ref=prev.before.ref;M0=cfg['latitudes']['phase_cells'];upperden,scale,_=ref.phase.geom_envelope(n,cap,ring,1/512,1.,M0)
                    row['references']=[]
                    for length in o['reference_lengths']:
                        prof,st,design=ref.design(definition['controls'],l,cap,length)
                        rr=dict(length=length,mean=design['actual_signed_mean']);row['references'].append(rr)
                        if rr['mean']['strict']:continue
                        table=ref.phase.cells(prof,st,5,Q(1,5));ok,gap,_=ref.phase.certificate(table,Q(0),Q(1042,100))
                        rr['full_K']=ok
                        if not ok:continue
                        ok,gap,m=ref.lower_by_phase(table,prof.bounds[1][1][0],M0,upperden,scale,49);rr.update(phase=ok,phase_gap=gap)
                        if ok:
                            L=length;row['reference']=L;row['metric']=archive(f'new-horizontal-wide-reference-{j}.npz',cap=cap,L=L,knots=prof.x,metric=st)
                            break
                    save()
                    if L is None:continue
                capfn=port.cap_source(cap);capW=capfn(np.ones_like(u0),u0)
                z1=float(capW[0,:,2].min()-o['height_overlap'])
                rs=port.Section(capfn,1-S*.32,1+S*.21,z1,o['pilot']);hi=port.Fourier(rs,o['angles'],o['degree'])
                row['upper_section']=dict(z=z1,pilot=rs.pilot,identity=hi.identity,audit=hi.audit(u0+.173/o['pilot']),
                    bank=archive(f'analytic-nonround-wide-support-{j}.npz',C=hi.C,height=z1));save()
                lc=[];rc=[]
                for z in np.linspace(0.,1.,10):
                    lc.append(source((1-z)*np.full_like(u0,l)+z*ls.s[:-1],u0))
                    rc.append(capfn((1-z)*rs.s[:-1]+z*np.ones_like(u0),u0))
                shoulder=np.concatenate(lc,axis=1);polar=np.concatenate(rc,axis=1)
                sn,_,_,sk,_=prev.prior.diam.fit.W.geometry(shoulder);rn,_,_,rk,_=prev.prior.diam.fit.W.geometry(polar)
                tt,uu=np.meshgrid(np.linspace(0,cut,34),u0[::4],indexing='ij')
                capX,capN=prev.prior.old.old.actual_disk(S,H,h,int(axis),tt,uu)
                fixed=(np.vstack((native[0],belt,shoulder[0],polar[0],capX.reshape(-1,3))),
                    np.vstack((ln,ln[:len(belt)],sn,rn,capN.reshape(-1,3))))
                K0=max(float(abs(lk).max()),float(abs(sk).max()),float(abs(rk).max()),float(np.sqrt(1-h*h*np.sin(cut)**2)/(S*h*np.cos(cut))))
                orig=(lW[0],capW[0]);r=o['radius']
                for rep,decay in enumerate(o['decay']):
                    model=support.Model(lo,hi,o['knots'],o['modes'],decay)
                    z=z0+(z1-z0)*(1-np.cos(np.linspace(0,np.pi,o['rows'])))/2;u=np.arange(o['work_angles'])*2*np.pi/o['work_angles']
                    c,log,best=support.fit(model,z,u,orig,L,r,o['steps'],o['rows_per_cut'])
                    trial=dict(decay=decay,steps=log,best=best,controls=archive(f'horizontal-wide-support-{j}-{rep}.npz',controls=c,lower=lo.C,upper=hi.C,
                        z0=z0,z1=z1,knots=o['knots'],modes=o['modes'],decay=decay,cap=cap));row['fit'].append(trial);save()
                    for idx,(nr,na,shift) in enumerate(o['held']):
                        z=z0+(z1-z0)*(1-np.cos(np.linspace(0,np.pi,nr)))/2;u=2*np.pi*(np.arange(na)+shift)/na
                        base,D=model.table(z,u);hh=base+D@c;diag,X,N=support.measures(hh,u,z,r)
                        rec=dict(variant=rep,layout=idx,geometry=diag,id=archive(f'complete-wide-horizontal-support-{j}-{rep}-{idx}.npz',
                            z=z,normal_angles=u,support=hh,cap=cap,controls=c,L=L));row['held'].append(rec)
                        line,ids=support.stack([orig[0],*[X[k] for k in np.rint((nr-1)*np.array([.19,.39,.58,.79])).astype(int)],orig[1]],[])
                        rec.update(finite_separating_chain=line,ids=ids)
                        if diag['rho_min']>1e-7 and diag['h_min']>0:
                            F,physical=raw(hh,u,z)
                            measured=prev.prior.physical(F,z,u,fixed,K0)
                            # The actual position arrays at the original rims have the same point count as the free grid.
                            p0=source(np.full_like(u,l),u)[0];p1=capfn(np.ones_like(u),u)[0]
                            coords=np.concatenate((p0[None],F[0],p1[None]),axis=0)
                            rec.update(actual=measured,fixed_target_chain=port.geom.chains(coords,H/5),
                                six=archive(f'actual-wide-horizontal-world-{j}-{rep}-{idx}.npz',z=z,normal_angles=u,position_angles=physical,field=F))
                        save()
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
                row.update(issue=repr(e),trace=traceback.format_exc());save()
        doc.update(status='complete',scope='The preceding fixed-clock exclusions use exact directed bounds on the archived chains. The horizontal support was fit to one finite reconstructed negative shoulder and analytic receiving caps at actual constant heights. Fourier edge discrepancy, finite matrix feasibility, sampled curvature, all-pairs ball readings, and any eventual true original-material coordinate registration remain separate.');save()
    except BaseException as e:
        doc.update(status='partial',error=repr(e),trace=traceback.format_exc());save();raise
if __name__=='__main__':main()    save()
    try:
        n=read('native','samples');definition=read('native','definition');previous=read('section_return','summary')
        if previous['status']!='complete' or len(previous['candidates'])!=2:raise ValueError('Missing completed preceding support return')
        source=port.whole_native(n);t0=n['t'][50];z0=previous['lower_section']['z']
        ls=port.Section(source,source.arc[0],source.arc[-1],z0,o['pilot']);lo=green.Edge(ls,o['source_angles'],o['kernel_order'])
        check=dict(info=lo.info,audit=lo.audit(ls,o['audit'],.793))
        doc['lower']=dict(z=z0,section=ls.pilot,**check);save()
        raw=n['jets'][:51,:,::13];G=np.moveaxis(raw,1,0).reshape(6,-1,3);ln,_,_,lk,_=prev.prior.diam.fit.W.geometry(G)
        belt=G[0,:raw.shape[2]].copy();belt[:,2]=0.
        uh=ls.u[:-1];orig0=source(np.full_like(uh,t0),uh)[0]
        for j,src in enumerate(previous['candidates']):
            cap=src['cap'];S,H,theta,h,axis,_=cap;L=src['reference'];z1=src['upper_section']['z']
            row=dict(cap=cap,L=L,raw=[],material=[],collar=[]);doc['candidates'].append(row);save()
            try:
                pin=read('latitude_return','field1') if j==0 else read('section_return','metric')
                if list(pin['cap'])!=cap or abs(float(pin.get('length',pin.get('L')))-L)>1e-13:raise ValueError('The paid clock does not match the physical donor')
                st=pin['metric'];kk=pin.get('metric_knots',pin.get('knots'))
                builder=prev.before.ref.build
                prof=builder.Profiles(builder.Edges(definition['controls'],Q(float(t0)),L,S,theta),kk,10.42)
                law=BPoly(np.array([v@st[1] for v in prof.B]).T,prof.x)
                capfn=port.cap_source(cap);rs=port.Section(capfn,1-S*.32,1+S*.21,z1,o['pilot']);hi=green.Edge(rs,o['source_angles'],o['kernel_order'])
                row['upper']=dict(z=z1,section=rs.pilot,info=hi.info,audit=hi.audit(rs,o['audit'],.327))
                orig1=capfn(np.ones_like(uh),uh)[0];model=green.Model(lo,hi,o)
                row['control_net']=model.info;save()
                starts,trace,c,best=shape.fit(model,(orig0,orig1),L,o['radius'],o)
                row.update(initial=starts,steps=trace,best=best,controls=archive(f'positive-horizontal-wide-support-controls-{j}.npz',
                     c=c,F=model.F,D=model.D,knots=model.knots,freerows=model.free,lower=lo.C,upper=hi.C,z0=z0,z1=z1,
                     L=L,cap=cap,metric=st,metric_knots=kk));save()
                tt,uu=np.meshgrid(np.linspace(0,theta,33),uh[::4],indexing='ij')
                xc,nc=prev.prior.old.old.actual_disk(S,H,h,int(axis),tt,uu)
                fixed=(np.vstack((G[0],belt,xc.reshape(-1,3))),np.vstack((ln,ln[:len(belt)],nc.reshape(-1,3))))
                kh=max(float(abs(lk).max()),float(np.sqrt(1-h*h*np.sin(theta)**2)/(S*h*np.cos(theta))))
                for i,(sub,na,off) in enumerate(o['held']):
                    z=model.zgrid(sub,.18 if i else -.17);u=2*np.pi*(np.arange(na)+off)/na
                    hh=model.field(z,u,c);geo,X,N=green.old.measures(hh,u,z,o['radius'])
                    ww,az=first.raw(hh,u,z);datum=dict(geometry=geo,physical=prev.prior.physical(ww,z,u,fixed,kh),
                        archive=archive(f'bare-positive-wide-support-{j}-{i}.npz',support=hh,z=z,u=u,positions=X))
                    row['raw'].append(datum);save()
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
        doc.update(status='complete',scope='Positive horizontal curvature controls define the finite bare support. The physical open collars use separate smooth Cartesian blends with the original material donor. Spectral donor error, two independent registered metrics, genuine narrow-band curvature, and finite reach witnesses have separate readings.');save()
    except BaseException as e:
        doc.update(status='partial',error=repr(e),trace=traceback.format_exc());save();raise
if __name__=='__main__':main()
