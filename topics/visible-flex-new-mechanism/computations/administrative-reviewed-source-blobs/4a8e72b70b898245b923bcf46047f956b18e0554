"""Restore the paid sign table once, select a new same-side fifth response, and fit both physical legs."""
import argparse
import json
from pathlib import Path
from r935_a_same_side_fifth_work_search_at_a_coupled_secondary_meridian_eigenvalue import choose
from r935_the_full_radial_projection_in_the_regular_secondary_meridian_inverse import Resolvent
from r935_choose_a_new_octic_by_a_secondary_mode_and_continue_the_entire_closed_physical_body import run


def main(cfg,original,scan_file,out):
    prior=json.loads(scan_file.read_text())
    ref=cfg['archived_scan']
    if (prior['fixed_metric_sha256']!=ref['metric'] or prior['exclusive_science_ns']!=ref['cost_ns'] or
            [b['accepted'] for b in prior['branches']]!=ref['branch_updates']):
        raise ValueError('the immutable octic sign table and branch records disagree')
    def select(c,pay,record,save):
        record.append(dict(inherited_static_record=ref,source_shape_records=len(prior['shape_scans'])))
        save()
        return choose(prior,c,pay,record,save)
    run(cfg,original,out,chooser=select,validation_factory=Resolvent)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for arg in ('config','inputs','prior','output'):
        parser.add_argument('--'+arg,required=True,type=Path)
    a=parser.parse_args();main(json.loads(a.config.read_text()),a.inputs,a.prior,a.output)
