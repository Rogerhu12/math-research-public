"""Read the original 2453 field, measured direction quality, and K20 ancestry source."""
import argparse
from pathlib import Path
from unittest.mock import patch

import contact_H040_soft_free270_fine_gram_with_the_exact_embedded_K20_parent_4f20805d as source
import read_H040_soft_free270_fine_gram_material_field_and_measured_model_quality_4f20805d as quality_reader

HERE = Path(__file__).resolve()
SCHEMA = 'q151-read-h040-free270-with-embedded-k20-ancestry-v1'
QUALITY_READER = ["scripts/read_H040_soft_free270_fine_gram_material_field_and_measured_model_quality_4f20805d.py","f29f434232315fb9989b2ed9e08b0591dd39fda0d2c6acabed20703b935a9730"]
first = quality_reader.first


def with_k20(book, reg, arc):
    # The source-only branch also records the available original STOP when the
    # solver stopped before K24 or its native cycle proof could be completed.
    origin, origin_ref = book.doc(source.ORIGIN) if source.ORIGIN in book.names else (None,None)
    cycle, cycle_ref = book.doc(source.CYCLE_RECEIPT) if source.CYCLE_RECEIPT in book.names else (None,None)
    original = dict(origin=origin,origin_source=origin_ref,cycle=cycle,cycle_source=cycle_ref)
    native_verified = verify_evidence(original,reg,arc)
    name = source.ancestry.RECEIPT
    record, reference = book.doc(name) if name in book.names else (None,None)
    original.update(k20_ancestry=record,k20_ancestry_source=reference)
    if record is not None:
        source.check(native_verified,'K20 ancestry requires its actual native member')
        source.verify_link(record,reference,reg)
    completions, delivered = [], {}
    for old in source.ORIGINAL_ARCHIVES:
        key = str(old['archive_id'])
        label = source.delivery_name(old['archive_id'])
        if label not in book.names:
            completions.append(False)
            continue
        detail, identity = book.doc(label)
        completions.append(source.verify_delivery(detail,identity,reg,old))
        body = source.canonical(detail)+b'\n'
        output_dir.mkdir(parents=True,exist_ok=True)
        (output_dir/label).write_bytes(body)
        delivered[key] = dict(source=identity,delivery=detail['first_delivery']['delivery'],
                              successful_original_opens=detail['successful_original_opens'],
                              actual_container_verified=detail['first_delivery']['actual_container_verified'])
    original['original_archive_deliveries'] = delivered
    return original,native_verified and record is not None and all(completions)


def read(a):
    plan = source.signed([str(a.plan),a.plan_sha256])
    source.check(plan['quality_reader']==QUALITY_READER and source.digest(Path(quality_reader.__file__))==QUALITY_READER[1],
                 'Different original directional feedback reader')
    base = quality_reader.base
    # base.read supplies the exact source-specific verify_evidence global when
    # binding the outer reader. The inherited field and feedback readers stay live.
    selected = base.call_in_scope(quality_reader.read,w=source,HERE=HERE,SCHEMA=SCHEMA)
    evidence = base.call_in_scope(with_k20,output_dir=a.out)
    with patch.object(first,'outer_evidence',evidence):
        return selected(a)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir'):
        cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    read(cli.parse_args())
