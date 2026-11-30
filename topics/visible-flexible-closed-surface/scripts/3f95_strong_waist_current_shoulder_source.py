"""Explicit same-run M108 shoulder reader for the 16/32/64/128 two-band stages.

Set R395_CURRENT_SHOULDER to the newly produced M108 archive. Pass this file to
the band solver or exchange solver through --parent-source. Every generated
band then tags its own shoulder archive. The complete R395 target is unchanged.
"""
import importlib.util
import os
from pathlib import Path


def module(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name + '.py'))
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


choice = module('3f95_strong_waist_spacetime_parent_choice')
source = module('3f95_strong_waist_complete_rolled_shoulder')
EXPECTED = choice.check_shoulder(Path(os.environ['R395_CURRENT_SHOULDER']))
source.EXPECTED = EXPECTED
Outer = source.Outer
ORDERS = source.ORDERS
checks = source.checks
