"""Bound the area over the complete JT54 movie using its time-polynomial physical Gram error."""
from collections import Counter
from functools import lru_cache
from math import comb
from pathlib import Path
import importlib.util
import json
import os
import sys

from flint import arb as A, arb_mat as Matrix, arb_poly as Poly

ONE=A(1)
ZERO=A(0)


def bisect_bernstein(row):
    left, right = [], []
    current = row
    while current:
        left.append(current[0])
        right.append(current[-1])
        current = [(x+y)*A(0.5) for x,y in zip(current,current[1:])]
    return left, right[::-1]


def positive(row):
    a,b,c=row
    return a>0 and a*c-b*b>0


@lru_cache(maxsize=50000)
def radial_moments(degree, level, address):
    left=A(address)/(2**level)
    right=A(address+1)/(2**level)
    moments=[(right**(i+1)-left**(i+1))/(i+1) for i in range(degree+2)]
    result=[]
    for i in range(degree+1):
        coefficients=[comb(degree,i)*comb(degree-i,k)*(-1)**k for k in range(degree-i+1)]
        result.append(tuple(sum(c*moments[i+k+j] for k,c in enumerate(coefficients)) for j in (0,1)))
    return result


@lru_cache(maxsize=50000)
def angle_moments(degree, level, address):
    left=-ONE+A(2*address)/(2**level)
    right=-ONE+A(2*address+2)/(2**level)
    return [(right**(i+1)-left**(i+1))/(i+1) for i in range(degree+1)]


def build_weights(W, degree, lower, upper, polar):
    # Radial Bernstein coordinates run from 0 to 1; the angular Taylor coordinate runs from -1 to 1.
    weights=[[[[ZERO for _ in range(degree+1)] for _ in range(2)] for _ in row] for row in W]
    leaves=0
    spread_integral=ZERO

    def bounds(rows, angle):
        answer=[]
        for row in rows:
            values=[p(angle) for p in row]
            box=values[0]
            for v in values[1:]:
                box=box.union(v)
            answer.append(box)
        return answer

    def visit(rows,rad_level,rad_address,ang_level,ang_address):
        nonlocal leaves,spread_integral
        left=-ONE+A(2*ang_address)/(2**ang_level)
        right=-ONE+A(2*(ang_address+1))/(2**ang_level)
        center=(left+right)/2
        W0=[sum(comb(len(row)-1,i)*p(center) for i,p in enumerate(row))/(2**(len(row)-1)) for row in rows]
        W0=[v.mid() for v in W0]
        if not positive(W0):
            raise ArithmeticError("nonpositive nominal material weight")

        a,b,c=W0
        det0=a*c-b*b
        det_root=det0.sqrt()

        def spectral_spread(box):
            # B0 = sqrt(det W0) inv(W0). In a Cholesky frame of B0 the
            # spread of W is hypot(U, 2V), including on a wide interval.
            dA,dB,dC=[entry-base for entry,base in zip(box,W0)]
            U=(c*dA-2*b*dB+(b*b-det0)*dC/c)/det_root
            V=dB-b*dC/c
            Umax=abs(U).upper()
            Vmax=abs(V).upper()
            return (Umax**2+4*Vmax**2).sqrt().upper()

        spread=spectral_spread(bounds(rows,left.union(right)))
        if not spread<A(".069")*det_root and rad_level+ang_level<11:
            mid_spread=spectral_spread(bounds(rows,center))
            split_radial=(rad_level<2 or
                          (ang_level>=3 and mid_spread>spread*A(".45")))
            if split_radial:
                halves=[bisect_bernstein(row) for row in rows]
                for side in range(2):
                    visit([pair[side] for pair in halves],rad_level+1,2*rad_address+side,ang_level,ang_address)
            else:
                for side in range(2):
                    visit(rows,rad_level,rad_address,ang_level+1,2*ang_address+side)
            return
        leaves+=1
        first=A(rad_address)/(2**rad_level)
        last=A(rad_address+1)/(2**rad_level)
        density=lower+(upper-lower)*(first+last)/2 if polar else ONE
        spread_integral+=spread*(last-first)*(right-left)*density
        B=[c/det_root,-2*b/det_root,a/det_root]
        angular=angle_moments(degree,ang_level,ang_address)
        left_half=ang_address<2**(ang_level-1)
        for m,(row,coef) in enumerate(zip(W,B)):
            radial=radial_moments(len(row)-1,rad_level,rad_address)
            if coef == 0:
                continue
            for k,vm in enumerate(angular):
                # Splitting the two angle signs retains the interval Taylor tail.
                negative=bool(left_half and k%2)
                side=int(negative)
                for i,(r0,r1) in enumerate(radial):
                    rw=lower*r0+(upper-lower)*r1 if polar else r0
                    v=coef*vm*rw
                    # The sign split must also include changes of the off-diagonal spatial weight.
                    if coef>0:
                        weights[m][i][side][k]+=v
                    elif coef<0:
                        weights[m][i][1-side][k]+=v
                    else:
                        weights[m][i][0][k]+=v.union(ZERO)
                        weights[m][i][1][k]+=v.union(ZERO)

    visit(W,0,0,1,0)
    visit(W,0,0,1,1)
    return [[[Poly(pos[::-1]),Poly(neg[::-1])] for pos,neg in row] for row in weights],leaves,spread_integral


def apply_weights(weights,H,degree):
    result=[]
    for k in range(7):
        moment=ZERO
        for m in range(3):
            row=H[3*k+m]
            if len(weights[m])!=len(row):
                raise ValueError("inconsistent radial degree")
            for poly,(pos,neg) in zip(row,weights[m]):
                if len(poly)>degree+1:
                    raise ValueError("insufficient angular degree")
                moment+=(poly*pos)[degree]+(poly*neg)[degree]
        result.append(moment)
    return result


def physical_patch(jt,section,destination):
    cfg=jt.cfg
    start,end=cfg['first'],cfg['last']
    mesh=cfg['mesh']
    fraction=A(str(cfg['fraction']))
    refw=[fraction*(ONE/2 if i in (0,18) else ONE)/18+(1-fraction if i==9 else ZERO) for i in range(19)]
    sums=[[ZERO]*7 for _ in range(start,end)]
    stats=Counter()
    spread_total=ZERO
    degree=2*cfg['order']+2
    for j in range(section,cfg['quadrant'],4):
        # Same physical raw positions, angle polynomials, radial basis, and not-a-knot displacement as the JT54 proof.
        raw=[(C*model[1][j]).tolist() for C,model in zip(jt.coeff,jt.models)]
        W=[]
        kernels=[]
        for k in range(len(mesh)-1):
            last=k+2==len(mesh)
            G=[jt.make_field(M,k,cfg,last)[1] for M in raw]
            block=[[sum(w*g[l][r] for w,g in zip(refw,G)) for r in range(len(G[0][l]))] for l in range(3)]
            W.append(block)
            kernel,count,spread=build_weights(block,degree,1-mesh[k],1-mesh[k+1],last)
            spread_total+=(mesh[k+1]-mesh[k])*spread
            kernels.append(kernel)
            stats['weight_subrectangles']+=count
        angular,corrections=jt.layers[0]
        nt=cfg['quadrant']
        idx=j*angular//nt
        knots=[A(z)/angular for z in range(-3,angular+4)]
        local=Poly([A(2*j+1)/(2*nt),ONE/(2*nt)])
        waves=jt.basis3(local,knots,idx)
        lift=Matrix([[waves[idx+r][z] for z in range(4)] for r in range(4)])
        table=Matrix([[z for row in M for z in row] for M in raw])
        base=(jt.physical*table).tolist()
        width=cfg['order']+1

        def generate(i):
            flat=base[i-3*start]
            panel=[flat[r:r+width] for r in range(0,len(flat),width)]
            for row,added in zip(panel,(corrections[i][idx]*lift).tolist()):
                for n,val in enumerate(added):
                    row[n]+=val
            return [jt.make_field(panel,k,cfg,k+2==len(mesh),i%3==0) for k in range(len(mesh)-1)]

        current=generate(3*start)
        for span in range(start,end):
            controls=[current]+[generate(3*span+i) for i in (1,2,3)]
            for k in range(len(mesh)-1):
                F=[s[k][0] for s in controls]
                H=jt.bridgegram(F,W[k],current[k][1],controls[3][k][1])
                moment=apply_weights(kernels[k],H,degree)
                for n,val in enumerate(moment):
                    sums[span-start][n]+=(mesh[k+1]-mesh[k])*val
            current=controls[-1]
        stats['angles']+=1
        if j%12==section:
            print("VERIFIED MATERIAL ENERGY PANEL",section,j,start,end,dict(stats),flush=True)
    dest=destination/f'energy-section-{section}.json'
    dest.write_text(json.dumps(dict(first=start,last=end,angles=stats['angles'],cover=stats['weight_subrectangles'],
                                    spread_upper=str(spread_total.upper()),
                                    moment=[[str(x) for x in row] for row in sums]),indent=2))
    jt.jobs_out.put((section,stats,[]))


def run(options,root,out):
    task=options['joint_time_sections']['joint_area_energy']
    cfg=json.loads((root/'joint-area-energy-controls.json').read_text())
    if [cfg['sources'][0]['sha'],cfg['sources'][1]['sha']] != [
        '9f21c3441e6174a1c6d46c9ae5f32be4f1de24abe23c791445a54b2edb08e0b8',
        '90a4a9579dbff823814138fed2141abf775858b41328a910ca4a2da1c47032ef']:
        raise ValueError("wrong physical source")
    cfg['sources'][1]['input']='tangent-0.npz'
    cfg['quadrant']=int(task['quadrant'])
    cfg['order']=int(task['order'])
    assert cfg['nt']==54 and cfg['limit']==.000457 and cfg['quadrant']%60==0
    module_spec=importlib.util.spec_from_file_location('physical_jt54_area_energy',root/'joint-time-certified-source.py')
    jt=importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(jt)
    jt.kernel=lambda:None  # The complete relative tensor bound is an input to this scalar calculation.
    original=Path.cwd()
    out=out.resolve()
    root=root.resolve()
    try:
        os.chdir(root)
        for first,last in task['parts']:
            destination=out/f'physical-spans-{first}-{last}'
            destination.mkdir(parents=True,exist_ok=True)
            cfg.update(first=first,last=last)
            control=root/f'jt-energy-{first}-{last}.json'
            control.write_text(json.dumps(cfg))
            jt.process=lambda section,left,right:physical_patch(jt,section,destination)
            sys.argv=[str(root/'joint-time-certified-source.py'),str(control),str(destination)]
            jt.main()
            scale=jt.exact(__import__('numpy').load(cfg['sources'][0]['input'],allow_pickle=False)['x'][0]).exp()
            physical=4*scale**2*jt.cfg['L']*jt.cfg['C']*jt.cfg['h']
            sections=[json.loads((destination/f'energy-section-{i}.json').read_text()) for i in range(4)]
            assert sum(s['angles'] for s in sections)==cfg['quadrant']
            spread_bound=(physical*sum(A(s['spread_upper']) for s in sections)).upper()
            (destination/'scaled-spread-upper.txt').write_text(str(spread_bound))
            result=[[physical*sum(A(s['moment'][j][i]) for s in sections) for i in range(7)]
                    for j in range(last-first)]
            (destination/'scaled-energy-controls.json').write_text(json.dumps([[str(v) for v in row] for row in result],indent=2))
    finally:
        os.chdir(original)

    if sorted(k for first,last in task['parts'] for k in range(first,last))!=list(range(54)):
        return
    rows=[]
    for first,last in sorted(task['parts']):
        f=out/f'physical-spans-{first}-{last}'/'scaled-energy-controls.json'
        rows.extend([[A(x) for x in row] for row in json.loads(f.read_text())])
    initial=rows[0][0]
    def temporal_bounds(row,depth):
        if depth==0:
            box=row[0]
            for x in row[1:]:
                box=box.union(x)
            return box
        a,b=bisect_bernstein(row)
        return temporal_bounds(a,depth-1).union(temporal_bounds(b,depth-1))
    lo=temporal_bounds(rows[0],3)
    for row in rows[1:]:
        lo=lo.union(temporal_bounds(row,3))
    # Each frozen conductivity can differ on any cell. Charge the actual
    # entire integral of its spectral spread, once for each of the two times.
    spread_bound=max(A((out/f'physical-spans-{first}-{last}'/'scaled-spread-upper.txt').read_text()).upper()
                     for first,last in task['parts'])
    e=A(".000457")
    initial_area=A("[23.548822658 +/- 8.98e-10]")
    AW=initial_area.upper()/(1-e)
    gap=AW*e**2/(2*(1-e))
    total=lo-initial+A(0,1)*(2*e*spread_bound+gap)
    Araw=initial_area+total
    normalized_min=(initial_area.lower()/Araw.upper()).sqrt()
    report=dict(all_raw_area=str(Araw),raw_area_change=str(total),static_weight_error=str(2*e*spread_bound),
      conductivity_spread_integral_upper=str(spread_bound),
      raw_normalized_tube_lower=str((A(".298832")*normalized_min).lower()),
      physical_input='JT54 full 108-span 457 ppm spatial tensor; 54 forward spans and exact complement symmetry')
    (out/'complete-jt54-area-window.json').write_text(json.dumps(report,indent=2))
    print('COMPLETE JT54 AREA FROM THE TRUE GRAM CONTROLS',json.dumps(report),flush=True)


def replay_short_areas(options, root, out):
    """Price all archived physical Gram differences against the exact middle parent."""
    import hashlib
    import subprocess
    import zipfile
    import numpy as np

    spec=options['short_movie_area']['replay']
    archive=root/'short-area-rows.zip'
    with archive.open('wb') as output:
        subprocess.run(['gh','api','repos/Rogerhu12/math-research-public/actions/artifacts/'+str(spec['id'])+'/zip'],
                       stdout=output,check=True)
    if hashlib.sha256(archive.read_bytes()).hexdigest()!=spec['sha256']:
        raise ValueError('wrong short energy archive')
    controls=json.loads((root/'controls.json').read_text())
    source=controls['sources'][0]
    path=root/source['input']
    if hashlib.sha256(path.read_bytes()).hexdigest()!=source['sha']:
        raise ValueError('wrong actual scale archive')
    num,den=float(np.load(path,allow_pickle=False)['x'][0]).as_integer_ratio()
    scale=(A(num)/den).exp()
    config=json.loads(subprocess.check_output(['git','show','2ae295ce22ee74aa7e5a85495323b78b65333fd9:topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json']))['rigorous']
    factor=4*scale**2*A(str(config['length']))*A(str(config['perimeter_scale']))*A.pi()/(4*config['quadrant'])
    anchors={0:A('[23.060870316 +/- 3.19e-10]'),2:A('[23.060903714 +/- 5.90e-10]'),
             4:A('[23.060893023 +/- 2.00e-10]'),6:A('[23.060863109 +/- 5.01e-10]'),
             9:A('[23.060853840 +/- 4.30e-10]'),11:A('[23.060859769 +/- 2.03e-10]'),
             14:A('[23.060848193 +/- 5.59e-10]'),16:A('[23.060858955 +/- 1.28e-10]'),
             18:A('[23.060866797 +/- 3.07e-10]')}
    e=A('.000161')
    def bound(row,depth):
        if depth:
            left,right=bisect_bernstein(row)
            return bound(left,depth-1).union(bound(right,depth-1))
        result=row[0]
        for term in row[1:]:
            result=result.union(term)
        return result
    window=anchors[0]
    bounds=[]
    with zipfile.ZipFile(archive) as data:
        for first in range(0,8,2):
            records=[]
            for j in range(4):
                suffix='actual-blocks-%d-%d/section-%d.json'%(first,first+2,j)
                names=[name for name in data.namelist() if name.endswith(suffix)]
                if len(names)!=1:
                    raise ValueError('missing or duplicate physical quarter')
                records.append(json.loads(data.read(names[0])))
            assert sum(z['angles'] for z in records)==config['quadrant']
            spread=(factor*sum(A(z['spread']) for z in records)).upper()
            assert spread<A('.586923')
            gap=anchors[18].upper()*e**2/(2*(1-e))
            for n,p in enumerate(range(first,first+2)):
                left,right=config['pairs'][p]
                rows=[[factor*sum(A(z['energy'][n][w][m]) for z in records) for m in range(7)] for w in range(4)]
                for w,row in enumerate(rows):
                    raw=bound(row,6)
                    # The stored bridge already subtracts W=G18 before spatial integration.
                    area=anchors[18]+raw+A(0,e*spread)+ZERO.union(-gap)
                    for anchor,energy in [(left,rows[0][0]),(right,rows[-1][-1])]:
                        area=area.intersection(anchors[anchor]+raw-energy+A(0,2*e*spread+gap))
                    bounds.append([p,w,str(area.lower()),str(area.upper())])
                    window=window.union(area)
    ratio=anchors[0]/window
    prices={str(r):str((A(r)*ratio.sqrt()).lower()) for r in ['.298648','.298655']}
    report=dict(count=len(bounds),bounds=bounds,change=[str((window-anchors[0]).lower()),str((window-anchors[0]).upper())],
                scale=[str(ratio.sqrt().lower()),str(ratio.sqrt().upper())],tube=prices,
                spectrum=[str(((1-e)*ratio).lower()),str(((1+e)*ratio).upper())])
    assert len(bounds)==32
    (out/'replayed-short-area.json').write_text(json.dumps(report,indent=2))
    print('REPLAY OF ALL TRUE SHORT AREAS',json.dumps(report),flush=True)


def run_short_movie(options, root, out):
    """Integrate the actual 32 forward short cubics, followed by their physical exchange."""
    if options['short_movie_area'].get('replay'):
        return replay_short_areas(options,root,out)
    import hashlib
    import subprocess
    import time
    import types
    import zipfile
    import numpy as np

    root=root.resolve()
    out=out.resolve()
    revision='2ae295ce22ee74aa7e5a85495323b78b65333fd9'
    prefix=revision+':topics/visible-flex-new-mechanism/'
    def frozen(path):
        return subprocess.check_output(['git','show',prefix+path]).decode()

    cfg=json.loads(frozen('computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json'))['rigorous']
    source=frozen('scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py')
    assert cfg['limit']==.000161 and cfg['order']==17 and cfg['quadrant']==240
    assert cfg['sources'][1]['sha']=='614038f44aca8fe6b670021bbe94e1c11a74f5561c396517e326ef49c28d8d1e'
    repo='repos/Rogerhu12/math-research-public/actions/artifacts/'
    def restore(number,digest,files):
        archive=root/f'{number}.zip'
        for delay in (0,60,180,420,900):
            if delay:
                time.sleep(delay)
            with archive.open('wb') as f:
                command=subprocess.run(['gh','api',repo+str(number)+'/zip'],stdout=f)
            if command.returncode==0:
                break
        command.check_returncode()
        assert hashlib.sha256(archive.read_bytes()).hexdigest()==digest
        with zipfile.ZipFile(archive) as data:
            for file in files:
                matches=[name for name in data.namelist() if Path(name).name==Path(file).name]
                assert len(matches)==1
                dest=root/file
                dest.parent.mkdir(parents=True,exist_ok=True)
                dest.write_bytes(data.read(matches[0]))
    restore(16611555276,'5d7100df2503b853b3180d8feacbe20504fc678f218cc7e4b1054c09da853fb6',[f'port-{i}.npz' for i in range(8)])
    restore(16619333440,'3333b3aa54d91bd271804064e4bac09fb368306274a1f5eb7440bd337c95a633',[f'quarters-{i}.npz' for i in range(8)])
    restore(16622131412,'a8d11ffbabd1fce24ea5c53b3ce4e3d02ffb09e4345b115c36d2f8d4c8ef148c',[f'short-{i}.npz' for i in range(1,8)])
    restore(16641631773,'b134f35e590c1a7a48f923e58e13cacd2b222013c042a60613173f181d2f2508',['reports/ports-repaired.npz'])
    repair=root/'reports/ports-repaired.npz'
    assert hashlib.sha256(repair.read_bytes()).hexdigest()=='ff044b86e967f652aea54e2f1e19594ab9dd5d8effc1dd811831e72f310c4a5c'
    def replace(old,new):
        nonlocal source
        assert source.count(old)==1,old
        source=source.replace(old,new)
    # All seven remaining blocks keep their own unchanged short arrays. Only the
    # first block had a focal repair. Each row is checked by its own member hash.
    replace('from cvxopt import matrix,spmatrix,cholmod','# Floating-point optimizers are never called by this fixed-control replay.')
    replace('                    assert l==0\n                    data=read("reports/ports-repaired.npz",cfg["shortfiles"][l])',
            '                    data=read("reports/ports-repaired.npz" if l==0 else "short-%d.npz"%l,cfg["shortfiles"][l])')
    replace('    for j in range(section,cfg["quadrant"],4):\n        def fields',
            '    sums=[[[zero]*7 for _ in range(4)] for p in active]\n    spread_total=zero\n    degree=2*cfg["order"]+2\n    for j in range(section,cfg["quadrant"],4):\n        def fields')
    replace('        if 0 in posed:\n            for k,(X,w) in enumerate(posed[0]):radius(X,k,stats)',
            '        kernels=[]\n        for k,(_,W) in enumerate(posed[18]):\n            weights,leaves,spread=make_weights(W,degree,one-d[k],one-d[k+1],k+2==len(d))\n            kernels.append(weights)\n            spread_total+=(d[k+1]-d[k])*spread\n            stats["weight_boxes"]+=leaves')
    replace('                    why=capsule(F,W,H,one-d[k],one-d[k+1],k+2==len(d),stats)\n                    if why:\n                        fails.append([j,p,k,w]+why)\n                        if len(fails)<=2:log("FIRST_FAILURE",example=fails[-1])',
            '                    for n,v in enumerate(integrate(kernels[k],H,degree)):\n                        sums[key][w][n]+=(d[k+1]-d[k])*v')
    replace('    jobs_out.put((section,stats,fails))','    (where/f"section-{section}.json").write_text(json.dumps(dict(angles=stats["angles"],spread=str(spread_total.upper()),energy=[[[str(z) for z in row] for row in block] for block in sums])))\n    jobs_out.put((section,stats,fails))')
    jt=types.ModuleType('frozen_short_positions')
    exec(compile(source,'frozen_short_positions.py','exec'),jt.__dict__)
    jt.kernel=lambda:None
    jt.make_weights=build_weights
    jt.integrate=apply_weights
    e=A('.000161')
    anchor={i:A(value) for i,value in [
        (0,'[23.060870316 +/- 3.19e-10]'),(2,'[23.060903714 +/- 5.90e-10]'),
        (4,'[23.060893023 +/- 2.00e-10]'),(6,'[23.060863109 +/- 5.01e-10]'),
        (9,'[23.060853840 +/- 4.30e-10]'),(11,'[23.060859769 +/- 2.03e-10]'),
        (14,'[23.060848193 +/- 5.59e-10]'),(16,'[23.060858955 +/- 1.28e-10]'),
        (18,'[23.060866797 +/- 3.07e-10]')]}
    fixed_area=anchor[18]
    def time_bound(row,depth=3):
        if depth:
            a,b=bisect_bernstein(row)
            return time_bound(a,depth-1).union(time_bound(b,depth-1))
        box=row[0]
        for entry in row[1:]:
            box=box.union(entry)
        return box
    origin=Path.cwd()
    previous_argv=sys.argv
    all_bounds={}
    try:
        os.chdir(root)
        for first,last in options['short_movie_area']['parts']:
            dest=out/f'actual-blocks-{first}-{last}'
            dest.mkdir(exist_ok=True)
            (dest/'ports-repaired.npz').write_bytes(repair.read_bytes())
            jt.where=dest
            cfg.update(first=first,last=last)
            control=root/'short-area-controls.json'
            control.write_text(json.dumps(dict(rigorous=cfg)))
            sys.argv=['frozen_short_positions.py',str(control),str(dest)]
            jt.main()
            scale=jt.exact(np.load(cfg['sources'][0]['input'],allow_pickle=False)['x'][0]).exp()
            factor=4*scale**2*jt.cfg['L']*jt.cfg['C']*jt.cfg['h']
            records=[json.loads((dest/f'section-{i}.json').read_text()) for i in range(4)]
            assert sum(z['angles'] for z in records)==cfg['quadrant']
            spread=(factor*sum(A(z['spread']) for z in records)).upper()
            gap=fixed_area.upper()*e**2/(2*(1-e))
            budget=(2*e*spread+gap).upper()
            target_budget=(e*spread+gap).upper()
            for n,p in enumerate(range(first,last)):
                assert p not in all_bounds
                left,right=cfg['pairs'][p]
                rows=[[factor*sum(A(z['energy'][n][w][m]) for z in records) for m in range(7)] for w in range(4)]
                span_bounds=[]
                for row in rows:
                    raw=time_bound(row)
                    from_left=anchor[left]+(raw-rows[0][0])+A(0,budget)
                    from_right=anchor[right]+(raw-rows[-1][-1])+A(0,budget)
                    from_target=fixed_area+raw+A(0,target_budget)
                    span_bounds.append(from_left.intersection(from_right).intersection(from_target))
                all_bounds[p]=[str(v) for v in span_bounds]
                print('TRUE SHORT CUBICS',p,left,right,all_bounds[p],str(spread),flush=True)
    finally:
        os.chdir(origin)
        sys.argv=previous_argv
    report=dict(area_by_parent=all_bounds,physical_radius='.298648',comparison='.000161')
    if sorted(all_bounds)==list(range(8)):
        window=anchor[0]
        for block in all_bounds.values():
            for result in block:
                window=window.union(A(result))
        multiplier=anchor[0]/window
        report.update(raw_area=str(window),raw_change=str(window-anchor[0]),
            exact_area_minimum_tube=str((A('.298648')*multiplier.sqrt()).lower()),
            exact_area_spectrum=str((1-e)*multiplier.lower())+' through '+str((1+e)*multiplier.upper()))
    (out/'actual-short-cubic-area.json').write_text(json.dumps(report,indent=2))
    print('ALL SUPPLIED TRUE SHORT CUBICS',json.dumps(report),flush=True)
