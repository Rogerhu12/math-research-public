"""Recover the R130 signed physical cut and solve on increasing lengths of its new tail."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parent
Q20 = SCRIPTS / "resume_605683e0/q20"
sys.path.insert(0, str(Q20))
from resume import COUPLING, FIXED, TERMINAL, WORKER_HASH, digest, matching_node_path, once, read, verified, write
from physical_worker import PREFIX, materialize


def install_spatial(scripts):
    native = scripts / "78718-prefix-tail-tangent-fourier-worker.mjs"
    core = scripts / "78718-tail-tangent-core.mjs"
    split = scripts / "78718-tail-tangent-split.mjs"
    for f, expected in ((native, WORKER_HASH),
                        (core, "ac2fc99923962d1ee63257a3d118a1bccd25ed1aca64c4fd10460e675c3295b3"),
                        (split, "bacb4f2d57d75fa648ae880ef029152263052d6a15030154082732b8a89e1089")):
        if digest(f) != expected:
            raise ValueError("Different native nonlinear worker at " + f.name)
    code = once(core.read_text(), "options.shootingParts??1),depth=stages.cells.length;",
                "options.shootingParts??1); let depth=stages.cells.length;")
    code = once(code, "return {solve,initial,evaluate,cells", """function atPhysicalTruncation(n,body){
        if(!Number.isInteger(n)||n<1||n>stages.cells.length)throw Error('Invalid physical truncation');
        const original=depth;depth=n;try{return body();}finally{depth=original;}
    }
    return {atPhysicalTruncation,solve,initial,evaluate,cells""")
    (scripts/"q20-spatial-core.mjs").write_text(code)
    (scripts/"q20-spatial-split.mjs").write_text(once(split.read_text(),
        "'./78718-tail-tangent-core.mjs'", "'./q20-spatial-core.mjs'"))
    code = once(native.read_text(), "'./78718-tail-tangent-split.mjs'", "'./q20-spatial-split.mjs'")
    anchor = "let last=null,call=0,"
    if code.count(anchor) != 1:
        raise ValueError("Unrecognized native worker")
    code = code[:code.index(anchor)] + "\nimport {runSpatial} from " + json.dumps((Q20/"spatial_depth.mjs").as_uri()) + ";\n"
    (scripts/"q20-spatial-worker.mjs").write_text(code + """runSpatial(dn,zero,cfg,JSON.parse(fs.readFileSync(process.argv[3])),
       Number(process.argv[4]),process.argv[5],Number(process.argv[6]),process.argv[7],process.argv[8]);
""")


def prepare(repo, archive, tensor, work, recovered):
    verified(archive)
    work.mkdir(parents=True, exist_ok=False)
    if not recovered.exists():
        subprocess.run([sys.executable, COUPLING/"recover_sources.py", "--repo", repo, "--output", recovered], check=True)
    source = recovered/"bundle/topics/visible-flexible-closed-surface"
    scripts = source/"scripts"
    install_spatial(scripts)
    packet = read(archive/TERMINAL)
    cfg = dict(packet["config"])
    for key in ("traceFile", "iterationCheckpointFile", "trialDiagnosticFile", "trialStatePrefix", "initialCheckpoint"):
        cfg.pop(key, None)
    cfg.update(shootingParts=16, steps=4, modes=24, quadrature=384, maxIterations=14)
    write(work/"original-config.json", cfg)
    materialize(scripts, work/"original-config.json", work, [.24])
    subprocess.run([sys.executable, HERE/"cauchy.py", "--tensor", tensor, "--fixed", archive/FIXED,
                    "--scripts", SCRIPTS, "--output", work/"port", "--N", "4096", "--radii", ".24"], check=True)
    write(work/"source.json", dict(source=str(source), fixed_sha256=digest(archive/FIXED),
          tensor_sha256=digest(tensor), physical_worker_sha256=digest(scripts/(PREFIX+"worker.mjs")),
          base_sha256=digest(scripts/(PREFIX+"base.mjs")), weighted_sha256=digest(scripts/(PREFIX+"weighted.mjs")),
          config_sha256=digest(work/"config-0p24.json"), H_json_sha256=digest(work/"port/H-0p24.json")))
    subprocess.run(["node", "--check", scripts/(PREFIX+"worker.mjs")], check=True)


def solve(archive, work, limit, restart):
    source = Path(read(work/"source.json")["source"])
    src_root = source/"repro/source-root"
    out = work/("depth-"+str(limit))
    out.mkdir()
    packet = read(archive/TERMINAL)
    env = dict(os.environ, PATH=matching_node_path(out, packet["response"]["checkpoint"]["parameters"]),
               VISIBLE_FLEX_SOURCE_ROOT=str(src_root), CLOSING_TAIL_CACHE=str(src_root/"topics/large-amplitude-twist-flex/scripts"),
               VISIBLE_FLEX_TAIL_JACOBIAN_BACKEND="fourier", VISIBLE_FLEX_TAIL_PREDICTOR_BACKEND="linear",
               Q20_APPEND_OFFSET="0", Q20_ATTACH_FIRST="0")
    cmd = ["node", source/"scripts"/(PREFIX+"worker.mjs"), work/"config-0p24.json",
           work/"port/H-0p24.json", str(limit), out, "14"]
    if restart:
        directory = work/("depth-"+str(restart))
        events = [json.loads(s) for s in (directory/"returns.jsonl").read_text().splitlines()]
        row = next(e for e in reversed(events) if e["event"] == "accepted_truncated_full_H")
        seed = directory/row["file"]
        if digest(seed) != row["sha256"] or row["depth"] != restart:
            raise ValueError("Restart depth or complete accepted packet identity changed")
        cmd.extend([seed, row["sha256"]])
    subprocess.run(cmd, env=env, check=True)
    result = read(out/"result.json")
    if not result["accepted_depth"]:
        raise RuntimeError("No accepted finite subdomain")
    expected = work/"port/H-0p24.json"
    if result["full_H"] != read(expected) or result["full_depth"] != 1152:
        raise ValueError("Different physical height or shooting domain")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("stage", choices=["prepare", "solve"])
    for name in ("repo", "archive", "work", "tensor", "recovered"):
        p.add_argument("--"+name, type=Path, required=name in ("archive", "work"))
    p.add_argument("--limit", type=int, choices=range(1,1153), metavar="1..1152")
    p.add_argument("--restart", type=int, choices=range(1,1153), metavar="1..1152")
    a = p.parse_args()
    archive, work = a.archive.resolve(), a.work.resolve()
    if a.stage == "prepare":
        if not (a.repo and a.tensor and a.recovered):
            p.error("Preparation needs --repo, --tensor and --recovered")
        if work.is_relative_to(a.repo.resolve()) or work.is_relative_to(archive):
            p.error("Use independent scratch output")
        prepare(a.repo.resolve(), archive, a.tensor.resolve(), work, a.recovered.resolve())
    else:
        if not a.limit or (a.restart and a.restart >= a.limit):
            p.error("An increasing physical depth is required")
        solve(archive, work, a.limit, a.restart)


if __name__ == "__main__":
    main()
