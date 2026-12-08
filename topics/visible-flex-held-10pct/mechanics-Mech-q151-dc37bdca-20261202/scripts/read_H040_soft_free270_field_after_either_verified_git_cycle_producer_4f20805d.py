"""Read an actual H040 material archive from either signed Git-cycle fine-Gram producer."""
import argparse
from pathlib import Path
from types import FunctionType
from unittest.mock import patch

import contact_H040_soft_free270_continue_the_verified_git_cycle_field_and_material_search_4f20805d as continued
import read_H040_soft_free270_fine_gram_field_after_the_original_cycle_from_fixed_git_4f20805d as first

HERE = Path(__file__).resolve()
SCHEMA = 'q151-read-h040-field-after-either-signed-cycle-producer-v1'


def call_in_scope(function, **different):
    return FunctionType(function.__code__, dict(function.__globals__, **different),
                        function.__name__, function.__defaults__, function.__closure__)


def validate_outer_producer(receipt):
    return continued.verified_source_request(receipt)


def read(a):
    q = first.producer.signed([str(a.plan), a.plan_sha256])
    first.check(q['original_cycle_reader'] == continued.FIRST_READER and
                q['original_cycle_reader'] == [str(Path(first.__file__).resolve().relative_to(first.BASE)),
                                               first.producer.digest(Path(first.__file__))] and
                q['continuation_worker'] == [str(continued.HERE.relative_to(first.BASE)),
                                             first.producer.digest(continued.HERE)],
                'Different signed material reader or continuation implementation')
    actual_source = continued.source_implementation(q['producer'])
    # Reuse the same job, source and member checks. Only the actual signed entry and its
    # version of expected_origin differ between the two producers.
    binding = call_in_scope(first.archive_binding, transport=actual_source)
    registration = call_in_scope(first.actual_producer, HERE=HERE, SCHEMA=SCHEMA,
                                 archive_binding=binding)
    identity = call_in_scope(first.saved_identity, transport=actual_source)
    verify = call_in_scope(first.verify_evidence, transport=actual_source, saved_identity=identity)
    evidence = call_in_scope(first.outer_evidence, transport=actual_source, verify_evidence=verify)
    with patch.object(first, 'actual_producer', registration), patch.object(first, 'outer_evidence', evidence):
        return first.read(a)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('plan', 'grid-dir', 'out'):
        parser.add_argument('--'+key, type=Path, required=True)
    parser.add_argument('--plan-sha256', required=True)
    read(parser.parse_args())
