"""Rebuild R445 once, check its ASCII facets, and advance its cooriented position family."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import threading
from types import SimpleNamespace

def load(name):
    s=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

M=load('3f95_short_waist_d2_prefix_meshes')
R=M.Parent
EXPECTED_FRAMES=[
    '7d50a5cd4abd99986c87eb3c3de206d2cce3664d7c44ec2fcf2bac65a27ca104',
    '405eae70646bc00301f9e935cd5f0e95d199886b045edf5ec5a45948cbdcfbb5',
    '91129d834a53ae353cb79a91818e223b813ea1bf844f48490c0e663284c73e1d']

def point(source,out,location,tag,bare):
    proof=load('3f95_short_waist_d2_finite_cooriented_cover')
    opts=SimpleNamespace(patch=location,band=out/'band',expected=bare,expected_band=R.BAND,expected_entity=tag)
    xs,ys,_,_=proof.read_graph(opts);G=proof.G
    target=proof.C.S.F.Bound(); bank=G.Nodes(256,40);best=[0.,0,'0',0]
    from fractions import Fraction as Q
    from numpy import argmax
    for j in (3,4,5):
        knots=xs[j-3];rows=ys[j-3]
        for k in range(1,100):
            t=knots[-1]*k/100
            if j==4 and Q(7,120)<t<Q(13,120):continue
            i=next(i for i,(l,r) in enumerate(zip(knots,knots[1:])) if l<=t<=r)
            l,r=knots[i:i+2];width=proof.rat(r-l);z=proof.rat((t-l)/(r-l))
            H=G.hermite(l,r,rows[i],rows[i+1])
            V0=[a*q/width for a,q in enumerate(H) if a]
            A0=[a*q/width for a,q in enumerate(V0) if a]
            p,v,a=(G.at(T,z) for T in (H,V0,A0))
            data=[[bank.eval(p,0)],[bank.eval(v,0)],[bank.eval(p,1)],
                  [bank.eval(a,0)],[bank.eval(v,1)],[bank.eval(p,2)]]
            _,V,U,*_=proof.graph_jets(data,proof.I(0),j,t,t)
            e,g,*_=proof.C.metric(target,j,t,t);e=proof.I(e.l,e.h);g=proof.I(g.l,g.h)
            a=proof.old.norm(V)/e-1;b=proof.old.dots(V,U)/(e*g).sqrt();d=proof.old.norm(U)/g-1
            op=((a+d).square().sqrt()+((a-d).square()+4*b.square()).sqrt())/2
            i=int(argmax(op.l))
            if float(op.l[i])>best[0]:best=[float(op.l[i]),j,str(t),i]
    print(json.dumps(dict(stage='certified-actual-graph-point',entity=tag,lower=best)),flush=True)
    return best[0]

def certify(source,out,fit,hist):
    from fractions import Fraction as Q
    first,last=hist[0],hist[-1]
    old=point(source,out,fit/'step-0',first['entity'],first['bare'])
    current=old if len(hist)==1 else point(source,out,fit/f"step-{last['accepted']}",last['entity'],last['bare'])
    goal=Q(2,10) if old<=current else Q(str(old))-Q(1,10**6)
    prev=None
    for i,(angle,div,depth) in enumerate([(2048,4,0),(4096,3,1),(8192,2,2),(16384,2,2),(24576,2,2),(32768,2,2)]):
        report=out/f'cooriented-cover-{i}.json'
        argv=[sys.executable,'-u',str(source/'3f95_short_waist_d2_finite_cooriented_cover.py'),
              str(fit/f"step-{last['accepted']}"),str(out/'band'),str(report),'--expected-entity',last['entity'],
              '--expected',last['bare'],'--expected-band',R.BAND,'--goal',str(goal),'--angles',str(angle),
              '--split',str(div),'--depth',str(depth)]
        if prev:argv+=['--resume',str(prev)]
        code=subprocess.run(argv,stdout=subprocess.DEVNULL).returncode
        if code not in (0,1) or not report.is_file():raise ArithmeticError(f'no closed frontier level {i}')
        row=json.loads(report.read_text())
        if (row['entity']!=last['entity'] or row['field']!=last['bare'] or row['band']!=R.BAND
            or row['parent_receipt']!=(M.G.digest(prev) if prev else None) or bool(code)!=bool(row['pending'])):
            raise ValueError('closed graph frontier identity')
        print(json.dumps(dict(stage='actual-graph-cover',entity=row['entity'],level=i,goal=str(goal),
              lower_parent=old,lower_current=current,paid=row['paid'],total=row['total'],tests=row['tests'],
              outstanding=len(row['pending']),extrema=row['extrema'],samples=row['pending'][:2],tube=row['r'],
              marked=row['marked_chord'],material=row['material_lower'],receipt=M.G.digest(report))),flush=True)
        if not row['pending']:
            if row['paid']!=row['total']:raise ArithmeticError('missing terminal mass')
            return True
        prev=report
    return False

def science(source,out):
    out.mkdir(exist_ok=True,parents=True)
    band=out/'band';patch=out/'child'
    subprocess.run(['node',str(source/'3f95_r262_d2_portable_margin_prefix.cjs'),str(band)],check=True)
    subprocess.run(['node','--max-old-space-size=5000',str(source/'3f95_short_waist_d2_prefix_finite_ancestors.cjs'),
                    str(band),str(out)],check=True)
    opts=SimpleNamespace(patch=patch,band=band,expected=M.CHILD,expected_band=R.BAND)
    xs,ys,_=M.C.read(opts)
    frames=M.meshes(xs,ys,M.C.P.packet(band,R.BAND),out/'meshes')
    if [f['sha256'] for f in frames]!=EXPECTED_FRAMES:
        raise ValueError('three actual old meshes have different bytes')
    verifier=load('3f95_short_waist_mesh_embedding')
    errors=[]
    for frame in frames:
        try:
            stats=verifier.verify(out/'meshes'/frame['file'])
            if stats['sha256']!=frame['sha256']:raise ArithmeticError('integer facet report identity')
            print(json.dumps(dict(stage='R445-exact-ASCII-facets',verified=stats)),flush=True)
        except (ArithmeticError,RuntimeError,ValueError,AssertionError) as exc:
            errors.append([frame['sha256'],repr(exc)])
            print(json.dumps(dict(stage='R445-exact-ASCII-facets-failure',field=M.CHILD,mesh=frame['sha256'],detail=repr(exc))),flush=True)
    fit=out/'positions';fit.mkdir(exist_ok=True)
    subprocess.run(['node','--max-old-space-size=6500',str(source/'3f95_short_waist_d2_finite_cooriented_positions.cjs'),
                    str(band),str(patch),str(fit),'8'],check=True)
    hist=json.loads((fit/'actual-position-records.json').read_text())
    for item in hist:
        j=item['accepted'];d=fit/f'step-{j}'
        for name,key in [('pva.f64le','bare'),('graph.json','entity'),('delta.f64le','delta')]:
            if hashlib.sha256((d/name).read_bytes()).hexdigest()!=item[key]:raise ValueError('final output identity')
    print(json.dumps(dict(stage='complete-cooriented-position-proof-input',parent=M.CHILD,
                          selected=hist[-1],accepted=len(hist)-1,mesh_failures=errors)),flush=True)
    complete=certify(source,out,fit,hist)
    if not complete:print(json.dumps({'stage':'graph-frontier-remains','levels':6}),flush=True)
    if errors:raise ArithmeticError('old mesh integer embedding failure, see exact field report above')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path);p.add_argument('--science',type=Path)
    p.add_argument('--out',type=Path,required=True);o=p.parse_args()
    if o.science is not None:science(o.science,o.out)
    else:
        job=R.Run(o.source,o.out)
        try:
            job.clone(job.pub,'https://github.com/Rogerhu12/math-research-public.git')
            job.clone(job.priv,'https://github.com/Rogerhu12/math-research.git')
            job.refresh();threading.Thread(target=job.watch,daemon=True).start()
            job.execute('recover-R445-and-advance-finite-cooriented-position',
                        [sys.executable,'-u',str(job.source/Path(__file__).name),'--science',str(o.source),
                         '--out',str(job.directory/'outputs')],report=False)
        finally:job.stop.set()
