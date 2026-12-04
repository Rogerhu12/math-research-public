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
