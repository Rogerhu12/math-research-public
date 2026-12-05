"""Develop four missing physical times and measure nine complete moving bridges on one true initial material tensor."""
import copy,hashlib,json,sys,time,traceback
from pathlib import Path
import numpy as np
import r939_develop_four_new_analytic_shoulder_times_to_the_actual_polar_bridge_and_recover_all_true_native_frame_and_position_derivatives as native
import r939_fit_the_complete_physical_support_to_the_initial_material_metric_after_true_height_donor_interpolation_and_a_polar_ball_bound as fit

morph=fit.morph;saved=morph.saved;model=saved.model;geo=saved.geo;old=saved.old

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());src=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    op=dict(cfg['outer'],**cfg['transport']);o=cfg['moving_donors'];started=time.perf_counter();book={'rows':[]}
    def emit(k,row):
        book['rows'].append(dict(kind=k,**row));raw=json.dumps(book,default=old.compare.old.convert,allow_nan=False)
        (out/'summary.tmp').write_text(raw);(out/'summary.tmp').replace(out/'summary.json')
        print('NINE_TRUE_WORLDS',k,json.dumps(row,default=old.compare.old.convert,allow_nan=False),flush=True)
    anchors=[morph.family_anchor(src,i,cfg,op) for i in range(5)]
    times=[j/8 for j in range(9)];new={}
    for j in (1,3,5,7):new[j]=native.develop(times[j],o['gc'],out,emit)
    G={};level=o['level'];angles=geo.PER*(np.arange(851)+.193)/851;layout=old.compare.old.layout(*o['work'])
    for j,t in enumerate(times):
        try:
            if not j%2:
                a=anchors[j//2];w=copy.copy(a.w)
                # The immutable anchors used by other times retain their original bound support methods.
                w.support=a.w.support
                f=morph.PhysicalFrame(w,(a.prev,a.label),a.den,a.amp,a.hard,cfg,t)
            else:f=morph.interpolate(anchors[j//2],anchors[j//2+1],new[j],t,cfg)
            w=f.w;p=f.p
            try:surf=f.material(anchors[0].den)
            except (ValueError,ArithmeticError) as err:
                if not j%2:raise
                emit("donor_difference",dict(time=t,error=repr(err),replacement="positive same-height Minkowski collar"))
                w.positive_mix=True;surf=f.material(anchors[0].den)
            df=morph.old.compare.old.layout(11,23,.393);sample=surf.eval(*df,True)
            emit('intermediate_bridge',dict(time=t,heights=[p.lo,p.hi],positive_rho=sample['H'][5].min(),
                       cap=[p.raw.right.S,p.raw.right.h,p.raw.right.H,p.raw.right.alpha],
                       registered_slope=sample['mass_det'].min(),cut=.045))
            coeffs=[[a,r,k] for a,r in o['shape_stations'] for k in range(o['physical_modes'])]
            free=fit.Free(f,coeffs);w.support=free.section
            z,u=saved.local.grid(w,op,o['curvature_grid']);repairs=[]
            for it in range(o['peak_steps']):
                surfaces=surf.eval(*layout,True);real=saved.transform(surfaces,p,level);order=np.argsort(-abs(real['K']).max(axis=1))
                add=[];seen=set()
                for ii in order:
                    key0=(round(surfaces['Z'][ii]/.014),round(saved.local.fold(surfaces['phi'][ii])/.042))
                    if key0 not in seen:
                        add.append([float(surfaces['Z'][ii]),float(surfaces['phi'][ii])]);seen.add(key0)
                    if len(add)>=6:break
                localop=dict(op);peaks=[list(v) for v in op['parent_peaks']];peaks[int(round(4*t))]+=add;localop['parent_peaks']=peaks
                sites,d,rr=saved.local.work(w,np.zeros((2,4)),level,localop,o['curvature_grid'],o['peak_count'])
                f.sites=list(f.sites)+list(sites);f.co=np.r_[f.co,d];repairs.append(rr)
                if not np.any(d):break
            emit('actual_bends',dict(time=t,steps=repairs))
            # At the first frame the area root precedes freezing the complete actual reference.
            if j:
                for it in range(o['metric_steps']):
                    q=fit.update(f,surf,free,G['work'],layout,z,u,level,o);emit('physical_metric_step',dict(time=t,iteration=it,**q))
                    if q['selected'][1]==0.:break
            areas=[]
            for n,g in o['area_rules']:
                A=fit.Area(f,level,n,g,True);before=A.value(0.)
                try:correction=A.root(o['area'])
                except (ValueError,ArithmeticError) as err:
                    emit("area_unbracketed",dict(time=t,area=before,message=repr(err)));correction=0.
                f.bump+=correction;areas.append(dict(points=A.count,before=before,increment=correction,total=f.bump,
                             selected=A.value(correction),hard=A.hard));del A
            A=fit.Area(f,level,*o['area_held'],False);heldarea=A.value(0.);del A
            if not j:G['work']=saved.transform(surf.eval(*layout,True),p,level)['I']
            emit('area',dict(time=t,equations=areas,target=o['area'],independent=heldarea))
            np.savez_compressed(out/f'nine-physical-definition-{j}.npz',time=t,level=level,bump=f.bump,sites=f.sites,site_coeff=f.co,
                      spatial_modes=free.cfg,spatial_coeff=free.c,previous=f.prev.c,material=f.free.c,den=f.den.c,amp=f.amp,
                      positive_mix=getattr(w,"positive_mix",False),cut_heights=[p.lo,p.hi],native_cap=[p.raw.right.S,p.raw.right.h,p.raw.right.H,p.raw.right.alpha])
            for l,g in enumerate(o['held']):
                x,a=old.compare.old.layout(*g);raw=surf.eval(x,a,True);Y=saved.transform(raw,p,level)
                if not j:G[l]=Y['I']
                sz,su=saved.local.grid(w,op,o['held_geometry'][l]);H=w.support(sz,su);F=geo.physical(H,sz,su,p,level)
                full=np.max(abs(F['K']),axis=1);ix=full.argmax()
                cloud=old.compare.old.geometry_cloud(f.hard,F)
                endpoint=[]
                for q,sided in ((0.,0),(1.,1)):
                    xx=np.full_like(angles,q);B=saved.transform(surf.eval(xx,angles,True),p,level)
                    if sided:
                        W=p.raw.right.intrinsic(angles*0,angles+t*np.pi/2)
                    else:W=p.raw.left.raw(p.lower_material+0*angles,angles+t*np.pi/2)
                    L=1.18
                    diff=np.array([np.linalg.norm(B['X']-W[0],axis=1).max(),
                        np.linalg.norm(B['T'][:,0]/L-W[1],axis=1).max(),np.linalg.norm(B['T'][:,1]-W[2],axis=1).max(),
                        np.linalg.norm(B['acc'][:,0,0]/L**2-W[3],axis=1).max(),np.linalg.norm(B['acc'][:,0,1]/L-W[4],axis=1).max(),
                        np.linalg.norm(B['acc'][:,1,1]-W[5],axis=1).max()])
                    endpoint.append(diff)
                emit('held',dict(time=t,layout=l,metric=model.measure(G[l],Y['I']),cloud=cloud,
                        peak=full[ix],site=[sz[ix],su[ix]],material_peak=np.max(abs(Y['K'])),rho=H[5].min(),
                        min_horizontal=F['horizontal'].min(),maximum_gauge_loss=np.max(1-Y['mult']),endpoint=endpoint))
                np.savez_compressed(out/f'nine-actual-layout-{l}-{j}.npz',x=x,u=a,actual_z=raw['Z'],actual_phi=raw['phi'],**Y)
        except (ValueError,ArithmeticError,RuntimeError,np.linalg.LinAlgError) as err:
            emit('unrealized_frame',dict(time=t,error=repr(err),trace=traceback.format_exc(limit=5)))
            if not j:raise
    emit('complete',dict(seconds=time.perf_counter()-started,files=[dict(name=v.name,bytes=v.stat().st_size,
           sha256=hashlib.sha256(v.read_bytes()).hexdigest()) for v in sorted(out.glob('*.npz'))]))
if __name__=='__main__':main()
