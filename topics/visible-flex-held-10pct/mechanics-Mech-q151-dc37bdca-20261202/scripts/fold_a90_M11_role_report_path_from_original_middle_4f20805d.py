"""Resume a measured M11 branch with its original source blocks and numerical fields."""
import inspect
import json
from pathlib import Path

import fold_a90_M11_follow_original_measured_branch_4f20805d as original

RECEIPT = 'results/runs/47524046145/extension-1-a90-M11-read-two-original-continuation-stops-and-recovered-source-cursors/output/original_M11_continuation_diagnostics.json'
RECEIPT_SHA = 'aff13d9520526d258c56a1d952cd8f4f4c53505224581ca77a3bb424e5b758f0'
ORIGINAL_ENTRY_SHA = 'b7c94a96bf6a3a98a1d24caf764fe4c93a142c41ed02f25537ebb46736452eea'


def run(a, plan, temporary):
    original.require(original.radial.sha(Path(original.__file__)) == ORIGINAL_ENTRY_SHA and
                     original.radial.sha(a.base / RECEIPT) == RECEIPT_SHA,
                     'Different M11 source program or original stop records')
    records = json.loads((a.base / RECEIPT).read_bytes())
    matches = [row for row in records if row['role'] == plan['role'] and
               row['original_role_request'][1] == a.request_sha]
    original.require(len(matches) == 1, 'Different branch or physical plan')
    record = matches[0]
    error = record['failure_records']['incomplete.json']['record']
    original.require(record['new_equilibrium_evaluations'] == 0 and
                     error['exception'] == 'TypeError' and
                     error['reason'] == "unsupported operand type(s) for +: 'PosixPath' and 'str'" and
                     all(x['same_as_original_M11'] for x in record['retained_source_indexes']) and
                     all(x['same_as_original_M11'] for x in record['retained_states']),
                     'The original archive cannot replace the measured partial fields')
    source = inspect.getsource(original.run)
    before = "a.out/'M11_connected_'+role+'.json'"
    after = "a.out/('M11_connected_'+role+'.json')"
    original.require(source.count(before) == 1, 'Different role report path expression')
    namespace = dict(original.run.__globals__, __file__=__file__)
    exec(compile(source.replace(before, after), __file__ + '::M11_branch', 'exec'), namespace)
    return namespace['run'](a, plan, temporary)


if __name__ == '__main__':
    original.branch.bound(original.branch.main, __file__=__file__, run=run)()
