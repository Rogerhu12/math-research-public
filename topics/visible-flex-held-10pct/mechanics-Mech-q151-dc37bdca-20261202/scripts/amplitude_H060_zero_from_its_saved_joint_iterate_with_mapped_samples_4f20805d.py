"""Continue the measured common-zero field with its saved inverse and reusable material samples."""
import json
from pathlib import Path
from unittest.mock import patch

import amplitude_H060_common_zero_field_fixed_CS_joint_24_material_directions_4f20805d as original

curve,require=original.curve,original.require
digest=curve.radial.sha
HERE=Path(__file__).resolve()
ORIGINAL='71e021063efd534d1280b177056bb311b6d3da81e7e397fe50282c26e9547c0b'
PHYSICS='0771b673d4d82871a5b752da52efc5a13fd0074619dd6f20d1467226711c2a1b'
MAPPED='1058c357336a7624dbde3932ab1dbc07bbfa6f883f5831df8f2ade1fdab0358a'


def run(a,p,tmp):
    require(digest(Path(original.__file__))==ORIGINAL and a.plan_sha==PHYSICS and a.resume and
            digest(Path(curve.transport.mapped.__file__))==MAPPED,'Different common-zero solver or material transport')
    resume=curve.resume
    point=original.zero_point

    def previous_state(a,contract,tmp):
        run,attempt,case,_,_=a.resume.split('/')
        name=a.base/'results/runs'/run/('extension-'+attempt+'-'+case)/'run.json'
        receipt=json.loads(name.read_bytes())
        entry=Path(original.__file__) if receipt['script_sha256']==ORIGINAL else HERE
        require(digest(entry)==receipt['script_sha256'] and PHYSICS in receipt['job']['args'],
                'Different original zero-field continuation')
        return curve.source.native.bind(resume,__file__=str(entry))(a,contract,tmp)

    def mapped_point(corrected):
        solve=point(corrected)
        def solve_with_samples(a,folder,i,degree,contract,model,*fields):
            require(i==24 and degree==90 and model.size==3009 and model.h==.6,'Different common physical field')
            cache=None
            previous=getattr(model,'sample_cache',None)
            try:
                if previous is None:
                    try:
                        cache=curve.transport.mapped.MappedSampleCache(model,dict(contract=contract,size=3009),
                            parent=tmp,audit_path=a.out/'zero_mapped_samples.json')
                        cache.original=model.uncached_sample
                        model.sample_cache=cache
                    except OSError as exc:
                        curve.radial.save(a.out/'zero_sample_storage_unavailable.json',dict(reason=str(exc)))
                return solve(a,folder,i,degree,contract,model,*fields)
            finally:
                model.sample_cache=previous
                if cache is not None:
                    cache.close()
        return solve_with_samples

    # The original numeric resume owner remains the physical entry that wrote the saved force and inverse.
    with patch.object(curve,'resume',previous_state),patch.object(original,'zero_point',mapped_point):
        return original.run(a,p,tmp)


if __name__=='__main__':
    curve.source.native.bind(original.joint.main,run=run)()
