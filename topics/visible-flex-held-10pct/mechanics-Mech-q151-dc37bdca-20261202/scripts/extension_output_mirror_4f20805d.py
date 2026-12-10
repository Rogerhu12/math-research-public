"""Select small Git mirrors without changing the complete run inventory or artifact."""
import argparse
import hashlib
import json
from pathlib import Path


def read_object(path):
    try:
        obj = json.loads(path.read_bytes())
    except (OSError, UnicodeError, ValueError):
        return {}
    return obj if isinstance(obj, dict) else {}


def accepted_point_duplicate(path):
    if path.name not in ('progress.json', 'predictor_choice.json') or path.parent.parent.name != 'points':
        return False
    point = read_object(path.with_name('point_result.json'))
    if not (point.get('schema') == 'q151-stepwise-positive-curve-v1'
            and point.get('source_stationarity_both') is True
            and point.get('chain_source_qualified') is True
            and point.get('G3_status') == 'G3_assessed'):
        return False
    field = point.get('field')
    parent = point.get('actual_previous_parent')
    if not (isinstance(field, dict) and field.get('x_sha256') and field.get('npz_sha256')
            and isinstance(parent, dict) and point.get('node_contract')):
        return False
    detail = read_object(path)
    if path.name == 'progress.json':
        return (detail.get('status') == 'G3_assessed' and detail.get('G3_valid') is True
                and detail.get('contract') == point['node_contract'] and detail.get('field') == field
                and detail.get('actual_previous_parent') == parent)
    predicted_from = detail.get('actual_parent')
    predecessor = parent.get('field')
    return (detail.get('only_an_initial_condition') is True
            and detail.get('corrected_field_separately_published') is True
            and isinstance(predicted_from, dict) and isinstance(predecessor, dict)
            and bool(predecessor.get('x_sha256')) and predicted_from.get('last') == predecessor['x_sha256'])


def archived_completed_fold_index(path):
    """Keep the signed bank in Git; the official artifact retains its full index."""
    if tuple(path.parts[-4:]) != ('states', 'blocks', 'full_section', 'index.json'):
        return False
    bank_path = path.parents[3] / 'source_block_receipts.json'
    if path.is_symlink() or bank_path.is_symlink():
        return False
    try:
        raw = path.read_bytes()
        if len(raw) >= 100000:
            return False
        obj = json.loads(raw)
        bank = read_object(bank_path)
        if not isinstance(obj, dict) or bank.get('schema') != 'q151-fold-block-bank-v1':
            return False
        if (obj.get('schema') != 'q151-source-fold-blocks-v1'
                or obj.get('phase') != 'full_section'
                or type(obj.get('total')) is not int
                or obj['total'] not in (328, 556)
                or obj.get('completed') != obj['total']):
            return False
        indexes = bank.get('indexes')
        receipt = indexes.get('full_section') if isinstance(indexes, dict) else None
        if not isinstance(receipt, dict):
            return False
        contract = obj.get('contract_sha256')
        return (isinstance(contract, str) and len(contract) == 64
                and receipt.get('path') == 'states/blocks/full_section/index.json'
                and receipt.get('sha256') == hashlib.sha256(raw).hexdigest()
                and receipt.get('contract_sha256') == contract
                and receipt.get('completed') == obj['total']
                and receipt.get('total') == obj['total'])
    except (OSError, UnicodeError, ValueError, TypeError, IndexError):
        return False


def mirror_in_git(path, size, archive_id):
    if path.suffix == '.png':
        return size < 5_000_000
    if size >= 1_000_000 or not (path.suffix in ('.json', '.csv') or path.name.endswith('.json.gz')):
        return False
    if (archive_id.isdigit() and int(archive_id) > 0
            and archived_completed_fold_index(path)):
        return False
    if (path.name == 'registered_blob_prefetch.json' and size < 100000
            and archive_id.isdigit() and int(archive_id) > 0):
        try:
            from prefetch_registered_short_git_blobs_4f20805d import SUMMARY_FILENAME, transport_summary
        except ImportError:
            return True
        summary_path = path.with_name(SUMMARY_FILENAME)
        if summary_path.is_file() and not summary_path.is_symlink():
            try:
                raw = path.read_bytes()
                original = json.loads(raw)
                expected = transport_summary(original, raw) if isinstance(original, dict) else None
                if expected is not None and read_object(summary_path) == expected:
                    return False
            except (OSError, ValueError, TypeError):
                pass
    return not (archive_id.isdigit() and int(archive_id) > 0 and accepted_point_duplicate(path))


# Share the identical deferred-key dictionary only when every byte can be restored.
# The status remains explicitly deferred. New errors or any changes use the full record.
REPEATED = 'results/runs/48561860356/extension-1-read-H060-original-ordered-paired-material-fold-671/source_manifest_merge_4f20805d.json'
REPEATED_BYTES = '3d3766c6165461056890b4a7dd192c20929a184a4de1e61753c7bd01ffad9d77'
REPEATED_REF = '2d08f22442bf812226da335ea6b0709b99abf642'
SHARED = ('verified_receipt_sha256','deferred_receipts','identical_keys')


def expand_deferred(obj, template):
    if obj.get('shared_unchanged_fields') != [REPEATED_REF, REPEATED, REPEATED_BYTES]:
        raise ValueError('Different immutable dictionary')
    if hashlib.sha256(template).hexdigest() != REPEATED_BYTES:
        raise ValueError('Different original merge document')
    baseline = json.loads(template)
    return {k:baseline[k] if k in SHARED else obj[k] for k in baseline}


def repeated_fields(path, obj):
    if not (obj.get('publication') == 'with_deferred_items' and
            obj.get('original_manifest_sha256') == obj.get('result_manifest_sha256') and
            obj.get('added_keys') == [] and obj.get('retained_different_keys') == []):
        return False
    if len(path.parents) < 5 or path.name != 'source_manifest_merge_4f20805d.json':
        return False
    template_path = path.parents[4] / REPEATED
    if template_path == path or not template_path.is_file() or template_path.is_symlink():
        return False
    tmp = path.with_suffix('.repeat.tmp')
    try:
        template = template_path.read_bytes()
        omitted = {k:v for k,v in obj.items() if k not in SHARED}
        omitted.update(shared_unchanged_fields=[REPEATED_REF,REPEATED,REPEATED_BYTES],
                       deferred_count=len(obj['deferred_receipts']))
        restored = expand_deferred(omitted,template)
        if (restored != obj or
                (json.dumps(restored,indent=2,ensure_ascii=False)+'\n').encode('utf-8') != path.read_bytes()):
            return False
        tmp.write_text(json.dumps(omitted,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
        tmp.replace(path)
        return True
    except (OSError, KeyError, ValueError, TypeError):
        return False
    finally:
        tmp.unlink(missing_ok=True)


def compact_unchanged_manifest(path):
    obj = read_object(path)
    if repeated_fields(path, obj):
        return
    verified = obj.get('verified_receipt_sha256')
    identical = obj.get('identical_keys')
    before = obj.get('original_manifest_sha256')
    if not (obj.get('schema') == 'q151-owned-manifest-publication-v1'
            and obj.get('session') == 'Mech-q151-4f20805d-20261202' and obj.get('publication') == 'synchronized'
            and isinstance(before, str) and len(before) == 64 and before == obj.get('result_manifest_sha256')
            and obj.get('added_keys') == [] and obj.get('retained_different_keys') == []
            and obj.get('deferred_receipts') == {} and isinstance(verified, dict) and isinstance(identical, list)):
        return
    obj['compact_original_bytes_sha256'] = hashlib.sha256(path.read_bytes()).hexdigest()
    obj['verified_receipt_count'] = len(obj.pop('verified_receipt_sha256'))
    obj['identical_key_count'] = len(obj.pop('identical_keys'))
    tmp = path.with_suffix('.compact.tmp')
    try:
        tmp.write_text(json.dumps(obj, indent=2) + '\n', encoding='utf-8')
        tmp.replace(path)
    except OSError:
        # The full receipt is still suitable for publication when compact output cannot be installed.
        pass


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('status', type=Path)
    compact_unchanged_manifest(parser.parse_args().status)
