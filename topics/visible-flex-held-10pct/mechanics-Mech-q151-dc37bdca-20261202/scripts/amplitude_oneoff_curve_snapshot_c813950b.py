"""Publish one frozen receipt-only figure packet in the existing fold software host."""
import datetime
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile
import time


REPO = "Rogerhu12/math-research-public"
RUN = "46933018738"
HOST_SOURCE = "a5632ad25713a7e468e27670ed8d2e791af59671"
SOURCE = "89a4b944f890942d66738a4abcf43741c8813217"
PARAM_REF = "1203df5073a97d14798582108d86a3bd2e8ea201"
PARAM_SHA = "4d432e084c1142ae0eb664ee280b59f00c3218f3294d3a984eb9795bb691f516"
LABEL = "fold-H150-a30-P-F24-L12x16"
TASK = "topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202"
REQUEST = "parameters/amplitude_curve_snapshot_20261202T2150Z_c813950b.json"
PREFIX = "curve_snapshot_2150_c813950b_"
MANIFEST = PREFIX + "manifest.json"
OUTPUTS = {"fixed_profile_points.csv", "fixed_spatial_comparisons.csv", "serial_angle_points.csv",
           "fixed_amplitude_energy_profiles.png", "native_orientation_response.png", "figure_sources.json"}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def atomic(path, data):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as handle:
        handle.write(data)
    os.replace(handle.name, path)


def inputs(req):
    expected = set()
    for case, level, angle in (("H150-h060","P-F24-L12x16",30), ("H150-h060","P-F24-L24x32",30),
                               ("H150-h010","P-F24-L24x32",30), ("H150-h060","P-F24-L24x32",90)):
        for seed in ("A","B"):
            expected.add(f"results/amplitude_c813950b/runs/46932471762/{case}-{level}-a{angle}/"
                         f"{case}_{level}_a{angle}_from_{seed}.json")
    legs = {f"results/amplitude_c813950b/runs/{run}/serial-H150-h060-P-F24-L{mesh}-{run}/"
            "serial_native_accepted_small.json"
            for mesh,run in (("12x16","46948623547"),("24x32","46949320372"))}
    fixed, serial = req["fixed_receipts"], req["serial_receipts"]
    if (req.get("source_ref") != SOURCE or req.get("data_ref") != SOURCE or len(fixed) != 8 or len(serial) != 2 or
            {v["path"] for v in fixed} != expected or {v["path"] for v in serial} != legs):
        raise ValueError("Unsupported figure input selection")
    return fixed + serial


def maybe_run(args):
    env = os.environ
    if not (env.get("GITHUB_ACTIONS") == "true" and env.get("GITHUB_REPOSITORY") == REPO and
            env.get("GITHUB_RUN_ID") == RUN and env.get("GITHUB_SHA") == HOST_SOURCE and
            env.get("GITHUB_JOB") == "fold" and args.mode == "fold" and args.label == LABEL and
            args.case == "H150" and args.level == "P-F24-L12x16" and
            args.stage in ("progress","finish")):
        return
    root = Path(env.get("RUNNER_TEMP",""))
    out = Path(args.out)
    if not root.is_absolute() or out != root/"output" or Path(args.states) != root/"states":
        return
    marker = root/(PREFIX + "done")
    lock = root/(PREFIX + "lock")
    if marker.exists():
        return
    try:
        lock.mkdir()
    except FileExistsError:
        return
    deadline = time.monotonic() + 120
    status = dict(schema=1, status="not_completed", run_id=RUN, host_source=HOST_SOURCE, host_label=LABEL,
                  plot_source=SOURCE, request_source=PARAM_REF, request_sha256=PARAM_SHA,
                  launcher_sha256=sha(Path(__file__).read_bytes()), field_arrays_read=0, new_equilibrium_solves=0)

    def command(argv, **kw):
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise TimeoutError("Figure packet deadline")
        return subprocess.run(argv, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=remaining, **kw)

    stage = "read_frozen_input"
    try:
        for ref in (SOURCE,PARAM_REF):
            if command(["git","cat-file","-e",ref+"^{commit}"]).returncode:
                command(["git","fetch","--no-tags","--depth=1","--filter=blob:none","origin",ref],check=True)
        raw = command(["git","show",PARAM_REF+":"+TASK+"/"+REQUEST],check=True).stdout
        if sha(raw) != PARAM_SHA:
            raise ValueError("Parameter hash differs")
        spec = json.loads(raw)
        data = inputs(spec)
        allow = [v["path"] for v in data] + ["requirements.txt","SOURCE_MANIFEST.json","results/engineering_summary.json",
                 "scripts/amplitude_collect.py","scripts/amplitude_plots.py","scripts/amplitude_curve_snapshot_c813950b.py"]
        archive = command(["git","archive",SOURCE,"--",*[TASK+"/"+p for p in allow]],check=True).stdout
        with tempfile.TemporaryDirectory(dir=root,prefix=PREFIX) as scratch:
            work = Path(scratch)
            with tarfile.open(fileobj=io.BytesIO(archive),mode="r:") as tar:
                tar.extractall(work,filter="data")
            frozen = work/TASK
            if any(sha((frozen/v["path"]).read_bytes()) != v["sha256"] for v in data):
                raise ValueError("Frozen scalar input digest differs")
            request = work/"request.json"
            request.write_bytes(raw)
            plots = work/"plots"
            clean = {k:env[k] for k in ("PATH","LANG","LC_ALL","TMPDIR") if k in env}
            clean.update(OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1",MKL_NUM_THREADS="1",
                         PYTHONNOUSERSITE="1",PYTHONDONTWRITEBYTECODE="1",MPLBACKEND="Agg",
                         MPLCONFIGDIR=str(work/"mpl"),GITHUB_RUN_ID=RUN,GITHUB_SHA=SOURCE)
            stage = "frozen_plotter"
            proc = command([sys.executable,str(frozen/"scripts/amplitude_curve_snapshot_c813950b.py"),
                            "--request",str(request),"--out",str(plots)],env=clean,cwd=work)
            status.update(exit_code=proc.returncode,stdout_sha256=sha(proc.stdout),stderr_sha256=sha(proc.stderr))
            if proc.returncode:
                raise RuntimeError("Frozen figure postprocessor failed")
            stage = "verify_output_manifest"
            files = {p.name:p for p in plots.iterdir() if p.is_file()}
            if set(files) != OUTPUTS:
                raise ValueError("Unexpected plot output set")
            sources = json.loads(files["figure_sources.json"].read_bytes())
            if (sources["source_ref"]!=SOURCE or sources["data_ref"]!=SOURCE or sources["request_sha256"]!=PARAM_SHA
                    or sources["physical_solves"]!=0 or sources["arrays_opened"]!=0 or sources["fixed_rows"]!=104
                    or sources["serial_rows"]!=8 or set(sources["files"])!=OUTPUTS-{"figure_sources.json"}):
                raise ValueError("Figure manifest differs from the frozen numerical scope")
            payload = {}
            metadata = {}
            for name, path in files.items():
                data_bytes = path.read_bytes()
                actual = dict(bytes=len(data_bytes),sha256=sha(data_bytes))
                if (actual["bytes"] >= 5_000_000 or (name in sources["files"] and actual != sources["files"][name])
                        or (name.endswith(".png") and data_bytes[:8] != bytes.fromhex("89504e470d0a1a0a"))):
                    raise ValueError("Invalid published figure or table hash")
                target = PREFIX + name
                if (out/target).exists() and sha((out/target).read_bytes()) != actual["sha256"]:
                    raise ValueError("A different packet occupies the output path")
                payload[target], metadata[target] = data_bytes, actual
            stage = "copy_assets"
            if time.monotonic() >= deadline:
                raise TimeoutError("Figure packet deadline before publication")
            for target,data_bytes in payload.items():
                atomic(out/target,data_bytes)
            status.update(status="completed", published_files=metadata, fixed_rows=104, serial_rows=8)
    except Exception as error:
        status.update(failed_stage=stage, error_type=type(error).__name__)
    finally:
        status["elapsed_s"] = 120 - (deadline-time.monotonic())
        status["at_utc"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
        out.mkdir(parents=True,exist_ok=True)
        atomic(out/MANIFEST,(json.dumps(status,indent=2,allow_nan=False)+"\n").encode())
        atomic(marker,status["status"].encode())
        lock.rmdir()
        print(json.dumps(dict(event="frozen_curve_packet",status=status["status"],
                              source=SOURCE,receipt=MANIFEST)),flush=True)
