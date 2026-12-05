"""Continue the original wall-specific half-amplitude fields with deferred rejected-trial gradients."""
from pathlib import Path

import amplitude_actual_half_fields_mapped_material_resume_4f20805d as mapped
import amplitude_source_trial_energy_read_4f20805d as trials


def run(a,p,tmp):
    numeric,finish=trials.adapter(a)
    try:
        mapped.bind(mapped.run,numeric=numeric,__file__=__file__)(a,p,tmp)
    finally:
        finish()


if __name__=='__main__':
    import py_compile
    for path in (trials.__file__,__file__):
        py_compile.compile(path,doraise=True)
    mapped.bind(mapped.diameter.joint.main,run=run)()
