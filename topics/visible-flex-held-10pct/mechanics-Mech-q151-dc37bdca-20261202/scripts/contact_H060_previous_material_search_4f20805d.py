"""Keep a verified G5 shell tangent for optional search directions on the same H060 chart."""
from contextlib import contextmanager, suppress
from hashlib import sha256
import inspect
import json
import re
import os
from pathlib import Path
import shutil
import tempfile
import zipfile
from time import monotonic

import numpy as np
from contact_F15_30deg_fine_4f20805d import check, digest, raw


def optional_event(record, item):
    # Failure of optional matrix storage must leave the ordinary material solver available.
    with suppress(OSError):
        record(item)


def array_hash(a):
    h=sha256()
    for row in np.array_split(a,max(1,(len(a)+127)//128)):
        h.update(np.ascontiguousarray(row).view(np.uint8))
    return h.hexdigest()


class ShellSearchTangent:
    """One additive shell block. The loaded tangent and equilibrium checks stay in the physical solver."""

    def __init__(self,folder,control,fine,material_owner):
        self.folder=Path(folder)
        self.W=control.W
        check(self.W.shape==(4131,4125) and not control.soft and control.p.h==.6 and control.p.end=='free' and
              control.shell.M==28 and control.shell.K==24 and fine.name=='g5t512' and
              isinstance(material_owner,str) and re.fullmatch('[0-9a-f]{64}',material_owner),'Different held phase history or physical coordinate owner')
        operators={}
        walk=fine.stream
        while walk is not None:
            name=Path(inspect.getfile(type(walk)))
            operators[name.name]=digest(name)
            walk=vars(walk).get('source',vars(walk).get('stream'))
        self.owner=dict(material_owner=material_owner,source_rule=fine.stream.rule,W=array_hash(self.W),A=array_hash(control.A),
                        shape=list(self.W.shape),source_implementations=operators,implementation=digest(__file__))
        self.latest=None
        self.pending=False

    @contextmanager
    def observe(self,fine,control,record):
        stream=fine.stream
        exact=stream.tangent
        old=vars(stream).get('tangent')
        def measured(x,W):
            matrix,cal=exact(x,W)
            if W is self.W and matrix.shape==(W.shape[1],W.shape[1]):
                # MaterialTangentCache retains its own independent immutable copy.
                item=stream.entries.get(stream.key(x,W))
                if item is not None:
                    h=item[0]
                    check(not h.flags.writeable and h.shape==matrix.shape,'Different retained true material matrix')
                    self.latest=(dict(owner=self.owner,linearization_x=raw(x),source_theta=float(control.theta),
                                      source_control=control.operator_identity,original_HVP_check=cal),h)
                    self.pending=True
                    record(dict(kind='retained_true_material_tangent',x=raw(x),theta=control.theta,
                                source_control=control.operator_identity))
            return matrix,cal
        check(control.W is self.W and hasattr(stream,'entries') and hasattr(stream,'key'),
              'Different shell tangent collector')
        stream.tangent=measured
        try:
            yield
        finally:
            if old is None:del stream.tangent
            else:stream.tangent=old

    def save(self,record):
        """Publish only the last already assembled true block at a prefix/budget checkpoint."""
        if self.latest is None or not self.pending:return
        meta,h=self.latest
        previous=[]
        tmp=None
        try:
            self.folder.mkdir(parents=True,exist_ok=True)
            ptr=self.folder/'last_shell_H.json'
            if ptr.exists():previous=json.loads(ptr.read_bytes()).get('chunks',[])
            if shutil.disk_usage(self.folder).free<2*2**30+h.nbytes:
                optional_event(record,dict(kind='optional_shell_tangent_capture_skipped',reason='disk reserve'))
                return
            chunks=[]
            for start in range(0,len(h),128):
                block=np.ascontiguousarray(h[start:start+128])
                key=array_hash(block)
                name='rows_%04d_%s.npz'%(start,key)
                dest=self.folder/name
                if not dest.exists():
                    with tempfile.NamedTemporaryFile(dir=self.folder,delete=False) as fp:
                        tmp=Path(fp.name);np.savez_compressed(fp,H=block);fp.flush();os.fsync(fp.fileno())
                    tmp.replace(dest);tmp=None
                chunks.append(dict(start=start,count=len(block),file=name,raw_sha256=key,file_sha256=digest(dest)))
            with tempfile.NamedTemporaryFile(mode='w',dir=self.folder,delete=False) as fp:
                tmp=Path(fp.name)
                json.dump(dict(meta=meta,matrix_sha256=array_hash(h),chunks=chunks),fp,allow_nan=False)
                fp.flush();os.fsync(fp.fileno())
            tmp.replace(ptr);tmp=None;self.pending=False
            keep={r['file'] for r in chunks}
            for r in previous:
                name=r['file']
                if name not in keep and Path(name).name==name and name.startswith('rows_') and name.endswith('.npz'):
                    with suppress(OSError):(self.folder/name).unlink()
            optional_event(record,dict(kind='optional_shell_tangent_captured',matrix_x=meta['linearization_x'],
                        pointer_sha256=digest(ptr),bytes=h.nbytes))
        except (OSError,ValueError,KeyError,TypeError) as exc:
            optional_event(record,dict(kind='optional_shell_tangent_capture_unavailable',reason=type(exc).__name__))
        finally:
            if tmp is not None:
                with suppress(OSError):tmp.unlink()

    def restore(self,pointer_sha,eligible,record):
        """An unavailable optional archive leaves the true current-state assembly in place."""
        self.latest=None
        ptr=self.folder/'last_shell_H.json'
        try:
            if digest(ptr)!=pointer_sha:raise ValueError('shell tangent pointer SHA')
            entry=json.loads(ptr.read_bytes());meta=entry['meta']
            if meta['owner']!=self.owner or (meta['linearization_x'],meta['source_control']) not in eligible:
                raise ValueError('physical columns, rule or prior state')
            n=self.W.shape[1]
            h=np.empty((n,n),dtype=np.float64);start=0
            for r in entry['chunks']:
                path=self.folder/r['file']
                if (path.parent!=self.folder or r['start']!=start or r['count']!=min(128,n-start)
                    or digest(path)!=r['file_sha256']):raise ValueError('shell row ownership')
                with np.load(path,allow_pickle=False) as bank:
                    block=bank['H']
                    if (block.shape!=(r['count'],n) or block.dtype!=h.dtype or not np.isfinite(block).all()
                        or array_hash(block)!=r['raw_sha256']):raise ValueError('shell row values')
                    h[start:start+len(block)]=block;start+=len(block)
            if start!=n or array_hash(h)!=entry['matrix_sha256']:raise ValueError('whole shell matrix')
            h.flags.writeable=False
            self.latest=(meta,h);self.pending=False
            return True
        except (OSError,ValueError,KeyError,TypeError,EOFError,zipfile.BadZipFile) as exc:
            optional_event(record,dict(kind='optional_shell_tangent_restore_unavailable',reason=type(exc).__name__))
            return False


def correct(control,fine,x,d,actual,keep,record,guard,memory,eligible):
    """Use the signed earlier matrix for at most six accepted directions, then polish with the current G5 tangent."""
    from contact_loaded_tangent_4f20805d import assemble_loaded
    from contact_phase_fine_trust_4f20805d import direction
    from contact_H060_phase_path_current_tangent_4f20805d import correct as current_newton
    check(control.W is memory.W and actual[2]['x_sha256']==raw(x) and actual[2]['d_sha256']==raw(d) and
          actual[2]['operator_identity']==control.operator_identity and fine.name=='g5t512' and not np.any(d),
          'Search direction and actual held state have different owners')
    if control.allowed(actual[2]):return x,d,actual
    prior=memory.latest
    if prior is not None and (prior[0]['linearization_x'],prior[0]['source_control']) in eligible:
        meta,Hs=prior
        radius=2.
        for iteration in range(6):
            guard()
            t=monotonic()
            contact,_,_,activity=assemble_loaded(control.cp,x,control.theta,d,control.p.penalty,control.W,
                                                 spring_stiffness=control.stiffness,guard=guard)
            contact+=Hs
            try:
                step,shift=direction(contact,actual[1],radius)
            except (ValueError,np.linalg.LinAlgError) as exc:
                record(dict(kind='previous_material_direction_unavailable',reason=str(exc),
                            linearization_x=meta['linearization_x']))
                break
            slope=float(step@actual[1])
            if slope>=0 or not np.isfinite(slope):break
            trials=[]
            before=raw(x);accepted=False;ratio=None
            for scale in (1.,.5,.25):
                guard();v=scale*step;z,e=control.trial(x,d,v)
                try: E,g,obs=control.read(fine,z,e)
                except ValueError as err:
                    if str(err)!='Degenerate or nonfinite fine-rule field':raise
                    trials.append(dict(scale=scale,degenerate=True));continue
                ok=bool(np.isfinite(E) and np.isfinite(g).all() and obs['proper_pose'] and
                        obs['constraint_residual']<1.e-7 and E<=actual[0]+1.e-4*scale*slope)
                trials.append(dict(scale=scale,accepted=ok,energy_J=E/1000.,residual=obs['projected_inf']))
                if ok:
                    pred=-scale*slope-.5*float(v@(contact@v))
                    ratio=(actual[0]-E)/pred if pred>0 else None
                    x,d,actual=z,e,(E,g,obs);keep(x,d,obs);accepted=True
                    break
            record(dict(kind='previous_material_direction_only',linearization_x=meta['linearization_x'],
                        linearization_theta=meta['source_theta'],current_theta=control.theta,current_x=before,
                        current_contact_active=activity['active_set_sha256'],shift=shift,trials=trials,
                        gain_ratio=ratio,elapsed_s=monotonic()-t))
            if control.allowed(actual[2]):return x,d,actual
            if not accepted or ratio is None or ratio<.15 or scale<.5:break
            if ratio>.7 and scale==1. and np.linalg.norm(step)>.65*radius:radius=min(100.,2*radius)
    with memory.observe(fine,control,record):
        return current_newton(control,fine,x,d,actual,keep,record,guard)
