"""Original paired-work arithmetic in the saved H080 sync657 allowed basis.

The natural reference is unavailable and is recorded as null. The actual saved
W, physical A and source owner are checked separately from a proposal matrix.

This module does not choose a source order, proposal, radius, frame or accepted
step.  A future caller must register its actual source epoch and endpoints.
All checkpoints are new owner-addressed files.  Existing endpoint energies
and gradients are never treated as evidence of a two-point material work.
"""
import ast
import importlib
import inspect
import json
from copy import copy
from hashlib import sha256
from math import fsum
from pathlib import Path
from textwrap import dedent
from types import MethodType, SimpleNamespace

import numpy as np

HERE=Path(__file__).resolve()
BASE=HERE.parent.parent
SCHEMA='q151-H080-sync657-saved-basis-paired-work-v1'
STREAM=['scripts/contact_parent_stream_rule_4f20805d.py',
        '20f6f365554c5360b4ee05ef6de8e1f6ef405e4f075c240bdc77de9bc9c8bd4e']
PANELS=['scripts/contact_positive_two_dimensional_material_quadrature_on_local_shoulder_windows_4f20805d.py',
        'ddbf3d11708d1198ed9873b40fd5e3705af23bb41cf28c72e5937fb3f20d632b']
ROWS=['scripts/contact_H040_six_window_angular_panel_source_integrals_4f20805d.py',
      '5a7660aa7e91bcac7e6c5062c51d8210fe158516c95eb51d2e660c2d52659d82']
TENSOR=['scripts/contact_H060_fixed_free80_paired_material_differences_after_three_measured_8192_trials_4f20805d.py',
        '9012c6ed0871d467670c2100ae6b7cf89d668409588bd79196f0e4d63300f2b8']
MOVING_CENTERS=['scripts/contact_H020_soft_free295_paired_material_work_and_measured_projected_residual_directions_4f20805d.py',
                '3867619f6faa00c34432fa9c00d5593217248a6e8088d895fd00849830c1d6d6']


def check(ok,message):
    if not ok:
        raise ValueError(message)


def raw(value):
    return sha256(np.ascontiguousarray(value).tobytes()).hexdigest()


def encoded(value):
    return json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False).encode()


def digest(value):
    return sha256(value).hexdigest()


def signed(ref):
    path=(BASE/ref[0]).resolve()
    check(path.is_relative_to(BASE) and digest(path.read_bytes())==ref[1],
          'Different original paired-work implementation')
    return path


def actual():
    return [HERE.relative_to(BASE).as_posix(),digest(HERE.read_bytes())]


def module(ref):
    path=signed(ref)
    value=importlib.import_module(path.stem)
    check(Path(value.__file__).resolve()==path and digest(path.read_bytes())==ref[1],
          'Different loaded paired-work implementation')
    return value


def function(source,name):
    nodes=[n for n in ast.parse(source).body if isinstance(n,ast.FunctionDef) and n.name==name]
    check(len(nodes)==1,'Different original function '+name)
    return ast.get_source_segment(source,nodes[0])


def replace(source,old,new):
    check(source.count(old)==1,'Different original paired-work source anchor: '+old)
    return source.replace(old,new)


def components():
    # Compile the original H020 components function, including its six exact
    # substitutions for two moving centers.  Its tensor is the signed H060
    # polarization; neither mathematical implementation is rewritten here.
    source=signed(MOVING_CENTERS).read_text(encoding='utf-8')
    namespace=dict(BASE=BASE,np=np,check=check,ast=ast,fsum=fsum,
                   previous=SimpleNamespace(reader=SimpleNamespace(digest=digest),replace=replace))
    exec(compile(function(source,'components'),str(signed(MOVING_CENTERS))+'::657_paired_components',
                 'exec'),namespace)
    tensor,unused,contact=namespace['components'](TENSOR)
    return tensor,contact


def add(work,value):
    # Original H020 compensated two-component update, in original traversal order.
    sums,error=work
    value=np.asarray(value,dtype=np.float64)
    check(value.shape==(2,) and np.isfinite(value).all(),'Nonfinite two-point material work')
    merged=sums+value
    error+=np.where(abs(sums)>=abs(value),(sums-merged)+value,(value-merged)+sums)
    sums[:]=merged


def value(work):
    return [fsum(work[:,i]) for i in range(2)]


def identity(ctrl,rule,parent_x,parent_d,trial_x,trial_d,source_epoch):
    check(isinstance(source_epoch,dict) and source_epoch,
          'Missing explicit new paired-work source epoch')
    check(parent_x.shape==trial_x.shape==(657,) and parent_d.shape==trial_d.shape==(2,) and
          ctrl.W.shape==(657,650) and ctrl.A.shape==(7,657) and ctrl.soft and
          all(np.isfinite(a).all() for a in (parent_x,parent_d,trial_x,trial_d)),
          'Different physical or allowed endpoint coordinates')
    check(ctrl.shell._reference is None,'A natural reference must not be substituted into this saved-basis epoch')
    stream=rule.stream
    check(stream.size==657 and len(stream.schedule)==2218,
          'Different registered uniform material traversal')
    schedule=[[chart,side,raw(q),raw(w)] for chart,side,q,w in stream.schedule]
    return json.loads(encoded(dict(schema=SCHEMA,entry=actual(),source_epoch=source_epoch,
        parent=[raw(parent_x),raw(parent_d)],trial=[raw(trial_x),raw(trial_d)],
        operator=ctrl.operator_identity,W=raw(ctrl.W),A=raw(ctrl.A),H0=None,
        h_mm=float(ctrl.shell.h),angle_rad=float(ctrl.theta),source=stream.rule,
        contact=contact_owner(ctrl,parent_x,parent_d,trial_x,trial_d),
        uniform_tiles=len(schedule),schedule_sha256=digest(encoded(schedule)),u=raw(stream.u),
        implementations=dict(stream=STREAM,rectangles=PANELS,rows=ROWS,
                             tensor=TENSOR,two_moving_centers=MOVING_CENTERS))))


def root_folder(directory,owner):
    folder=Path(directory)/'paired_material_source'/digest(encoded(owner))
    folder.mkdir(parents=True,exist_ok=True)
    return folder


def reference(path,root):
    path=Path(path).resolve();root=Path(root).resolve()
    check(path.is_relative_to(root),'Escaping paired checkpoint path')
    data=path.read_bytes()
    return dict(path=path.relative_to(root).as_posix(),bytes=len(data),sha256=digest(data))


def uniform_pair(directory,ctrl,rule,parent_x,parent_d,trial_x,trial_d,source_epoch,guard):
    """Evaluate a new trial on the original uniform nodes and save real paired work.

    The scalar evaluator's original energy, gradient, extrema and addition
    order are retained.  Each completed tile and its paired work are committed
    in one NPZ.  There is no fallback to an old endpoint-only checkpoint.
    """
    check(callable(guard),'Missing explicit paired-uniform budget guard')
    kernel=module(STREAM)
    check(getattr(rule.stream.evaluate,'__func__',None) is kernel.StreamedShell.evaluate,
          'Uniform paired source must start at the original scalar evaluator')
    tensor,unused=components()
    owner=identity(ctrl,rule,parent_x,parent_d,trial_x,trial_d,source_epoch)
    folder=root_folder(directory,owner)
    path=folder/'uniform_paired_tiles.npz'
    work=np.zeros((2,2))
    completed=0
    restored=0

    def begin(x):
        nonlocal work,completed,restored
        check(raw(x)==owner['trial'][0],'Different new paired trial')
        if not path.exists():
            return 0,0.,0.,np.zeros_like(x),np.inf,np.array([[np.inf,-np.inf]]*3)
        with np.load(path,allow_pickle=False) as saved:
            check(set(saved.files)=={'metadata','sums','gradient','peaks','work'},
                  'Incomplete new paired uniform checkpoint')
            meta=json.loads(saved['metadata'].item())
            sums,gradient,peaks,prior_work=[saved[k].copy() for k in ('sums','gradient','peaks','work')]
        n=meta['next_tile']
        check(meta['owner']==owner and type(n) is int and 0<n<=owner['uniform_tiles'] and
              meta['payload']==[raw(a) for a in (sums,gradient,peaks,prior_work)] and
              sums.shape==(3,) and gradient.shape==(657,) and peaks.shape==(3,2) and
              prior_work.shape==(2,2) and gradient.dtype==trial_x.dtype and
              prior_work.dtype==np.dtype('float64') and
              all(np.isfinite(a).all() for a in (sums,gradient,peaks,prior_work)) and
              sums[2]>0 and np.all(peaks[:,0]<=peaks[:,1]),
              'Different new paired uniform owner or payload')
        work=prior_work
        restored=completed=n
        return n,float(sums[0]),float(sums[1]),gradient,float(sums[2]),peaks

    def write(n,um,ub,gradient,area,peaks):
        nonlocal completed
        sums=np.array([um,ub,area])
        meta=dict(owner=owner,next_tile=n,payload=[raw(a) for a in (sums,gradient,peaks,work)])
        tmp=path.with_suffix('.tmp')
        with tmp.open('wb') as output:
            np.savez(output,metadata=np.array(encoded(meta).decode()),
                     sums=sums,gradient=gradient,peaks=peaks,work=work)
        tmp.replace(path)
        completed=n

    source=dedent(inspect.getsource(kernel.StreamedShell.evaluate))
    source=replace(source,
        '    um=ub=0.\n    grad=np.zeros_like(x)\n    area=np.inf\n'
        '    peaks=np.array([[np.inf,-np.inf]]*3)\n    for i in range(len(self.schedule)):',
        '    cursor,um,ub,grad,area,peaks=begin(x)\n    for i in range(cursor,len(self.schedule)):')
    source=replace(source,'        calculated=block.forms_at(y)',
        '        calculated=block.forms_at(y)\n'
        '        paired_add(block,y,calculated,x)')
    source=replace(source,'        area=min(area,float(np.min(j/ref_area)))',
        '        area=min(area,float(np.min(j/ref_area)))\n'
        '        write(i+1,um,ub,grad,area,peaks)')

    def paired_add(block,y,current,x):
        change=block.basis.apply(x-parent_x)
        add(work,tensor(block,y,current,change))

    namespace=dict(kernel.StreamedShell.evaluate.__globals__,
                   begin=begin,write=write,paired_add=paired_add)
    exec(compile(source,str(HERE)+'::new_uniform_pair','exec'),namespace)
    stream=copy(rule.stream)
    previous_guard=stream.guard
    def paired_guard():
        previous_guard()
        if guard is not previous_guard:
            guard()
    stream.guard=paired_guard
    stream.evaluate=MethodType(namespace['evaluate'],stream)
    energy,gradient,fields=stream.evaluate(trial_x)
    check(completed==owner['uniform_tiles'],'Incomplete uniform paired traversal')
    rule.bind_signed(trial_x,energy,gradient,fields)
    return dict(owner=owner,checkpoint=reference(path,directory),done=completed,restored=restored,
                fields=fields,gradient=gradient,work_Nmm=value(work),
                work_accumulator=work.copy(),work_payload_sha256=raw(work))


def paired_row_function(parent_x,tensor):
    source=signed(ROWS).read_text(encoding='utf-8')
    original=module(ROWS)
    source=function(source,'row_integrals')
    source=replace(source,'    y=block.jets(x);current=block.forms_at(y)',
        '    y=block.jets(x);current=block.forms_at(y)\n'
        '    change=block.basis.apply(x-parent_x)')
    source=replace(source,'    energies=[];gradients=[]',
        '    energies=[];gradients=[];works=[]')
    source=replace(source,'        full,g=block.energy_gradient(x)',
        '        full,g=block.energy_gradient(x)\n'
        '        works.append(tensor(block,y,current,change))')
    source=replace(source,'    return np.asarray(energies),np.asarray(gradients),ratio',
        '    return np.asarray(energies),np.asarray(gradients),ratio,np.asarray(works)')
    namespace=dict(original.row_integrals.__globals__,parent_x=parent_x,tensor=tensor)
    exec(compile(source,str(HERE)+'::new_positive_row_pair','exec'),namespace)
    return namespace['row_integrals']


def rectangle_pair(directory,ctrl,rule,parent_x,parent_d,trial_x,trial_d,
                   base,base_gradient,sites,guard,source_epoch,orders,uniform):
    """Add paired work to the same original 95-span positive rectangle traversal.

    orders is supplied only by a later actual-source binding.  The original
    two-rule geometry, quadrature mass checks, witness checks and trial
    endpoint gradients stay in place.  No old rectangle cursor is consumed.
    """
    check(isinstance(orders,(tuple,list)) and len(orders)==2 and
          all(type(n) is int and n>0 for n in orders) and orders[0]<orders[1],
          'Invalid explicitly bound adjacent source orders')
    owner=identity(ctrl,rule,parent_x,parent_d,trial_x,trial_d,source_epoch)
    check(uniform['owner']==owner and uniform['done']==owner['uniform_tiles'] and
          raw(base_gradient)==raw(uniform['gradient']) and
          all(base[k]==uniform['fields'][k] for k in ('membrane_J','bending_J','shell_J')),
          'Different complete paired uniform source')
    uniform_work=np.asarray(uniform['work_accumulator'])
    check(uniform_work.shape==(2,2) and uniform_work.dtype==np.dtype('float64') and
          np.isfinite(uniform_work).all() and raw(uniform_work)==uniform['work_payload_sha256'],
          'Different compensated paired uniform work')
    tensor,unused=components()
    row=paired_row_function(parent_x,tensor)
    panels=module(PANELS)
    source=function(signed(PANELS).read_text(encoding='utf-8'),'integrate')
    replacements=[
        ('        positive_quadratures,row_integrals,direct_midpoint_check)',
         '        positive_quadratures,direct_midpoint_check)'),
        ("    check(len(groups)>0,'No shoulder span contains the registered material supports')",
         "    check(len(groups)==95,'Different registered 95-span material support')"),
        ('    ab={n:np.polynomial.legendre.leggauss(n) for n in (4,8)}',
         '    ab={n:np.polynomial.legendre.leggauss(n) for n in paired_orders}'),
        ('    energy=np.zeros((3,2));gradient=np.zeros((3,len(x)));counters=np.zeros(5,dtype=np.int64)',
         '    energy=np.zeros((3,2));gradient=np.zeros((3,len(x)));counters=np.zeros(5,dtype=np.int64)\n'
         '    work=np.zeros((3,2,2))'),
        ('    key=json.dumps(dict(x=raw(x),d=raw(d),model=ctrl.operator_identity,rule=stream.rule,sites=sites,',
         '    key=json.dumps(dict(paired_owner=paired_owner,x=raw(x),d=raw(d),model=ctrl.operator_identity,rule=stream.rule,sites=sites,'),
        ('        H0=raw(ctrl.shell._reference),W=raw(ctrl.W),A=raw(ctrl.A),orders=[4,8],material_gradient=raw(base_gradient),',
         '        H0=None,W=raw(ctrl.W),A=raw(ctrl.A),orders=list(paired_orders),material_gradient=raw(base_gradient),'),
        ("            energy,gradient,counters=[v[k].copy() for k in ('energy','gradient','counters')]",
         "            check(set(v.files)=={'metadata','energy','gradient','counters','work'},'Incomplete paired rectangle checkpoint')\n"
         "            energy,gradient,counters,work=[v[k].copy() for k in ('energy','gradient','counters','work')]"),
        ("        check(m['field']==key and [raw(a) for a in (energy,gradient,counters)]==m['payload'] and",
         "        check(m['field']==key and [raw(a) for a in (energy,gradient,counters,work)]==m['payload'] and\n"
         "              work.shape==(3,2,2) and work.dtype==np.dtype('float64') and np.isfinite(work).all() and"),
        ('            e,g,ratio=row_integrals(stream,x,side,q,w,nodes,section)',
         '            e,g,ratio,pair=row_integrals(stream,x,side,q,w,nodes,section)'),
        ('            energy[0]+=e[0];gradient[0]+=g[0]',
         '            energy[0]+=e[0];gradient[0]+=g[0]\n'
         '            paired_add(work[0],pair[0])'),
        ('        for ri,n in enumerate((4,8),1):',
         '        for ri,n in enumerate(paired_orders,1):'),
        ('                e,g,ratio=row_integrals(stream,x,side,q,w,us,[groups_u[1]])',
         '                e,g,ratio,pair=row_integrals(stream,x,side,q,w,us,[groups_u[1]])'),
        ('                energy[ri]+=e[0];gradient[ri]+=g[0]',
         '                energy[ri]+=e[0];gradient[ri]+=g[0]\n'
         '                paired_add(work[ri],pair[0])'),
        ("        m=dict(field=key,done=ix+1,total=len(groups),payload=[raw(a) for a in (energy,gradient,counters)],",
         "        m=dict(field=key,done=ix+1,total=len(groups),payload=[raw(a) for a in (energy,gradient,counters,work)],"),
        ('            np.savez(f,metadata=np.array(json.dumps(m,allow_nan=False)),energy=energy,gradient=gradient,counters=counters)',
         '            np.savez(f,metadata=np.array(json.dumps(m,allow_nan=False)),energy=energy,gradient=gradient,counters=counters,work=work)'),
        ('    for ix,n in enumerate((4,8),1):',
         '    for ix,n in enumerate(paired_orders,1):'),
        ('    return dict(orders=rows,meridional_spans=len(groups),original_rectangle_nodes=int(counters[0]),',
         '    paired_capture(work,cursor)\n'
         '    return dict(orders=rows,meridional_spans=len(groups),original_rectangle_nodes=int(counters[0]),')]
    for old,new in replacements:
        source=replace(source,old,new)
    captured={}
    def capture(work,cursor):
        captured.update(work=work.copy(),cursor=reference(cursor,directory))
    namespace=dict(panels.integrate.__globals__,row_integrals=row,paired_owner=owner,
                   paired_orders=tuple(orders),paired_add=add,paired_capture=capture)
    exec(compile(source,str(HERE)+'::new_positive_rectangle_pairs','exec'),namespace)
    folder=root_folder(directory,owner)/('orders_'+'_'.join(map(str,orders)))
    data=namespace['integrate'](folder,ctrl,rule,trial_x,trial_d,base,base_gradient,sites,guard)
    check(data['meridional_spans']==95 and 'work' in captured,
          'Incomplete paired positive rectangle traversal')
    work=captured['work']
    terms={str(n):[[float(uniform_work[0,k]),float(uniform_work[1,k]),
                    -float(work[0,0,k]),-float(work[0,1,k]),
                    float(work[ix,0,k]),float(work[ix,1,k])]
                   for k in range(2)] for ix,n in enumerate(orders,1)}
    pieces={key:[fsum(component) for component in pair] for key,pair in terms.items()}
    return dict(owner=owner,orders=list(orders),endpoint_sources=data,
                checkpoint=captured['cursor'],work_payload_sha256=raw(work),
                original_rectangle_work_Nmm=value(work[0]),
                positive_rectangle_work_Nmm={str(n):value(work[ix]) for ix,n in enumerate(orders,1)},
                uniform_work_Nmm=uniform['work_Nmm'],shell_work_Nmm=pieces,
                shell_work_terms_Nmm=terms)


def contact_owner(ctrl,parent_x,parent_d,trial_x,trial_d):
    return dict(parent=[raw(parent_x),raw(parent_d)],trial=[raw(trial_x),raw(trial_d)],
                operator=ctrl.operator_identity,W=raw(ctrl.W),A=raw(ctrl.A),
                h_mm=float(ctrl.shell.h),angle_rad=float(ctrl.theta),
                spring_stiffness_N_per_mm=float(ctrl.stiffness),penalty=float(ctrl.p.penalty),
                sphere_radius=float(ctrl.cp.radius),rest_centers=raw(ctrl.cp.rest_centers))


def contact_and_springs(ctrl,parent_x,parent_d,trial_x,trial_d):
    """Use the original two-moving-center penalty and spring polarization."""
    unused,contact=components()
    change,endpoint=contact(ctrl,parent_x,trial_x,parent_d,trial_d)
    spring=float(.5*ctrl.stiffness*np.longdouble(trial_d-parent_d)@np.longdouble(trial_d+parent_d))
    check(np.isfinite([change,spring,*endpoint]).all(),'Nonfinite paired contact or spring work')
    return dict(owner=contact_owner(ctrl,parent_x,parent_d,trial_x,trial_d),
                contact_work_Nmm=change,spring_work_Nmm=spring,
                contact_endpoint_Nmm=endpoint,implementation=MOVING_CENTERS)


def total_work(rectangles,contact,selected_order):
    """Return component work, not an acceptance decision or an ordinary E difference."""
    key=str(selected_order)
    check(contact['owner']==rectangles['owner']['contact'],
          'Different paired shell, contact or spring endpoints')
    check(key in rectangles['shell_work_Nmm'],'Unbound paired source order')
    membrane,bending=rectangles['shell_work_Nmm'][key]
    contact_work=contact['contact_work_Nmm']
    spring=contact['spring_work_Nmm']
    return dict(source_owner=rectangles['owner'],order=selected_order,
                membrane_work_Nmm=membrane,bending_work_Nmm=bending,
                contact_work_Nmm=contact_work,spring_work_Nmm=spring,
                paired_work_Nmm=fsum([term for component in rectangles['shell_work_terms_Nmm'][key]
                                      for term in component]+[contact_work,spring]),
                ordinary_energy_difference_Nmm=None,
                acceptance_decided=False)
