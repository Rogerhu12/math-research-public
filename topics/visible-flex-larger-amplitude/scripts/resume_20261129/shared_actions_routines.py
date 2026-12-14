"""Shared Actions routines, preserving every original body, literal and caller dependency."""


def compute_coarse(Path, ThreadPoolExecutor, __file__, as_completed, event, exception, original_selected_point, publish_progress, read_original_return, subprocess, sys, params, job, prm, family, summary):
    index = prm["families"].index(family)
    starts = prm["starts"]
    out = job["out"]
    processes = {}
    infos = []
    shorts = {}
    errors = {}
    try:
        for d, design in enumerate(starts):
            number = index * len(starts) + d
            args = [sys.executable, "-u", str(Path(__file__).resolve()), "--params",
                    str(params), "--family", family, "--coarse-index", str(d),
                    "--out", str(out)]
            info = dict(stage=number, seed=design["seed"], pid=None, exit=None)
            infos.append(info)
            try:
                processes[d] = subprocess.Popen(args)
                info["pid"] = processes[d].pid
            except OSError as err:
                errors[d] = info["error"] = exception(err)
            publish_progress(out, summary, infos)
        with ThreadPoolExecutor(max_workers=len(starts)) as waiting:
            by_future = {waiting.submit(child.wait): d for d, child in processes.items()}
            for completed in as_completed(by_future):
                d = by_future[completed]
                info = infos[d]
                info["exit"] = completed.result()
                if info["exit"] == 0:
                    try:
                        shorts[d] = read_original_return(out, info["stage"], family, 0, info["seed"])
                    except (OSError, ValueError, KeyError) as err:
                        errors[d] = exception(err)
                else:
                    errors[d] = dict(type="CoarseChildExit", message="original worker exit %s" % info["exit"])
                if d in errors:
                    info["error"] = errors[d]
                summary["stages"] = [shorts[k] for k in sorted(shorts)]
                publish_progress(out, summary, infos)
                event(dict(family=family, original_coarse_worker=info))
    finally:
        for proc in processes.values():
            if proc.poll() is None:
                proc.terminate()
        for proc in processes.values():
            proc.wait()
    if errors:
        raise RuntimeError("The original three-score parent comparison is unavailable: "+str(errors))
    best = 0
    for d in range(1, len(starts)):
        if shorts[d]["score"] < shorts[best]["score"]:
            best = d
    summary["selected_original_coarse_stage"] = shorts[best]["stage"]
    summary["status"] = "promoting-original-coarse-parent"
    publish_progress(out, summary, infos)
    return original_selected_point(job, prm, family, best, shorts[best])


def source_family_v5_2_main(Path, argparse, coarse_initial_condition, compute_coarse, event, exception, field, finish_family, jj, json, os, publish_progress, sha, source_identity, stage, write, _source_literal_v5_0, _source_literal_v5_1):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--params", type=Path, required=True)
    parser.add_argument("--family", required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--coarse-index", type=int)
    args = parser.parse_args()
    prm = json.loads(args.params.read_bytes())
    families = prm["families"]
    if args.family not in families:
        parser.error("family must belong to the original design")
    ids, ss = source_identity(args.params, prm)
    out = args.out
    out.mkdir(exist_ok=True, parents=True)
    job = dict(out=out, source_set=ss)
    if args.coarse_index is not None:
        if not 0 <= args.coarse_index < len(prm["starts"]):
            parser.error("coarse index is outside the original design")
        coarse_initial_condition(job, prm, args.family, args.coarse_index)
        return
    summary=dict(mechanism=_source_literal_v5_0,
                 sources=ids,source_set=ss,stages=[],terminals={})
    summary["target_sha256"]=sha(jj([_source_literal_v5_1,ss]))
    summary.update(matrix_family=args.family, coordinator_pid=os.getpid(),
                   status="coarse-workers-starting", finished=False)
    publish_progress(out, summary, [])
    try:
        cur = compute_coarse(args.params, job, prm, args.family, summary)
        k = families.index(args.family)
        for lv in (1,2,3):
            num = len(families)*len(prm["starts"]) + (lv-1)*len(families) + k
            sp = prm["levels"][lv]
            z = field.lift(cur["z"], sp)
            event(dict(stage=num, family=args.family, level=lv, pid=os.getpid(), starting=True))
            short, cur = stage(job, args.family, prm, sp, cur["design"], z, cur, num)
            summary["stages"].append(short)
            write(out / "summary.json", summary)
            event(short)
        finish_family(out, prm, args.family, cur, summary)
    except Exception as err:
        summary["matrix_family_exception"] = exception(err)
        write(out / "summary.json", summary)
        raise
    summary["finished"] = True
    summary["status"] = "family-return"
    write(out / "summary.json", summary)
    event(dict(finished=True, family=args.family, stages=len(summary["stages"]),
               original_family_terminal=summary["terminals"][args.family]))
