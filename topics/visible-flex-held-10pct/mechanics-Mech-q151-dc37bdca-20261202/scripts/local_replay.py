"""Replay late q151 mechanics stages from actual local upstream outputs.

Use a separate output directory per case and physical size. --check-only reads
the real NPZ and JSON inputs and prints their SHA-256 without running a solve.
"""
import argparse
from contextlib import ExitStack
import hashlib
import json
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

import numpy as np
from run_held_ultrafine import tag, write_json

LEVELS = {80:(80,18,80,192), 96:(96,20,96,224)}
ID = 'locally recomputed'
CASES = ('h-polish', 'd-control', 'd45', 'd45-extend', 'controlled-edge', 'controlled-trace', 'b-edge', 'b-cross')


class Inputs:
    def __init__(self):
        self.files = {}

    def record(self, path):
        path = path.resolve()
        if str(path) not in self.files:
            with path.open('rb') as stream:
                self.files[str(path)] = hashlib.file_digest(stream, 'sha256').hexdigest()
        return path

    def json(self, path):
        return json.loads(self.record(path).read_text())

    def state(self, path, k, m, degree, elements=None, normalized_d=False):
        with np.load(self.record(path), allow_pickle=False) as state:
            x, coeff = state['x'], state['coeff']
            count = k if elements is None else k+2*(elements-2)
            if coeff.shape != (2*m+1,count,3) or x.shape != (2+coeff.size,):
                raise ValueError(f'Coefficient dimensions differ from the requested level: {path}')
            if not np.isfinite(x).all() or not np.array_equal(x[2:], coeff.ravel()):
                raise ValueError(f'Invalid x/coeff pairing: {path}')
            if abs(x[0]-np.deg2rad(degree)) > 1e-7:
                raise ValueError(f'Incorrect phase in {path}')
            if elements is not None:
                if int(state['globalK']) != k or not np.array_equal(state['edgeKnotsD'],np.linspace(0.,.30,elements+1)):
                    raise ValueError(f'Incorrect clamp-edge basis: {path}')
            if normalized_d and not np.isclose(float(state['scale']),.8268001397201997,rtol=1e-10):
                raise ValueError(f'Expected normalized D150 coefficients: {path}')
        return path


def one(rows, degree, missing_degree=None):
    hit, = [row for row in rows if row.get('deg',missing_degree)==degree]
    return hit


def level_stage(module, args):
    with patch.object(sys, 'argv', [module.__file__, *map(str,args)]):
        module.main()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('case',choices=CASES)
    parser.add_argument('--input',required=True,type=Path,help='Directory containing the locally produced predecessor states and receipts')
    parser.add_argument('--cache',required=True,type=Path,help='Recovered original geometry cache')
    parser.add_argument('--out',required=True,type=Path,help='Dedicated local output directory for this case and physical size')
    parser.add_argument('--edge-input',type=Path,help='E24 controlled-edge output directory (controlled-trace only)')
    parser.add_argument('--size',choices=['H150','D150'],help='Physical size for the controlled-edge/trace case')
    parser.add_argument('--K',type=int,choices=LEVELS,help='H150 pre-polish level (h-polish only)')
    parser.add_argument('--check-only',action='store_true',help='Validate and hash prerequisite records; do not solve or write files')
    a=parser.parse_args()
    c,o,src=a.cache.resolve(),a.out.resolve(),a.input.resolve()
    if o in (src,c) or a.edge_input is not None and o==a.edge_input.resolve():
        parser.error('Use an output directory separate from the input directories and geometry cache')
    if (a.size is not None)!=(a.case in ('controlled-edge','controlled-trace')):
        parser.error('--size is required only for controlled-edge and controlled-trace')
    if (a.K is not None)!=(a.case=='h-polish') or (a.edge_input is not None)!=(a.case=='controlled-trace'):
        parser.error('--K is required only for h-polish; --edge-input only for controlled-trace')
    reader=Inputs()
    provenance=dict(identity=ID,case=a.case,physicalSize=a.size,level=a.K,inputSHA256=reader.files)
    info=o/'local-replay-inputs.json'
    def begin():
        if info.exists() and json.loads(info.read_text())!=provenance:
            raise ValueError('The output directory belongs to different local inputs')
        if not info.exists() and o.exists() and any(o.iterdir()):
            raise ValueError('Use a new output directory or one with matching local-replay-inputs.json')
        if a.check_only:
            print(json.dumps(provenance,indent=2))
            return False
        o.mkdir(parents=True,exist_ok=True)
        write_json(info,provenance)
        return True

    if a.case in ('h-polish','d-control'):
        import run_held_d150 as d
        import run_h150_polish as hp
        chosen=[LEVELS[a.K]] if a.case=='h-polish' else list(LEVELS.values())
        seeds=[]
        for lev in chosen:
            rec=reader.json(src/(tag(lev)+'.json'))
            if not (rec.get('fixAmplitude') and rec.get('centralEven') and rec.get('K')==lev[0]):
                raise ValueError('Use the pre-H-polish H150 ultrafine states and their original matching path JSON')
            for deg in (45,90):
                one([r for r in rec['records'] if r.get('branch')=='forward'],deg)
                seeds.append(reader.state(d.source_path(src,lev,deg),lev[0],lev[1],deg))
        if not begin():return
        # D launches fresh child interpreters. Give them the expected local
        # filenames in a case-private cache. Keep all upstream files read-only.
        private=o/'solver-cache';private.mkdir(exist_ok=True)
        for name in ('15391678210','15391484434','joined'):
            if not (private/name).exists():(private/name).symlink_to((c/name).resolve(strict=True),target_is_directory=True)
        for state in seeds:
            link=private/state.name
            if not link.exists():link.symlink_to(state)
            elif link.resolve()!=state:raise ValueError(f'Wrong existing seed link: {link}')
        def local_sources(cache,out,sources,levels):
            write_json(out/'D150-input-states.json',provenance)
        module=hp if a.case=='h-polish' else d
        with ExitStack() as stack:
            stack.enter_context(patch.object(module,'load_sources',local_sources))
            if module is hp:stack.enter_context(patch.object(hp,'SOURCE',ID))
            level_stage(module,['--cache',private,'--out',o]+(['--K',a.K] if module is hp else []))
        return

    argv=['--cache',c,'--out',o]
    if a.case=='d45-extend':
        import run_d150_45_refinement as d45
        request=d45.HERE.parent/'parameters'/'run_request_d150_45_extension.json'
        spec=reader.json(request)
        state,history=d45.extension_source(c,request,src)
        reader.record(src/'D150-45-adjacent.json')
        level=next(lev for lev in d45.LEVELS if lev[0]==spec['K'])
        reader.state(state,level[0],level[1],spec['phaseDeg'],normalized_d=True)
        if not 0 <= history['levels'][-1]['projectedGradientInf'] <= 2.e-5:
            raise ValueError('The D150 extension requires a stationary predecessor')
        if not begin():return
        for k,_,_,_ in spec['levels']:
            summary=o/'D150-45-adjacent.json'
            if summary.exists():
                current=json.loads(summary.read_text())
                if current['accepted']:break
                if any(row['K']==k for row in current['levels']):continue
            level_stage(d45,argv+['--previous-run',request,'--previous-directory',src,'--K',k])
        return

    if a.case in ('d45','controlled-edge','controlled-trace'):
        import run_controlled_edge as controller
        import run_d150_45_refinement as d45
        from run_held_d150 import npath,source_path
        is_d=a.case=='d45' or a.size=='D150'
        deg=45 if a.case=='d45' else 90
        lev=LEVELS[96]
        state=reader.state((npath if is_d else source_path)(src,lev,deg),96,20,deg,normalized_d=is_d)
        control=one(reader.json(src/(('D150-' if is_d else '')+tag(lev)+'.json'))['records'],deg)
        peak=one(reader.json(src/('D150-K96-G4.json' if is_d else 'held_K96_G4.json')),deg,90)
        if not 0 <= control['projectedGradientInf'] <= 2.e-5:raise ValueError('Predecessor did not meet its stationarity target')
        if a.case=='d45':
            if not begin():return
            ref=dict(K=96,physicalMetrics=d45.metrics(peak,control),projectedGradientInf=control['projectedGradientInf'],
                     source=provenance,sourceStateSHA256=reader.files[str(state)])
            with patch.object(d45,'original',lambda cache,out:(state,ref)):
                for k in (112,128):
                    path=o/'D150-45-adjacent.json'
                    if path.exists() and any(r['K']==k for r in json.loads(path.read_text())['levels']):continue
                    level_stage(d45,argv+['--K',k])
            return
        if a.edge_input is not None:
            prior_dir=a.edge_input.resolve()
            prior_state=reader.state(prior_dir/'C1-E24.npz',96,20,90,24)
            old=reader.json(prior_dir/'C1-controlled-comparison.json')
            if old['size']!=a.size or old['levels'][-1]['elements']!=24:
                raise ValueError('Expected the E24 output for this physical size')
            base=old['source']
            expected=base.get('sourceStateSHA256',base.get('state_sha256'))
            if expected != reader.files[str(state)]:
                raise ValueError('E24 was generated from a different C2 predecessor state')
        if not begin():return
        req=dict(size=a.size,source=provenance,sourceStateSHA256=reader.files[str(state)])
        def recover(cache,out,request):
            write_json(out/'controlled-C2-source.json',dict(request=request,control=control,peak=peak))
            return state,control,peak
        def previous(cache,out,request):
            if not (out/'C1-E24.npz').exists():shutil.copyfile(prior_state,out/'C1-E24.npz')
            if not (out/'C1-controlled-comparison.json').exists():
                write_json(out/'C1-controlled-comparison.json',{**old,'localE24ExtensionSource':provenance})
        with TemporaryDirectory() as temp, patch.object(controller,'recover',recover), patch.object(controller,'restore_prior_edge',previous):
            request=Path(temp)/'request.json';write_json(request,req)
            for n in ((12,24) if a.case=='controlled-edge' else (48,96)):
                path=o/'C1-controlled-comparison.json'
                if path.exists() and any(r['elements']==n for r in json.loads(path.read_text())['levels']):continue
                level_stage(controller,argv+['--request',request,'--elements',n])
        return

    if a.case=='b-edge':
        import refine_reference_clamps_edge as edge
        state=reader.state(src/'B-clamped-K40.npz',40,14,0)
        if not begin():return
        with patch.object(edge,'original',lambda cache:state):
            summary=o/'C1-adjacent.json'
            for level in edge.LEVELS:
                if summary.exists() and any(r['K']==level[0] for r in json.loads(summary.read_text())['levels']):continue
                level_stage(edge,argv+['--k',level[0]])
                chain=json.loads(summary.read_text())
                for key in ('sourceRun','sourceArtifact'):chain.pop(key,None)
                chain.update(source=provenance,sourceStateSha256=reader.files[str(state)])
                write_json(summary,chain)
        return

    import crosscheck_reference_clamps_edge as cross
    chain=reader.json(src/'C1-adjacent.json')
    if not chain['accepted']:raise ValueError('The local C1 chain has not met its own acceptance criteria')
    last=chain['levels'][-1]
    k,m,_,_,n=next(lev for lev in cross.LEVELS if lev[0]==last['K'])
    state=reader.state(src/f'C1-K{k}.npz',k,m,0,n)
    for row in chain['levels']:reader.json(src/f"C1-G4-K{row['K']}.json")
    for kg in (32,40,56,72,88,104):reader.json(cross.RESULTS/'46729156350'/'reference-held-refinement'/f'G4-K{kg}.json')
    if not begin():return
    with patch.object(cross,'restore',lambda cache:(src,chain,state,provenance)):
        level_stage(cross,argv)


if __name__=='__main__':main()
