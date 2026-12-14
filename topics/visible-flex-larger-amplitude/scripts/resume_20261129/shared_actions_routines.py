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
