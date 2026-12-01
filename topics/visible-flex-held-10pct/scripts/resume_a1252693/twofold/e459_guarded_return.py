"""Run an actual undivided annulus and a complete frozen shoulder at a distinct guarded rim height."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import numpy as np
from e459_high_feedback import HERE,GEO,TAIL,bits,packet,read,require,ring_paths,sha,write
from shoulder_dirichlet import R,W,read_tail
import shoulder_dirichlet
from shoulder_rim import read_rim,measure

def maxabs(x):return float(np.max(abs(np.asarray(x))))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('source','ring','native','seed','one-sided','port','out','scratch'):
        p.add_argument('--'+k,required=True,type=Path)
    p.add_argument('--radial-readback',type=Path,
                   help='Earlier physical readback for the identical H and frozen meridian at a refined radial seed')
    p.add_argument('--outer-at-U',type=Path,help='Explicit verified outer packet in a radial-native archive')
    p.add_argument('--cut-at-U',type=Path,help='The genuine nonlinear cut paired with --outer-at-U')
    p.add_argument('--trust',type=float,default=.25)
    a=p.parse_args()
    for k in vars(a):
        if isinstance(getattr(a,k),Path):setattr(a,k,getattr(a,k).resolve())
    out=a.out;out.mkdir(parents=True,exist_ok=True);a.scratch.mkdir(parents=True,exist_ok=True)
    r,base,gg=ring_paths(a.ring);m=r['modes'];g=r['metric'];sm=packet(a.seed)
    require(bool(a.outer_at_U)==bool(a.cut_at_U),'The cut and outer response must be supplied together')
    src=a.outer_at_U or a.native/'outer/outer-dn.npz'
    cut=a.cut_at_U or a.native/'jets/boundary.npz'
    tail=read_tail(src);G=sm['axis_support_gap']
    if a.radial_readback:
        from hashlib import sha256
        audit=read(a.radial_readback)
        require(audit['raw']==sm['raw_sha256'] and audit['physical']==sm['quintic_sha256']
                and audit['source_jac']==sha(a.one_sided) and audit['source_jac_receipt']==sha(a.one_sided.with_suffix('.json'))
                and audit['refined_field']==sha(base) and audit['metric']==g and audit['original_rows']>0 and audit['columns']==m
                and audit['field_rim_H_sha']==sha256(bits(sm['imposed_height'])).hexdigest()
                and audit['fixed_peak']==sm['peak'] and audit['turn_caps']==sm['turn_caps'] and audit['L']==sm['meridian_length']
                and audit['G']==G and audit['sample_angles']==4096 and audit['levels'][-1]['field']==sha(base)
                and audit['levels'][-1]['nodes']==r['radial_nodes'], 'Changed fixed-H radial physical readback')
        with np.load(base) as z:
            require(bits(z['Hphysical'])==bits(sm['imposed_height'])==bits(tail['physical_H'])
                    and list(map(float.hex,map(float,z['Hphysical'])))==r['target_height_hex'],
                    'Radial endpoint changed the actual Dirichlet trace')
    else:
        require(sm.get('angular_source_field')==sha(base),'Different prescribed-height shoulder source')
    require(r['physical_depth']==8 and sm['modes']==m and g==sm['annular_metric']
            and tail['field'].item()==sha(base) and tail['inner_boundary'].item()==sha(cut),'Different initial actual pair')
    jrec=read(a.one_sided.with_suffix('.json'))
    require(jrec['packet']==sha(a.one_sided) and jrec['state']==sm['raw_sha256'] and jrec['physical']==sm['quintic_sha256'],
            'Different actual shoulder Jacobian')
    first=out/'guard';initial=dict(field=sha(base),geometry=sha(gg),metric=g,cut=sha(cut),outer=sha(src),shoulder=sm['raw_sha256'],
                physical=sm['quintic_sha256'],one_sided=sha(a.one_sided),port=sha(a.port),trust=a.trust,
                radial_readback=sha(a.radial_readback) if a.radial_readback else None)
    inp=out/'input.json'
    if inp.exists():require(read(inp)==initial,'A different fixed physical generation already occupies this directory')
    else:write(inp,initial)
    def call(cmd):return subprocess.run([sys.executable,'-u',*map(str,cmd)]).returncode
    score=maxabs(np.asarray(sm['physical_slope'])[1:]-tail['slope'][1:])
    if not (first/'guarded-direction.json').is_file():
        cmd=[HERE/'e459_guarded_trace.py','--field',base,'--geometry',gg,'--history',a.ring/'history.json','--outer',src,
             '--boundary',cut,'--shoulder',a.seed,'--one-sided',a.one_sided,'--trust',a.trust,'--out',first]
        require(call(cmd)==0,'Original guarded all-node response did not return')
    design=read(first/'guarded-direction.json');target=first/'absolute-rim.json'
    require(design['field']==sha(base) and design['actual_outer']==sha(src) and design['one_sided']==sha(a.one_sided)
            and design['native_boundary']==sha(cut) and design['trust']==a.trust,'Different guarded model')
    def finish(status,**extra):
        doc=dict(status=status,order=m,metric=g,baseline=dict(field=sha(base),raw=sm['raw_sha256'],G=G,nonconstant_slope_max=score),
                 guarded_design=sha(first/'guarded-direction.json'),**extra)
        write(out/'handoff.json',doc);print('ACTUAL_GUARDED_PAIR',json.dumps(doc),flush=True)
    if 'target' not in design:
        finish('No distinct descent fits the frozen local sampled guards');return
    require(sha(target)==design['target'] and design['scaled_relative_transverse_component']>.025,'Different or collinear proposal')
    ring=out/'guarded-ring';fixed=read(target);wanted=np.asarray([float.fromhex(x) for x in fixed['target_height_hex']])
    ring_key=dict(source=sha(base),geometry=sha(gg),native_cut=sha(cut),true_outer=sha(src),target=sha(target),port=sha(a.port),
                  shoulder=sm['raw_sha256'],angles=r['angles'],modes=m,trust=a.trust,goal=1.,tolerance=2e-9)
    rk=out/'guarded-ring-input.json'
    if rk.exists():require(read(rk)==ring_key,'Different H or fixed geometry for the archived annular iterate')
    else:write(rk,ring_key)
    if (ring/'history.json').is_file() and not (ring/'final.json').is_file():
        valid=[x for x in read(ring/'history.json') if x.get('accepted') and x.get('fraction')==1. and x.get('target_sha256')==sha(target)
               and x.get('source_field_sha256')==sha(base) and x.get('field_sha256')==sha(ring/x['field'])
               and x.get('native_boundary_sha256')==sha(cut) and x.get('geometry_file_sha256')==sha(gg)]
        if len(valid)==1:write(ring/'final.json',valid[0])
    if not (ring/'final.json').is_file():
        cmd=[GEO/'annulus_angular_response.py','--field',base,'--geometry',gg,'--port',a.port,'--boundary',cut,
             '--native-anchor-field',base,'--modes',m,'--angles',r['angles'],'--tol','2e-9','--step','.25','--min-step',str(1/4096),
             '--max-attempts',55,'--rim-vector',target,'--shoulder-anchor',a.seed,'--out',ring]
        verified_unit=out/'resumed-original-ring/unit.npz'
        if verified_unit.is_file() and verified_unit.with_suffix('.json').is_file():
            require(read((out/'resumed-original-ring')/'request.json')==ring_key
                    and read(verified_unit.with_suffix('.json'))['sha256']==sha(verified_unit),'Different verified unit physical iterate')
            cmd+=['--verified-unit-iterate',verified_unit]
        elif (ring/'latest-homotopy.npz').is_file():
            from annulus_offset_resume import resume_unit
            unit=resume_unit(base,gg,a.port,cut,target,ring,out/'resumed-original-ring',r['angles'],ring_key)
            if unit is None:
                finish('Stored genuine intermediate resumed at the same signed residual offset; no final original ring returned',target=sha(target));return
            cmd+=['--verified-unit-iterate',unit]
        if ring.exists():
            previous=out/('previous-guarded-ring-%03d'%len(list(out.glob('previous-guarded-ring-*'))))
            ring.rename(previous)
        code=call(cmd)
        if code:
            finish('Distinct bounded all-height target did not return an original annulus',target=sha(target),annulus_exit=code);return
    rr,f,geo=ring_paths(ring)
    require(rr['modes']==m and rr['metric']==g and sha(geo)==sha(gg) and rr['target_sha256']==sha(target) and rr['target_height_hex']==fixed['target_height_hex']
            and rr['source_field_sha256']==sha(base) and rr['anchor_field_sha256']==sha(base) and rr['native_boundary_sha256']==sha(cut)
            and rr['original_node_mid_boundary_residual']<3e-9,'Different newly accepted complete annulus')
    sys.path.insert(0,str(GEO))
    from affine_macro_model import metric_key,specification,install_background
    from annulus_lobatto import Annulus,Q,fl,assemble
    with np.load(f) as z,np.load(cut) as bc,np.load(base) as orig:
        t=z['x'];y=z['y'].T;v=z['dy'].T
        fg=read(geo);shape=fg['log_bernstein']
        require(fg==specification(shape,z['coefficients']) and metric_key(fg)==g and bits(z['coefficients'])==bits(orig['coefficients'])
                and bits(z['Hphysical'])==bits(wanted) and bits(bc['U'])==bits(orig['y'][:m,0]),'Different physical controls or trace coordinates')
        fl.RO=Q('.00001');mesh=fl.numerical([(Q(l),Q(r),list(map(Q,c))) for l,r,c in shape])
        md=Annulus(mesh,wanted.copy(),np.zeros(m),rr['angles']);install_background(md,z['coefficients'])
        md.U0,md.P0,md.J0=bc['U'],bc['P'],bc['J'];res,dom=assemble(md,t,np.c_[y,v],1.)
        require(dom>0 and maxabs(res)<3e-9,'New field failed genuine original annulus rows at its affine native anchor')
        bg=md.background(t[-1:])[2][0]
        slope=W*y[-1,m:];second=(W/R)*(v[-1,m:]+bg*y[-1,m:])
        require(maxabs(slope-z['slope'])<1e-15 and maxabs(second-z['second'])<1e-14,'New physical rim differs from original field')
        trace=dict(physical_H=wanted,slope=z['slope'].copy(),second=z['second'].copy(),angles=2*np.arange(1,m+1),field=np.array(sha(f)),metric=np.array(g))
        deltaU=maxabs(y[0,:m]-bc['U'])
    def verified_trace(field,geometry,history):
        require(field==f and geometry==geo and history==ring/'history.json','Changed verified original ring');return trace
    sh=out/'guarded-shoulder';cur=sh/'dirichlet-001'
    shoulder_key=dict(field=sha(f),geometry=sha(geo),history=sha(ring/'history.json'),parent=sm['raw_sha256'],
                      meridian=[sm['peak'],*sm['turn_caps'],sm['meridian_length']],target=sha(target),tolerance=2e-8)
    sk=out/'guarded-shoulder-input.json'
    if sk.exists():require(read(sk)==shoulder_key,'Different physical H or frozen shoulder for saved original iterate')
    else:write(sk,shoulder_key)
    complete=(cur/'summary.json').is_file() and read(cur/'summary.json').get('terminal_kind')=='prescribed-physical-Dirichlet-height'
    if not complete:
        stride=3
        if sh.exists():
            previous=out/('previous-guarded-shoulder-%03d'%len(list(out.glob('previous-guarded-shoulder-*'))))
            sh.rename(previous)
        candidates=sorted(out.glob('previous-guarded-shoulder-*/dirichlet-001.pending.npz'))
        if candidates:
            pending=candidates[-1]
            with np.load(pending) as saved:
                xx=saved['x'];yy=saved['y'];pp=saved['p']
                require(saved['source'].item()==sm['raw_sha256'] and float(saved['tolerance'])==2e-8
                        and yy.shape==(3*m+1,len(xx)) and pp.shape==(m,) and xx[0]==0 and xx[-1]==1 and np.all(np.diff(xx)>0)
                        and np.isfinite(yy).all() and np.isfinite(pp).all(),'Different interrupted original physical shoulder')
            def warm(cls,port,model,parent):
                require(parent==a.seed,'Different original warm parent');return xx,yy,pp
            shoulder_dirichlet.solve.warm=warm;stride=1
        shoulder_dirichlet.read_design=verified_trace
        sys.argv=['shoulder_dirichlet.py','--source',str(a.source),'--packet',str(a.seed),'--design-field',str(f),'--design-geometry',str(geo),
                  '--design-history',str(ring/'history.json'),'--out',str(sh),'--tol','2e-8','--steps','1','--warm-stride',str(stride),'--max-nodes','4000',
                  '--paged-storage',str(a.scratch/'shoulder-factor')]
        try:shoulder_dirichlet.main()
        except Exception as exc:
            finish('Actual guarded annulus returned; the true prescribed-height shoulder failed',ring=str(ring.relative_to(out)),field=sha(f),failure=repr(exc));raise
    current=packet(cur)
    require(current['specification_sha256']==sha(f) and current['parent']==sm['raw_sha256'] and bits(current['imposed_height'])==bits(wanted)
            and current['peak']==sm['peak'] and current['turn_caps']==sm['turn_caps'] and current['meridian_length']==sm['meridian_length'],
            'Actual corrected shoulder changed the imposed H or fixed g')
    current.update(angular_source_field=sha(f),angular_geometry_file=sha(geo));write(cur/'summary.json',current)
    _,rim=read_rim(a.source,cur,trace,4096);joint=measure(trace,rim)
    nonconstant=np.asarray(current['physical_slope'])[1:]-trace['slope'][1:]
    smax=maxabs(nonconstant);strict=smax<score
    joint.update(field=sha(f),raw=current['raw_sha256'],physical=current['quintic_sha256'],metric=g,order=m,G=current['axis_support_gap'],
                 deep_at_current_U=False,source_native_cut=sha(cut),normalized_inner_input_change=deltaU,
                 actual_slope_coefficients=(np.asarray(current['physical_slope'])-trace['slope']).tolist(),
                 actual_second_coefficients=(np.asarray(current['physical_second'])-trace['second']).tolist())
    jp=sh/'angular-joint.json';write(jp,joint)
    chosen=dict(ring=str(ring.relative_to(out)),field=f.name,field_sha256=sha(f),geometry=geo.name,geometry_sha256=sha(geo),history_sha256=sha(ring/'history.json'),
                packet=str(cur.relative_to(out)),raw_sha256=current['raw_sha256'],physical_sha256=current['quintic_sha256'],joint_sha256=sha(jp),
                target_height_hex=rr['target_height_hex'],native_at_current_U=False,nonconstant_slope_max=smax,G=current['axis_support_gap'],actual_4096=joint)
    candidate=dict(strict_decrease=strict,nonconstant_slope_max=smax,previous=score,actual_G_change=current['axis_support_gap']-G,
                   target=sha(target),physical_slope_gap=joint['slope_gap'],physical_second_gap=joint['second_gap'])
    if strict:
        finish('Actual nonlinear guarded high-order pair reduced its nonconstant slope gap; verify its changed U',trial=candidate,selected=chosen)
    else:
        finish('Actual original roots returned without a smaller nonconstant slope gap',trial=candidate,measured_pair=chosen)


if __name__=='__main__':main()
