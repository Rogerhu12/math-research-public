"""Audit the archived q151 reader smoke, contact traces, and selected contact footprints."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
from urllib.request import Request, urlopen
from zipfile import ZipFile


SOURCES = {
    'readers': ('46929352562', 'free-paths-checkpoint-reader-smoke', 15634206294,
                '4a71cb4fe4b395e1fb30674246eb8fd176af0e40fec4917519cbbc1fe5626010'),
    'geometry-fixed': ('46921753317', 'contact-h060-fixed-free-L1', 15627858159,
                       '70348308a9b5c5d74a4d16bb073f3ae476a55475383fb7ad1c674cdda885b625'),
    'geometry-compliant': ('46921753317', 'contact-h060-compliant-free-L1', 15629495708,
                           '16dc02d33494b58aee9f81233a3283c7df437eb00ebff7862eabd74dded02e7a'),
    'stagger-compliant': ('46921753317', 'contact-h060-compliant-free-L1', 15629495708,
                           '16dc02d33494b58aee9f81233a3283c7df437eb00ebff7862eabd74dded02e7a'),
}
INDICES = (0, 1, 3, 8, 9, 17, 36, 72)


def doc(path):
    return json.loads(path.read_bytes())


def digest(path):
    with path.open('rb') as f:
        import hashlib
        return hashlib.file_digest(f, 'sha256').hexdigest()


def require(value, message):
    if not value:
        raise ValueError(message)


def save(path, value):
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(value, indent=2, allow_nan=False) + '\n')
    tmp.replace(path)


def recover(args, scratch, audit):
    run_id, name, artifact, archive_hash = SOURCES[args.mode]
    directory = args.base/'results'/'runs'/run_id/('extension-1-'+name)
    receipt = directory/'run.json'
    r = doc(receipt)
    require((str(r['run_id']), r['case'], r['solver_step']) == (run_id, name, 'success'),
            'Incorrect source run or incomplete numerical job')
    archive_dir = args.archive_dir or scratch
    archive_dir.mkdir(exist_ok=True, parents=True)
    archive = archive_dir/(str(artifact)+'.zip')
    if not archive.is_file():
        downloader = args.base.parent/'scripts/resume_a1252693/recover_artifacts.py'
        subprocess.run([sys.executable, str(downloader), '--out', str(archive_dir), str(artifact)], check=True)
    require(digest(archive) == archive_hash, 'Archived source ZIP hash differs')
    # Read only the explicitly receipted files. These original arrays never enter --out.
    with ZipFile(archive) as z:
        extracted = scratch/'original'
        hashes = {}
        for name, entry in r['outputs'].items():
            target = (extracted/name).resolve()
            require(target.is_relative_to(extracted.resolve()), 'Invalid output member path')
            content = z.read(name)
            actual = sha256(content).hexdigest()
            require(actual == entry['sha256'] and len(content) == entry['bytes'],
                    'Output member hash or size differs: '+name)
            committed = directory/'output'/name
            if committed.is_file():
                require(digest(committed) == actual, 'Committed source differs: '+name)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(content)
            hashes[name] = actual
    audit.update(original_run=run_id, original_case=r['case'], original_source_commit=r['source_sha'],
                 original_receipt_file=str(receipt.relative_to(args.base)), original_receipt_sha256=digest(receipt),
                 artifact_id=artifact, archive_sha256=archive_hash, original_output_sha256=hashes)
    return extracted


def readers(args, source, run):
    amplitude, = source.glob('4f20805d-amplitude-*.json')
    cycle, = source.glob('4f20805d-cycle-*.json')
    original = doc(source/'free_paths_run.json')
    a, c = doc(amplitude), doc(cycle)
    require(original['exact_checkpoint_replay'] and a['restored_states'] == len(a['states']) == 3
            and c['restored_states'] == len(c['states']) == 6, 'Expected exact nine-state replay')
    # All three sampled reactions have equal sign even though the energy secant reverses.
    rows = sorted(a['states'], key=lambda r: r['C_over_C0'])
    require(all(r['amplitude_reaction_N'] > 0 for r in rows) and rows[1]['total_J'] > rows[2]['total_J'],
            'Stored sparse-amplitude hazard differs from the reference smoke')
    shared = ['--checkpoint-dir', source/'states', '--cache', args.cache, '--grid-dir', args.grid_dir]
    ex, pr, cp, cy = (args.out/n for n in ('extrema.json','profile.json','self-comparison.json','cycle-substeps.json'))
    run('amplitude_extrema', '--amplitude', amplitude, *shared, '--angles', '90', '--subdivisions', '2', '--out', ex)
    roots = [r for group in doc(ex)['groups'] for r in group['roots']]
    accepted = [r for r in roots if r['distinct_seed_agreement'] and r['section_positive']
                and r['radial_stiffness_sign_matches_sweep'] and r['absolute_force_fraction_of_bracket'] < .01]
    require({r['kind'] for r in accepted} == {'minimum','maximum'}, 'Unresolved hidden radial extremum')
    reference = args.base/'results/runs/46709564962/phase-fine/phase_summary_n512_g4.json'
    run('amplitude_profiles', '--amplitude', amplitude, '--cycle', cycle, '--phase-reference', reference,
        '--extrema', ex, '--out', pr)
    profiles = doc(pr)['profiles']
    barriers = [r['height_J'] for g in profiles for r in g['checked_interior_activation_barriers']]
    require(barriers and max(barriers)>0 and max(g['largest_uphill_J'] for g in profiles)>0,
            'Sparse smoke did not recover the expected positive energy climb')
    run('amplitude_compare', '--coarse', amplitude, '--fine', amplitude, '--out', cp)
    comparison = doc(cp)
    require(comparison['matched_solver_field_gates_pass'] and comparison['shared_count']==len(rows)
            and all(v['max_absolute']==0 and v['failed_count']==0 for v in comparison['metrics'].values()),
            'Same-source comparator disagrees with itself')
    run('amplitude_cycle_refine', '--cycle', cycle, *shared, '--lower-degree', '0', '--upper-degree', '90',
        '--subdivisions', '2,4', '--out', cy)
    local = doc(cy)
    intervals = local['intervals']
    require(local['status']=='complete_solver_grid' and intervals, 'Expected a rapid interval')
    expected = []
    for branch in ('forward','return'):
        sweep = sorted((r for r in c['states'] if r['branch']==branch),key=lambda r:r['index'])
        for start,end in zip(sweep,sweep[1:]):
            lo,hi = start['degree'],end['degree']
            if min(lo,hi)>=0 and max(lo,hi)<=90 and abs(start['C_over_C0']-end['C_over_C0'])>=local['interval_fraction_threshold']:
                expected.append((branch,lo,hi))
    require([(g['branch'],g['from_degree'],g['to_degree']) for g in intervals]==expected,
            'Expected every qualifying saved interval from both sweep directions')
    for interval in intervals:
        require([r['divisions'] for r in interval['levels']] == [2,4], 'Incomplete angle substeps')
        require(all(r['all_stationary'] and r['new_tangents_stable'] for r in interval['levels']),
                'A local angle substep failed the native stationarity or stability gate')
    figdir = args.out/'figures'
    run('amplitude_plots','--amplitude',amplitude,'--cycle',cycle,'--profile',pr,
        '--fold',args.base/'results/free_shell_fold_resolution_4f20805d.json','--out',figdir)
    figures = doc(figdir/'figure_sources_4f20805d.json')['figures']
    require(len(figures)==5 and all(digest(figdir/f['file'])==f['png_sha256'] for f in figures.values()),
            'Expected five independently hashed smoke plots')
    return dict(figure_files=[f['file'] for f in figures.values()],original_states=[len(a['states']),len(c['states'])],
                checked_extrema=[dict(kind=r['kind'],fraction=r['fraction']) for r in accepted],
                checked_barrier_J=max(barriers), comparison_scope='same source integration check',
                cycle_intervals=[dict(branch=r['branch'],start=r['from_degree'],end=r['to_degree'])
                                 for r in intervals], phase_reference_sha256=digest(reference))


def stagger(args, source, run):
    result = args.out/'release-stagger-Q2.json'
    run('contact_stagger', '--cycle', source/'cycle.json', '--states', source/'states.npz',
        '--angles', '90', '--contact-radial', '48', '--contact-angular', '1536',
        '--cache', args.cache, '--grid-dir', args.grid_dir, '--out', result,
        '--frozen-free-shell', args.frozen_free_shell)
    data=doc(result)
    require(len(data['cases'])==2 and len(data['paired'])==1, 'Incomplete shifted release pair')
    return dict(scope='same saved loaded state, doubled contact quadrature with two grid phases',
                numerical_pair=data['paired'], source_states_sha256=digest(source/'states.npz'),
                outcome_acceptance='Inspect stationary endpoints and separate adjacent shell-space checks.')


def geometry(args, source, run):
    docs = []
    for n in (24,48,96):
        path = args.out/f'geometry-n{n}.json'
        run('contact_geometry', '--cycle', source/'cycle.json', '--states', source/'states.npz',
            '--indices', ','.join(map(str,INDICES)), '--n', n, '--out', path, '--cache', args.cache,
            '--grid-dir', args.grid_dir, '--frozen-free-shell', args.frozen_free_shell)
        data = doc(path)['states']
        require([s['index'] for s in data] == list(INDICES), 'Missing requested contact samples')
        docs.append(data)
    return dict(n24_to_n48=geometry_comparison(*docs[:2]),n48_to_n96=geometry_comparison(*docs[1:]))


def geometry_comparison(coarse, fine):
    quiet = {'clipped_reference_area_mm2':1.e-3, 'refined_peak_overlap_mm':1.e-3,
             'implied_pressure_normal_force_N':1.e-3}
    rows = []
    for low, high in zip(coarse, fine, strict=True):
        require(low['index']==high['index'] and low['theta_deg']==high['theta_deg'], 'Contact phase mismatch')
        for i,(a,b) in enumerate(zip(low['fingers'], high['fingers'], strict=True)):
            state = dict(index=high['index'], theta_deg=high['theta_deg'], direction=high['direction'],
                         pad=i+1, status=[a['status'],b['status']])
            aa,bb = [x.get('local_contact_geometry') for x in (a,b)]
            if aa is not None and bb is not None:
                flags = ('positive_gap_on_window_boundary','peak_hits_search_edge','peak_optimizer_success')
                state['coarse_flags'] = {k:aa[k] for k in flags}
                state['fine_flags'] = {k:bb[k] for k in flags}
                state['fine_solver_comparison'] = {k:bb[k] for k in ('solver_node_area_mm2',
                    'solver_node_peak_overlap_mm','solver_pressure_normal_force_N','normal_force_difference_N',
                    'area_diagonal_spread_mm2','refined_peak_gap_mm','refined_peak_material')}
                tests = {}
                for k,floor in quiet.items():
                    x,y = aa[k],bb[k]
                    scale, delta = max(abs(x),abs(y)),abs(x-y)
                    tests[k] = dict(coarse=x,fine=y,absolute=delta,relative=delta/scale if scale>floor else None,
                                    passes=delta<=(.02*scale if scale>floor else floor))
                state['doubled_grid'] = tests
                state['window_and_peak_verified'] = all(not t[flags[0]] and not t[flags[1]] and t[flags[2]]
                                                        for t in (aa,bb))
            rows.append(state)
    return dict(selected_state_count=len(fine), quiet_floors=quiet, relative_tolerance=.02, pads=rows,
                scope='Local frozen-shell readback; original nodal footprint and clipped footprint are both recorded.')


def plots(args, run):
    run('contact_summary','--base',args.base,'--out',args.out,'--figures',args.out,'--plot-level','L1')
    data = doc(args.out/'contact_summary_4f20805d.json')
    l1 = [r for r in data['cases'] if r['level']=='L1']
    require(len(l1)==16 and all(r['full_loaded_cycle'] for r in l1),'Expected 16 complete loaded L1 traces')
    require(len(data['figures'])==2 and all((args.out/f).is_file() for f in data['figures']),
            'Expected both L1 contact overview plots')
    return dict(level='L1',traces=len(l1),loaded_states=sum(r['state_count'] for r in l1),
                releases=sum(r['release_count'] for r in l1),status=sorted({r['status'] for r in l1}),
                geometries_included=[r['case'] for r in l1],figures=data['figures'])


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--mode', required=True, choices=tuple(SOURCES)+('plots',))
    p.add_argument('--cache', required=True, type=Path)
    p.add_argument('--grid-dir', required=True, type=Path)
    p.add_argument('--out', required=True, type=Path)
    p.add_argument('--base', type=Path, default=Path(__file__).resolve().parents[1])
    p.add_argument('--archive-dir', type=Path, help='optional scratch directory with original ZIPs')
    p.add_argument('--frozen-free-shell',type=Path,help='optional locally restored exact producer source')
    args = p.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    audit = dict(mode=args.mode,driver_sha256=digest(Path(__file__)),status='running',steps=[])
    receipt = args.out/'audit.json'
    def run(name, *values):
        script = args.base/'scripts'/(name+'_4f20805d.py')
        argv = list(map(str,values))
        step = dict(script=script.name,sha256=digest(script),argv=argv,status='running')
        audit['steps'].append(step)
        save(receipt,audit)
        result = subprocess.run([sys.executable,str(script),*argv])
        step.update(status='completed' if result.returncode==0 else 'failed',returncode=result.returncode)
        save(receipt,audit)
        result.check_returncode()
    try:
        if args.mode=='plots':
            audit['checks'] = plots(args,run)
        else:
            with tempfile.TemporaryDirectory(prefix='q151-audit-') as d:
                source = recover(args,Path(d),audit)
                if args.mode!='readers':
                    expected=doc(source/'cycle.json')['model_source_sha256']['free_shell_4f20805d.py']
                    if args.frozen_free_shell is None:
                        relative='topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/scripts/free_shell_4f20805d.py'
                        url='https://raw.githubusercontent.com/Rogerhu12/math-research-public/'+audit['original_source_commit']+'/'+relative
                        headers={}
                        token=os.environ.get('HELD10_GH_TOKEN')
                        if token:headers['Authorization']='Bearer '+token
                        for attempt in range(3):
                            try:
                                with urlopen(Request(url,headers=headers),timeout=30) as stream:
                                    content=stream.read()
                                break
                            except Exception:
                                if attempt==2:raise
                                time.sleep(3*(attempt+1))
                        require(sha256(content).hexdigest()==expected,'Retrieved producing module hash differs')
                        args.frozen_free_shell=Path(d)/'producer_free_shell.py'
                        args.frozen_free_shell.write_bytes(content)
                    require(digest(args.frozen_free_shell)==expected,'Frozen producing module hash differs')
                    audit['frozen_model_source_sha256']=expected
                    save(receipt,audit)
                operation = readers if args.mode=='readers' else stagger if args.mode=='stagger-compliant' else geometry
                audit['checks'] = operation(args,source,run)
        audit['status'] = 'completed'
    except Exception as error:
        audit.update(status='incomplete',diagnostic=str(error))
        raise
    finally:
        save(receipt,audit)


if __name__=='__main__':
    main()
