"""Resume R931 from the compact physical checkpoint and classify every original coincident mark before any full chart."""
import argparse
import hashlib
import json
import io
from zipfile import ZipFile
from r754_ranged_zip import RangedArchive
from pathlib import Path
import shutil
import sys
import numpy as np
from r851_native_paid_book import aid,save_json
import r931_bounded_registered_coordinates_before_full_shell_linearization as solver
from r931_all_sampled_marked_contacts_with_declared_material_identity import measure

BASE=solver.Candidate
ORIGINAL_ASSESS=solver.assessment
ORIGINAL_GOOD=solver.good
FAILED_Q='981be25a3c2473f3f00de066cc9caed059e577130e9ca452c0bf734161de63cd'
DIAG=solver.ROOT/'named-material-point-diagnosis'


class Candidate(BASE):
    def transition_geometry(self,controls):
        self.named_contacts=measure(self.world.book,controls,self.world.order,self.world.widths,self.tau)
        return self.named_contacts

    def exact_known_pairs(self,q,insertion):
        self.named_contacts=None
        result=super().exact_known_pairs(q,insertion)
        data=self.named_contacts
        if data is None:
            result['represented_distinct_contact_count']=None
        else:
            result.update(represented_distinct_contact_count=data['distinct_contact_count'],
                          canonical_coincidences=data['canonical_exact_position_groups'],
                          legacy_coincidences=data['legacy_exact_position_groups'])
        return result


def assess(host,models,settings,port,q,a,b,options):
    polar=port.exact_known_pairs(q,b)
    z=solver.pack(q,a,b);identity=aid(z)
    d=port.named_contacts
    if d is not None:
        DIAG.mkdir(parents=True,exist_ok=True)
        output={k:d[k] for k in ('legacy_exact_position_groups','canonical_exact_position_groups',
                                 'distinct_contact_count','old_radial_labels','radial_label','angular_label',
                                 'ordered_ball_worst','violations_by_sign','marked_pair_diagnostics')}
        output.update(q_id=identity,actual_full_insertion=bool(b==1),insertion=float(b),
                      complete_active_vector=z.tolist(),full_analytic_self_intersection_proved=False)
        save_json(DIAG/(identity['sha256']+'.json'),output)
        if not (DIAG/'starting-shape.json').is_file():
            if identity!=dict(dtype='<f8',shape=[462],sha256=FAILED_Q):raise ValueError('the original failed physical shape was not restored')
            save_json(DIAG/'starting-shape.json',output)
    current=ORIGINAL_ASSESS(host,models,settings,port,q,a,b,options)
    n=polar['represented_distinct_contact_count']
    reject=bool(b==1 and (n is None or n>0))
    current['named_material_contact_reject']=reject
    gate=2+int(n or 0) if reject else 0
    current['geometry']=np.r_[current['geometry'],gate]
    current['rank']=[int(np.sum(current['geometry']>1)),float(np.max(current['geometry'])),
                     float(max(current['eta'])),float(sum(current['rms']))]
    return current


def good(trial,prior,options):
    return not trial['named_material_contact_reject'] and ORIGINAL_GOOD(trial,prior,options)


def main():
    sys.set_int_max_str_digits(1000000)
    p=argparse.ArgumentParser()
    for k in ('request','config','parent-head'):p.add_argument('--'+k,required=True)
    p.add_argument('--parent-run',type=int,required=True)
    args=p.parse_args();req=solver.read(Path(args.request));cfg=Path(args.config)
    if hashlib.sha256(cfg.read_bytes()).hexdigest()!=req['source_sha256'][str(cfg)]:raise ValueError('different bound schedule')
    expected=dict(run_id=46320860082,head_sha='60043e04d304056e38927a4e60213651a0f576b0',artifact_id=15334398178,
                  artifact_bytes=32298,artifact_sha256='ad5d6172936dc405bb2699fca10d2fa95f137832dc216223eff9a5db083e7059')
    if (args.parent_run,args.parent_head)!=(expected['run_id'],expected['head_sha']):raise ValueError('different compact failed run')
    with RangedArchive(expected,authenticated=True) as archive:original=archive.read()
    if len(original)!=expected['artifact_bytes'] or hashlib.sha256(original).hexdigest()!=expected['artifact_sha256']:
        raise ValueError('whole compact failed checkpoint differs')
    with ZipFile(io.BytesIO(original)) as archive:
        native=json.loads(archive.read('subspace-state.json'))
    prior=solver.compact_parent(args.parent_run,args.parent_head)
    if solver.read(prior)!=native:raise ValueError('state differs between whole compact archive and restored member')
    old=solver.read(prior)
    if (old.get('q_id')!=dict(dtype='<f8',shape=[462],sha256=FAILED_Q) or old.get('accepted')!=[]
            or aid(np.asarray(old['z'],dtype='<f8'))!=old['q_id']):
        raise ValueError('different compact checkpoint of the failed R931 measurement')
    proof=solver.read(solver.ROOT/'original-90-control-proof'/'received.json')
    if proof['original']!=req['scope']['public_R931_control_evaluation']['whole'] or proof['signed_count']!=90:
        raise ValueError('missing original public R931 control table')
    solver.Candidate=Candidate;solver.assessment=assess;solver.good=good
    try:
        solver.solve(req,solver.read(cfg),prior)
    finally:
        if DIAG.is_dir():
            solver.COMPACT.mkdir(parents=True,exist_ok=True)
            shutil.copytree(DIAG,solver.COMPACT/'named-material-point-diagnosis',dirs_exist_ok=True)


if __name__=='__main__':main()
