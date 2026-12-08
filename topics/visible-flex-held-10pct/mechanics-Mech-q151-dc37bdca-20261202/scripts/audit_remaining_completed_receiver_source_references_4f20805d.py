"""Read Git source references for a bounded receiver-location proposal; execute no receiver."""
import argparse
import ast
from fnmatch import fnmatchcase
from hashlib import sha1, sha256
import json
from pathlib import Path
import re
import subprocess
import struct
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

TASK = "topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202"
BASE = Path(__file__).resolve().parents[1]
STEM = "audit_remaining_completed_receiver_source_references_4f20805d"
OUT = "remaining_receiver_source_reference_audit.json"
LIMIT = 100000

def check(ok, reason):
    if not ok:
        raise ValueError(reason)

def packed(value):
    return json.dumps(value, separators=(",", ":"), ensure_ascii=True, allow_nan=False).encode()

def signed_bytes(data):
    return [len(data), sha256(data).hexdigest(),
            sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()]

def git(*args):
    return subprocess.check_output(["git", *args], cwd=BASE)

def inventory(ref, paths):
    rows = {}
    for line in git("ls-tree", "--full-tree", "-r", "-l", "-z", ref, "--", *paths).split(b"\0"):
        if not line:
            continue
        header, name = line.split(b"\t", 1)
        mode, kind, blob, size = header.decode().split()
        rows[name.decode()] = [mode, kind, blob, int(size) if size != "-" else None]
    return rows

class Bodies:
    def __init__(self):
        self.proc = subprocess.Popen(["git", "cat-file", "--batch"], cwd=BASE,
                                     stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    def get(self, row):
        mode, kind, blob, size = row
        check(kind == "blob" and mode in ("100644", "100755") and type(size) is int
              and 0 < size < LIMIT, "Nonordinary or oversized source")
        self.proc.stdin.write((blob + "\n").encode())
        self.proc.stdin.flush()
        reply = self.proc.stdout.readline().decode().split()
        check(reply == [blob, "blob", str(size)], "Different Git object header")
        data = self.proc.stdout.read(size)
        check(len(data) == size and self.proc.stdout.read(1) == b"\n"
              and signed_bytes(data)[2] == blob, "Different Git source bytes")
        return data
    def close(self):
        self.proc.stdin.close()
        check(self.proc.wait() == 0, "Git object reader failed")

def python_strings(text):
    tree = ast.parse(text)
    omitted = set()
    for node in ast.walk(tree):
        body = getattr(node, "body", None)
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) and body:
            if isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant) and isinstance(body[0].value.value, str):
                omitted.add(id(body[0].value))
    def const(node):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            return node.value
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
            a, b = const(node.left), const(node.right)
            if a is not None and b is not None:
                return a + b
        return None
    rows = []
    class Visitor(ast.NodeVisitor):
        def visit_Constant(self, node):
            if isinstance(node.value, str) and id(node) not in omitted:
                rows.append((node.value, node.lineno))
        def visit_BinOp(self, node):
            value = const(node)
            if value is None:
                self.generic_visit(node)
            else:
                rows.append((value, node.lineno))
        def visit_JoinedStr(self, node):
            rows.append(("".join(v.value if isinstance(v, ast.Constant) and isinstance(v.value, str) else "*"
                                 for v in node.values), node.lineno))
    Visitor().visit(tree)
    return rows

def text_strings(text, shell=False):
    # Do not execute JS, YAML or shell. Comments are blanked, strings retained.
    chars = list(text)
    tokens = []
    i, n = 0, len(text)
    while i < n:
        if (not shell and text.startswith("//", i)) or (shell and text[i] == "#"):
            end = text.find("\n", i)
            end = n if end < 0 else end
            chars[i:end] = " " * (end-i)
            i = end
        elif not shell and text.startswith("/*", i):
            end = text.find("*/", i+2)
            check(end >= 0, "Unterminated block comment")
            end += 2
            chars[i:end] = ["\n" if c == "\n" else " " for c in text[i:end]]
            i = end
        elif text[i] == "/" and not shell:
            previous = text[:i].rstrip()
            regex = not previous or previous[-1] in "=(:,[!&|?;{" or bool(re.search(r"\b(return|throw|case)\s*$", previous))
            if not regex:
                i += 1
                continue
            start = i
            i += 1
            bracket = False
            while i < n:
                if text[i] == "\\":
                    i += 2
                    continue
                if text[i] == "[":
                    bracket = True
                elif text[i] == "]":
                    bracket = False
                elif text[i] == "/" and not bracket:
                    break
                check(text[i] != "\n", "Unsupported multiline or ambiguous JS regex")
                i += 1
            check(i < n, "Unterminated or ambiguous JS regex")
            tokens.append([text[start+1:i], text.count("\n", 0, start)+1, start, i+1])
            i += 1
        elif text[i] in ("'", '"', chr(96)):
            start, quote = i, text[i]
            i += 1
            while i < n:
                if text[i] == "\\":
                    i += 2
                elif text[i] == quote:
                    break
                else:
                    i += 1
            check(i < n, "Unterminated source string")
            end = i+1
            raw = text[start:end]
            if quote == chr(96):
                value = raw[1:-1]
            else:
                try:
                    value = ast.literal_eval(raw).replace("\\/", "/")
                except (SyntaxError, ValueError):
                    value = raw[1:-1]
                    check("\\" not in value, "Unsupported string escape")
            check(isinstance(value, str), "Nontext source literal")
            tokens.append([value, text.count("\n", 0, start)+1, start, end])
            i = end
        else:
            i += 1
    clean = "".join(chars)
    merged = []
    for value, line, start, end in tokens:
        if merged and re.fullmatch(r"\s*\+\s*", clean[merged[-1][3]:start]):
            merged[-1][0] += value
            merged[-1][3] = end
        else:
            merged.append([value, line, start, end])
    result = [(r[0], r[1]) for r in merged]
    if shell:
        result.append((clean, "body"))
    return result, clean

def json_strings(value, path="$"):
    if isinstance(value, str):
        yield value, path
    elif isinstance(value, list):
        for i, item in enumerate(value):
            yield from json_strings(item, path+"["+str(i)+"]")
    elif isinstance(value, dict):
        for key, item in value.items():
            # A path used as a map key can itself be a signed input.
            yield key, path+".<key>"
            yield from json_strings(item, path+"."+key)

def directory_unknown(name, text, clean, candidate_basenames):
    calls = r"\b(globSync|glob|rglob|readdirSync|readdir|iterdir|listdir|walk)\s*\("
    contents = r"\b(readFileSync|readFile|read_bytes|read_text|open|digest|hash_file|require|import|exec|execFileSync|spawn|spawnSync)\s*\("
    if not re.search(calls, clean) or not re.search(contents, clean):
        return False
    # A literal filename filter disjoint from every receiver cannot select one.
    if name.endswith(".py"):
        tree = ast.parse(text)
        if any(isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in
               ("globSync", "glob", "rglob", "readdirSync", "readdir", "iterdir", "listdir", "walk")
               for n in ast.walk(tree)):
            return True
        sites = [n for n in ast.walk(tree) if isinstance(n, ast.Call)
                 and isinstance(n.func, ast.Attribute) and n.func.attr in
                 ("glob", "rglob", "iterdir", "listdir", "walk")]
        if not sites:
            return True
        for node in sites:
            if node.func.attr in ("glob", "rglob") and node.args and isinstance(node.args[0], ast.Constant) and isinstance(node.args[0].value, str):
                pattern = node.args[0].value.rsplit("/", 1)[-1]
                if not any(fnmatchcase(base, pattern) for base in candidate_basenames):
                    continue
            return True
        return False
    # An unresolved JS/shell directory consumer is retained for human source review.
    return True

def archive_audit(out, value):
    data = packed(value)+b"\n"
    check(len(data) < 5_000_000, "Source-reference audit payload is unexpectedly large")
    # Standard NPZ uint8 payload: source metadata bytes, not a physical array.
    header = repr(dict(descr="|u1", fortran_order=False, shape=(len(data),))).encode()
    header += b" " * ((-10-len(header)-1) % 64) + b"\n"
    npy = b"\x93NUMPY\x01\x00"+struct.pack("<H", len(header))+header+data
    path = out/"source_reference_coverage.npz"
    entry = ZipInfo("audit_utf8.npy", date_time=(1980, 1, 1, 0, 0, 0))
    entry.compress_type = ZIP_DEFLATED
    with ZipFile(path, "w") as z:
        z.writestr(entry, npy)
    raw = path.read_bytes()
    return dict(file=path.name, bytes=len(raw), sha256=sha256(raw).hexdigest(),
                payload_bytes=len(data), payload_sha256=sha256(data).hexdigest(),
                format="NPZ uint8 audit_utf8.npy containing UTF-8 JSON; source metadata only")

def pointer(ref, name, sig, restore):
    return packed(dict(schema="q151-immutable-completed-reception-program-location-v1",
                       original=dict(ref=ref, path=TASK+"/"+name, bytes=sig[0], sha256=sig[1], git_blob=sig[2]),
                       restore=restore)) + b"\n"

def run(a):
    check(a.plan.stat().st_size < LIMIT and Path(__file__).stat().st_size < LIMIT, "Oversized audit input")
    plan_raw = a.plan.read_bytes()
    check(len(plan_raw) < LIMIT and sha256(plan_raw).hexdigest() == a.plan_sha256, "Different signed audit plan")
    p = json.loads(plan_raw)
    check(p["schema"] == "q151-bounded-completed-receiver-source-audit-v1"
          and sha256(Path(__file__).read_bytes()).hexdigest() == p["entry_sha256"], "Different audit entry")
    root = Path(git("rev-parse", "--show-toplevel").decode().strip())
    check(BASE.resolve().relative_to(root.resolve()).as_posix() == TASK, "Different task root")
    head = git("rev-parse", "HEAD").decode().strip()
    source_paths = [TASK+"/scripts", TASK+"/parameters", ".github/workflows"]
    meta = inventory("HEAD", source_paths)
    reader = Bodies()
    covered, skipped, exceptions, hits, bodies = [], [], [], {}, {}
    non_source_metadata = []
    archived_names = set()
    def current(name):
        path = TASK+"/"+name
        check(path in meta, "Missing declared audit input "+name)
        return reader.get(meta[path])
    def signed(ref):
        data = current(ref[0])
        check(signed_bytes(data)[:2] == ref[1:], "Different declared source "+ref[0])
        return json.loads(data)
    old_audit = signed(p["old_audit"]) if p["old_audit"][0].startswith(("scripts/", "parameters/")) else None
    if old_audit is None:
        row = inventory("HEAD", [TASK+"/"+p["old_audit"][0]])[TASK+"/"+p["old_audit"][0]]
        data = reader.get(row)
        check(signed_bytes(data)[:2] == p["old_audit"][1:], "Different completed-receiver audit")
        old_audit = json.loads(data)
    table = signed(p["old_locations"])
    check(table["schema"] == "q151-immutable-completed-reception-program-locations-v1"
          and table["task"] == TASK and table["source"] == old_audit["source"]
          and len(table["entries"]) == 151, "Different existing 151-program contract")
    excluded = set(old_audit["preserved_current_entries"])
    excluded.update("scripts/"+name for name in old_audit["excluded_incoming"])
    originals = {}
    for row in table["entries"]:
        name, size, sha, blob, ps, ph, pb = row
        check(name not in originals and re.fullmatch(r"scripts/receive_[A-Za-z0-9_.-]+\.mjs", name),
              "Different archived receiver path")
        actual = signed_bytes(current(name))
        check(actual in ([size, sha, blob], [ps, ph, pb]), "Different existing receiver original/location")
        originals[name] = [size, sha, blob]
        excluded.add(name)
        archived_names.add(name)
    names = ["scripts/receive_"+s+"_4f20805d.mjs" for s in p["candidate_stems"]]
    check(len(names) == len(set(names)) and not (set(names) & excluded), "Candidate overlaps protected entry")
    candidate_rows = []
    for name in sorted(names):
        row = meta.get(TASK+"/"+name)
        check(row and row[0] == "100644" and row[1] == "blob" and 0 < row[3] < LIMIT, "Different candidate file")
        candidate_rows.append([name, row[3], row[2]])
    check(sha256(packed(candidate_rows)).hexdigest() == p["candidate_inventory_sha256"],
          "Candidate inventory changed; review actual new metadata before selecting")
    # Fetch a single immutable donor only if its commit is not already available.
    probe = subprocess.run(["git", "cat-file", "-e", table["source"]+"^{commit}"], cwd=BASE,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if probe.returncode:
        git("fetch", "--filter=blob:none", "--depth=1", "--no-tags", "origin", table["source"])
    donor = inventory(table["source"], [TASK+"/"+name for name in originals])
    own_plan = a.plan.resolve().relative_to(BASE).as_posix()
    own_script = "scripts/"+STEM+".py"
    check(current(own_plan) == plan_raw and current(own_script) == Path(__file__).read_bytes(),
          "Executing audit files differ from the recorded HEAD")
    consumers = {}
    target_names = {Path(name).name: name for name in names}
    unknown = set()
    no_dynamic = p["bounded_restore_source"]
    check(signed_bytes(current(no_dynamic[0]))[:2] == no_dynamic[1:], "Different bounded 151 restorer")
    def record(name, ref, data, mode):
        sig = signed_bytes(data)
        covered.append([name, ref, *sig, mode])
        if name in names:
            bodies[name] = data
        if name in (own_plan, own_script, p["old_locations"][0]):
            return
        try:
            text = data.decode("utf-8")
            if name.endswith(".py"):
                strings, clean = python_strings(text), text
            elif name.endswith(".json"):
                strings, clean = list(json_strings(json.loads(text))), text
            else:
                strings, clean = text_strings(text, name.endswith((".sh", ".yml", ".yaml")))
            for value, where in strings:
                direct = set(re.findall(r"receive_[A-Za-z0-9_.-]+\.mjs", value))
                for base in direct:
                    target = target_names.get(base)
                    if target and target != name:
                        hits.setdefault(target, set()).add((name, str(where), "literal_or_parameter"))
                # Receiver fragments without a full path are deliberately unresolved.
                # The exact 151 restorer is exempt only from this fragment rule; its table is disjoint.
                remaining = re.sub(r"receive_[A-Za-z0-9_.-]+\.mjs", "", value)
                if "receive_" in remaining and name != no_dynamic[0]:
                    for prefix in sorted(set(re.findall(r"receive_[A-Za-z0-9_.-]*", remaining))):
                        affected = [v for k, v in target_names.items() if k.startswith(prefix)]
                        if affected:
                            unknown.update(affected)
                            exceptions.append([name, str(where), "unresolved_receiver_fragment", prefix, value[:160]])
            if not name.endswith(".json") and name != no_dynamic[0]:
                # Directory discovery plus content consumption may reach unnamed receivers.
                if directory_unknown(name, text, clean, target_names):
                    unknown.update(names)
                    exceptions.append([name, "dynamic", "unresolved_mjs_enumeration", "directory discovery with a content consumer"])
            if name in names:
                # This is completion evidence, not proof of the historical execution command.
                out = re.findall(r"""\bwriteFile(?:Sync)?\s*\(\s*(?:join|resolve)\s*\(\s*(?:base|BASE|root|ROOT)\s*,\s*(['"])(results/[^'"\n]+)\1""", clean)
                consumers[name] = sorted(set(v[1] for v in out if "$" not in v[1] and "\\" not in v[1]))
        except (SyntaxError, ValueError, UnicodeError) as exc:
            skipped.append([name, "unparsed", type(exc).__name__, str(exc)[:120]])
            unknown.update(names)
    suffixes = (".py", ".mjs", ".cjs", ".js", ".sh", ".json", ".yml", ".yaml")
    for path, row in sorted(meta.items()):
        name = path[len(TASK)+1:] if path.startswith(TASK+"/") else path
        if name in originals:
            old = donor.get(TASK+"/"+name)
            check(old and old[2] == originals[name][2] and old[3] == originals[name][0],
                  "Different immutable original path")
            data = reader.get(old)
            check(signed_bytes(data) == originals[name], "Different immutable original body")
            record(name, table["source"], data, "original_151")
        elif path.endswith(suffixes) and row[1] == "blob" and row[0] in ("100644", "100755") and 0 < row[3] < LIMIT:
            record(name, head, reader.get(row), "HEAD")
        elif path.endswith((".md", ".txt", ".png", ".svg")):
            non_source_metadata.append([name, row])
        else:
            skipped.append([name, "not_scanned", row])
            unknown.update(names)
    reader.close()
    check(len(archived_names) == sum(row[-1] == "original_151" for row in covered), "Incomplete original receiver coverage")
    output_paths = sorted(set(TASK+"/"+value for values in consumers.values() for value in values))
    output_meta = inventory("HEAD", output_paths) if output_paths else {}
    missing_output = []
    eligible = []
    for name in names:
        paths = consumers.get(name, [])
        published = [path for path in paths if TASK+"/"+path in output_meta
                     and output_meta[TASK+"/"+path][1] == "blob"]
        if not published:
            missing_output.append(names.index(name))
        elif name not in hits and name not in unknown:
            eligible.append(name)
    eligible.sort(key=lambda name: (-len(bodies[name]), name))
    selected = []
    proposal = []
    restore = p["proposed_restore"]
    for name in eligible:
        sig = signed_bytes(bodies[name])
        loc = pointer(head, name, sig, restore)
        row = [name, *sig, *signed_bytes(loc)]
        proposal.append(row)
        selected.append([names.index(name), *sig, *signed_bytes(loc)])
        future = dict(schema="q151-immutable-additional-completed-reception-program-locations-v1",
                      task=TASK, source=head, entries=proposal)
        net = sum(r[1]-r[4] for r in proposal) - len(packed(future)+b"\n") - p["recovery_and_notes_budget"]
        if net >= p["target_net_bytes"]:
            break
    future = dict(schema="q151-immutable-additional-completed-reception-program-locations-v1",
                  task=TASK, source=head, entries=proposal)
    raw_total = sum(r[1] for r in proposal)
    pointer_total = sum(r[4] for r in proposal)
    table_bytes = len(packed(future)+b"\n")
    net = raw_total-pointer_total-table_bytes-p["recovery_and_notes_budget"]
    a.out.mkdir(parents=True, exist_ok=True)
    all_outputs = [[names.index(n), [[v, output_meta[TASK+"/"+v][2:]] for v in consumers.get(n, [])
                   if TASK+"/"+v in output_meta]] for n in names]
    artifact = archive_audit(a.out, dict(head=head, source_index=sorted(covered), skipped=skipped,
        non_source_metadata=non_source_metadata,
        all_unresolved=exceptions, all_candidate_originals=[[names.index(n), *signed_bytes(bodies[n])] for n in names],
        all_literal_references={n:sorted(rows) for n,rows in sorted(hits.items())},
        published_output_evidence=all_outputs, proposed_registry=future))
    displayed_exceptions = exceptions[:32]
    references = sorted(set(item[0] for rows in hits.values() for item in rows) | {row[0] for row in displayed_exceptions})
    reference_index = {name: i for i, name in enumerate(references)}
    report = dict(schema="q151-bounded-completed-receiver-source-audit-result-v1", head=head,
        plan=dict(path=own_plan, bytes=len(plan_raw), sha256=a.plan_sha256),
        scope="Static source/parameter references in the listed Git trees, plus signed original 151 receivers; not a proof of arbitrary runtime behavior.",
        source_roots=source_paths, source_files=len(covered), source_bytes=sum(r[2] for r in covered),
        non_source_metadata_count=len(non_source_metadata),
        source_index_sha256=sha256(packed(sorted(covered))).hexdigest(),
        original_151_files=sum(r[-1] == "original_151" for r in covered),
        original_151_source=table["source"], existing_contracts=[p["old_audit"], p["old_locations"], p["bounded_restore_source"]],
        preserved_counts=dict(originals=151, current_entries=len(old_audit["preserved_current_entries"]),
                              known_incoming=len(old_audit["excluded_incoming"])),
        preserved_paths_sha256=sha256(packed(sorted(excluded))).hexdigest(),
        source_read_coverage_complete=not skipped, skipped_count=len(skipped), skipped=skipped[:32],
        skipped_sha256=sha256(packed(skipped)).hexdigest(), full_audit=artifact,
        literal_reference_policy="Nonself executable/parameter literals conservatively exclude candidates; a literal is not an assertion of execution.",
        published_output_policy="A literal output path present in HEAD is evidence of publication only; it does not prove the historical execution command.",
        reference_sources=[[n, next(r[1:5] for r in covered if r[0] == n)] for n in references],
        incoming=[[names.index(n), [[reference_index[a], b, c] for a,b,c in sorted(rows)]]
                  for n,rows in sorted(hits.items())],
        unresolved_count=len(exceptions), unresolved_sha256=sha256(packed(exceptions)).hexdigest(),
        unresolved=[[reference_index[r[0]], *r[1:]] for r in displayed_exceptions],
        unresolved_candidates=sorted(names.index(n) for n in unknown), missing_published_literal_output=missing_output,
        candidate_count=len(names), eligible_count=len(eligible), selected_originals=selected,
        selected_outputs=[[names.index(n), [[v, output_meta[TASK+"/"+v][2:]] for v in consumers[n]
                          if TASK+"/"+v in output_meta]] for n in eligible[:len(selected)]],
        proposed_original_bytes=raw_total, proposed_location_bytes=pointer_total, proposed_registry_bytes=table_bytes,
        recovery_and_notes_budget=p["recovery_and_notes_budget"], proposed_net_lower_bound=net,
        target_met=net >= p["target_net_bytes"], archive_changes=0, receiver_executions=0, numerical_recomputations=0,
        selection_status="Review required before any archival; original outputs, numerical files and all existing registries are unchanged.")
    data = packed(report)+b"\n"
    if len(data) > 24000:
        report["selected_outputs"] = dict(count=len(selected), full_records_in=artifact["file"],
            records_sha256=sha256(packed(report["selected_outputs"])).hexdigest())
        data = packed(report)+b"\n"
    if len(data) > 24000:
        report["reference_sources"] = dict(count=len(references), full_records_in=artifact["file"])
        report["incoming"] = dict(target_count=len(hits), record_count=sum(len(v) for v in hits.values()),
                                 full_records_in=artifact["file"])
        report["unresolved"] = dict(count=len(exceptions), full_records_in=artifact["file"])
        report["skipped"] = dict(count=len(skipped), full_records_in=artifact["file"])
        data = packed(report)+b"\n"
    check(len(data) <= 25000, "Compact audit receipt exceeds the publication budget")
    (a.out/OUT).write_bytes(data)
    print(json.dumps(dict(file=OUT, bytes=len(data), sha256=sha256(data).hexdigest(),
                          eligible=len(eligible), selected=len(selected), proposed_net=net, target_met=report["target_met"])))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--plan-sha256", required=True)
    parser.add_argument("--out", type=Path, required=True)
    run(parser.parse_args())
