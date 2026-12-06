"""Continue one 30-degree M13 branch at h=0.00365 from its signed 6600-coordinate material fields."""
from copy import copy
from pathlib import Path
from tempfile import TemporaryDirectory

import fold_a30_K81_M13_actual_roots_from_original_fixed_section_sources_4f20805d as physical
import fold_resume_two_measured_original_material_sources_at_the_saved_cursor_4f20805d as restored

branch, radial, require = physical.branch, physical.radial, physical.require


def run(a, p, tmp):
    role = p['role']
    require(role in ('minimum', 'saddle') and p['case'] == 'K81_M13_connected_pair' and
            radial.sha(Path(restored.__file__)) == p['restore_operator_sha256'], 'Different original branch restorer')
    registered = restored.signed(p['physical_registration'])
    source = dict(registered['archive'], producer_request=registered['producer_request'],
                  producer_entry=registered['producer_entry'], producer_job=registered['producer_job'])
    request = restored.signed(source['producer_request'])
    job = restored.signed(source['producer_job'])
    evidence = restored.signed(p['measured_report'])
    require(registered['archive'] == evidence['archive'] and job['script'] == Path(physical.__file__).name
            and source['producer_entry'] == ['scripts/'+job['script'], radial.sha(Path(physical.__file__))]
            and source['producer_request'][1] in job['args'] and evidence['report']['member'] == p['numerical_report']
            and evidence['identity'] == dict(contract=p['contract'],request_sha256=source['producer_request'][1])
            and (evidence['K'],evidence['M'],evidence['degree'],evidence['h_mm'],evidence['physical'],evidence['fixed_C_S']) ==
                (81,13,30,.00365,6600,6592), 'Different measured space, connected family or producer')
    middle = evidence['interior'][-1]
    require(middle['force_sign'] == -1 and middle['G5_state'] == p['common_negative']
            and middle['parent'] == evidence['original_middle'] and
            evidence['branches']['minimum']['common_middle'] == p['common_negative']
            and evidence['accepted_pair'] is None, 'Different common negative material field')
    start = p['progress']
    if role == 'minimum':
        steps = evidence['branches']['minimum']['steps']
        require(len(steps) == 1 and steps[0]['accepted'] and steps[0]['parent'] == p['common_negative']
                and start['parent']['state_sha256'] == steps[0]['state']
                and start['progress'] == 'points/minimum-M13-02/G3/progress.json'
                and 0 < start['completed'] < start['total'] == 328, 'Different measured incoming minimum field')
    else:
        require('saddle' not in evidence['branches'] and start['state'] == p['common_negative']
                and start['progress'] == 'points/same_middle_M13/G5/progress.json'
                and start['completed'] == start['total'] == 556, 'Different source for the first saddle section')
    if a.resume:
        branch.bound(branch.restore,__file__=__file__)(a,p['contract'],tmp)
    else:
        # This pair's physical identity uses its added endpoint work and its full native matrix.
        install = physical.space.adapt(restored.installation,[(
            "physical['M15_work_request'],\n                                          physical['measured_work_archive']['archive_sha256']",
            "physical['actual_work_archive']['archive_sha256'],\n                                          physical['native_archive']['archive_sha256']")])
        original = dict(evidence, source=evidence['archive'],report_sha256=evidence['report']['sha256'])
        with TemporaryDirectory(dir=tmp) as staging:
            actual = install(a,p,source,request,original,Path(staging))
        require(actual == p['contract'], 'Different original 30-degree numerical identity')
    child = copy(a)
    child.request_sha = source['producer_request'][1]
    child.resume = None
    execute = physical.space.adapt(physical.run,[(
        '        for role in work.ROLES:', "        require(mid['sha'] == expected_middle, 'Different restored M13 middle')\n        for role in (selected_role,):")],
        selected_role=role,expected_middle=p['common_negative'])
    return execute(child,request,tmp)


if __name__ == '__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
