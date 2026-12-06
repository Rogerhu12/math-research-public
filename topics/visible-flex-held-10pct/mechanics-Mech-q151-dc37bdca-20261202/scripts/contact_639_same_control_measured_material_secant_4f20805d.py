"""Update only an ordinary search model from measured same-control shell forces."""

from hashlib import sha256
from pathlib import Path

import numpy as np


class MaterialSecant:
    def __init__(self, control, fine):
        self.control = control
        self.fine = fine
        self.source = None
        self.source_sha = None
        self.search = None
        self.endpoint = None
        self.updates = 0

    def clear(self):
        self.search = None
        self.endpoint = None
        self.updates = 0

    def at(self, material, x, d):
        from contact_F15_30deg_fine_4f20805d import raw
        if material is not self.source:
            self.source = material
            self.source_sha = raw(material)
            self.clear()
        if self.search is None:
            return material
        if self.endpoint != (raw(x), raw(d)):
            self.clear()
            return material
        return self.search

    def observe(self, material, x, d, step, tx, td, observed):
        from contact_F15_30deg_fine_4f20805d import raw
        control, fine = self.control, self.fine
        current = self.at(material, x, d)
        n = control.W.shape[1]
        row = dict(applied=False, source=fine.name, operator=control.operator_identity, raw_material_H=self.source_sha,
                   old_x=raw(x), new_x=raw(tx), old_d=raw(d), new_d=raw(td))

        def discard(reason):
            row['reason'] = reason
            self.clear()
            return row

        if (control.W.shape not in ((639,632),(639,633)) or material.shape != (n,n) or
                fine.name!='g5t512' or fine.stream.old is not control.shell or
                observed['source_rule'] != fine.name or observed['operator_identity'] != control.operator_identity or
                not observed['proper_pose'] or observed['constraint_residual']>=1e-7 or
                (observed['x_sha256'],observed['d_sha256'])!=(row['new_x'],row['new_d'])):
            return discard('different loaded source or physical field')
        if step.shape != (n+2*int(control.soft),):
            return discard('different reduced displacement')
        expected_x, expected_d = control.trial(x,d,step)
        if not (np.array_equal(tx,expected_x) and np.array_equal(td,expected_d)):
            return discard('accepted displacement was not this reduced step')
        old = fine.values.get(row['old_x'])
        new = fine.values.get(row['new_x'])
        if old is None or new is None:
            return discard('a complete original shell gradient is absent from memory')
        go, gn = old[1], new[1]
        if (go.shape != (639,) or gn.shape != (639,) or
                not np.isfinite(go).all() or not np.isfinite(gn).all()):
            return discard('nonfinite or differently sized original shell gradients')
        s = step[:n]
        y = control.W.T @ (gn-go)
        bs = current@s
        bs0 = material@s if current is not material else bs
        sy, sb = float(s@y), float(s@bs)
        ns, ny, nb = (float(np.linalg.norm(v)) for v in (s,y,bs))
        if not np.isfinite([ns,ny,nb,sy,sb]).all():
            return discard('nonfinite measured material work')
        err0=float(np.linalg.norm(y-bs0))
        err=float(np.linalg.norm(y-bs))
        row.update(old_shell_g=raw(go), new_shell_g=raw(gn),
                   step_norm=ns, true_material_secant_norm=ny,
                   raw_H_secant_residual=err0, carried_model_secant_residual=err,
                   true_secant_work=sy, predicted_secant_work=sb,
                   material_secant_updates_before=self.updates)
        tol=64.*np.finfo(float).eps
        if min(ns,ny,nb)<=0. or sy<=tol*ns*ny or sb<=tol*ns*nb:
            return discard('unresolved or nonpositive material curvature on this displacement')
        row.update(raw_H_relative_to_true_secant=err0/ny, carried_relative_to_true_secant=err/ny)
        ratio=sy/sb
        row['curvature_ratio']=ratio
        if not .2<=ratio<=5.:
            return discard('material secant curvature differs by more than a factor of five')
        if err <= 128.*np.finfo(float).eps*max(ny,nb):
            # The existing matrix already represents this measured displacement.
            self.endpoint=(row['new_x'],row['new_d'])
            row['reason']='current search model already matches the measured secant'
            return row
        try:
            correction=np.outer(y,y)/sy-np.outer(bs,bs)/sb
            change=float(np.linalg.norm(correction))
            scale=float(np.linalg.norm(material))
            row.update(correction_frobenius=change, raw_H_frobenius=scale)
            if not np.isfinite([change,scale]).all() or scale<=0. or change>.5*scale:
                return discard('rank-two correction exceeds half the original matrix norm')
            candidate=current+correction
            residual=float(np.linalg.norm(candidate@s-y))
            row['updated_secant_residual']=residual
            if (not np.isfinite(candidate).all() or not np.isfinite(residual) or
                    residual>2.e-8*max(ny,nb,ns*scale*np.finfo(float).eps)):
                return discard('the proposed matrix failed its physical secant identity')
        except (ArithmeticError,MemoryError):
            return discard('the optional search matrix could not be formed')
        self.search=candidate
        self.endpoint=(row['new_x'],row['new_d'])
        self.updates+=1
        row.update(applied=True,reason='measured reduced material BFGS search update',
                   material_secant_updates_after=self.updates,additional_shell_traversals=0)
        return row

def with_material_secants(original):
    """Bind the measured .8 mm corrector; the other fixture owners keep their own code."""
    import inspect
    import contact_H080_compliant_current_path_Newton_4f20805d as owner
    from contact_F15_30deg_fine_4f20805d import check
    check(original is owner.correct and
          sha256(Path(owner.__file__).read_bytes()).hexdigest() ==
          'b140545f5f08e107d1dc86d33141934d4b41bbf98649c0c2b89f1a18ba55445e',
          'Different original 639-coordinate H080 soft-contact corrector')
    body=inspect.getsource(original)
    edits=[
        ('    radius=2.; material=None;age=0;bad=0',
         '    updating=MaterialSecant(control,fine)\n    radius=2.; material=None;age=0;bad=0'),
        ('            age=0;linearization=raw(x)',
         '            updating.clear();updating.source=None\n            age=0;linearization=raw(x)'),
        ('        hc[:n,:n]+=material','        hc[:n,:n]+=updating.at(material,x,d)'),
        ('            x,d,current=tx,td,trial;keep(x,d,o)',
         "            old_x,old_d=x,d\n            x,d,current=tx,td,trial;keep(x,d,o)\n"
         "            try:\n"
         "                event['material_secant']=updating.observe(material,old_x,old_d,v,x,d,o)\n"
         "            except (ArithmeticError,MemoryError):\n"
         "                updating.clear()\n"
         "                event['material_secant']=dict(applied=False,reason='search update unavailable')")]
    for before,after in edits:
        check(body.count(before)==1,'Changed original fixed-control material corrector')
        body=body.replace(before,after)
    scope=dict(original.__globals__,MaterialSecant=MaterialSecant)
    exec(compile(body,owner.__file__+'::measured_material_secants','exec'),scope)
    return scope['correct']

def keep_step_audit(folder,index,event):
    """Keep a small readback of the actual search at this control, including work on refused updates."""
    import json
    import os
    row=event.get('material_secant')
    if row is None:
        return
    file=folder/('material_secant_%03d.json'%index)
    try:
        saved=json.loads(file.read_bytes()) if file.exists() else dict(index=index,first=[],latest=[])
        observed=dict(iteration=event['iteration'],gain_ratio=event['gain_ratio'],
                      original_linearization_x=event['material_linearization'],material_age=event['material_age'],**row)
        if any(r['old_x']==row['old_x'] and r['new_x']==row['new_x'] and r['operator']==row['operator']
               for r in saved['first']+saved['latest']):
            return
        if len(saved['first'])<6:
            saved['first'].append(observed)
        else:
            saved['latest']=(saved['latest']+[observed])[-10:]
        temporary=file.with_suffix('.tmp')
        temporary.write_text(json.dumps(saved,sort_keys=True,indent=2,allow_nan=False)+'\n')
        os.replace(temporary,file)
    except (OSError,ValueError,TypeError,KeyError):
        # The complete original numerical event is recorded independently by the owner's callback.
        return
