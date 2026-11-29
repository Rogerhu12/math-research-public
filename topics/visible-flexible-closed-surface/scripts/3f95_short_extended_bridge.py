"""Run the same fully clamped two-mouth solver from the .22 Cauchy extension."""
import importlib.util
from pathlib import Path

spec=importlib.util.spec_from_file_location('clamped_extended',Path(__file__).with_name('3f95_short_curvature_bridge.py'))
module=importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
module.upper.L=.22
if __name__=='__main__':module.main()
