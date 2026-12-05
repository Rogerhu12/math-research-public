"""Preserve the actual initial body and repair physical sections and labels at the later times."""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
import r939_measure_the_full_moving_wide_family_between_new_shoulder_and_spherical_cuts_and_register_every_positive_outer_parallel_in_orbit_coordinates as source
import r939_control_the_whole_area_and_both_ball_contacts_of_the_recut_wide_family_by_positive_section_mixtures_and_actual_registered_metric_derivatives as repair
from r939_recover_the_three_saved_physical_center_fits_and_exchange_their_actual_off_grid_focal_witnesses_for_a_positive_world_height_clock import local_search,mesh,physical
recut=source.recut;op=source.op;old=source.old;joint=source.joint;before=source.before;PER=source.PER

def hardcloud(S,n,wide):
    X,N=joint.hardcloud(S,n,wide,S.r)
    _,native=before.paid.audit.lower_rows(n,wide.ta,47)
    pos=len(native)-1
    N=np.vstack((N[:pos],native[-1:],N[pos:]))
    if X.shape!=N.shape:raise ValueError('Each registered hard point requires its true normal')
    return X,N

def table(shape,n,m,phase,old=None):
    x=np.unique(np.r_[0.,1.,.0002,.001,.006,.016,.963,.982,.994,.998,(np.arange(n)+phase)/n])
    u=np.unique(np.r_[PER*(np.arange(m)+phase)/m,np.arange(4)*np.pi/2])
    z,v=np.meshgrid(shape.zl+shape.L*x,u,indexing='ij');z=z.ravel();v=v.ravel()
    if old is not None:z=np.r_[z,old['z']];v=np.r_[v,old['u']]
    return shape.table(z,v)

def main():
    cli=argparse.ArgumentParser()
    for k in ('config','input','out'):cli.add_argument('--'+k,type=Path,required=True)
    a=cli.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(exist_ok=True)
    arc=before.Archive(a.input/'recut_return');fund=arc.summary['families'][0];basis=fund['frames'];s=fund['settings'];r=s['r']
    start=time.perf_counter_ns();doc=dict(status='begin',frames=[],initial=basis[0]['material'][1]['file'])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start;(out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def save(name,**v):
        f=out/name;np.savez_compressed(f,**v);b=f.read_bytes();return dict(name=name,sha256=hashlib.sha256(b).hexdigest(),bytes=len(b))
    def read(key,k):return op.prior.before.read(a.input/key,cfg[key][k])
    try:
        target=basis[0]['material'][1]['area']
        initial=[arc.member(row['file']) for row in basis[0]['material']]
        n=read('native','samples');nets=[read('joint_return','net'+str(i)) for i in range(5)];amp=[read('moment_return','amp'+str(i))['amp'] for i in range(5)]
        F=op.physical.transport.Family(n,cfg['shifted']['ring'],nets,amp,cfg['moving_center_spectra'],.48,cfg['outer_transport'])
        wide=F.wide;left=old.ports.Donor(wide,False,r)
        F.schedule=dict(cfg['outer_transport'],initial_H=s['H0'],terminal_H=s['H1'])
        for j in (8,4,2,6,1,3,5,7):
            oldrow=basis[j];t=oldrow['t'];v=dict(t=t,passes=[]);doc['frames'].append(v);write()
            try:
                raw,_,_=F.field(t);src=recut.Body(recut.actual_disk(raw.body,s['q']),cfg['round_centers'],t,s,left,cached=arc.member(oldrow['mirror']))
                var=repair.SectionMixture(src);fc=joint.model.Frame(src,t,wide,.18,None,hardcloud(src,n,wide))
                fc.var=var;fc.ns=var.size;fc.size=var.size+fc.lab.size
                crit=arc.member(oldrow['extreme_sites']);active=table(var,42,51,.299,crit);cross=table(var,53,71,.619,crit)
                fc.data=table(var,21,33,.246);area=repair.area_grid(var);base=oldrow['material'][1]['area']
                work=initial[0];xx=work['x'].ravel();uu=work['u'].ravel();G0=work['G'].reshape(-1,2,2)
                initial_match=fc.measure(xx,uu,False)
                oldreg=arc.member(oldrow['material'][0]['file'])
                v['restore_error']=float(np.max(abs(initial_match[0].reshape(oldreg['W'].shape)-oldreg['W'])))
                if v['restore_error']>2e-6:raise ArithmeticError('The restored shape or its true two labels differ from the paid field')
                for it in range(cfg['area_repair']['passes']):
                    material=fc.measure(xx,uu,True);before_step=repair.evaluate(fc,cross,area,base,target,material,G0)
                    step,slacks=repair.proposal(fc,active,area,base,target,material,G0,.135/(1+.12*it))
                    co=fc.coef();item=dict(start=before_step,slack=slacks,trials=[]);v['passes'].append(item)
                    took=False
                    for frac in (1.,.57,.31,.16,.08):
                        fc.set(co+frac*step);l=fc.lab.jac_bound(fc.lab.co)
                        if l.max()>=.82:continue
                        try:
                            w=fc.measure(xx,uu,False);q=repair.evaluate(fc,cross,area,base,target,w,G0)
                        except (ArithmeticError,ValueError,np.linalg.LinAlgError):continue
                        item['trials'].append([frac,q])
                        if q['cost']<before_step['cost']-1e-6 and q['minimum_focal']>.16:
                            if q['minimum_center_curvature']<before_step['minimum_center_curvature']-.025:continue
                            took=True;item['accepted']=frac;break
                    if not took:fc.set(co);write();break
                    iv=np.argsort(var.curvature(cross))[:32]
                    active=tuple(np.concatenate([aa,np.take(bb,iv,axis=1 if i in (2,3) else 0)],axis=1 if i in (2,3) else 0) for i,(aa,bb) in enumerate(zip(active,cross)))
                    write()
                v['coefficients']=save('shape-and-labels-'+str(j)+'.npz',coef=fc.var.coeff,labels=fc.lab.co,
                    knots=fc.var.knots,keep=fc.var.keep,ax=fc.var.ax,ay=fc.var.ay,phase=fc.var.phase)
                true=before.Physical(src,var);g,d=before.paid.measures(true,n,wide,t,r,58,87,.583)
                v['final_world']=g;v['world_file']=save('repaired-outer-'+str(j)+'.npz',**d)
                law=physical.Height(var,r);held=mesh(law,np.unique(np.r_[np.linspace(0.,1.,68),.001,.003,.007,.993,.997]),PER*(np.arange(91)+.456)/91)
                ex=local_search(law,held,24,6);v['local']=law.report(ex,law.c)
                v['extreme_file']=save('repaired-extrema-'+str(j)+'.npz',z=ex[0],u=ex[1],H=ex[2],curvature=law.evaluate(ex)[2])
                v['material']=[]
                for ii,ref in enumerate(initial):
                    xx,uu=ref['x'],ref['u'];w,G,info,_=fc.measure(xx.ravel(),uu.ravel(),False)
                    w=w.reshape((6,)+xx.shape+(3,));G=G.reshape(xx.shape+(2,2));ar=op.prior.area(w,xx)
                    v['material'].append(dict(area=float(ar),ratio=float(ar/basis[0]['material'][ii]['area']),chart=info,
                        spectrum=op.prior.base.earlier.relative(ref['G'],w),hard=[float(abs(w[:,k]-f(xx[k],uu[k])).max()) for k,f in ((0,fc.donors[0]),(-1,fc.donors[1]))],
                        file=save(f'repaired-material-{j}-{ii}.npz',W=w,G=G,x=xx,u=uu)))
                v['status']='complete'
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as ex:v.update(issue=repr(ex),status='partial')
            write()
        doc['status']='complete';write()
    except BaseException as e:doc.update(status='partial',issue=repr(e));write();raise

if __name__=='__main__':main()
