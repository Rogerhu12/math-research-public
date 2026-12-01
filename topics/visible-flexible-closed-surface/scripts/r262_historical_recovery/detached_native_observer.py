"""Separate a verified original corrected direction from its expensive true observation.

The native H2 program's actual six trial comparisons, candidate arithmetic and
accepted row constructor are taken from the byte-identified original source.
The independent observers, final writer, C2 binding and outer lineage are left
in the original main. A rejected six-trial batch returns to the original solver.
"""
import hashlib
import json
import os
from pathlib import Path
import sys
from textwrap import dedent, indent
from types import SimpleNamespace

import numpy as np

CORE_SHA = '771daeed3f56303b87d79323c0d04fdb9627a32c72d1dfa43d739adf9cfb27a1'
OUTER = ' for step in range(args.steps):\n'
INDEPENDENT = ' oz,ow=core.quadrature(mesh,gauss+2,chart);ON=N*args.observe_angular_factor\n'
READY = '   del factor;H=None;assemble=None;gc.collect()\n'
TRIAL = "   current={'lambda_step':lam,'linear_solve':diagnostics,'nonlinear_trials':[]};attempts.append(current)\n"
END_TRIAL = '   if accepted is not None:break\n'
ACCEPT_ROW = "  rows.append({'step':step,'before':linear.statistics,"
RECORD = 'checked-original-direction-before-observation.json'
CHANGE = 'checked-original-direction-before-observation.npy'
MISS = 'checked-original-direction-six-trials-missed.json'


def file_sha(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def array_sha(array):
    a = np.ascontiguousarray(array)
    if a.dtype.hasobject:
        raise TypeError('The direction binding requires native numeric arrays')
    header = json.dumps([a.dtype.str, a.shape]).encode()
    h = hashlib.sha256(header + b'\0')
    h.update(memoryview(a).cast('B'))
    return h.hexdigest()


def input_identity(j, args, initial, basis, z, w, n, position):
    return {
        'native_journal':j.root.name, 'solver':CORE_SHA, 'stage':args.out.parent.name,
        'inputs':{k:file_sha(getattr(args,k)) for k in
                  ('data','grid','query_report','query_cache','initial_field','initial_result')},
        'scalars':{k:getattr(args,k) for k in
                   ('lambda_step','lambda_retries','steps','block','normal_assembly_block',
                    'hessian_step_cap','gradient_tolerance','observe_angular_factor')},
        'physical_source':position.src.source_identity, 'angular':int(n),
        'initial_and_basis':[array_sha(x) for x in (initial,basis.knots,basis.pm,basis.zm,z,w)]
    }


def split_functions(source, module):
    if hashlib.sha256(source.encode()).hexdigest() != CORE_SHA:
        raise ValueError('Different original H2 source')
    start = source.index('def main():')
    end = source.index("if __name__=='__main__':main()", start)
    full = source[start:end]
    for anchor in (OUTER, INDEPENDENT, READY, TRIAL, END_TRIAL, ACCEPT_ROW):
        if full.count(anchor) != 1:
            raise ValueError('Different original observation layout')
    trials = full[full.index(TRIAL):full.index(END_TRIAL)]
    single_row = full[full.index(ACCEPT_ROW):].splitlines()[0]
    observe = """def _observe_saved(stream,basis,z,w,position,coeff,change,N,args,saved):
    step=0
    rows=[]
    linear=SimpleNamespace(statistics=saved['statistics'])
    assembly=saved['assembly']
    reassemblies=[]
    attempts=[]
    accepted=None
    diagnostics=saved['diagnostics']
    lam=saved['lambda_step']
    alpha0=saved['alpha0']
"""
    observe += indent(dedent(trials),'    ') + indent(dedent(single_row),'    ') + '\n    return rows\n'
    first = full.index(OUTER)
    last = full.index(INDEPENDENT)
    original_loop = full[first:last].replace(READY,READY + '   _native_split_save(args,initial,basis,z,w,N,position,step,trial,attempts,reassemblies,linear.statistics,assembly,diagnostics,change,alpha0,lam)\n')
    main = (full[:first] +
            ' restored=_native_split_load(args,initial,basis,z,w,N,position,stream,coeff)\n' +
            ' if restored is None:\n' + indent(original_loop,' ') +
            ' else:\n  rows,initial_training=restored\n' + full[last:])
    exec(compile(observe + '\n' + main,module.__file__,'exec'),vars(module))


class Split:
    def __init__(self, journal, atomic, restart):
        self.j = journal
        self.atomic = atomic
        self.restart = restart

    def save(self,args,initial,basis,z,w,n,position,step,trial,attempts,reassemblies,
             statistics,assembly,diagnostics,change,alpha0,lam):
        root=self.j.root
        if args.steps!=1 or step!=0 or trial!=0 or attempts or reassemblies or (root/MISS).is_file():
            return
        binding=input_identity(self.j,args,initial,basis,z,w,n,position)
        if float(lam)!=args.lambda_step or change.shape!=initial.shape or change.dtype!=initial.dtype:
            raise ValueError('Wrong full corrected direction')
        marked=root/'native-factor-complete.json'
        factor=json.loads(marked.read_text())
        if factor['binding']!=root.name or factor['lambda_step']!=float(lam) or factor['original_assembly']!=assembly:
            raise ValueError('Full original physical solve differs from the accepted factor')
        tmp=root/(CHANGE+'.writing')
        with tmp.open('wb') as f:
            np.save(f,change,allow_pickle=False)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp,root/CHANGE)
        data=dict(binding=binding, factor_record_sha256=file_sha(marked),
                  change_sha256=file_sha(root/CHANGE), statistics=statistics, assembly=assembly,
                  diagnostics=diagnostics, alpha0=float(alpha0),lambda_step=float(lam))
        self.atomic(root/RECORD,data)
        print('complete original corrected direction handed to independent observer process',data['change_sha256'],flush=True)
        self.restart()

    def observe(self,args,initial,basis,z,w,n,position,stream,coeff,apply):
        root=self.j.root
        if args.steps!=1 or (root/MISS).is_file() or not (root/RECORD).is_file():
            return None
        saved=json.loads((root/RECORD).read_text())
        if (input_identity(self.j,args,initial,basis,z,w,n,position)!=saved['binding'] or
            file_sha(root/'native-factor-complete.json')!=saved['factor_record_sha256'] or
            file_sha(root/CHANGE)!=saved['change_sha256']):
            raise ValueError('Rejected foreign corrected direction or physical source')
        with (root/CHANGE).open('rb') as f:
            change=np.load(f,allow_pickle=False)
        if change.shape!=initial.shape or change.dtype!=initial.dtype or not np.array_equal(coeff,initial):
            raise ValueError('The original one-step parent changed')
        rows=apply(stream,basis,z,w,position,coeff,change,n,args,saved)
        if rows[0]['accepted'] is None:
            self.atomic(root/MISS,dict(record_sha256=file_sha(root/RECORD),attempts=rows[0]['attempts']))
            print('all six original nonlinear trials failed; returning to all native lambda retries',flush=True)
            self.restart()
            raise RuntimeError('The restart returned')
        print('independent process completed real native backtracking',json.dumps(rows[0]['accepted'],allow_nan=False),flush=True)
        return rows,saved['statistics']


def install(api, journal, argv):
    active={}
    old_init=journal.Journal.__init__
    def setup(j,*args,**kwargs):
        old_init(j,*args,**kwargs)
        active['j']=j
    journal.Journal.__init__=setup
    direct=api.spec_from_file_location
    def load(name,path,*args,**kwargs):
        spec=direct(name,path,*args,**kwargs)
        if name!='frozen_M12_H2_core' or Path(path).name!='2ecf-m12-h2-inplace-direct-lm.py':
            return spec
        original=spec.loader.exec_module
        def run(module):
            original(module)
            split_functions(Path(path).read_text(),module)
            def restart():
                import lean_native_assembly
                lean_native_assembly.authenticate_binding(argv)
                os.execv(sys.executable,[sys.executable,'-u',*argv])
            action=Split(active['j'],journal.atomic,restart)
            module._native_split_save=action.save
            module._native_split_load=lambda *a:action.observe(*a,apply=module._observe_saved)
        spec.loader.exec_module=run
        return spec
    api.spec_from_file_location=load
