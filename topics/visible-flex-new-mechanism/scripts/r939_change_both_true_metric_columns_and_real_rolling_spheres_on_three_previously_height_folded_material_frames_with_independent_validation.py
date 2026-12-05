"""Restore three actual rolling bodies and change spatial supports and two material labels together."""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
import r939_fit_the_induced_initial_metric_and_two_material_maps_by_true_shape_derivatives_of_the_outer_flow_graph_and_both_rolling_ball_contacts as model
import r939_recover_the_stored_moving_center_surfaces_change_their_noncollinear_cross_sections_and_register_every_positive_outer_orbit_without_a_height_order_assumption as base
import r939_normalize_two_true_rounded_center_sections_by_their_mirror_widths_and_close_both_meridians_before_taking_the_outer_parallel as original
op=base.op;old=base.old;PER=base.PER

def hardcloud(S,n,wide,r):
    na=47;P,PN=base.paid.audit.lower_rows(n,wide.ta,na);u=PER*(np.arange(na)+.347)/na
    def outer_height(src,z):
        H=src.section(np.full_like(u,z),u);return z-r*H[1]/np.hypot(1.,H[1])
    za=outer_height(S.left,S.zl);zb=outer_height(S.right,S.zr)
    zz=.104+np.linspace(0,1,10)[:,None]*(za[None,:]-.104);uu=np.broadcast_to(u,zz.shape).ravel();zz=zz.ravel()
    xs,ns,_,_=op.physical.normal_data(wide.section(zz,uu),zz,uu)
    zz=zb[None,:]+np.r_[0.,np.linspace(.025,.95,17),.99,.998][:,None]*(S.body.H-zb[None,:])
    uu=np.broadcast_to(u,zz.shape).ravel();zz=zz.ravel()
    xc,nc,_,_=op.physical.normal_data(S.receiver.section(zz,uu),zz,uu)
    return np.vstack((P[:-1],xs,xc,[[0.,0.,S.body.H]])),np.vstack((PN[:-1],ns,nc,[[0.,0.,1.]]))

def layout(n,m,ph):
    x=np.unique(np.r_[0.,.0006,.0018,.004,.008,.989,.996,.9981,.9995,1.,(np.arange(n)+.327)/n])
    return np.meshgrid(x,PER*(np.arange(m)+ph)/m,indexing='ij')

def physics(frames,geodata):
    out=[]
    for f,held in zip(frames,geodata):
        H,_,K,contacts,_,_=f.physical()
        before=f.var.grade(f.data,f.var.coeff)[1];after=f.var.grade(held,f.var.coeff)[1]
        out.append(dict(training=before,held=after,training_penetrations=[float(np.max(c[4])) for c in contacts]))
    return out

def spectral(items):
    vals=[model.eigen_rays(items[0][1],v[1])[0] for v in items]
    return [[float(a.min()),float(a.max())] for a in vals]

def metrics_cost(bounds):return max(max(abs(np.log(lo)),abs(np.log(hi))) for lo,hi in bounds)

def main():
    cli=argparse.ArgumentParser()
    for name in ('config','input','out'):cli.add_argument('--'+name,type=Path,required=True)
    args=cli.parse_args();cfg=json.loads(args.config.read_bytes());opt=cfg['orbit_join'];archive=base.Archive(args.input/'bulk_return')
    out=args.out;out.mkdir(exist_ok=True);start=time.perf_counter_ns();doc=dict(status='begin',pre=[],steps=[])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start;(out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def save(name,**v):
        f=out/name;np.savez_compressed(f,**v);b=f.read_bytes();return dict(name=name,sha256=hashlib.sha256(b).hexdigest(),bytes=len(b))
    def read(key,k):return op.prior.before.read(args.input/key,cfg[key][k])
    try:
        n=read('native','samples');nets=[read('joint_return','net'+str(i)) for i in range(5)]
        amps=[read('moment_return','amp'+str(i))['amp'] for i in range(5)]
        F=op.physical.transport.Family(n,cfg['shifted']['ring'],nets,amps,cfg['moving_center_spectra'],.48,cfg['outer_transport'])
        wide=F.wide;u0=PER*np.arange(2048)/2048;W=wide.raw(np.full_like(u0,wide.ta),u0)
        N=np.cross(W[2],W[1]);N/=np.linalg.norm(N,axis=1)[:,None]
        oldrow=archive.summary['families'][2];par=oldrow['parameters'];r=par['r']
        left=old.ports.Donor(wide,False,r);lo=float(np.max(W[0,:,2]-r*N[:,2])+.0045)
        F.schedule=dict(cfg['outer_transport'],initial_H=par['H0'],terminal_H=par['H1'])
        frames=[];geo=[]
        for tau in opt['material_times']:
            row=next(v for v in oldrow['frames'] if v['time']==tau);field=archive.member(row['field'])
            raw,_,_=F.field(tau)
            S=original.Body(raw.body,cfg['round_centers'],tau,par,left,lo,r,cached=(archive.member(row['mirror_curve']),row['mirror_displacements']))
            f=model.Frame(S,tau,wide,opt['lambda'],None,hardcloud(S,n,wide,r))
            az,an=np.meshgrid(np.unique(field['z']),np.arange(4)*np.pi/2,indexing='ij')
            az=az.ravel();an=an.ravel();h=S.center(az,an)
            zz=np.r_[field['z'][::3],az];uu=np.r_[field['phi'][::3],an];HH=np.column_stack((field['H'][:,::3],h))
            f.data=f.var.evaluate_grid(zz,uu,HH)
            zh,uh=old.grid(S,33,53,.518,True);hg=f.var.evaluate_grid(zh,uh,S.center(zh,uh));geo.append(hg)
            if tau>0:f.var.coeff[-2:]=.047
            bef=f.var.grade(hg,f.var.coeff)[1];steps=f.var.fit(f.data,hg,opt['presteps']);aft=f.var.grade(hg,f.var.coeff)[1]
            frames.append(f);doc['pre'].append(dict(time=tau,before=bef,steps=steps,after=aft,
                physical_coefficients=save('initial-repaired-frame-'+str(tau)+'.npz',coeff=f.coef(),t=f.var.s.t)));write()
        train=layout(*opt['layouts'][0]);held=layout(*opt['layouts'][1])
        def read_layout(coords,d):
            xx,uu=coords
            return [f.measure(xx.ravel(),uu.ravel(),derivative=d) for f in frames]
        def checkpoint(name,items,coords):
            x,u=coords;refs=[];s=x.shape
            for f,(W,G,ch,_) in zip(frames,items):
                W=W.reshape((6,)+s+(3,));h0=f.donors[0](x[0],u[0]);h1=f.donors[1](x[-1],u[-1])
                refs.append(dict(time=f.time,chart=ch,label_derivative_bound=f.lab.jac_bound(f.lab.co).tolist(),
                    area=op.prior.area(W,x),hard_max_difference=[float(np.max(abs(W[:,0]-h0))),float(np.max(abs(W[:,-1]-h1)))],
                    file=save(name+'-'+str(f.time)+'.npz',x=x,u=u,W=W,G=G.reshape(s+(2,2)),coeff=f.coef())))
            return refs
        try:items=read_layout(train,True);independent=read_layout(held,False)
        except (ArithmeticError,ValueError) as exc:
            doc.update(status='complete-spatial-only',registration_issue=repr(exc),actual_geometry=physics(frames,geo));write();return
        doc.update(initial_spectra=[spectral(items),spectral(independent)],warm_geometry=physics(frames,geo),
                   initial_layouts=[checkpoint('warm-work',items,train),checkpoint('warm-held',independent,held)]);write()
        # A finite difference at fixed hard labels changes the actual center and both labels at once.
        probe=frames[-1];c0=probe.coef();mode=np.zeros_like(c0);mode[4]=.017;mode[8]=-.015;mode[probe.ns+7]=.012;mode[-9]=-.014
        x=np.array([.19,.39,.64,.82]);u=np.array([.49,1.03,2.27,3.17])
        _,_,_,J=probe.measure(x,u,True);pred=np.einsum('nijk,k->nij',J,mode);step=1.5e-4
        try:
            probe.set(c0+step*mode);hi=probe.measure(x,u,False)[1];probe.set(c0-step*mode);lo=probe.measure(x,u,False)[1]
        finally:probe.set(c0)
        direct=(hi-lo)/(2*step)
        doc['joint_shape_label_fd']=dict(absolute=float(np.max(abs(direct-pred))),scale=float(np.max(abs(direct))))
        write()
        if doc['joint_shape_label_fd']['absolute']>3e-4*(1+doc['joint_shape_label_fd']['scale']):
            raise ArithmeticError('Shape/label material derivative failed its true finite difference')
        for it in range(opt['steps']):
            starts=[f.coef() for f in frames];d,sl=model.fit(frames,items)
            oldgeo=physics(frames,geo)
            def price(g):return max(v['held']['curvature_deficit'] for v in g),max(max(v['training_penetrations']) for v in g)
            kbase,bbase=price(oldgeo);spectra0=[spectral(items),spectral(independent)]
            value0=max(metrics_cost(v) for v in spectra0);record=dict(slacks=sl,old=spectra0,trials=[]);doc['steps'].append(record)
            best=None
            for gain in (1.,.55,.26,.11):
                cs=[c+gain*v for c,v in zip(starts,d)]
                if max(np.max(f.lab.jac_bound(c[f.ns:].reshape(f.lab.co.shape))) for f,c in zip(frames,cs))>=.75:
                    record['trials'].append(dict(step=gain,issue='global angular/radial derivative bound'));continue
                for f,c in zip(frames,cs):f.set(c)
                g=physics(frames,geo);kk,bb=price(g)
                if kk>kbase+.008 or bb>bbase+.00035:
                    record['trials'].append(dict(step=gain,geo=[kk,bb],issue='center curvature or contact grew'));continue
                try:w=read_layout(train,False);v=read_layout(held,False)
                except (ArithmeticError,ValueError) as exc:record['trials'].append(dict(step=gain,issue=repr(exc)));continue
                sp=[spectral(w),spectral(v)];price0=max(metrics_cost(z) for z in sp)
                record['trials'].append(dict(step=gain,geo=[kk,bb],spectra=sp))
                if price0<value0-1e-5 and (best is None or price0<best[0]):best=(price0,gain,cs)
            if best is None:
                for f,c in zip(frames,starts):f.set(c)
                record['accepted']=0.;write();break
            for f,c in zip(frames,best[2]):f.set(c)
            record['accepted']=best[1];items=read_layout(train,True);independent=read_layout(held,False)
            record['work_files']=checkpoint('step-work-'+str(it),items,train);record['held_files']=checkpoint('step-held-'+str(it),independent,held)
            write()
        doc['final_spectra']=[spectral(items),spectral(independent)];doc['final_geometry']=[]
        for j,f in enumerate(frames):
            H,A=base.paid.measures(base.Physical(f.src,f.var),n,wide,f.time,r,53,87,.517)
            doc['final_geometry'].append(dict(time=f.time,physical=H,file=save('entire-final-'+str(j)+'.npz',**A)));write()
        doc['status']='complete';write()
    except BaseException as exc:doc.update(status='partial',issue=repr(exc));write();raise

if __name__=='__main__':main()
