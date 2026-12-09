"""Read the held material field, original model quality and recovered M16 frame inputs."""
import argparse
import json
from pathlib import Path
from unittest.mock import patch

import read_H040_soft_free270_fine_gram_field_after_exact_embedded_K20_ancestry_4f20805d as earlier
import contact_H040_soft_free270_resume_the_fine_gram_field_with_the_original_M16_phase_frame_4f20805d as source

HERE=Path(__file__).resolve()
SCHEMA='q151-read-H040-fine-gram-with-recovered-M16-phase-v1'
EARLIER=['scripts/read_H040_soft_free270_fine_gram_field_after_exact_embedded_K20_ancestry_4f20805d.py',
         'e8ab4657d219d32ba4dc5389761eca082132d0a18e2bc55cc699787ee92a3949']
first=earlier.first
quality_reader=earlier.quality_reader
base=quality_reader.base


def with_phase(book,registration,arc):
    # The original reader inserts verify_evidence for this actual producer when
    # it binds its archive. Keep that callable when validating the older K20 sources.
    original=base.call_in_scope(earlier.with_k20,source=source,output_dir=output_dir,
                                verify_evidence=verify_evidence)
    detail,verified=original(book,registration,arc)
    name=source.phase_input.RECEIPT
    if name not in book.names:
        detail.update(M16_pressure_frame=None,M16_pressure_frame_source=None)
        return detail,False
    value,ref=book.doc(name)
    source.verify_phase(value,ref,registration)
    parts=value['preserved_phase_members']
    numeric={
        'phase_reference_border.npz':'0f77c890c253e79b978cc8f0d74a2a06d74d3100ae4d1d7d18ec0b6845c9e34a',
        'phase_allowed_columns.npz':'622f6f794728444e3cf74000ca7f8cf60839cb8fd1deb599789a210d6c99e168',
    }
    seen=set()
    index=None
    for row in parts:
        body,actual=book.read(row[0])
        source.check(actual==row,'Different retained phase input container')
        key=Path(row[0]).name
        if key=='phase_frame.json':
            index=json.loads(body)
        else:
            source.check(key in numeric and row[2]==numeric[key],'Different original phase matrix block')
            seen.add(key)
    source.check(index and seen==set(numeric) and
                 (index['A'],index['W'],index['H0'])==tuple(value['phase']['recovered_frame'][k] for k in ('A','W','H0')),
                 'Incomplete original M16 phase frame in this physical archive')
    detail.update(M16_pressure_frame=value,M16_pressure_frame_source=ref)
    return detail,verified


def read(a):
    q=source.signed([str(a.plan),a.plan_sha256])
    source.check(q['earlier_reader']==EARLIER and source.digest(Path(earlier.__file__))==EARLIER[1]
                 and q['quality_reader']==earlier.QUALITY_READER and
                 source.digest(Path(quality_reader.__file__))==earlier.QUALITY_READER[1],
                 'Different original fine-Gram material reader')
    selected=base.call_in_scope(quality_reader.read,w=source,HERE=HERE,SCHEMA=SCHEMA)
    evidence=base.call_in_scope(with_phase,output_dir=a.out)
    with patch.object(first,'outer_evidence',evidence):
        return selected(a)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','out'):cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    read(cli.parse_args())
