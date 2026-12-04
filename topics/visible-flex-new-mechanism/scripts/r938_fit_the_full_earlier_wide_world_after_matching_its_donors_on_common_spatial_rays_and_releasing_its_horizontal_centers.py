"""Apply a common-height donor correction and an invertible horizontal affine deformation to each archived earlier wide world."""
import argparse
import hashlib
import json
import time
import traceback
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from scipy.interpolate import BPoly
from flint import ctx
import r938_join_two_translated_caps_to_an_earlier_wide_shoulder_and_change_the_centers_and_curvatures_of_the_entire_annulus as previous
import r938_restore_the_earlier_wide_donor_collars_on_true_common_height_and_azimuth_rays as repair
import r938_change_the_whole_earlier_wide_world_by_height_dependent_affine_sections_and_a_positive_height_clock as deform
port=previous.port
prev=previous.prev
diam=deform.diam

def peak(W):return float(abs(diam.fit.W.geometry(W.reshape(6,-1,3))[3]).max())

def transform(W,model,c):
    s=W.shape;F=W.reshape(6,-1,3);result=[]
    for ids in np.array_split(np.arange(F.shape[1]),max(1,(F.shape[1]+299)//300)):
        result.append(F[:,ids]+np.tensordot(c,model.columns(F[:,ids]),axes=1))
    return np.concatenate(result,axis=1).reshape(s)

def actual(W,fixed,hard_peak):
    F=W.reshape(6,-1,3);B=diam.Budget(F,None,fixed,0)
    h=F[:,:,0]+1j*F[:,:,1];minimum=float(abs(h[0]).min());bearing=None
    if minimum>1e-8:
        a=(h[1:3]/h[0]).imag;bearing=float((F[1,:,2]*a[1]-F[2,:,2]*a[0]).min())
    return dict(**B.identity(),balls=B.balls(B.r)[0],maximum_absolute_curvature=float(abs(B.k).max()),
                minimum_radius_about_original_axis=minimum,minimum_bearing_J=bearing,tube_curvature_product=B.r*max(hard_peak,float(abs(B.k).max())))

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());o=cfg['affine'];out=args.out;out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    doc=dict(status='reconstructing earlier wide positions',old_programs=0,old_trial_amplitudes=0,bodies=[])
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
        ctx.prec=145;n=read('native','samples');definition=read('native','definition');old=read('world_return','summary')
        if old['status']!='complete' or len(old['new_bodies'])!=2:raise ValueError('The earlier complete fields are missing')
        ring=cfg['shifted']['ring'];native=port.whole_native(n,*cfg['shifted']['native_interval']);t0=n['t'][ring]
        mesh=n['jets'][:ring+1,:,::13];shoulder=np.moveaxis(mesh,1,0).reshape(6,-1,3);ln,_,_,lk,_=diam.fit.W.geometry(shoulder)
        belt=shoulder[0,:mesh.shape[2]].copy();belt[:,2]=0.
        for i,orig in enumerate(old['new_bodies']):
            pre=str(i)+'_';row=dict(collar_candidates=[],material=[],thin=[]);doc['bodies'].append(row);save()
            try:
                p=read('world_return',pre+'selected');cap=p['cap'].tolist();S,H,theta,h,axis,_=cap;shift=p['shift'];L=float(p['L'])
                if cap!=orig['cap'] or L!=orig['L'] or shift.tolist()!=orig['shift']:raise ValueError('The physical reference registration changed')
                grids=[read('world_return',pre+'full'+str(j)) for j in (0,1)]
                thin=[read('world_return',pre+'thin'+str(j)) for j in (0,1)];oldwidth=cfg['center_field']['width']
                model=repair.unpack(p);rawcap=port.cap_source(cap)
                def upper(s,u):
                    W=rawcap(s,u);W[0]+=shift;return W
                sources=((native,t0,(native.arc[0],native.arc[-1])),(upper,1-L,(1-S*.73,1+S*.21)))
                row.update(cap=cap,shift=shift.tolist(),L=L,conditional_fixed_parent=prev.previous_chain(cap,L,orig['material'][1]['fixed_chain']['points']))
                z0=model.lo.z;z1=model.hi.z;wells=(z0-o['exterior'],z1+o['exterior'])
                body=deform.Deformation(*wells,o['knots'])
                checks=[]
                for wd in o['widths']:
                    pending=[]
                    for d in thin:
                        W=d['W'][:,:,::4];s=d['s'][:,::4];u=d['u'][None,::4]
                        A=repair.repair(W,model,sources,s,u,wd,oldwidth);pending.append(peak(A))
                    checks.append((max(pending),wd));row['collar_candidates'].append(dict(width=wd,peaks=pending));save()
                width=min(checks)[1];row['width']=width
                core=[];parts=[]
                for d in grids:
                    core.append(repair.repair(d['W'],model,sources,L*d['y'][:,None],d['u'][None,:],width,oldwidth))
                for d in thin:
                    parts.append(repair.repair(d['W'],model,sources,d['s'],d['u'][None,:],width,oldwidth))
                # A fresh physical-height lattice includes the interior and both sides of the selected repair width.
                rg=lambda a,b,z:type('Range',(),dict(lo=float(a),hi=float(b),z=float(z)))()
                lm=previous.label.Material(model,None,rg(native.arc[0],native.arc[-1],z0),rg(sources[1][2][0],sources[1][2][1],z1),native,upper,t0,L,cfg['center_field']['material_angles'],oldwidth)
                dense=[]
                for side,zc in enumerate((z0,z1)):
                    uu=2*np.pi*(np.arange(o['probe_angles'])+.529)/o['probe_angles'];zz=zc+(1-2*side)*width*np.asarray(o['probe_abscissae'])
                    cl,cr=(v(uu)[0] for v in lm.edge);ss=previous.label.clock((z0,z1),zz[:,None],cl,cr)[0]
                    A,_=previous.field(lm,ss,uu[None,:]);D=repair.repair(A,model,sources,ss,uu[None,:],width,oldwidth)
                    dense.append((D,ss,uu));row['thin'].append(dict(before=peak(A),physical_repair=peak(D)));save()
                prep=previous.ref.build.Profiles(previous.ref.build.Edges(definition['controls'],Q(float(t0)),L,S,theta),p['metric_knots'],10.42)
                law=BPoly(np.array([v@p['metric'][1] for v in prep.B]).T,prep.x)
                tt,uu=np.meshgrid(np.linspace(0,theta,33),np.arange(111)*2*np.pi/111,indexing='ij');xc,nc=prev.prior.old.old.actual_disk(S,H,h,int(axis),tt,uu)
                fixed=(np.vstack((shoulder[0],belt,xc.reshape(-1,3)+shift)),np.vstack((ln,ln[:len(belt)],nc.reshape(-1,3))))
                if ((fixed[0][:len(shoulder[0])+len(belt),2]>wells[0]+1e-12).any() or
                    (fixed[0][len(shoulder[0])+len(belt):,2]<wells[1]-1e-12).any()):raise ArithmeticError('The deformation touches an original fixed hard piece')
                kh=max(float(abs(lk).max()),float(np.sqrt(1-h*h*np.sin(theta)**2)/(S*h*np.cos(theta))))
                small=(fixed[0][::o['hard_stride']],fixed[1][::o['hard_stride']])
                work=deform.Problem(core[0][:,:,::2],[a[:,:,::7] for a in parts],grids[0]['y'],grids[0]['u'][::2],law,L,H,body,small,o)
                c,log=deform.solve(work,o);guard=body.check(c);row.update(guard=guard,steps=log,columns=body.n,hard_peak=kh,
                    parameters=archive(f'wide-affine-physical-parameters-{i}.npz',c=c,knots=body.knots,z_lim=wells,width=width,cap=cap,shift=shift,L=L));save()
                if guard['horizontal_lower']<=0 or guard['vertical_speed_lower']<=0:raise ArithmeticError('The stored affine map failed its global cell guard')
                for j,A in enumerate(core):
                    y=grids[j]['y'];u=grids[j]['u'];T=transform(A,body,c);E,F,G,k,tr,ori=prev.rings.geom.measurements(T)
                    seam=[]
                    for k,hW in ((0,native(np.full_like(u,t0),u)),(-1,upper(np.ones_like(u),u))):seam.append(abs(T[:,k]-hW).max(axis=(1,2)).tolist())
                    row['material'].append(dict(actual=actual(T,fixed,kh),relative=float(prev.rings.geom.spectral(E,F,G,law(y)).max()),
                        chain=prev.rings.geom.chains(T[0],H/5),seam=seam,minimum_transverse=float(tr.min()),
                        phase=prev.s.phase_threshold(T,y,u,law(y),L),file=archive(f'affine-wide-full-material-{i}-{j}.npz',W=T,y=y,u=u)));save()
                for j,(A,ss,u) in enumerate(dense):
                    T=transform(A,body,c);row['thin'][j].update(final=peak(T),file=archive(f'affine-wide-common-ray-collar-{i}-{j}.npz',W=T,s=ss,u=u));save()
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:row.update(issue=repr(e),trace=traceback.format_exc());save()
        doc.update(status='complete',scope='Both originals have separate conditional path bounds. Every new body uses one common physical height and bearing for the donor graft, followed by one height-dependent ambient affine deformation of its whole horizontal sections. The relative metric remains the admitted clock of the corresponding earlier translated cap.');save()
    except BaseException as e:doc.update(status='partial',issue=repr(e),trace=traceback.format_exc());save();raise
if __name__=='__main__':main()
