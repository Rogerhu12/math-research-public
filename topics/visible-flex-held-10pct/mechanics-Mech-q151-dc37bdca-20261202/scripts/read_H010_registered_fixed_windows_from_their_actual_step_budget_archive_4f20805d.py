"""Read a completed selected-control calculation and keep one signed, compact record for each field."""
import argparse
from pathlib import Path
from types import SimpleNamespace

import read_H010_45_selected_fixed_amplitude_material_sources_and_responses_4f20805d as archive
import read_H010_material_windows_and_a60_affine_saddle_archive_stop_4f20805d as output


def run(a):
    plan=archive.original.registered([str(a.request),a.request_sha])
    original=archive.original.registered(plan['original_window'])
    archive.require(archive.curve.radial.sha(Path(archive.__file__))==plan['reader_sha256']
        and archive.curve.radial.sha(Path(output.__file__))==plan['output_sha256']
        and (original['body'],original['h_mm'],original['degree'])==('H010',.1,plan['degree']) and
        original['selected_controls']==plan['controls'] and plan['archive']['archive_name']==
        'q151-extension-'+str(plan['archive']['run_id'])+'-1-'+plan['case'],
        'Different original selected-control archive')
    target=SimpleNamespace(**vars(archive.curve))
    def write(path,data):
        if path.name=='actual_selected_fixed_amplitude_sources_and_responses.json':
            output.short_files(a,data)
        else:
            archive.curve.save_summary(path,data)
    target.save_summary=write
    archive.curve.shared.held.native.bind(archive.main,curve=target)(a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for flag in ('grid-dir','out','request'):parser.add_argument('--'+flag,type=Path,required=True)
    parser.add_argument('--request-sha',required=True)
    run(parser.parse_args())
