"""Resume the unchanged source corrector with its actually saved gradient and BFGS state.

The optional payload is numerical iteration state, never a substitute for a
source stationarity, strain, stability or adjacent-space acceptance check.
"""
import ast
from copy import deepcopy
import hashlib
import inspect
import json
import math
import os
from pathlib import Path
import shutil
import zipfile
from types import SimpleNamespace

import numpy as np

import amplitude_multithickness_source_corrector_4f20805d as original

radial, require = original.radial, original.require
ORIGINAL_SHA256 = '7a9fe60e0c1b90b9495324a4910508e5b3b1a685ed32b8738757ccf4dc5e26c8'
SCHEMA = 'q151-actual-source-corrector-numerical-resume-v1'


def tree_sha(tree):
    return hashlib.sha256(ast.dump(tree, include_attributes=False).encode()).hexdigest()


class ResumeCache:
    def __init__(self, a, folder, rec, x, D, execution, spec):
        self.a, self.folder = a, Path(folder)
        self.meta_path = self.folder / 'corrector_resume_cache.json'
        self.array_path = self.folder / 'corrector_resume_cache.npz'
        self.events_path = self.folder / 'corrector_resume_cache_use.json'
        self.execution, self.spec = execution, spec
        self.owner = dict(node_contract=rec['contract'], original=rec['original'],
            actual_previous_parent=rec['actual_previous_parent'],
            source_layout=a.current_G3_layout, physical_state_sha256=radial.digest(x),
            coefficient_count=int(x.size), reduced_dimension=int(D.shape[1]),
            reduced_basis_sha256=radial.digest(D),
            original_corrector_sha256=ORIGINAL_SHA256, energy_unit='N_mm')
        self.E = self.g = self.inv = None
        self.events = dict(schema=SCHEMA, execution=execution, requested_owner=self.owner,
                           restored_source_gradient=False, restored_BFGS_inverse=False)
        self._read(x, D)
        self._record()

    def _read(self, x, D):
        if not self.meta_path.is_file():
            return
        try:
            meta = json.loads(self.meta_path.read_bytes())
            expected = dict(self.owner)
            actual = dict(meta.get('owner', {}))
            # A basis change can invalidate only the reduced inverse, while an
            # old physical gradient remains usable under the same source layout.
            same_basis = actual.get('reduced_basis_sha256') == expected['reduced_basis_sha256']
            for item in (actual, expected):
                item.pop('reduced_basis_sha256', None)
            if meta.get('schema') != SCHEMA or actual != expected:
                self.events['cache_miss'] = 'different_actual_state_or_source_contract'
                return
            payload = meta['array']
            if payload['name'] != self.array_path.name or radial.sha(self.array_path) != payload['sha256']:
                self.events['cache_miss'] = 'optional_payload_checksum_mismatch'
                return
            with np.load(self.array_path, allow_pickle=False) as z:
                E = np.asarray(z['energy_N_mm'])
                g = np.asarray(z['gradient'])
                if E.shape != () or g.shape != x.shape or not np.isfinite(E) or not np.isfinite(g).all():
                    self.events['cache_miss'] = 'invalid_numeric_payload_shape_or_value'
                    return
                if radial.digest(g) != payload['gradient_sha256']:
                    self.events['cache_miss'] = 'gradient_checksum_mismatch'
                    return
                self.E, self.g = float(E), g.copy()
                if same_basis and meta['has_BFGS_inverse']:
                    inv = np.asarray(z['inverse'])
                    if inv.shape == (D.shape[1], D.shape[1]) and np.isfinite(inv).all() and \
                            radial.digest(inv) == payload['inverse_sha256']:
                        self.inv = inv.copy()
                    else:
                        self.events['inverse_miss'] = 'invalid_optional_inverse_payload'
                elif not same_basis:
                    self.events['inverse_miss'] = 'reduced_basis_bits_differ'
            self.events['actual_saved_iteration'] = meta['iteration']
            self.events['actual_saved_execution'] = meta['execution']
            self.events['payload_sha256'] = payload['sha256']
        except (OSError, ValueError, KeyError, TypeError, EOFError, zipfile.BadZipFile) as exc:
            self.E = self.g = self.inv = None
            self.events['cache_miss'] = type(exc).__name__ + ': ' + str(exc)

    def energy_gradient(self, q, x):
        if self.g is not None and radial.digest(x) == self.owner['physical_state_sha256']:
            self.events['restored_source_gradient'] = True
            self._record()
            return self.E, self.g.copy()
        return q.energy_gradient(x)

    def inverse(self):
        if self.inv is not None:
            self.events['restored_BFGS_inverse'] = True
            self._record()
            value, self.inv = self.inv, None
            return value
        return None

    def _record(self):
        try:
            radial.save(self.events_path, self.events)
        except OSError:
            # A disposable cache record cannot prevent the physical checkpoint.
            pass

    def save(self, x, E, g, inv, iteration):
        require(x.shape == g.shape and np.isfinite(x).all() and np.isfinite(g).all()
                and math.isfinite(float(E)), 'Nonfinite source-corrector checkpoint')
        require(inv is None or (inv.shape == (self.owner['reduced_dimension'],) * 2
                and np.isfinite(inv).all()), 'Invalid existing BFGS inverse')
        temporary = self.folder / 'corrector_resume_cache.npz.tmp'
        document = self.folder / 'corrector_resume_cache.json.tmp'
        try:
            reserve = float(self.spec['reserve_free_GiB']) * 1024 ** 3
            payload_bytes = x.nbytes + g.nbytes + (0 if inv is None else inv.nbytes)
            if shutil.disk_usage(self.folder).free < reserve + 2 * payload_bytes:
                self.events['save_skipped'] = 'disposable_cache_disk_reserve'
                self._record()
                return
            with temporary.open('wb') as stream:
                np.savez_compressed(stream, energy_N_mm=np.asarray(float(E)), gradient=g,
                                    inverse=np.empty((0, 0)) if inv is None else inv)
            owner = dict(self.owner, physical_state_sha256=radial.digest(x))
            meta = dict(schema=SCHEMA, owner=owner, execution=self.execution,
                iteration=int(iteration), has_BFGS_inverse=inv is not None,
                array=dict(name=self.array_path.name, sha256=radial.sha(temporary),
                    gradient_sha256=radial.digest(g),
                    inverse_sha256=None if inv is None else radial.digest(inv)),
                payload_is_actual_iteration_state=True,
                original_BFGS_update_and_line_search_unchanged=True,
                physical_acceptance_checks_replaced=False)
            document.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + '\n')
            os.replace(temporary, self.array_path)
            os.replace(document, self.meta_path)
            self.events['saved_iteration'] = int(iteration)
            self.events['saved_state_sha256'] = owner['physical_state_sha256']
            self.events['saved_payload_sha256'] = meta['array']['sha256']
            self._record()
        except (OSError, MemoryError) as exc:
            self.events['save_skipped'] = type(exc).__name__ + ': ' + str(exc)
            self._record()
        finally:
            for path in (temporary, document):
                try:
                    path.unlink(missing_ok=True)
                except OSError:
                    pass

    def finish(self, status):
        if status != 'G3_assessed':
            return
        self.events['source_corrector_assessed'] = True
        self._record()
        # Completed physical states and force records have their own provenance.
        # Keep only this small numerical-cache receipt for an accepted point.
        for path in (self.meta_path, self.array_path):
            try:
                path.unlink(missing_ok=True)
            except OSError:
                pass


def adapted_corrector(driver, spec):
    require(radial.sha(Path(original.__file__)) == ORIGINAL_SHA256 and
            spec['original_corrector_sha256'] == ORIGINAL_SHA256 and
            spec['adapter_sha256'] == radial.sha(Path(__file__)) and
            spec['only_actual_same_state_resume'] is True and
            math.isfinite(float(spec['reserve_free_GiB'])) and spec['reserve_free_GiB'] >= 0,
            'Different source-corrector numerical resume')
    tree = ast.parse(inspect.getsource(original.correct))
    require(len(tree.body) == 1 and isinstance(tree.body[0], ast.FunctionDef),
            'Unexpected original source corrector')
    before = deepcopy(tree)
    fn = tree.body[0]
    pre_test = ast.parse("pre is not None and radial.digest(x)==pre['identity']", mode='eval').body
    indices = [i for i, n in enumerate(fn.body) if isinstance(n, ast.If) and
               ast.dump(n.test, include_attributes=False) == ast.dump(pre_test, include_attributes=False)]
    require(len(indices) == 2, 'Original source-gradient selection changed')
    init = ast.parse('_resume_cache = _make_resume_cache(a, folder, rec, x, D)').body[0]
    fn.body.insert(indices[0], init)
    old_energy = ast.parse('E,g=q.energy_gradient(x)').body[0]
    new_energy = ast.parse('E,g=_resume_cache.energy_gradient(q,x)').body[0]
    old_inverse = ast.parse('inv=None').body[0]
    new_inverse = ast.parse('inv=_resume_cache.inverse()').body[0]
    save = ast.parse('_resume_cache.save(x,E,g,inv,i)').body[0]
    old_final_field = ast.parse('field(a,folder,rec,x,i,status,shell,row)').body[0]
    final_extra = ast.parse(
        "if status == 'G3_iteration_budget':\n"
        "    _resume_cache.save(x,E,g,inv,i)\n"
        "_resume_cache.finish(status)\n").body
    changes = dict(energy=0, inverse=0, timeout=0, final=0)
    replacements = []

    def edit_lists(node):
        for key, value in ast.iter_fields(node):
            if not isinstance(value, list):
                if isinstance(value, ast.AST):
                    edit_lists(value)
                continue
            i = 0
            while i < len(value):
                child = value[i]
                if not isinstance(child, ast.AST):
                    i += 1
                    continue
                dump = ast.dump(child, include_attributes=False)
                if dump == ast.dump(old_energy, include_attributes=False):
                    value[i] = ast.copy_location(deepcopy(new_energy), child)
                    replacements.append(('energy', value[i], deepcopy(child)))
                    changes['energy'] += 1
                elif dump == ast.dump(old_inverse, include_attributes=False):
                    value[i] = ast.copy_location(deepcopy(new_inverse), child)
                    replacements.append(('inverse', value[i], deepcopy(child)))
                    changes['inverse'] += 1
                elif isinstance(child, ast.Raise) and isinstance(child.exc, ast.Call) and \
                        isinstance(child.exc.func, ast.Name) and child.exc.func.id == 'TimeoutError':
                    added = ast.copy_location(deepcopy(save), child)
                    value.insert(i, added)
                    replacements.append(('insert', added, None))
                    changes['timeout'] += 1
                    i += 1
                elif dump == ast.dump(old_final_field, include_attributes=False):
                    additions = [ast.copy_location(deepcopy(n), child) for n in final_extra]
                    value[i:i] = additions
                    replacements.extend(('insert', n, None) for n in additions)
                    changes['final'] += 1
                    i += len(additions)
                edit_lists(value[i])
                i += 1
    edit_lists(fn)
    require(changes == dict(energy=1, inverse=1, timeout=2, final=1),
            'Original source-corrector checkpoint locations changed')
    replacements.append(('insert', init, None))
    reverse = {id(new): old for _, new, old in replacements}

    def restore(node):
        for key, value in ast.iter_fields(node):
            if isinstance(value, list):
                kept = []
                for child in value:
                    if isinstance(child, ast.AST) and id(child) in reverse:
                        prior = reverse[id(child)]
                        if prior is not None:
                            kept.append(prior)
                    else:
                        if isinstance(child, ast.AST):
                            restore(child)
                        kept.append(child)
                setattr(node, key, kept)
            elif isinstance(value, ast.AST):
                restore(value)
    # The copy has new object ids, so remove the explicit edits on the original
    # adapted tree, verify exact restoration, then reapply the proven source.
    adapted_source = ast.unparse(ast.fix_missing_locations(tree))
    adapted_sha = tree_sha(tree)
    restore(tree)
    require(tree_sha(tree) == tree_sha(before),
            'The numerical cache changed the physical corrector')
    execution = dict(adapter_sha256=radial.sha(Path(__file__)),
        execution_entry_sha256=driver['execution_entry_sha256'],
        execution_parameter_sha256=driver['execution_parameter_sha256'],
        original_corrector_sha256=ORIGINAL_SHA256,
        original_corrector_ast_sha256=tree_sha(before), adapted_corrector_ast_sha256=adapted_sha,
        original_line_search_BFGS_constraints_and_gates_unchanged=True,
        full_deformed_stability_not_inferred_from_numeric_inverse=True)
    environment = dict(original.correct.__globals__)
    environment['_make_resume_cache'] = lambda *args: ResumeCache(*args, execution=execution, spec=spec)
    exec(compile(adapted_source, original.__file__ + '::actual_numeric_resume', 'exec'), environment)
    return SimpleNamespace(**dict(vars(original), correct=environment['correct'])), execution
