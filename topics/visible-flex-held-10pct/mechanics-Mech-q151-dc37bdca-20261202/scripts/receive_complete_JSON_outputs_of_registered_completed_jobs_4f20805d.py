"""Copy the exact JSON bytes of one signed, completed Actions job."""
import argparse
import ast
import hashlib
import importlib.util
import json
import os
from pathlib import Path, PurePosixPath
from stat import S_ISLNK
from tempfile import TemporaryDirectory, NamedTemporaryFile
import time
import urllib.error
import urllib.request
from zipfile import ZipFile

BASE = Path(__file__).resolve().parents[1]
SCHEMA = 'q151-exact-completed-job-json-delivery-v1'
RECEIPT = 'received_original_completed_job_JSON_members.json'
TRANSPORT = ('scripts/receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d.py',
             '593e9ea1b2ff8c34362da277bddc71b0ee4568c3bea64606b1f2553171000491')
RATE = ('scripts/recover_artifacts_with_official_rate_limit_wait_4f20805d.py',
        '3f4871a046ed8c278993fe8c53ac014bf0152dedff678831e0c95441e07b7819')
RECOVER_SHA = 'e00dc492192dabf4816ccf776523b4083595dd2ea5a4be23c0a6b98368eaf51a'


def check(ok, message):
    if not ok:
        raise ValueError(message)


def digest(body):
    return hashlib.sha256(body).hexdigest()


def signed(ref):
    name, expected = ref
    path = BASE / name
    check(path.resolve().is_relative_to(BASE) and digest(path.read_bytes()) == expected,
          'Different registered source: ' + name)
    return path, path.read_bytes()


def module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def original_download(p, target):
    path, body = signed(TRANSPORT)
    rate_path, _ = signed(RATE)
    recovery_path = BASE.parent / 'scripts/resume_a1252693/recover_artifacts.py'
    check(digest(recovery_path.read_bytes()) == RECOVER_SHA, 'Different original artifact helper')
    recovery = module(recovery_path, '_q151_exact_json_original_recovery')
    rate = module(rate_path, '_q151_exact_json_official_rate_wait')
    tree = ast.parse(body, filename=str(path))
    selected = [n for n in tree.body if isinstance(n, ast.FunctionDef) and
                n.name in ('require', 'archive_download')]
    check(len(selected) == 2 and {n.name for n in selected} == {'require', 'archive_download'},
          'Different registered transport functions')
    scope = dict(recover=recovery, urllib=urllib, hashlib=hashlib)
    exec(compile(ast.Module(body=selected, type_ignores=[]), str(path), 'exec'), scope)
    original_open = urllib.request.OpenerDirector.open
    waiter = rate.RateWait(original_open, time.time() + rate.WAIT_BUDGET_SECONDS)
    def limited_open(opener, fullurl, *args, **kwargs):
        return waiter.open(opener, fullurl, *args, **kwargs)
    try:
        urllib.request.OpenerDirector.open = limited_open
        e = p['original_execution']
        job = recovery.metadata('/actions/jobs/' + str(e['job_id']))
        check(job['id'] == e['job_id'] and job['run_id'] == e['run_id'] and
              job['head_sha'] == e['source_commit'] and job['status'] == 'completed',
              'Different original job identity or unfinished job')
        if 'run_attempt' in job:
            check(job['run_attempt'] == e['attempt'], 'Different original job attempt')
        steps = {str(s['number']): s for s in job['steps']}
        check(all(steps.get(n, {}).get('conclusion') == value
                  for n, value in p['original_step_conclusions'].items()),
              'Different original completed-reader step conclusions')
        scope['archive_download'](p['archive'], target)
        return dict(run_id=job['run_id'], job_id=job['id'], source_commit=job['head_sha'],
                    attempt=e['attempt'], name=job['name'], conclusion=job['conclusion'],
                    steps=[steps[n] for n in p['original_step_conclusions']],
                    official_rate_wait_seconds=waiter.waited)
    finally:
        urllib.request.OpenerDirector.open = original_open


def collect(archive, p):
    data, omitted, seen = {}, [], set()
    with ZipFile(archive) as z:
        for info in z.infolist():
            name = info.filename
            member = PurePosixPath(name)
            check(name not in seen and not member.is_absolute() and '..' not in member.parts and
                  '\\' not in name and member.as_posix() == name.rstrip('/'),
                  'Unsafe or repeated original member')
            seen.add(name)
            if info.is_dir():
                continue
            check(not S_ISLNK(info.external_attr >> 16) and not (info.flag_bits & 1),
                  'Unexpected original member type')
            if member.suffix != '.json':
                omitted.append(dict(member=name, bytes=info.file_size))
                continue
            check(0 < info.file_size < 100000, 'Original JSON exceeds the whole-text limit: ' + name)
            body = z.read(info)
            check(len(body) == info.file_size, 'Different original JSON length: ' + name)
            json.loads(body.decode('utf-8'))
            data[name] = body
    check(set(p['required_members']) <= data.keys(), 'Missing required original reader JSON')
    check(sum(map(len, data.values())) <= p['publication_budget_bytes'],
          'Original JSON exceeds this delivery publication budget')
    return data, omitted


def write_exact(path, body):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        check(path.is_file() and not path.is_symlink() and path.read_bytes() == body,
              'Different existing delivery file: ' + path.name)
        return
    with NamedTemporaryFile(dir=path.parent, delete=False) as f:
        f.write(body)
        temporary = Path(f.name)
    temporary.replace(path)


def run(a):
    raw = a.plan.read_bytes()
    check(digest(raw) == a.plan_sha256, 'Different JSON-delivery request')
    p = json.loads(raw)
    check(p['schema'] == SCHEMA and p['entry'] ==
          ['scripts/' + Path(__file__).name, digest(Path(__file__).read_bytes())],
          'Different JSON-delivery program')
    check(os.environ.get('CASE') == p['case'], 'Different exact delivery case')
    original = p['original_execution']
    source = p['archive']
    check(source['run_id'] == original['run_id'] and source['job_id'] == original['job_id'] and
          source['source_commit'] == original['source_commit'] and source['archive_name'] ==
          'q151-extension-' + str(original['run_id']) + '-' + str(original['attempt']) + '-' +
          original['case'] and 0 < source['archive_bytes'] < 100000,
          'Different completed-reader archive registration')
    prefix = PurePosixPath(p['output_prefix'])
    check(len(prefix.parts) == 1 and prefix.name not in ('', '.', '..') and '\\' not in prefix.name and
          0 < p['publication_budget_bytes'] <= 500000, 'Invalid JSON-delivery bounds')
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as td:
        archive = Path(td) / 'original.zip'
        executed = original_download(p, archive)
        body = archive.read_bytes()
        check(len(body) == source['archive_bytes'] and digest(body) == source['archive_sha256'],
              'Different original completed-reader ZIP')
        data, omitted = collect(archive, p)
    members = [dict(member=name, bytes=len(body), sha256=digest(body),
                    published=(prefix / name).as_posix()) for name, body in sorted(data.items())]
    receipt = dict(schema=SCHEMA, original_execution=executed, archive=source,
                   registered_original_request=p.get('original_request'),
                   delivery_request=[str(a.plan.resolve().relative_to(BASE)), a.plan_sha256],
                   delivery_execution=dict(run_id=os.environ.get('GITHUB_RUN_ID'),
                                           attempt=os.environ.get('GITHUB_RUN_ATTEMPT'),
                                           source_commit=os.environ.get('GITHUB_SHA'), case=p['case']),
                   members=members, omitted_non_JSON=omitted, all_original_JSON_preserved=True,
                   byte_identical=True, original_reader_executions=0, new_integrations=0,
                   new_equilibria=0)
    receipt_body = (json.dumps(receipt, ensure_ascii=False, indent=2, allow_nan=False) + '\n').encode('utf-8')
    check(len(receipt_body) < 100000 and sum(map(len, data.values())) + len(receipt_body) <=
          p['publication_budget_bytes'], 'JSON delivery and provenance exceed the publication budget')
    for name, body in sorted(data.items()):
        target = a.out / prefix / name
        check(target.resolve().is_relative_to(a.out.resolve()), 'Unexpected JSON delivery path')
        write_exact(target, body)
    write_exact(a.out / RECEIPT, receipt_body)
    print(json.dumps(dict(event='original_completed_job_JSON_received',
                          original_job_id=original['job_id'], members=len(data),
                          copied_bytes=sum(map(len, data.values())), receipt=RECEIPT,
                          original_reader_executions=0, new_integrations=0, new_equilibria=0)), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('plan', 'grid-dir', 'out'):
        parser.add_argument('--' + key, type=Path, required=True)
    parser.add_argument('--plan-sha256', required=True)
    run(parser.parse_args())
