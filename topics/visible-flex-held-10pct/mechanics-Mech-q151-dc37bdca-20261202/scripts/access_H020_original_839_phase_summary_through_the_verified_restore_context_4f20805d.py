"""Supply only the original H020 839-coordinate phase summary from its signed Git text.

The existing K36 import receives a private one-member archive adapter. The
canonical archive module, native-cycle aliases, original geometry, saved fields
and numerical methods are unchanged. This does not recover or verify the old ZIP.
The native-cycle callback owner is distinct from the exact-Git member reader.
"""
import builtins
from contextlib import contextmanager
from hashlib import sha256
from importlib import import_module
import json
from pathlib import Path
import sys
from types import ModuleType
from unittest.mock import patch

BASE = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve()
REQUEST = ["parameters/access_H020_original_839_phase_summary_through_the_verified_restore_context_4f20805d.json", "8fdfa3e9559ada6062ea638e9a81df786d7460c5558f8e7f1b75ff2887fa1995"]
SCHEMA = "q151-H020-original-839-phase-summary-access-v1"
DELIVERY = "H020_original_839_phase_summary_delivery.json"


def check(ok, message):
    if not ok:
        raise ValueError(message)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def local(ref):
    path = (BASE / ref[0]).resolve()
    check(path.is_relative_to(BASE) and path.is_file() and digest(path) == ref[1],
          "Different signed phase-summary input " + ref[0])
    return path


def document(ref):
    return json.loads(local(ref).read_bytes())


def registration():
    q = document(REQUEST)
    check(q["schema"] == SCHEMA and q["member"] == "ritz_summary.json"
          and q["target_allowed"] == 839 and q["archive"]["artifact_id"] == 15814346332,
          "Different original phase-summary contract")
    geometry = document(q["geometry_plan"])
    assembly = document(q["assembly_plan"])
    check(geometry["anchor"] == q["archive"]
          and [assembly["geometry_plan"], assembly["geometry_plan_sha256"]] == q["geometry_plan"]
          and assembly["implementations"][Path(q["assembly_worker"][0]).name] == q["assembly_worker"][1],
          "Different registered K36 geometry source")
    for key in ("assembly_worker", "signed_windows_worker", "archive_reader", "exact_git_reader", "native_cycle_owner"):
        local(q[key])
    arc = q["archive"]
    check(q["original_manifest"]["path"] == arc["receipt_path"]
          and q["original_manifest"]["sha256"] == arc["receipt_sha256"]
          and q["original_summary"]["sha256"] == arc["summary_sha256"],
          "Different immutable original phase receipts")
    exact = import_module(Path(q["exact_git_reader"][0]).stem)
    check(Path(exact.__file__).resolve() == local(q["exact_git_reader"])
          and Path(exact.exact_git_member.__code__.co_filename).resolve() == local(q["exact_git_reader"]),
          "Different signed exact-Git member reader")
    native_path = local(q["native_cycle_owner"])
    native = sys.modules.get(Path(q["native_cycle_owner"][0]).stem)
    check(native is not None and Path(native.__file__).resolve() == native_path,
          "Original native-cycle callback owner is not the signed loaded module")
    native_scope = getattr(native.original_cycle_access, "__wrapped__", None)
    check(native_scope is not None and
          Path(native_scope.__code__.co_filename).resolve() == native_path,
          "Different actual native-cycle context definition")
    return q, exact, native_scope.__code__.co_filename


class SingleSummaryMember:
    """A one-member view of verified text, with no ZIP or numerical-array claim."""

    def __init__(self, data, record, destination, save):
        self.data, self.record = data, record
        self.destination, self.save = destination, save
        self.closed = False

    def __enter__(self):
        check(not self.closed, "Original summary member already closed")
        return self

    def __exit__(self, exc_type, exc, tb):
        self.closed = True
        return False

    def read(self, name):
        check(not self.closed and name == "ritz_summary.json",
              "Only the original signed phase summary is available")
        self.record["member_read_count"] += 1
        self.record["delivered_members"] = ["ritz_summary.json"]
        self.save(self.destination, self.record)
        return self.data


@contextmanager
def original_phase_summary_access(out):
    """Keep other imports/archives original; supply the one signed K36 source."""
    q, exact, native_import_file = registration()
    out = Path(out)
    target = Path(q["archive_reader"][0]).stem
    consumer = local(q["assembly_worker"])
    # The signed 623d generator changes the Footprints line only and compiles
    # the complete original run under this exact filename suffix.
    consumers = (str(consumer), str(consumer) + "::signed_material_windows")
    loader_path = local(q["archive_reader"])
    record = None
    destination = out / DELIVERY
    active = True
    completed = False

    def proxy_for(module, caller):
        nonlocal record
        check(Path(module.__file__).resolve() == loader_path
              and digest(loader_path) == q["archive_reader"][1],
              "Different original archive module")
        original_archive, original_member = module.archive, module.member
        check(original_archive.__name__ == "archive"
              and Path(original_archive.__code__.co_filename).resolve() == loader_path
              and Path(original_member.__code__.co_filename).resolve() == loader_path,
              "Different original archive/member callbacks")

        def archived_summary(rec, folder):
            nonlocal record
            if not active or not isinstance(rec, dict) or rec.get("artifact_id") != q["archive"]["artifact_id"]:
                return original_archive(rec, folder)
            check(rec == q["archive"], "Changed original phase archive registration")
            manifest_bytes, manifest_from = exact.exact_git_member(q["original_manifest"])
            info = json.loads(manifest_bytes)
            check(info["run_id"] == str(rec["run"]) and info["case"] == rec["case"]
                  and info["source_sha"] == rec["source_sha"] and info["solver_step"] == "success"
                  and info["script_sha256"] == rec["producer_sha256"],
                  "Different actual original phase producer")
            data, member_from = exact.exact_git_member(q["original_summary"])
            summary = json.loads(data)
            member_spec = info["outputs"][q["member"]]
            check(member_spec == dict(bytes=q["original_summary"]["bytes"],
                                      sha256=q["original_summary"]["sha256"])
                  and summary["target_allowed"] == q["target_allowed"]
                  and summary["producer_sha256"] == rec["producer_sha256"]
                  and summary["plan_sha256"] == rec["producer_plan_sha256"]
                  and summary["endpoint"] == rec["endpoint"]
                  and info["outputs"][rec["endpoint"]]["sha256"] == rec["endpoint_sha256"],
                  "Different original 839-coordinate phase summary")
            if record is None:
                record = dict(schema="q151-H020-original-phase-summary-delivery-v1",
                    entry=[HERE.relative_to(BASE).as_posix(), digest(HERE)], request=REQUEST,
                    geometry_plan=q["geometry_plan"], assembly_plan=q["assembly_plan"],
                    assembly_worker=q["assembly_worker"], signed_windows_worker=q["signed_windows_worker"],
                    archive_reader=q["archive_reader"], exact_git_reader=q["exact_git_reader"],
                    native_cycle_owner=q["native_cycle_owner"],
                    original_archive=rec, original_manifest=q["original_manifest"],
                    original_summary=q["original_summary"], original_output_spec=member_spec,
                    target_allowed=q["target_allowed"], import_observation=caller,
                    archive_access_count=0, member_read_count=0, delivered_members=[],
                    old_zip_recovered=False, old_zip_hash_verified=False,
                    this_adapter_modified_canonical_archive_or_native_aliases=False,
                    new_integrations_in_transport=0, new_equilibria_in_transport=0,
                    scope_exited=False, context_body_returned=False)
            record["archive_access_count"] += 1
            record["manifest_read_from"] = manifest_from
            record["summary_read_from"] = member_from
            exact.save(destination, record)
            return info, SingleSummaryMember(data, record, destination, exact.save)

        # Do not install the proxy in sys.modules and do not modify module.archive.
        # A previous finepad import must retain the original callback identity for
        # the existing signed native-cycle context.
        proxy = ModuleType(module.__name__)
        proxy.__dict__.update(module.__dict__)
        proxy.archive = archived_summary
        proxy.member = original_member
        return proxy

    old_import = builtins.__import__

    def delayed_import(name, globals=None, locals=None, fromlist=(), level=0):
        selected = False
        caller = None
        if active and level == 0 and name == target and tuple(fromlist or ()) == ("archive", "member"):
            frame = sys._getframe(1)
            try:
                # The published native-cycle context may wrap this import hook.
                # Skip only that exact signed hook; do not search arbitrary frames.
                while (frame is not None and frame.f_code.co_name == "delayed_import"
                       and frame.f_code.co_filename == native_import_file):
                    frame = frame.f_back
                selected = bool(frame is not None and frame.f_code.co_name == "run"
                                and frame.f_code.co_filename in consumers)
                if selected:
                    caller = dict(code_filename=frame.f_code.co_filename, function=frame.f_code.co_name,
                                  globals_file=(globals or {}).get("__file__"),
                                  globals_name=(globals or {}).get("__name__"),
                                  fromlist=list(fromlist))
            finally:
                del frame
        result = old_import(name, globals, locals, fromlist, level)
        if not selected:
            return result
        module = sys.modules.get(target)
        check(module is not None and result is module, "Different imported original archive module")
        return proxy_for(module, caller)

    try:
        with patch.object(builtins, "__import__", delayed_import):
            yield
            completed = True
    finally:
        active = False
        if record is not None:
            record["scope_exited"] = True
            record["context_body_returned"] = completed
            exact.save(destination, record)
