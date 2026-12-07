"""Measure current Markdown and symbolic references to twelve completed input registrations."""
import html
import json
from pathlib import Path
import posixpath
import subprocess
from urllib.parse import unquote, urlsplit
from inspect_registered_location_files_and_current_relative_references_4f20805d import git, sha, LINK, MARKDOWN, LIMIT

STEM = 'inspect_completed_free_phase_registration_references_4f20805d'
PARAMETER_SHA = 'c811fb44ff877c088411897bc854df535ccc20cc57ec75dc816c113403a56fb8'


def check(out, stem=STEM, expected_sha=PARAMETER_SHA, publication=False):
    task = Path(__file__).resolve().parent.parent
    root = Path(git(task, "rev-parse", "--show-toplevel").decode().strip())
    prefix = task.relative_to(root).as_posix() + "/"
    topic = task.parent.relative_to(root).as_posix() + "/README.md"
    head = git(root, "rev-parse", "HEAD").decode().strip()
    tree_hash = git(root, "rev-parse", head + ":" + prefix.rstrip("/")).decode().strip()
    command = ("ls-tree", "-r", "-l", "-z", head, "--", prefix, "README.md", topic)
    files = {}
    for line in git(root, *command).split(b"\0"):
        if line:
            meta, name = line.split(b"\t", 1)
            mode, kind, oid, size = meta.split()
            if kind == b"blob":
                files[name.decode()] = (mode.decode(), oid.decode(), int(size))
    proc = subprocess.Popen(["git", "cat-file", "--batch"], cwd=root, stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    try:
        def read(name, expected_mode):
            mode, oid, size = files[name]
            if mode != expected_mode or not 0 <= size < LIMIT:
                raise ValueError("Unexpected Git mode or size: " + name)
            proc.stdin.write((oid + "\n").encode())
            proc.stdin.flush()
            header = proc.stdout.readline().split()
            if header != [oid.encode(), b"blob", str(size).encode()]:
                raise ValueError("Unexpected Git object: " + name)
            raw = proc.stdout.read(size)
            if len(raw) != size or proc.stdout.read(1) != b"\n":
                raise ValueError("Incomplete Git object: " + name)
            return raw

        registered = prefix + "parameters/" + stem + ".json"
        settings = read(registered, "100644")
        if sha(settings) != expected_sha:
            raise ValueError("Different completed registration audit plan")
        plan = json.loads(settings)
        if publication:
            mixed = plan['schema'] == 'q151-finalized-publications-and-empty-runtime-captures-v1'
            if not mixed and plan['schema'] != 'q151-completed-synchronized-publication-reference-check-v1':
                raise ValueError('Different completed publication request')
            selected = set(plan['prefixes'])
            capture_ids = set(plan['empty_capture_prefixes']) if mixed else set()
            if (len(selected) != plan['completed_job_count'] or any(len(v) != 12 for v in selected)
                    or not capture_ids <= selected or (mixed and len(capture_ids) != plan['empty_capture_count'])):
                raise ValueError('Different operating receipt identities')
            records, candidates, bad, identities = [], {}, {}, []
            for path, (mode, oid, size) in files.items():
                if not path.startswith(prefix+'results/runs/') or oid[:12] not in selected:
                    continue
                rel = path[len(prefix):]
                parts = rel.split('/')
                if oid[:12] in capture_ids:
                    if (len(parts) != 7 or not parts[2].isdigit() or not parts[3].startswith('extension-1-')
                            or parts[4:] != ['output','W1_native_material_capture','capture.json']):
                        continue
                    body = read(path, '100644')
                    capture = json.loads(body)
                    if (capture['captured'] is not False or capture['cases'] != [] or
                            capture['new_equilibria'] != 0 or capture['new_integrations'] != 0 or
                            str(capture['producing_run']) != parts[2] or str(capture['attempt']) != '1' or
                            capture['case'] != parts[3][len('extension-1-'):]):
                        raise ValueError('Runtime capture contains different fields or belongs to a different job')
                else:
                    if len(parts) != 5 or parts[4] != 'source_manifest_merge_4f20805d.json':
                        continue
                    if mode != '100644' or size != 717:
                        raise ValueError('Changed completed transaction')
                    body = read(path, '100644')
                    transaction = json.loads(body)
                    if (transaction['publication'] != 'synchronized' or transaction['added_keys'] or
                            transaction['retained_different_keys'] or transaction['deferred_receipts'] or
                            transaction['original_manifest_sha256'] != transaction['result_manifest_sha256']):
                        raise ValueError('Changed publication result')
                candidates[path] = oid
                records.append({'path':rel, 'git_blob':oid})
                identities.append(rel+' '+oid+' '+sha(body))
            if (len(records) != len(selected) or
                    sha(('\n'.join(sorted(identities))+'\n').encode()) != plan['identities_sha256']):
                raise ValueError('Different completed transaction membership')
        else:
            if plan['schema'] != 'q151-completed-free-phase-reference-check-v1' or len(plan['candidates']) != 12:
                raise ValueError('Different set of completed registrations')
            records = plan['candidates']
            candidates, bad = {}, {}
            for item in records:
                rel = item['path']
                name = prefix + rel
                expected = ('100644', item['git_blob'], item['bytes'])
                if (Path(rel).name not in ('source.json', 'original_fixed_curve_fields.json') or
                        not rel.startswith('results/runs/') or not 0 < item['bytes'] < LIMIT or
                        Path(rel).is_absolute() or '..' in Path(rel).parts or name in candidates):
                    raise ValueError('Different or duplicate input path ' + rel)
                if files.get(name) != expected or sha(read(name, '100644')) != item['sha256']:
                    bad[rel] = 'Different original working-tree object'
                    continue
                candidates[name] = item['git_blob']

        unread = []
        links = {}
        for name, (mode, oid, size) in files.items():
            if mode != "120000":
                continue
            if size >= LIMIT:
                unread.append(name)
                continue
            try:
                target = read(name, "120000").decode()
            except UnicodeError:
                unread.append(name)
                continue
            if not posixpath.isabs(target):
                links[name] = posixpath.normpath(posixpath.join(posixpath.dirname(name), target))
            else:
                unread.append(name)

        def resolve(path):
            seen = set()
            while path not in seen:
                seen.add(path)
                parts = path.split("/")
                for i in range(1, len(parts) + 1):
                    key = "/".join(parts[:i])
                    if key in links:
                        path = posixpath.normpath(posixpath.join(links[key], *parts[i:]))
                        break
                else:
                    return path
            return None

        hits = {}
        for name in links:
            target = resolve(name)
            if target:
                for candidate in candidates:
                    if candidate == target or candidate.startswith(target.rstrip("/") + "/"):
                        hits.setdefault(candidate, set()).add(name)

        documents = 0
        for name, (mode, oid, size) in files.items():
            if not name.lower().endswith(MARKDOWN):
                continue
            target = resolve(name)
            if not target or target not in files or files[target][0] not in ("100644", "100755") or files[target][2] >= LIMIT:
                unread.append(name)
                continue
            try:
                body = read(target, files[target][0]).decode()
            except UnicodeError:
                unread.append(name)
                continue
            documents += 1
            folder = posixpath.dirname(name)
            normalized = unquote(html.unescape(body))
            for candidate in candidates:
                if posixpath.relpath(candidate, folder or ".") in normalized or candidate in normalized or candidate[len(prefix):] in normalized:
                    hits.setdefault(candidate, set()).add(name)
            for match in LINK.finditer(normalized):
                value = next(s for s in match.groups() if s is not None)
                try:
                    u = urlsplit(value)
                except ValueError:
                    unread.append(name)
                    break
                if not u.path or u.scheme or u.netloc:
                    continue
                path = posixpath.normpath(u.path.lstrip("/") if u.path.startswith("/") else posixpath.join(folder, u.path))
                final = resolve(path)
                if final in candidates:
                    hits.setdefault(final, set()).add(name)
        rows = []
        for candidate in records:
            rel = candidate['path']
            rows.append({'path': rel, 'git_blob': candidate['git_blob'], 'identity_verified': rel not in bad,
                         'reference_paths': sorted(hits.get(prefix + rel, ()))})
        report = dict(git_head=head, project_tree=tree_hash, parameter_sha256=expected_sha,
                      checked_scope=[prefix, 'README.md', topic], inspected_markdown=documents,
                      inspected_relative_git_links=len(links), candidates=rows, changed_or_unverified=bad,
                      unread_paths=sorted(set(unread)), complete=not unread and not bad,
                      new_equilibria=0, new_integrations=0)
        output_name = 'free_phase_registration_reference_check.json'
        if publication:
            output_name = 'completed_publication_reference_check.json'
            report.pop('candidates')
            report['checked_count'] = len(rows)
            report['reference_hits'] = {rel[len(prefix):]: sorted(refs) for rel, refs in hits.items()}
            verified = [r['git_blob'] for r in rows if not r['reference_paths'] and r['identity_verified']]
            report['unlinked_count'] = len(verified)
            report['unlinked_oids_sha256'] = sha(('\n'.join(sorted(verified))+'\n').encode())
        payload = (json.dumps(report, separators=(',', ':'), allow_nan=False) + '\n').encode()
        if len(payload) >= LIMIT:
            raise ValueError('Reference report exceeds small document limit')
        Path(out).mkdir(exist_ok=True, parents=True)
        (Path(out) / output_name).write_bytes(payload)
    finally:
        proc.stdin.close()
        proc.stdout.close()
        proc.wait()

def audit(out):
    try:
        check(out)
    except Exception as exc:
        failure = {'complete': False, 'unverified_scope': 'References to the twelve completed input registrations',
                   'error_type': type(exc).__name__, 'message': str(exc)[:1000], 'new_integrations': 0, 'new_equilibria': 0}
        Path(out).mkdir(exist_ok=True, parents=True)
        (Path(out) / 'free_phase_registration_reference_check.json').write_text(
            json.dumps(failure, separators=(',', ':')) + '\n', encoding='utf-8')
