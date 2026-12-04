"""Use genuine constant-height sections of the native shoulder and spherical-metric cap; restore the original material boundary positions separately."""
import argparse
import hashlib
import json
import time
import traceback
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import ctx
import r938_cut_the_registered_wide_shoulder_and_a_nonround_disk_at_constant_physical_heights_in_horizontal_normal_coordinates as port
import r938_develop_one_wide_surface_from_a_horizontal_support_under_both_principal_curvature_cones_and_intermediate_rim_distances as support
import r938_release_the_interior_vertical_mirrors_of_two_actual_wide_annuli_and_measure_their_whole_latitude_clocks as prev

def raw(h,theta,z):
    v,d,k,dd,b,pp=h;rho=v+pp
    if min(v.ravel())<=0 or rho.min()<=1e-7:raise ArithmeticError('Nonpositive horizontal support or radius of curvature')
    R=np.hypot(v,k);a=theta[None]+np.arctan2(k,v);c,s=np.cos(a),np.sin(a)
    er=np.stack((c,s,0*c),axis=-1);et=np.stack((-s,c,0*c),axis=-1)
    p=d/v;q=k/v;f=b/v-d*k/v**2;g=-R**2/v**2
    x=dd/v-p*p-v/rho*f*f;y=-v/rho*f*g;t=R**2/v**2-v/rho*g*g
    Z=R*p;U=R*q;ZZ=R*(x+p*p);ZU=R*(y+p*q);UU=R*(t+q*q)
    def times(x,v):return x[:,:,None]*v
    dst=np.stack((times(R,er),times(Z,er),times(U,er)+times(R,et),times(ZZ,er),times(ZU,er)+times(Z,et),
                  times(UU-R,er)+2*times(U,et)))
    dst[0,:,:,2]=z[:,None];dst[1,:,:,2]=1.
    return dst,a

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());o=cfg['horizontal'];out=args.out;out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    doc=dict(status='reading the actual donor planes',old_twist_fits=0,candidates=[])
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
if __name__=='__main__':main()
