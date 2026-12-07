"""Extend the accepted 90-degree synchronous two-spring field at its coincident signed surface extrema."""
import argparse
import ast
from copy import copy
from hashlib import sha256
from io import BytesIO
import inspect
import json
from pathlib import Path
import traceback
from types import FunctionType, SimpleNamespace
from unittest.mock import patch
from zipfile import ZipFile

# Use the same numerical import order as the positive-source producer.
import contact_measured_material_sources_over_positive_shoulder_subdomains_4f20805d as physical
import numpy as np

ORIGINAL_AFTER = physical.after
HERE = Path(__file__).resolve()
BASE, check, digest, raw, save = physical.BASE, physical.check, physical.digest, physical.raw, physical.save
OUT = 'actual_H080_soft_sync90_curvature_at_both_signed_surface_extrema.json'
RULES = ('g5t512', 'g3t512')
FACES = ('middle_max_abs_strain', 'exterior_max_abs_strain', 'interior_max_abs_strain')


def parent(a, p, doc, ctrl, contract):
    spec=doc['archive']
    check(doc['archive_read_complete'] and doc['last_report_matches_accepted_field'] and
          spec==p['archive'] and doc['material_frame']['operator']==ctrl.operator_identity==p['operator'] and
          doc['frame_A_W']==[raw(ctrl.A),raw(ctrl.W)] and
          [contract[k] for k in ('A','W','H0')]==[raw(ctrl.A),raw(ctrl.W),raw(ctrl.shell._reference)],
          'Different signed physical frame or incomplete source')
    path=a.grid_dir/'completed_358.zip'
    physical.download(spec,path)
    check(path.stat().st_size==spec['archive_bytes'] and digest(path)==spec['archive_sha256'],'Different completed archive')
    field=doc['accepted_field'];states={}
    with ZipFile(path) as z:
        check(len(z.namelist())==len(set(z.namelist())),'Duplicate archive member')
        def get(name,ref):
            check(z.getinfo(name).file_size==ref[1],'Different measured member size')
            return physical.extract(z,None,name,ref[2])
        ref=field['state']['source']
        with np.load(BytesIO(get(ref[0],ref)),allow_pickle=False) as f:
            meta=json.loads(f['metadata'].item())
            x,d=f['x'].copy(),f['d'].copy()
            values=[raw(f[k]) for k in ('x','d','secant_s','secant_y')]
        check(meta['payload']==values==field['state']['payload'] and meta['history']==field['history'] and len(meta['history'])==16 and
              meta['origin']==doc['material_frame']['endpoint'] and meta['plan']==p['positive_corrector_sha256'] and
              (raw(x),raw(d))==(p['x'],p['d'])==(field['x'],field['d']) and x.shape==(651,) and d.shape==(2,),
              'Different accepted 651-coordinate state or spring displacements')
        folder='material_fields/'+raw(x)+'_'+raw(d)+'/'
        progress=doc['search']['current_or_pending_material']
        for tag in RULES:
            rows=[r for r in progress if r['role']=='current' and r['rule']==tag and (r['x'],r['d'])==(raw(x),raw(d))]
            check(len(rows)==1,'Missing unique current material record');row=rows[0]
            data=json.loads(get(folder+tag+'_measured.json',row['record']))
            prefix=folder+tag+'/'
            arrays={}
            for group,keys in [('uniform',('sums','gradient','peaks')),('rectangles',('energy','gradient','counters'))]:
                ref=row[group]['source']
                with np.load(BytesIO(get(prefix+ref[0],ref)),allow_pickle=False) as f:
                    m=json.loads(f['metadata'].item());arr=[f[k].copy() for k in keys]
                check([raw(e) for e in arr]==row[group]['array_sha256']==m['payload'] and row[group]['remaining']==0,
                      'Different completed material contributions')
                if group=='uniform':
                    owner=json.loads(m['identity'])
                    check(m['next_tile']==owner['tiles']==row[group]['total']==(2218 if tag=='g5t512' else 1308) and
                          (owner['x'],owner['travel'],owner['operator'])==(raw(x),raw(d),p['operator']) and
                          arr[1].shape==(651,), 'Different uniform material field')
                    arrays['uniform_g']=arr[1]
                else:
                    owner=json.loads(m['field'])
                    check(m['done']==m['total']==data['meridional_spans']==row[group]['total']==95 and owner['sites']==p['sites']
                          and (owner['x'],owner['d'],owner['model'])==(raw(x),raw(d),p['operator']) and
                          owner['orders']==[4,8] and arr[1].shape==(3,651),'Different positive-rule field')
                    arrays['rect_energy']=arr[0];arrays['rect_gradient']=arr[1]
            for pos,n in enumerate(('4','8'),1):
                source=doc['current_measured_sources'][tag][n];part=data['orders'][n]
                obs=part['actual']
                check(part['allowed'] and source['stationary'] and all(obs[k]==v for k,v in source['actual'].items()) and
                      (obs['x_sha256'],obs['d_sha256'],obs['operator_identity'])==(raw(x),raw(d),p['operator']),
                      'Different equilibrated positive material source')
                values=[]
                for key,item,count in zip(('shell_gradient','projected_total'),source['force_members'],(651,646),strict=True):
                    ref=part['arrays'][key]
                    check((ref['path'],ref['npz_sha256'],ref['raw_sha256'])==('reference_arrays/'+item[0],item[2],item[3]),'Different gradient identity')
                    with np.load(BytesIO(get(prefix+'order_'+n+'/'+ref['path'],item)),allow_pickle=False) as f:val=f['values'].copy()
                    check(val.shape==(count,) and raw(val)==item[3],'Different signed positive gradient')
                    values.append(val)
                check(np.array_equal(values[0],arrays['uniform_g']+arrays['rect_gradient'][pos]-arrays['rect_gradient'][0]),
                      'Different combination of completed background and rectangle gradients')
                arrays[n]=(obs,*values)
            states[tag]=(data,arrays)
    return x,d,states


def one_curvature(shell,x,sites,faces,frozen=None):
    from contact_readback_4f20805d import Sample
    from contact_material_footprint_ritz_4f20805d import Footprints
    from contact_H040_strain_peak_material_windows_4f20805d import PeakWindows
    from q151_ritz import forms
    hit=[faces['coordinates'][name] for name in ('exterior_min','interior_max')]
    ref=sites[0];m=ref['source_peak']
    check(ref['label']=='plus_pad' and ref['radius_to_equivalent_active_disk']==2.5 and
          all((h['chart'],h['side'],h['q'],h['u_rad'])==(m['chart'],m['side'],m['q'],m['u']) for h in hit) and
          [abs(h['strain']) for h in hit]==[faces['envelope'][k] for k in FACES[1:]],'Different signed controlling points')
    q,u,sg=m['q'],m['u'],m['side']
    s=Sample(shell,'shoulder',sg,np.asarray([q]),np.asarray([u]))
    a,b,_,_=forms(s.field.jets(x))
    e=np.asarray(s.components([(v-w)/2 for v,w in zip(a,s.a)]))
    k=np.asarray(s.components([v-w for v,w in zip(b,s.b)]))
    directions=[];witness=[]
    for i,sign in enumerate((-1,1)):
        p,c,t=(e+sign*s.offset*k).reshape(3)
        vals,V=np.linalg.eigh([[p,c],[c,t]])
        check(np.isclose(vals[i],hit[i]['strain'],atol=2e-11,rtol=2e-8),'Different signed principal face strain')
        v=V[:,i]
        if frozen is not None:
            original=frozen['principal'][i]
            old_v=np.asarray(original['unit_tangent'])
            old_values=np.asarray(original['principal_strains'])
            tensor=np.array([[p,c],[c,t]])
            check(frozen['site']==ref and original['peak']==hit[i] and
                  np.allclose(vals,old_values,atol=2e-11,rtol=2e-8) and
                  np.isclose(old_v@old_v,1.,atol=2e-11,rtol=0.) and
                  np.allclose(tensor@old_v,old_values[i]*old_v,atol=2e-11,rtol=2e-8) and
                  np.allclose(np.outer(v,v),np.outer(old_v,old_v),atol=2e-11,rtol=2e-8),
                  'Saved curvature direction is not the signed principal axis at this material point')
            v=old_v
        directions.append(v)
        witness.append(dict(peak=hit[i],principal_strains=vals.tolist(),unit_tangent=v.tolist()))
    # The first direction controls the absolute surface peak. Record precisely how much
    # of the inner peak's directional quadratic curvature this same column represents.
    v=directions[0]
    alignment=float(np.dot(v,directions[1])**2)
    dq=float(s.t11.item()*v[0]);du=float(s.t21.item()*v[0]+s.t22.item()*v[1])
    aa,ab,bb=[ref[k] for k in ('g_sigma_sigma','g_sigma_u','g_u_u')]
    n=np.array([sg*np.sqrt(aa)*dq+ab/np.sqrt(aa)*du,np.sqrt(bb-ab*ab/aa)*du])
    check(abs(float(n@n)-1.)<1e-8,'Different reference material direction')
    nx,ny=n/np.linalg.norm(n)
    coeff=np.array([nx*nx,2*nx*ny,ny*ny])
    if frozen is not None:
        saved_coeff=np.asarray(frozen['quadratic_coefficients'])
        check(np.isclose(alignment,frozen['squared_principal_direction_overlap'],atol=2e-11,rtol=0.) and
              bool(1.-alignment<=.02)==frozen['common_direction_within_two_percent'] and
              np.allclose(coeff,saved_coeff,atol=2e-11,rtol=2e-8),'Different registered quadratic direction')
        coeff=saved_coeff
    class Curvature(PeakWindows):
        def scalar_jets(self,chart,q,u,side):
            vals=Footprints.scalar_jets(self,chart,q,u,side)
            return (vals[...,3:6]@coeff)[...,None]
    foot=Curvature([ref])
    jets=foot.scalar_jets('shoulder',np.array([q]),np.array([u]),sg).reshape(6)
    check(foot.size==3 and np.max(abs(jets[:3]))<1e-9 and np.max(abs(jets[3:]))>0,'Missing curvature at the actual site')
    if frozen is not None:
        check(np.allclose(jets,frozen['material_jets_at_site'],atol=2e-11,rtol=2e-8),
              'Different curvature jets for the registered coefficients')
        return foot,frozen
    return foot,dict(site=ref,principal=witness,squared_principal_direction_overlap=alignment,
                     common_direction_within_two_percent=bool(1.-alignment<=.02),
                     quadratic_coefficients=coeff.tolist(),material_jets_at_site=jets.tolist())


def extended_shell(a,ctrl,foot,x,obs):
    import contact_H040_fixed_sync_return105_two_actual_pressure_windows_4f20805d as rings
    from contact_H080_sync_return310_M24_pressure36_4f20805d import frame
    def preserve(unused,old,added,sh,columns,rebuilt,xx,t):
        rg=np.asarray(old.rings);sample=rings.ring_columns(old.grid,rg,added)
        unit=np.stack((np.cos(old.grid.u),np.sin(old.grid.u),np.zeros_like(old.grid.u)),axis=-1)
        independent=[]
        for trig in (np.cos,np.sin):
            weights=unit*(2*trig(2*old.grid.u)/(len(old.grid.u)*len(rg)))[:,None]
            independent.append(np.einsum('uc,rucj->j',weights,sample,optimize=False))
        independent=np.asarray(independent)
        joined=np.column_stack((old.observables,independent))
        check(old.size==651 and added.size==3 and np.allclose(sample,columns[0,rg],rtol=2e-12,atol=2e-13) and
              np.allclose(rebuilt,joined,rtol=2e-10,atol=2e-11) and
              np.allclose(old.natural_observables+old.observables@x,[obs['projected_C_mm'],obs['projected_S_mm']],
                          rtol=2e-7,atol=2e-8),'Different retained and added two-ring observables')
        return joined
    build=FunctionType(rings.joined_shell.__code__,dict(rings.joined_shell.__globals__,restore_rows=preserve))
    return build(a,ctrl.shell,foot,x,dict(final=obs)),frame


def only_new_rectangle_columns(directory,rule,ctrl,x,d,base,g,sites,guard):
    import contact_H040_six_window_angular_panel_source_integrals_4f20805d as angular
    # Use the original radial/angular nodes, weights, tile cursor and material law.
    # The accepted field already has the signed 651-component adjoints for these nodes.
    beginning="    view=stream.old.sample('shoulder',q,nodes,side)"
    # Change only the integration domain of the three extra derivatives: where their
    # complete jets vanish the derivative is exactly zero. Keep the original cuts/weights.
    code=inspect.getsource(angular.row_integrals)
    active="""    selected=np.flatnonzero(np.any(stream.foot.added.scalar_jets('shoulder',q[:,None],nodes[None,:],side),axis=(0,1,3)))
    if not len(selected):
        return np.zeros((len(sections),2)),np.zeros((len(sections),3)),1.
    index=np.full(len(nodes),-1,dtype=int);index[selected]=np.arange(len(selected))
    sections=[(index[ids][index[ids]>=0],w[index[ids]>=0]) for ids,w in sections]
    nodes=nodes[selected]
"""
    check(code.count(beginning)==1 and code.count('    energies=[];gradients=[]')==1,'Changed source row material geometry')
    env=dict(angular.row_integrals.__globals__,SimpleNamespace=SimpleNamespace)
    code=code.replace(beginning,active+beginning).replace('    energies=[];gradients=[]',
            """    jets=local[1:,...,-3:]
    block.basis=SimpleNamespace(adj=lambda f:np.einsum('dquc,dquck->k',f,jets,optimize=True))
    energies=[];gradients=[]""")
    exec(compile(code,str(HERE)+'::added_material_action','exec'),env)
    row=env['row_integrals']
    # Match these same active midpoint nodes in the independent full native block.
    def checked_midpoint(stream,index,ring,panels,x,energy,grad):
        chart,side,q,_=stream.schedule[index]
        cells=np.array([j for j,_ in panels],dtype=int)
        active=np.flatnonzero(np.any(stream.foot.added.scalar_jets(chart,q[ring:ring+1,None],stream.u[cells][None,:],side),axis=(0,1,3)))
        if not len(active):
            check(not np.any(grad) and not np.any(energy),'Nonzero work outside the new support')
            return dict(support_nodes=0)
        return midpoint(stream,index,ring,[panels[j] for j in active],x,energy,grad)
    midpoint=physical.replace(angular.direct_midpoint_check,'    diff=float(np.max(abs(g-gradient)))',
                              '    g=g[-3:]\n    diff=float(np.max(abs(g-gradient)))')
    body=inspect.getsource(physical.panels.integrate)
    anchor='    rows={}'
    check(body.count(anchor)==1,'Changed positive-rule source completion')
    body=body.split(anchor)[0]+'    return energy,gradient,done,len(groups),witnesses\n'
    for before,after in [
            ('    stream=rule.stream','    row_integrals=only_three;direct_midpoint_check=three_witness\n    stream=rule.stream'),
            ('gradient=np.zeros((3,len(x)))','gradient=np.zeros((3,3))'),
            ('gradient.shape==(3,len(x))','gradient.shape==(3,3)'),
            ('        tmp.replace(cursor)','        tmp.replace(cursor)\n        done=ix+1')]:
        check(body.count(before)==1,'Changed positive-rule accumulation');body=body.replace(before,after)
    env=dict(physical.panels.integrate.__globals__,only_three=row,three_witness=checked_midpoint)
    exec(compile(body,str(HERE)+'::three_material_work_columns','exec'),env)
    return env['integrate'](directory,ctrl,rule,x,d,base,g,sites,guard)


def native_method(path,name,substitutions,scope):
    source=path.read_text()
    nodes=[v for v in ast.parse(source).body if isinstance(v,ast.FunctionDef) and v.name==name]
    check(len(nodes)==1,'Different registered calculation method')
    body=ast.get_source_segment(source,nodes[0])
    for before,after in substitutions:
        check(body.count(before)==1,'Different saved search or restoration path')
        body=body.replace(before,after)
    env=dict(globals(),common=physical,__file__=str(HERE),**scope)
    exec(compile(body,str(HERE)+'::'+name,'exec'),env)
    return env[name]


def next_space(a,p,doc,req,ctrl,make,origin,contract,guard):
    from amplitude_radial_equilibrium_4f20805d import RadialRule
    from contact_footprint_shell_embedding_4f20805d import augmented_contact
    from contact_footprint_source_work_4f20805d import shell_terms,contact_terms
    from contact_H080_sync_return310_M24_pressure36_4f20805d import saved
    from contact_H040_strain_peak_material_windows_4f20805d import JoinedWindows,compare
    from contact_F15_native_frame_replay_4f20805d import preserve_arrays
    from contact_F15_held_face_peaks_4f20805d import read_level,envelope
    from contact_source_predict_correct_4f20805d import ShellRule
    check((ctrl.p.h,ctrl.p.gap,ctrl.p.end,ctrl.stiffness,ctrl.p.penalty,ctrl.p.gtol,origin['index'])==
          (.8,'compliant','sync',1.,128.,2.e-5,18) and ctrl.W.shape==(651,644) and
          ctrl.A.shape==(7,651) and req['sites']==p['sites'] and len(req['sites'])==4 and req['angular_background']==512,
          'Different seven retained controls, two springs or four positive material supports')
    x,d,states=parent(a,p,doc,ctrl,contract)
    actual=states['g5t512'][1]['8'][0]
    source=ShellRule(None,'g5t512_rect8')
    source.bind_signed(x,1000*actual['shell_J'],states['g5t512'][1]['8'][1],
                       {k:actual[k] for k in ('membrane_J','bending_J','shell_J')})
    _,proj,old=ctrl.read(source,x,d)
    close=lambda v,w:bool(np.allclose(v,w,rtol=2e-7,atol=2e-8))
    check(ctrl.allowed(old) and close(proj,states['g5t512'][1]['8'][2]),'Different old positive balance')
    top=a.out/OUT
    sites=p['sites']
    high=make(5,512,32,0.)
    try:
        original=high.stream
        bulk=original.old
        oldfoot=original.foot
        check((bulk.size,oldfoot.size)==(639,12) and oldfoot.patches==sites,'Different retained four compact displacements')
        registered=getattr(a,'embedded_source',None)
        foot,proof=one_curvature(ctrl.shell,x,sites,doc['face_grids']['48x512'],
                                 None if registered is None else registered['measured_curvature'])
        result=dict(origin=origin,source=p['received'],parent_field=p['endpoint'],old_operator=ctrl.operator_identity,
                    old_x=raw(x),old_d=raw(d),old_dimensions=[651,644,2],new_dimensions=[654,647,2],
                    measured_curvature=proof,new_path_controls=0,accepted_updates=[],source_results={},face_grids={})
        result['stage']='both signed face directions measured'
        save(top,result)
        if not proof['common_direction_within_two_percent']:
            result['stage']='distinct controlling face directions at the same material point'
            save(top,result)
            return
        shell,frame=extended_shell(a,ctrl,foot,x,old)
        joined=JoinedWindows(oldfoot,foot)
        # Its fifth scalar shape has precisely the support of plus_pad. The four
        # physical subdomains, including every original quadrature cut, stay identical.
        joined.patches=oldfoot.patches
        def rule(o):
            r=make(o,512,32 if o==5 else 16,0.)
            check(r.stream.old.size==639 and r.stream.foot.patches==sites,'Different retained source constructor')
            r.stream.foot=joined;r.stream.size=654
            return r
        owner=dict(parent_endpoint=p['endpoint'],x=raw(x),d=raw(d),A=raw(ctrl.A),W=raw(ctrl.W),
                   H0=raw(ctrl.shell._reference),operator=ctrl.operator_identity,plan=a.plan_sha256,
                   actual=p['received'],windows=proof)
        work_terms=physical.replace(shell_terms,'np.any(scalar[0]!=0.,axis=(0,2))','np.any(scalar!=0.,axis=(0,1,3))')
        def increment(o):
            tag='g%dt512'%o
            def work():
                vec=np.cos(.713*(1+np.arange(3)));vec/=np.linalg.norm(vec)
                g,gram,scale,v=work_terms(ctrl.shell,x,foot,RadialRule(original.sp.geometry,o,512,32 if o==5 else 16),512,vec)
                fd=v['central_shell_action_Nmm']
                check(abs(v['source_action_Nmm']-fd[-1])<=5*abs(fd[0]-fd[-1])+1.e-6*max(1.,abs(v['source_action_Nmm'])),
                      'Different material action on the three added columns')
                return dict(g=g,gram=gram,source_map=scale),v
            return saved(a.out/'new_material_work'/tag,dict(owner,rule=tag),work)
        work,witness=increment(5)
        mats,native=saved(a.out/'new_natural_frame',owner,
                lambda:frame(shell,ctrl.shell,foot,ctrl.A,ctrl.W,ctrl.shell._reference,work['source_map'],guard))
        H=np.block([[ctrl.shell._reference,mats['cross']],[mats['cross'].T,mats['small']]])
        W=np.block([[ctrl.W,mats['top']],[np.zeros((3,644)),mats['local']]])
        A=np.column_stack((ctrl.A,np.zeros((7,3))))
        check(W.shape==(654,647) and np.array_equal(W[:651,:644],ctrl.W) and
              np.array_equal(H[:651,:651],ctrl.shell._reference) and np.array_equal(A[:,:651],ctrl.A) and
              np.max(abs((A/np.linalg.norm(A,axis=1)[:,None])@W))<1.e-7,'Changed original natural block or seven constraints')
        shell._reference=H
        def whiten(rows):
            if rows.shape==A[:6].shape:
                check(close(rows,A[:6]),'Different upper polar mean rows')
                return None
            check(rows.shape==A.shape and max(np.linalg.norm(rows-A,axis=1)/np.linalg.norm(A,axis=1))<2e-10,
                  'Different synchronous mean rows')
            return W
        shell.whitener=whiten
        try:ex=type(ctrl.ex)(shell,None,ctrl.p)
        finally:del shell.whitener
        # Unwrap the original 639-dimensional material contact coordinates, keeping
        # the original integration nodes, anchors, material weights and band objects.
        base=copy(ctrl.cp);base.shell=bulk;base.bands=[]
        for band in ctrl.cp.bands:
            b=copy(band)
            b.extra=[v.original for v in band.extra]
            b.size=639;b.extra_bound=band.extra_bound[:-12];b.anchor_x=band.anchor_x[:-12]
            check(b.anchor_x.shape==(639,) and len(b.extra)==3,'Different original contact coordinates')
            base.bands.append(b)
        cp=augmented_contact(base,shell,joined)
        for new_band,old_band in zip(cp.bands,ctrl.cp.bands,strict=True):
            # The cached positions refer to the whole 651-coordinate old anchor.
            new_band.anchor_x=np.r_[old_band.anchor_x,np.zeros(3)]
            new_band.anchor_pos=old_band.anchor_pos
        ex.W=W;ex.Wrel=None;ex.constraint_rows=A;ex.contact=cp
        new_model=dict(parent=owner,A=raw(A),W=raw(W),H0=raw(H),source='g5t512_rect8')
        fresh=type(ctrl)(shell,ex,cp,W,ctrl.p,ctrl.theta,sha256(json.dumps(new_model,sort_keys=True).encode()).hexdigest())
        if registered is not None:
            check({k:new_model[k] for k in ('A','W','H0')}==registered['frame'] and
                  fresh.operator_identity==registered['operator'],'Different registered enlarged material frame')
        fresh.refine_contact_switch=True
        z=np.r_[x,np.zeros(3)]
        cc,contact_work=contact_terms(ctrl.cp,x,ctrl.theta,d,ctrl.p,foot)
        _,gc0,gd0,_,oldhand=ctrl.cp.value(x,ctrl.theta,d,ctrl.p.penalty)
        _,gc,gd,_,hand=cp.value(z,ctrl.theta,d,ctrl.p.penalty)
        check(close(gc[:651],gc0) and close(gc[651:],cc) and close(gd,gd0) and
              [f['active_nodes'] for f in oldhand['fingers']]==[f['active_nodes'] for f in hand['fingers']],
              'Different actual loaded pad work on embedding')
        result.update(stage='retained frame and three local natural columns measured',operator=fresh.operator_identity,
                      frame={k:new_model[k] for k in ('A','W','H0')},natural_frame=native,contact_work=contact_work,
                      initial_extra_uniform_work=witness)
        save(top,result)
        def measure(xx,dd,o):
            tag='g%dt512'%o
            where=a.out/'material_fields'/(raw(xx)+'_'+raw(dd));folder=where/tag
            rec=where/(tag+'_measured.json')
            if not rec.exists():
                guard()
                r=rule(o)
                try:
                    if np.array_equal(xx,z) and np.array_equal(dd,d):
                        parent_data,parent_force=states[tag]
                        added_g=work['g'] if o==5 else increment(o)[0]['g']
                        # The accepted uniform sources and both rectangle rules already
                        # exist for all 651 retained coordinates at this same field.
                        uniform=parent_data['uniform'];bg=np.r_[parent_force['uniform_g'],added_g]
                        r.bind_signed(xx,1000*uniform['shell_J'],bg,{k:uniform[k] for k in ('membrane_J','bending_J','shell_J')})
                        _,_,base_obs=fresh.read(r,xx,dd)
                        ee,gg,done,total,tests=only_new_rectangle_columns(where,r,fresh,xx,dd,base_obs,bg,sites,guard)
                        check(done==total==95 and np.isfinite(gg).all(),'Incomplete added-column material work')
                        data=dict(orders={},uniform=base_obs,meridional_spans=total,new_shell_work_columns=3,
                                  retained_force_source=p['received'],same_midpoint_witnesses=tests)
                        for ix,n in enumerate(('4','8'),1):
                            prev,prev_g,prev_proj=parent_force[n]
                            ext=np.r_[prev_g,added_g+gg[ix]-gg[0]]
                            local=ShellRule(None,tag+'_rect'+n)
                            local.bind_signed(xx,1000*prev['shell_J'],ext,{k:prev[k] for k in ('membrane_J','bending_J','shell_J')})
                            _,projected,observed=fresh.read(local,xx,dd)
                            check(close(np.r_[projected[:644],projected[-2:]],prev_proj) and close(observed['finger_N'],prev['finger_N']) and
                                  close(observed['total_potential_J'],prev['total_potential_J']),'Different retained loads or original work')
                            dst=folder/('order_'+n);dst.mkdir(parents=True,exist_ok=True)
                            refs=preserve_arrays(dst,dict(shell_gradient=ext,projected_total=projected))
                            data['orders'][n]=dict(actual=observed,allowed=fresh.allowed(observed),arrays=refs)
                    else:
                        folder.mkdir(parents=True,exist_ok=True)
                        physical.radial(folder,fresh,xx,dd,r,origin)
                        _,_,base_obs=fresh.read(r,xx,dd)
                        data=physical.panels.integrate(where,fresh,r,xx,dd,base_obs,r(xx)[1],sites,guard)
                        data['uniform']=base_obs
                    save(rec,data)
                finally:r.stream.close()
            data=json.loads(rec.read_bytes())
            s=data['orders']['8'];obs=s['actual'];refs=s['arrays']
            check((obs['x_sha256'],obs['d_sha256'],obs['operator_identity'],obs['source_rule'])==
                  (raw(xx),raw(dd),fresh.operator_identity,tag+'_rect8'),'Different saved material field')
            return data,(obs['total_potential_J']*1000,physical.array(folder/'order_8',refs['projected_total'],649),
                         obs,physical.array(folder/'order_8',refs['shell_gradient'],654))
        initial=measure(z,d,5)[1]
        result.update(initial=initial[2],added_projected_work_Nmm=initial[1][644:647].tolist())
        save(top,result)
        solve=native_method(BASE/p['search_method'][0],'solve',[
                ("a.out/'fields'/(key[0]+'_'+key[1])/'g5t4096'/'observed.json'",
                 "a.out/'material_fields'/(key[0]+'_'+key[1])/'g5t512_measured.json'")],{})
        with patch.object(physical,'after',ORIGINAL_AFTER):
            xx,dd,data,v=solve(a,p,fresh,z,d,guard,measure,result,top)
        result.update(stage='retained positive-8 field measured',current=v[2],final_x=raw(xx),final_d=raw(dd),
                      primary_stationarity=fresh.allowed(v[2]))
        save(top,result)
        if not fresh.allowed(v[2]):return
        dst=a.out/'terminal';dst.mkdir(exist_ok=True)
        _,cg,cd,_,hand=cp.value(xx,fresh.theta,dd,ctrl.p.penalty)
        refs=preserve_arrays(dst,dict(shell_gradient=v[3],contact_gradient=cg,contact_travel_gradient=cd,
                            spring_gradient=fresh.stiffness*dd,projected_total=v[1]))
        meta=dict(plan=a.plan_sha256,origin=origin,operator=fresh.operator_identity,frame=new_model,
                  x=raw(xx),d=raw(dd),field=v[2],gradient_arrays=refs)
        file=dst/'field.npz';temp=file.with_suffix('.tmp')
        with temp.open('wb') as out:np.savez_compressed(out,metadata=np.array(json.dumps(meta,allow_nan=False)),x=xx,d=dd)
        temp.replace(file)
        result['endpoint']=dict(path='terminal/field.npz',bytes=file.stat().st_size,sha256=digest(file),arrays=refs)
        def changes(a0,a1):
            keys=('membrane_J','bending_J','shell_J','contact_J','finger_J','total_potential_J','amplitude_ratio',
                  'upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm')
            ret={k:compare(a0[k],a1[k],near_zero=k.endswith('_Nm')) for k in keys}
            for k in ('finger_N','finger_travel_mm'):ret[k]=[compare(t,w) for t,w in zip(a0[k],a1[k],strict=True)]
            return ret
        for o in (5,3):
            source_data,_=measure(xx,dd,o)
            for n,s in source_data['orders'].items():
                obs=s['actual']
                check((obs['x_sha256'],obs['d_sha256'],obs['operator_identity'])==(raw(xx),raw(dd),fresh.operator_identity),
                      'Different final positive source')
                result['source_results'][obs['source_rule']]=dict(actual=obs,arrays=s['arrays'],stationary=bool(fresh.allowed(obs)),
                        versus_primary=changes(obs,v[2]))
            save(top,result)
        for nr,nt in req['face_grids']:
            key=str(nr)+'x'+str(nt)
            if np.array_equal(xx,z) and np.array_equal(dd,d):face=doc['face_grids'][key]
            else:
                guard();lv=read_level(shell,[('loaded',18,hand,xx,dd)],nr,nt)[0]
                face=dict(envelope=envelope(lv),coordinates=lv['extrema'])
            result['face_grids'][key]=face
            save(top,result)
        fine=result['face_grids']['48x512'];prior=doc['face_grids']['48x512']
        result['surface_and_load_comparison_651_to_654']=dict(changes(actual,v[2]),
                **{k:compare(prior['envelope'][k],fine['envelope'][k]) for k in FACES})
        result['read_grid_comparisons']={k:{name:compare(face['envelope'][name],value) for name,value in fine['envelope'].items()}
                for k,face in result['face_grids'].items() if k!='48x512'}
        result['stage']='measured adjacent displacement space, four material sources and three surface grids'
        save(top,result)
    finally:high.stream.close()


def restore_embedded_source(a,p,reg,z):
    pair=reg.get('initial_source_report')
    if pair is None:return
    result=physical.signed(pair)
    check(sha256(z.read(OUT)).hexdigest()==pair[1] and result['parent_field']==p['endpoint'] and
          (result['old_x'],result['old_d'],result['old_operator'])==(p['x'],p['d'],p['operator']),
          'Different accepted parent of the saved three-column source')
    initial=result['initial']
    x,d=initial['x_sha256'],initial['d_sha256']
    check(d==p['d'] and initial['operator_identity']==result['operator'] and
          initial['source_rule']=='g5t512_rect8','Different embedded material evaluation')
    prefix='material_fields/'+x+'_'+d+'/'
    record=prefix+'g5t512_measured.json'
    data=json.loads(z.read(record))
    check(set(data['orders'])=={'4','8'} and data['orders']['8']['actual']==initial and
          data['meridional_spans']==95 and data['new_shell_work_columns']==3,
          'Different saved 4/8 material evaluation')
    members={}
    for name in z.namelist():
        if not name.startswith(prefix) or Path(name).suffix not in ('.npz','.json'):continue
        body=z.read(name)
        sig=sha256(body).hexdigest()
        physical.extract(z,a.out,name,sig)
        members[name]=dict(bytes=len(body),sha256=sig)
    for order,row in data['orders'].items():
        actual=row['actual']
        check((actual['x_sha256'],actual['d_sha256'],actual['operator_identity'],actual['source_rule'])==
              (x,d,result['operator'],'g5t512_rect'+order),'Different material force owner')
        folder=a.out/prefix/'g5t512'/('order_'+order)
        for kind,size in [('shell_gradient',654),('projected_total',649)]:
            ref=row['arrays'][kind]
            check(ref['path']=='reference_arrays/'+kind+'.npz' and
                  (folder/ref['path']).relative_to(a.out).as_posix() in members,
                  'Missing registered embedded force')
            physical.array(folder,ref,size)
    cursor=prefix+'g5t512/material_rectangles.npz'
    check(members[cursor]==reg['embedded_rectangles'] and
          all(json.loads((a.out/name).read_bytes())['owner']['windows']==result['measured_curvature']
              for name in ('new_material_work/g5t512/identity.json','new_natural_frame/identity.json')),
          'Different registered curvature window or embedded positive material cursor')
    a.embedded_source=result
    save(a.out/'restored_H080_soft_sync90_embedded_material_source.json',
         dict(original_archive=reg['archive'],original_report=pair,x=x,d=d,operator=result['operator'],
              members=members))


def run(a):
    p=physical.signed([str(a.plan),a.plan_sha256])
    for path,sig in p['operators']+[p['search_method']]:
        check(digest(BASE/path)==sig,'Different registered physical implementation '+path)
    doc=physical.signed(p['received']);req=physical.signed(p['original_plan'])
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    restore=native_method(BASE/p['search_method'][0],'restore',[
            ("'fields','surface_search'","'fields','surface_search','material_fields'"),
            ('reg[\'entry\']==digest(__file__)','reg[\'entry\']==digest(HERE)'),
            ("            common.extract(z,a.out,name,ref['sha256'])",
             "            common.extract(z,a.out,name,ref['sha256'])\n        restore_embedded_source(a,p,reg,z)")],{})
    restore(a,p)
    replay=copy(a);replay.plan=BASE/p['original_plan'][0];replay.plan_sha256=p['original_plan'][1]
    def enter(_a,case,ctrl,make,prior_x,prior_d,obs,prior_g,origin,contract,guard,unused):
        check(case==req and raw(prior_x)==req['x'] and raw(prior_d)==req['d'] and
              req['operator']==p['operator'],'Different original 90-degree physical source')
        return next_space(a,p,doc,req,ctrl,make,origin,contract,guard)
    with patch.object(physical,'after',enter):
        return physical.run(replay)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out'):cli.add_argument('--'+key,required=True,type=Path)
    cli.add_argument('--plan-sha256',required=True)
    cli.add_argument('--resume',type=Path);cli.add_argument('--resume-sha256')
    cli.add_argument('--tile-rings',type=int,default=4);cli.add_argument('--minutes',type=float,default=270.)
    cli.add_argument('--kernel-cache-mib',type=float,default=0.)
    args=cli.parse_args()
    try:raise SystemExit(run(args))
    except Exception as exc:
        save(args.out/'failed_H080_soft_sync90_measured_surface_curvature.json',
             dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-6000:]))
        raise
