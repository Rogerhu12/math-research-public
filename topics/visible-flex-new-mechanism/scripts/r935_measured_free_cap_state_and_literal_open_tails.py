"""Read one measured spatial parent with its actual controls and preserve its tested finite endpoint."""
from hashlib import sha256
from zipfile import ZipFile
import json
import numpy as np
from r885_complete_named_scientific_operands import raw,sha
from r935_right_invariant_frame_with_free_cap_displacements import Rates,VelocityBody,VelocityMesh
from r935_free_translated_caps_and_cartesian_fields_over_a_measured_shell import ConstantTailRates
from r935_restore_the_actual_equatorial_spatial_trial_and_its_registered_controls import restore as gauss_parent


def report(path,card):
    if path.stat().st_size!=card['size'] or sha256(path.read_bytes()).hexdigest()!=card['sha256']:
        raise ValueError('incorrect natural parent archive')
    with ZipFile(path) as z:
        names=[n for n in z.namelist() if n.split('/')[-1]=='summary.json']
        if len(names)!=1:raise ValueError('one complete native result required')
        rec=json.loads(z.read(names[0]))
    if ('error' in rec or [len(rec['accepted']),len(rec['trials'])]!=card['counts'] or
        [sum(rec['calls'].values()),sum(rec['exclusive_ns'].values())]!=card['paid']):
        raise ValueError('unexpected natural parent result or accounting')
    return rec


class Parent:
    def __init__(self,S,old,mesh,cohort,card,summary):
        self.S=S;self.old=old;self.mesh_type=mesh;self.cohort=cohort;self.card=card;self.summary=summary
        self.book=S.book;self.base=S.base
    def mesh(self,g,b):return self.mesh_type(self.S,g,b)
    def tag(self):return ['selected measured physical parent, literal poses on open collars',self.cohort,self.card,self.S.tag()]
    def end(self,s):
        return self.S.basis.end(self.S.q[s])
    def comparison(self,g,b):
        M=self.mesh(g,b)
        if self.old is self.S:return dict(maximum_difference=[0.]*6,source_moved=False)
        A=self.mesh_type(self.old,g,b);d=np.max(abs(M.Y-A.Y),axis=(0,2))
        return dict(maximum_difference=d.tolist(),source_moved=bool(np.any(d!=0)),
                    measured_parent_scene=self.summary['scene'],literal_tail_analytic_source_has_new_identity=True)


def recover(F,c,files):
    card=c['new_measured_parent'];result=report(files[-1],card);mode=c['measured_family']
    if mode!='free body rates':raise ValueError('the measured 53-operation input is required')
    A,_,_,_,_=gauss_parent(F,c,files[:-1]);q=np.asarray(result['current'])
    old=VelocityBody(A,Rates(c['velocity_fields']),q)
    S=VelocityBody(A,ConstantTailRates(c['velocity_fields']),q);mesh=VelocityMesh
    if result['parent']['scene']!=sha(raw(A.tag())):raise ValueError('wrong incoming equatorial shot')
    if result['material']!=F.tag() or sha(raw(old.tag()))!=result['scene']:raise ValueError('physical source identity mismatch')
    return Parent(S,old,mesh,mode,card,result)
